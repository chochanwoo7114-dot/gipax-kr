# AI 비서용 길 시험: 가짜 비서를 붙여 세 도구를 실제로 불러 본다. 두 저장소가 나란히 있어야 한다
import os,json,sys
from playwright.sync_api import sync_playwright
R=os.path.abspath(os.path.join(os.path.dirname(__file__),'../..'));B=os.path.join(R,'../baroapp-kr')
FAKE="const T={};Object.defineProperty(document,'modelContext',{value:{registerTool:async t=>{T[t.name]=t}}});window.__T=T;"
bad=0
def route(r):
    u=r.request.url.split('?')[0].split('#')[0]
    for h,d in (('https://www.gipax.kr',R),('https://baroapp.kr',B)):
        if u.startswith(h+'/'):
            p=d+u[len(h):]; p=p+'index.html' if p.endswith('/') else p
            if os.path.isfile(p): return r.fulfill(path=p,headers={'access-control-allow-origin':'*'})
    r.abort()
with sync_playwright() as p:
    b=p.chromium.launch()
    for page,fake in (('https://www.gipax.kr/total/',1),('https://baroapp.kr/apps/vat/',1),('https://www.gipax.kr/teum/138/',0)):
        c=b.new_context();g=c.new_page();errs=[];g.on('pageerror',lambda e:errs.append(str(e)[:120]))
        if fake:g.add_init_script(FAKE)
        g.route('**/*',route);g.goto(page,wait_until='load');g.wait_for_timeout(1500)
        names=g.evaluate("window.__T?Object.keys(__T):[]")
        if fake:
            a=g.evaluate("__T.find_gipax_app.execute({query:'전월세 계산',limit:3})")
            s=g.evaluate("__T.find_gipax_product.execute({query:'재고',limit:99})")
            o=g.evaluate("__T.about_this_page.execute({})")
            n=g.evaluate("__T.find_gipax_app.execute({query:''})")
            ok=len(names)==3 and a['count']==3 and '전월세' in a['apps'][0]['name'] and s['count']==10 and all(x['price_krw']>0 or x['price_krw']==0 for x in s['products']) and o['title'] and n['count']==0 and all(x['url'].startswith('https://') for x in a['apps']+s['products'])
            print(page,'좋음' if ok else '틀림',a['apps'][0],s['products'][0]['name'],o['title'])
        else: ok=not names and not g.evaluate("!!document.querySelector('script[src*=gip-agent]')");print(page,'기능 없는 브라우저에서는 부르지 않음' if ok else '틀림')
        if errs:print(errs);ok=False
        bad+=not ok
    b.close()
print('틀림',bad);sys.exit(bad>0)
