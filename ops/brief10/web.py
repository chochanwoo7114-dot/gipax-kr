#!/usr/bin/env python3
"""브리핑 열 곳을 열어 본다: 1280 과 390, 셈, 근거 100, 크게 보기, 넘침. python3 ops/brief10/web.py [그림폴더]"""
import http.server,threading,functools,sys,os
from playwright.sync_api import sync_playwright
R=os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))));W=os.path.dirname(R);out=sys.argv[1] if len(sys.argv)>1 else ''
def sv(d):
    class Q(http.server.SimpleHTTPRequestHandler):
        def log_message(s,*a):pass
    s=http.server.ThreadingHTTPServer(('127.0.0.1',0),functools.partial(Q,directory=d));threading.Thread(target=s.serve_forever,daemon=True).start();return f'http://127.0.0.1:{s.server_port}/'
A=sv(R);G=sv(W+'/gipguard-kr');bad=n=0
def ok(c,m):
    global n,bad;n+=1
    if not c:bad+=1;print('틀림',m)
L=[(h,A+h+'/') for h in('total','package','package/world','app1000','city','doneclass','newsroom','sitecheck','pro')]+[('guard',G)]
with sync_playwright() as p:
    b=p.chromium.launch()
    for w in(1280,390):
        g=b.new_page(viewport=dict(width=w,height=800));g.route('**/*',lambda r:r.continue_() if '127.0.0.1' in r.request.url else r.abort());er=[];g.on('pageerror',lambda e:er.append(str(e)))
        for h,u in L:
            er.clear();g.goto(u);g.wait_for_timeout(500);q=g.locator('#brief');k=h.replace('/','-')
            ok(g.evaluate('document.documentElement.scrollWidth<=innerWidth+1'),f'{w} {h} 넘침 {g.evaluate("document.documentElement.scrollWidth")}');ok(q.locator('.bf-r>li').count()==12,h+' 열둘')
            x=q.locator('.bf-r strong').first;t=x.inner_text();q.locator('.bf-in input').first.fill('77');ok(x.inner_text()!=t,h+' 셈');q.locator('.bf-in input').first.fill('');ok('NaN' not in q.inner_text(),h+' 빈칸');g.reload();g.wait_for_timeout(400)
            if h=='total':q.locator('.bf-ld').click();g.wait_for_timeout(300)
            ok(q.locator('details li').count()==100,h+' 백 가지');ok(x.inner_text()==t,f'{h} 처음 값 {t} {x.inner_text()}')
            bd=g.evaluate("getComputedStyle(document.querySelector('.bf-r>li')).borderTopWidth+getComputedStyle(document.querySelector('.bf-r>li')).borderTopColor");ok(bd=='5pxrgb(211, 18, 31)',h+' 붉은 테 '+bd)
            o=g.evaluate("[...document.querySelectorAll('#brief *')].filter(e=>e.scrollWidth>e.clientWidth+2&&getComputedStyle(e).overflow!=='visible'||e.getBoundingClientRect().right>innerWidth+1).map(e=>e.className+e.tagName).slice(0,4)");ok(not o,f'{w} {h} 잘림 {o}')
            if out:q.screenshot(path=f'{out}/{k}-{w}.png')
            q.locator('[data-bf=show]').click();g.wait_for_timeout(200);d=g.locator('dialog.bf-d');ok(d.count()==1,h+' 크게');z=d.bounding_box();ok([z['x'],z['y'],z['width'],z['height']]==[0,0,w,800],f'{w} {h} 화면 꽉 {z}');c=0
            while g.locator('.bf-nav button').nth(1).is_enabled():
                s=g.evaluate("(()=>{const w=document.querySelector('.bf-w');return [w.scrollHeight-w.clientHeight,w.scrollWidth-w.clientWidth]})()");c+=1
                if w==1280 and s[0]>40:print('  길다',h,c,s)
                ok(s[1]<=1,f'{w} {h} 장 {c} 옆 넘침')
                if out and w==1280 and c in(1,2,5,7):g.screenshot(path=f'{out}/{k}-s{c}.png')
                g.keyboard.press('ArrowRight')
            ok(c==16,f'{h} 장 수 {c+1}');g.locator('.bf-nav button').last.click();g.wait_for_timeout(150);ok(g.locator('dialog.bf-d').count()==0,h+' 닫기');ok(not er,h+' 오류 '+str(er[:1]))
    b.close()
print('본 것',n,'틀림',bad);sys.exit(bool(bad))
