#!/usr/bin/env python3
"""안전도움(SAFETY) gipax.kr/safety 페이지 생성 — 상품 목록은 P, 스타일은 인사도움 공통 틀."""
import os,html,json,sys
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from guide import guide_html,extra_html
GUIDE=guide_html()+extra_html()
HERE=os.path.dirname(os.path.abspath(__file__)); ROOT=os.path.dirname(os.path.dirname(HERE))
E=html.escape
CSS=open(os.path.join(HERE,'style.css'),encoding='utf-8').read()
P=[('SAFE-RISK','업종별 위험성평가 서식 묶음',19900,'제조·음식점·건설·물류·사무실·미용 등 업종별 위험요인 예시와 3단계·체크리스트 서식(DOCX·엑셀)'),
 ('SAFE-SYSTEM','안전보건관리체계 9대 조치 문서 세트',39000,'경영방침·목표, 예산, 유해위험 확인 절차, 의견 청취, 비상 대응, 도급 기준까지 9가지 조치 서식과 작성 예시'),
 ('SAFE-MANUAL','중대재해 대비 비상 대응 매뉴얼 세트',19900,'추락·끼임·화재·질식 상황별 대응 순서, 비상 연락망, 훈련 기록지'),
 ('SAFE-EDU','안전보건교육 일지·교안 묶음',14900,'정기·채용 시·작업 변경 교육 일지와 업종별 교안, 서명부'),
 ('SAFE-TBM','작업 전 안전점검 회의(TBM) 일지·카드 묶음',9900,'매일 쓰는 TBM 일지, 위험요인 카드, 외국인 직원용 4개 언어 안내'),
 ('SAFE-SUB','도급·용역 안전 평가표·계약 부속 서식',14900,'협력업체 안전관리 능력 평가표, 안전보건 협의 기록, 계약서에 붙이는 안전 조항 예시'),
 ('SAFE-PPE','보호구 지급 대장·점검표',9900,'보호구 지급·교체 대장, 기계·설비 일일 점검표, 정리정돈 점검표'),
 ('SAFE-CHECK','반기 점검 보고서 서식(대표 보고용)',14900,'9대 조치 이행 점검을 반기마다 정리하는 보고서 서식과 작성 예시'),
 ('SAFE-YEAR','안전도움 연간 이용권',99000,'서식 전부와 법령 개정 반영 업데이트 1년, 반기 점검 일정 안내'),
 ('SAFE-PRO','안전도움 PRO 이용권',149000,'연간 이용권에 업종 맞춤 위험성평가 작성 지원 2회(사업장이 보낸 자료 기준, 현장 방문·대행 제외)')]
won=lambda n:format(n,',')+'원'
shop=''.join(f'<li class="pc"><b>{E(n)}</b><p>{E(d)}</p><div class="pp"><strong>{won(p)}</strong><small>부가세 별도 · 결제 {won(round(p*1.1))}</small></div><a class="pbtn" href="https://www.gipax.kr/pay/#{i}">결제 센터에서 보기</a></li>' for i,n,p,d in P)
DUTY=[('목표·경영방침','안전·보건에 관한 목표와 경영방침을 정하고 직원에게 알렸다'),
 ('전담 조직','상시근로자 500명 이상 등 일정 규모 이상에만 해당 — 작은 회사는 대부분 해당 없음'),
 ('유해·위험요인 확인·개선','위험요인을 찾고 고치는 절차가 있고 반기 1회 이상 점검한다(위험성평가로 할 수 있음)'),
 ('예산','안전 인력·시설·장비·보호구에 쓸 예산을 정하고 그대로 썼다'),
 ('책임자 권한·평가','현장 책임자에게 권한과 예산을 주고 반기 1회 이상 일을 평가한다'),
 ('안전 인력 배치','법이 정한 안전관리자 등을 두었거나 위탁했고, 겸직이면 일할 시간을 보장한다'),
 ('직원 의견 청취','직원 의견을 듣는 절차가 있고 반기 1회 이상 점검·개선한다'),
 ('비상 대응 매뉴얼','작업 중지·대피·구호·추가 피해 방지 매뉴얼이 있고 반기 1회 이상 점검한다'),
 ('도급·용역 기준','일을 맡길 때 업체의 안전 능력을 보는 기준·절차가 있고 반기 1회 이상 점검한다')]
duty=''.join(f'<li data-i="{k}"><div><b>{k+1}. {E(a)}</b><span>{E(b)}</span></div><div class="yn" role="group" aria-label="{E(a)}"><button type="button" data-v="2">했다</button><button type="button" data-v="1">일부</button><button type="button" data-v="0">아직</button></div></li>' for k,(a,b) in enumerate(DUTY))
# 업종별 위험요인 예시 — 일반적인 작업 위험(안전보건공단 자료의 3대 사고유형: 추락·끼임·부딪힘 중심)
EX={'제조':[('기계 가공','회전부에 손·옷이 말려 들어감','끼임','방호 덮개 설치, 정비 때 전원 차단·잠금 표시'),('지게차 운반','지게차와 보행자 충돌','부딪힘','보행 통로 분리, 후방 경보·유도자 배치'),('원료 투입','높은 투입구 작업 중 떨어짐','추락','안전난간·작업발판 설치'),('제품 적재','적재물이 무너져 깔림','물체에 맞음','적재 높이 제한, 결속 확인'),('세척','바닥 물기로 미끄러짐','넘어짐','배수·미끄럼 방지 매트, 정리정돈')],
 '음식점':[('조리','뜨거운 기름·물에 데임','화상','긴 장갑·앞치마, 기름 교체 순서 지키기'),('칼 작업','칼에 베임','베임','칼 보관대, 베임 방지 장갑'),('주방 바닥','물기·기름에 미끄러짐','넘어짐','미끄럼 방지 신발·매트, 즉시 닦기'),('가스 사용','가스 누출·화재','화재·폭발','누출 경보기, 사용 후 중간 밸브 잠금'),('식자재 운반','무거운 상자 들다 허리 다침','근골격계','대차 사용, 2인 운반')],
 '건설·인테리어':[('사다리 작업','사다리에서 떨어짐','추락','A형 사다리 아웃트리거, 2인 1조, 최상부 발판 사용 금지'),('비계·발판','발판 틈·난간 없음','추락','안전난간·발판 고정, 안전대 걸기'),('개구부','바닥 구멍에 빠짐','추락','덮개 고정·표지'),('전동 공구','절단기에 베임·감전','베임·감전','누전 차단기, 덮개 확인'),('자재 양중','자재가 떨어져 맞음','물체에 맞음','하부 출입 통제, 결속 확인')],
 '물류·창고':[('지게차','지게차 전도·보행자 충돌','부딪힘','제한 속도, 보행 통로, 좌석 안전띠'),('랙 적재','높은 랙에서 물건 떨어짐','물체에 맞음','적재 하중 표시, 무거운 물건은 아래 칸'),('상하차','차량 이동 중 끼임','끼임','고임목, 상하차 중 시동 끄기'),('컨베이어','벨트에 손이 말림','끼임','비상 정지 스위치, 덮개'),('반복 운반','허리·어깨 통증','근골격계','운반 보조 기구, 작업 교대')],
 '사무실':[('전기·멀티탭','문어발 배선 과열·화재','화재','정격 용량 확인, 사용 후 끄기'),('통로','전선·상자에 걸려 넘어짐','넘어짐','통로 정리, 전선 덮개'),('장시간 컴퓨터','목·허리·손목 통증','근골격계','모니터 높이 조절, 50분마다 휴식'),('계단','계단에서 미끄러짐','넘어짐','미끄럼 방지 테이프, 난간 잡기'),('비상구','비상구 앞 물건 적치','대피 지연','비상구 앞 비우기, 대피도 게시')],
 '미용·서비스':[('열기구','고데기·드라이어에 데임','화상','거치대 사용, 사용 후 전원 끄기'),('약제','염색·펌 약제가 눈·피부에 닿음','화학물질','보호 장갑, 물질안전보건자료 비치, 환기'),('가위·면도','가위·면도날에 베임','베임','사용 후 날 덮개, 전용 폐기통'),('바닥','머리카락·물기에 미끄러짐','넘어짐','즉시 쓸고 닦기'),('오래 서서 일함','다리·허리 통증','근골격계','피로 방지 매트, 교대 휴식')]}
