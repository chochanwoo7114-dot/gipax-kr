"""대표 홈 두 번째 판(2026-12-30 21:53 대표 지시)의 자료: 위 메뉴, 다음 24개국, 인정받는 12가지 근거, 앱 100, 값별 앱, 홈 30, 책 20.
근거의 숫자는 2026-12-30 에 원문을 확인한 것만 쓴다. 지팍스 상품이 받은 평가가 아니라는 말을 늘 함께 적는다."""
import json,re,sys,os,numpy as np
A=os.path.dirname(os.path.abspath(__file__));R=os.path.dirname(os.path.dirname(A));jl=lambda p:json.load(open(R+p,encoding='utf8'))
sys.path.insert(0,R+'/ops/global')
from best import WHY as W10
# 위 두 줄, 아래 한 줄. [한국어, 영어, 주소]
UP=[[('나라별 구매','Buyers','#buyers'),('예산으로 고르기','By budget','#price'),('지팍스 오르빗 종합 지주','Gipax group','#group'),('모든 상품과 값','Products','/goods/'),('24개국 상품','24 countries','/global/'),('기관 구매','Institutions','/biz/'),('회사용 앱 300','Company apps','/pro/'),('자료실','Forms library','/library/'),('홈 500','All homes','/500/')],
[('앱 모두 보기','All apps','/in/'),('200개 홈 연동표','Home map','#cross200'),('AI 마케팅','AI marketing','/aimarketing/'),('책 1,000권','Books','#books'),('만화 드라마','Story lab','/story/'),('광고 영상','Ad films','/adfilm/'),('데일리머니','Daily Money','https://www.thedailymoney.com/'),('경제투데이','Economy Today','https://www.e-today.kr/'),('소셜 현황','Social board','#social')]]
DN=[('24개국 인사','Greetings','#hello'),('세계 지도','World map','#buyers'),('12가지 근거','12 reasons','#why'),('앱 100','100 apps','#apps'),('값별 앱','Apps by price','#tier'),('홈 30','30 homes','#homes30'),('담당 만나기','People','#people'),('지역 본부장','Regional','/branch/'),('소개 파트너','Referral','/partner/'),('창업 배움터','Academy','/academy/'),('성장 준비','Growth','/unicorn/'),('문의','Contact','#ask')]
# 다음 24개국 [이름, 영어, 시간대, 경도, 위도]
NX=dict(my=('말레이시아','Malaysia','Asia/Kuala_Lumpur',101.7,3.1),ph=('필리핀','Philippines','Asia/Manila',121,14.6),kh=('캄보디아','Cambodia','Asia/Phnom_Penh',104.9,11.6),mn=('몽골','Mongolia','Asia/Ulaanbaatar',106.9,47.9),kz=('카자흐스탄','Kazakhstan','Asia/Almaty',71.4,51.2),uz=('우즈베키스탄','Uzbekistan','Asia/Tashkent',69.2,41.3),tr=('튀르키예','Türkiye','Europe/Istanbul',32.9,39.9),qa=('카타르','Qatar','Asia/Qatar',51.5,25.3),kw=('쿠웨이트','Kuwait','Asia/Kuwait',48,29.4),eg=('이집트','Egypt','Africa/Cairo',31.2,30),ma=('모로코','Morocco','Africa/Casablanca',-6.8,34),ke=('케냐','Kenya','Africa/Nairobi',36.8,-1.3),ng=('나이지리아','Nigeria','Africa/Lagos',7.5,9.1),nl=('네덜란드','Netherlands','Europe/Amsterdam',4.9,52.4),pl=('폴란드','Poland','Europe/Warsaw',21,52.2),cz=('체코','Czechia','Europe/Prague',14.4,50.1),se=('스웨덴','Sweden','Europe/Stockholm',18.1,59.3),no=('노르웨이','Norway','Europe/Oslo',10.7,59.9),pt=('포르투갈','Portugal','Europe/Lisbon',-9.1,38.7),cl=('칠레','Chile','America/Santiago',-70.7,-33.4),co=('콜롬비아','Colombia','America/Bogota',-74.1,4.7),pe=('페루','Peru','America/Lima',-77,-12),ar=('아르헨티나','Argentina','America/Argentina/Buenos_Aires',-58.4,-34.6),nz=('뉴질랜드','New Zealand','Pacific/Auckland',174.8,-41.3))
assert len(NX)==24
LL=dict(kr=(127,37.6),jp=(139.7,35.7),vn=(105.8,21),id=(106.8,-6.2),**{'in':(77.2,28.6)},th=(100.5,13.8),sg=(103.8,1.35),tw=(121.5,25),hk=(114.2,22.3),au=(149.1,-35.3),gb=(-.1,51.5),de=(13.4,52.5),fr=(2.35,48.9),it=(12.5,41.9),es=(-3.7,40.4),ch=(7.4,46.9),ca=(-75.7,45.4),br=(-47.9,-15.8),mx=(-99.1,19.4),ae=(54.4,24.5),sa=(46.7,24.7),za=(28.2,-25.7),us=(-77,38.9),cn=(116.4,39.9))
def project(pin,src=None):
    """이미 찍힌 24곳으로 지도의 비율을 읽어 새 24곳의 자리를 셈한다"""
    k=list(LL);x=np.array([pin[c][0] for c in k]);y=np.array([pin[c][1] for c in k]);lo=np.array([LL[c][0] for c in k]);la=np.array([LL[c][1] for c in k])
    fx=lambda lo,la:np.stack([np.ones_like(lo),lo,lo*la**2],-1);fy=lambda la:np.stack([np.ones_like(la),la,la**3],-1)
    cx=np.linalg.lstsq(fx(lo,la),x,rcond=None)[0];cy=np.linalg.lstsq(fy(la),y,rcond=None)[0]
    e=np.hypot(fx(lo,la)@cx-x,fy(la)@cy-y);assert e.max()<9,dict(zip(k,e.round(1)))
    return {c:[float(fx(np.array(v[3]*1.),np.array(v[4]*1.))@cx),float(fy(np.array(v[4]*1.))@cy)] for c,v in (src or NX).items()}
