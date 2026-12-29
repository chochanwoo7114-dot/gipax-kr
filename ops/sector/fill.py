"""대표 홈 채우기(2026-12-29 대표 지시: 여덟 대표 홈을 채운다). 홈마다 손님이 하는 말로 고르는 표, 따라 해 볼 예, 값 순서 상품을 넣는다. 값은 200/find.json 에서 읽는다. 다시 돌려도 결과가 같다.
데일리머니는 신문사 관리 화면에서 고치는 곳이라 여기서 넣지 않는다."""
import json,re,os,html
R=os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))));E=html.escape;BZ=os.path.join(os.path.dirname(R),'ext/bizauto-co-kr/index.html')
P={p[0]:p for p in json.load(open(R+'/200/find.json',encoding='utf-8'))['p']}
D=[
dict(id='cash',f=R+'/cashflow/index.html',at='<section class="s" id="how"',t='지금 어디가 막혔나요',s=[
('월급날 돈이 모자랄 것 같아요','위 표에 월급과 월세부터 넣으세요. 모자라는 주가 먼저 나옵니다.','#tool','13주 표로 가기'),
('거래처가 돈을 안 줘요','언제까지 받을 수 있는지 날짜부터 세고, 글로 남는 독촉을 보내세요.','/baddon/','받을돈 지킴이'),
('팔아도 남는 게 없어요','한 개 팔 때 남는 돈을 다시 세면 올릴 값과 줄일 돈이 갈립니다.','/unitcost/','원가 계산'),
('이자가 너무 많아요','갈아탈 때 드는 수수료까지 넣어 견주세요. 이자만 보면 손해일 수 있습니다.','/refi/','금리 갈아타기'),
('나라 지원을 받고 싶어요','업종과 업력으로 신청할 곳을 먼저 좁히세요.','https://policyfund.co.kr/','정책자금')],
ex=('따라 해 보기: 직원 두 명 가게',[('지금 통장','1,200만 원'),('매주 들어오는 돈','450만 원'),('매주 나가는 재료값','280만 원'),('4주마다 나가는 월급과 월세','980만 원'),('꼭 남겨 둘 돈','500만 원')],'4주마다 300만 원씩 줄어 4주 뒤 900만 원, 8주 뒤 600만 원, 12주 뒤 300만 원이 됩니다. 12주째에 남겨 둘 돈 아래로 내려갑니다. 그 전에 외상값 250만 원을 당겨 받으면 550만 원이 남아 넘길 수 있습니다. 이해를 돕는 예시입니다.'),
p=['CASH-TENK','CASH-REPORT','CASH-WEEKLY','BIG-PAYDAY-2'],pt='혼자 하기 벅찰 때'),
dict(id='insa',f=R+'/insa/index.html',at='<section class="s" id="flow"',t='어떤 일이 생겼나요',s=[
('내일 첫 직원이 나와요','일을 시작하기 전에 근로계약서를 쓰고 한 부를 주세요. 여기서 바로 써서 인쇄합니다.','#contract','근로계약서 쓰기'),
('직원이 그만둔대요','남은 임금과 퇴직금은 그만둔 날부터 14일 안에 정산합니다.','/severance/','퇴직금 계산'),
('알바 주휴수당이 헷갈려요','한 주 15시간 이상 일하고 약속한 날을 다 나왔는지부터 보세요.','#calc','주휴수당 계산'),
('근무표가 자꾸 꼬여요','빠진 시간과 겹친 사람을 한 화면에서 고칩니다.','/shift/','근무표 도우미'),
('안전 서류가 걱정돼요','우리 업종에서 챙길 것부터 고르세요.','/safety/','안전도움')],
ex=('따라 해 보기: 하루 5시간, 주 4일 아르바이트',[('시급','10,700원(2027년 최저임금)'),('한 주 일한 시간','20시간'),('일한 값','214,000원'),('주휴수당','20 ÷ 40 × 8 × 10,700 = 42,800원')],'그 주에 줄 돈은 256,800원입니다. 약속한 날을 하루라도 빠졌다면 주휴수당은 빠집니다. 세금과 보험료를 떼기 전 금액입니다.'),
p=['INSA-TENK','INSA-ONBOARD','INSA-SUB','SUB-BOOK-S1'],pt='달마다 되풀이될 때'),
dict(id='forms',f=R+'/forms/index.html',at='<section id="pg1"',t='이럴 때는 이 서류',s=[
('돈을 빌려줬어요','빌린 날, 갚을 날, 이자를 적고 두 사람이 서명합니다.','/forms/write/loan/','차용증 쓰기'),
('돈을 안 갚아요','받을 돈과 날짜를 적어 내용증명으로 보냅니다.','/forms/write/demand/','독촉 글 쓰기'),
('집 보증금을 못 받았어요','계약이 끝난 날과 돌려받을 돈을 적습니다.','/forms/write/deposit/','보증금 글 쓰기'),
('집수리를 맡겨요','공사 범위와 잔금 주는 때를 먼저 적어 두세요.','/forms/write/interior/','공사 계약서 쓰기'),
('일을 외주로 맡겨요','받을 결과물과 고치는 횟수를 적습니다.','/forms/write/freelance/','외주 계약서 쓰기'),
('회사를 그만둬요','그만두는 날을 분명히 적어 냅니다.','/forms/write/resign/','사직서 쓰기')],
ex=('보내기 전에 네 가지만 보세요',[('이름','주민등록증이나 사업자등록증과 똑같이'),('돈','숫자와 한글을 함께, 부가세를 넣은 값인지'),('날짜','며칠 안이 아니라 몇 월 며칠로'),('서명','두 사람 모두, 두 부를 만들어 한 부씩')],'양식은 시작하는 틀입니다. 큰돈이 걸렸거나 다투고 있다면 서명하기 전에 변호사나 법무사에게 보여 주세요.'),p=[],pt=''),
dict(id='buy',f=R+'/buy/index.html',at='<section class="w cn" id="group"',t='담당자 상황별로 먼저 볼 것',s=[
('올해 남은 예산이 조금 있어요','값이 작은 서식 묶음부터 보세요. 한 부서가 먼저 써 볼 수 있습니다.','/supplier/','기관 공급 묶음'),
('내년 예산을 짜고 있어요','도입 검토 보고서 틀에 우리 기관 숫자를 넣어 보세요.','#files','서류 받기'),
('주민 문의가 너무 많아요','자주 묻는 다섯 가지를 앱 화면으로 바꾸는 것부터 시작합니다.','/city/','우리 동네 앱'),
('회원사에 줄 것이 필요해요','소식지에 바로 싣는 달력과 서식이 있습니다.','/memberforms/','회원사 서식관'),
('보안 심사가 걱정돼요','있는 것과 아직 없는 것을 적은 설명서를 먼저 읽어 주세요.','#files','보안 설명서')],
ex=('한 해에 언제 무엇을 하나요',[('1월','올해 예산이 열립니다. 담당자가 하루 써 봅니다'),('2월에서 4월','석 달 시범 운영. 쓴 횟수와 줄어든 문의를 셉니다'),('5월','시범 결과로 계속 쓸지 정합니다'),('8월에서 10월','내년 예산에 넣을 근거로 석 달 보고서를 붙입니다'),('12월','담당자가 바뀔 때 넘겨줄 한 장을 만듭니다')],'기관마다 예산 일정이 다릅니다. 우리 기관 날짜로 바꿔 쓰세요.'),p=[],pt=''),
dict(id='mureum',f=R+'/mureum/index.html',at='H:상담부터 결정까지',t='오늘 할 일만 먼저',s=[
('방금 돈을 보냈어요','은행이나 112에 바로 지급정지를 말하세요. 다른 일은 그다음입니다.','/mureum/phishing/','보이스피싱'),
('법원에서 우편이 왔어요','봉투와 받은 날짜를 남기세요. 답할 기한이 받은 날부터 흐릅니다.','/mureum/order/','지급명령'),
('보증금을 못 받고 이사해야 해요','짐을 빼기 전에 임차권등기부터 알아보세요.','/mureum/jeonse/','전세보증금'),
('월급이 밀렸어요','일한 날과 받은 돈을 적으면 노동청에 낼 자료가 됩니다.','/mureum/wage/','밀린 월급'),
('부모님이 빚을 남기셨어요','상속을 안 날부터 3개월 안에 정해야 합니다. 재산을 먼저 쓰지 마세요.','/mureum/heirdebt/','상속과 빚')],
ex=('전화하기 전에 다섯 줄만 적으세요',[('언제','2026년 11월 3일에 계약이 끝났습니다'),('누구와','집주인 한 명, 계약서가 있습니다'),('무슨 일','보증금을 돌려주지 않습니다'),('지금까지 한 일','문자로 세 번 달라고 했습니다'),('바라는 것','한 달 안에 돌려받고 싶습니다')],'이만큼만 있어도 상담 시간을 묻는 데 쓰지 않고 답을 듣는 데 씁니다. 꾸며 낸 예시입니다.'),p=[],pt=''),
dict(id='bizauto',f=BZ,at='<section class="sec" id="pipeline"',t='날마다 하는 일 하나만 먼저 넘기세요',s=[
('전화를 받느라 일을 못 해요','영업 시간, 위치, 예약처럼 답이 정해진 전화부터 넘깁니다.','https://www.gipax.kr/calldesk/','콜데스크'),
('같은 문의에 또 답해요','지난달 문의 가운데 가장 많은 다섯 가지를 골라 답을 써 두세요.','https://www.gipax.kr/agentbuild.html','밤낮상담원'),
('엑셀에 옮겨 적어요','PDF 표를 엑셀로 바꾸는 것부터 해 보세요.','https://www.gipax.kr/pdfxl/','PDF를 엑셀로'),
('견적서를 찾느라 시간이 가요','지난 견적을 이름과 품목으로 찾습니다.','https://www.gipax.kr/pastquote/','지난 견적 찾기'),
('무엇부터 줄일지 모르겠어요','되풀이되는 일과 걸리는 시간을 적으면 순서가 보입니다.','https://www.gipax.kr/ease/','번거로운 일 덜기')],
ex=('줄어드는 시간을 먼저 세어 보세요',[('하루 문의','20건'),('한 건에 걸리는 시간','4분'),('한 달 일하는 날','22일'),('한 달에 쓰는 시간','20 × 4 × 22 = 1,760분, 29시간 20분')],'이 가운데 절반만 자동으로 답해도 14시간 40분이 남습니다. 절반이라는 숫자는 예시입니다. 우리 문의로 한 달 재 본 뒤 정하세요.'),
p=['BIZAUTO-TENK','BIZ-Y1','SUB-CALL-M1','BIZ-AUTO1'],pt='맡기고 싶을 때'),
dict(id='webstudio',f=BZ,at='<section class="sec no-px" id="wdoc"',t='손님이 첫 화면에서 찾는 것부터',s=[
('홈페이지는 있는데 문의가 없어요','전화 단추와 값이 첫 화면에 보이는지부터 보세요.','https://www.gipax.kr/precheck/','우리 가게 점검'),
('올릴 글이 없어요','손님이 물었던 말이 글 제목이 됩니다.','https://www.gipax.kr/content.html','콘텐츠방앗간'),
('상품 영상이 필요해요','사진 한 장으로 짧은 광고를 만들어 보고 정하세요.','https://www.gipax.kr/adfilm/','광고 영상 100'),
('온 손님이 다시 안 와요','다녀간 뒤 보낼 글과 날짜를 정해 둡니다.','https://www.gipax.kr/regulars/','단골 다시 부르기'),
('외국 손님을 받고 싶어요','어느 나라에 무엇을 보낼지 순서부터 정합니다.','https://www.gipax.kr/export/','수출길')],
ex=('첫 화면에 다섯 가지가 있나요',[('무엇을 파는지','한 문장으로'),('얼마인지','가장 많이 찾는 것 하나라도'),('언제 여는지','쉬는 날까지'),('어디 있는지','지도와 주차'),('어떻게 부르는지','누르면 걸리는 전화 단추')],'휴대폰으로 열어 손가락으로 내리지 않고 몇 가지가 보이는지 세어 보세요. 둘 이상 빠졌다면 새로 만들기 전에 그것부터 채우는 편이 빠릅니다.'),
p=['WEBSTUDIO-TENK','WEB-Y1','WEB-CARE','WEB-LAND'],pt='직접 하기 어려울 때')]
C='<style>.gfl{background:#fff!important;color:#16202b!important;padding:44px 20px!important;margin:0!important;border:0!important;max-width:none!important;width:auto!important;clear:both;text-align:left;font-size:17px;line-height:1.6;word-break:keep-all}.gfl>div{max-width:1080px;margin:0 auto}.gfl h2,.gfl h3{color:#16202b!important;letter-spacing:-.02em;font-weight:800!important;margin:0 0 14px!important;padding:0!important;border:0!important;line-height:1.35!important;text-align:left!important}.gfl h2{font-size:28px!important}.gfl h3{font-size:21px!important}.gfl h2::before,.gfl h2::after,.gfl h3::before,.gfl h3::after{content:none!important}.gfl p{margin:0!important;color:#16202b!important;max-width:none}.gfl ul{list-style:none!important;margin:0!important;padding:0!important;border-top:2px solid #16202b}.gfl li{display:grid!important;grid-template-columns:minmax(0,4fr) minmax(0,7fr) 160px;gap:4px 24px;align-items:center;padding:14px 0!important;margin:0!important;border-bottom:1px solid #ccd4dc!important;background:none!important}.gfl li::before{content:none!important}.gfl li>b{font-size:18px}.gfl a{display:inline-flex;align-items:center;min-height:44px;color:#0b4a7d!important;font-weight:700;text-decoration:underline;text-underline-offset:4px;background:none!important;padding:0!important;border:0!important}.gfl .g2{display:grid;grid-template-columns:minmax(0,1fr) minmax(0,1fr);gap:40px 56px;margin-top:44px}.gfl .g2>div:only-child{grid-column:1/-1;max-width:720px}.gfl dl{display:grid;grid-template-columns:minmax(0,2fr) minmax(0,3fr);gap:0 16px;margin:0 0 14px!important}.gfl dt,.gfl dd{margin:0!important;padding:8px 0!important;border-bottom:1px solid #ccd4dc}.gfl dt{color:#4a5663!important}.gfl dd{font-weight:700}.gfl .pr li{grid-template-columns:minmax(0,1fr) auto}.gfl .pr span{font-weight:800;white-space:nowrap}@media(max-width:720px){.gfl li{grid-template-columns:minmax(0,1fr)}.gfl .g2{grid-template-columns:minmax(0,1fr)}.gfl h2{font-size:24px!important}}</style>'
def chk(u,f):
    if u[0]=='#': assert f'id="{u[1:]}"' in open(f,encoding='utf-8').read(),(f,u);return
    v=u.replace('https://www.gipax.kr','')
    if v[0]=='/': assert os.path.exists(R+v+('index.html' if v.endswith('/') else '')),u
