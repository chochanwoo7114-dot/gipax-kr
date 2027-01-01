/* 지팍스 결제 승인 서버 — Cloudflare Workers(무료 요금제)용
   배포 시 환경 변수(Secret) TOSS_SECRET_KEY 에 토스페이먼츠 시크릿 키를 넣습니다. 키는 이 파일에 절대 적지 않습니다.
   하는 일: ① 주문번호에서 상품을 찾아 금액을 서버 가격표로 다시 검증 ② 토스페이먼츠 결제 승인 API 호출
   ③ 결제 완료(DONE)면 그 상품 코드의 프로그램 열쇠만 돌려줌 — 환경 변수(Secret) DL_MASTER 에 상품 열쇠 원본 값을 넣습니다(값은 이 파일에 적지 않음).
      암호화된 프로그램 파일은 https://www.gipax.kr/pay/dl/<상품코드>.gpk 에 있고, 결제 완료 화면이 열쇠로 풀어 내려받게 합니다.
   ④ 구매 쿠폰(2026-12-31 대표 결정으로 모두 40%, 추첨 없음): 결제 완료 때 40% 쿠폰. 다음에 '다른 상품'을 살 때 1번만 사용.
      환경 변수(Secret) COUPON_SECRET 에 서명용 아무 긴 문자열, KV 바인딩 COUPONS(무료)를 연결하면 쿠폰 1회 사용을 막습니다.
   경로: POST / (결제 승인) · POST /pass (작은 홈 이용권 확인: paymentKey·orderId) · POST /dl (다시 내려받기·가상계좌 입금 후: paymentKey·orderId 로 결제 상태를 다시 확인) */
