"""앱마다 무료인지 유료인지, 유료면 얼마인지 정한다(2026-12-31 대표 지시). 기준 글은 RULES.md. 값은 부가세 포함, 1년.
무료 기준 열 가지 가운데 하나에 맞으면 무료다. 맞지 않으면 아래 price() 가 값을 정한다. 번호는 ids.json 에 한 번 적으면 바꾸지 않는다(팔린 이용권이 가리키는 번호)."""
import json,re,os,html
A=os.path.dirname(os.path.abspath(__file__));R=os.path.dirname(os.path.dirname(A))
U=lambda x:x.replace('https://www.gipax.kr','')
W={1:'생명과 안전',2:'방금 돈을 잃었거나 빚에 몰린 때',3:'어린이, 장애인, 어르신',4:'자치단체 주민 앱',5:'홈과 상품의 첫 화면',6:'갈래마다 맛보기',7:'어디서나 거저 되는 간단한 도구',8:'게임',9:'광고로 운영하는 바로앱',10:'나라마다 하나'}
home=open(R+'/pay/gpx-home.js',encoding='utf8').read();RG=re.search(r"var RG = '([a-z]+)'",home)[1];TF={int(x) for x in re.search(r'var FREE = \[([\d, ]+)\]',home)[1].split(',')}
SAFE=re.compile(r'학대|실종|성범죄|가정폭력|스토킹|응급|자살|화재 때|불이 났|재난|죽고|협박|딥페이크|독버섯|가스 새')
NAME1={'마음이 힘들 때','상담센터 첫 신청 글','혼자 아플 때','건강한 사이 점검','모임에서 안전하게','딥페이크와 사진 피해 막기','캠퍼스 재난 때','일하다 다쳤을 때','혼자 사는 집 안전','수상한 모임 거르기','이상한 알바 거르기','세제 섞으면 안 되는 것 확인','집 안전 점검','전기장판 안전 점검','약 뿌리기 전 안전 점검','전기 차단기 내려갈 때','외로울 때 할 일','아플 때 순서','안부 확인 약속','못 쓰는 약 버리는 순서','약 먹었나요','구조 신호','맥박 세기','폭언 대응 기록','곤란한 때 할 말','어린이 행사 안전 점검','ID Theft First 48 Hours'}
NAME2={'돈을 보낸 뒤 첫 한 시간','전화로 읽을 말','구제 신청 끝나는 날','내 통장이 갑자기 묶였을 때','이 전화 진짜일까','개인정보를 알려 줬을 때','중고 거래 사기 셈과 증거','가족 비밀 물음','늦게 보내기 셈','돌려받을 돈 어림','잘못 보낸 돈 되찾기','내 연체에 맞는 창구','빚 독촉 횟수 세기','채무조정 부탁하는 글','먼저 남겨 둘 생활비','월급이 압류되면 얼마 남나','오래된 빚, 갚기 전에','한 달 버틸 돈 순서','카드 잃어버린 지금','리딩방 가려내기','중개수수료 불법인지 보기','급한 돈 어디서 구할까','밀린 알바비 달라는 글','사기 문자 거르기','휴대폰을 잃어버렸을 때','숨은 돈 찾는 순서'}
CAT2=('사기, 불법 사금융','생계, 긴급 지원','빚, 파산, 대출')
NAME3={'글자로 대화','글자 돋보기','글 읽어 주기','색 이름 말해 주기','글자 따라 쓰기','구구단 도장 깨기','받아쓰기 불러 주기','쉬운 책 부탁하기','수어와 자막 부탁하기','휠체어로 가기 전 확인','큰글자책 고르기','책 집으로 받기','다른 나라 말 책 부탁하기','안내판 쉬운 말','유학생 첫 90일','한국어로 도와 달라고 말하기','읽기표','부모님 통장 지키기 설정','안 받고 계신 할인','방문 돌봄 일지'}
CAT3=('장애인 생활, 이동',)
NAME7={'시간 더하기','점수판','여러 사람 초시계','여러 개 세기','사다리 타기','둘 중 고르기','점심 정하기','화면 자','수평 맞추기','박자 맞추기','키보드 눌림 점검','반응 속도 재기','빙고판 만들기','대기 번호판','번갈아 쓰는 시계','숨 고르기','눈 쉬는 때 알림','단어 다시 묻기','셀카 조명','전역 며칠','임신 주수','습관 도장','QR 먼저 보기','버리는 법','동네 고장 신고','평점 계산','알바비 계산','오늘 10분 청소','하루 한 개 비우기 30일','세탁 기호 읽기'}
# 갈래마다 맛보기: 처음 온 사람이 갈래를 믿게 되는 앱. 새 갈래가 생기면 여기에 더한다
NAME6={'문자 가계부','서류 스캔','교대 달력','사진 합치기','시험까지 하루 공부','기말에 몇 점이 필요할까','다 읽는 날 계산','청구기호 읽기','백 권 읽기 표','제철 식재료 달력','소비기한 알림','빨래 냄새 없애는 순서','층간 소음 날짜 기록장','에어컨 평형 계산','에어컨 하루 요금 계산','보험금 받을 날 세기','할부 물리기 7일','무료 체험 끝나는 날','새는 돈 한눈에','며칠 늦으면 기록이 남나','먹통일 때 남길 기록','한도 안에서 나눠 보내기','수업 주수와 시간 확인','졸업생 멘토 부탁'}
WORK={'이름만 바꿔 여러 통','바뀐 줄만 보기','빈 시간 보내기','이 서비스에 돈을 낼까','한 장 장사 계획'}  # 가게와 회사의 시간을 덜어 주는 앱
LB=[x['n'] for x in json.load(open(R+'/ops/libapp/apps.json',encoding='utf8'))];STAFF=set(LB[LB.index('희망도서 답변문'):])  # 사서가 쓰는 앱
LET=re.compile(r'글$|글 |편지|문자$|메일|쪽지|신청서|사유서|답변|안내문|말하기$|인사$|서류|[Ll]etter|[Rr]equest|물을 것|초대')
HARD=re.compile(r'상속|소송|이의|등기|판결|채권|지급명령|내용증명|양육비|이혼|경계|농지|법인|비영리|조합|종중|계약|특약|보증|과실|누수|명의|체류|면허|창업|업체|측량|건축|자격')
def rows():
    d=json.load(open(R+'/global/all-apps.json',encoding='utf8'));F={U(p[5]):p[3] for p in json.load(open(R+'/200/find.json',encoding='utf8'))['p']};seen={};O=[]
    for g in d['g']:
        for a in g[2]:
            n,ds,u=a[0],a[1],U(a[2]);O.append((g[0],n,ds,u)+one(g[0],n,ds,u,F.get(u),seen))
    return O
