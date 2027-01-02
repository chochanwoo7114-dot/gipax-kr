#!/usr/bin/env python3
"""제안서 점검: 자료(모든 상품, 열 가지, 빈칸, 쓰지 않는 말)와 화면(제안서, 결제 센터, 주문, 앱, 상품 안내, 홈). python3 ops/offer/test.py [그림 앞이름] [--all 모든 제안서를 그려 본다]"""
import os,sys,re,json,glob,mimetypes
from urllib.parse import urlparse
from playwright.sync_api import sync_playwright
R=os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))));W=os.path.dirname(R);bad=[]
M=json.load(open(R+'/offer/map.json',encoding='utf8'));P=json.load(open(R+'/ops/pricing/result.json',encoding='utf8'))['p']
for p in P:
    if p[0] not in M['c']:bad.append(('제안서 없음',p[0]))
NO=re.compile(r'최고의|최고로|유일한|무조건|100%|보장합니다|보장해|반드시 됩|세계 최초|국내 최초|undefined|None|[·—→]|\.\.| ,')
for f in glob.glob(R+'/offer/d/*.json'):
    g=json.load(open(f,encoding='utf8'))
    for t in [g['m'],g['q'],g['n']]+sum(g['s'],[])+[x for i in g['i'].values() for x in i[:2]]:
        m=NO.search(t or '')
        if m:bad.append((os.path.basename(f),m[0],t[:60]))
    if len(g['s'])!=3 or any(len(x)!=2 or not x[1] for x in g['s']):bad.append((f,'강점'))
MAP={'www.gipax.kr':'gipax-kr','baroapp.kr':'baroapp-kr'}
def s(r):
    u=urlparse(r.request.url);d=MAP.get(u.hostname);f=d and W+'/'+d+u.path+('index.html' if u.path.endswith('/') else '')
    if not d or not os.path.isfile(f):return r.abort()
    r.fulfill(body=open(f,'rb').read(),content_type=mimetypes.guess_type(f)[0] or 'text/plain',headers={'Access-Control-Allow-Origin':'*'})
A=json.load(open(R+'/offer/app.json',encoding='utf8'));SAD=re.compile('장례|부고|추모|사망|유족|자살|학대|폭력|성범죄|스토킹|실종');tt=lambda k:re.search('<title>(.*?)</title>',open(R+k.split('#')[0]+('index.html' if k.split('#')[0].endswith('/') else ''),encoding='utf8').read())[1]
ap=[next(k for k in A if k.startswith('/'+x+'/') and not SAD.search(tt(k))) for x in('teum','univ','sme','relief') if any(k.startswith('/'+x+'/') for k in A)]
U='https://www.gipax.kr';pic=next((a for a in sys.argv[1:] if a[0]!='-'),'')
L=[('/offer/#BIG-HIRE-1',1),('/pay/#BIG-HIRE-1',1),('/pay/bank/#BIG-HIRE-1',1),('/goods/auction/',0),('/insa/',0),('/package/',0)]+[(a,1) for a in ap]
J='''()=>[...document.querySelectorAll('.gpx-offer')].map(h=>{const o=h.shadowRoot,r=h.getBoundingClientRect();return[o.querySelectorAll('li').length,[...o.querySelectorAll('li span,li strong,h2,.q')].filter(e=>!e.textContent.trim()||e.scrollWidth>e.clientWidth+1).length,r.width,r.left>=-1&&r.right<=innerWidth+1]})'''
with sync_playwright() as p:
    b=p.chromium.launch()
    for w in(1280,390):
        for u,auto in L:
            g=b.new_page(locale='ko-KR',viewport=dict(width=w,height=900));er=[];g.on('pageerror',lambda x:er.append(str(x)[:120]));g.route('**/*',s);g.goto(U+u,wait_until='load')
            try:
                if not auto:g.wait_for_selector('.gpx-of .ch button',timeout=9000,state='attached');g.evaluate("document.querySelector('.gpx-of .ch button').click()")
                g.wait_for_selector('.gpx-offer',timeout=9000,state='attached')
            except Exception:bad.append((w,u,'제안서가 나오지 않음',er));g.close();continue
            g.wait_for_timeout(400);z=g.evaluate(J)
            if not z or any(x[0]!=10 or x[1] or not x[3] for x in z) or any('offer' in x for x in er):bad.append((w,u,z,er))
            if g.evaluate('document.documentElement.scrollWidth')>w+1:bad.append((w,u,'가로 넘침'))
            if u[:6]=='/pay/#':
                g.wait_for_timeout(1500);y=g.evaluate("document.querySelector('.gpx-offer').getBoundingClientRect().top")
                if not 0<=y<300:bad.append((w,u,'제안서가 첫 화면에 없음',y))
            m=g.evaluate("()=>{const h=document.querySelector('.gpx-offer').shadowRoot,b=h.querySelector('.m');if(b){b.click();return h.querySelector('.b').offsetHeight>100}return true}")
            if not m:bad.append((w,u,'펼쳐지지 않음'))
            if pic:g.evaluate("document.querySelector('.gpx-offer').scrollIntoView()");g.wait_for_timeout(300);g.screenshot(path=f"{pic}{w}{re.sub('[^a-z]','_',u)}.png")
            g.close()
    g=b.new_page(locale='ko-KR',viewport=dict(width=1280,height=900));g.route('**/*',s);g.goto(U+'/offer/');g.fill('#q','근로계약');g.press('#q','Enter');g.wait_for_selector('#r a')
    g.click('.ls summary');g.wait_for_selector('.ls details a')
    if '--all' in sys.argv:
        for w in(1100,340):
            z=g.evaluate('''async([L,w])=>{const o=[];const d=document.createElement('div');d.style.width=w+'px';document.body.append(d);for(const c of L){const n=await GPXOFFER(c);if(!n){o.push([c,'없음']);continue}d.replaceChildren(n);const s=n.shadowRoot,l=s.querySelectorAll('li');if(l.length!==10||[...s.querySelectorAll('strong,span,h2,p,a')].some(e=>!e.textContent.trim()||e.scrollWidth>e.clientWidth+2&&getComputedStyle(e).display!=='inline'||/undefined|NaN/.test(e.textContent)))o.push([c,l.length,[...s.querySelectorAll('strong,span,h2,p,a')].filter(e=>!e.textContent.trim()||e.scrollWidth>e.clientWidth+2).map(e=>e.textContent.slice(0,40))])}return o}''',[[x[0] for x in P],w]);bad+=[(w,x) for x in z]
for x in bad[:40]:print(x)
print('제안서 점검: 틀림',len(bad),'| 상품',len(P));sys.exit(bool(bad))
