"""현지화 지원 분류. 이미 만든 홈과 앱을 모두 읽어 넷으로 나눈다. 새 홈·앱이 늘면 다시 돌리기만 하면 된다: python3 ops/support/scan.py
0 지금 열림(현지어) 1 말과 돈 단위만 바꾸면 됨 2 그 나라 법과 숫자까지 고쳐야 함 3 한국에서만 쓰는 것"""
import re,os,json,glob,html,collections
H=os.path.dirname(os.path.abspath(__file__));R=os.path.abspath(H+'/../..')+'/';O=R+'ops/'
D3=re.compile(r'주민센터|행정복지센터|정부24|국민연금|건강보험(?!료 어림)|장기요양|기초생활|기초연금|보훈|유공자|이장|통장님|반장|청약|전세|병역|예비군|수능|주민등록|인감|고용24|실업급여|워크넷|나라장터|한국장학재단|국가장학금|근로장학|학자금|새출발|신용회복|온누리|제로페이|지역화폐|고향사랑|읍면동|시군구|도로명|민방위|정책자금|지원금|바우처|보조금|국민신문고|정보공개|행정심판|등기부|내용증명|소액심판|전자소송|공수처|경찰서|가족관계|체류|비자|한국 첫|재개발|재건축|장애 등록|장애인 등록|장애인연금|산재|4대보험|두루누리|노란우산|하도급|가맹|의무고용|법정 교육|중대재해|조달|교육청|교권|학교폭력|늘봄|평생교육바우처|학점은행|공무원|의회|조례|국세|홈택스|종합소득|연말정산|원천세|세금계산서|간이과세|종부세|재산세|양도세|국비|군 복무|수사|재판|김장|제사|명절|추석|설날|떡국|한글|한영|맞춤법|사투리|등록금심의|군대|훈련소|이의신청서|119|112|서울|부산|경기|취득세|상속세|증여세')
C2=re.compile(r'[가-힣]+법(?:은|에|상|의|을| 제|\s*제?\d+조)|시행령|최저임금|부가세|근로기준|연차|퇴직금|수당|과태료|벌금|고용노동부|노동부|식약처|식품의약품|안전보건|환경부|소방|세법|세금|세무|공제|소멸시효|개인정보|저작권|LBN|TXN|LGN|HT\b|LB\b|LW\b|인증|허가|신고|보험|이자제한|법정|계약서|보증금|임대차|위자료|환불|청약철회|소비자|유언|상속|이혼|양육비|후견|장례|화장장|카카오|카톡|네이버|쿠팡|당근|배달의민족|토스|KTX|SRT|우체국|한전|수도사업소|1357|126|1350')
# 읽어 보고 손으로 고친 것
M2=set('''DSR 계산기|원고지 매수·원고료 계산기|지체상금 계산|선금 계산|대금 지급 기한|검수조서 만들기|업무추진비 점검|쪼개기 계약 점검|이해충돌 확인|공적조서 초안|의원 질문 답변서|민원 처리기한 계산|답변 받을 날 계산|하자 보수 기한|농약 마지막 날|아기 예방접종 날짜|학사경고 학생 묶기|정보공시 값 점검|기관평가 준비 순서|등록금 인상 한도|등록금 반환 계산|연구비 인건비 계산|간접비 계산|연구 참여 동의서|사진 사용 동의서|가지급금 이자 확인|납품 늦으면 물어낼 돈|도면 달라고 할 때|화장품 표시 확인|화장품 광고 위험한 말|GMP 갱신 준비 달력|플라스틱 부담금 어림|지정폐기물 보관 날짜|화학물질 관리표|귀마개 해야 하나|위험성평가 점수|안전교육 시간표|날아가는 용제 한 해 양|눈 씻는 곳 거리|새면 터질 수 있나|재생 재료 사용 알림|방 보러 갈 때|알바 그만두는 글|재난문자 글자 세기|지역상품권 예산|계절근로자 배정|초등학교 입학 준비|집수리 지원 준비|귀농 상담 카드|마음이 힘들 때|청년 창업 지원 준비|청구기호 읽기|책값 할인 계산|첫 카드 만들기 전에|비밀유지 약속서|업무협약서 초안|농업 교육 시간 채우기'''.split('|'));M3=set('입대 앞 할 일|전역하고 언제 복학할까|한국 학생 짝 맺기|한국어 수업 규모|한국어로 도와 달라고 말하기'.split('|'))
S=[];seen=set()
def add(u,n,h,sec,txt,kind,cls=None):
    if u in seen or not n or re.search('자주 묻는 질문|10가지 도구|불편과 해소',n) or u.startswith('/relief/'):return
    seen.add(u);p=n+' '+h;c=cls if cls is not None else 3 if D3.search(p) else 2 if C2.search(p) or len(re.findall(C2,txt))>=2 or len(D3.findall(txt))>=1 else 1
    if cls is None and sec>5:c=3 if '거래 불편' in n else max(c,2)  # 홈 화면은 통째로 옮겨 써야 하므로 '말만 바꾸면 됨'에 넣지 않는다
    if cls is None and c==2 and len(D3.findall(txt))>=6:c=3
    if cls is None:c=3 if n in M3 else 2 if n in M2 and c<2 else c
    g=('c' if re.search('한파|폭설|빙판|제설|동파|추운|겨울|난방|눈길',p) else '')+('p' if re.search('소주|맥주|주류|술집|돼지|삼겹|카지노|복권',p) else '')+('s' if re.search('황사|미세먼지',p) else '')
    S.append([u,n,h[:70],sec,c,kind,g])
