#!/usr/bin/env python3
"""베낀 가짜 홈 알림이 가짜 주소에서만 뜨는지 본다. python3 ops/shield/faketest.py"""
import os
from playwright.sync_api import sync_playwright
B=os.path.abspath(os.path.dirname(os.path.abspath(__file__))+'/../../..');js=open(B+'/baroapp-kr/shared/gip-bug.js',encoding='utf8').read();e=0
with sync_playwright() as p:
    b=p.chromium.launch()
    for u,w in(('https://gipax-kr.shop/pay/',1),('https://www.gipax.kr.evil.com/',1),('https://fakegipax.kr/',1),('https://www.gipax.kr/x/',0),('https://gipguard.kr/',0),('https://intelcore.kr/',0),('http://localhost/',0),('https://www-gipax-kr.translate.goog/',0),('https://chochanwoo7114-dot.github.io/gip-reserve/',0),('https://xn--989az0av46be1c.xn--3e0b707e/',0)):
        g=b.new_page();g.route('**/*',lambda r:r.fulfill(body='<html><body><p>x</p><script data-gip-bug="lite" src="/b.js"></script></body></html>',content_type='text/html; charset=utf-8') if r.request.resource_type=='document' else r.fulfill(body=js,content_type='text/javascript') if r.request.url.endswith('/b.js') else r.abort())
        g.goto(u);g.wait_for_timeout(200);n=g.locator('#gip-fake').count()
        if n!=w:e+=1;print('틀림',u,n)
        g.close()
    b.close()
print('가짜 홈 시험 10, 틀림',e);raise SystemExit(bool(e))
