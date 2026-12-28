#!/usr/bin/env python3
"""창구 대표 그림과 앱 아이콘. 쓰는 법: python3 ops/minwon/img.py"""
import os
from playwright.sync_api import sync_playwright
O=os.path.abspath(os.path.dirname(__file__)+'/../../minwon');w=open(O+'/../gipax-h-w.svg').read()
og=f'''<body style="margin:0;width:1200px;height:630px;background:#0c1f41;color:#fff;font-family:'IBM Plex Sans KR';font-weight:700;letter-spacing:-.03em;display:grid;grid-template-columns:1fr 470px"><div style="padding:70px 0 0 72px"><div style="display:flex;gap:22px;align-items:center;font-size:58px"><div style="width:380px">{w}</div></div><div style="height:96px"></div><div style="font-size:88px;line-height:1.18;margin-top:6px">어디서<br>막히셨나요?</div></div><div style="display:grid;grid-template-columns:1fr 1fr;gap:12px;padding:44px 44px 44px 0;color:#0c1f41">'''+''.join(f'<div style="background:#e6f4f3;display:flex;flex-direction:column"><div style="background:#4fc7bc;font-size:104px;line-height:1;text-align:center;padding:20px 0 12px">{i}</div><div style="font-size:34px;line-height:1.2;padding:20px 12px;text-align:center">{t}</div></div>' for i,t in enumerate(['정부','자치단체','단체와<br>협회','공기업'],1))+'</div></body>'
with sync_playwright() as p:
    b=p.chromium.launch();g=b.new_page(viewport=dict(width=1200,height=630));g.set_content(og);g.wait_for_timeout(400);g.screenshot(path=O+'/og.png')
    b.close()
