#!/usr/bin/env python3
"""모든 상품을 값 정책 10가지(RULES.md)로 잰다. python3 ops/pricing/check.py [--approve]. 틀린 것이 있으면 1 로 끝난다.
결과: ops/pricing/result.json {at,n,rule[[번호,제목,통과,틀림,예외]],bad[[번호,코드나 홈,까닭]],home[[홈 번호,이름,주소,자기,보이는,첫 값,계단]],p[[코드,이름,값,홈 번호,주소,종류,상태,걸린 번호]]}
--approve 는 지금 값을 승인한 값(base.json)으로 적는다. 대표가 값을 승인했을 때만 쓴다."""
import json,re,os,sys,collections,datetime,html
O=os.path.dirname(os.path.abspath(__file__));R=os.path.dirname(os.path.dirname(O))+'/';B=os.path.dirname(R[:-1])+'/baroapp-kr/shared/'
rd=lambda p:open(p,encoding='utf8').read();N=lambda s:re.sub(r'\W','',s);D=json.JSONDecoder();rows=lambda f:[l.split('|') for l in rd(O+'/'+f).splitlines() if l.strip() and l[0]!='#']
t=rd(R+'200/index.html');H=D.raw_decode(t[t.index('H=[[')+2:])[0];P=json.loads(rd(R+'200/find.json'))['p'];PL=[[a,b,'',int(c),int(d),u,s] for a,b,c,d,u,s in rows('planned.txt')]
s=rd(R+'pay/worker/confirm.js');CARD={k:int(v) for k,v in re.findall(r"'([A-Z0-9-]+)':\s*(\d+)",s[s.index('PRICES = {'):s.index('\n};')])}
s=rd(R+'pay/gpx-shop.js');SHOP=D.raw_decode(s[s.index('GPXSHOP=')+8:])[0];EX={(int(a),b):c for a,b,c in rows('except.txt')}
bad=[];used=set();cnt=collections.Counter()
def m(no,key,ok,why=''):
    if ok:cnt[no,'ok']+=1
    elif (no,str(key)) in EX:cnt[no,'ex']+=1;used.add((no,str(key)))
    else:cnt[no,'no']+=1;bad.append([no,str(key),why])
A=P+PL;cc=collections.Counter(p[0] for p in A);nn=collections.Counter(N(p[1]) for p in A)
for p in A:m(1,p[0],cc[p[0]]==1 and nn[N(p[1])]==1,'코드나 이름이 겹침: '+p[1])
for p in P:
    q=SHOP.get(p[0]);m(2,p[0],bool(q) and q[2]==p[3] and q[0]==p[1] and CARD.get(p[0],p[3])==p[3] and p[3]>0,'화면, 장바구니, 승인 서버의 값이나 이름이 다름')
def page(i):
    u=H[i-1][3]
    if 'www.gipax.kr/' not in u:return None
    z=u.split('www.gipax.kr')[1].split('#')[0].split('?')[0];return next((x for x in(R+z+'index.html',R+z+'/index.html',R+z+'.html',R+z) if os.path.isfile(x)),None)
own=collections.Counter(p[4] for p in P);home=[]
for i,h in enumerate(H,1):
    f=page(i)
    if f:x=re.sub(r'<script.*?</script>|<style.*?</style>','',rd(f),flags=re.S);m(3,i,'무료' in x or '0원' in x,'무료로 해 보는 길이 화면에 없음')
    L=json.loads(rd(f'{B}ten/{i}.json'));v=sorted(x[3] for x in L);st=[(b/a,a,b) for a,b in zip(v,v[1:])];g=max(st)
    m(4,i,v[0]<=11000,f'가장 싼 상품이 {v[0]:,}원');m(5,i,g[0]<=10,f'{g[1]:,}원 다음이 {g[2]:,}원');m(6,i,len({x[0] for x in L})==10,'보이는 상품이 열 가지가 아님')
    home.append([i,h[0],h[3].replace('https://www.gipax.kr/','/'),own[i],len(L),v[0],round(g[0],1)])
K=[(r'맞춤 (점검표|안내서|계산서|정리본)$',{10000}),(r'월 점검권$',{11000}),(r'실행표$',{54890})]
for p in P:
    z=[a for r,a in K if re.search(r,p[1])]+([{22000,33000}] if p[0].endswith('-Y1') else [])
    if z:m(4 if '맞춤' in p[1] and 10000 in z[0] else 7,p[0],p[3] in z[0],f'{p[1]} {p[3]:,}원')
