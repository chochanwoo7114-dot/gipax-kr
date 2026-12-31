#!/usr/bin/env python3
"""안내 데스크에 넣는 200개 홈 십자 연동표(200/cross/index.html) 만들기 (2026-12-30 대표 지시: 24개국 칸 위에 배치, 가로로 펼치기).
쓰는 법: python3 ops/growth/cross200.py (명단: global/cross.json, 십자 묶음과 색: 200/index.html). desk200.js 가 창으로 불러 쓴다.
넓은 화면은 18칸 x 15줄, 휴대폰은 35칸 x 8줄을 옆으로 민다. 십자 40개가 빈틈없이 맞물린다."""
import json,os,re,html
R=os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))));e=html.escape
C=json.load(open(R+'/global/cross.json',encoding='utf8'));t=open(R+'/200/index.html',encoding='utf8').read()
col=re.findall(r'<section class="x" data-s="\d+" style="--k:(#\w+);--l:(#\w+)"',t);assert len(col)==len(C['x'])==40
def fit(W,H):
    b=[]
    for o in range(5):
        c=[(x,y) for y in range(1,H-1) for x in range(1,W-1) if (x+2*y+o)%5==0]
        if len(c)>len(b):b=c
    return b
A=sorted(fit(18,15),key=lambda p:(p[1],p[0]))[:40];M=sorted(fit(35,8),key=lambda p:(p[0]//5,p[1]))[:40];assert len(A)==len(M)==40
D=[(0,0),(0,-1),(-1,0),(1,0),(0,1)];o=''
for k,x in enumerate(C['x']):
    o+=f'<ul class="x" aria-label="{e(x[0])}" style="--k:{col[k][0]};--l:{col[k][1]}">'
    for j,i in enumerate(x[1:]):
        h=C['h'][i-1];u=h[2] if h[2][0]!='/' else 'https://www.gipax.kr'+h[2];a=[A[k][0]+D[j][0]+1,A[k][1]+D[j][1]+1,M[k][0]+D[j][0]+1,M[k][1]+D[j][1]+1];n=i-1
        o+=f'<li{" class=m" if not j else ""} style="--a:{a[0]};--b:{a[1]};--c:{a[2]};--d:{a[3]}"><a href="{e(u)}" target="_top" data-i="{i}" title="{e(h[0]+": "+h[1])}"><i style="--x:{n%15};--y:{n//15}"></i><b>{e(h[0])}</b></a></li>'
    o+='</ul>'
CSS='''*{box-sizing:border-box}html,body{margin:0;background:#fff}body{font:700 12px/1.2 "Pretendard Variable",Pretendard,"Noto Sans KR","Noto Sans CJK KR",system-ui,sans-serif;letter-spacing:-.05em;color:#0b2140;}
#s{overflow-x:auto}
h1,.sk{position:absolute;width:1px;height:1px;overflow:hidden;clip-path:inset(50%)}main{display:grid;gap:4px;grid-template-columns:repeat(18,minmax(0,1fr));grid-auto-rows:78px}.x{display:contents;list-style:none}.x li{grid-column:var(--a);grid-row:var(--b);min-width:0;list-style:none}
a{display:flex;flex-direction:column;align-items:center;justify-content:center;gap:4px;height:100%;padding:3px 1px;background:var(--l);color:#0b2140;text-align:center;text-decoration:none;overflow:hidden}.m a{background:var(--k);color:#fff}
b{font:inherit;font-weight:700;word-break:keep-all;overflow-wrap:anywhere;width:100%}i{flex:none;width:26px;height:26px;border-radius:5px;background:#fff url(/200/marks.webp) calc(var(--x)*-26px) calc(var(--y)*-26px)/390px 390px no-repeat}
.x:hover a,.x:focus-within a{outline:3px solid var(--k);outline-offset:-3px}a:focus-visible{outline:4px solid #d9480f!important;outline-offset:-4px}a[aria-current]{box-shadow:inset 0 0 0 4px #f2b632}
@media(max-width:759px){main{grid-template-columns:repeat(35,66px);width:max-content;padding-bottom:10px}.x li{grid-column:var(--c);grid-row:var(--d)}}@media print{a{color:#000!important}}'''
s=f'''<!DOCTYPE html><html lang="ko" data-gip-set="guard frame"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>GIPAX ORBIT 200개 홈 십자 연동표</title><meta name="description" content="GIPAX ORBIT 200개 홈을 함께 쓰는 다섯 곳씩 십자로 묶은 연동표입니다. 칸을 누르면 그 홈이 바로 열립니다."><meta name="robots" content="noindex,follow"><link rel="canonical" href="https://www.gipax.kr/200/"><meta property="og:locale" content="ko_KR"><meta name="theme-color" content="#0a3b73"><meta name="referrer" content="strict-origin-when-cross-origin"><link rel="icon" href="/200/mark.svg"><style>{CSS}</style></head><body><h1>GIPAX ORBIT 200개 홈 십자 연동표</h1><div id="s"><main id="main">{o}</main></div><p class="sk">문의 02-783-3114</p><script>(function(){{var i=+(location.hash.match(/i=(\\d+)/)||[])[1],a=i&&document.querySelector('[data-i="'+i+'"]');if(!a)return;a.setAttribute('aria-current','page');if(innerWidth<760)document.getElementById('s').scrollLeft=a.getBoundingClientRect().left-innerWidth/2+33}})()</script></body></html>'''
os.makedirs(R+'/200/cross',exist_ok=True);open(R+'/200/cross/index.html','w',encoding='utf8').write(s);print(s.count('data-i='),len(s)//1024,'KB')
