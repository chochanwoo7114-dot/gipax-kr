#!/usr/bin/env python3
"""병원용 20가지를 모두 열어 눌러 본다: 세트마다 앱 셋, 1280 과 390. 틀리면 1. python3 ops/hospital/web.py [그림폴더]"""
import http.server,threading,functools,sys,json,os
from playwright.sync_api import sync_playwright
R=os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))));os.chdir(R)
class Q(http.server.SimpleHTTPRequestHandler):
    def log_message(s,*a):pass
sv=http.server.ThreadingHTTPServer(('127.0.0.1',0),functools.partial(Q,directory=R));threading.Thread(target=sv.serve_forever,daemon=True).start();B=f'http://127.0.0.1:{sv.server_port}';bad=[];n=0;L=json.load(open('ops/hospital/apps.json',encoding='utf8'))
def ok(c,m):
    global n;n+=1
    if not c:bad.append(m);print('틀림',m)
with sync_playwright() as p:
    b=p.chromium.launch()
    for w in(1280,390):
        cx=b.new_context(viewport=dict(width=w,height=900));cx.route('**/*',lambda r:r.continue_() if r.request.url.startswith(B) else r.abort());g=cx.new_page();er=[];g.on('pageerror',lambda e:er.append(str(e)));g.on('dialog',lambda d:d.accept())
        g.goto(B+'/app1000/hospital/');ok(g.locator('.ls li').count()==20,'20칸');ok(g.evaluate('document.documentElement.scrollWidth<=innerWidth'),f'{w} 첫 화면 넘침');ok(g.locator('.bk>div').count() in(0,4),'묶음')
        ok(all(g.evaluate('[...document.querySelectorAll("main a[href^=\'/\']")].map(a=>a.getAttribute("href").split(/[?#]/)[0])') and [os.path.exists('.'+h+('index.html' if h.endswith('/') else '')) for h in g.evaluate('[...document.querySelectorAll("main a[href^=\'/\']")].map(a=>a.getAttribute("href").split(/[?#]/)[0])')]),'길')
        if len(sys.argv)>1:g.screenshot(path=f'{sys.argv[1]}/home{w}.png',full_page=True)
        for s in range(1,21):
            for a in(1,2,3):
                x=L[(s-1)*3+a-1];m=f'{w} {x["id"]} {x["k"]} {x["n"]}';er.clear();g.goto(f'{B}/app1000/hospital/{s}/?a={a}');g.wait_for_timeout(60)
                ok(g.evaluate('AP.id')==x['id'],m+' 고른 앱');ok(g.locator('.tb a[aria-current]').inner_text()==x['n'],m+' 탭');ok(g.evaluate('document.documentElement.scrollWidth<=innerWidth'),m+' 넘침')
                t0=g.inner_text('#t');ok(len(t0)>40,m+' 빈 화면')
                for i in g.locator('#t input:not([type=checkbox]):not([type=file]),#t textarea').all():
                    if i.is_visible() and not i.input_value():
                        ty=i.get_attribute('type') or 'text';i.fill('2027-03-02' if ty=='date' else '7' if ty=='number' else '시험 7')
                v=g.locator('#t button:visible')
                if v.count():
                    v.first.click();g.wait_for_timeout(40);ok(len(g.inner_text('#t'))>40,m+' 누른 뒤')
                ok(not er,m+' 오류 '+str(er[:1]))
                if len(sys.argv)>1 and (s,a) in((1,1),(3,1),(8,1),(15,1),(17,1),(20,2)):g.screenshot(path=f'{sys.argv[1]}/s{s}-{a}-{w}.png',full_page=True)
    b.close()
print('눌러 본 것',n,'틀림',len(bad));sys.exit(bool(bad))
