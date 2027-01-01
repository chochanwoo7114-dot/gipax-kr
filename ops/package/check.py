#!/usr/bin/env python3
"""패키지 값 검사: 묶음 값은 따로 산 합보다 싸야 하고, 부품 값은 화면에 적힌 값과 같아야 한다. 틀리면 1로 끝난다."""
import os,re,sys,html,json
O=os.path.dirname(os.path.abspath(__file__));R=os.path.dirname(os.path.dirname(O));sys.path.insert(0,O);from data import *
bad=[]
assert {(g[0],t) for g in G+IND for t in TIER}==set(P) and set(WP)==set(TIER)
for (g,t),x in P.items():
    s=sum(C[k][1] for k in x[2].split());r=t*100/s
    if not .72<=r<.975:bad.append((g,t,s,round(r,3)))
for t,x in WP.items():
    s=sum(W[k][2] for k in x[2].split());r=t*100/s
    if not .72<=r<.975:bad.append(('WORLD',t,s,round(r,3)))
F={p[0]:p for p in json.load(open(R+'/200/find.json'))['p']};txt={}
def T(u):
    if u not in txt:
        s=open(R+u+'index.html',encoding='utf8').read();txt[u]=re.sub(r'\s+',' ',html.unescape(re.sub(r'<[^>]+>',' ',re.sub(r'<(script|style)[^>]*>.*?</\1>','',s,flags=re.S))))
    return txt[u]
# 화면에 그대로 적히지 않고 곱하거나 더한 값: 셈한 근거
CALC=dict(lang2=('/city/kit/',200),u500=(None,0),u500a=(None,0),udept=('/univ/price/',30),wa2=(None,0),a2=('/city/kit/',50),a10=('/city/kit/',50),a20=('/city/kit/',50),l2=('/city/kit/',200),l4=('/city/kit/',200),v2=('/city/kit/',400),k2=('/city/kit/',360),c2=('/city/kit/',800),w1=(None,0),wf=(None,0),wp=(None,0),wa=(None,0))
find={p[1]:p[3] for p in F.values()};unused=[]
for k,x in list(C.items())+[(k,(x[0],x[2],x[3])) for k,x in W.items()]:
    n,v,u=x
    if u.startswith('/pay/#'):
        if round(F[u[6:]][3]/11000)!=v:bad.append((k,n,v,F[u[6:]][3]))
        continue
    if u=='/200/':
        q=[b for a,b in find.items() if a.split('(')[0]==n.split(' 1년')[0] or a==n.split(' 1년')[0]]
        if [round(b/11000) for b in q]!=[v]:bad.append((k,n,v,q))
        continue
    a=CALC.get(k)
    if a and a[0] is None:continue
    w=(a[1] if a else v)*10000
    if u=='/pro/ready/':
        q=[round(b/11000) for a_,b in find.items() if a_.split(',')[0] in n or n.split(':')[0] in a_ or (k=='intro' and '회사 소개 한 벌' in a_)]
        if v not in q:bad.append((k,n,v,q))
        continue
    if f'{w:,}원' not in T(u) and f'{w//10000:,}만 원' not in T(u):bad.append((k,n,v,u))
g=open(R+'/pay/gpx-global.js').read()
for v in(490,990,1990,2990):
    if f',{v}0000]' not in g:bad.append(('global',v))
assert C['u500'][1]==(2490-500)/2 and 1990*.5==995 and 4490*.5==2245
for k,x in P.items():
    if len(set(x[2].split()))!=len(x[2].split()):bad.append((k,'겹친 부품'))
nm=[x[0] for x in P.values()]+[x[0] for x in WP.values()];bad+=[('같은 이름',n) for n in set(nm) if nm.count(n)>1];sig=[tuple(sorted(x[2].split())) for x in P.values()];bad+=[('같은 구성',k) for k,x in P.items() if sig.count(tuple(sorted(x[2].split())))>1]
use=set(' '.join([x[2] for x in P.values()]+[x[2] for x in WP.values()]).split())
print('패키지',len(P)+len(WP),'부품',len(C)+len(W),'안 쓰는 부품',sorted((set(C)|set(W))-use),'틀림',len(bad));[print(b) for b in bad];sys.exit(bool(bad))
