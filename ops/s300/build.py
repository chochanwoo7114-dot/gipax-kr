"""강점 300 (2026-12-28 대표 지시): 세계 100대, 한국 100대, 유니콘 100대에서 하나씩. 명단: 포춘 글로벌 500 2026(매출), 공정거래위원회 2026 공시대상기업집단(자산), 비상장 기업가치 순위(2026년 11월).
강점과 우리 적용은 널리 알려진 사업 방식을 한 줄로 줄인 것이다. 회사 내부 사정을 조사한 것이 아니다. python3 ops/s300/build.py → strengths.json, STRENGTHS.md
새 상품을 만들 때: python3 ops/s300/build.py --pick 갈래글자  (그 갈래의 강점만 보기)"""
import os,json,sys,collections
H=os.path.dirname(os.path.abspath(__file__))
M=dict(S=('찾기와 첫 화면','첫 화면 앱 찾기, 한 화면 한 가지 일, 쉬운 우리말','적용함'),P=('값과 묶음','무료, 1만 원, 세 가지 값, 묶음, 1,000원 상품','적용함'),Q=('품질과 검사','화면 5,700여 장을 새벽마다 100가지로 검사','적용함'),D=('기록과 숫자','방문 측정과 상품 검사 기록. 판매 숫자는 결제가 열린 뒤','일부'),R=('다시 오게','달력, 쿠폰, 나중에 보기, 월 이용권. 만료 알림은 결제가 열린 뒤','일부'),B=('회사와 기관','견적서 바로 뽑기, 제안서, 기관 이름 화면','적용함'),K=('글과 영상','칼럼, 쇼츠, 카드뉴스, 책을 한 원고에서','적용함'),G=('세계','24개국 홈과 나라별 상품. 현지 결제와 현지인 감수는 남음','일부'),A=('저절로','만들기, 채우기, 검사, 게시를 자동으로','적용함'),T=('믿음과 안전','판매자, 환불, 출처, 버그 신고, 개인정보 적게','적용함'),E=('가르치기','따라 하기, 마침표 강의, 청년 12주','적용함'),C=('함께하기','지역 본부장, 소개 파트너, 전문가 제휴. 첫 계약은 아직','일부'))
O=[]
for f,g in(('g','세계 100대'),('k','한국 100대'),('u','유니콘 100대')):
    for i,l in enumerate(open(H+f'/{f}.txt',encoding='utf8').read().strip().split('\n'),1):
        a,b,c,d,e=l.split('|');assert e in M,l;O.append(dict(n=len(O)+1,group=g,rank=i,name=a,lead=b,strength=c,apply=d,area=e))
assert len(O)==300
# 300 뒤에 더하는 사례: 기사와 공개 자료로 확인한 회사만 c.txt 에 적는다
for i,l in enumerate(open(H+'/c.txt',encoding='utf8').read().strip().split('\n'),1):
    a,b,c,d,e=l.split('|');assert e in M,l;O.append(dict(n=len(O)+1,group='더한 사례',rank=i,name=a,lead=b,strength=c,apply=d,area=e))
# 우리 구조와 닮은 기업 40곳의 강점 160(2026-12-29). 원본은 ops/sector/peers.txt
for i,l in enumerate(open(H+'/p.txt',encoding='utf8').read().strip().split('\n'),1):
    a,b,c,d,e=l.split('|');assert e in M,l;O.append(dict(n=len(O)+1,group='닮은 기업',rank=i,name=a,lead=b,strength=c,apply=d,area=e))
if '--pick' in sys.argv:
    k=sys.argv[sys.argv.index('--pick')+1]
    for x in O:
        if x['area'] in k:print(x['name'],'|',x['strength'],'→',x['apply'])
    sys.exit()
json.dump(O,open(H+'/strengths.json','w',encoding='utf8'),ensure_ascii=False,indent=0);c=collections.Counter(x['area'] for x in O)
T=['# 강점 300','','새 홈, 앱, 상품을 만들 때 갈래마다 하나 이상을 고르고 어떻게 넣었는지 한 줄로 적는다.','','따라 하지 않는 것: 외로움이나 불안을 이용해 결제하게 하는 설계, 연애 상대인 척하는 챗봇, 쓴 돈을 숨기는 충전. AI가 답하는 화면은 AI라고 먼저 알린다.','','| 갈래 | 강점 수 | 우리 시스템에 있는 것 | 지금 |','|---|---|---|---|']+[f'| {v[0]} ({k}) | {c[k]} | {v[1]} | {v[2]} |' for k,v in M.items()]+['','| 번호 | 묶음 | 회사 | 이끈 사람 | 강점 | 우리에게 적용 | 갈래 |','|---|---|---|---|---|---|---|']+[f"| {x['n']} | {x['group']} {x['rank']} | {x['name']} | {x['lead']} | {x['strength']} | {x['apply']} | {M[x['area']][0]} |" for x in O]
open(H+'/STRENGTHS.md','w',encoding='utf8').write('\n'.join(T)+'\n');json.dump(M,open(H+'/areas.json','w',encoding='utf8'),ensure_ascii=False);print(c)
