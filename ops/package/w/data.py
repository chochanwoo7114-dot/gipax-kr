# 150개국 패키지 자료 읽기와 크기표. 글은 lesson.txt(갈래와 한국 사례), g1.txt, g2.txt(갈래마다 열 가지), 나라 특성은 country.txt
import os
A=os.path.dirname(os.path.abspath(__file__));ln=lambda f:[l for l in open(A+'/'+f,encoding='utf8').read().splitlines() if l and l[0]!='#']
LS=[l.split('|') for l in ln('lesson.txt')];CT=[l.split('|') for l in ln('country.txt')];G={};k=None
for f in('g1.txt','g2.txt'):
    for l in ln(f):
        if l[0]=='@':k=l[1:];G[k]=[]
        else:G[k].append(l.split('|'))
COL={};HOW={};k=None
for l in ln('col.txt'):
    if l[0]=='@':k=l[1:];COL[k]=[]
    else:COL[k].append(l.split('|'))
for l in ln('how.txt'):
    if l[0]=='@':k=l[1:];HOW[k]=dict(now=[],s=[],w=[],m=[],n=[])
    else:x=l.split('|');HOW[k][x[0]].append(x[1:])
SC=[l.split('|') for l in ln('scene.txt')]
assert set(COL)==set(G) and all(len(v)==10 and all(len(y)==3 and y[0] in HOW for y in v) for v in COL.values()) and len(SC)==10 and all(len(h['s'])==4 and len(h['w'])==3 and len(h['now'])==len(h['m'])==len(h['n'])==1 for h in HOW.values())
# 여섯 크기의 이름과 누구에게 맞는지. 숫자는 SZ 와 같아야 한다
NM={50:('한 사무실에서 먼저','One office first','이 일 하나를 가장 붐비는 사무실 한 곳에 넣고 써 봅니다. 달라진 것을 숫자로 보신 뒤에 넓힐지 정하고 싶은 기관에 맞습니다.','This job goes into your busiest office. It suits an organisation that wants to see the change in numbers before deciding to expand.'),
100:('한 부서가 함께','One department together','이 일에 이어지는 일 하나를 더해 세 곳에서 씁니다. 우리가 한 번 찾아가 직원과 함께 첫 주를 보냅니다. 한 부서의 일하는 방식을 바꾸고 싶을 때 맞습니다.','One connected job is added and three offices use both. We visit once and work with your staff. It suits a department that wants to change how it works.'),
200:('여러 사무소로','Several offices','일 네 가지를 열 곳까지 넓히고, 화면을 두 가지 말로 만듭니다. 이미 쓰시는 시스템 한 곳과 이어 같은 것을 두 번 적지 않게 합니다.','Four jobs run in up to ten offices, with screens in two languages. A link to one system you already use means staff do not type the same thing twice.'),
300:('한 지역 전체','A whole region','일 여섯 가지를 스무 곳까지 씁니다. 두 번 찾아가는데, 처음에는 설계를 함께 정하고 나중에는 고칠 것을 모읍니다. 한 주나 한 도시가 통째로 바꿀 때 맞습니다.','Six jobs run in up to twenty offices. We visit twice, first to agree the design and later to collect corrections. It suits one state or one city that changes everything together.'),
400:('여러 지역이 함께','Several regions','일 여덟 가지를 서른 곳까지, 세 가지 말로 씁니다. 지역마다 맡을 사람을 정해 가르치고, 그분이 이웃 사무소를 가르치게 합니다.','Eight jobs run in up to thirty offices in three languages. We train one person in each region, and that person teaches the offices nearby.'),
500:('열 가지를 모두','All ten jobs','이 갈래의 열 가지를 쉰 곳까지 모두 씁니다. 세 번 찾아가고, 이미 쓰시는 시스템 네 곳과 잇습니다. 전국으로 넓히기 전에 한 벌을 끝까지 갖추려는 기관에 맞습니다.','All ten jobs of this group run in up to fifty offices. We visit three times and link four systems you already use. It suits an organisation that wants a complete set before going nationwide.')}
GET=[('일마다 쓰는 프로그램과 화면','A working program and screens for each job'),('칸과 차례를 적은 설계서','A design document with every field and step'),('담당자용 쓰는 법과 교육 자료','A staff guide and training materials'),('첫 사무실이 쓰기 시작한 뒤 석 달 동안 고치기','Corrections for three months after the first office starts')]
assert set(G)=={x[0] for x in LS} and all(len(v)==10 and all(len(y)==5 for y in v) for v in G.values()) and len(CT)==149==len({c[0] for c in CT})
# 값(백만 원)=(일 몇 가지, 몇 곳, 쓰는 사람, 화면 말, 달, 현지 방문, 잇는 시스템). 대표가 정한 여섯 값(2027-01-02)
SZ={50:(1,1,30,1,4,0,0),100:(2,3,100,1,6,1,0),200:(4,10,300,2,9,1,1),300:(6,20,600,2,12,2,2),400:(8,30,1000,3,15,2,3),500:(10,50,2000,3,18,3,4)}
KO={50:'5,000만 원',100:'1억 원',200:'2억 원',300:'3억 원',400:'4억 원',500:'5억 원'}
# 값 나누기(%)
PART=[(20,'조사와 설계','Study and design'),(40,'프로그램 만들기','Building the programs'),(10,'그 나라 말과 화면','Local language'),(15,'교육','Training'),(15,'석 달 함께 쓰며 고치기','Three months of support')]
PAY=[('계약할 때','at signing'),('설계서를 승인하신 뒤','after you approve the design'),('첫 사무실이 쓰기 시작한 뒤','after the first office starts using it'),('모두 확인하신 뒤','after you accept everything')]
# 계약 조건 일곱 가지(대표 승인 2027-01-02 "모두 넣고 공개해"). 나눠 내기 비율은 2억 원부터 계약금 30%
PP={s:(20,30,30,20) if s<200 else (30,30,25,15) for s in SZ}
CARE,DESIGN,DAYS,FX=15,20,60,5  # 1년 관리비 %, 설계만 먼저 %, 견적 기한(일), 환율 다시 셈 %
XJOB,XLANG,XDAY=30,5,1          # 일 한 가지, 말 한 가지, 방문 한 사람 하루(백만 원)
# 특성 글자=(한국어 까닭, 영어 까닭)
TR=dict(f=('홍수가 잦음','Floods are common'),q=('지진 위험','Earthquake risk'),c=('태풍과 큰 폭풍','Cyclones and storms'),d=('가뭄과 더위','Drought and heat'),w=('산불 위험','Wildfire risk'),v=('화산이나 산사태','Volcano or landslide risk'),s=('추위와 눈','Cold and snow'),A=('농업의 몫이 큼','Farming matters'),T=('관광의 몫이 큼','Tourism matters'),M=('광업','Mining'),O=('석유와 가스','Oil and gas'),G=('제조와 봉제','Manufacturing'),P=('항구와 물류','Ports and logistics'),E=('전자와 자동차','Electronics and cars'),R=('해외에서 일하는 국민이 많음','Many citizens work abroad'),B=('수산업','Fisheries'),N=('금융','Finance'),X=('정보기술','Information technology'),F=('주와 지방의 권한이 큼','States and regions hold wide powers'),K=('어르신이 많음','An ageing population'),Y=('젊은 인구가 많음','A young population'),W=('먼 마을과 섬','Remote villages and islands'),L=('여러 말을 함께 씀','Several languages in use'))
WE={c:('금요일과 토요일','Friday and Saturday') for c in 'sa qa kw eg om bh jo iq dz bd il dj mv'.split()}

# 나라를 고르는 칸에서 먼저 보이는 개발도상국(2027-01-02 대표 지시: 개발도상국 위주). 소득이 낮거나 중간인 나라를 우리가 나눈 것이며 국제기구의 공식 분류가 아니다
DEV=set('vn id in th ph kh mn kz uz eg ma ke ng za br mx co pe ar bd np lk pk mm la kg jo iq lb ge am az ua gh tz ug rw et sn ci tn dz ec py bo cr pa do gt'.split())|{c[0] for c in CT[99:]}
# 한국 국민이 갈 수 없는 곳(외교부 2026-12-22 발표, 2027-07-31까지). 반년마다 다시 확인한다
NOGO=dict(iq=2,ua=2,cd=1,ph=1,lb=1,il=1)