def js(fs):
    for f in fs:
        for x in re.split(r"^(?=(?:A|Q|CK|SC|WR)\(')",open(f).read(),flags=re.M):
            m=re.match(r"(?:A|Q|CK|SC|WR)\('([^']+)','([^']*)','([^']*)','([^']*)'",x)
            if m:yield m[1],m[3],m[4],x
SEC=['현지 생활','자치단체','도서관','대학','중소기업','생활과 가게','생활 안내','전문 홈']
# 지금 현지어로 열린 것
for c in('us','cn','jp','in','id'):
    for d in['']+sorted(os.listdir(R+'local/'+c)):
        p=f'{R}local/{c}/{d+"/" if d else ""}index.html'
        if not os.path.exists(p) or d=='apps':continue
        t=open(p).read();ti=html.unescape(re.search('<title>(.*?)</title>',t)[1]).split('|')[0].strip();de=html.unescape(re.search('name="description" content="(.*?)"',t)[1]);add(f'/local/{c}/{d+"/" if d else ""}',ti,de,0,'',c,0)
J=lambda p:json.load(open(O+p))
for k in 'rg':
    for i,n,h,x in js([O+f'city/{k}.js']):add(f'/city/{k}/{i}/',n,h,1,x,'app')
for i,n,h,x in js([O+'libapp/l.js']):add(f'/libapp/{i}/',n,h,2,x,'app')
for i,n,h,x in js(sorted(glob.glob(O+'univ/[aptf].js'))):add(f'/univ/{i}/',n,h,3,x,'app')
for i,n,h,x in js(sorted(glob.glob(O+'sme/[cg][0-9].js'))):add(f'/sme/{i}/',n,h,4,x,'app')
B=R+'../baroapp-kr/data/apps.json'
if os.path.exists(B):
    j=json.load(open(B));j=j if isinstance(j,list) else j['apps']
    for a in j:
        q=R+'../baroapp-kr'+a['path']+'index.html';add('https://baroapp.kr'+a['path'],a['name'],a['tagline'],5,re.sub(r'<[^>]+>',' ',open(q).read()) if os.path.exists(q) else '','app')
elif os.path.exists(H+'/baro.json'):
    for r in json.load(open(H+'/baro.json')):
        if r[0] not in seen:seen.add(r[0]);S.append(r)
json.dump([r for r in S if r[3]==5],open(H+'/baro.json','w'),ensure_ascii=False,separators=(',',':'))
# 사이트맵에 있는 나머지 홈
sm=open(R+'sitemap.xml').read()
for u in re.findall(r'<loc>https://www\.gipax\.kr(/[^<]*)</loc>',sm):
    if re.match(r'/(local|city|libapp|univ|sme|global|world|en|zh|pay|homes|in|biz|branch)/',u) or u in('/',):continue
    p=R+u.strip('/');p=p+'/index.html' if os.path.isdir(p) else p
    if not os.path.isfile(p):continue
    t=open(p).read();m=re.search('<title>(.*?)</title>',t,re.S)
    if not m or 'noindex' in t[:3000]:continue
    ti=re.split(r'\s[|·—-]\s',html.unescape(m[1]))[0].strip()[:40];d=re.search('name="description" content="(.*?)"',t);x=re.sub(r'<script.*?</script>|<style.*?</style>|<footer.*?</footer>','',t,flags=re.S);x=re.sub(r'<[^>]+>',' ',x)
    add(u,ti,html.unescape(d[1]) if d else '',6 if re.match(r'/(teum|relief|agency|life)/',u) else 7,x,'home')
json.dump(dict(sec=SEC,items=S),open(H+'/all.json','w'),ensure_ascii=False,separators=(',',':'))
EN=json.load(open(H+'/en.json')) if os.path.exists(H+'/en.json') else {}
if __name__=='__main__':
    print('영어 이름 없는 앱',[r[1] for r in S if r[4]==1 and 1<=r[3]<=5 and r[0] not in EN])
    print(len(S),collections.Counter(r[4] for r in S));
    for i,s in enumerate(SEC):print(s,collections.Counter(r[4] for r in S if r[3]==i))
