#!/usr/bin/env python3
"""금리 전광판 RATEBOARD 로고(2026-12-29 대표가 정함)를 벡터로 옮긴다. 원본: ci-src.png. 모양은 바꾸지 않는다. python3 ops/rate/board/ci.py"""
import os,cv2,zipfile,base64,numpy as np
from playwright.sync_api import sync_playwright
d=os.path.dirname(os.path.abspath(__file__));O=os.path.abspath(d+'/../../../rate/board');K=8
r=cv2.imread(d+'/ci-src.png',-1).astype(np.float32);a=r[:,:,3:]/255 if r.shape[2]==4 else 1;im=r[:,:,2::-1]*a+255*(1-a)
at=lambda x,y:np.median(im[y-2:y+3,x-2:x+3].reshape(-1,3),axis=0)
C=dict(w=np.array([255,255,255.]),n=at(500,574),l=at(455,350),m=at(530,440),t=at(740,270),o=at(455,350),q=at(535,493),bt=at(660,461));print({k:v.round().astype(int).tolist() for k,v in C.items()})
B=cv2.resize(im,None,fx=K,fy=K,interpolation=cv2.INTER_CUBIC);S=B[:600*K];ks=['w','n','l','m','t'];D=np.stack([((S-C[k])**2).sum(2) for k in ks]);L=D.argmin(0)
def path(m,eps=.2,x0=0,y0=0,mn=4):
    cs,_=cv2.findContours(m.astype(np.uint8),cv2.RETR_CCOMP,cv2.CHAIN_APPROX_NONE);s=''
    for c in cs:
        if cv2.contourArea(c)<mn*K*K:continue
        q=cv2.approxPolyDP(c,eps*K,True)[:,0]/K;s+='M'+'L'.join(f'{x+x0:.1f} {y+y0:.1f}' for x,y in q)+'Z'
    return s
ink=(255-S.min(2))>118;navy=ink&(S[:,:,1]<115);gr=ink&~navy
op=lambda m,k:cv2.morphologyEx(m.astype(np.uint8),cv2.MORPH_OPEN,np.ones((k*K,k*K),np.uint8))
hx=lambda v:'#%02x%02x%02x'%tuple(int(round(x)) for x in v);N='#0c2342'
P=[('l',path(gr)),('m',path(op(gr&(L==3),3),.7,mn=60)),('t',path(op(gr&(L==4),3),.7,mn=60))];FR=path(navy)
tx=lambda y0,y1:path((255-B[y0*K:y1*K].min(2))>118,.12,0,y0,1)
W,H=tx(630,730),tx(738,820);t=lambda p,c:f'<path d="{p}" fill="{c}" fill-rule="evenodd"/>'
def sym(w=0):return t(FR,'#fff' if w else N)+''.join(t(p,hx(C[k])) for k,p in P)
svg=lambda vb,b,n:f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="{vb}" role="img" aria-label="{n}"><title>{n}</title>{b}</svg>'
T='금리 전광판 RATEBOARD';h=lambda w:sym(w)+f'<g transform="translate(580,-430) scale(1.18)">{t(W,"#fff" if w else N)}</g><g transform="translate(320,-500) scale(1.28)">{t(H,"#62e8c4" if w else N)}</g>'
F=dict(ci=svg('166 206 692 612',sym()+t(W,N)+t(H,N),T),h=svg('290 210 1300 384',h(0),T),mark=svg('284 158 486 486',sym(),T));F['h-w']=svg('290 210 1300 384',h(1),T);F['mark-w']=svg('284 158 486 486',sym(1),T)
for k,v in F.items():open(f'{O}/{k}.svg','w',encoding='utf8').write(v);print(k,len(v))
with sync_playwright() as p:
    b=p.chromium.launch();Z=zipfile.ZipFile('/home/claude/work/RATEBOARD_금리전광판_로고_모음.zip','w',zipfile.ZIP_DEFLATED)
    for z in(180,512):
        g=b.new_page(viewport=dict(width=z,height=z));g.set_content(f'<body style="margin:0;background:#fff"><div style="padding:{z*.06}px;width:{z}px;box-sizing:border-box">{F["mark"]}</div>');g.screenshot(path=f'{O}/ci-{z}.png');g.close()
    Z.write(O+'/ci-512.png','금리 전광판 앱 아이콘 512.png')
    for k,n,w,hh in(('ci','세로 로고',2076,1836),('h','가로 로고',2600,768),('h-w','가로 로고 짙은 바탕용',2600,768),('mark','심볼',1500,1500),('mark-w','심볼 짙은 바탕용',1500,1500)):
        g=b.new_page(viewport=dict(width=w,height=hh));g.set_content('<style>body{margin:0}svg{display:block;width:100%}</style>'+F[k]);Z.writestr(f'금리 전광판 {n}.png',g.screenshot(omit_background=True));Z.writestr(f'금리 전광판 {n}.svg',F[k]);g.close()
    Z.close();g=b.new_page(viewport=dict(width=1700,height=720));fr=lambda s,w,bg='#fff':f'<img style="width:{w}px;background:{bg}" src="data:image/svg+xml;base64,{base64.b64encode(s.encode()).decode()}">'
    g.set_content(f'<body style="margin:0;display:flex;align-items:center;gap:10px"><img src="data:image/png;base64,{base64.b64encode(open(d+"/ci-src.png","rb").read()).decode()}" width="680">{fr(F["ci"],500)}<div>{fr(F["h"],460)}<br>{fr(F["h-w"],460,"#0c2342")}</div>');g.wait_for_timeout(300);g.screenshot(path='/home/claude/work/cib.png');b.close()