EN=[('First of 194 countries in the UN e-government survey','Korea returned to first place in the 2026 survey after 12 years.','UN E-Government Survey 2026'),
('First in the OECD Digital Government Index','Korea scored 0.95 in 2025. The member average is 0.70.','OECD Digital Government Index 2025'),
('Public data opened wide','0.95 in the OECD open data index, far above the average of 0.53.','OECD OURdata Index 2025'),
('Fourth in the Global Innovation Index, first in Asia','WIPO compared 139 economies in 2026.','WIPO Global Innovation Index 2026'),
('Downloaded more abroad than at home','Korean apps had 1.8 billion downloads abroad on Google Play in 2025, about 2.5 times the 730 million at home.','Public First report cited by Google Korea'),
('At work in the most populous markets','365 million downloads in India, 131 million in Indonesia and 123 million in Brazil.','Public First report, 2025'),
('76% of developers reach several countries','About 76 in 100 Korean developers on the App Store had downloads from more than one country.','Apple App Store study, 2025'),
('Sales in 30 overseas markets on average','Korean developers who earn abroad did so in an average of 30 markets.','Apple App Store study, 2025'),
('92% of mobile game downloads come from abroad','So does 49% of in-app revenue of Korean game companies.','Sensor Tower, Korea game market 2026'),
('Webtoons read in more than 150 countries','A webtoon service that began in Korea has about 145 million monthly users.','Webtoon Entertainment investor data, March 2026')]
WHY=[dict(ko=w[:3],en=EN[i],u=w[3]) for i,w in enumerate(W10)]+[
dict(ko=('세계은행 디지털정부 최고 등급','197개국을 견준 2025년 평가에서 가장 높은 A 등급에 들었습니다.','세계은행 거브테크 성숙도 지수 2025, 행정안전부'),en=('Top group in the World Bank GovTech index','Korea is in Group A, the highest of four, among 197 economies in 2025.','World Bank GovTech Maturity Index 2025'),u='https://mois.go.kr/eng/sub/a03/evaluationbyInternationalOrganizations/screen.do'),
dict(ko=('활동하는 앱 개발자, 3위에서 1위로','구글플레이에서 활동하는 개발자 순위가 2024년 3위에서 2025년 1위로 올랐습니다.','퍼블릭 퍼스트 보고서, 구글코리아'),en=('Active app developers, from third to first','Korea rose from third in 2024 to first in 2025 for active developers on Google Play.','Public First report, Google Korea'),u='https://blog.google/intl/ko-kr/products/android-play-hardware/2025-kr-play-android-impact/')]
assert len(WHY)==12
def apps():
    d=jl('/global/all-apps.json');I=d['i'];o=[];u=lambda x:x.replace('https://www.gipax.kr','')
    for g in d['g']:
        z=g[2]
        if g[0]=='외국어':z=[a for a in z if re.match(r'^[\x20-\x7e]+$',a[0])]
        seen=set();p=[]
        for a in z:
            if a[3] in seen or len(a[0])>22 or re.search('마약|임종|장례|사망|자살|유품|학대|범죄',a[0]+a[1]):continue
            seen.add(a[3]);p.append([a[0],a[1],u(a[2]),I[a[3]],g[0]])
            if len(p)==4:break
        p+=[[a[0],a[1],u(a[2]),I[a[3]],g[0]] for a in z if u(a[2]) not in [q[2] for q in p]][:4-len(p)]
        o+=p
    # 갈래가 스물다섯에서 늘어 옛 갈래는 셋씩, 혁신 앱 열 갈래는 셋이나 둘씩 모두 100개를 고른다(2027-01-02)
    nw=[g[0] for g in d['g'] if g[0].startswith('혁신 ')];q={g[0]:(3 if g[0] not in nw or nw.index(g[0])<5 else 2) for g in d['g']};by=[[x for x in o if x[4]==g[0]][:q[g[0]]] for g in d['g']]
    r=[z[k] for k in range(3) for z in by if k<len(z)];assert len(r)==100,len(r);return r
