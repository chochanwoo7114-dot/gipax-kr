#!/usr/bin/env python3
"""창구 대표 그림과 앱 아이콘. 쓰는 법: python3 ops/minwon/img.py"""
import os
from playwright.sync_api import sync_playwright
O=os.path.abspath(os.path.dirname(__file__)+'/../../minwon');m=open(O+'/mark.svg').read();w=open(O+'/mark-w.svg').read()
og=f'''<body style="margin:0;width:1200px;height:630px;background:#0b4a3f;color:#fff;font-family:'Do Hyeon';display:grid;grid-template-columns:1fr 470px"><div style="padding:70px 0 0 72px"><div style="display:flex;gap:22px;align-items:center;font-size:58px"><div style="width:92px">{w}</div>지팍스</div><div style="font-size:42px;color:#ffd84a;margin-top:78px">불편 해소 창구</div><div style="font-size:112px;line-height:1.06;margin-top:6px">어디서<br>막히셨나요?</div></div><div style="display:grid;grid-template-columns:1fr 1fr;gap:12px;padding:44px 44px 44px 0;color:#10231e">'''+''.join(f'<div style="background:#e6f1ea;display:flex;flex-direction:column"><div style="background:#ffd84a;font-size:104px;line-height:1;text-align:center;padding:20px 0 12px">{i}</div><div style="font-size:39px;line-height:1.1;padding:20px 12px;text-align:center">{t}</div></div>' for i,t in enumerate(['정부','자치단체','단체와<br>협회','공기업'],1))+'</div></body>'
with sync_playwright() as p:
    b=p.chromium.launch();g=b.new_page(viewport=dict(width=1200,height=630));g.set_content(og);g.wait_for_timeout(400);g.screenshot(path=O+'/og.png')
    for n in(192,512):
        g=b.new_page(viewport=dict(width=n,height=n));g.set_content(f'<body style="margin:0;background:#e6f1ea"><div style="padding:{n*.17}px;box-sizing:border-box;width:{n}px">{m}</div>');g.screenshot(path=f'{O}/mark-{n}.png')
    b.close()
