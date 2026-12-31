#!/usr/bin/env python3
"""지팍스 공식 마크(2026-12-29 대표가 정함). ci.json 의 선을 바꾸지 않고 색과 배치만 달리해 뽑는다. python3 ops/minwon/ci.py
/gipax-ci.svg 세로 로고, /gipax-h(-w).svg 가로 로고(흰 바탕, 짙은 바탕), /gipax-mark(-w).svg 심볼, gipax-ci-192, 512.png 아이콘"""
import json,os
from playwright.sync_api import sync_playwright
R=os.path.abspath(os.path.dirname(__file__)+'/../..');J=json.load(open(os.path.dirname(os.path.abspath(__file__))+'/ci.json'));N='#0c1f41'
def sym(n):return ''.join(f'<path d="M{"L".join(f"{x:g} {y:g}" for x,y in p)}Z" fill="{n if c==N else c}"/>' for c,p in J['P'])
def tx(k,n,t=''):return f'<path d="{J[k]}" fill="{n}" fill-rule="evenodd"{t}/>'
def svg(vb,b,t='GIPAX'):return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="{vb}" role="img" aria-label="{t}"><title>{t}</title>{b}</svg>'
T='GIPAX ORBIT 지팍스 오르빗 불편 해소 창구';O={'gipax-ci':svg('240 170 544 684',sym(N)+tx('W',N)+tx('S',N),T)}
for s,n in(('',N),('-w','#fff')):
    O['gipax-mark'+s]=svg('312 186 400 400',sym(n))
    # 가로: 심볼 오른쪽에 글자 두 줄. 글자는 원본 비율 그대로 옮기기만 한다
    O['gipax-h'+s]=svg('318 194 1366 384',sym(n)+f'<g transform="translate(245.1,-986.4) scale(1.9)">{tx("W",n)}</g><g transform="translate(79.9,-992.7) scale(1.9)">{tx("S",n)}</g>',T)
for k,v in O.items():open(f'{R}/{k}.svg','w',encoding='utf8').write(v)
with sync_playwright() as p:
    b=p.chromium.launch()
    for z in(192,512):
        g=b.new_page(viewport=dict(width=z,height=z));g.set_content(f'<body style="margin:0;background:#fff"><div style="padding:{z*.1}px;width:{z}px;box-sizing:border-box">{O["gipax-mark"]}</div>');g.screenshot(path=f'{R}/gipax-ci-{z}.png')
    g=b.new_page(viewport=dict(width=1200,height=420));g.set_content(f'<body style="margin:0;display:flex;align-items:center"><div style="width:300px;padding:20px">{O["gipax-ci"]}</div><div style="width:400px;padding:20px">{O["gipax-h"]}</div><div style="width:400px;padding:20px;background:{N}">{O["gipax-h-w"]}</div>');g.screenshot(path='/home/claude/work/brand/ci-all.png');
    # 첫 화면 대표 그림
    g=b.new_page(viewport=dict(width=1200,height=630));g.set_content(f'<body style="margin:0;height:630px;background:#fff;display:grid;grid-template-columns:560px 1fr;align-items:center;font-family:IBM Plex Sans KR;color:{N};word-break:keep-all"><div style="padding:0 40px 0 70px">{O["gipax-ci"]}</div><div style="background:{N};color:#fff;height:630px;display:flex;flex-direction:column;justify-content:center;padding:0 56px"><div style="font-size:66px;font-weight:700;line-height:1.25">막힌 자리에서<br>다음 한 걸음</div><div style="font-size:31px;margin-top:26px;line-height:1.5">중소기업 AI 전환과 업종별 프로그램</div><div style="font-size:29px;font-weight:700;color:#3cc9bd;margin-top:54px">www.gipax.kr</div></div>');g.wait_for_timeout(300);g.screenshot(path=R+'/og.png');b.close()