import '../gpx-home.js';
import '../gpx-global.js'; // 24개국 상품표(코드와 값)
import { auth as signIn, member, grant, revoke, who } from './member.js';
import { SCOPES, LIB } from './catalog.js';
import { readCut, hold, spent, release, upBody } from './coupon.js'; // 낸 값 빼주기·첫 구매·단체 쿠폰(2026-12-29)
import { DL } from './dl-list.js'; // 내려받기 파일이 있는 상품 코드
import { BUNDLE } from './bundle.js'; // 묶음 상품 안에 든 상품(2026-12-30)
import FORMS from './forms.json'; // 무료 서식 본문. 공개 저장소에 올리지 않습니다
const PRICES = {
  ...LIB, // 자료실 상품(LIB-L001 등), 부가세 포함
  'SUB-CALL-M1': 75900, 'SUB-CALL-M2': 207900, 'SUB-DUTY-M1': 11000, 'SUB-DUTY-Y1': 99000, 'SUB-BOOK-S1': 31900, 'SUB-BOOK-S2': 64900, 'SUB-TRIO-M1': 107800, 'PASS-FAMILY-M1': 14900,
  'PCK-KIT': 11000, 'PCK-AFTER': 22000, 'PCK-REPORT': 33000, 'VAC-AD': 22000, 'VAC-KIT': 33000, 'VAC-KSC': 33000, 'LL-MONTH': 11000, 'LL-RENEW': 11000, 'LL-KIT': 22000, 'JS-KIT': 11000, 'JS-AFTER': 11000, 'JS-AUCTION': 22000, 'END-ESTATE': 22000,
  'CC-PROMPT': 53900, 'CC-CERT': 108900, 'CC-CIRCLE': 108900, 'CC-GPT': 163900, 'CC-NUM': 209000, 'CC-1ON1': 319000, 'CC-CAMP': 759000, 'CC-TEAM': 1089000,
  'IE-VALUE': 429000, 'IE-CLEAN': 429000, 'IE-SIM': 539000, 'IE-RULE': 539000, 'IE-FAMILY': 759000, 'IE-PLAN': 1089000, 'IE-3RD': 1089000, 'IE-CARE': 1089000, 'IE-HEIR': 1639000,
  'RV-30': 86900, 'RV-AUDIT': 163900, 'RV-PROFILE': 163900, 'RV-GUIDE': 209000, 'RV-REPORT': 209000, 'RV-MULTI': 273900, 'RV-EDU': 319000, 'RV-CRISIS': 429000, 'RV-YEAR': 1089000,
  'EX-HS': 163900, 'EX-SAMPLE': 209000, 'EX-FTA': 319000, 'EX-VOUCHER': 429000, 'EX-MALL': 539000, 'EX-MAIL': 759000, 'EX-SHOW': 1089000, 'EX-MONTH': 1639000,
  'HD-ONE': 539000, 'HD-CASH': 539000, 'HD-BOARD': 759000, 'HD-BUDGET': 1089000, 'HD-MKT': 1089000, 'HD-HR': 1089000, 'HD-PLAN': 1089000, 'HD-Q3': 4719000,
  'SK-AUDIT': 319000, 'SK-PRICE': 163900, 'SK-LIST': 429000, 'SK-BUYER': 539000, 'SK-B2B': 319000, 'SK-EXPORT': 539000, 'SK-BUNDLE': 209000, 'SK-DONATE': 209000, 'SK-PREVENT': 429000, 'SK-MONTH': 319000,
  'TG-RFQ': 209000, 'TG-SPEC': 163900, 'TG-AUDIT': 429000, 'TG-CONTRACT': 209000, 'TG-FIXED': 319000, 'TG-LOGI': 429000, 'TG-COOP': 319000, 'TG-TENDER': 759000, 'TG-MONTH': 539000, 'TG-YEAR': 5390000,
  'HD-DIAG': 429000, 'HD-MONTH': 1639000, 'EX-KIT': 319000, 'EX-MATCH': 539000, 'RV-MONTH': 108900, 'IE-CHECK': 209000, 'CC-MONTH': 31900, 'CC-YEAR': 319000,
  'MG-LINK': 319000, 'MG-WATCH': 53900,
  'CEO-CHECK': 53900, 'CEO-DESK': 99000, 'CEO-SALES90': 1089000,
  'LAW-LIFE': 990, 'LAW-CERT': 1900, 'LAW-SET': 15900, 'LAW-SPECIAL': 29900, 'LAW-DISPUTE': 49000,
  'LAW-VIP': 79000, 'LAW-GLOBAL': 99000, 'LAW-PASS-7D': 19900, 'LAW-PASS-1Y': 129000, 'LAW-PASS-1YG': 199000,
  'TAX-SEASON-VAT': 11000, 'TAX-SEASON-INC': 21890,
  'BAE-MONTH': 11000, 'BAE-KIT': 33000, 'BAE-ORG': 54890,
  'TXP-START': 42900, 'TXP-PRO': 75900, 'TXP-SEAT': 11000, 'TXP-KIT': 33000, 'TXP-SETUP': 54890,
  'CDR-BASE': 11000, 'CDR-100': 33000, 'CDR-SETUP': 54890,
  'DF-GUIDE': 33000, 'DF-PLAN': 54890, 'DF-ORG': 54890,
  'RND-CHECK': 99000, 'RND-ADD': 55000, 'EMP-KIT': 11000, 'FUEL-MONTH': 5500,
  'RK-MONTH': 5500, 'RK-KIT': 33000, 'RK-AUDIT': 54890,
  'CTR-MONTH': 11000, 'CTR-EVAL': 33000, 'CTR-HIRE': 38500, 'CTR-INTEG': 54890, 'CTR-GUARD': 11000, 'CTR-CCTV': 22000, 'DEBT-KIT': 55000, 'DEBT-BRIEF': 11000, 'GOV-DOC': 99000, 'GOV-FAQ': 99000, 'GOV-EDU': 33000, 'GOV-MONTH': 11000, 'GOV-MINWON': 33000, 'GOV-GUIDE': 55000, 'GOV-PLAIN': 55000, 'GOV-MULTI': 99000, 'GOV-RFP': 99000, 'GOV-MEASURE': 99000, 'BJ-START': 11000, 'BJ-MANAGE': 11000, 'BJ-CALC': 22000, 'BJ-GRANT': 33000, 'BJ-JP': 33000, 'BJ-LEASE': 55000, 'BJ-STAY': 55000, 'BJ-OWNER': 55000, 'BJ-COMPARE': 55000, 'BJ-PLAN': 99000,
  'WC-MONTH': 11000, 'WC-RULE': 33000, 'WC-PLAN': 54890,
  'CARE-MONTH': 11000, 'CARE-GUIDE': 33000, 'CARE-PLAN': 54890,
  'DONG-NOTE': 33000, 'DONG-PLAN': 54890,
  'HOME-REPORT': 33000, 'HOME-PLAN': 54890,
  'EXP-PROFILE': 33000, 'EXP-BRIEF': 33000,
  'SEN-GUIDE': 33000, 'SEN-AFTER': 33000, 'SEN-PLAN': 54890,
  'ANSIM-REPORT': 33000, 'ANSIM-PLAN': 54890, 'END-NOTE': 33000, 'END-PLAN': 54890, 'END-ORG': 55000, 'LS-KIT': 33000, 'LS-LETTER': 33000, 'LS-PLAN': 54890, 'BR-NAME': 33000, 'BR-PROMISE': 33000, 'BR-STORY': 33000, 'BR-SYMBOL': 33000, 'BR-HERO': 33000, 'BR-PRICE': 33000, 'BR-VOICE': 22000, 'BR-FANS': 33000, 'BR-BOOK': 22000, 'BR-PLAN': 54890, 'SA-TEST': 54890, 'SA-FUND': 54890, 'PLAN-TRACK': 33000, 'PLAN-LAND': 33000, 'PLAN-REPORT': 54890, 'AUC-SEARCH': 22000, 'AUC-BID': 33000, 'AUC-RIGHTS': 33000, 'AUC-APT': 33000, 'AUC-VILLA': 33000, 'AUC-SHOP': 33000, 'AUC-LAND': 33000, 'AUC-FACTORY': 33000, 'AUC-EVICT': 33000, 'AUC-PLAN': 54890, 'NPL-MAP': 33000, 'LP-KIT': 33000, 'LP-DOCS': 33000, 'LP-PLAN': 54890, 'CH-KIT': 33000, 'CH-IR': 33000, 'CH-REVIEW': 54890, 'RJ-KIT': 33000, 'RJ-SIDE': 33000, 'RJ-PLAN': 54890, 'DIG-MONTH': 11000, 'DIG-GUIDE': 33000, 'DIG-CLASS': 54890, 'REM-AGREE': 33000, 'REM-PLAN': 54890,
  'BUG-TENK': 10000, 'BZ-OFFICE': 33000,
  'CASH-WEEKLY': 11000, 'CASH-REPORT': 33000, 'CASH-PLAN': 54890,
  'REFI-MONTH': 11000, 'REFI-REPORT': 33000, 'REFI-PLAN': 54890,
  'CRED-MONTH': 11000, 'CRED-REPORT': 33000, 'CRED-PLAN': 54890,
  'RBF-MONTH': 11000, 'RBF-REPORT': 33000, 'RBF-PLAN': 54890,
  'INV-MONTH': 11000, 'INV-REPORT': 33000, 'INV-PLAN': 54890, 'SPD-MONTH': 11000, 'SPD-RULE': 33000, 'SPD-PLAN': 54890, 'FXG-MONTH': 11000, 'FXG-REPORT': 33000, 'FXG-PLAN': 54890,
  'ENG-MONTH': 11000, 'ENG-REPORT': 33000, 'ENG-PLAN': 54890, 'LOG-MONTH': 11000, 'LOG-REPORT': 33000, 'LOG-PLAN': 54890, 'FIX-MONTH': 11000, 'FIX-REPORT': 33000, 'FIX-PLAN': 54890,
  'UC-MONTH': 11000, 'UC-REPORT': 33000, 'UC-PLAN': 54890, 'UM-MONTH': 11000, 'UM-REPORT': 33000, 'UM-PLAN': 54890, 'HIRE-MONTH': 11000, 'HIRE-WRITE': 33000, 'HIRE-PLAN': 54890, 'FW-MONTH': 11000, 'FW-REPORT': 33000, 'FW-PLAN': 54890, 'SHIFT-MONTH': 11000, 'SHIFT-REPORT': 33000, 'SHIFT-PLAN': 54890, 'EWA-MONTH': 11000, 'EWA-RULE': 33000, 'EWA-PLAN': 54890, 'TS-MONTH': 11000, 'TS-SCRIPT': 33000, 'TS-PLAN': 54890, 'EQ-MONTH': 11000, 'EQ-RULE': 33000, 'EQ-PLAN': 54890, 'VOICE-MONTH': 11000, 'VOICE-KIT': 33000, 'VOICE-PLAN': 54890,
  'MTG-FULL-1': 2900, 'MTG-FULL-5': 12900, 'MTG-FULL-10': 23900,
  'PAN-1': 10000, 'PAN-2': 33000, 'PAN-3': 330000,
  'INSA-KIT': 11000, 'INSA-PAYBOOK': 21890, 'INSA-ONBOARD': 27390, 'INSA-OFFBOARD': 21890, 'INSA-MW2027': 16390, 'INSA-FOREIGN': 16390, 'INSA-REPORT': 31900, 'INSA-CLASS': 42900, 'INSA-MONTH': 31900, 'INSA-PRO': 108900,
  'BAD-DOCS': 11000, 'BAD-XLS': 21890, 'BAD-ORDER': 27390, 'BAD-PREVENT': 16390, 'BAD-INSURE': 16390, 'BAD-BADDEBT': 16390, 'BAD-CASH': 31900, 'BAD-CREDIT': 21890, 'BAD-CLASS': 42900, 'BAD-PRO': 108900,
  'JODAL-DOCS': 16390, 'JODAL-START': 27390, 'JODAL-CERT': 21890, 'JODAL-REPORT': 31900, 'JODAL-HISTORY': 31900, 'JODAL-ALERT': 42900, 'JODAL-CLASS': 53900, 'JODAL-PPT': 108900, 'JODAL-PROPOSAL': 163900, 'JODAL-PRO': 319000,
  'GRD-10F': 108900, 'GRD-QRISK': 53900, 'GRD-CBOM': 319000, 'GRD-MAIL': 86900, 'GRD-HDR': 108900, 'GRD-PW': 31900, 'GRD-PHISH': 42900, 'GRD-BACKUP': 163900, 'GRD-IR': 163900, 'GRD-Q10': 539000,
  'SAFE-RISK': 21890, 'SAFE-SYSTEM': 42900, 'SAFE-MANUAL': 21890, 'SAFE-EDU': 16390, 'SAFE-TBM': 11000, 'SAFE-SUB': 16390, 'SAFE-PPE': 11000, 'SAFE-CHECK': 16390, 'SAFE-YEAR': 108900, 'SAFE-PRO': 163900,
  'BAL-1': 1000, 'BAL-5': 5000, 'BAL-10': 10000, 'BAL-30': 30000, 'BAL-100': 100000,
  'ALL-CEO3': 179000, 'ALL-CEO6': 349000, 'ALL-CEOPRO': 549000,
  'BIG-HIRE-1': 24600, 'BIG-HIRE-2': 55800, 'BIG-HIRE-3': 97900, 'BIG-HIRE-4': 55900, 'BIG-HIRE-5': 170400, 'BIG-OPEN-1': 59400, 'BIG-OPEN-2': 101900, 'BIG-OPEN-3': 100900, 'BIG-OPEN-4': 115700, 'BIG-OPEN-5': 169700, 'BIG-PAYDAY-1': 29600, 'BIG-PAYDAY-2': 84000, 'BIG-PAYDAY-3': 84100, 'BIG-PAYDAY-4': 84100, 'BIG-PAYDAY-5': 245200, 'BIG-DELIVER-1': 43400, 'BIG-DELIVER-2': 70000, 'BIG-DELIVER-3': 121300, 'BIG-DELIVER-4': 101600, 'BIG-DELIVER-5': 182600, 'BIG-CHECK-1': 29600, 'BIG-CHECK-2': 51200, 'BIG-CHECK-3': 67300, 'BIG-CHECK-4': 84000, 'BIG-CHECK-5': 134200, 'BIG-MOVE-1': 19800, 'BIG-MOVE-2': 56100, 'BIG-MOVE-3': 28000, 'BIG-MOVE-4': 37400, 'BIG-MOVE-5': 61600, 'BIG-HOME-1': 59400, 'BIG-HOME-2': 79100, 'BIG-HOME-3': 139900, 'BIG-HOME-4': 121300, 'BIG-HOME-5': 193400, 'BIG-AFTER-1': 59400, 'BIG-AFTER-2': 102700, 'BIG-AFTER-3': 101900, 'BIG-AFTER-4': 129000, 'BIG-AFTER-5': 166200, 'BIG-SHIP-1': 196900, 'BIG-SHIP-2': 345000, 'BIG-SHIP-3': 906900, 'BIG-SHIP-4': 574200, 'BIG-SHIP-5': 879000, 'BIG-PASS-1': 217800, 'BIG-PASS-2': 871200, 'BIG-PASS-3': 1280900, 'BIG-PASS-4': 1467900, 'BIG-PASS-5': 2182400, // 큰날 묶음
  'WHO-SOLO-1': 49500, 'WHO-SOLO-2': 59400, 'WHO-SOLO-3': 59400, 'WHO-SOLO-4': 59400, 'WHO-SOLO-5': 84100, 'WHO-ONLINE-1': 59400, 'WHO-ONLINE-2': 38700, 'WHO-ONLINE-3': 59400, 'WHO-ONLINE-4': 79100, 'WHO-ONLINE-5': 74800, 'WHO-FACTORY-1': 59400, 'WHO-FACTORY-2': 59400, 'WHO-FACTORY-3': 37300, 'WHO-FACTORY-4': 79100, 'WHO-FACTORY-5': 139900, 'WHO-BUILD-1': 19800, 'WHO-BUILD-2': 34400, 'WHO-BUILD-3': 24600, 'WHO-BUILD-4': 34400, 'WHO-BUILD-5': 82900, 'WHO-CLERK-1': 39400, 'WHO-CLERK-2': 29600, 'WHO-CLERK-3': 58400, 'WHO-CLERK-4': 18000, 'WHO-CLERK-5': 87700, 'WHO-BOSS-1': 59400, 'WHO-BOSS-2': 38700, 'WHO-BOSS-3': 57400, 'WHO-BOSS-4': 59400, 'WHO-BOSS-5': 120500, 'WHO-UNPAID-1': 29600, 'WHO-UNPAID-2': 34500, 'WHO-UNPAID-3': 34400, 'WHO-UNPAID-4': 29500, 'WHO-UNPAID-5': 87600, 'WHO-FOREIGN-1': 44400, 'WHO-FOREIGN-2': 39400, 'WHO-FOREIGN-3': 41800, 'WHO-FOREIGN-4': 69900, 'WHO-FOREIGN-5': 69100, 'WHO-CARER-1': 79100, 'WHO-CARER-2': 49500, 'WHO-CARER-3': 49500, 'WHO-CARER-4': 69200, 'WHO-CARER-5': 84100, 'WHO-FAR-1': 49500, 'WHO-FAR-2': 49500, 'WHO-FAR-3': 79100, 'WHO-FAR-4': 59400, 'WHO-FAR-5': 84100, 'WHO-DEMENTIA-1': 49500, 'WHO-DEMENTIA-2': 79100, 'WHO-DEMENTIA-3': 59400, 'WHO-DEMENTIA-4': 49500, 'WHO-DEMENTIA-5': 158600, 'WHO-TENANT-1': 29700, 'WHO-TENANT-2': 29700, 'WHO-TENANT-3': 19800, 'WHO-TENANT-4': 37400, 'WHO-TENANT-5': 46700, 'WHO-LANDLORD-1': 29700, 'WHO-LANDLORD-2': 28800, 'WHO-LANDLORD-3': 49500, 'WHO-LANDLORD-4': 49500, 'WHO-LANDLORD-5': 56100, 'WHO-NEWHOME-1': 29700, 'WHO-NEWHOME-2': 39600, 'WHO-NEWHOME-3': 39600, 'WHO-NEWHOME-4': 18900, 'WHO-NEWHOME-5': 74800, 'WHO-REJOB-1': 49500, 'WHO-REJOB-2': 49500, 'WHO-REJOB-3': 69200, 'WHO-REJOB-4': 59400, 'WHO-REJOB-5': 102800, 'WHO-STARTUP-1': 59400, 'WHO-STARTUP-2': 58400, 'WHO-STARTUP-3': 58400, 'WHO-STARTUP-4': 59400, 'WHO-STARTUP-5': 111200, 'WHO-EXPORT-1': 38700, 'WHO-EXPORT-2': 59400, 'WHO-EXPORT-3': 79100, 'WHO-EXPORT-4': 38700, 'WHO-EXPORT-5': 121300, 'WHO-OFFICER-1': 38700, 'WHO-OFFICER-2': 59400, 'WHO-OFFICER-3': 79200, 'WHO-OFFICER-4': 98800, 'WHO-OFFICER-5': 121500, 'WHO-CENTER-1': 38700, 'WHO-CENTER-2': 49400, 'WHO-CENTER-3': 58400, 'WHO-CENTER-4': 49500, 'WHO-CENTER-5': 98000, 'WHO-HEIR-1': 38700, 'WHO-HEIR-2': 59400, 'WHO-HEIR-3': 59400, 'WHO-HEIR-4': 59400, 'WHO-HEIR-5': 112200, // 처지로 고르는 한 벌
  'RDY-01': 495000, 'RDY-04': 495000, 'RDY-14': 990000, 'RDY-24': 770000, 'RDY-40': 770000, 'RDY-44': 990000, 'RDY-54': 990000, 'RDY-70': 1490000, 'RDY-74': 1490000, 'RDY-100': 1490000, // 끝내 드림
  'WEB-SITE': 1089000, 'WEB-LAND': 429000, 'WEB-CARE': 108900,
  'NEWS-PR': 363000, 'NEWS-PR3': 979000, 'NEWS-IR': 1639000,
  'AGB-BUILD': 1639000, 'AGB-CARE': 108900,
  'AA-MONTH': 11000, 'AA-YEAR': 108900,
  'SHT-1': 165000, 'SHT-3': 462000, 'SHT-V': 979000, 'SHT-M10': 1430000, 'SHT-M20': 2860000, 'SHT-M30': 4290000, 'SHT-M10-30S': 2860000, 'SHT-M20-30S': 5720000, 'SHT-M30-30S': 8580000, 'SHT-M10-60S': 5720000, 'SHT-M20-60S': 11440000, 'SHT-M30-60S': 17160000,
  'FQB-DIY': 53900, 'FQB-SHOP': 209000, 'FQB-SHOP-M': 42900, 'FQB-HOSP': 759000, 'FQB-HOSP-M': 108900, 'FQB-ORG': 1419000, 'FQB-ORG-M': 163900,
  'CF-MONTH': 539000, 'CF-SHORTS': 429000,
  'AITX-DIAG': 539000,
  'DUB-1': 319000, 'DUB-3': 759000,
  'KB-START': 1089000,
  'BIZ-AUTO1': 429000,
  'SOLO-KIT': 53900,
  'QL-MONTH': 31900,
  'MED-BOT': 319000,
  'PF-KIT': 31900,
  'CR-EDIT': 209000,
  // 월 구독: 1년 가격의 10분의 1 (2026-12-23)
  'INSA-SUB': 10890, 'BAD-SUB': 10890, 'JODAL-SUB': 31900, 'SAFE-MONTH': 10890, 'SAFE-PRO-SUB': 16390, 'GRD-SUB': 53900, 'LAW-SUB': 12900, 'LAW-SUB-G': 19900, 'ALL-SUB3': 17900, 'ALL-SUB5': 34900, 'ALL-SUBPRO': 54900,
  // 홈마다 1만 원 상품 1개 (2026-12-22)
  'STOCK-TENK': 10000, 'TOGETHER-TENK': 10000, 'HALFDAY-TENK': 10000, 'EXPORT-TENK': 10000, 'IEUM-TENK': 10000, 'CEO-TENK': 10000, 'LAW-TENK': 10000, 'CASH-TENK': 10000, 'REFI-TENK': 10000, 'BIZCREDIT-TENK': 10000, 'RBF-TENK': 10000, 'INV-TENK': 10000, 'SPEND-TENK': 10000, 'FXG-TENK': 10000, 'TAX-TENK': 10000, 'MTG-TENK': 10000, 'BADDON-TENK': 10000, 'BALLOON-TENK': 10000, 'BUNDLE-TENK': 10000, 'ALLACCESS-TENK': 10000, 'KBEAUTY-TENK': 10000, 'QLENS-TENK': 10000, 'MEDITOUR-TENK': 10000, // 2026-12-30 결제 시험에서 찾은 빠진 23개
  'FIRSTSUB-TENK': 10000, 'SUPERAPP-TENK': 10000, 'LANDPLAN-TENK': 10000, 'AUCTION-TENK': 10000, 'NPL-TENK': 10000, 'LANDPENSION-TENK': 10000, 'BRAND100-TENK': 10000, 'CHALLENGE-TENK': 10000, 'REJOB-TENK': 10000, 'LEASE-TENK': 10000, 'DEBT-TENK': 10000, 'PRECHECK-TENK': 10000, 'VACANCY-TENK': 10000, 'LANDLORD-TENK': 10000, 'JEONSE-TENK': 10000, 'BINJIP-TENK': 10000, 'GOVAI-TENK': 10000, 'RULEKEEP-TENK': 10000, 'CARECENTER-TENK': 10000, 'TAXPRO-TENK': 10000, 'CDOUTCOME-TENK': 10000, 'DFAMILY-TENK': 10000, 'WORKCARE-TENK': 10000, 'CARER-TENK': 10000, 'BAEUM-TENK': 10000, 'DONGHAENG-TENK': 10000, 'SAFEHOME-TENK': 10000, 'SENIORPRO-TENK': 10000, 'SENIOR-TENK': 10000, 'ANSIM-TENK': 10000, 'ENDING-TENK': 10000, 'DIGITAL-TENK': 10000, 'REMARRY-TENK': 10000, 'CEOCLASS-TENK': 10000, 'MARGIN-TENK': 10000, 'INSA-TENK': 10000, 'JODAL-TENK': 10000, 'SAFETY-TENK': 10000, 'GUARD-TENK': 10000, 'REVIEW-TENK': 10000, 'WEBSTUDIO-TENK': 10000, 'NEWS-TENK': 10000, 'AGENTBUILD-TENK': 10000, 'CONTENT-TENK': 10000, 'AITX-TENK': 10000, 'DUB-TENK': 10000, 'BIZAUTO-TENK': 10000, 'SOLO-TENK': 10000, 'POLICY-TENK': 10000, 'CREATOR-TENK': 10000,
  'PF-Y1': 33000,
  'TG-Y1': 33000,
  'BUG-Y1': 33000,
  'BZ-Y1': 33000,
  'BIZ-Y1': 33000,
  'AITX-Y1': 33000,
  'NEWS-Y1': 33000,
  'CF-Y1': 33000,
  'BR-Y1': 33000,
  'EX-Y1': 33000,
  'KB-Y1': 33000,
  'DUB-Y1': 33000,
  'SA-Y1': 33000,
  'BIG-Y1': 22000,
  'SOLO-Y1': 33000,
  'CH-Y1': 33000,
  'RJ-Y1': 22000,
  'EXP-Y1': 22000,
  'CR-Y1': 22000,
  'HD-Y1': 33000,
  'IE-Y1': 33000,
  'JS-Y1': 22000,
  'PCK-Y1': 22000,
  'VAC-Y1': 33000,
  'LS-Y1': 33000,
  'HOME-Y1': 22000,
  'PLAN-Y1': 33000,
  'LP-Y1': 33000,
  'AUC-Y1': 33000,
  'NPL-Y1': 33000,
  'DF-Y1': 22000,
  'ANSIM-Y1': 22000,
  'DONG-Y1': 22000,
  'SEN-Y1': 22000,
  'END-Y1': 22000,
  'REM-Y1': 22000,
  'SK-Y1': 33000,
  'AB-Y1': 33000,
  'WEB-Y1': 33000,
  'MED-Y1': 33000,
};
// 할인 쿠폰을 쓸 수 있는 상품. pay/products.js 의 couponOk 와 같아야 합니다(2026-12-24)
const COUPON_OK = new Set(['CC-PROMPT','LAW-LIFE','LAW-CERT','LAW-SET','LAW-SPECIAL','LAW-DISPUTE','LAW-VIP','LAW-GLOBAL','LAW-PASS-7D','LAW-PASS-1Y','LAW-SUB','LAW-PASS-1YG','LAW-SUB-G','BZ-OFFICE','SPD-RULE','BAE-KIT','BAE-ORG','DF-GUIDE','DF-ORG','CARE-GUIDE','DONG-NOTE','SEN-GUIDE','END-NOTE','END-ESTATE','END-ORG','DIG-GUIDE','DIG-CLASS','PCK-KIT','PCK-AFTER','VAC-AD','VAC-KIT','VAC-KSC','LL-RENEW','LL-KIT','JS-KIT','JS-AFTER','JS-AUCTION','PLAN-TRACK','PLAN-LAND','AUC-SEARCH','AUC-BID','AUC-RIGHTS','AUC-APT','AUC-VILLA','AUC-SHOP','AUC-LAND','AUC-FACTORY','AUC-EVICT','NPL-MAP','LP-KIT','LP-DOCS','BR-NAME','BR-PROMISE','BR-STORY','BR-SYMBOL','BR-HERO','BR-PRICE','BR-VOICE','BR-FANS','BR-BOOK','CH-KIT','CH-IR','RJ-KIT','RJ-SIDE','LS-KIT','LS-LETTER','DEBT-KIT','BJ-START','BJ-CALC','BJ-GRANT','BJ-JP','BJ-LEASE','BJ-STAY','BJ-OWNER','BJ-COMPARE','GOV-EDU','GOV-MINWON','REM-AGREE','TXP-KIT','RK-KIT','EMP-KIT','CTR-EVAL','CTR-HIRE','CTR-INTEG','CTR-CCTV','WC-RULE','INSA-KIT','INSA-PAYBOOK','INSA-ONBOARD','INSA-OFFBOARD','INSA-MW2027','INSA-FOREIGN','INSA-PRO','INSA-SUB','BAD-DOCS','BAD-XLS','BAD-ORDER','BAD-PREVENT','BAD-INSURE','BAD-BADDEBT','BAD-PRO','BAD-SUB','JODAL-DOCS','JODAL-START','JODAL-CERT','SAFE-RISK','SAFE-SYSTEM','SAFE-MANUAL','SAFE-EDU','SAFE-TBM','SAFE-SUB','SAFE-PPE','SAFE-CHECK','SAFE-YEAR','SAFE-MONTH','GRD-PW','GRD-PHISH','SOLO-KIT','PF-KIT','PF-Y1','TG-Y1','BUG-Y1','BZ-Y1','BIZ-Y1','AITX-Y1','NEWS-Y1','CF-Y1','BR-Y1','EX-Y1','KB-Y1','DUB-Y1','SA-Y1','BIG-Y1','SOLO-Y1','CH-Y1','RJ-Y1','EXP-Y1','CR-Y1','HD-Y1','IE-Y1','JS-Y1','PCK-Y1','VAC-Y1','LS-Y1','HOME-Y1','PLAN-Y1','LP-Y1','AUC-Y1','NPL-Y1','DF-Y1','ANSIM-Y1','DONG-Y1','SEN-Y1','END-Y1','REM-Y1','SK-Y1','AB-Y1','WEB-Y1','MED-Y1']);
// 자료실: 파일로 내려받는 상품만. L182~L189(점검표 세트)와 L190~L264(홈 1만 원 맞춤 상품)는 상황에 맞춰 만들어 드리므로 뺍니다
const couponOk = (id) => { const l = /^LIB-L(\d+)/.exec(id); return l ? !(+l[1] >= 182 && +l[1] <= 264) : COUPON_OK.has(id); };

