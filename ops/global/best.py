"""GIPAX ORBIT 24 '홈 200' 위 붉은 상자 둘 (2026-12-28 08:08 대표 지시): 한국 앱이 세계에서 인정받는 10가지 이유, 분야별 묶음 상품 20가지 강점.
이유의 숫자는 2026-12-28 에 원문을 확인한 것만 쓴다. 값은 200/find.json 과 ops/global/price.json 에서 읽어 저절로 맞는다. 상품을 바꾸려면 PK 만 고친다"""
import json,os,html
O=os.path.dirname(os.path.abspath(__file__));R=os.path.dirname(os.path.dirname(O));e=html.escape
WHY=[('유엔 전자정부 평가 194개국 가운데 1위','2026년 평가에서 194개국 가운데 1위에 올랐습니다. 12년 만에 되찾은 자리입니다.','유엔 전자정부 조사 2026','https://www.un.org/sustainabledevelopment/blog/2026/11/e-government-survey-2026-press-release/'),
('OECD 디지털정부 평가 1위','2025년 평가 점수가 0.95점입니다. 회원국 평균은 0.70점입니다.','OECD 디지털정부 지수 2025','https://www.oecd.org/en/publications/digital-government-outlook-2026_d46c0555-en/korea_b1d86283-en.html'),
('공공 데이터를 넓게 여는 나라','OECD 데이터 개방 평가 0.95점으로, 회원국 평균 0.53점을 크게 웃돕니다.','OECD 데이터 개방 지수 2025','https://www.oecd.org/en/publications/digital-government-outlook-2026_d46c0555-en/korea_b1d86283-en.html'),
('세계 혁신지수 4위, 아시아 1위','세계지식재산기구가 139개 나라와 지역을 견준 2026년 결과입니다.','WIPO 세계 혁신지수 2026','https://www.wipo.int/pressroom/en/articles/2026/article_0014.html'),
('나라 밖에서 더 많이 받는 앱','2025년 구글플레이에서 한국 앱을 해외에서 18억 번 내려받았습니다. 국내 7억 3,000만 번의 약 2.5배입니다.','퍼블릭 퍼스트 보고서, 구글코리아 인용','https://www.koreatimes.co.kr/business/20260805/global-downloads-of-korean-apps-reach-18-bil-in-2025-report'),
('인구가 많은 나라에서 통하는 앱','인도 3억 6,500만 번, 인도네시아 1억 3,100만 번, 브라질 1억 2,300만 번 내려받았습니다.','퍼블릭 퍼스트 보고서, 2025년','https://www.koreatimes.co.kr/business/20260805/global-downloads-of-korean-apps-reach-18-bil-in-2025-report'),
('개발자 76%가 여러 나라에 진출','애플 앱스토어의 한국 개발자 100곳 가운데 76곳꼴로 여러 나라에서 앱을 내려받았습니다.','애플 앱스토어 연구, 2025년','https://www.koreatimes.co.kr/business/companies/20260806/korean-app-store-spending-topped-268-bil-in-2025-apple'),
('평균 30개 해외 시장에서 매출','해외 매출이 있는 앱스토어 한국 개발자는 평균 30개 해외 시장에서 돈을 벌었습니다.','애플 앱스토어 연구, 2025년','https://www.koreatimes.co.kr/business/companies/20260806/korean-app-store-spending-topped-268-bil-in-2025-apple'),
('모바일 게임 내려받기의 92%가 해외','한국 게임 회사의 앱 내 결제 매출도 49%가 해외에서 나옵니다.','센서타워 2026년 한국 게임 시장 보고서','https://www.pocketgamer.biz/report-south-koreas-mobile-game-downloads-fall-28-as-revenue-holds-near-5bn/'),
('150개가 넘는 나라에서 보는 웹툰','한국에서 시작한 웹툰 서비스를 한 달에 약 1억 4,500만 명이 씁니다.','웹툰 엔터테인먼트 투자자 자료, 2026년 3월','https://ir.webtoon.com')]
NOTE='한국 앱과 디지털 정부 전체를 두고 나온 조사 결과이며, 지팍스 상품이 받은 평가는 아닙니다.'
# (분야, 묶음 이름, 강점, 상품 코드 또는 GC 번호, 주소. 빈 주소는 상품표의 주소)
PK=[('자치단체','자치단체 앱 묶음','주민 안내와 부서 업무를 나눈 전문 앱 100개를 무료 앱 100개와 함께 엽니다.',6,'/city/'),
('도서관','도서관 앱 묶음','도서관 일에 맞춘 전문 앱 100개라 사서가 바로 골라 씁니다.',7,'/libapp/'),
('대학','대학 앱 묶음','학생 안내부터 부서 일까지 대학에 맞춘 전문 앱 100개를 담았습니다.',8,'/univ/'),
('협회와 중소기업','중소기업 앱 묶음','협회가 한 번 들이면 회원사가 함께 쓸 수 있는 전문 앱 100개입니다.',9,'/sme/'),
('해외 기관','나라 맞춤 앱 묶음','그 나라 사정에 맞춘 현지 앱 100개를 더합니다.',10,'#com'),
('직원 관리','직원 서류 한 벌','근로계약서, 임금명세서, 주휴, 연차, 퇴직금을 한곳에서 끝냅니다.','','/biz/#p6'),
('채용','첫 직원 뽑기 묶음','계약서 준비부터 신입 30일 정착까지 순서대로 따라 합니다.','','/biz/#p7'),
('급여','급여 서류 묶음 10종','급여 담당자가 달마다 쓰는 서류 10가지를 한 번에 갖춥니다.','','/payslip/#price'),
('현장 안전','협력사 안전 서류 묶음','협력사 100곳까지 위험성평가, 작업 전 점검, 교육 기록 서식을 똑같이 맞춥니다.','','/safepack/'),
('하도급','하도급 서류 묶음','협력사 100곳까지 계약 점검표와 단가 조정 글, 돈 받을 날을 함께 챙깁니다.','','/subpack/'),
('작은 회사 경영','올인원 3종 1년','인사, 세무, 안전을 따로 살 때의 250,690원보다 싸게 묶었습니다.','ALL-CEO3',''),
('법률과 미수금','올인원 5종 1년','법률 서식과 받을 돈 관리까지 더해 따로 살 때의 488,590원보다 쌉니다.','ALL-CEO6',''),
('수출과 입찰','수출과 입찰 첫걸음 묶음','첫 바이어 준비표, 입찰 준비표, 정부 바우처 찾기를 한 벌로 묶었습니다.','','/biz/#p10'),
('뷰티 수출','수출 시작 패키지','수출 가능성을 먼저 살핀 뒤 해외몰 1곳 입점 서류까지 준비합니다.','KB-START',''),
('아파트 관리','관리사무소 안내문 묶음','층간소음과 누수 안내, 입주민 답장, 회의록까지 바로 고쳐 씁니다.','','/biz/#p17'),
('복지 단체','복지 단체 신청 글 묶음','사회보장 44가지를 찾고 신청 글까지 이어서 만듭니다.','','/biz/#p18'),
('돌봄 시설','돌봄 시설 서류 묶음','운영 서류와 지원 기준 점검, 보호자 안내 글을 함께 관리합니다.','','/biz/#p19'),
('모임과 단체','모임 운영 서식 묶음','회칙, 회의록, 회비 장부를 갖춰 총무가 바뀌어도 이어집니다.','','/biz/#p20'),
('학교와 졸업생','졸업 예정자 첫 계약 묶음','학생 500명까지 첫 근로계약서와 월급 확인법을 익힙니다.','','/biz/#p27'),
('온라인 판매','온라인 판매 시작 묶음 10종','통신판매업 신고부터 판매 준비까지 필요한 서류 10가지입니다.','','/mailorder/#price')]
def items():
    P=json.load(open(R+'/200/find.json',encoding='utf8'))['p'];C={p[0]:p for p in P};U={p[5]:p for p in P};j=json.load(open(O+'/price.json'));g=j['pk']+j['pk2'];o=[]
    for f,n,s,k,u in PK:
        if isinstance(k,int):o.append((f,n,s,round(g[k-1]*1.1),u));continue
        p=C[k] if k else U[u];assert k or p[1]==n,(n,p[1]);o.append((f,n,s,p[3],p[5]))
    assert len(o)==20 and len(WHY)==10;return o
def section():
    w=''.join(f'<li><b>{e(t)}</b><span>{e(d)}</span><a href="{e(u)}" target="_blank" rel="noopener">{e(s)}</a></li>' for t,d,s,u in WHY)
    p=''.join(f'<li><a href="{u}"><small>{e(f)}</small><b>{e(n)}</b><span>{e(s)}</span><strong class="nw">{v:,}원</strong></a></li>' for f,n,s,v,u in items())
    return f'''<section class="k" id="why"><div class="w"><div class="rb"><h2>한국 앱이 세계에서 인정받는 10가지 이유</h2><ol class="rw">{w}</ol><p class="rn">{NOTE}</p></div>
<div class="rb" id="pack"><h2>전문 분야별로 특화한 묶음 상품 20가지 강점</h2><ol class="rp">{p}</ol><p class="rn">부가세를 더한 값입니다. 앱 묶음은 기관 한 곳의 1년 값이고, 주문을 확인한 뒤 만들어 엽니다. 나머지 이용 조건은 상품마다 다르니 눌러서 확인해 주세요.</p></div></div></section>'''