def tiers():
    """0원, 1,000~2,000, 3,000~4,000, 5,000, 10,000원대에 앱과 서류를 나눈다. 앱 값은 all-apps.json 다섯째 칸(ops/appprice), 서류는 200/find.json"""
    d=jl('/global/all-apps.json');u=lambda x:x.replace('https://www.gipax.kr','');AU={u(a[2]):a for g in d['g'] for a in g[2]};P=jl('/200/find.json')['p']
    val=lambda a:a[4] if len(a)>4 else 0;fr=[[a[0],x] for x,a in AU.items() if not val(a)]
    pick=[next(x for x in fr if x[1].startswith(s)) for s in('/in/ledger','https://baroapp.kr/apps/compound','/rcon/barcut','/bohumwhy/days','/hanpan/')]
    F=[[p[1],u(p[5])] for p in P if u(p[5]).split('#')[0] in AU and u(p[5]) not in AU and p[3] in(2000,4000)]
    big=sorted((val(a),[a[0],x]) for x,a in AU.items() if val(a)>=100000)
    ap=lambda lo,hi:sorted([[a[0],x,val(a)] for x,a in AU.items() if lo<=val(a)<hi],key=lambda x:x[2]);dc=lambda lo,hi:[[p[1],u(p[5]),p[3]] for p in P if lo<=p[3]<hi and u(p[5]) not in AU and not re.search('물풍선|충전권',p[1])]
    q=lambda lo,hi:sorted(ap(lo,hi)+dc(lo,hi),key=lambda x:x[2])
    return dict(lo={1000:q(1000,3000),3000:q(3000,5000)},n0=len(fr),free=pick,five=ap(5000,6000),ten=ap(10000,11000),doc=F,big=[[x[0],x[1],k] for k,x in big])
