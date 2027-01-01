#!/usr/bin/env python3
"""홈 200곳의 상품과 돈 받는 앱을, 고르기부터 결제, 받기, 열기까지 끝까지 시험한다 (2026-12-30 대표 지시).
쓰는 법: python3 ops/paycheck/homes.py      결과: ops/paycheck/today/homes.json
 1) 서버: 200곳에 걸린 상품 하나하나를 승인 서버에 보내 값과 드리는 것을 확인
 2) 홈 200곳: 그 홈의 상품 10개를 담아 장바구니에서 결제하고, 완료 화면에서 파일과 이용권을 받고, 견적 상품은 주문 요청을 보냄
 3) 앱: 잠긴 앱에서 사기 단추를 눌러 사고, 완료 화면의 단추로 돌아가 실제로 열리는지 확인
결제사와 접수함은 가짜이고 이 컴퓨터 안에서만 돈다. 돈은 움직이지 않고 메일도 나가지 않는다. 기준을 느슨하게 해서 통과시키지 않는다."""
import collections,datetime,hashlib,json,mimetypes,os,random,re,subprocess,sys,urllib.parse,urllib.request
H=os.path.dirname(os.path.abspath(__file__));R=os.path.dirname(os.path.dirname(H));os.chdir(R);sys.path.insert(0,R+'/ops/top100')
from q100 import loc
rd=lambda p:open(p,encoding='utf8').read();s=rd('pay/gpx-shop.js');PR=json.JSONDecoder().raw_decode(s[s.index('GPXSHOP=')+8:])[0];HM=json.JSONDecoder().raw_decode(s[s.index('GPXHOMES=')+9:])[0]
N=lambda js:json.loads(subprocess.run(['node','-e',"global.window={};require('./pay/products.js');require('./pay/gpx-home.js');require('./pay/gpx-where.js');const P=window.GIPAX_PAY,X=window.GPXHOME;console.log(JSON.stringify(%s))"%js],capture_output=True,text=True,check=True).stdout)
SALE=N("P.groups.flatMap(g=>g.items.map(i=>i.id))");PASS=set(N(json.dumps(list(PR))+".filter(x=>X.item(x))"));WH=dict(zip(sorted(PASS),N(json.dumps(sorted(PASS))+".map(window.GPXWHERE)")))
DL=set(json.loads(re.search(r'new Set\((\[.*?\])\)',rd('pay/worker/dl-list.js'),re.S)[1]));BUN=json.loads(re.search(r'BUNDLE = (\{.*?\});',rd('pay/worker/bundle.js'),re.S)[1])
CARD=set(SALE)|PASS;files=lambda I:{z for x in I for z in BUN.get(x,[x]) if z in DL}
APPS=[x for x in PR if re.match(r'(SME|UNIV)-P\d+$|TEUM-H\d+-P|RLF-H\d+-P',x)]
SDK="window.TossPayments=function(k){return{payment:function(){return{requestPayment:async function(q){window.__req=JSON.parse(JSON.stringify(q))}}}}};window.TossPayments.ANONYMOUS='A';"
ONLY=set(map(int,os.environ.get('ONLY','').split(','))) if os.environ.get('ONLY') else set()
def work(k,n):
    from playwright.sync_api import sync_playwright
    PORT=8920+k;srv=subprocess.Popen(['node','ops/paycheck/server.mjs',str(PORT)],stdout=subprocess.PIPE);srv.stdout.readline();B=collections.defaultdict(list);C=collections.Counter();SENT=[]
    urllib.request.urlopen(urllib.request.Request(f'http://127.0.0.1:{PORT}/__set',data=json.dumps(dict(gate=SALE,**{'pass':True})).encode()))
    def s(o):
        r=o.request;u=r.url
        if u.startswith(('data:','blob:')):return o.fallback()
        if 'js.tosspayments.com' in u:return o.fulfill(body=SDK,content_type='text/javascript')
        if 'script.google.com' in u:SENT.append(json.loads(r.post_data));return o.fulfill(body='{"success":true}',content_type='application/json',headers={'Access-Control-Allow-Origin':'*'})
        if u.startswith('https://pay-mock.gipax.kr/'):
            q=urllib.request.Request(f'http://127.0.0.1:{PORT}/'+u.split('/',3)[3],data=r.post_data_buffer,method=r.method,headers={'content-type':'application/json','Origin':'https://www.gipax.kr'})
            try:a=urllib.request.urlopen(q,timeout=20)
            except urllib.error.HTTPError as e:a=e
            return o.fulfill(status=a.status,body=a.read(),content_type='application/json',headers={'Access-Control-Allow-Origin':'https://www.gipax.kr','Access-Control-Allow-Headers':'Content-Type, Authorization'})
        f=loc(u.split('#')[0].split('?')[0])
        if not f:return o.abort()
        b=open(f,'rb').read()
        if f.endswith('/pay/products.js'):b=re.sub(rb"clientKey: '[^']*'",b"clientKey: 'mock'",b,count=1);b=re.sub(rb"confirmUrl: '[^']*'",b"confirmUrl: 'https://pay-mock.gipax.kr/'",b,count=1)
        if f.endswith('/pay/release.js'):b=('window.GIPAX_OK='+json.dumps(dict(ok=SALE,trial=[],**{'pass':True}))+';').encode()
        if f.endswith('/pay/cart-ok.js'):b=b'window.GIPAX_CART={"ok":true};'
        if f.endswith('/pay/gpx-home.js'):b=b.replace(b'var ON = false',b'var ON = true',1).replace(b'var LAUNCH = true, BANK = true',b'var LAUNCH = false, BANK = false',1)  # 카드 결제 길만 시험한다. 계좌이체와 런칭 무료는 ops/bank/web.py
        o.fulfill(body=b,content_type=(mimetypes.guess_type(f)[0] or 'text/html')+('; charset=utf-8' if f.endswith(('.html','.js','.css','.json','.svg')) else ''),headers={'Access-Control-Allow-Origin':'*'})
    DONE="()=>/완료되었|않|끊|대기|없/.test(document.getElementById('h').textContent)"
    def success(g,q):
        g.goto(f"{q['successUrl']}?paymentKey=pk{q['orderId']}&orderId={q['orderId']}&amount={q['amount']['value']}",wait_until='load');g.wait_for_function(DONE,timeout=9000);g.wait_for_timeout(60)
        return g.evaluate("""()=>{const $=i=>document.getElementById(i);return{h:$('h').textContent,st:$('st').textContent,n:$('dlb').hidden?0:[...document.querySelectorAll('#dlb button')].filter(e=>!e.hidden).length,ps:!$('psb').hidden,pst:$('pst').textContent,go:$('psa').getAttribute('href'),code:$('psc').value,back:([...document.querySelectorAll('a.btn')].find(e=>e.textContent.trim()==='돌아가기')||{}).href,L:JSON.parse(localStorage.getItem('gpx_pass_v1')||'[]')}}""")
    with sync_playwright() as pw:
        br=pw.chromium.launch();x=br.new_context(viewport=dict(width=390,height=844),locale='ko-KR',service_workers='block');x.route('**/*',s);er=[]
        def page():g=x.new_page();g.on('pageerror',lambda e:er.append(str(e)[:120]));return g
        g=page()
        for h in [q for q in range(k+1,201,n) if not ONLY or q in ONLY]:
            T=[z[0] for z in json.load(open(R+'/../baroapp-kr/shared/ten/%d.json'%h))];card=[z for z in T if z in CARD];ask=[z for z in T if z not in CARD];er.clear();SENT.clear();bad=lambda t,w='':B[t].append(f'{h}번 {w}')
            try:
                g.goto('https://www.gipax.kr/pay/fail.html');g.evaluate('localStorage.clear();sessionStorage.clear()');g.goto(f'https://www.gipax.kr/global/cart/?add={",".join(T)}&h={h}',wait_until='load');g.wait_for_timeout(120);C['홈']+=1
                if g.locator('#cl li').count()!=len(T):bad('홈: 고른 상품이 모두 담김',g.locator('#cl li').count())
                tot=lambda:int(re.sub(r'\D','',g.inner_text('#c3')))
                if tot()!=sum(PR[z][2] for z in T):bad('홈: 합계가 맞음',tot())
                g.fill('#on','시험손님');g.fill('#oe','test@example.com')
                if card:
                    if ask:
                        if g.locator('#cs2').is_hidden():bad('홈: 섞였을 때 바로 결제되는 것만 고르는 단추');continue
                        g.click('#cs2')
                    if tot()!=sum(PR[z][2] for z in card) or '결제하기' not in g.inner_text('#cb'):bad('홈: 카드 상품이 결제로 넘어감',g.inner_text('#cw'));continue
                    g.check('#oa');g.click('#cb');g.wait_for_function('window.__req',timeout=5000);q=g.evaluate('window.__req')
                    if q['amount']['value']!=sum(PR[z][2] for z in card):bad('홈: 결제창 금액이 맞음',q['amount'])
                    a=success(g,q);C['결제']+=1;C['카드 상품']+=len(card)
                    if '완료되었습니다' not in a['h']:bad('홈: 결제가 승인됨',a['h']+' '+a['st']);continue
                    if a['n']!=len(files(card)):bad('홈: 산 파일을 모두 받음',f"{a['n']}/{len(files(card))}")
                    P=[z for z in card if z in PASS]
                    if bool(P)!=a['ps'] or sorted(z.get('id','') for z in a['L'] if z.get('until'))!=sorted(P):bad('홈: 산 이용권이 모두 열림',a['pst'])
                    if not SENT or not all(z in SENT[-1]['산 상품'] for z in card):bad('홈: 무엇을 샀는지 접수함에 남음')
                    if not urllib.parse.unquote(a['back'] or '').split('#')[0].rstrip('/')==HM[h-1].split('#')[0].rstrip('/') :bad('홈: 산 뒤 처음 홈으로 돌아가는 단추',a['back'])
                    g.reload();g.wait_for_function(DONE,timeout=9000);g.wait_for_timeout(80);z=g.evaluate("[document.getElementById('dlb').hidden?0:[...document.querySelectorAll('#dlb button')].filter(e=>!e.hidden).length,JSON.parse(localStorage.getItem('gpx_pass_v1')||'[]').filter(x=>x.until).length]")
                    if z!=[len(files(card)),len(P)]:bad('홈: 새로고침해도 산 것이 그대로',z)
                    if ask:g.goto(f'https://www.gipax.kr/global/cart/?h={h}');g.wait_for_timeout(120);g.fill('#on','시험손님');g.fill('#oe','test@example.com')
                if ask:
                    if g.locator('#cl li').count()!=len(ask):bad('홈: 산 뒤 견적 상품만 남음',g.locator('#cl li').count())
                    SENT.clear();g.check('#oa');g.click('#cb');g.wait_for_timeout(250)
                    if not SENT or '접수번호' not in g.inner_text('#cd') or not all(z in SENT[-1]['고른 상품'] for z in ask):bad('홈: 견적 상품 주문 요청이 접수됨')
                    C['견적 상품']+=len(ask)
            except Exception as e:bad('홈: 끝까지 막히지 않음',str(e)[:90])
            if er:bad('홈: 화면 오류 없음',er[0])
        for i in ([] if ONLY else APPS[k::n]):
            er.clear();bad=lambda t,w='':B[t].append(f'{i} {w}');u='https://www.gipax.kr'+WH[i];C['앱']+=1
            OPEN="""i=>{const m=document.querySelector('.mp');if(m)return!m.inert;const X=window.GPXHOME,p=X&&X.item(i);if(!p)return null;const f=X.find(p.r?'r':'',p.h,p.p);return!!(f&&f.until)}"""
            try:
                g.goto('https://www.gipax.kr/pay/fail.html');g.evaluate('localStorage.clear();sessionStorage.clear()');g.goto(u,wait_until='load');g.wait_for_timeout(120)
                if g.evaluate(OPEN,i):bad('앱: 사기 전에는 잠겨 있음')
                b=g.locator(f'a[href*="/pay/#{i}"]').first
                if not b.count():
                    if re.match('SME|UNIV',i):bad('앱: 사기 단추가 있음');continue
                    g.goto('https://www.gipax.kr/pay/#'+i,wait_until='load')
                else:g.goto('https://www.gipax.kr'+b.get_attribute('href').replace('https://www.gipax.kr',''),wait_until='load')
                g.wait_for_timeout(150);b=g.locator(f'button[data-id="{i}"]').first
                if not b.count() or b.is_disabled():bad('앱: 결제 센터에서 살 수 있음',b.count());continue
                b.click();w=int(re.sub(r'\D','',g.inner_text('#dPrice')))
                if w!=PR[i][2]:bad('앱: 값이 맞음',w)
                g.fill('#oName','시험손님');g.fill('#oEmail','test@example.com');g.check('#oAgree');g.evaluate('window.__req=0');g.click('#oPay');g.wait_for_function('window.__req',timeout=5000);a=success(g,g.evaluate('window.__req'))
                if '완료되었습니다' not in a['h'] or not a['ps']:bad('앱: 결제가 승인되고 이용권이 나옴',a['h']+' '+a['st']);continue
                if a['go'].split('#')[0]!=WH[i]:bad('앱: 완료 화면의 단추가 산 앱으로 감',a['go'])
                g.reload();g.wait_for_function(DONE,timeout=9000);g.wait_for_timeout(60);g.goto(u,wait_until='load');g.wait_for_timeout(120)
                if not g.evaluate(OPEN,i):bad('앱: 산 앱이 실제로 열림(새로고침 뒤에도)')
                if APPS.index(i)%25==0:   # 다른 기기: 코드를 넣어 연다
                    y=br.new_context(service_workers='block');y.route('**/*',s);v=y.new_page();v.goto('https://www.gipax.kr/pay/pass/');v.fill('#c',a['code']);v.click('#ad');v.wait_for_timeout(400);v.goto(u);v.wait_for_timeout(150);C['다른 기기']+=1
                    if not v.evaluate(OPEN,i):bad('앱: 다른 기기에서 코드로 열림')
                    y.close()
            except Exception as e:bad('앱: 끝까지 막히지 않음',str(e)[:90])
            if er:bad('앱: 화면 오류 없음',er[0])
        br.close()
    srv.kill();json.dump([B,C],open(f'/tmp/payhomes_{k}.json','w'),ensure_ascii=False)