INDS=list(EX)
TBML={'ko':('한국어',['오늘 작업과 위험한 곳을 함께 확인합니다.','보호구를 바르게 착용했는지 서로 확인합니다.','위험하면 작업을 멈추고 바로 알려 주세요.','몸이 아프거나 피곤하면 미리 말해 주세요.']),
 'en':('English',["Let's check today's work and the dangerous spots together.",'Check each other that protective equipment is worn correctly.','If it is dangerous, stop work and tell us right away.','If you feel sick or tired, please tell us before starting.']),
 'vi':('Tiếng Việt',['Chúng ta cùng kiểm tra công việc hôm nay và những chỗ nguy hiểm.','Kiểm tra cho nhau xem đã đeo đồ bảo hộ đúng cách chưa.','Nếu nguy hiểm, hãy dừng việc và báo ngay.','Nếu thấy mệt hoặc không khỏe, hãy nói trước khi làm.']),
 'zh':('中文',['我们一起确认今天的工作和危险的地方。','互相检查是否正确佩戴防护用品。','如果有危险，请停止作业并立即报告。','如果身体不舒服或疲劳，请在开始前告知。']),
 'th':('ไทย',['มาตรวจสอบงานวันนี้และจุดที่อันตรายด้วยกัน','ตรวจสอบกันว่าสวมอุปกรณ์ป้องกันถูกต้อง','ถ้าอันตราย ให้หยุดงานและแจ้งทันที','ถ้ารู้สึกไม่สบายหรือเหนื่อย กรุณาแจ้งก่อนเริ่มงาน'])}
