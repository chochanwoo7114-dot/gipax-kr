#!/usr/bin/env python3
"""상품과 값 하나씩 맞춰 보기: 결제 상품표, 장바구니 표, 찾기 자료, 홈마다 상품 10가지, 승인 서버, 홈 화면에 적힌 값. 틀린 것이 있으면 1 로 끝난다."""
import json,re,os,sys,glob,subprocess,collections
from bs4 import BeautifulSoup
R=os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))));W=os.path.dirname(R)
rd=lambda p:open(p,encoding='utf8').read();E=[];bad=lambda k,*a:E.append((k,)+a)
js='''const fs=require('fs'),vm=require('vm');const c={window:{},document:{addEventListener(){}},location:{hostname:'',search:''},localStorage:{getItem(){return null}}};c.globalThis=c;c.window.window=c.window;vm.createContext(c);
for(const f of ['products.js','gpx-shop.js','gpx-home.js'])vm.runInContext(fs.readFileSync('pay/'+f,'utf8'),c);
const w=c.window,o={g:w.GIPAX_PAY.groups.map(g=>({id:g.id,brand:g.brand,home:g.home,items:g.items})),s:w.GPXSHOP,h:{},online:w.GIPAX_PAY.online};for(const k in o.s){const x=(w.GPXHOME||c.GPXHOME).item(k);if(x)o.h[k]=[x.name,x.price]}process.stdout.write(JSON.stringify(o))'''
D=json.loads(subprocess.run(['node','-e',js],cwd=R,capture_output=True,text=True,check=True).stdout)
P={};BR={}
for g in D['g']:
    for i in g['items']:
        if i['id'] in P:bad('같은 코드 두 번',i['id'])
        P[i['id']]=i;BR[i['id']]=g['brand']
S=D['s'];C=rd(R+'/pay/worker/confirm.js');m=re.search(r'PRICES = \{(.*?)\n\};',C,re.S);PR={k:int(v) for k,v in re.findall(r"'([A-Z0-9-]+)':\s*(\d+)",m[1])}
# 1 표끼리
for k,i in P.items():
    if not isinstance(i['price'],int) or i['price']<=0:bad('값 이상',k,i['price'])
    if k in PR and PR[k]!=i['price']:bad('승인 서버 값 다름',k,i['name'],i['price'],PR[k])
    if k not in PR and any(g['id'] in D['online'] and any(x['id']==k for x in g['items']) for g in D['g']):bad('승인 서버에 없음',k,i['name'],i['price'])
    if k not in S:bad('장바구니 표에 없음',k,i['name'],i['price'])
    elif S[k][2]!=i['price'] or S[k][0]!=i['name']:bad('장바구니 표 다름',k,i['name'],i['price'],S[k][:3])
    for a in re.findall(r'공급가\s*([\d,]+)원',i['desc']):
        a=int(a.replace(',',''))
        if abs(round(a*1.1)-i['price'])>1:bad('공급가와 부가세 합이 다름',k,i['name'],a,i['price'])
    for a in re.findall(r'\(([\d,]+)원\s*\+\s*부가세\)',i['desc']):
        if abs(round(int(a.replace(',',''))*1.1)-i['price'])>1:bad('설명 속 값이 다름',k,i['name'],a,i['price'])
    if not i['name'].strip() or not i['desc'].strip():bad('이름이나 설명 없음',k)
    if re.search(r'최고|1위|무조건|100% (보장|환급)|수익 보장|undefined|NaN|TODO|\?\?|  ',i['name']+i['desc']):bad('살펴볼 말',k,i['name'],i['desc'][:80])
for k in PR:
    if k not in P and k not in S:bad('승인 서버에만 있음',k,PR[k])
