"""앱 이용권 시험: 결제가 열렸다고 치고 앱을 눌러 본다. python3 ops/appprice/test.py"""
import http.server,threading,functools
from playwright.sync_api import sync_playwright
class Q(http.server.SimpleHTTPRequestHandler):
    def log_message(s,*a):pass
s=http.server.ThreadingHTTPServer(('127.0.0.1',8952),functools.partial(Q,directory='.'));threading.Thread(target=s.serve_forever,daemon=True).start()
import json,random
U='http://127.0.0.1:8952';T=json.load(open('ops/appprice/table.json'))['pay'];FR=[u for u in json.load(open('ops/appprice/table.json'))['free'] if u[0]=='/']
random.seed(5);S=random.sample(list(T),30)+['/in/t/freeslot/','/in/t/manymsg/']+['/salim/9/','/rcon/lap/','/agency/ex-1/','/relief/h-162/','/teum/5/','/in/tune/']
home=open('pay/gpx-home.js',encoding='utf8').read().replace('var ON = false','var ON = true',1);bad=[]
with sync_playwright() as p:
    b=p.chromium.launch()
    def ctx(w=1000):
        c=b.new_context(viewport={'width':w,'height':800});c.route(lambda x:'127.0.0.1' not in x,lambda r:r.abort());c.route('**/pay/gpx-home.js*',lambda r:r.fulfill(body=home,content_type='text/javascript'));return c
    c=ctx();q=c.new_page();k=0
    for u in S:
        q.goto(U+u)
        try:q.wait_for_selector('#gpx-app a',timeout=8000)
        except Exception:bad.append((u,'값 줄 없음',q.evaluate("[!!self.GPXHOME,(document.getElementById('gpx-app')||{}).textContent]")));continue
        q.wait_for_timeout(150)
        r=q.evaluate("""()=>{const L=[...document.querySelectorAll('main button,main input,main select,main textarea')].filter(e=>e.offsetHeight&&!e.closest('#gpx-app,#goods')),e=L[0];if(!e)return 'none';const v=e.value;e.scrollIntoView();e.click();const d=document.querySelector('dialog[open]');const o=!!d;const h=d&&d.querySelector('a').getAttribute('href');d&&d.close();return [o,h]}""")
        id='APP-%04d'%T[u][0]
        if r=='none':k+=1
        elif r!=[True,'/pay/#'+id]:bad.append((u,r))
    print('잠금',len(S),'누를 것 없음',k,'틀림',bad)
    # 이용권이 있으면 열림
    ok=0;b2=[]
    for u in S[:25]+S[-6:]:
        c2=ctx();id='APP-%04d'%T[u][0];q=c2.new_page();q.goto(U+'/robots.txt');q.evaluate("id=>localStorage.setItem('gpx_pass_v1',JSON.stringify([{o:'GPX-'+id+'-abcdefghij12',k:'pk',until:'2099-01-01',at:Date.now()}]))",id)
        q.goto(U+u);q.wait_for_timeout(700);q.evaluate("()=>{const e=[...document.querySelectorAll('main button,main input')].find(e=>e.offsetHeight);e&&e.click()}");t=q.evaluate("[document.getElementById('gpx-app').textContent,!!document.querySelector('dialog[open][aria-label]')]")
        if '2099-01-01' in t[0] and not t[1]:ok+=1
        else:b2.append((u,t))
        c2.close()
    print('이용권 열림',ok,'틀림',b2)
    c3=ctx();q=c3.new_page()
    for pid,url in(('RLF-H162-P12','/relief/h-162/'),('TEUM-H0005-A','/teum/5/'),('SME-ALL','/sme/s0-paint/'),('UNIV-ALL','/univ/uf-ai-verify/')):
        q.goto(U+'/robots.txt');q.evaluate("id=>localStorage.setItem('gpx_pass_v1',JSON.stringify([{o:'GPX-'+id+'-abcdefghij12',k:'pk',until:'2099-01-01',at:Date.now()}]))",pid);q.goto(U+url);q.wait_for_timeout(600);print(pid,q.inner_text('#gpx-app'))
    x='APP-%04d'%T['/salim/9/'][0];q.goto(U+'/pay/#'+x);q.wait_for_timeout(700);print(q.inner_text('#groups')[:230].replace('\n',' '))
    q.goto(U+'/robots.txt');q.evaluate("id=>localStorage.setItem('gpx_pass_v1',JSON.stringify([{o:'GPX-'+id+'-abcdefghij12',k:'pk',until:'2099-01-01',at:Date.now()}]))",x);q.goto(U+'/pay/pass/?b=/salim/9/');q.wait_for_timeout(400);print(q.inner_text('#L'),q.get_attribute('#L a','href'),q.get_attribute('#bk','href'))
    q=c.new_page();n=0
    for u in random.sample(FR,40):
        q.goto(U+u);q.wait_for_timeout(120);n+=q.query_selector('#gpx-app') is not None
    print('무료 앱에 값 줄',n)
