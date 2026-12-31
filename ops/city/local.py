# 자치단체 243곳: 인구·면적·바다·인구감소지역으로 고른 앱 10개와 까닭
F=lambda n:f'{n:,.0f}'
ISL=set('옹진군 강화군 울릉군 신안군 완도군 진도군 남해군 거제시'.split());BOR=set('파주시 연천군 김포시 강화군 옹진군 철원군 화천군 양구군 인제군'.split())
IND=set('안산시 시흥시 구미시 포항시 창원시 여수시 광양시 당진시 서산시 아산시 거제시 군산시 평택시 화성시 이천시 울주군 영암군 음성군 진천군 칠곡군 김해시 양산시'.split());SNOW={'강원특별자치도'};TOUR=set('경주시 강릉시 속초시 여수시 전주시 통영시 단양군 평창군 정선군 담양군 순천시 남해군 거제시 태안군 보령시 부안군 해운대구 수영구 종로구 중구 가평군 양평군 제천시 안동시 양양군'.split())
def pick(c):
    p,k,n=c['pop'],c['km'],c['n'];d=p/k if k else 0;gun=c['t']==2;gu=c['t']==3;prov=c['t']==0;S=[]
    def a(w,i,why): S.append((w,i,why))
    dn=f'1㎢에 {F(d)}명이 삽니다' if d else '여러 시·군·구가 함께 있는 곳입니다'
    if gun or c['dec']:
        a(9.4,'call-bus',f'면적 {F(k)}㎢에 {F(p)}명이 흩어져 살아 버스가 뜸한 마을이 생깁니다.')
        a(9,'hospital-day','읍면 지역은 큰 병원까지 멀어 가는 날 계획이 필요합니다.')
        a(8.6,'machine-rent' if d<60 else 'farm-direct','농사짓는 주민이 많아 기계와 판로 비용을 아끼면 바로 도움이 됩니다.')
        a(8.2,'empty-use','비어 가는 집을 고칠지 빌려줄지 정할 때 씁니다.')
        a(7.4,'mobile-shop','가게가 먼 마을이 장보기 차를 부를 때 씁니다.')
        a(7.2,'care-together','혼자 사는 어르신이 살던 집에서 돌봄을 받게 돕습니다.')
    if c['dec']: a(9.8,'people-plan','인구감소지역입니다. 해마다 몇 명이 더 들어와야 하는지 바로 계산합니다.');a(8.8,'home-gift','고향사랑기부로 밖에 사는 출신 주민의 힘을 모읍니다.');a(8,'return-card','귀농·귀촌 상담이 다음 걸음으로 이어지게 합니다.')
    if d>=8000: a(9.6,'parking-ask',f'{dn}. 주차면이 모자란 골목을 숫자로 보여 줍니다.');a(9.1,'noise-log','다닥다닥 붙어 사는 곳이라 이웃 소음 상담이 잦습니다.');a(8.5,'parking-rate','동네별로 주차가 얼마나 모자란지 견줍니다.')
    elif d>=1500: a(9.1,'parking-report',f'{dn}. 민원 가운데 가장 많은 주정차 신고를 돕습니다.');a(8.3,'apt-fee','아파트 주민이 관리비를 견줄 수 있습니다.');a(7.9,'bus-ask','출퇴근 버스가 부족한 노선을 숫자로 알립니다.')
    elif not prov: a(8.1,'pothole-claim',f'면적 {F(k)}㎢의 긴 길을 관리합니다. 패인 길 피해를 바로 청구합니다.');a(7.7,'road-rank','고칠 길이 많을 때 순서를 정합니다.')
    if c['sea']: a(8.9,'flood-claim','바다를 끼고 있어 태풍과 침수 피해 신고가 늦지 않게 돕습니다.');a(8.4,'tour-money','바다를 찾는 손님이 하루 더 묵으면 얼마가 느는지 봅니다.')
    if n in ISL: a(9.7,'night-care','섬 지역이라 밤에 문 연 병원 찾기가 더 어렵습니다.')
    if n in BOR: a(8.7,'family-plan','접경 지역이라 가족이 만날 곳을 미리 정해 둡니다.')
    if n in IND: a(8.8,'biz-visit','공장이 많은 곳이라 기업의 어려움을 부서로 바로 넘깁니다.');a(8,'season-worker' if gun else 'visitor-words','외국인 주민과 일하는 창구에 필요합니다.')
    if n in TOUR and not(n=='중구' and c['p']!='서울특별시'): a(9.2,'crowd-safe','사람이 몰리는 곳이라 밀집 정도를 먼저 계산합니다.');a(8.6,'visitor-count','축제 방문객을 부풀리지 않고 셉니다.')
    if c['p'] in SNOW: a(9.3,'snow-salt','눈이 많은 곳이라 제설 자재를 미리 셉니다.');a(8.5,'snow-duty','골목 눈을 이웃이 나눠 치웁니다.')
    if gu: a(8.8,'jeonse-ratio','세 들어 사는 주민이 많아 전세 위험을 먼저 봅니다.');a(8.2,'rent-share','골목 가게의 월세 부담을 계산합니다.');a(7.8,'complaint-count','쏟아지는 민원을 종류별로 바로 셉니다.');a(7.5,'site-noise','공사장이 많은 도심이라 소음 기준을 확인합니다.')
    if c['t']==1: a(8.6,'child-care','일하는 부모가 맡기는 비용을 견줍니다.');a(8,'dump-report','빌라와 원룸 골목의 투기를 신고합니다.');a(7.6,'empty-shop','빈 점포를 몇 곳 살릴 수 있는지 봅니다.')
    if prov: 
        for w,i,y in((9.8,'match-fund','시·군·구와 나누는 사업비를 바로 계산합니다.'),(9.5,'council-list','의회 자료 요구가 겹치는지 먼저 봅니다.'),(9.3,'damage-sum','시·군·구 피해 숫자를 한 번에 더합니다.'),(9.1,'sample-size','주민 설문에 몇 명이 필요한지 계산합니다.'),(9,'which-door','어느 기관에 말해야 할지 주민이 바로 찾습니다.'),(8.9,'jobless-pay','일자리를 잃은 주민이 날짜를 놓치지 않습니다.'),(8.8,'emergency-aid','생계가 막힌 주민이 바로 신청합니다.'),(8.7,'bus-cost','적자 노선의 승객 한 명 비용을 봅니다.'),(8.6,'press-draft','보도자료 첫 문장을 바로 씁니다.'),(8.5,'night-care','밤과 휴일에 문 연 병원 찾는 순서를 안내합니다.')): a(w,i,y)
    if 0<p<25000: a(9.15,'visit-route',f'주민 {F(p)}명이 넓게 살아 적은 직원으로 방문 순서를 짜야 합니다.');a(8.55,'care-cycle','혼자 사는 어르신을 며칠마다 확인할지 정합니다.')
    if k>=900: a(9.05,'wild-damage',f'면적 {F(k)}㎢에 산과 밭이 많아 멧돼지와 고라니 피해 신고가 필요합니다.');a(8.3,'patrol','떨어져 있는 시설을 같은 기준으로 살핍니다.')
    if 0<k<=20: a(8.95,'bike-share',f'면적 {k:.0f}㎢의 작은 도심이라 자전거와 버스 가운데 싼 쪽을 견줍니다.');a(8.35,'bin-place','좁은 골목에 수거함을 몇 개 놓을지 셉니다.')
    if d>=16000: a(9.35,'dump-report',f'{dn}. 골목 투기 신고가 바로 이어지게 합니다.');a(8.7,'enforce-rank','단속할 구간의 순서를 정합니다.')
    if p>=500000 and not prov: a(9.25,'complaint-count',f'주민 {F(p)}명의 민원을 종류별로 바로 셉니다.');a(8.65,'drt-size','버스가 닿지 않는 동네에 부르는 버스 대수를 정합니다.')
    if 100000<=p<200000: a(8.75,'empty-shop','원도심의 빈 점포를 몇 곳 살릴 수 있는지 봅니다.')
    if 200000<=p<350000: a(8.72,'late-care','아이 키우는 집이 많아 저녁 돌봄 수요를 모읍니다.')
    if c['p'] in('경상북도','경상남도','대구광역시') and not c['sea'] and k>100: a(8.78,'heat-check','여름이 더운 내륙이라 어르신 안부를 먼저 살핍니다.')
    if c['p'] in('전북특별자치도','전남광주통합특별시','충청남도') and gun: a(8.92,'farm-pay','논농사가 많아 직불금이 줄지 않게 점검합니다.');a(8.62,'spray-date','수확 전 농약 날짜를 셉니다.')
    if c['p']=='제주특별자치도': a(9.9,'crowd-safe','한 해 내내 손님이 오는 곳이라 밀집을 먼저 계산합니다.')
    a(8.45,'minwon-letter',f'주민이 {c["to"]}에게 낼 민원 글을 한 번에 씁니다.')
    a(8.35,'due-calc','민원 답변이 늦지 않게 기한을 셉니다.')
    if p>=300000: a(8.1,'window-staff',f'주민 {F(p)}명이 찾는 창구의 인원을 맞춥니다.')
    a(7.3,'safe-call','떨어져 사는 가족이 안부 전화를 나눕니다.');a(7.1,'contract-way','작은 계약의 방법을 바로 가늠합니다.');a(7,'easy-words','공문을 주민 말로 바꿉니다.');a(6.9,'scam-stop','전화 사기에 쓸 말과 순서를 준비합니다.');a(6.5,'basic-pension','기초연금 신청 날짜를 알려 줍니다.')
    seen=set();out=[];cat={}
    for w,i,y in sorted(S,key=lambda z:-z[0]):
        k_=(A[i]['s'],A[i]['c'])
        if i in seen or cat.get(k_,0)>=2: continue
        g=sum(1 for o in out if A[o[0]]['s']=='g')
        if A[i]['s']=='g' and g>=4 or A[i]['s']=='r' and len(out)-g>=7: continue
        seen.add(i);cat[k_]=cat.get(k_,0)+1;out.append((i,y))
        if len(out)==10: break
    assert len(out)==10,(n,len(out));return out
