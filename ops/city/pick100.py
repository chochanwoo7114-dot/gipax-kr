# 자치단체마다 맞춤 앱 100개: 지역 자료(인구, 나이, 면적, 바다, 인구감소), 2026년 공공앱 평가 263개, 위의 PICK 10개를 함께 씀
AGE=json.load(open(H+'/age26.json'));PUB=json.load(open(H+'/pub263.json'))
IN_=[(a,b,h) for a,b,h in re.findall(r"\('([a-z]+)','([^']+)','([^']*)','#",open(R+'ops/in_build.py').read())]
for a,b,h in IN_: A.setdefault('in/'+a,dict(id=a,s='in',n=b,h=h,g=b[0],c='날마다 쓰는 앱',no=[],ct=[]))
CAT['in']=['날마다 쓰는 앱']
def url(i): return f'/in/{A[i]["id"]}/' if A[i]['s']=='in' else f'/city/{A[i]["s"]}/{i}/'
FN=dict(건강='walk-log checkup-year bp-note',자전거='bike-return bike-share',통합='which-door minwon-letter',버스='bus-time bus-ask',도서관='library-due',관광='heritage-tour stamp-trip',안심='safe-home safe-call one-tap',상품권='gift-save local-money',소식='village-notice read-qr',재난='family-plan stock-list',신고='parking-report in/fix',걷기='walk-course stamp-trip',교통약자='ride-help access-check',택시='call-bus',주차='parking-fee',육아='toy-rental child-care',예약='facility-book',카드='benefit-find',박물관='heritage-tour read-qr',쇼핑몰='market-post farm-direct',환경='trash-week recycle-shop',농어업='pest-note spray-date farm-edu',복지='benefit-find emergency-aid')
FN={k:v.split() for k,v in FN.items()}
FNN=dict(건강='건강',자전거='자전거',통합='여러 민원과 혜택',버스='버스',도서관='도서관',관광='관광 안내',안심='안심 귀가와 안부',상품권='지역상품권',소식='소식 알림',재난='재난 안내',신고='불편 신고',걷기='걷기길',교통약자='교통약자 이동',택시='택시',주차='주차',육아='육아',예약='시설 예약',카드='혜택 카드',박물관='박물관',쇼핑몰='장터',환경='환경',농어업='농어업',복지='복지',교육='교육',대학='대학',행정='행정',기타='기타')
def pubs(c):
    o=[p for p in PUB if p[0]==c['p'] and (p[1]==c['n'] or (c['t']==0 and p[1]=='서울시립대학교'))]
    up=[p for p in PUB if c['t'] and p[0]==c['p'] and p[1]=='']
    tk=c['n'][:-1]+'톡';mv=[p for p in up if p[2]==tk];return o+mv,[p for p in up if p not in mv and not(c['p'].startswith('전북') and p[2].endswith('톡') and p[2]!='전북톡')]
def ko(w,a,b): k=ord(w[-1]);return w+(a if 0xac00<=k<=0xd7a3 and (k-0xac00)%28 else b)
RT=lambda c,k:AGE[str(c['i'])][k]/AGE[str(c['i'])][0]*100
KM={p:sum(c['km'] for c in C if c['p']==p and c['t']) for p in {c['p'] for c in C}}
def feat(c):
    a=AGE[str(c['i'])];km=c['km'] or KM[c['p']] or 0
    return dict(pop=a[0],km=km,d=a[0]/km if km else 0,old=RT(c,3),kid=RT(c,1),yng=RT(c,2),on=a[3],kn=a[1],yn=a[2])
BASE=[(5,'minwon-letter which-door parking-report emergency-aid benefit-find night-care fine-opinion scam-stop refuse-appeal answer-date in/once in/fix in/trash hospital-day care-grade basic-pension family-plan'),(4.2,'proxy-check move-report noise-log dump-report cctv-ask street-light bulky-waste trash-week pothole-claim med-list safe-call lost-elder jeonse-ratio jobless-pay wage-check easy-words due-calc reply-make read-qr walk-log one-tap contract-way'),(3.6,'info-request group-petition parking-ask site-noise lost-pet stock-list fire-check heat-check checkup-year go-together ride-help care-together fall-check school-way birth-todo child-care vaccine-baby library-due walk-course heritage-tour gift-save permit-check grant-papers shop-open house-fix-aid village-notice facility-book access-check stamp-trip council-list mask-info abuse-log faq-card one-page spend-rate crowd-safe alert-text press-draft title-check visit-note missed-aid patrol work-safe app-check in/qr in/scan in/talk in/lens in/ledger'),(3,'late-care multi-child scholarship senior-job meal-ask care-price kickboard banner-report smell-log slope-report bus-ask bus-time parking-fee bike-return delay-note refuse-note transfer-note repeat-close handover duty-roster event-order back-plan subsidy-settle audit-ready info-due late-fine pay-date vat-split work-spec quote-compare income-rate aid-notice complaint-count public-notice visitor-count work-notice snow-duty app-retire school-start toy-rental in/baby in/shift in/car in/read')]
B={}
for w,l in BASE:
    for i in l.split(): assert i in A,i;B[i]=w
