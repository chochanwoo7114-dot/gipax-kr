#!/usr/bin/env python3
"""국내 홈 200곳 위쪽의 앱 찾기 창, 상품 10가지, 장바구니 자료 만들기 (2026-12-28 대표 지시). 명단은 200/index.html, 상품과 값은 200/find.json.
나오는 것: baroapp-kr/shared/gip-find.js, gip-find.json(찾기), ten/번호.json(홈마다 상품 10가지), gipax-kr/pay/gpx-shop.js(장바구니가 쓰는 국내 상품표). 다시 돌려도 결과가 같다."""
import json,os,re,hashlib
O=os.path.dirname(os.path.abspath(__file__));G=os.path.dirname(os.path.dirname(O));B=os.path.dirname(G)+'/baroapp-kr/shared';J=lambda o:json.dumps(o,ensure_ascii=False,separators=(',',':'))
rd=lambda p:open(p,encoding='utf8').read();t=rd(G+'/200/index.html');D=json.JSONDecoder();H=D.raw_decode(t[t.index('H=[[')+2:])[0];X=D.raw_decode(t[t.index('X=[[')+2:])[0]
P=[p for p in json.loads(rd(G+'/200/find.json'))['p'] if p[3]>0];assert len({p[0] for p in P})==len(P) and all(re.fullmatch(r'[A-Z0-9-]{3,40}',p[0]) for p in P),[p[0] for p in P if not re.fullmatch(r'[A-Z0-9-]{3,40}',p[0])][:5]
s=rd(G+'/pay/worker/confirm.js');CARD=set(re.findall(r"'([A-Z0-9-]+)':\s*\d+",s[s.index('PRICES = {'):s.index('\n};')]));hn=lambda i:H[i-1][0]
own={}
for p in P:own.setdefault(p[4],[]).append(p)
for v in own.values():v.sort(key=lambda p:(bool(re.search('1만 원|맞춤 점검표|상세판',p[1])),p[0] not in CARD))   # 이름이 분명하고 카드로 살 수 있는 상품을 앞에
fill={i:[p for p in v if p[0] in CARD and not re.search('1만 원|맞춤 점검표|상세판',p[1])] for i,v in own.items()}   # 다른 홈에 보여 줄 만한 상품만
near={}
for x in X:
    for i in x[1:]:near.setdefault(i,[]).extend(j for j in x[1:] if j!=i)
KR=[p for k in json.loads(rd(G+'/ops/global/ten.json'))['kr'] for p in P if p[0]==k]
# 값 정책(2026-12-30, ops/pricing/RULES.md): 첫 상품은 1만 원 맞춤 점검표, 열 가지는 싼 것부터 큰 것까지 고루. 기관 상품 앞에는 24만~99만 원 다리를 놓는다
BR={148:'06 09 10',149:'06 09 10',150:'06 09 10',151:'09 20 06',152:'09 20 06',42:'09 20 06',184:'20 17 18',186:'20 17 18',187:'20 17 18',41:'07 20 17',163:'20 17 18',183:'06 08 20',185:'08 20 18',200:'20 17 18',126:'06 09 20',145:'20 17 18'};PD={p[0]:p for p in P}
def mine(i):
    v=own.get(i,[]);e=[PD[c] for c in {185:['ANSIM-TENK']}.get(i,[])] or [p for p in v if re.search('맞춤 (점검표|안내서|계산서|정리본)$',p[1]) and p[3]<=11000][:1]
    if len(v)<=10:a=sorted(v,key=lambda p:p[3])
    else:
        c=[p for p in v if p[0] in CARD];c=c if len(c)>=10 else v;g={}
        for p in sorted(c,key=lambda p:p[3]):
            if p not in e:g.setdefault(p[3],[]).append(p)
        L=[x[k] for k in range(max(map(len,g.values()))) for x in g.values() if k<len(x)] if len(g)<9 else [x[0] for x in g.values()];n=10-len(e)
        if len(g)>=9:L=[L[round(k*(len(L)-1)/(n-1))] for k in range(n)] if len(L)>=n else L+[x[1] for x in g.values() if len(x)>1][:n-len(L)]
        a=sorted(L[:n],key=lambda p:p[3])
        for k in range(len(e+a)-2):   # 10배 넘게 벌어진 자리에 그 사이 값의 상품이 있으면 바꿔 넣는다
            b=e+a;m=[p for p in v if b[k][3]<p[3]<b[k+1][3] and p not in b]
            if b[k+1][3]>10*b[k][3] and m:x=min(m,key=lambda p:abs(p[3]-(b[k][3]*b[k+1][3])**.5));b[k+2 if k+2<len(b)-1 else k+1]=x;b.sort(key=lambda p:p[3]);a=[p for p in b if p not in e]
    a=e+[p for p in a if p not in e];return (a+[PD['BIZ-'+k] for k in BR.get(i,'').split() if 'BIZ-'+k not in {p[0] for p in a}])[:10]