for k,v in S.items():
    if k not in P and k in D['h'] and D['h'][k][1]!=v[2]:bad('작은 홈 값 다름',k,v,D['h'][k])
    if not v[1].strip():bad('설명 없음',k,v[0])
    if v[0] in('맞춤 점검표','맞춤 안내서'):bad('받는 것이 안 적힌 이름',k)
    if k in PR and PR[k]!=v[2]:bad('승인 서버 값 다름',k,v[0],v[2],PR[k])
# 묶음의 "따로 사면" 값: 이름이 적힌 상품 값을 더해 맞춘다
nv={v[0]:v[2] for v in S.values()}
for k,v in list(S.items()):
    m=re.search(r'따로 사면 ([\d,]+)원',v[1])
    if m and int(m[1].replace(',',''))<=v[2]:bad('따로 사는 값이 묶음 값보다 싸다',k,v[0],m[1],v[2])
n=collections.Counter((v[0],v[3]) for v in S.values())
for k,c in n.items():
    if c>1:bad('한 홈에 같은 이름',k,c)
B=W+'/baroapp-kr/shared/'
for f in sorted(glob.glob(B+'ten/*.json')):
    L=json.loads(rd(f))
    if len(L)!=10 or len({x[0] for x in L})!=10:bad('상품 10가지 아님',os.path.basename(f))
    for x in L:
        if x[0] not in S or S[x[0]][2]!=x[3] or S[x[0]][0]!=x[1]:bad('홈 상품 10가지 다름',os.path.basename(f),x[:4],S.get(x[0]))
for x in json.loads(rd(B+'gip-find.json'))['p']:
    if x[0] not in S or S[x[0]][2]!=x[3]:bad('찾기 자료 다름',x[:4])
# 2 홈 화면에 적힌 값: 사기 단추가 든 칸의 글에 상품표의 값이 있어야 한다
ALL={k:v[2] for k,v in S.items()};ALL.update({k:v['price'] for k,v in P.items()});seen=collections.Counter();pg=0
roots=[R,W+'/baroapp-kr',W+'/intelcore-kr',W+'/matgimai-com']+sorted(glob.glob(W+'/ext/*'))
LK=re.compile(r'/pay/(?:index\.html)?(?:\?[^"#]*)?#([A-Z][A-Z0-9-]{2,39})$')
for r in roots:
    for f in subprocess.run(['grep','-rlE','/pay/(index\\.html)?(\\?[^"]*)?#[A-Z]',r,'--include=*.html'],capture_output=True,text=True).stdout.split():
        rel=f[len(W)+1:]
        if '/pay/' in rel or '/.git/' in rel or '/ops/' in rel:continue
        s=BeautifulSoup(rd(f),'html.parser');pg+=1
        for a in s.find_all('a',href=LK):
            k=LK.search(a['href'])[1]
            if k not in ALL:
                from_h=None;bad('없는 상품으로 가는 단추',rel,k,a.get_text(' ',strip=True)[:40]);continue
            seen[k]+=1;e=a;t=''
            for _ in range(6):
                t=e.get_text(' ',strip=True);w=[int(x.replace(',','')) for x in re.findall(r'(\d[\d,]*)\s*원(?![고본])',t)]
                if w or e.parent is None or len(e.parent.find_all('a',href=LK))>1:break
                e=e.parent
            p=ALL[k]
            if w and p not in w and not any(abs(round(x*1.1)-p)<=1 for x in w):bad('화면 값이 상품표와 다름',rel,k,p,w[:6],t[:110])
if __name__=='__main__':
    c=collections.Counter(e[0] for e in E)
    print(f'상품표 {len(P)}, 장바구니 표 {len(S)}, 승인 서버 {len(PR)}, 사기 단추가 있는 화면 {pg}, 단추 {sum(seen.values())}, 상품 {len(seen)}');print(dict(c))
    sh=collections.Counter()
    for e in E:
        sh[e[0]]+=1
        if sh[e[0]]<=int(os.environ.get('N','12')):print(' ·',*e)
    sys.exit(bool(E))