for i in A: B.setdefault(i,2.2 if A[i]['s']!='in' else 1.2)
for i in ('in/tune','in/light','in/shoot','in/made','in/file','in/collage','in/moon'): B[i]=.5
def pick100(c):
    f=feat(c);n=nm(c);own,up=pubs(c);W={i:[B[i],None,0,0] for i in A}
    def r(w,ids,y,pub=0):
        for i in ids.split():
            assert i in A,i
            x=W[i];x[0]+=w if x[1] is None else w*.35
            if x[1] is None or w>x[2]: x[1]=y.strip();x[2]=w;x[3]=pub
    P=lambda v:f'{v:.1f}%'
    for k,(i,y) in enumerate(PICK[c['i']]): r(9-k*.2,i,y);W[i][3]=2
    g=collections.defaultdict(list)
    for p in own: g[p[7]].append(p)
    for fn,l in g.items():
        if fn not in FN: continue
        bad=[p for p in l if p[6]=='폐'];mid=[p for p in l if p[6]=='개'];p=(bad or mid or l)[0]
        y=f'폐기 권고를 받은 "{p[2]}"의 {FNN[fn]} 일 가운데 일부를 돕습니다.' if bad else f'"{p[2]}"{" 앱이" if not p[2].endswith("앱") else "이"} 개선 권고를 받은 {FNN[fn]} 분야입니다. 공식 앱과 함께 씁니다.' if mid else f'공식 앱 "{p[2]}"에 없는 준비와 기록을 보탭니다.'
        r(4 if bad else 2.6 if mid else 1.4,' '.join(FN[fn]),y,1)
    if own and any(p[6]!='유' for p in own): r(2.5,'app-check app-retire',f'개선이나 폐기 권고를 받은 앱이 {sum(p[6]!="유" for p in own)}개 있어 고칠지 내릴지 정해야 합니다.',1)
    o=f'65세 이상이 {F(f["on"])}명, {P(f["old"])}입니다. '
    if f['old']>=37: r(4,'safe-call care-together lost-elder one-tap go-together hospital-day meal-ask fall-check',o+'전국 22.3%보다 훨씬 많아 어르신과 가족을 돕는 앱을 앞에 둡니다.');r(3,'care-grade care-price med-list bp-note senior-job license-return visit-route care-cycle visit-note helper-match heat-check mobile-shop in/lens in/talk read-qr',o+'전국 22.3%보다 훨씬 많아 어르신과 가족을 돕는 앱을 앞에 둡니다.')
    elif f['old']>=27: r(3,'safe-call care-together lost-elder one-tap care-grade hospital-day senior-job',o+'전국 22.3%보다 많아 어르신과 가족을 돕는 앱을 앞에 둡니다.');r(2,'care-price med-list fall-check bp-note license-return care-cycle visit-note in/lens read-qr',o+'전국 22.3%보다 많아 어르신과 가족을 돕는 앱을 앞에 둡니다.')
    elif f['on']>=80000: r(1.6,'care-grade basic-pension safe-call senior-job fall-check',o+'비율은 낮아도 사람 수가 많습니다.')
    k=f'0세부터 9세까지 {F(f["kn"])}명, {P(f["kid"])}입니다. '
    if f['kid']>=6.8: r(3.6,'child-care late-care school-way vaccine-baby school-start toy-rental play-ask multi-child grandcare-log in/baby in/preg',k+'전국 5.6%보다 많습니다.')
    elif f['kid']>=5.8: r(2.2,'child-care late-care school-way vaccine-baby toy-rental multi-child grandcare-log school-start',k+'전국 평균 5.6%보다 조금 많습니다.')
    elif f['kid']<3.6: r(1.6,'birth-todo multi-child play-ask',k+'한 아이의 혜택도 놓치지 않게 합니다.')
    y=f'20세부터 39세까지 {F(f["yn"])}명, {P(f["yng"])}입니다. '
    if f['yng']>=27: r(3,'jeonse-ratio jobless-pay wage-check safe-home kickboard bike-return in/scan in/habit in/run debt-talk shop-open',y+'혼자 살고 일을 구하는 주민이 많습니다.')
    elif f['yng']>=24: r(1.8,'jeonse-ratio jobless-pay wage-check safe-home bike-return in/scan debt-talk',y+'집을 구하고 일하는 주민을 돕습니다.')
    elif f['yng']<14: r(1.6,'return-card empty-use job-fair people-plan',y+'돌아올 사람을 맞을 준비가 필요합니다.')
    if (c['t']==2 or c['dec']) and c['t']!=3: r(3,'farm-hands farm-pay farm-direct farm-ledger machine-rent spray-date wild-damage pest-note farm-edu village-minutes market-day village-notice call-bus mobile-shop','농사와 마을 일이 많은 곳에 맞춘 앱입니다.' if c['t']==2 else '농촌 마을이 함께 있어 농사와 마을 일을 돕습니다.');r(2.2,'farm-aid-sum season-worker drt-size bus-cost empty-danger empty-use house-fix-aid boiler-swap return-card solar-check','농사와 마을 일이 많은 곳에 맞춘 앱입니다.' if c['t']==2 else '농촌 마을이 함께 있어 농사와 마을 일을 돕습니다.')
    if c['dec']: r(2.6,'people-plan home-gift return-card contest-plan match-fund local-money empty-shop tour-money','인구감소지역이라 사람과 손님을 늘리는 일이 먼저입니다.')
    dn=f'1㎢에 {F(f["d"])}명이 삽니다. '
    if f['d']>=8000: r(3.2,'parking-ask parking-fee noise-log site-noise dump-report kickboard banner-report parking-rate enforce-rank bin-place dump-plan complaint-count noise-average window-staff rent-share apt-fee smell-log repeat-close',dn+'좁은 곳에 모여 살아 생기는 불편을 줄입니다.')
    elif f['d']>=1500: r(2.4,'parking-ask parking-fee noise-log apt-fee bus-ask dump-report site-noise parking-rate complaint-count enforce-rank truck-trips window-staff',dn+'아파트와 도로가 많은 도시의 불편을 다룹니다.')
    elif 0<f['d']<60: r(2,'slope-report patrol road-rank visit-route truck-trips drt-size stock-list',dn+'떨어져 있는 마을을 적은 사람으로 살핍니다.')
    if c['sea']: r(3,'flood-claim family-plan stock-list damage-sum pump-check alert-text','바다를 끼고 있어 태풍과 침수에 대비합니다.')
    if n in ISL: r(3.4,'hospital-day night-care in/once stock-list go-together','섬 지역이라 나가고 들어오는 준비가 더 필요합니다.')
    if n in BOR: r(2.4,'family-plan stock-list alert-text','접경 지역이라 대피 준비를 먼저 합니다.')
    if n in IND: r(2.6,'biz-visit wage-check visitor-words season-worker smell-log work-safe job-fair site-noise','공장이 많은 곳이라 일터와 외국인 주민을 돕습니다.')
    if n in TOUR and not(n=='중구' and c['p']!='서울특별시') or c['p']=='제주특별자치도': r(3,'stamp-trip heritage-tour crowd-safe visitor-count tour-money festival-money read-qr visitor-words access-check event-order bike-return in/phrase','손님이 많이 오는 곳이라 안내와 안전을 함께 챙깁니다.')
    if c['p'] in SNOW: r(3,'snow-salt snow-duty street-light slope-report','눈이 많은 곳이라 제설과 비탈길을 먼저 살핍니다.')
    if c['t']==0: r(3,'match-fund council-list council-answer damage-sum sample-size press-draft contest-plan promise-board per-head subsidy-settle people-plan bus-cost rule-notice home-gift','시·군·구를 묶어 일하는 본청 부서에 맞습니다.')
    if c['p'] in('경상북도','경상남도','대구광역시') and not c['sea']: r(2,'heat-check','여름이 더운 내륙이라 어르신을 먼저 살핍니다.')
    L=sorted(A,key=lambda i:(-W[i][0],i));gmax=36 if c['t'] else 50;out=[];gn=0
    for i in L:
        gov=A[i].get('k',A[i]['s'])=='g'
        if gov and gn>=gmax: continue
        gn+=gov;out.append((i,W[i][1],round(W[i][0],2),W[i][3]))
        if len(out)==100: break
    assert len({x[0] for x in out})==100
    return dict(l=out,f=f,own=own,up=up)
P100={c['i']:pick100(c) for c in C}

def groups(c):
    z=P100[c['i']]['l'];G=collections.OrderedDict()
    for i,y,w,p in z:
        if p==2: continue
        G.setdefault(('공공앱' if p==1 else y) or '',[]).append((i,y,p))
    com=G.pop('',[]);return [x for x in z if x[3]==2],G,com