FIN={35:'bohumwhy'};GD=json.loads(rd(G+'/ops/fin10/goods.json'))   # 자기 상품이 없는 금융 홈은 골라 둔 열 가지를 보인다
def ten(i):
    if i in FIN:return [[p[0],p[1],p[2],p[3],hn(p[4]),0] for p in sorted((PD[c] for c in GD[FIN[i]]),key=lambda p:p[3])]
    a=mine(i);z=[fill.get(j,[]) for j in near.get(i,[])]+[fill.get(j,[]) for j in range(1,201) if i and j!=i and H[j-1][4]==H[i-1][4]]+[KR]
    seen={p[0] for p in a};names={p[1] for p in a};k=0
    while len(a)<10 and k<12:   # 함께 쓰는 홈에서 하나씩 돌아가며 채운다
        for v in z:
            if len(a)<10 and k<len(v) and v[k][0] not in seen and v[k][1] not in names:a.append(v[k]);seen.add(v[k][0]);names.add(v[k][1])
        k+=1
    assert len(a)==10,(i,len(a));return [[p[0],p[1],p[2],p[3],hn(p[4]),int(p[4]==i)] for p in a]
os.makedirs(B+'/ten',exist_ok=True)
for i in range(201):open(f'{B}/ten/{i}.json','w',encoding='utf8').write(J(ten(i)))
A=json.loads(rd(G+'/global/all-apps.json'));full=full0=lambda u:u if u.startswith('http') else 'https://www.gipax.kr'+u
open(B+'/gip-find.json','w',encoding='utf8').write(J(dict(a=[[x[0],x[1],x[2],k] for k,c,L in A['g'] for x in L],h=[[h[0],h[2],h[3].replace('https://www.gipax.kr/','/')] for h in H],p=[[p[0],p[1],p[2],p[3],hn(p[4])] for p in P])))
open(G+'/pay/gpx-shop.js','w',encoding='utf8').write('/* 국내 홈 상품표. 만드는 곳: ops/growth/find200.py. 장바구니 화면만 읽고, 카드 결제 금액은 승인 서버가 자기 표로 다시 맞춘다 */\nwindow.GPXSHOP='+J({p[0]:[p[1],p[2],p[3],hn(p[4])] for p in P})+';\nwindow.GPXHOMES='+J([full(h[3]) for h in H])+';\n')
AT=rd(G+'/ops/pimg/gip-art.js');AV=hashlib.sha256(AT.encode()).hexdigest()[:8];open(B+'/gip-art.js','w',encoding='utf8').write(AT)   # 상품 그림(2026-12-29)
v=hashlib.sha256((rd(B+'/gip-find.json')+''.join(rd(f'{B}/ten/{i}.json') for i in range(201))).encode()).hexdigest()[:8]
open(B+'/gip-find.js','w',encoding='utf8').write(rd(O+'/find200.js.tpl').replace('__V__',v).replace('__AV__',AV))
print('찾기 앱',sum(len(x[2]) for x in A['g']),'홈',len(H),'상품',len(P),'자기 상품 10개 이상',sum(len(own.get(i,[]))>=10 for i in range(1,201)),v)