# 값별 앱의 1만~30만 원대와 50만, 100만 원대(2026-12-31 대표 지시: 마지막 줄은 왼쪽 50만, 가운데 100만, 오른쪽 330만 원부터). [아래 값, 한국어 설명, 영어 설명, 먼저 보일 상품 코드]
# 새로 만든 상품이 아니라 200/find.json 에 등록된 상품을 값으로 나눈 것이다. 먼저 보일 상품의 값이 바뀌면 그 칸에서 저절로 빠진다.
BAND=[(10000,'바로 받는 서식 묶음과 한 달 이용권, 맞춤 점검표입니다.','Form packs, one-month passes and checklists made for you.',['INSA-KIT','JS-AFTER','SAFE-PPE','CAMPUS-1','PAYSLIP-5']),
(20000,'무료 앱에서 먼저 셈해 보고 이어 쓰는 서식과 키트입니다.','Forms and kits that carry on from the free apps.',['BAD-ORDER','INSA-OFFBOARD','MAILORDER-8','PAYSLIP-8','SUBCONTRACT-10']),
(30000,'한 해 동안 쓰는 챙김장과 서식 묶음입니다.','Year-long planners and form sets.',['BIZ-Y1','ENG-REPORT','END-NOTE','EQ-RULE','BR-PRICE']),
(50000,'우리 회사 사정에 맞춘 실행표와 시작 키트입니다.','Action plans and starter kits made for your case.',['CASH-PLAN','SOLO-KIT','CDR-SETUP','SEN-PLAN','INTRO-1']),
(100000,'한 해 이용권과 월 관리, 상황별 한 벌입니다.','Yearly passes, monthly care and complete sets.',['SAFE-YEAR','WEB-CARE','RV-AUDIT','BIG-OPEN-3','BIG-HOME-3']),
(200000,'맡기면 만들어 드리는 자료와 영상, 과정입니다.','Documents, films and courses we make for you.',['INTRO-2','EX-SAMPLE','CC-NUM','TG-RFQ','BIZ-07']),
(300000,'수출, 홍보, 직원 서류를 한 번에 맡깁니다.','Export, publicity and staff paperwork, handled.',['BIZ-06','NEWS-PR','DUB-1','MG-LINK','CC-YEAR']),
(500000,'한 가지 일을 전문가에게 맡기거나 바이어와 매입처를 찾습니다.','One job done by a specialist, or a list of buyers.',['EX-MATCH','HD-CASH','AITX-DIAG','SK-BUYER','CF-MONTH']),
(1000000,'홈페이지, 직원 교육, 수출 준비처럼 한 사업을 통째로 맡깁니다.','A whole project: a website, staff training or export.',['WEB-SITE','CC-TEAM','KB-START','LIBRARY-2','BIZ-16'])]
def bands():
    P=jl('/200/find.json')['p'];o=[]
    for lo,ko,en,first in BAND:
        z=sorted((p for p in P if lo<=p[3]<lo+(10000 if lo<100000 else 100000 if lo<1000000 else 1000000)),key=lambda p:p[3]);by={p[0]:p for p in z}
        top=[by[c] for c in first if c in by];top+=[p for p in z if p not in top][:5-len(top)]
        r=lambda p:[p[1],p[5].replace('https://www.gipax.kr',''),p[3]]
        if z:o.append((lo,ko,en,[r(p) for p in top],[r(p) for p in z]))
    return o
def homes():
    s=open(R+'/../baroapp-kr/shared/gip-desk200.js',encoding='utf8').read();L=json.JSONDecoder().raw_decode(s[s.index('var L = [[')+8:])[0];G={}
    for x in L:
        if x[1]!='/lifesignal/' and x[3]:G.setdefault(x[2],[]).append(x)
    o=[];k=0
    while len(o)<30:
        for g in sorted(G):
            if k<len(G[g]) and len(o)<30:o.append(G[g][k])
        k+=1
    return [[x[0],x[1],x[3],x[4],x[5]] for x in o]
def books():
    D=jl('/holding/d.json')['b'];ok=[b[0] for b in D if b[3]];B=[x for x in jl('/../baroapp-kr/shared/books-data.json')['books'] if x[2] in ok];o=[]
    for x in B:
        f=f'books-cover-{x[1]}.jpg';o.append([x[2],x[3],x[7],x[8],'/'+f if os.path.exists(R+'/'+f) else ''])
    assert len(o)==20,len(o);o.sort(key=lambda x:x[4]=='');a=[x for x in o if x[4]];b=[x for x in o if not x[4]];z=[]
    while a or b:
        if a:z.append(a.pop(0))
        if b:z.append(b.pop(0))
    return z
if __name__=='__main__':
    t=tiers();print(len(apps()),[a[0] for a in apps()][:30]);print(t['n0'],t['free'],{k:len(v) for k,v in t['t'].items()},len(t['doc']),t['big']);print(homes());print([b[0] for b in books()]);print(project(jl('/ops/total/map.json')['pin']))