def q(c,i):
    v={'people-plan':'n','sample-size':'n'}.get(i);return f'?c={c["i"]}'+(f'&v.{v}={c["pop"]}' if v and c['pop'] else '')
nm=lambda c:c['n'] or c['p'];fl=lambda c:(c['p']+' '+c['n']).strip()
WR=json.loads(subprocess.check_output(['node','-e',"global.window=global;require(process.argv[1]);console.log(JSON.stringify(FD.map(x=>[x.id,x.n])))",R+'forms/write/defs.js']))
MW=['which-door','minwon-letter','answer-date','refuse-appeal','info-request','fine-opinion','group-petition','benefit-find','proxy-check','move-report']
PK=[('기본 100종',2400000,40),('확장 200종',4600000,80),('전체 300종',6600000,120),('넉넉한 400종',8600000,160),('모두 담은 500종',10200000,200)]
HOME=['자치단체 이름과 담당 부서 전화가 들어간 첫 화면','우리 지역에 맞춘 앱 10개','주민 앱 100개(공통 무료)와 부서 앱 100개','주민 서식 20종과 민원 종합 화면','큰 글씨, 소리로 듣기, 워드로 받기','휴대폰과 컴퓨터 화면','누리집에 붙일 단추와 QR 안내문','잘못된 내용은 12개월 동안 고침']
def buy(c=None):
    who=nm(c)+' ' if c else '';rq=f'/biz/?org={fl(c)}&seg=2#req' if c else '/biz/?seg=2#req'
    return f'''<h2>주민 앱 100개는 243곳 모두 무료입니다</h2><p>계약하지 않아도 자치단체 누리집에 단추나 주소로 연결해 쓰실 수 있습니다. 주민도 가입과 요금 없이 씁니다.</p><div class="bs" style="margin:14px 0 30px"><a class="bt" href="/city/r/">무료 앱 100개 보기</a></div><div class="buy"><h2>{who}전용 홈페이지 만들기</h2><strong class="pr">11,000,000원</strong><p>부가세를 넣은 값입니다. 243곳 모두 같습니다. 부가세를 뺀 추정가격은 10,000,000원으로, 1인 견적 수의계약 금액 기준(2천만 원 이하) 안입니다. 계약 방법은 계약 부서에서 정합니다.</p><ul>{''.join(f'<li>{x}</li>' for x in HOME)}</ul><p style="margin-top:14px">서버 이용료와 웹 접근성 인증 심사비는 들어 있지 않습니다.</p><div class="bs"><a class="bt" href="{E(rq)}">제작 신청</a><a class="ln" href="tel:027833114">02-783-3114</a></div></div>
<h3 class="hd">더 넣고 싶다면</h3><table class="st"><tbody><tr><th scope="row">말하는 홈페이지 키트</th><td>기본에 우리 지역 전용 보이스 봇과 단독 도메인 연결을 더합니다</td><td class="n"><b>14,000,000원</b><br>부가세 별도</td></tr><tr><th scope="row">모두 담은 홈페이지 키트</th><td>말하는 키트에 우리 지역 앱 2개, 1년 관리, 직원 교육을 더합니다</td><td class="n"><b>18,000,000원</b><br>부가세 별도</td></tr></tbody></table><div class="bs"><a class="ln" href="/city/kit/">키트와 옵션 값 모두 보기</a><a class="ln" href="/city/kit/#menu">누리집에 메뉴 붙이기</a><a class="ln" href="/libapp/">도서관 앱 100</a></div>
<h3 class="hd">서식과 앱을 1년 쓰는 묶음</h3><table class="st"><thead><tr><th>묶음</th><th>들어가는 것</th><th class="n">1년 이용료 (부가세 별도)</th></tr></thead><tbody>{''.join(f'<tr><th scope="row">{a}</th><td>생활 서식과 안내 {a.split()[-1]} + 주민 앱 100개(무료) + 부서 앱 {b//2}개{" + 우리 지역 맞춤 앱 10개" if b==200 else ""}</td><td class="n"><b>{F(p)}원</b></td></tr>' for a,p,b in PK)}</tbody></table>'''
import collections
PICK={c['i']:pick(c) for c in C};cnt=collections.Counter()
exec(open(H+'/pick100.py').read())
exec(open(H+'/sec100.py').read())
for c in C:
    P_=PICK[c['i']];cnt.update(i for i,_ in P_);u=f'/city/{c["i"]}/';U.append(u);n=nm(c)
    fact=[f'인구 {F(AGE[str(c["i"])][0])}명 (2026년 11월)',f'면적 {F(c["km"])}㎢' if c['km'] else '','인구감소지역' if c['dec'] else '','바다를 낀 곳' if c['sea'] else ''];fact=', '.join(x for x in fact if x)
    why=''.join(f'<li class="{A[i]["s"]}">{ic(A[i]["g"])}<div><a href="/city/{A[i]["s"]}/{i}/{E(q(c,i))}">{E(A[i]["n"])}</a><p>{E(y)}</p></div></li>' for i,y in P_)
    near=[x for x in C if x['p']==c['p'] and x is not c][:40]
    put(f'{c["i"]}/index.html',head(f'{fl(c)} 주민 앱과 서식 | 우리 동네 앱',f'{n}에 먼저 필요한 앱 10개, 민원 글과 서식을 무료로 씁니다. 민간 안내입니다.',u)+f'''<body>{NAV}<main><div class="w"><div class="sign"><h1>{E(n)}에 먼저 필요한<br>앱 열 가지</h1><p>{E(fact or c['p']+' 전체를 위한 화면입니다.')}</p></div><p class="nt">{E(n)} 공식 누리집이 아닙니다. 지팍스 오르빗(GIPAX ORBIT)이 만든 민간 안내입니다.</p>
<section><h2>우리 지역 맞춤 앱 10</h2><p>인구, 면적, 바다, 인구감소지역 여부로 골랐습니다. 열면 받는 곳에 "{E(c['to'])}"이 들어갑니다. 초록은 주민용, 파랑은 부서용입니다.</p><ul class="why">{why}</ul></section></div>
{sec100(c)}
<section class="tint" id="minwon"><div class="w"><h2>민원 종합 서비스</h2><p>어디에 말할지 찾고, 글을 쓰고, 답변 날짜를 세고, 거부되면 이의까지 이어집니다.</p><ul class="ap">{''.join(li(A[i],f'?c={c["i"]}') for i in MW)}</ul></div></section>
<section><div class="w"><h2>주민 전용 서식과 양식</h2><p>빈칸을 채우면 글이 완성됩니다. 가입하지 않고 무료로 씁니다.</p><ul class="chips">{''.join(f'<li><a href="/forms/write/{i}/">{E(x)}</a></li>' for i,x in WR)}</ul><p style="margin-top:18px"><a href="/forms/">양식 백화점 610종</a> &nbsp; <a href="/library/">GIP 자료실</a> &nbsp; <a href="/teum/">생활 안내 1,000가지</a></p><h3 class="hd">더 많은 앱</h3><ul class="chips"><li><a href="/city/r/">주민 앱 100개</a></li><li><a href="/city/g/">부서 앱 100개</a></li><li><a href="/city/n/">새 앱 12개</a></li></ul></div></section>
<section class="tint" id="buy"><div class="w">{buy(c)}</div></section>
<section><div class="w"><h2>{E(c['p'])}의 다른 곳</h2><ul class="chips">{''.join(f'<li><a href="/city/{x["i"]}/">{E(nm(x))}</a></li>' for x in near) or '<li><a href="/city/#local">다른 지역 고르기</a></li>'}</ul></div></section></main>{FOOT}<script>try{{localStorage.setItem('gip-city','{c["i"]}')}}catch(e){{}}</script>{BOT}</body></html>''')
json.dump({c['i']:dict(c,pick=PICK[c['i']],p100=dict(l=P100[c['i']]['l'],f=P100[c['i']]['f'],own=P100[c['i']]['own'],up=P100[c['i']]['up'],g=[[y,[x[0] for x in l]] for y,l in groups(c)[1].items()],com=[x[0] for x in groups(c)[2]])) for c in C},open(H+'/picks.json','w'),ensure_ascii=False)
reg=collections.OrderedDict()
for c in C: reg.setdefault(c['p'],[]).append(c)
U.append('/city/')
SWAP=[('마을 소식',16,'village-notice'),('관광, 문화재, 박물관',10,'heritage-tour'),('버스와 이동',6,'bus-time call-bus ride-help'),('도서관',7,'library-due'),('안부 확인',2,'safe-call'),('재난 안내',1,'family-plan stock-list'),('걷기길',3,'walk-course'),('농사',3,'pest-note farm-edu'),('주차',3,'parking-fee'),('장터',2,'market-post'),('혜택과 복지',2,'benefit-find emergency-aid'),('학교 안전',2,'school-accident'),('육아, 자전거, 에너지, 시설 예약, 청원, 빚 상담',6,'toy-rental bike-share solar-check facility-book group-petition debt-talk')]
assert sum(x[1] for x in SWAP)==63
SRC_=[('민원의 절반 이상은 교통','2025년 6월부터 12월까지 온라인 민원 662만여 건 가운데 교통이 56.4%였습니다.','세계일보, 2026년 2월','https://www.segye.com/newsView/20260202515757'),('마을 병원과 버스가 멉니다','읍면 안에 병·의원이 없는 마을이 44.8%, 걸어서 15분 안에 대중교통이 없는 마을이 2,482곳입니다.','2025년 농림어업총조사, 2026년 12월','https://supple.kr/news/cmxpjyk5j2p4x4etik7suq3hi'),('자료 만들다 민원이 밀립니다','아산시 공무원 조사에서 84%가 의회 자료 요구로 본래 일이 늦어진 적이 있다고 답했습니다.','백제뉴스, 2026년 3월','http://www.ebaekje.co.kr/news/articleView.html?idxno=196400'),('줄여야 할 앱이 있습니다','공공앱 629개 가운데 76개가 폐기 권고를 받았습니다. 그래서 설치하지 않고 바로 열리게 만들었습니다.','폐기 권고 사유 보기','#why')]
WHY='''<h2>공공앱 76개는 왜 폐기 권고를 받았나요</h2><p>행정안전부가 2026년에 공공앱 629개를 평가해 60점에 못 미친 76개에 폐기를 권고했습니다. 공개된 명단의 숫자로 나눠 보았습니다. 두 가지에 함께 드는 앱도 있습니다.</p><table class="st"><thead><tr><th>모습</th><th class="n">앱 수</th><th>우리 동네 앱은</th></tr></thead><tbody><tr><th scope="row">2년 넘게 업데이트가 없거나 날짜가 비어 있음</th><td class="n"><b>51개</b></td><td>한 곳에서 고치면 243곳 화면이 함께 바뀝니다.</td></tr><tr><th scope="row">올해 다운로드가 100회 미만이거나 숫자가 없음</th><td class="n"><b>22개</b></td><td>내려받지 않고 주소를 누르면 바로 열립니다.</td></tr><tr><th scope="row">올해 1만 회 넘게 받았는데도 폐기 권고</th><td class="n"><b>12개</b></td><td>많이 써도 관리가 멈추면 안 됩니다. 고친 날짜를 화면에 적습니다.</td></tr></tbody></table><p style="margin-top:14px">76개를 모두 없애면 한 해 약 10억 원이 줄 것으로 추산됐습니다. 앱마다의 점수와 사유는 명단에 나와 있지 않습니다. 출처: <a href="https://www.mois.go.kr/frt/bbs/type001/commonSelectBoardArticle.do?bbsId=BBSMSTR_000000000015&amp;nttId=132009" target="_blank" rel="noopener">행정안전부 공개 자료</a>, <a href="https://www.fnnews.com/news/202612221454542167" target="_blank" rel="noopener">파이낸셜뉴스</a>, 2026년 12월</p>
<h3 class="hd">최우수로 뽑힌 앱 5개는 이렇게 다릅니다</h3><p>629개 가운데 90점 이상이고 많이 내려받은 앱에서 다섯 개가 뽑혔습니다. 다섯 모두 한 가지 일을 끝까지 맡습니다. 반대로 폐기 권고 76개 가운데 57개는 자치단체 앱이었습니다. 평가를 받은 자치단체 앱 263개의 22%입니다.</p><table class="st"><thead><tr><th>최우수 앱</th><th>맡은 일</th><th>우리 동네 앱은</th></tr></thead><tbody><tr><th scope="row">AI 이삭이<br>농촌진흥청</th><td>아픈 작물 사진을 올리거나 말로 물어 농사 문제 풀기</td><td>병 이름은 이삭이에 묻도록 잇고, <a href="/city/r/pest-note/">번진 정도 세기와 상담 글</a>을 맡습니다.</td></tr><tr><th scope="row">홈택스<br>국세청</th><td>세금 신고와 내기</td><td>같은 일을 다시 만들지 않습니다.</td></tr><tr><th scope="row">서울안심이<br>서울시</th><td>밤길 안전 귀가</td><td>가족끼리 정하는 <a href="/city/r/safe-home/">안심 귀가 약속</a>을 맡습니다. 위급하면 112입니다.</td></tr><tr><th scope="row">코레일+<br>한국철도공사</th><td>기차표 사기</td><td>같은 일을 다시 만들지 않습니다.</td></tr><tr><th scope="row">레드커넥트<br>대한적십자사</th><td>헌혈 예약과 기록</td><td>같은 일을 다시 만들지 않습니다.</td></tr></tbody></table><p style="margin-top:14px">우리 동네 앱은 정부 평가를 받는 공공앱이 아니라 민간 앱입니다. 위 다섯 기관과 제휴한 것도 아닙니다. 출처: <a href="https://www.ajunews.com/view/20261222132254119" target="_blank" rel="noopener">아주경제</a>, <a href="https://www.nocutnews.co.kr/news/6625383" target="_blank" rel="noopener">노컷뉴스</a>, 2026년 12월</p>
<h3 class="hd">필요한 기능의 일부는 무료 앱이 돕습니다</h3><p>76개 가운데 우리 무료 앱이 일부라도 도울 수 있는 앱은 63개로 보았습니다. 기능은 앱 장터 설명과 보도, 앱 이름으로 나눴습니다. 앱을 옮긴 것이 아니라 같은 일을 돕는 화면을 새로 만들었습니다. 실시간 버스 위치, 책 검색, 예약, 결제, 쇼핑몰, 자동 안부 확인은 각 기관에서 하셔야 합니다.</p><table class="st"><thead><tr><th>기능</th><th class="n">폐기 권고 앱</th><th>대신 쓰는 무료 앱</th></tr></thead><tbody>'''+''.join(f'<tr><th scope="row">{t}</th><td class="n">{k}개</td><td>'+', '.join(f'<a href="/city/r/{i}/">{E(A[i]["n"])}</a>' for i in l.split())+'</td></tr>' for t,k,l in SWAP)+'</tbody></table>'
opt=''.join(f'<optgroup label="{E(p)}">'+''.join(f'<option value="{c["i"]}">{E(nm(c))}</option>' for c in l)+'</optgroup>' for p,l in reg.items())
put('index.html',head('우리 동네 앱 | 243개 자치단체 주민과 부서를 위한 앱','시·군·구를 고르면 우리 지역에 맞는 앱 10개와 민원 글, 서식이 열립니다. 주민 앱 100개, 부서 앱 100개.','/city/',x='<style>.pk{display:grid;grid-template-columns:minmax(0,1fr) auto;gap:10px;max-width:560px;margin-top:22px;color:var(--i)}.pk select{border:0;font-size:1.15rem;font-weight:600;min-height:58px}.pk button{background:var(--y);color:var(--i);border:0;min-height:58px;padding:0 28px;font-size:1.1rem}.pk label{color:#fff;grid-column:1/-1;margin:0}@media(max-width:480px){.pk{grid-template-columns:minmax(0,1fr)}}details{border-top:1px solid var(--l)}summary{padding:14px 0;font-weight:700;font-size:1.1rem;cursor:pointer;min-height:50px}details .chips{padding:0 0 18px}.fx{list-style:none;margin:0;padding:0;display:grid;grid-template-columns:1fr 1fr;gap:26px 40px}@media(max-width:820px){.fx{grid-template-columns:minmax(0,1fr)}}</style>')+f'''<body>{NAV}<main><div class="w"><div class="sign"><h1>우리 동네를 고르면<br>필요한 앱이 열립니다</h1><p>설치와 가입이 없습니다. 주민은 무료로 씁니다.</p><form class="pk" id="pk"><label for="ps">시·도와 시·군·구</label><select id="ps">{opt}</select><button class="bt" type="submit">열기</button></form></div></div>
<section><div class="w"><h2>주민이 먼저 찾는 앱</h2><ul class="ap">{''.join(li(A[i]) for i in('minwon-letter','parking-report','which-door','hospital-day','care-grade','noise-log','fine-opinion','emergency-aid','jeonse-ratio','scam-stop'))}</ul><div class="bs"><a class="bt" href="/city/r/">주민 앱 100개 모두 보기</a></div></div></section>
<section class="tint"><div class="w"><h2>일이 생겼을 때 바로 여는 앱 셋</h2><ul class="fx"><li><h3><a href="/in/once/">한 번만 적기</a></h3><p>이사, 출생, 사망 같은 일이 생기면 이름과 주소를 한 번만 적습니다. 할 일과 마감일, 가져갈 서류, 낼 글이 함께 나옵니다.</p></li><li><h3><a href="/in/trash/">버리는 법</a></h3><p>물건 이름을 넣거나 말하면 어디에 버릴지 알려 줍니다. 우리 동네 요일도 전날 알려 줍니다.</p></li><li><h3><a href="/in/fix/">동네 고장 신고</a></h3><p>사진에 날짜와 자리를 적어 담당이 바로 알아볼 신고 글로 만듭니다.</p></li></ul></div></section>
<section><div class="w"><h2>부서에서 먼저 찾는 앱</h2><ul class="ap">{''.join(li(A[i]) for i in('due-calc','reply-make','mask-info','council-list','contract-way','easy-words','income-rate','crowd-safe','press-draft','people-plan'))}</ul><div class="bs"><a class="bt" style="background:var(--b);border-color:var(--b)" href="/city/g/">부서 앱 100개 모두 보기</a></div></div></section>
<section class="tint"><div class="w"><h2>왜 이 앱들인가요</h2><ul class="fx">{''.join(f'<li><h3>{a}</h3><p>{b}</p><a href="{u}"{"" if u[0]=="#" else " target=_blank rel=noopener"}>{c}</a></li>' for a,b,c,u in SRC_)}</ul></div></section>
<section id="why"><div class="w">{WHY}</div></section>
<section class="tint" id="buy"><div class="w">{buy()}</div></section>
<section id="local"><div class="w"><h2>243곳 화면</h2>{''.join(f'<details{" open" if k==0 else ""}><summary>{E(p)} ({len(l)}곳)</summary><ul class="chips">'+''.join(f'<li><a href="/city/{c["i"]}/">{E(nm(c))}</a></li>' for c in l)+'</ul></details>' for k,(p,l) in enumerate(reg.items()))}</div></section></main>{FOOT}
<script>(function(){{var s=document.getElementById('ps');try{{var v=localStorage.getItem('gip-city');if(v&&s.querySelector('option[value="'+v+'"]'))s.value=v}}catch(e){{}}document.getElementById('pk').onsubmit=function(e){{e.preventDefault();location.href='/city/'+s.value+'/'}}}})()</script>{BOT}</body></html>''')
put('icon.svg','<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 64 64"><rect width="64" height="64" rx="14" fill="#00613a"/><rect x="5" y="5" width="54" height="54" rx="10" fill="none" stroke="#fff" stroke-width="2.5"/><path d="M32 13 45 27h-8v10h12v12H15V37h12V27h-8z" fill="#fff"/><path d="M15 43h34" stroke="#ffd400" stroke-width="4"/></svg>')
print('서로 다른 묶음',len({tuple(i for i,_ in x) for x in PICK.values()}),'쓰인 앱',len(cnt),cnt.most_common(6))
