#!/usr/bin/env python3
"""계좌이체 주문을 화면에서 끝까지 눌러 본다: python3 ops/bank/web.py [그림폴더]. 서버는 ops/bank/server.txt 를 가짜 구글 환경에서 돌린 mock.mjs. 돈과 메일은 움직이지 않는다."""
import json,mimetypes,os,subprocess,sys,urllib.request
H=os.path.dirname(os.path.abspath(__file__));R=os.path.dirname(os.path.dirname(H));os.chdir(R);sys.path.insert(0,R+'/ops/top100')
from q100 import loc
from playwright.sync_api import sync_playwright
OUT=sys.argv[1] if len(sys.argv)>1 else '';srv=subprocess.Popen(['node',H+'/mock.mjs'],stdout=subprocess.PIPE);srv.stdout.readline();n=bad=0
def ok(t,v,w=''):
    global n,bad;n+=1
    if not v:bad+=1;print('틀림:',t,w)
def s(o):
    r=o.request;u=r.url
    if u.startswith(('data:','blob:')):return o.fallback()
    if 'lite.payapp.kr' in u:return o.fulfill(body='window.PAID={};window.PayApp={setDefault:(k,v)=>PAID[k]=v,setParam:(k,v)=>PAID[k]=v,payrequest(){PAID.open=(PAID.open||0)+1}};',content_type='text/javascript')
    if 'paypal.com/sdk' in u:return o.fulfill(body="window.paypal={Buttons:c=>({render(s){const b=document.createElement('button');b.textContent='PayPal';b.onclick=()=>{c.createOrder({},{order:{create:q=>{window.PPQ=q;return Promise.resolve('X')}}});c.onApprove({},{order:{capture:()=>Promise.resolve({})}})};document.querySelector(s).append(b)}})};",content_type='text/javascript')
    if 'script.google.com' in u:
        return o.fulfill(body=urllib.request.urlopen(urllib.request.Request('http://127.0.0.1:8941/'+('?'+u.split('?')[1] if '?' in u else ''),data=r.post_data_buffer)).read(),content_type='application/json',headers={'Access-Control-Allow-Origin':'*'})
    f=loc(u.split('#')[0])
    if not f:return o.abort()
    o.fulfill(body=open(f,'rb').read(),content_type=(mimetypes.guess_type(f)[0] or 'text/html')+('; charset=utf-8' if f.endswith(('.html','.js','.css','.json','.svg')) else ''),headers={'Access-Control-Allow-Origin':'*'})