def one(g,n,ds,u,sold,seen):
    """(값, 무료 까닭 번호 또는 0, 이미 파는 상품인지)"""
    if sold:return sold,0,1
    k=u.strip('/').split('/');num=int(k[-1]) if k[-1].isdigit() else 0
    if u.startswith('http'):return 0,9,0
    if g=='게임':return 0,8,0
    if g.startswith('혁신 '):  # 혁신 앱 1,000 (2027-01-02)
        if g=='혁신 위기 대응':return 0,1,0
        if g=='혁신 복지 혜택':return 0,3,0
        if g not in seen:seen[g]=1;return 0,6,0  # 분야마다 첫 앱은 맛보기
        if SAFE.search(n) or re.search('안전|사고|유학생 아플|마음|그만두려는|성희롱|밀린 월급|휠체어|시각장애|못 먹는 음식|길 잃은|열날|병원 예약 전화|층간소음',n):return 0,1,0
        if g=='혁신 생활 불편':return (2000 if LET.search(n) or '기록' in n else 1000),0,0
        if g=='혁신 시간과 경비':return 2000,0,0
        return 5000,0,0  # 기관용. 10,000원이면 잠겨서 명령을 받은 부서가 답하지 못한다. 올리려면 대표 승인과 접수기 새 버전이 먼저다
    if g=='우리 동네':return 0,4,0
    if g in('회사와 가게','회사 AI'):return 0,5,0
    if g=='불편 해소':
        h=int(k[1].split('-')[1]);c=RG[h-1];ct=ds.split(' 분야')[0]
        if c=='c' or SAFE.search(n):return 0,1,0
        if ct in CAT2:return 0,2,0
        if ct in CAT3:return 0,3,0
        return (5000 if c=='b' else 4000 if c=='n' else 3000),0,0
    if g=='생활 안내':
        if (num-1)//10+1 in TF or SAFE.search(n):return 0,1,0
        return (3000 if HARD.search(n) else 2000 if LET.search(n) or re.search('기록|비교',n) else 1000),0,0
    if n in NAME1 or SAFE.search(n):return 0,1,0
    if n in NAME2:return 0,2,0
    if n in NAME3:return 0,3,0
    if g=='외국어':
        c=k[1]
        if re.search('scam|emergency|id-theft',k[2]):return 0,(1 if 'emerg' in k[2] else 2),0
        if c not in seen:seen[c]=1;return 0,10,0
        return (3000 if re.search('loan|exit|dispute|debt|overtime|final-pay|deposit|contract|move|tax|visa',k[2]) else 2000 if re.search('letter|request|refund|repair|cancel|complain|notice|proof',k[2]) else 1000),0,0
    if g in('건설 현장','제조 공장'):
        if k[0] not in seen:seen[k[0]]=1;return 0,6,0
        return 10000,0,0
    if g=='공장':
        i=seen.get('f',0);seen['f']=i+1
        return (0,6,0) if i%40==0 else (5000 if re.search('값|단가|견적|얼마|비용|돈|부담금|원가|검사|기준|예열|안전|점검|결과|준비',n) else 3000,0,0)
    if n in NAME6:return 0,6,0
    if n in NAME7:return 0,7,0
    if g in('관공서 업무','대학 행정'):return 10000,0,0
    if g=='기관 거래':
        if g not in seen:seen[g]=1;return 0,6,0
        return 10000,0,0
    if g=='금융과 돈 걱정':return 5000,0,0
    if g=='도서관':return (3000 if n in STAFF else 1000),0,0
    if g=='대학생':return (2000 if LET.search(n) or '계약' in n else 1000),0,0
    if g in('집안일','집과 이웃'):return (2000 if LET.search(n) or re.search('비용|견적|요금 비교|돌려받기|부담|질문지|안내문',n) else 1000),0,0
    if n in WORK:return 3000,0,0
    if n=='달력이 대신 기억':return 2000,0,0
    if g in('생활','새로 만든 앱'):return (2000 if LET.search(n) or re.search('PDF|주문서|순서|장부|계획|비용|서명|배치표|대진표',n) else 1000),0,0
    raise SystemExit(f'값을 정하지 못한 갈래: {g} {n}')
if __name__=='__main__':
    import collections as c
    O=rows();print(len(O),'무료',sum(x[5]>0 for x in O),'이미 파는 것',sum(x[6] for x in O));print('까닭',{W[k]:v for k,v in sorted(c.Counter(x[5] for x in O if x[5]).items())});print('새 값',sorted(c.Counter(x[4] for x in O if not x[5] and not x[6]).items()))
    G=c.defaultdict(c.Counter)
    for x in O:G[x[0]][x[4]]+=1
    for g,v in G.items():print(g,dict(sorted(v.items())))
    al={x[1] for x in O}
    for nm,s in(('1',NAME1),('2',NAME2),('3',NAME3),('6',NAME6),('7',NAME7)):print('없는 이름',nm,s-al)
