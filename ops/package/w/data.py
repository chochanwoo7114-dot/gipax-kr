# 100개국 패키지 자료 읽기와 크기표. 글은 lesson.txt(갈래와 한국 사례), g1.txt, g2.txt(갈래마다 열 가지), 나라 특성은 country.txt
import os
A=os.path.dirname(os.path.abspath(__file__));ln=lambda f:[l for l in open(A+'/'+f,encoding='utf8').read().splitlines() if l and l[0]!='#']
LS=[l.split('|') for l in ln('lesson.txt')];CT=[l.split('|') for l in ln('country.txt')];G={};k=None
for f in('g1.txt','g2.txt'):
    for l in ln(f):
        if l[0]=='@':k=l[1:];G[k]=[]
        else:G[k].append(l.split('|'))
assert set(G)=={x[0] for x in LS} and all(len(v)==10 and all(len(y)==5 for y in v) for v in G.values()) and len(CT)==99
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
WE={c:('금요일과 토요일','Friday and Saturday') for c in 'sa qa kw eg om bh jo iq dz bd il'.split()}