V={p[0]:p[3] for p in P}
Y=[l.split() for l in '''JODAL-SUB JODAL-PRO|INSA-SUB INSA-PRO|SAFE-MONTH SAFE-YEAR|SAFE-PRO-SUB SAFE-PRO|BAD-SUB BAD-PRO|GRD-SUB GRD-Q10|CC-MONTH CC-YEAR|RV-MONTH RV-YEAR|TG-MONTH TG-YEAR|AA-MONTH AA-YEAR|LAW-SUB LAW-PASS-1Y|LAW-SUB-G LAW-PASS-1YG|ALL-SUB3 ALL-CEO3|ALL-SUB5 ALL-CEO6|ALL-SUBPRO ALL-CEOPRO|SUB-DUTY-M1 SUB-DUTY-Y1'''.split('|')]+[[f'TEUM-S{k:02d}-M',f'TEUM-S{k:02d}-Y'] for k in range(1,11)]
for a,b in Y:m(8,b,V[b]<=V[a]*10.01,f'한 달 {V[a]:,}원, 1년 {V[b]:,}원')
for a,b,k in [('SHT-1','SHT-3',3),('NEWS-PR','NEWS-PR3',3),('DUB-1','DUB-3',3),('MTG-FULL-1','MTG-FULL-5',5),('MTG-FULL-5','MTG-FULL-10',2)]:m(8,b,V[b]<V[a]*k,f'{k}개를 따로 사면 {V[a]*k:,}원, 묶음 {V[b]:,}원')
for p in P:
    q=re.search(r'따로 사면 ([\d,]+)원',p[2])
    if q:m(8,p[0],int(q[1].replace(',',''))>p[3],'묶음이 따로 사는 값보다 싸지 않음')
    if p[3]>=1000000:m(9,p[0],len(p[2])>=14 and not re.search('상담 후|별도 견적',p[2]),'받는 것이 적혀 있지 않음')
base=rd(O+'/base.json') if os.path.exists(O+'/base.json') else '{}';base=json.loads(base);now={p[0]:p[3] for p in A}
if '--approve' in sys.argv:open(O+'/base.json','w',encoding='utf8').write(json.dumps(now,ensure_ascii=False,separators=(',',':')));base=now
for k,v in now.items():m(10,k,base.get(k)==v,f'승인한 값 {base.get(k)}, 지금 {v}')
KD=lambda p:'자동' if re.search(r'이용권|구독|점검권|알림|충전|1년|수강권|회원|강의',p[1]) and p[3]<300000 else '맞춤' if re.search('맞춤|보고서|리포트|실행표|계획표|순서표|초안|첨삭|진단',p[1]) and p[3]<300000 else '파일' if p[3]<110000 else '사람'
fl=collections.defaultdict(list);[fl[k].append(n) for n,k,_ in bad if not k.isdigit()]
T=[re.sub(r'\*\*(.*?)\*\*.*',r'\1',l.split('. ',1)[1]).rstrip('.') for l in rd(O+'/RULES.md').splitlines() if re.match(r'\d+\. \*\*',l)][:10]
out=dict(at=(datetime.datetime.utcnow()+datetime.timedelta(hours=9)).strftime('%Y-%m-%d %H:%M'),n=[len(P),len(PL)],rule=[[k,T[k-1],cnt[k,'ok'],cnt[k,'no'],cnt[k,'ex']] for k in range(1,11)],bad=bad,ex=[[a,b,c] for (a,b),c in EX.items()],home=home,p=[[p[0],p[1],p[3],p[4],p[5],KD(p),(p[6] if len(p)>6 else ('카드' if p[0] in CARD else '접수')),fl[p[0]]] for p in A])
open(O+'/result.json','w',encoding='utf8').write(json.dumps(out,ensure_ascii=False,separators=(',',':')))
print('상품',len(P),'예정과 문의',len(PL));[print(*r) for r in out['rule']];print('틀린 것',len(bad),bad[:15]);print('쓰지 않은 예외',[k for k in EX if k not in used],'종류',collections.Counter(x[5] for x in out['p']),collections.Counter(x[6] for x in out['p']));sys.exit(1 if bad else 0)