for f in {d['f'] for d in D}:
    s=open(f,encoding='utf-8').read();s=re.sub(r'<!--gip-fill-->.*?<!--/gip-fill-->\n?','',s,flags=re.S);first=1
    for d in [x for x in D if x['f']==f]:
        for a in d['s']: chk(a[2],f)
        li=''.join(f'<li><b>{E(a)}</b><p>{E(b)}</p><a href="{E(u)}">{E(n)}</a></li>' for a,b,u,n in d['s']);t,rows,end=d['ex'];base='https://www.gipax.kr' if f==BZ else ''
        ex=f'<div><h3>{E(t)}</h3><dl>'+''.join(f'<dt>{E(a)}</dt><dd>{E(b)}</dd>' for a,b in rows)+f'</dl><p>{E(end)}</p></div>'
        pr=f'<div><h3>{E(d["pt"])}</h3><ul class="pr">'+''.join(f'<li><a href="{base}/pay/#{c}">{E(P[c][1])}</a><span>{P[c][3]:,}원</span></li>' for c in d['p'])+'</ul></div>' if d['p'] else ''
        b=f'<!--gip-fill--><section class="gfl" id="fill-{d["id"]}" aria-labelledby="fill-{d["id"]}-h" data-no-art>{C if first else ""}<div><h2 id="fill-{d["id"]}-h">{E(d["t"])}</h2><ul>{li}</ul><div class="g2">{ex}{pr}</div></div></section><!--/gip-fill-->\n';first=0
        if d['at'][:2]=='H:': i=s.rfind('<section',0,s.index('>'+d['at'][2:]+'</h2>'))
        else: assert s.count(d['at'])==1,(f,d['at'],s.count(d['at']));i=s.index(d['at'])
        assert i>0;s=s[:i]+b+s[i:]
    open(f,'w',encoding='utf-8').write(s);print('채움',os.path.relpath(f,os.path.dirname(R)))