if __name__=='__main__':
    if '--part' in sys.argv:work(*map(int,sys.argv[-1].split('/')));sys.exit()
    n=min(4,os.cpu_count() or 2);B=collections.defaultdict(list);C=collections.Counter()
    for k in range(n):
        if os.path.exists(f'/tmp/payhomes_{k}.json'):os.remove(f'/tmp/payhomes_{k}.json')
    for p in [subprocess.Popen([sys.executable,os.path.abspath(__file__),'--part',f'{k}/{n}']) for k in range(n)]:p.wait()
    for k in range(n):
        if not os.path.exists(f'/tmp/payhomes_{k}.json'):B['시험이 끝까지 돌았음'].append(f'{k}번 묶음이 멈춤');continue
        b,c=json.load(open(f'/tmp/payhomes_{k}.json'));[B[t].extend(v) for t,v in b.items()];C.update(c)
    at=datetime.datetime.now(datetime.timezone(datetime.timedelta(hours=9))).strftime('%Y-%m-%d %H:%M');ONLY or json.dump(dict(at=at,count=C,bad={t:[len(v)]+v[:6] for t,v in B.items()}),open(H+'/today/homes.json','w'),ensure_ascii=False,indent=1)
    print(at,dict(C));[print(' 틀림',t,len(v),v[:4]) for t,v in B.items()];sys.exit(1 if B else 0)