// 상품 열쇠 = HMAC-SHA256(DL_MASTER, 상품코드). Cloudflare 비밀 값은 하나에 5KB까지라 열쇠 목록 대신 원본 값 하나만 둡니다.
export async function dlKey(env, code) {
  if (!DL.has(code) || !env.DL_MASTER) return null;
  const k = await crypto.subtle.importKey('raw', new TextEncoder().encode(env.DL_MASTER), { name: 'HMAC', hash: 'SHA-256' }, false, ['sign']);
  const u = new Uint8Array(await crypto.subtle.sign('HMAC', k, new TextEncoder().encode(code)));
  return { code, key: btoa(String.fromCharCode(...u)), file: 'https://www.gipax.kr/pay/dl/' + code + '.gpk' };
}

// ── 구매 쿠폰 ── 코드 = 본문(base64url JSON) + '.' + 서명 앞 24자. 서명 키는 COUPON_SECRET(파일에 적지 않음)
const b64u = (u8) => btoa(String.fromCharCode(...u8)).replace(/\+/g, '-').replace(/\//g, '_').replace(/=+$/, '');
const unb64u = (t) => Uint8Array.from(atob(t.replace(/-/g, '+').replace(/_/g, '/')), (c) => c.charCodeAt(0));
async function sign(env, body) {
  const k = await crypto.subtle.importKey('raw', new TextEncoder().encode(env.COUPON_SECRET), { name: 'HMAC', hash: 'SHA-256' }, false, ['sign']);
  return b64u(new Uint8Array(await crypto.subtle.sign('HMAC', k, new TextEncoder().encode(body)))).slice(0, 24);
}
async function issueCoupon(env, product, orderId) {
  if (!env.COUPON_SECRET) return null;
  const rate = 40; // 누구나 같은 할인. 추첨하지 않는다(2026-12-31)
  const exp = new Date(Date.now() + 90 * 864e5).toISOString().slice(0, 10); // 90일
  const body = b64u(new TextEncoder().encode(JSON.stringify({ r: rate, p: product, e: exp, o: orderId.slice(-12) })));
  return { code: body + '.' + (await sign(env, body)), rate, exp, from: product };
}
// 낸 값 빼주기 쿠폰: 결제가 끝난 1만 원 안팎 맞춤 상품에 줌
async function issueUp(env, product, d) {
  const b = env.COUPON_SECRET && env.DB ? upBody(product, priceOf(product), couponOk(product), d) : null; if (!b) return null;
  const body = b64u(new TextEncoder().encode(JSON.stringify(b)));
  return { code: body + '.' + (await sign(env, body)), won: b.w, exp: b.e, from: product };
}
async function readCoupon(env, code) {
  if (!env.COUPON_SECRET || typeof code !== 'string' || code.length > 700) return null;
  const [body, sig] = code.split('.');
  if (!body || !sig || (await sign(env, body)) !== sig) return null;
  try { const c = JSON.parse(new TextDecoder().decode(unb64u(body))); return c; } catch (e) { return null; }
}
const couponPrice = (price, rate) => Math.round(price * (100 - rate) / 100 / 10) * 10;
const ALLOW_ORIGINS = ['https://www.gipax.kr', 'https://gipax.kr', 'https://formmall.kr', 'https://www.formmall.kr'];

function cors(origin) {
  const o = ALLOW_ORIGINS.includes(origin) ? origin : ALLOW_ORIGINS[0];
  return { 'Access-Control-Allow-Origin': o, 'Access-Control-Allow-Methods': 'POST, OPTIONS', 'Access-Control-Allow-Headers': 'Content-Type, Authorization', 'Vary': 'Origin' };
}
function json(body, status, origin) {
  return new Response(JSON.stringify(body), { status, headers: { 'Content-Type': 'application/json; charset=utf-8', ...cors(origin) } });
}

// ── 작은 홈 이용권 ── 코드·가격·기한 규칙은 pay/gpx-home.js 한 곳에 있음
const H = globalThis.GPXHOME;
const GG = globalThis.GPXGLOBAL;
const priceOf = (id) => (Object.hasOwn(PRICES, id) ? PRICES[id] : H.price(id) || GG.price(id));
// 출고 검사 100가지를 통과해 OK 사인을 받은 상품만 승인합니다. 목록은 pay/release.json(ops/release100/sign.py 가 씁니다). 목록을 읽지 못하면 승인하지 않습니다
async function released(...ids) {
  try { const r = await fetch('https://www.gipax.kr/pay/release.json', { cf: { cacheTtl: 60, cacheEverything: true } }), d = r.ok ? await r.json() : {}; const L = [].concat(d.ok || [], d.trial || []); return ids.every((x) => L.includes(x) || (d.pass === true && !!H.item(x))); } catch (e) { return false; }
}
// ── 장바구니(2026-12-28) ── 주문번호 GPX-CART-<상품 목록 지문 24자>-<시간+난수>. 지문은 정렬한 상품 코드의 SHA-256 앞부분이라, 결제한 뒤 목록을 바꿔치기할 수 없습니다.
//    작은 앱 이용권도 함께 살 수 있고(2026-12-30), 쿠폰은 장바구니에 쓰지 않습니다
const CART = /^GPX-CART-([0-9a-f]{24})-([a-z0-9]{10,})$/;
async function cartOf(orderId, items) {
  const m = CART.exec(orderId || '');
  if (!m || !Array.isArray(items) || !items.length || items.length > 20 || !items.every((x) => typeof x === 'string' && /^[A-Z0-9-]{3,40}$/.test(x)) || new Set(items).size !== items.length) return null;
  const ids = [...items].sort(), h = new Uint8Array(await crypto.subtle.digest('SHA-256', new TextEncoder().encode(ids.join(','))));
  if (Array.from(h, (x) => x.toString(16).padStart(2, '0')).join('').slice(0, 24) !== m[1]) return null;
  if (ids.some((x) => !priceOf(x))) return null;
  return { ids, price: ids.reduce((a, x) => a + priceOf(x), 0) };
}
const inside = (ids) => [...new Set(ids.flatMap((x) => (Object.hasOwn(BUNDLE, x) ? BUNDLE[x] : [x])))]; // 묶음은 안에 든 상품으로 풀고, 겹치는 파일은 한 번만
const dlKeys = async (env, ids) => (await Promise.all(inside(ids).map((x) => dlKey(env, x)))).filter(Boolean);
const isKit = (id) => Object.hasOwn(BUNDLE, id);
const passesOf = (ids, at) => ids.map((x) => passOf(x, at)).filter(Boolean);
const passOf = (product, at) => { const u = H.until(product, at); return u ? { product, until: u } : null; };
// 토스에 다시 물어 결제가 끝난 주문인지 확인
async function ask(env, paymentKey) {
  const q = await fetch('https://api.tosspayments.com/v1/payments/' + encodeURIComponent(paymentKey), { headers: { 'Authorization': 'Basic ' + btoa(env.TOSS_SECRET_KEY + ':') } });
  return q.ok ? q.json() : null;
}
async function paid(env, o) {
  const c = await cartOf(o.orderId, o.items), m = c ? [0, 'CART'] : /^GPX-([A-Z0-9-]+)-([a-z0-9]{10,})$/.exec(o.orderId || ''), won = c ? c.price : m && priceOf(m[1]);
  if (!m || !won || typeof o.paymentKey !== 'string' || !env.TOSS_SECRET_KEY) return { error: '주문을 찾지 못했습니다.' };
  const d = await ask(env, o.paymentKey);
  if (!d || d.orderId !== o.orderId) return { error: '주문을 찾지 못했습니다.' };
  if (d.status !== 'DONE') return { error: '결제가 끝나면 쿠폰을 드립니다.', status: d.status };
  return { orderId: o.orderId, product: m[1], price: won, at: d.approvedAt, ids: c ? c.ids : null };
}
// 토스 웹훅: 결제가 모두 취소되면 쓰지 않은 쿠폰을 거둠. 내용은 믿지 않고 토스에 다시 물음
async function hook(request, env) {
  try {
    const d = (await request.json()).data || {};
    if (env.DB && env.TOSS_SECRET_KEY && typeof d.paymentKey === 'string') { const x = await ask(env, d.paymentKey); if (x && x.status === 'CANCELED') { await revoke(env, x.orderId); await release(env, x.orderId); } }
  } catch (e) { return new Response('retry', { status: 500 }); }
  return new Response('ok');
}

export default {
  async fetch(request, env) {
    const origin = request.headers.get('Origin') || '';
    if (request.method === 'OPTIONS') return new Response(null, { status: 204, headers: cors(origin) });
    const path = new URL(request.url).pathname;
    if (request.method === 'GET' && path.startsWith('/auth/') && env.DB && env.MEMBER_SECRET) return signIn(request, env);
    if (path === '/hook' && request.method === 'POST') return hook(request, env);
    if (request.method !== 'POST') return json({ message: '허용되지 않은 요청입니다.' }, 405, origin);
    if (!ALLOW_ORIGINS.includes(origin)) return json({ message: '허용되지 않은 출처입니다.' }, 403, origin);

    let b;
    try { b = await request.json(); } catch { return json({ message: '요청 형식이 올바르지 않습니다.' }, 400, origin); }
    b = b || {};
    if (env.DB && env.MEMBER_SECRET) {
      const m = await member(path, b, request, env, { forms: FORMS, scopes: SCOPES, payment: (o) => paid(env, o) });
      if (m) return json(m[0], m[1], origin);
    }
    if (path === '/pass') {
      // 이용권 확인: 토스에 결제 상태를 다시 물어 끝난 결제만 열어 줌. 환불하면 닫힘
      const o = await paid(env, b);
      if (o.error) return json({ message: o.status ? '입금이 끝나면 열립니다.' : '이용권을 찾지 못했습니다.', status: o.status }, 409, origin);
      if (o.ids) { const L = passesOf(o.ids, o.at); return L.length ? json({ ok: true, passes: L }, 200, origin) : json({ message: '이용권을 찾지 못했습니다.' }, 404, origin); }
      const p = passOf(o.product, o.at);
      return p ? json({ ok: true, pass: p }, 200, origin) : json({ message: '이용권을 찾지 못했습니다.' }, 404, origin);
    }
    if (path === '/cp') {
      // 결제하기 전에 쿠폰을 쓸 수 있는지와 금액을 알려 줌. 쿠폰을 쓰지는 않음
      const p = typeof b.id === 'string' ? priceOf(b.id) : 0, code = typeof b.code === 'string' ? b.code.trim() : '';
      if (!p || !code) return json({ message: '쿠폰 코드를 확인해 주세요.' }, 400, origin);
      const x = await readCut({ env, request, code, id: b.id, price: p, file: couponOk(b.id), orderId: '', read: readCoupon, ask });
      if (!x || x.message) return json({ message: x ? x.message : '쿠폰 코드를 확인해 주세요.' }, 400, origin);
      if (x.use.kind !== 'org' && await spent(env, x.use, '')) return json({ message: '이미 사용한 쿠폰입니다.' }, 400, origin);
      return json({ ok: true, kind: x.use.kind, cut: x.cut, pay: p - x.cut, name: x.name || '', exp: x.exp || '' }, 200, origin);
    }
    if (path !== '/' && path !== '/dl') return json({ message: '없는 주소입니다.' }, 404, origin);
    const { paymentKey, orderId, amount } = b;
    if (typeof paymentKey !== 'string' || typeof orderId !== 'string' || !Number.isInteger(amount)) return json({ message: '결제 정보가 부족합니다.' }, 400, origin);

    // 주문번호 형식: GPX-<상품ID>-<시간+난수>
    const m = /^GPX-([A-Z0-9-]+)-([a-z0-9]{10,})$/.exec(orderId);
    const cart = await cartOf(orderId, b.items);
    const price = cart ? cart.price : m ? priceOf(m[1]) : undefined;
    let cp = null, cut = null;
    if (b.coupon && m && !cart && price) {
      cut = await readCut({ env, request, code: String(b.coupon), id: m[1], price, file: couponOk(m[1]), orderId, read: readCoupon, ask, re: path === '/dl' });
      if (cut && cut.message) return json({ message: cut.message }, 400, origin);
    }
    if (b.coupon && !cut) {
      if (!m || !couponOk(m[1])) return json({ message: '할인 쿠폰은 내려받는 상품에만 쓸 수 있습니다.' }, 400, origin);
      cp = await readCoupon(env, b.coupon);
      const today = new Date().toISOString().slice(0, 10);
      if (!cp || cp.e < today || cp.p === (m && m[1]) || cp.r !== 40) return json({ message: '쿠폰을 쓸 수 없습니다. (기간 만료·같은 상품·잘못된 쿠폰)' }, 400, origin);
      if (path !== '/dl' && env.COUPONS && await env.COUPONS.get(b.coupon.split('.')[1])) return json({ message: '이미 사용한 쿠폰입니다.' }, 400, origin);
    }
    if (!price || (cut ? price - cut.cut : cp ? couponPrice(price, cp.r) : price) !== amount) return json({ message: '결제 금액이 상품 가격과 다릅니다.' }, 400, origin);
    if (!env.TOSS_SECRET_KEY) return json({ message: '승인 서버 설정이 끝나지 않았습니다.' }, 503, origin);
    const auth = 'Basic ' + btoa(env.TOSS_SECRET_KEY + ':');

    if (path === '/dl') {
      // 다시 내려받기: 결제 상태를 토스페이먼츠에서 다시 조회해 완료된 결제만 열쇠를 줌
      const q = await fetch('https://api.tosspayments.com/v1/payments/' + encodeURIComponent(paymentKey), { headers: { 'Authorization': auth } });
      const d = await q.json().catch(() => ({}));
      if (!q.ok || d.orderId !== orderId || d.totalAmount !== amount) return json({ message: '결제 내역을 찾지 못했습니다.' }, 404, origin);
      if (d.status !== 'DONE') return json({ message: '입금(결제)이 끝나면 내려받을 수 있습니다.', status: d.status }, 409, origin);
      return json(cart ? { ok: true, status: d.status, dls: await dlKeys(env, cart.ids), passes: passesOf(cart.ids, d.approvedAt) } : isKit(m[1]) ? { ok: true, dls: await dlKeys(env, [m[1]]), up: await issueUp(env, m[1], d) } : { ok: true, status: d.status, dl: await dlKey(env, m[1]), pass: passOf(m[1], d.approvedAt), up: await issueUp(env, m[1], d) }, 200, origin);
    }

    if (!(await released(...(cart ? cart.ids : [m[1]])))) return json({ message: '아직 판매를 시작하지 않은 상품입니다. 결제되지 않았습니다.' }, 409, origin);
    // 쿠폰을 먼저 잡아 두고 승인함. 승인이 실패하면 풀어 줌
    const use = cut ? cut.use : cp && env.DB ? { id: 'pct:' + b.coupon.split('.')[1], kind: 'pct', name: '' } : null;
    const held = use ? await hold(env, use, { orderId, product: m[1], amount, cut: price - amount }) : 'none';
    if (!held) return json({ message: '이미 사용한 쿠폰입니다.' }, 400, origin);
    const r = await fetch('https://api.tosspayments.com/v1/payments/confirm', {
      method: 'POST',
      headers: { 'Authorization': auth, 'Content-Type': 'application/json' },
      body: JSON.stringify({ paymentKey, orderId, amount })
    });
    const data = await r.json().catch(() => ({}));
    if (!r.ok && held === 'new' && data.code !== 'ALREADY_PROCESSED_PAYMENT') await release(env, orderId);
    if (!r.ok) return json({ message: data.message || '결제 승인에 실패했습니다.', code: data.code }, r.status, origin);
    if (cp && env.COUPONS) await env.COUPONS.put(b.coupon.split('.')[1], orderId, { expirationTtl: 60 * 60 * 24 * 120 });
    const coupon = data.status === 'DONE' && (cart || !(H.item(m[1]) || {}).low) ? await issueCoupon(env, cart ? 'CART' : m[1], orderId) : null;
    // 회원이면 무료 서식 쿠폰을 바로 넣어 줌. 여기서 실패해도 결제는 끝난 것이므로 회원 화면에서 다시 받게 함
    let given = 0;
    if (data.status === 'DONE') try { const uh = await who(request, env); if (uh) given = Math.max(0, await grant(env, uh, orderId, cart ? 'CART' : m[1], price)); } catch (e) {}
    return json({ ok: true, given, orderId: data.orderId, method: data.method, status: data.status, totalAmount: data.totalAmount,
      ...(cart || isKit(m[1]) ? { dls: data.status === 'DONE' ? await dlKeys(env, cart ? cart.ids : [m[1]]) : [] } : {}),
      ...(cart ? { passes: data.status === 'DONE' ? passesOf(cart.ids, data.approvedAt) : [] } : {}),
      dl: data.status === 'DONE' && !cart ? await dlKey(env, m[1]) : null, pass: data.status === 'DONE' && !cart ? passOf(m[1], data.approvedAt) : null, coupon, up: cart ? null : await issueUp(env, m[1], { ...data, paymentKey }) }, 200, origin);
  }
};