ctl=lambda p:urllib.request.urlopen('http://127.0.0.1:8941/'+p).read().decode()
G='https://www.gipax.kr'
with sync_playwright() as pw:
    b=pw.chromium.launch()
    for W,Hh in((1280,900),(390,844)):
        x=b.new_context(viewport=dict(width=W,height=Hh),locale='ko-KR',service_workers='block',accept_downloads=True);x.route('**/*',s);g=x.new_page();er=[];g.on('pageerror',lambda e:er.append(str(e)[:160]))
        shot=lambda k:OUT and g.screenshot(path=f'{OUT}/{k}-{W}.png')
        wide=lambda t:ok(f'{W} {t} 넘치지 않음',g.evaluate('document.documentElement.scrollWidth<=innerWidth+1'),g.evaluate('document.documentElement.scrollWidth'))
        g.goto(G+'/pay/#INSA-KIT');g.wait_for_timeout(1500);g.evaluate('()=>GIPAX_PAY.groups.forEach(x=>window.GPXLADDER&&GPXLADDER.open(x.id,1))');g.wait_for_timeout(600);z=g.evaluate("()=>({n:document.querySelectorAll('#groups .card').length,b:document.querySelectorAll('#groups .gpx-bk').length,r:document.querySelectorAll('#groups .gpx-rt').length,f:document.querySelectorAll('#groups .gpx-fr').length})");ok('결제 센터 카드마다 단추와 저작권',z['n']>100 and z['b']==z['n']==z['r'],z);wide('결제 센터');shot('pay')
        g.goto(G+'/pay/#LAW-LIFE');g.wait_for_timeout(1200);ok('상담 묶음에도 무료 표시',g.locator('.consult .gpx-fr').count()>=1);shot('law')
        g.goto(G+'/pay/bank/#INSA-KIT,LAW-LIFE,KIT-D01');g.wait_for_timeout(500);ok('합계',g.inner_text('#T')=='44,000원',g.inner_text('#T'));shot('order');wide('주문')
        g.click('#b');ok('이름 검사','이름' in g.inner_text('#m'));g.fill('#n','홍길동');g.fill('#e','t%d@example.com'%W);g.click('#b');ok('동의 검사','동의' in g.inner_text('#m'));g.check('#a');g.click('#b');g.wait_for_selector('#d:not([hidden])');t=g.inner_text('#A');ok('계좌 안내',all(k in t for k in('44,000원','농협','국회일보사','홍길동')),t);shot('done');wide('주문 완료')
        u=g.evaluate("document.getElementById('g').getAttribute('href')");no=u.split('#')[1].split('.')[0];g.goto(G+u);g.wait_for_timeout(700);ok('입금 전 안내','기다리고' in g.inner_text('#h'));shot('wait');ow=ctl('owner?'+no);h=x.new_page();h.goto(G+'/pay/owner/#'+ow);h.wait_for_timeout(600);ok('대표 화면은 보기만 하면 처리하지 않음','들어왔나요' in h.inner_text('#h'));OUT and h.screenshot(path=f'{OUT}/owner-{W}.png');h.click('#y');h.wait_for_timeout(600);ok('대표 단추로 처리','처리했습니다' in h.inner_text('#h'));h.close();g.click('#re');g.wait_for_timeout(700);ok('입금 뒤 열림','확인했습니다' in g.inner_text('#h'));ok('내려받기 단추',g.locator('#L button').count()==2,g.locator('#L button').count());shot('get');wide('받기')
        ok('이용권이 담김',g.evaluate("GPXHOME.find('k',1)&&!GPXHOME.find('k',2)"));g.goto(G+'/aikit/account/' if os.path.isdir('aikit/account') else G+'/aikit/');g.wait_for_timeout(600)
        g.goto(G+'/pay/bank/#LAW-LIFE');g.wait_for_timeout(400);ok('무료 화면','무료로 받기' in g.inner_text('#b'));g.fill('#n','김');g.fill('#e','f%d@example.com'%W);g.check('#a');shot('free');g.click('#b');g.wait_for_timeout(1200);ok('무료는 바로 받기 화면','/pay/get/' in g.url and g.locator('#L button').count()==1,g.url)
        ctl('paypal');g.goto(G+'/pay/bank/#INSA-KIT');g.reload();g.wait_for_timeout(500);g.fill('#n','Kim');g.fill('#e','p%d@example.com'%W);g.check('#a');g.click('#b');g.wait_for_selector('#d:not([hidden])');ok('페이팔 안내','PayPal' in g.inner_text('#g'));u=g.evaluate("document.getElementById('g').getAttribute('href')");no=u.split('#')[1].split('.')[0];g.goto(G+u);g.wait_for_selector('#ppx button');ok('달러 값과 단추','USD 8.47' in g.inner_text('#ppt'));shot('paypal');wide('페이팔');g.click('#ppx button');g.wait_for_timeout(300);q=g.evaluate('window.PPQ');ok('페이팔에 넘긴 값',q and q['purchase_units'][0]['custom_id']==no and q['purchase_units'][0]['amount']=={'currency_code':'USD','value':'8.47'},q)
        urllib.request.urlopen(urllib.request.Request('http://127.0.0.1:8941/?pp='+ctl('ppkey'),data=json.dumps({'event_type':'PAYMENT.CAPTURE.COMPLETED','resource':{'id':'3C679366HH908993F','status':'COMPLETED','custom_id':no,'amount':{'currency_code':'USD','value':'8.47'}}}).encode())).read();g.wait_for_timeout(5000);ok('페이팔 결제 뒤 저절로 열림','확인했습니다' in g.inner_text('#h') and g.locator('#L button').count()==1 and g.locator('#ppb').is_hidden(),g.inner_text('#h'));ctl('nopaypal')
        ctl('card');g.goto(G+'/pay/bank/#INSA-KIT');g.reload();g.wait_for_timeout(700);ok('카드 안내','카드로' in g.inner_text('#pw'));g.fill('#n','카드');g.fill('#e','c%d@example.com'%W);g.check('#a');g.click('#b');g.wait_for_selector('#d:not([hidden])');ok('완료 화면의 카드 단추','카드로 결제' in g.inner_text('#g'));shot('carddone');g.click('#g');g.wait_for_timeout(900);ok('카드 단추 보임',g.locator('#cb').is_visible());shot('card');wide('카드');g.click('#cb');g.wait_for_timeout(500);P=g.evaluate('window.PAID');ok('결제창에 넘긴 값',P and P['price']=='11000' and P['userid']=='mockid' and P['open']==1 and P['var1'].startswith('B') and P['feedbackurl'].endswith('/payapp'),P)
        urllib.request.urlopen(urllib.request.Request('http://127.0.0.1:8941/',data=json.dumps(dict(_act='card',userid='mockid',linkkey='kk',linkval='vv',price='11000',pay_state='4',mul_no='9%d'%W,var1=P['var1'])).encode())).read();g.wait_for_timeout(5600);ok('결제 뒤 화면이 저절로 바뀜','결제를 확인' in g.inner_text('#h') and g.locator('#L button').count()==1,g.inner_text('#h'));ok('카드 단추 사라짐',not g.locator('#cb').is_visible());ctl('nocard')
        g.goto(G+'/pay/owner/phone/');g.wait_for_timeout(400);ok('서명 없으면 메일 단추만',g.locator('#mk').is_visible() and not g.locator('#go').is_visible());g.goto(G+'/pay/owner/phone/#'+ctl('phone'));g.reload();g.wait_for_timeout(700);ok('휴대폰 잇기 안내',g.locator('#cu').is_visible());shot('phone');wide('휴대폰 잇기');OUT and g.screenshot(path=f'{OUT}/phonefull-{W}.png',full_page=True)
        g.goto(G+'/global/cart/?add=INSA-KIT,SAFE-RISK');g.wait_for_timeout(1800);ok('장바구니에서 계좌이체','INSA-KIT' in (g.evaluate("(document.querySelector('.gpx-bk')||{}).href||''")),g.evaluate("(document.querySelector('.gpx-bk')||{}).href"));shot('cart');wide('장바구니')
        for k,p in(('coin','/coin/'),('in','/in/'),('app','/in/car/'),('univ','/univ/up-star/'),('sme','/sme/price/'),('total','/total/'),('teum','/teum/27/'),('relief','/relief/h-17/'),('insa','/insa/'),('home','/'),('200','/200/')):
            g.goto(G+p);g.wait_for_timeout(2200);z=g.evaluate("()=>[document.querySelectorAll('.gpx-fr').length+(document.querySelector('#gpx-app strong')?1:0),!!document.getElementById('gpx-rt')]");print(W,k,z);wide(k)
            e=g.locator('.gpx-fr,#gpx-app').first
            if e.count():
                try:e.scroll_into_view_if_needed(timeout=2000)
                except Exception:pass
            g.wait_for_timeout(200);shot(k)
        # 영문: 상품 이름과 예금주, 은행 이름, 말 바꾸기 단추 말고 한글이 남으면 틀림
        left=lambda:g.evaluate("()=>{const w=document.createTreeWalker(document.body,4),a=[];while(w.nextNode()){const n=w.currentNode,p=n.parentElement;if(/[가-힣]/.test(n.nodeValue)&&p.checkVisibility()&&!p.matches('script,style,#lg,.it li>b')&&!/Assembly Daily News|NongHyup/.test(n.nodeValue))a.push(n.nodeValue.trim())}return a}")
        g.goto(G+'/pay/bank/?lang=en#INSA-KIT');g.wait_for_timeout(900);ok('영문 주문',g.inner_text('h1')=='Place your order' and not left(),left());ok('해외 결제 전 안내','not open yet' in g.inner_text('#enn'));shot('en-order');wide('영문 주문');g.click('#b');ok('영문 검사 글','your name' in g.inner_text('#m'))
        ctl('paypal');g.reload();g.wait_for_timeout(900);ok('열린 뒤 안내 없음','not open yet' not in g.inner_text('#enn'));g.fill('#n','Ann');g.fill('#e','en%d@example.com'%W);g.check('#a');g.click('#b');g.wait_for_selector('#d:not([hidden])');g.wait_for_timeout(200);ok('영문 주문 완료',not left() and 'PayPal' in g.inner_text('#g'),left());shot('en-done');wide('영문 완료');g.click('#g');g.wait_for_selector('#ppx button');g.wait_for_timeout(200);ok('영문 결제',not left() and 'USD 8.47' in g.inner_text('#ppt'),left());shot('en-pay');wide('영문 결제')
        u2=g.url.split('#')[1];no=u2.split('.')[0];g.click('#ppx button');urllib.request.urlopen(urllib.request.Request('http://127.0.0.1:8941/?pp='+ctl('ppkey'),data=json.dumps({'event_type':'PAYMENT.CAPTURE.COMPLETED','resource':{'id':'5EN%d79366HH9089'%W,'status':'COMPLETED','custom_id':no,'amount':{'currency_code':'USD','value':'8.47'}}}).encode())).read();g.wait_for_timeout(5000);ok('영문 받기','Payment confirmed' in g.inner_text('#h') and not left(),left());shot('en-get');g.goto(G+'/global/cart/?l=en&c=us&add=INSA-KIT');g.wait_for_timeout(2500);ok('영문 장바구니에서 페이팔로',g.locator('#ppgo').is_visible() and g.evaluate("document.getElementById('ppgo').getAttribute('href')")=='/pay/bank/?lang=en#INSA-KIT');shot('en-cart');wide('영문 장바구니');g.goto(G+'/global/cart/?l=en&c=us&add=GC-07');g.wait_for_timeout(2500);ok('견적 상품이 섞이면 감춤',g.locator('#ppgo').count()==1 and not g.locator('#ppgo').is_visible());ctl('nopaypal');g.goto(G+'/global/cart/?l=en&c=us');g.wait_for_timeout(2000);ok('페이팔이 꺼지면 없음',g.locator('#ppgo').count()==0);g.goto(G+'/pay/get/?lang=en#'+u2);g.wait_for_timeout(900);g.click('#lg');g.wait_for_timeout(900);ok('한국어로 돌아감','확인했습니다' in g.inner_text('#h'),g.inner_text('#h'))
        ok('화면 오류 없음',not er,er[:4]);x.close()
srv.kill();print(f'화면 시험 {n}가지, 틀림 {bad}');sys.exit(bad>0)
