#!/usr/bin/env python3
"""GIPAX 500 HOME 로고(2026-12-29 대표가 정함) 를 벡터로 옮긴다. 원본 그림: ops/h500/ci-src.png. 모양은 바꾸지 않는다. python3 ops/h500/ci.py"""
import os,cv2,numpy as np
from playwright.sync_api import sync_playwright
d=os.path.dirname(os.path.abspath(__file__));O=os.path.abspath(d+'/../../500')
r_=cv2.imread(d+'/ci-src.png',cv2.IMREAD_UNCHANGED).astype(np.float32);a_=r_[:,:,3:]/255;im=(r_[:,:,2::-1]*a_+255*(1-a_)).round().astype(np.uint8);K=8
C={'w':(255,255,255),'n':(11,37,69),'t':(5,163,146),'l':(24,176,158),'d':(17,112,127),'a':(245,160,18)}
for k,(x,y) in dict(n=(350,350),t=(400,558),l=(400,330),d=(445,340),a=(560,400)).items():C[k]=tuple(int(v) for v in np.median(im[y-3:y+4,x-3:x+4].reshape(-1,3),axis=0))
print(C);ks=list(C);P=np.array([C[k] for k in ks],np.float32)
big=cv2.resize(im,None,fx=K,fy=K,interpolation=cv2.INTER_CUBIC).astype(np.float32)
def lab(a,use):
    out=np.full(a.shape[:2],0,np.uint8);best=np.full(a.shape[:2],1e9,np.float32)
    for k in use:
        i=ks.index(k);D=((a-P[i])**2).sum(2);m=D<best;out[m]=i;best[m]=D[m]
    return out
def path(m,eps,x0=0,y0=0,mn=60):
    cs,_=cv2.findContours(m,cv2.RETR_CCOMP,cv2.CHAIN_APPROX_NONE);s=''
    for c in cs:
        if cv2.contourArea(c)<mn*K*K/16:continue
        q=cv2.approxPolyDP(c,eps*K,True)[:,0]/K;s+='M'+'L'.join(f'{x+x0:.1f} {y+y0:.1f}' for x,y in q)+'Z'
    return s
# 심볼: 원본에서 잰 꼭짓점을 곧은 선으로 이었다. 색 면은 짙은 색 위에 얹는다
PT=[('n',[(277,270),(292,292.5),(331.3,265.5),(331.3,526.5),(364,512.5),(364,483),(375.5,477),(375.5,437.5),(358.3,449.5),(358.3,245),(512,135),(666,245.5),(666,536),(599,536),(521.5,573),(693,573),(693,265.5),(732,292.5),(747,270),(512,102)]),
('n',[(512,215.5),(425,278.5),(468.5,299),(468.5,423.5),(512,405),(512,297),(557,265),(585.5,286),(585.5,427.5),(556,443),(556,473),(520,492.5),(520,523),(485,542.5),(485,573),(599.5,518.5),(599.5,278)]),
('d',[(512,157),(375.5,254.5),(425.5,279),(512,215.5)]),('l',[(512,157),(512,215.5),(599.5,278),(648.5,254.5)]),
('d',[(648.5,254.5),(599.5,278),(599.5,348.5),(648.5,313.5)]),('l',[(648.5,313.5),(599.5,348.5),(599.5,426),(648.5,460)]),('d',[(599.5,426),(599.5,518.5),(648.5,518.5),(648.5,460)]),
('l',[(375.5,254.5),(375.5,437.5),(425,401),(425,278.5)]),('d',[(425,278.5),(425,401),(375.5,437.5),(375.5,477),(410,462.5),(410,433),(468.5,408),(468.5,299)]),
('t',[(331,543),(331,573),(485,573),(485,543)]),('t',[(379.5,493),(379.5,523),(520,523),(520,493)]),('t',[(425.5,443),(425.5,473),(556,473),(556,443)]),
('a',[(331,543),(485,543),(520,523),(379.5,523)]),('a',[(379.5,493),(520,493),(556,473),(425.5,473)]),('a',[(425.5,443),(556,443),(585.5,427.5),(585.5,373.5)])]
SY=[(k,'M'+'L'.join(f'{x:g} {y:g}' for x,y in q)+'Z') for k,q in PT]
def txt(y0,y1,c):
    a=big[y0*K:y1*K];m=(lab(a,['w',c])!=0).astype(np.uint8);return path(m,.16,0,y0,4)
TX=[('n',txt(605,745,'n')),('t',txt(750,840,'t')),('n',txt(850,935,'n'))]
hx=lambda k,n:n if k=='n' else '#%02x%02x%02x'%C[k]
N='#0b2545';sy=lambda n:''.join(f'<path d="{p}" fill="{hx(k,n)}" stroke="{hx(k,n)}" stroke-width=".5"/>' for k,p in SY)
tx=lambda i,n:f'<path d="{TX[i][1]}" fill="{hx(TX[i][0],n)}" fill-rule="evenodd"/>'
svg=lambda vb,b,t:f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="{vb}" role="img" aria-label="{t}"><title>{t}</title>{b}</svg>'
T='GIPAX 500 HOME';F={'ci':svg('250 90 524 850',sy(N)+tx(0,N)+tx(1,N)+tx(2,N),T),'mark':svg('270 96 484 484',sy(N),T),'mark-w':svg('270 96 484 484',sy('#fff'),T)}
for s_,n in(('',N),('-w','#fff')):F['h'+s_]=svg('268 92 1322 492',sy(n)+f'<g transform="translate(396,-787) scale(1.55)">{tx(0,n)}{tx(1,n)}</g>',T)
for k,v in F.items():open(f'{O}/{k}.svg','w',encoding='utf8').write(v);print(k,len(v))
with sync_playwright() as p:
    b=p.chromium.launch()
    for z in(180,192,512):
        g=b.new_page(viewport=dict(width=z,height=z));g.set_content(f'<body style="margin:0;background:#fff"><div style="padding:{z*.1}px;width:{z}px;box-sizing:border-box">{F["mark"]}</div>');g.screenshot(path=f'{O}/ci-{z}.png');g.close()
    g=b.new_page(viewport=dict(width=1500,height=900));g.set_content(f'<body style="margin:0;display:flex;align-items:center;gap:20px"><img src="data:image/png;base64,{__import__("base64").b64encode(open(d+"/ci-src.png","rb").read()).decode()}" width="620"><div style="width:380px">{F["ci"]}</div><div style="width:420px">{F["h"]}<div style="background:{N};padding:20px">{F["h-w"]}</div></div>');g.screenshot(path='/home/claude/work/ci500.png');b.close()
