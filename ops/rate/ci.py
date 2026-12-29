#!/usr/bin/env python3
"""이자체크 IJACHECK 로고(2026-12-29 대표가 정함)를 벡터로 옮긴다. 원본 그림: ops/rate/ci-src.png. 모양은 바꾸지 않는다. python3 ops/rate/ci.py"""
import os,cv2,zipfile,base64,numpy as np
from playwright.sync_api import sync_playwright
d=os.path.dirname(os.path.abspath(__file__));O=os.path.abspath(d+'/../../rate');K=8
r=cv2.imread(d+'/ci-src.png',-1).astype(np.float32);a=r[:,:,3:]/255;im=r[:,:,2::-1]*a+255*(1-a)
B=cv2.resize(im,None,fx=K,fy=K,interpolation=cv2.INTER_CUBIC)
def path(m,eps=.14,x0=0,y0=0,mn=6):
    cs,_=cv2.findContours(m.astype(np.uint8),cv2.RETR_CCOMP,cv2.CHAIN_APPROX_NONE);s=''
    for c in cs:
        if cv2.contourArea(c)<mn*K*K:continue
        q=cv2.approxPolyDP(c,eps*K,True)[:,0]/K+.5/K-.5+.5;s+='M'+'L'.join(f'{x+x0:.1f} {y+y0:.1f}' for x,y in q)+'Z'
    return s
def ink(b):return (255-b.min(2))>118          # 흰 바탕과 색의 가운데
def op(m,k=2):return cv2.morphologyEx(m.astype(np.uint8),cv2.MORPH_OPEN,np.ones((k*K,k*K),np.uint8))
S=B[:600*K];I=ink(S);R_,G_,B_=S[:,:,0],S[:,:,1],S[:,:,2]
gr=I&(G_>B_);bl=I&(B_>=G_);dg=op(gr&(G_<163)&(R_<17));nv=op(bl&(G_<66)&(B_<165))
# 테두리의 섞인 색은 버리고 큰 면만
big=lambda m,n:max(0,n) or m
def keep(m,mn):
    n,l,s,_=cv2.connectedComponentsWithStats(m.astype(np.uint8));o=np.zeros(m.shape,np.uint8)
    for i in range(1,n):
        if s[i,4]>mn*K*K:o[l==i]=1
    return o
gr,bl,dg=keep(gr,400),keep(bl,400),keep(dg,250)
P=dict(g=path(gr),d=path(dg,.5),b=path(bl))
tx=lambda y0,y1:path(ink(B[y0*K:y1*K]),.12,0,y0,1)
W,H,T=tx(610,740),tx(745,835),tx(840,900)
DEF='''<defs><linearGradient id="g" gradientUnits="userSpaceOnUse" x1="470" y1="400" x2="735" y2="140"><stop offset="0" stop-color="#14b27f"/><stop offset=".25" stop-color="#14b480"/><stop offset=".7" stop-color="#12cd9b"/><stop offset="1" stop-color="#11d3a6"/></linearGradient><linearGradient id="b" gradientUnits="userSpaceOnUse" x1="690" y1="470" x2="620" y2="560"><stop offset="0" stop-color="#1d4bcf"/><stop offset="1" stop-color="#1d398f"/></linearGradient><clipPath id="c"><path d="%s" clip-rule="evenodd"/></clipPath></defs>'''%P['b']
# 짙은 남색 면: 원본에서 잰 갈라지는 선 (570,381) → (583,484) 왼쪽 전부
def sym(w=0):return DEF+f'<path d="{P["g"]}" fill="url(#g)" fill-rule="evenodd"/><path d="{P["d"]}" fill="#0a936b"/><path d="{P["b"]}" fill="{"#6f9bff" if w else "url(#b)"}" fill-rule="evenodd"/><path clip-path="url(#c)" d="M570 379L571 392Q574 440 583.5 484L590 590H420V379Z" fill="{"#4f7be8" if w else "#1d398a"}"/>'
t=lambda p,c:f'<path d="{p}" fill="{c}" fill-rule="evenodd"/>'
svg=lambda vb,b,n:f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="{vb}" role="img" aria-label="{n}"><title>{n}</title>{b}</svg>'
N='이자체크 IJACHECK';h=lambda w:sym(w)+f'<g transform="translate(530,-650) scale(1.42)">{t(W,"#fff" if w else "#1d3985")}</g><g transform="translate(300,-633) scale(1.42)">{t(H,"#8fb2ff" if w else "#1d4ed1")}</g>'
F=dict(ci=svg('196 124 634 772',sym()+t(W,'#1d3985')+t(H,'#1d4ed1')+t(T,'#26344f'),N+', 금융기관 이자 확인과 비교'),h=svg('296 126 1412 460',h(0),N),mark=svg('288 112 482 482',sym(),N));F['h-w']=svg('296 126 1412 460',h(1),N);F['mark-w']=svg('288 112 482 482',sym(1),N)
for k,v in F.items():open(f'{O}/{k}.svg','w',encoding='utf8').write(v);print(k,len(v))
with sync_playwright() as p:
    b=p.chromium.launch();Z=zipfile.ZipFile('/home/claude/work/IJACHECK_이자체크_로고_모음.zip','w',zipfile.ZIP_DEFLATED)
    for z in(180,192,512):
        g=b.new_page(viewport=dict(width=z,height=z));g.set_content(f'<body style="margin:0;background:#fff"><div style="padding:{z*.1}px;width:{z}px;box-sizing:border-box">{F["mark"]}</div>');g.screenshot(path=f'{O}/ci-{z}.png');g.close()
    Z.write(O+'/ci-512.png','이자체크 앱 아이콘 512.png')
    for k,n,w,hh in(('ci','세로 로고',1902,2316),('h','가로 로고',2824,920),('h-w','가로 로고 짙은 바탕용',2824,920),('mark','심볼',1500,1500),('mark-w','심볼 짙은 바탕용',1500,1500)):
        g=b.new_page(viewport=dict(width=w,height=hh));g.set_content('<style>body{margin:0}svg{display:block;width:100%}</style>'+F[k]);Z.writestr(f'이자체크 {n}.png',g.screenshot(omit_background=True));Z.writestr(f'이자체크 {n}.svg',F[k]);g.close()
    Z.close();g=b.new_page(viewport=dict(width=1700,height=800));fr=lambda s,w,bg='#fff':f'<img style="width:{w}px;background:{bg}" src="data:image/svg+xml;base64,{base64.b64encode(s.encode()).decode()}">'
    g.set_content(f'<body style="margin:0;display:flex;align-items:center;gap:10px"><img src="data:image/png;base64,{base64.b64encode(open(d+"/ci-src.png","rb").read()).decode()}" width="700">{fr(F["ci"],430)}<div>{fr(F["h"],480)}<br>{fr(F["h-w"],480,"#14265c")}</div>');g.wait_for_timeout(300);g.screenshot(path='/home/claude/work/cirate.png');b.close()