DATA=json.dumps({'EX':EX,'TBM':TBML},ensure_ascii=False)
H=f'''<!doctype html>
<html lang="ko">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>안전도움 — 중대재해처벌법·위험성평가, 작은 회사 안전 도구 | GIP</title>
<meta name="description" content="직원 5명 이상이면 중대재해처벌법 대상입니다. 적용 진단, 9대 조치 점검, 위험성평가 작성, 작업 전 안전점검 회의 일지, 교육 시간 계산까지 무료로 바로 씁니다.">
<meta property="og:type" content="website">
<meta property="og:title" content="안전도움 — 직원 5명부터 중대재해처벌법 대상">
<meta property="og:description" content="적용 진단·9대 조치 점검·위험성평가·TBM 일지·교육 시간 계산을 무료로.">
<meta property="og:url" content="https://www.gipax.kr/safety/">
<meta property="og:image" content="https://www.gipax.kr/safety/mark-512.png">
<meta property="og:site_name" content="GIP 지팍스 오르빗">
<meta name="twitter:card" content="summary">
<meta name="theme-color" content="#0B192C">
<script type="application/ld+json">{json.dumps({"@context":"https://schema.org","@type":"WebApplication","name":"안전도움","url":"https://www.gipax.kr/safety/","applicationCategory":"BusinessApplication","operatingSystem":"Web","description":"중대재해처벌법 적용 진단, 안전보건관리체계 9대 조치 점검, 위험성평가 작성, TBM 일지, 안전보건교육 시간 계산까지 작은 회사 안전 도구.","inLanguage":"ko","isAccessibleForFree":True,"provider":{"@type":"Organization","name":"지팍스","url":"https://www.gipax.kr/","telephone":"02-783-3114"}},ensure_ascii=False)}</script>
<link rel="canonical" href="https://www.gipax.kr/safety/">
<link rel="icon" type="image/png" href="mark.png?v=2"><link rel="apple-touch-icon" href="mark-512.png?v=2">
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=IBM+Plex+Sans+KR:wght@400;500;600;700&display=swap">
<style>{CSS}
.hero{{background:linear-gradient(160deg,#0B192C,#16294A);color:#F8F9FA}}html body .hero p.sub{{color:#D3DCEA}}html body .hero .law{{color:#F4E3D6}}html body .hero .law b{{color:#FF9A5C}}.f[hidden]{{display:none!important}}.hero h1{{color:#fff}}.hero .sub{{color:#C9D3E3}}.hero .law{{background:rgba(226,93,25,.12);border-left:4px solid var(--gold);color:#F4E3D6}}.hero .btn{{background:var(--gold);color:#0B192C}}.hero .btn.line{{background:transparent;color:#fff;border-color:#E25D19}}
.diag{{background:#fff;color:var(--ink);border-radius:14px;border-top:6px solid var(--gold);padding:22px;box-shadow:0 18px 40px rgba(0,0,0,.25)}}.diag h2{{margin:0 0 10px;font-size:21px}}
.res{{margin-top:14px;padding:14px;border-radius:10px;background:var(--soft)}}.res b.big2{{display:block;font-size:22px;margin-bottom:4px}}.res.yes{{background:#FFF4DE;border-left:5px solid var(--gold)}}.res.no{{background:#EAF6EE;border-left:5px solid #2F855A}}
.duty{{list-style:none;padding:0;margin:18px 0 0;display:grid;gap:8px}}.duty li{{display:grid;grid-template-columns:minmax(0,1fr) auto;gap:12px;align-items:center;background:#fff;border:1px solid var(--rule);border-radius:10px;padding:12px 14px}}.duty li span{{display:block;font-size:14px;color:var(--sub)}}.duty li.na{{opacity:.6}}
.yn{{display:flex;gap:4px}}.yn button{{font:inherit;font-size:14px;padding:6px 10px;border:1px solid var(--rule);background:#fff;border-radius:8px;cursor:pointer}}.yn button[aria-pressed="true"]{{background:var(--ink);color:#fff;border-color:var(--ink)}}
.meter{{height:14px;background:var(--soft);border-radius:99px;overflow:hidden;margin:10px 0}}.meter i{{display:block;height:100%;background:linear-gradient(90deg,#E25D19,#2F855A);width:0}}
.rk{{width:100%;border-collapse:collapse;font-size:14px;background:#fff}}.rk th,.rk td{{border:1px solid var(--rule);padding:6px;vertical-align:top}}.rk th{{background:var(--ink);color:#fff;font-weight:600}}.rk input,.rk select,.rk textarea{{width:100%;min-width:0;font:inherit;font-size:13.5px;border:1px solid transparent;background:transparent;padding:4px}}.rk input:focus,.rk select:focus,.rk textarea:focus{{border-color:var(--gold);background:#FFFBF2}}
.rk tr.L-고 td:first-child{{box-shadow:inset 5px 0 0 #C53030}}.rk tr.L-중 td:first-child{{box-shadow:inset 5px 0 0 #E25D19}}.rk tr.L-저 td:first-child{{box-shadow:inset 5px 0 0 #2F855A}}
.tw{{overflow-x:auto;margin-top:12px;border-radius:10px}}.tw table{{min-width:880px}}
.sum{{display:flex;flex-wrap:wrap;gap:8px;margin:12px 0}}.sum span{{background:#fff;border:1px solid var(--rule);border-radius:999px;padding:4px 12px;font-size:14px}}
.cards3{{display:grid;grid-template-columns:repeat(auto-fit,minmax(min(100%,240px),1fr));gap:12px;margin-top:16px}}.cards3 > div{{background:#fff;border:1px solid var(--rule);border-top:5px solid var(--gold);border-radius:10px;padding:16px}}.cards3 h3{{margin:0 0 6px;font-size:18px}}.cards3 ul{{margin:0;padding-left:18px;font-size:14.5px}}
.steps{{counter-reset:s;list-style:none;padding:0;margin:16px 0 0;display:grid;gap:8px}}.steps li{{counter-increment:s;background:#fff;border:1px solid var(--rule);border-radius:10px;padding:12px 14px 12px 52px;position:relative}}.steps li:before{{content:counter(s);position:absolute;left:14px;top:12px;width:26px;height:26px;border-radius:50%;background:var(--ink);color:#fff;font-weight:700;display:flex;align-items:center;justify-content:center;font-size:14px}}
.tbm-out{{background:#fff;border:1px dashed var(--ink);border-radius:10px;padding:16px;white-space:pre-wrap;font-size:14.5px;margin-top:12px}}
.logl{{list-style:none;padding:0;margin:12px 0 0;display:grid;gap:6px}}.logl li{{background:#fff;border:1px solid var(--rule);border-radius:8px;padding:8px 12px;font-size:14px;display:flex;justify-content:space-between;gap:10px}}.logl li small{{color:var(--sub);white-space:nowrap}}
.sup{{display:grid;grid-template-columns:repeat(auto-fit,minmax(min(100%,250px),1fr));gap:12px;margin-top:16px}}.sup a{{display:block;background:#fff;border:1px solid var(--rule);border-left:6px solid var(--teal);border-radius:10px;padding:14px 16px;text-decoration:none;color:var(--ink)}}.sup a b{{display:block;font-size:17px}}.sup a span{{font-size:14px;color:var(--sub)}}
.hero .w>*{{min-width:0}}.hero h1,.hero p,.hero label{{overflow-wrap:anywhere}}input,select,textarea{{max-width:100%;min-width:0}}main label>input,main label>select{{width:100%}}.row2,.two-c{{grid-template-columns:repeat(auto-fit,minmax(min(100%,180px),1fr))}}.row2>*,.two-c>*{{min-width:0}}
@media(max-width:900px){{.hero .w{{grid-template-columns:minmax(0,1fr)!important}}}}@media(max-width:560px){{.duty li{{grid-template-columns:1fr}}}}
@media print{{header.top,.hero,.btns,#shop,#ask,#ci,.ft,.noprint{{display:none!important}}.s{{padding:8px 0}}}}
</style>
</head>
<body>
<a class="skip" href="#main">본문 바로가기</a>
<header class="top"><div class="w">
<a class="brand" href="#top" aria-label="안전도움 처음으로"><img src="mark.png?v=2" alt="" width="38" height="38"><span><b>안전도움</b><small>SAFETY DOUM</small></span></a>
<nav class="gnb" aria-label="주 메뉴"><a href="#top">적용 진단</a><a href="#duty">9대 조치</a><a href="#risk">위험성평가</a><a href="#tbm">TBM 일지</a><a href="#edu">교육 시간</a><a href="#accident">사고 대응</a><a href="#support">무료 지원</a><a href="#tips">꿀팁·대응 100</a><a href="#faq">자주 묻는 질문</a><a href="#shop">상품</a><a class="cta" href="#ask">무료 상담</a></nav>
</div></header>
<main id="main">
<section class="hero" id="top"><div class="w">
<div>
<h1>직원 5명부터,<br>중대재해처벌법<br>대상입니다</h1>
<p class="sub">우리 회사가 대상인지, 무엇부터 해야 하는지 1분이면 보입니다. 위험성평가와 작업 전 안전점검 회의 기록까지 이 화면에서 바로 만듭니다.</p>
<p class="law"><b>2024년 1월 27일부터 전면 적용.</b> 상시근로자 5명 이상인 개인사업주와 5~49명 법인 사업장, 공사금액 50억 원 미만 건설공사도 중대재해처벌법이 적용됩니다. 인원은 본사와 모든 사업장의 상시근로자를 합해 셉니다.</p>
<div class="btns"><a class="btn" href="#risk">위험성평가 만들기</a><a class="btn line" href="#duty">9대 조치 점검</a><a class="btn line" href="#shop">무료 2 · 유료 상품 10</a></div>
</div>
<div class="diag" id="apply" aria-label="적용 진단">
<h2>우리 회사 적용 진단</h2>
<div class="grid2">
<label class="f">상시근로자 수(본사+모든 사업장 합계)<input id="ap-n" inputmode="numeric" value="7"></label>
<label class="f">업종<select id="ap-ind"><option>제조</option><option>음식점</option><option value="건설">건설·인테리어</option><option>물류·창고</option><option>사무실</option><option>미용·서비스</option><option>기타</option></select></label>
<label class="f" id="ap-amt-w" hidden>공사금액(억 원)<input id="ap-amt" inputmode="decimal" value="10"></label>
<label class="f">사업 형태<select id="ap-type"><option value="p">개인사업자</option><option value="c">법인</option></select></label>
</div>
<div class="res" id="ap-res" role="status"></div>
</div>
</div></section>

<section class="s" id="duty"><div class="w">
<h2>안전보건관리체계 9대 조치 점검</h2>
<p class="lead">중대재해처벌법 시행령 제4조가 정한 9가지 조치입니다. 사고가 나면 이 조치마다 사고 전에 만든 기록이 있는지를 봅니다. 솔직하게 고르면 고칠 순서가 나옵니다.</p>
<div class="meter" aria-hidden="true"><i id="du-bar"></i></div>
<p><b id="du-score">0점</b> <span id="du-sum"></span></p>
<ul class="duty" id="du-list">{duty}</ul>
<div class="out" id="du-todo"></div>
<div class="btns noprint"><button class="btn" type="button" id="du-ics">반기 점검 일정 달력에 넣기</button><button class="btn line" type="button" id="du-save">점검 결과 기록함에 저장</button></div>
<p class="note">반기 1회 이상 점검 대상: 3·5·7·8·9호. 달력 파일(.ics)은 휴대폰·PC 달력에 바로 추가됩니다.</p>
</div></section>

<section class="s" id="risk"><div class="w">
<h2>위험성평가 바로 만들기</h2>
<p class="lead">2023년 개정된 고용노동부 위험성평가 지침은 숫자 계산 없이도 할 수 있게 위험성 수준 3단계(저·중·고) 판단법과 체크리스트법을 인정합니다. 업종을 고르면 흔한 위험요인 예시가 채워지고, 우리 현장에 맞게 고치면 됩니다.</p>
<div class="grid2 noprint">
<label class="f">업종 예시 불러오기<select id="rk-ind">{''.join(f'<option>{E(k)}</option>' for k in INDS)}</select></label>
<label class="f">평가 방법<select id="rk-m"><option value="3">위험성 수준 3단계(저·중·고)</option><option value="c">체크리스트(조치 됨/안 됨)</option></select></label>
<label class="f">사업장 이름<input id="rk-co" placeholder="예) 한빛식당"></label>
<label class="f">평가일<input id="rk-d" type="date"></label>
</div>
<div class="btns noprint"><button class="btn line" type="button" id="rk-load">예시 채우기</button><button class="btn line" type="button" id="rk-add">한 줄 추가</button></div>
<div class="sum" id="rk-sum"></div>
<div class="tw"><table class="rk"><thead><tr><th style="width:12%">작업</th><th style="width:20%">위험요인</th><th style="width:9%">사고 유형</th><th style="width:18%">현재 조치</th><th style="width:8%" id="rk-hl">위험성</th><th style="width:18%">개선 대책</th><th style="width:7%">담당</th><th style="width:10%">진행</th></tr></thead><tbody id="rk-b"></tbody></table></div>
<div class="btns noprint"><button class="btn" type="button" id="rk-print">인쇄·PDF</button><button class="btn line" type="button" id="rk-csv">엑셀(CSV) 내려받기</button><button class="btn line" type="button" id="rk-save">기록함에 저장</button><button class="btn line" type="button" id="rk-share">직원 공유 문구 복사</button></div>
<p class="note">진행 칸은 발견 → 조치 중 → 완료 → 재확인 순서로 바꿉니다. 결과는 3년간 보존해야 하며, 처음 평가는 사업장을 연 뒤 1개월 이내에 시작합니다. 평가에는 직원이 참여하고 결과를 함께 공유해야 합니다.</p>
</div></section>

<section class="s" id="tbm"><div class="w">
<h2>작업 전 안전점검 회의(TBM) 일지</h2>
<p class="lead">매일 작업 시작 전 5~10분, 오늘 위험한 곳을 함께 확인한 기록입니다. 위험성평가에서 '고'로 표시한 위험요인이 자동으로 들어갑니다. 외국인 직원을 위해 안내 문장을 4개 언어로 함께 보여 줍니다.</p>
<div class="grid2">
<label class="f">날짜<input id="tb-d" type="date"></label>
<label class="f">오늘 작업<input id="tb-w" placeholder="예) 2층 창고 선반 정리"></label>
<label class="f">참석자(쉼표로 구분)<input id="tb-p" placeholder="예) 김하나, 박둘, Nguyen"></label>
<label class="f">함께 볼 언어<select id="tb-l"><option value="">한국어만</option>{''.join(f'<option value="{k}">{E(v[0])}</option>' for k,v in TBML.items() if k!='ko')}</select></label>
<label class="f full">오늘 특히 조심할 점<textarea id="tb-x" placeholder="예) 바닥이 젖어 있음"></textarea></label>
</div>
<div class="tbm-out" id="tb-out"></div>
<div class="btns noprint"><button class="btn" type="button" id="tb-save">오늘 TBM 기록 저장</button><button class="btn line" type="button" id="tb-copy">단체 대화방에 보낼 글 복사</button><button class="btn line" type="button" id="tb-print">인쇄</button></div>
</div></section>

<section class="s" id="voice"><div class="w">
<h2>직원 의견·위험 제보 받기</h2>
<p class="lead">직원이 본 위험을 바로 적어 두면 위험성평가에 한 줄로 옮길 수 있습니다. 9대 조치 7호(직원 의견 청취)의 기록이 됩니다. 이름 없이 남겨도 됩니다.</p>
<form class="grid2" id="vo-f">
<label class="f">어디서<input id="vo-where" placeholder="예) 주방 뒷문 계단" required></label>
<label class="f">무엇이 위험한가요<input id="vo-what" placeholder="예) 계단 끝이 미끄러움" required></label>
<label class="f">남긴 사람(선택)<input id="vo-who" placeholder="비워 두어도 됩니다"></label>
<div class="f" style="align-self:end"><button class="btn" type="submit">의견 남기기</button></div>
</form>
<ul class="logl" id="vo-l"></ul>
</div></section>

<section class="s" id="edu"><div class="w">
<h2>안전보건교육 시간 계산</h2>
<p class="lead">산업안전보건법 시행규칙 별표 4 기준입니다. 사무직·판매직은 매반기 6시간 이상, 그 밖의 직원은 매반기 12시간 이상, 관리감독자는 연간 16시간 이상입니다.</p>
<div class="grid2">
<label class="f">사무직·판매직 직원 수<input id="ed-a" inputmode="numeric" value="2"></label>
<label class="f">그 밖의 직원 수(현장·조리·생산 등)<input id="ed-b" inputmode="numeric" value="5"></label>
<label class="f">관리감독자 수<input id="ed-c" inputmode="numeric" value="1"></label>
<label class="f">이번 달 새로 뽑은 직원(일용·1주 이하 / 1개월 이하 / 그 밖)<input id="ed-n" placeholder="예) 0/1/2" value="0/0/1"></label>
</div>
<div class="out" id="ed-o"></div>
<div class="btns noprint"><button class="btn line" type="button" id="ed-ics">교육 일정 달력에 넣기</button></div>
<p class="note">채용 시 교육: 일용·1주 이하 기간제 1시간 이상, 1개월 이하 기간제 4시간 이상, 그 밖의 직원 8시간 이상. 업종·규모·무재해 여부에 따라 면제·감면이 있을 수 있으니 고용노동부 기준을 확인하세요.</p>
</div></section>

<section class="s" id="accident"><div class="w">
<h2>사고가 났을 때 첫 1시간</h2>
<ol class="steps">
<li><b>119 신고·구호</b> 다친 사람을 먼저 구하고, 추가로 다칠 사람이 없게 위험한 곳에서 대피시킵니다.</li>
<li><b>작업 중지</b> 같은 위험이 남아 있으면 그 작업을 멈춥니다. 직원도 급박한 위험이 있으면 스스로 작업을 멈출 수 있습니다.</li>
<li><b>현장 보존</b> 원인 조사 전까지 현장을 그대로 두고 사진으로 남깁니다.</li>
<li><b>보고</b> 중대재해는 지체 없이 관할 지방고용노동관서에 알립니다. 3일 이상 쉬어야 하는 부상은 1개월 안에 산업재해조사표를 냅니다.</li>
<li><b>기록·재발 방지</b> 원인과 대책을 위험성평가에 반영하고 직원에게 공유합니다.</li>
</ol>
<div class="cards3" id="cases">
<div><h3>떨어짐(추락)</h3><ul><li>사다리 최상부 발판에 서지 않기</li><li>높은 곳은 안전난간·안전대 먼저</li><li>바닥 구멍은 덮개 고정·표지</li></ul></div>
<div><h3>끼임</h3><ul><li>정비·청소 때 전원 차단·잠금 표시</li><li>회전부 덮개를 떼고 쓰지 않기</li><li>비상 정지 스위치 위치 알리기</li></ul></div>
<div><h3>부딪힘</h3><ul><li>지게차·차량과 사람 통로 나누기</li><li>후진 때 유도자·경보</li><li>통로에 물건 쌓지 않기</li></ul></div>
</div>
<p class="note">추락·끼임·부딪힘은 일터 사망사고에서 가장 많이 나는 사고 유형으로, 위험성평가에서 낮게 평가하지 않도록 주의합니다.</p>
</div></section>

<section class="s" id="support"><div class="w">
<h2>무료로 받을 수 있는 공공 지원</h2>
<p class="lead">아래는 고용노동부·안전보건공단이 운영하는 무료 지원입니다. 지원 내용과 대상은 해마다 공고에 따라 달라지니 신청 전 공식 안내를 확인하세요.</p>
<div class="sup" id="sup">
<a href="https://kras.kosha.or.kr" target="_blank" rel="noopener"><b>위험성평가 지원시스템(KRAS)</b><span>3단계 판단법·체크리스트 등 평가 틀과 고위험요인 자료</span></a>
<a href="https://www.kosha.or.kr" target="_blank" rel="noopener"><b>안전보건공단 기술지도·컨설팅</b><span>소규모 사업장 위험성평가 컨설팅, 클린사업장 조성 지원</span></a>
<a href="https://www.kosha.or.kr" target="_blank" rel="noopener"><b>산업안전대진단</b><span>안전보건관리체계 자가진단 후 맞춤 지원 연결</span></a>
<a href="https://www.moel.go.kr" target="_blank" rel="noopener"><b>공동안전관리자 지원</b><span>지역·업종 협회와 함께 안전관리자를 함께 쓰는 지원사업</span></a>
</div>
<div class="out" id="sp-o"></div>
</div></section>

<section class="s" id="log"><div class="w">
<h2>기록함</h2>
<p class="lead">점검·위험성평가·TBM·직원 의견을 날짜와 함께 이 기기에만 저장합니다. 서버로 보내지 않습니다. 사고 전에 만든 기록이 증거가 되므로, 정기적으로 내려받아 보관하세요.</p>
<ul class="logl" id="lg-l"></ul>
<div class="btns noprint"><button class="btn" type="button" id="lg-dl">기록 전부 내려받기(백업)</button><button class="btn line" type="button" id="lg-csv">기록 목록 CSV</button></div>
</div></section>

<section class="s" id="shop"><div class="w">
<h2>무료로 시작하고, 필요한 만큼만</h2>
<p class="lead">아래 두 코너는 가입 없이 언제나 무료입니다. 서식과 작성 예시가 더 필요할 때 상품을 골라 쓰세요.</p>
<div class="fcs"><a class="fc" href="#top"><span class="fc-t">무료</span><b>우리 회사 적용 진단</b><span>인원·업종·사업 형태로 중대재해처벌법 적용 여부와 첫 할 일 확인</span></a><a class="fc" href="#risk"><span class="fc-t">무료</span><b>위험성평가 바로 만들기</b><span>업종 예시로 채우고 고쳐서 인쇄·엑셀·기록 저장</span></a></div>
<ul class="pcs">{shop}</ul>
<p class="pnote">안전도움은 서식·도구·교육을 제공합니다. 안전관리 업무 위탁은 고용노동부 지정 전문기관의 업무이며, 법률 판단은 변호사·노무사와 상담하세요. 결제 금액은 부가세 포함입니다.</p>
<style>#shop .fcs{{display:grid;grid-template-columns:1fr 1fr;gap:14px;margin-top:24px}}#shop .fc{{display:flex;flex-direction:column;gap:4px;padding:20px 22px;border:2px solid #0B192C;border-left:8px solid #E25D19;background:#fff;text-decoration:none;color:#0B192C;border-radius:10px}}#shop .fc:hover{{background:#FFF1E8}}#shop .fc-t{{align-self:flex-start;font-size:12px;font-weight:700;background:#0B192C;color:#fff;padding:2px 10px;border-radius:999px}}#shop .fc b{{font-size:19px}}#shop .fc span:last-child{{color:#4A5668;font-size:14.5px}}
#shop .pcs{{list-style:none;padding:0;margin:22px 0 0;display:grid;grid-template-columns:repeat(auto-fill,minmax(230px,1fr));gap:12px}}#shop .pc{{display:flex;flex-direction:column;gap:6px;background:#fff;border:1px solid #D3D8E0;border-top:4px solid #0B192C;border-radius:10px;padding:18px}}#shop .pc b{{font-size:16.5px;color:#0B192C;line-height:1.35}}#shop .pc p{{margin:0;font-size:13.5px;color:#4A5668;flex:1}}#shop .pp strong{{font-size:24px;color:#0B192C;letter-spacing:-.02em}}#shop .pp small{{display:block;font-size:12px;color:#6B7585}}#shop .pbtn{{display:block;text-align:center;margin-top:6px;padding:10px;border-radius:8px;background:#E25D19;color:#0B192C;font-weight:700;text-decoration:none}}#shop .pbtn:hover{{background:#C84E12}}#shop .pnote{{font-size:13.5px;color:#4A5668;margin-top:16px;max-width:none}}
@media(max-width:640px){{#shop .fcs{{grid-template-columns:1fr}}}}</style>
</div></section>

{GUIDE}
<section class="s" id="ci"><div class="w"><div class="ci">
<img src="logo.jpg?v=2" width="290" height="375" alt="안전도움 SAFETY DOUM 로고 — 십자와 현장 구조물을 품은 방패" loading="lazy">
<div><h2>미리 지키고, 기록으로 남깁니다</h2>
<p class="lead">안전도움의 마크는 경영책임자와 현장이 함께 세우는 안전 관리 체계를 담았습니다.</p>
<ul><li><b>방패</b> 경영책임자와 현장 관리 체계가 함께 세우는 방어선, 사고를 미리 막겠다는 의지입니다.</li>
<li><b>십자와 세로 기둥</b> 산업보건·응급 대응·안전 관리를 원칙대로, 체계 있게 운영한다는 뜻입니다.</li>
<li><b>아래쪽 구조 선</b> 건설·플랜트·제조 현장의 구조물을 받치듯 일하는 사람을 지키는 모습입니다.</li>
<li><b>SAFETY · 안전도움</b> 위험성평가부터 의무 이행 점검까지, 중대재해 예방 전반을 돕는 이름입니다.</li></ul>
<p class="cc"><span style="background:#0B192C"></span>딥 네이비 #0B192C — 공신력과 안정감 <span style="background:#E25D19"></span>세이프티 오렌지 #E25D19 — 현장의 경각심과 주의 <span style="background:#FFFFFF;border:1px solid #ccc"></span>화이트 — 판독성과 명료함</p>
</div></div>
<style>#ci .ci{{display:grid;grid-template-columns:minmax(0,260px) 1fr;gap:36px;align-items:center;background:#fff;border-top:6px solid var(--gold);border-radius:6px;padding:28px}}#ci img{{width:100%;height:auto}}#ci ul{{padding-left:18px;margin:14px 0 0}}#ci li{{margin:6px 0}}#ci li b{{margin-right:6px}}#ci .cc{{font-size:13px;color:var(--sub);margin-top:12px}}#ci .cc span{{display:inline-block;width:14px;height:14px;border-radius:4px;vertical-align:-2px;margin:0 4px 0 10px}}@media(max-width:700px){{#ci .ci{{grid-template-columns:1fr}}#ci img{{max-width:220px;margin:0 auto}}}}</style>
</div></section>

<section class="s" id="ask"><div class="w">
<h2>무료 상담 신청</h2>
<p class="lead">보내기를 누르면 메일 프로그램이 열립니다. 전화 <a href="tel:027833114">02-783-3114</a></p>
<form class="ask" id="ask-f">
<label class="f">이름·회사명<input id="a-name" required autocomplete="organization"></label>
<label class="f">연락처<input id="a-tel" required autocomplete="tel" inputmode="tel"></label>
<label class="f">직원 수<select id="a-emp"><option>1~4명</option><option>5~9명</option><option>10~29명</option><option>30~49명</option><option>50명 이상</option></select></label>
<label class="f">가장 걱정되는 일<select id="a-what"><option>적용 대상인지</option><option>위험성평가</option><option>9대 조치 서류</option><option>안전보건교육</option><option>기타</option></select></label>
<label class="f full">하고 싶은 말<textarea id="a-msg"></textarea></label>
<label class="chk full"><input type="checkbox" id="a-ok" required> 상담을 위해 이름·연락처를 받는 데 동의합니다(상담 후 3개월 뒤 삭제).</label>
<div class="full"><button class="btn" type="submit">상담 신청 보내기</button></div>
</form>
</div></section>
</main>
<footer class="ft"><div class="w">
<b>안전도움</b> · GIP(Global Invest Partner) 패밀리 · 운영 지팍스(GIPAX) · 대표 조광진 · 사업자등록번호 882-01-04477 · 통신판매업 신고번호 제2026-서울강남-07366호<br>
상담 02-783-3114 · <a href="mailto:news@dailypress.co.kr">news@dailypress.co.kr</a><br>
안전도움은 안전관리전문기관이나 법률사무소가 아닙니다. 화면의 진단과 서식은 일반 안내용이며, 실제 법 적용과 의무 이행은 고용노동부·안전보건공단 기준과 전문가 확인이 필요합니다.
</div></footer>
<script>
var D={DATA};
(function(){{
function $(i){{return document.getElementById(i)}}
function n(v){{v=String(v||'').replace(/[^\\d.]/g,'');return v?+v:0}}
function esc(s){{return String(s==null?'':s).replace(/[&<>"]/g,function(c){{return {{'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;'}}[c]}})}}
function iso(d){{return d.getFullYear()+'-'+('0'+(d.getMonth()+1)).slice(-2)+'-'+('0'+d.getDate()).slice(-2)}}
var today=new Date();
function load(k,d){{try{{var v=JSON.parse(localStorage.getItem(k));return v==null?d:v}}catch(e){{return d}}}}
function save(k,v){{try{{localStorage.setItem(k,JSON.stringify(v))}}catch(e){{}}}}
function dl(name,text,type){{var b=new Blob([text],{{type:type||'text/plain;charset=utf-8'}}),a=document.createElement('a');a.href=URL.createObjectURL(b);a.download=name;document.body.appendChild(a);a.click();setTimeout(function(){{URL.revokeObjectURL(a.href);a.remove()}},500)}}
function ics(title,events){{var L=['BEGIN:VCALENDAR','VERSION:2.0','PRODID:-//GIP//safety//KO'];events.forEach(function(e,i){{var d=e[0].replace(/-/g,'');L.push('BEGIN:VEVENT','UID:safety-'+d+'-'+i+'@gipax.kr','DTSTAMP:'+iso(today).replace(/-/g,'')+'T000000Z','DTSTART;VALUE=DATE:'+d,'SUMMARY:'+e[1],'DESCRIPTION:'+(e[2]||''),'END:VEVENT')}});L.push('END:VCALENDAR');dl(title+'.ics',L.join('\\r\\n'),'text/calendar;charset=utf-8')}}
function flash(b,t){{var o=b.textContent;b.textContent=t;setTimeout(function(){{b.textContent=o}},1800)}}
var LOG=load('safety-log-v1',[]);
function addLog(kind,title,data){{LOG.unshift({{at:new Date().toISOString(),kind:kind,title:title,data:data}});LOG=LOG.slice(0,300);save('safety-log-v1',LOG);drawLog()}}
function drawLog(){{var l=$('lg-l');if(!LOG.length){{l.innerHTML='<li>아직 저장한 기록이 없습니다. 점검·위험성평가·TBM을 저장하면 여기에 쌓입니다.</li>';return}}l.innerHTML=LOG.slice(0,30).map(function(r){{return '<li><span><b>'+esc(r.kind)+'</b> '+esc(r.title)+'</span><small>'+esc(r.at.slice(0,16).replace('T',' '))+'</small></li>'}}).join('')}}
// ── 적용 진단
function ap(){{var c=n($('ap-n').value),ind=$('ap-ind').value,t=$('ap-type').value,amt=parseFloat($('ap-amt').value)||0;$('ap-amt-w').hidden=ind!=='건설';var r=$('ap-res'),yes,why=[],todo=[];
 if(c>=5){{yes=true;why.push('상시근로자 '+c+'명: 5명 이상이라 적용 대상입니다.');}}
 else{{yes=false;why.push('상시근로자 '+c+'명: 5명 미만은 중대재해처벌법(중대산업재해) 적용 대상이 아닙니다.');}}
 if(ind==='건설'&&c>=5)why.push(amt>=50?'공사금액 50억 원 이상 공사는 2022년 1월 27일부터 이미 적용되고 있습니다.':'공사금액 50억 원 미만 공사도 2024년 1월 27일부터 적용됩니다.');
 if(t==='c'&&c>=50&&ind!=='건설')why.push('50명 이상 법인은 2022년 1월 27일부터 이미 적용되고 있습니다.');
 if(yes){{todo=['9대 조치 점검으로 빠진 서류 찾기','위험성평가 한 번 만들고 직원과 공유','매일 작업 전 안전점검 회의(TBM) 기록'];}}else{{todo=['산업안전보건법은 5명 미만에도 적용되는 의무가 있으니 위험성평가부터','직원이 늘면 다시 진단'];}}
 r.className='res '+(yes?'yes':'no');r.innerHTML='<b class="big2">'+(yes?'적용 대상입니다':'적용 대상이 아닙니다')+'</b><ul>'+why.map(function(x){{return '<li>'+esc(x)+'</li>'}}).join('')+'</ul><b>먼저 할 일</b><ol>'+todo.map(function(x){{return '<li>'+esc(x)+'</li>'}}).join('')+'</ol><small>인원은 사업장별이 아니라 회사 전체(본사+모든 사업장) 상시근로자를 합해 셉니다.</small>';
 var di=$('du-list').children[1];if(di){{var na=c<500;di.classList.toggle('na',na);if(na&&DU[1]==null){{DU[1]=2;markDu()}}}}
 sp(c,ind);
}}
['ap-n','ap-ind','ap-type','ap-amt'].forEach(function(i){{$(i).addEventListener('input',ap);$(i).addEventListener('change',ap)}});
// ── 9대 조치
var DU=load('safety-duty-v1',[null,null,null,null,null,null,null,null,null]);
function markDu(){{[].forEach.call($('du-list').children,function(li,i){{[].forEach.call(li.querySelectorAll('button'),function(b){{b.setAttribute('aria-pressed',DU[i]!=null&&String(DU[i])===b.dataset.v?'true':'false')}})}});
 var done=DU.filter(function(v){{return v!=null}}).length,sc=DU.reduce(function(a,v){{return a+(v||0)}},0),pct=Math.round(sc/18*100);$('du-bar').style.width=pct+'%';$('du-score').textContent=pct+'점';$('du-sum').textContent='(답한 항목 '+done+'/9)';
 var names=[].map.call($('du-list').children,function(li){{return li.querySelector('b').textContent}});var gap=[];DU.forEach(function(v,i){{if(v!==2)gap.push(names[i]+(v===1?' — 일부만 됨':v===0?' — 아직':' — 답하지 않음'))}});
 $('du-todo').innerHTML=gap.length?'<b>고칠 순서</b><ol>'+gap.map(function(x){{return '<li>'+esc(x)+'</li>'}}).join('')+'</ol>':'<b>9가지 모두 했다고 답했습니다.</b> 반기마다 다시 점검하고 기록을 남기세요.';save('safety-duty-v1',DU)}}
$('du-list').addEventListener('click',function(e){{var b=e.target.closest('button');if(!b)return;var i=+b.closest('li').dataset.i;DU[i]=+b.dataset.v;markDu()}});
$('du-ics').addEventListener('click',function(){{var y=today.getFullYear(),m=today.getMonth(),ev=[];[[y,5,30],[y,11,20],[y+1,5,30],[y+1,11,20]].forEach(function(t){{var d=new Date(t[0],t[1],t[2]);if(d>=today)ev.push([iso(d),'[안전도움] 반기 점검 — 9대 조치 3·5·7·8·9호','위험요인 확인 절차, 책임자 평가, 직원 의견 청취, 비상 대응 매뉴얼, 도급 기준 점검 후 기록']);}});ics('안전도움_반기점검',ev.slice(0,2))}});
$('du-save').addEventListener('click',function(){{addLog('9대 조치 점검',$('du-score').textContent+' '+$('du-sum').textContent,DU.slice());flash(this,'저장했습니다')}});
// ── 위험성평가
var RK=load('safety-risk-v1',null),ST=['발견','조치 중','완료','재확인'];
$('rk-d').value=iso(today);
function rowHtml(r,i){{var m=$('rk-m').value;var lv=m==='3'?'<select data-k="lv" aria-label="위험성"><option'+(r.lv==='고'?' selected':'')+'>고</option><option'+(r.lv==='중'?' selected':'')+'>중</option><option'+(r.lv==='저'?' selected':'')+'>저</option></select>':'<select data-k="lv" aria-label="조치 여부"><option value="고"'+(r.lv==='고'?' selected':'')+'>조치 안 됨</option><option value="저"'+(r.lv!=='고'?' selected':'')+'>조치 됨</option></select>';
 return '<tr class="L-'+esc(r.lv)+'" data-i="'+i+'"><td><input data-k="job" value="'+esc(r.job)+'" aria-label="작업"></td><td><textarea data-k="haz" rows="2" aria-label="위험요인">'+esc(r.haz)+'</textarea></td><td><input data-k="type" value="'+esc(r.type)+'" aria-label="사고 유형"></td><td><textarea data-k="now" rows="2" aria-label="현재 조치">'+esc(r.now)+'</textarea></td><td>'+lv+'</td><td><textarea data-k="fix" rows="2" aria-label="개선 대책">'+esc(r.fix)+'</textarea></td><td><input data-k="who" value="'+esc(r.who)+'" aria-label="담당"></td><td><select data-k="st" aria-label="진행">'+ST.map(function(s){{return '<option'+(r.st===s?' selected':'')+'>'+s+'</option>'}}).join('')+'</select><input data-k="due" type="date" value="'+esc(r.due)+'" aria-label="기한"></td></tr>'}}
function exRows(ind){{return (D.EX[ind]||[]).map(function(x,k){{return {{job:x[0],haz:x[1],type:x[2],now:'',lv:(/추락|끼임|부딪힘/.test(x[2])?'고':'중'),fix:x[3],who:'',st:'발견',due:''}}}})}}
if(!RK)RK=exRows($('rk-ind').value);
function drawRk(){{$('rk-hl').textContent=$('rk-m').value==='3'?'위험성':'조치';$('rk-b').innerHTML=RK.map(rowHtml).join('');sumRk();save('safety-risk-v1',RK)}}
function sumRk(){{var c={{고:0,중:0,저:0}},s={{}};RK.forEach(function(r){{c[r.lv]=(c[r.lv]||0)+1;s[r.st]=(s[r.st]||0)+1}});$('rk-sum').innerHTML='<span>위험요인 '+RK.length+'개</span><span>고 '+c['고']+'</span><span>중 '+c['중']+'</span><span>저 '+c['저']+'</span>'+ST.map(function(x){{return '<span>'+x+' '+(s[x]||0)+'</span>'}}).join('');tbm()}}
$('rk-b').addEventListener('input',function(e){{var t=e.target,tr=t.closest('tr');if(!tr||!t.dataset.k)return;var r=RK[+tr.dataset.i];r[t.dataset.k]=t.value;if(t.dataset.k==='lv')tr.className='L-'+t.value;if(t.dataset.k==='st'&&t.value==='완료'&&!r.done)r.done=iso(new Date());save('safety-risk-v1',RK);sumRk()}});
$('rk-b').addEventListener('change',function(e){{$('rk-b').dispatchEvent(new Event('input'));}});
$('rk-load').addEventListener('click',function(){{RK=exRows($('rk-ind').value);drawRk()}});
$('rk-add').addEventListener('click',function(){{RK.push({{job:'',haz:'',type:'',now:'',lv:'중',fix:'',who:'',st:'발견',due:''}});drawRk()}});
$('rk-m').addEventListener('change',drawRk);
$('rk-print').addEventListener('click',function(){{window.print()}});
function csvCell(v){{v=String(v==null?'':v);return /[",\\n]/.test(v)?'"'+v.replace(/"/g,'""')+'"':v}}
$('rk-csv').addEventListener('click',function(){{var h=['사업장','평가일','작업','위험요인','사고 유형','현재 조치','위험성','개선 대책','담당','진행','기한'];var rows=RK.map(function(r){{return [$('rk-co').value,$('rk-d').value,r.job,r.haz,r.type,r.now,r.lv,r.fix,r.who,r.st,r.due]}});dl('위험성평가_'+$('rk-d').value+'.csv','\\ufeff'+[h].concat(rows).map(function(r){{return r.map(csvCell).join(',')}}).join('\\r\\n'),'text/csv;charset=utf-8')}});
$('rk-save').addEventListener('click',function(){{addLog('위험성평가',($('rk-co').value||'사업장')+' '+$('rk-d').value+' · '+RK.length+'개 요인',{{co:$('rk-co').value,d:$('rk-d').value,rows:RK}});flash(this,'저장했습니다')}});
function shareText(){{var hi=RK.filter(function(r){{return r.lv==='고'}});return '[위험성평가 공유] '+($('rk-co').value||'')+' '+$('rk-d').value+'\\n'+(hi.length?hi:RK.slice(0,3)).map(function(r,i){{return (i+1)+'. '+r.job+' — '+r.haz+' → '+r.fix}}).join('\\n')+'\\n위험하면 작업을 멈추고 바로 알려 주세요.'}}
$('rk-share').addEventListener('click',function(){{var b=this,t=shareText();(navigator.clipboard?navigator.clipboard.writeText(t):Promise.reject()).then(function(){{flash(b,'복사했습니다')}},function(){{flash(b,'복사하지 못했습니다')}})}});
// ── TBM
$('tb-d').value=iso(today);
function tbm(){{var hi=RK.filter(function(r){{return r.lv==='고'&&r.haz}});if(!hi.length)hi=RK.filter(function(r){{return r.lv==='중'&&r.haz}});hi=hi.slice(0,3);var L=$('tb-l').value,t='[작업 전 안전점검 회의] '+$('tb-d').value+'\\n오늘 작업: '+($('tb-w').value||'(입력)')+'\\n참석: '+($('tb-p').value||'(입력)')+'\\n\\n오늘 위험한 곳\\n'+(hi.length?hi.map(function(r,i){{return (i+1)+'. '+r.haz+' → '+r.fix}}).join('\\n'):'(위험성평가에서 \\'고\\'로 표시한 요인이 여기에 들어갑니다)')+($('tb-x').value?'\\n특히 조심: '+$('tb-x').value:'')+'\\n\\n'+D.TBM.ko[1].map(function(x){{return '· '+x}}).join('\\n');
 if(L&&D.TBM[L])t+='\\n\\n['+D.TBM[L][0]+']\\n'+D.TBM[L][1].map(function(x){{return '· '+x}}).join('\\n');$('tb-out').textContent=t;return t}}
['tb-d','tb-w','tb-p','tb-l','tb-x'].forEach(function(i){{$(i).addEventListener('input',tbm);$(i).addEventListener('change',tbm)}});
$('tb-save').addEventListener('click',function(){{addLog('TBM',$('tb-d').value+' '+($('tb-w').value||''),tbm());flash(this,'저장했습니다')}});
$('tb-copy').addEventListener('click',function(){{var b=this;(navigator.clipboard?navigator.clipboard.writeText(tbm()):Promise.reject()).then(function(){{flash(b,'복사했습니다')}},function(){{flash(b,'복사하지 못했습니다')}})}});
$('tb-print').addEventListener('click',function(){{window.print()}});
// ── 직원 의견
var VO=load('safety-voice-v1',[]);
function drawVo(){{$('vo-l').innerHTML=VO.length?VO.map(function(v,i){{return '<li><span><b>'+esc(v.where)+'</b> '+esc(v.what)+(v.who?' · '+esc(v.who):'')+'</span><span><small>'+esc(v.at)+'</small> <button type="button" class="btn line" data-to="'+i+'" style="padding:2px 8px;font-size:13px">위험성평가에 추가</button></span></li>'}}).join(''):'<li>아직 남긴 의견이 없습니다.</li>'}}
$('vo-f').addEventListener('submit',function(e){{e.preventDefault();var v={{where:$('vo-where').value,what:$('vo-what').value,who:$('vo-who').value,at:iso(new Date())}};VO.unshift(v);save('safety-voice-v1',VO);addLog('직원 의견',v.where+' — '+v.what,v);this.reset();drawVo()}});
$('vo-l').addEventListener('click',function(e){{var b=e.target.closest('button[data-to]');if(!b)return;var v=VO[+b.dataset.to];RK.push({{job:v.where,haz:v.what,type:'',now:'',lv:'중',fix:'',who:'',st:'발견',due:''}});drawRk();flash(b,'추가했습니다')}});
// ── 교육 시간
function ed(){{var a=n($('ed-a').value),b=n($('ed-b').value),c=n($('ed-c').value),p=String($('ed-n').value).split('/').map(n),half=a*6+b*12,year=half*2+c*16,hire=(p[0]||0)*1+(p[1]||0)*4+(p[2]||0)*8;
 $('ed-o').innerHTML='<b class="big">반기마다 정기교육 '+half+'시간</b> (사무·판매 '+a+'명 × 6시간 + 그 밖 '+b+'명 × 12시간)<br>1년 합계: 정기교육 '+(half*2)+'시간 + 관리감독자 '+c+'명 × 16시간 = <b>'+year+'시간</b><br>이번 달 채용 시 교육: <b>'+hire+'시간</b>';return [half,year,hire]}}
['ed-a','ed-b','ed-c','ed-n'].forEach(function(i){{$(i).addEventListener('input',ed)}});
$('ed-ics').addEventListener('click',function(){{var y=today.getFullYear();var ev=[[y,5,15],[y,11,10],[y+1,5,15],[y+1,11,10]].map(function(t){{return new Date(t[0],t[1],t[2])}}).filter(function(d){{return d>=today}}).slice(0,2).map(function(d){{return [iso(d),'[안전도움] 반기 정기 안전보건교육 확인','사무·판매직 6시간, 그 밖 12시간 이상 이수 여부 확인·일지 작성']}});ics('안전도움_교육일정',ev)}});
// ── 지원 추천
function sp(c,ind){{var t=[];if(c>=5&&c<50)t.push('5~49명 사업장: 산업안전대진단 자가진단과 소규모 사업장 위험성평가 컨설팅을 먼저 살펴보세요.');if(c<5)t.push('5명 미만: 위험성평가 지원시스템(KRAS)의 쉬운 틀로 시작해 보세요.');if(ind==='건설')t.push('건설·인테리어: 추락 예방 시설(안전난간·발판) 지원 사업 공고를 확인하세요.');if(ind==='제조'||ind==='물류·창고')t.push('제조·물류: 끼임·부딪힘 위험 설비 개선 지원(클린사업장 등) 공고를 확인하세요.');t.push('지원 내용과 대상은 해마다 바뀌니 공식 공고를 확인하세요.');$('sp-o').innerHTML='<b>우리 회사에 맞는 지원 찾기</b><ul>'+t.map(function(x){{return '<li>'+esc(x)+'</li>'}}).join('')+'</ul>'}}
// ── 기록함 내려받기
$('lg-dl').addEventListener('click',function(){{dl('안전도움_기록_'+iso(today)+'.json',JSON.stringify({{exported:new Date().toISOString(),log:LOG,risk:RK,duty:DU,voice:VO}},null,1),'application/json')}});
$('lg-csv').addEventListener('click',function(){{dl('안전도움_기록목록_'+iso(today)+'.csv','\\ufeff'+[['저장 시각','종류','내용']].concat(LOG.map(function(r){{return [r.at,r.kind,r.title]}})).map(function(r){{return r.map(csvCell).join(',')}}).join('\\r\\n'),'text/csv;charset=utf-8')}});
// ── 상담
$('ask-f').addEventListener('submit',function(e){{e.preventDefault();var b='이름·회사: '+$('a-name').value+'\\n연락처: '+$('a-tel').value+'\\n직원 수: '+$('a-emp').value+'\\n걱정: '+$('a-what').value+'\\n\\n'+$('a-msg').value;location.href='mailto:news@dailypress.co.kr?subject='+encodeURIComponent('[안전도움 상담] '+$('a-name').value)+'&body='+encodeURIComponent(b)}});
drawRk();markDu();ap();drawVo();drawLog();ed();tbm();
}})();
</script>
<script src="https://baroapp.kr/shared/gip-shared.js?v=27" defer></script>
</body>
</html>'''
open(os.path.join(ROOT,'safety','index.html'),'w',encoding='utf-8').write(H)
json.dump([[i,n,p,d] for i,n,p,d in P],open(os.path.join(HERE,'products.json'),'w',encoding='utf-8'),ensure_ascii=False)
print('ok',len(H))
