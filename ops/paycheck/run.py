#!/usr/bin/env python3
"""결제 시스템 100: 모든 상품을 진짜 화면에서 눌러 사고, 승인하고, 파일을 받는 데까지 시험한다 (2026-12-30 대표 지시: 하루 세 번).
쓰는 법: python3 ops/paycheck/run.py [--live] [--pick 20]   결과: ops/paycheck/today/result.json, result.md
 1) 상품마다: 결제 센터 화면에서 구매 단추를 누르고 이름, 메일, 동의를 넣어 결제창에 넘기는 값(금액, 주문번호, 이름, 돌아올 주소)을 잡아 가격표와 맞춘 뒤, 결제 완료 화면에서 승인과 파일 단추까지 본다.
 2) 사고 상황: 카드 거절, 새로고침, 두 번 누르기, 값 바꾸기, 입금 전, 취소, 끊김.
 3) --live: 실제 주소의 화면과 토스페이먼츠 결제창(시험 열쇠)이 상품 이름과 금액 그대로 열리는지. 결제창 안의 단추는 누르지 않는다.
가짜 결제사와 승인 서버 코드는 이 컴퓨터 안에서만 돈다. 돈은 움직이지 않는다. 기준을 느슨하게 해서 통과시키지 않는다."""
import collections,datetime,json,mimetypes,os,re,subprocess,sys,time,urllib.request
H=os.path.dirname(os.path.abspath(__file__));R=os.path.dirname(os.path.dirname(H));os.chdir(R);sys.path.insert(0,R+'/ops/top100')
from q100 import loc
from playwright.sync_api import sync_playwright
LIVE='--live' in sys.argv;PICK=int(sys.argv[sys.argv.index('--pick')+1]) if '--pick' in sys.argv else 24;PORT=8911
KST=datetime.timezone(datetime.timedelta(hours=9));now=lambda:datetime.datetime.now(KST);rd=lambda p:open(p,encoding='utf8').read()
CK=[];g_=['']
def G(n):g_[0]=n
def c(n,ok,why='',wait=False):CK.append(dict(n=len(CK)+1,g=g_[0],name=n,ok=None if wait else bool(ok),why='' if ok and not wait else str(why)[:300]))
D=json.loads(subprocess.run(['node','-e',"global.window={};global.self=global.window;require('./pay/products.js');require('./pay/gpx-home.js');const P=window.GIPAX_PAY;console.log(JSON.stringify({key:P.clientKey,test:P.testKey,url:P.confirmUrl,online:P.online,after:P.afterOpen,seller:P.seller,l:P.groups.flatMap(g=>g.items.map(i=>({id:i.id,name:i.name,price:i.price,desc:i.desc||'',g:g.id,deliver:g.deliver||''})))}))"],capture_output=True,text=True,check=True).stdout)
W=rd('pay/worker/confirm.js');PR={a:int(b) for a,b in re.findall(r"'([A-Z0-9-]+)':\s*(\d+)",W[W.index('PRICES = {'):W.index('\n};')])}
DL=set(json.loads(re.search(r'new Set\((\[.*?\])\)',rd('pay/worker/dl-list.js'),re.S)[1]));BUN=json.loads(re.search(r'BUNDLE = (\{.*?\});',rd('pay/worker/bundle.js'),re.S)[1]);MADE=json.load(open('ops/made/made.json',encoding='utf8'));MF=json.load(open('pay/dl/manifest.json'))['items']
P=D['l'];IDS=[x['id'] for x in P];ON=set(D['online'])|set(D['after'] or [])
def api(j):return json.load(urllib.request.urlopen(urllib.request.Request(f'http://127.0.0.1:{PORT}/__set',data=json.dumps(j).encode()),timeout=10))
SDK="window.TossPayments=Object.assign(function(k){return{payment:function(o){return{requestPayment:async function(q){window.__req=(window.__req||[]).concat([JSON.parse(JSON.stringify(q))]);window.__key=k;if(window.__stop)throw Object.assign(new Error('취소되었습니다.'),{code:'USER_CANCEL'})}}}}},{ANONYMOUS:'ANONYMOUS'});"
def ctx(b,w=390,h=844,open_=True):
    x=b.new_context(viewport=dict(width=w,height=h),service_workers='block',locale='ko-KR',accept_downloads=True)
    def s(o):
        r=o.request;u=r.url
        if u.startswith(('data:','blob:')):return o.fallback()
        if 'js.tosspayments.com' in u:return o.fulfill(body=SDK,content_type='text/javascript')
        if u.startswith('https://pay-mock.gipax.kr/'):
            q=urllib.request.Request(f'http://127.0.0.1:{PORT}/'+u.split('/',3)[3],data=r.post_data_buffer,method=r.method,headers={k:v for k,v in r.headers.items() if k in('content-type','authorization')}|{'Origin':'https://www.gipax.kr'})
            try:a=urllib.request.urlopen(q,timeout=30)
            except urllib.error.HTTPError as e:a=e
            return o.fulfill(status=a.status if hasattr(a,'status') else a.code,body=a.read(),headers={'Access-Control-Allow-Origin':'*','Access-Control-Allow-Headers':'*','Content-Type':'application/json'})
        f=loc(u)
        if not f:return o.abort() if f is None else o.fulfill(status=404,body='')
        B=open(f,'rb').read()
        if open_ and f.endswith('/pay/products.js'):B=re.sub(rb"clientKey: '[^']*'",b"clientKey: 'test_ck_paycheck'",B,count=1);B=re.sub(rb"confirmUrl: '[^']*'",b"confirmUrl: 'https://pay-mock.gipax.kr/'",B,count=1)
        if open_ and f.endswith('/pay/release.js'):B=('window.GIPAX_OK='+json.dumps(dict(ok=IDS,trial=[]))+';').encode()
        o.fulfill(body=B,content_type=(mimetypes.guess_type(f)[0] or 'text/html')+('; charset=utf-8' if f.endswith(('.html','.js','.css','.json','.svg')) else ''),headers={'Access-Control-Allow-Origin':'*'})
    x.route('**/*',s);return x
BUY="""(id)=>{const b=document.querySelector('button[data-id="'+id+'"]');if(!b)return {no:'단추 없음'};if(b.disabled)return {no:'단추 잠김: '+b.textContent};b.click();const $=i=>document.getElementById(i),o={name:$('dName').textContent,won:$('dPrice').textContent};$('cpSel').value='';$('cpSel').onchange&&$('cpSel').onchange();$('oName').value='시험손님';$('oEmail').value='test@example.com';$('oAgree').checked=true;window.__req=[];$('oPay').click();return new Promise(r=>setTimeout(()=>{o.req=window.__req;o.err=$('oErr').textContent;o.ss=sessionStorage.getItem('gpx_order');$('dlg').close();r(o)},0))}"""
def go():
    G('상품과 값')
    dup=[k for k,v in collections.Counter(IDS).items() if v>1];c('상품 코드가 겹치지 않음',not dup,dup);z=[x['id'] for x in P if not x['name'].strip()];c('상품 이름이 비어 있지 않음',not z,z)
    z=[x['id'] for x in P if type(x['price']) is not int or x['price']<100];c('값이 모두 100원 이상 정수',not z,z)
    from_home=json.loads(subprocess.run(['node','-e',"global.window={};require('./pay/gpx-home.js');const H=window.GPXHOME||globalThis.GPXHOME;console.log(JSON.stringify(%s.map(i=>H.price(i)||0)))"%json.dumps(IDS)],capture_output=True,text=True).stdout);SP={i:PR.get(i) or h for i,h in zip(IDS,from_home)}
    z=[f"{x['id']} {x['price']}/{SP[x['id']]}" for x in P if SP[x['id']] and x['price']!=SP[x['id']]];c('화면 값과 승인 서버 값이 같음',not z,z[:4]);z=[x['id'] for x in P if not SP[x['id']]];c('승인 서버가 모르는 상품이 없음',not z,z[:6]);z=sorted(set(PR)-set(IDS));c('승인 서버에만 있는 옛 상품이 없음',not [i for i in z if not i.startswith(('LIB-',))],z[:6])
    z=[x['id'] for x in P if len(x['name'])>100];c('결제창 상품 이름 100자 이하',not z,z);z=[x['id'] for x in P if len(x['id'])>39 or not re.fullmatch('[A-Z0-9-]+',x['id'])];c('주문번호가 64자를 넘지 않는 코드',not z,z)
    z=[x['id'] for x in P if not x['desc'].strip()];c('받는 것이 모두 적혀 있음',not z,z[:5]);z=[x['id'] for x in P if x['id'] in DL and MF[x['id']]['name']!=x['name']];c('파일 이름과 상품 이름이 같음',not z,z[:5])
    free=[i for i in IDS if i not in DL and i not in BUN and i not in MADE and not i.startswith('TEUM-')];c('모든 상품에 받는 길이 있음(파일, 묶음, 이용권, 주문 제작)',not free,free[:8]);z=[f'{k}:{x}' for k,v in BUN.items() for x in v if x not in DL and x not in MADE];c('묶음 안 상품마다 파일이나 만드는 차례가 있음',not z,z[:5])
    z=[k for k in DL if not os.path.isfile(f'pay/dl/{k}.gpk') or os.path.getsize(f'pay/dl/{k}.gpk')!=MF[k]['bytes']];c('내려받는 파일이 모두 있고 크기가 맞음',not z,z[:5])
    api(dict(gate=IDS,mode='ok'))
    with sync_playwright() as pw:
        b=pw.chromium.launch();x=ctx(b);g=x.new_page();er=[];g.on('pageerror',lambda e:er.append(str(e)[:120]));g.goto('https://www.gipax.kr/pay/',wait_until='load');g.wait_for_timeout(600);g.evaluate('()=>GIPAX_PAY.groups.forEach(x=>window.GPXLADDER&&GPXLADDER.open(x.id,1))')
        vis=[i['id'] for i in P if i['g'] in ON]
        G('결제 센터에서 상품마다 누르기');n=g.evaluate("document.querySelectorAll('button[data-id]').length");c('파는 상품이 모두 보임',n==len(vis),f'{n}/{len(vis)}')
        Q={};B=collections.defaultdict(list);seen=set()
        for i in P:
            if i['g'] not in ON:continue
            k=i['id'];a=g.evaluate(BUY,k)
            if a.get('no'):B['단추'].append(k+' '+a['no']);continue
            if a['name']!=i['name']:B['이름'].append(k)
            if a['won']!=f"{i['price']:,}원":B['보이는 값'].append(f"{k} {a['won']}")
            if a['err']:B['안내 글'].append(k+' '+a['err'])
            if len(a['req'])!=1:B['한 번만'].append(f"{k} {len(a['req'])}번");continue
            q=a['req'][0];Q[k]=(q,a['ss'])
            if q['amount']!=dict(currency='KRW',value=i['price']):B['넘기는 값'].append(f"{k} {q['amount']}")
            if not re.fullmatch(r'GPX-'+re.escape(k)+r'-[a-z0-9]{10,}',q['orderId']) or not 6<=len(q['orderId'])<=64:B['주문번호'].append(k)
            if q['orderId'] in seen:B['주문번호 겹침'].append(k)
            seen.add(q['orderId'])
            if q['orderName']!=i['name']:B['결제창 이름'].append(k)
            if q['successUrl']!='https://www.gipax.kr/pay/success.html' or q['failUrl']!='https://www.gipax.kr/pay/fail.html':B['돌아올 주소'].append(k)
            if q.get('customerEmail')!='test@example.com' or q.get('customerName')!='시험손님':B['손님 정보'].append(k)
            o=json.loads(a['ss'] or '{}')
            if o.get('orderId')!=q['orderId'] or o.get('price')!=i['price']:B['주문 기억'].append(k)
        for t,n in(('단추','구매 단추가 눌림'),('이름','누른 상품 이름이 나옴'),('보이는 값','보이는 값이 상품 값과 같음'),('안내 글','오류 글이 나오지 않음'),('한 번만','결제창을 한 번만 부름'),('넘기는 값','결제창에 넘기는 금액이 맞음'),('주문번호','주문번호 모양이 맞음'),('주문번호 겹침','주문번호가 겹치지 않음'),('결제창 이름','결제창 상품 이름이 맞음'),('돌아올 주소','돌아올 주소가 맞음'),('손님 정보','영수증 메일과 이름이 넘어감'),('주문 기억','완료 화면이 쓸 주문이 저장됨')):c(n,not B[t],f'{len(B[t])}개 {B[t][:3]}')
        c('결제 센터에 오류 없음',not er,er[:2])
        # 승인과 받기
        G('결제 완료 화면에서 상품마다 받기');B=collections.defaultdict(list);er.clear();dlu=set();t0=time.time()
        J="""()=>{const $=i=>document.getElementById(i);return{h:$('h').textContent,cls:$('st').className,pn:$('pn').textContent,pa:$('pa').textContent,n:$('dlb').hidden?0:[...document.querySelectorAll('#dlb button')].filter(e=>!e.hidden).length,box:!$('dlb').hidden,dv:$('dv').textContent,mine:JSON.parse(localStorage.getItem('gpx_dl_v1')||localStorage.getItem('gpx-dl')||'null'),t:document.body.innerText}}"""
        for k,(q,ss) in Q.items():
            i=next(v for v in P if v['id']==k);g.evaluate("s=>{localStorage.clear();sessionStorage.setItem('gpx_order',s)}",ss)
            g.goto(f"https://www.gipax.kr/pay/success.html?paymentKey=pk_{q['orderId']}&orderId={q['orderId']}&amount={i['price']}",wait_until='domcontentloaded')
            try:g.wait_for_function("()=>/완료|않|끊|대기|없/.test(document.getElementById('h').textContent)&&!/확인하는/.test(document.getElementById('h').textContent)",timeout=9000)
            except Exception:B['승인'].append(k+' 화면이 멈춤');continue
            a=g.evaluate(J)
            if '완료되었습니다' not in a['h']:B['승인'].append(f"{k} {a['h']}");continue
            if a['pn']!=i['name']:B['이름'].append(k)
            if a['pa']!=f"{i['price']:,}원":B['값'].append(k)
            want=[k] if k in DL else [z for z in dict.fromkeys(BUN.get(k,[])) if z in DL]
            if a['n']!=len(want) or a['box']!=bool(want):B['파일'].append(f"{k} 단추 {a['n']}/{len(want)}")
            if not want and k in MADE and not re.search('메일|연락|보내',a['dv']):B['안내'].append(k)
            if re.search(r'undefined|NaN|\[object',a['t']):B['글자'].append(k)
        for t,n in(('승인','상품마다 결제 승인이 끝남'),('이름','완료 화면에 산 상품 이름이 나옴'),('값','완료 화면에 낸 돈이 맞음'),('파일','내려받기 단추 수가 산 것과 같음'),('안내','주문 제작 상품은 받는 방법이 나옴'),('글자','이상한 글자가 없음')):c(n,not B[t],f'{len(B[t])}개 {B[t][:4]}')
        c('완료 화면에 오류 없음',not er,er[:2]);c('승인된 주문 수가 누른 수와 같음',api({})['n']==len(Q),f"{api({})['n']}/{len(Q)}");c('완료 화면이 평균 2초 안에 열림',(time.time()-t0)/max(1,len(Q))<2,'%.1f초'%((time.time()-t0)/max(1,len(Q))))
        # 사고 상황
        G('사고가 났을 때');er.clear();f0=next(k for k in Q if k in DL);b0=next((k for k in Q if k in BUN),None);m0=next((k for k in Q if k in MADE),None)
        def suc(o,k,amt=None,keep=True,key=None):
            i=next(v for v in P if v['id']==k);g.goto('https://www.gipax.kr/pay/fail.html');g.evaluate("([o,n,p,k])=>{sessionStorage.clear();o&&sessionStorage.setItem('gpx_order',JSON.stringify({orderId:o,name:n,price:p,full:p,id:k}))}",[o if keep else '',i['name'],amt or i['price'],k])
            g.goto(f"https://www.gipax.kr/pay/success.html?paymentKey={key or 'pk_'+o}&orderId={o}&amount={amt or i['price']}",wait_until='load');g.wait_for_timeout(700);return g.evaluate(J)
        O=lambda k,n:f'GPX-{k}-zzpaytest{n:04d}'
        a=suc(O(f0,1),f0);g.reload();g.wait_for_timeout(900);a2=g.evaluate(J);c('새로고침해도 파일을 다시 받음','완료' in a2['h'] and a2['n']==1,a2['h']);c('새로고침해도 다시 청구되지 않는다고 알림','다시 청구되지 않았습니다' in a2['t'],a2['t'][:80]);c('새로고침해도 상품 이름이 남음',a2['pn'] not in('','-'),a2['pn'])
        a=suc(O(f0,2),f0,keep=False);c('다른 창으로 돌아와도 승인과 이름이 나옴','완료' in a['h'] and a['pn'] not in('','-'),(a['h'],a['pn']))
        if b0:suc(O(b0,3),b0);g.reload();g.wait_for_timeout(900);a=g.evaluate(J);w=len({z for z in BUN[b0] if z in DL});c('묶음도 새로고침 뒤 파일을 모두 받음',a['n']==w,f"{a['n']}/{w}")
        a=suc(O(f0,4),f0,amt=100);c('주소의 금액을 바꾸면 승인하지 않음','완료되었습니다' not in a['h'] or '않' in a['h'],a['h']);api(dict(mode='reject'));a=suc(O(f0,5),f0);c('카드가 거절되면 까닭을 알림','한도초과' in a['t'] and '빠져나가지 않' in a['t'],a['t'][:90]);c('거절되면 파일을 주지 않음',a['n']==0 or not a['box'])
        api(dict(mode='down'));a=suc(O(f0,6),f0);c('결제사와 끊겨도 돈 이야기를 지어내지 않음','다시 결제하지 마시고' in a['t'] and '빠져나가지 않았습니다' not in a['t'],a['t'][:120])
        api(dict(mode='va'));o=O(f0,7);a=suc(o,f0);c('가상계좌는 입금 전이라고 알림','입금' in a['t'] and not a['box'],a['t'][:80]);g.goto('https://www.gipax.kr/pay/');g.wait_for_timeout(500);c('결제 센터에 입금 확인 단추가 생김',g.evaluate("!!document.querySelector('[data-wt]')"));api(dict(mode='ok'))
        al=[];g.once('dialog',lambda d:(al.append(d.message),d.dismiss()));g.evaluate("document.querySelector('[data-wt]')?.click()");g.wait_for_timeout(500);c('입금 전에는 파일을 주지 않음',al and '입금' in al[0],al);api(dict(paid=o));g.evaluate("document.querySelector('[data-wt]')?.click()");g.wait_for_timeout(900);c('입금이 끝나면 파일을 줌',g.evaluate("!document.querySelector('[data-wt]')||!!JSON.stringify(localStorage).includes('"+f0+"')"))
        if b0:
            api(dict(mode='va'));o=O(b0,8);suc(o,b0);api(dict(mode='ok',paid=o));g.goto('https://www.gipax.kr/pay/');g.wait_for_timeout(400);g.evaluate("document.querySelector('[data-wt]')?.click()");g.wait_for_timeout(1500);z=g.evaluate("document.querySelectorAll('#mineL [data-dl]').length");c('묶음은 입금 뒤 안에 든 파일을 모두 줌',z>=len({q for q in BUN[b0] if q in DL}),z)
        o=O(f0,9);suc(o,f0);api(dict(cancel=o));z=g.evaluate("""async o=>{const r=await fetch('https://pay-mock.gipax.kr/dl',{method:'POST',headers:{'Content-Type':'application/json'},body:JSON.stringify({paymentKey:'pk_'+o[0],orderId:o[0],amount:o[1]})});return r.status}""",[o,next(v['price'] for v in P if v['id']==f0)]);c('취소한 결제는 파일을 다시 주지 않음',z==409,z)
        api(dict(gate=[k for k in IDS if k!=f0]));a=suc(O(f0,10),f0);c('OK 사인이 없는 상품은 서버가 막음','완료되었습니다' not in a['h'] and '시작하지 않은' in a['t'],a['h']);api(dict(gate=IDS))
        g.goto('https://www.gipax.kr/pay/success.html');g.wait_for_timeout(300);c('주문 없이 열면 안내가 나옴','없습니다' in g.evaluate(J)['h']);g.goto('https://www.gipax.kr/pay/fail.html?code=PAY_PROCESS_CANCELED&message='+urllib.request.quote('사용자가 결제를 취소했습니다')+'&orderId=x');z=g.inner_text('body');c('취소하면 까닭과 다시 하기 단추가 나옴','취소' in z and '다시 시도' in z);g.goto('https://www.gipax.kr/pay/fail.html?message=%3Cimg%20src%3Dx%20onerror%3D1%3E');c('실패 글로 화면을 바꿔치기할 수 없음',g.evaluate("!document.querySelector('#m img')"))
        c('사고 시험 동안 화면 오류 없음',not er,er[:2])
        # 입력과 단추
        G('주문 창');g.goto('https://www.gipax.kr/pay/');g.wait_for_timeout(500);g.evaluate('()=>GIPAX_PAY.groups.forEach(x=>window.GPXLADDER&&GPXLADDER.open(x.id,1))');er.clear();op=lambda k=f0:g.evaluate("k=>document.querySelector('button[data-id=\"'+k+'\"]').click()",k);T=lambda:g.inner_text('#oErr');op()
        g.fill('#oName','');g.click('#oPay');c('이름이 없으면 알려 줌','이름' in T(),T());g.fill('#oName','시험');g.fill('#oEmail','abc');g.click('#oPay');c('메일이 틀리면 알려 줌','이메일' in T(),T());g.fill('#oEmail','test@example.com');g.click('#oPay');c('동의하지 않으면 알려 줌','동의' in T(),T());c('여기까지 결제창을 부르지 않음',not g.evaluate("(window.__req||[]).length"))
        g.evaluate("window.__stop=1");g.check('#oAgree');g.click('#oPay');g.wait_for_timeout(100);c('결제창을 닫으면 까닭이 나옴','취소' in T(),T());g.evaluate("window.__stop=0;window.__req=[]")
        g.evaluate("document.getElementById('oPay').click();document.getElementById('oPay').click()");g.wait_for_timeout(100);z=g.evaluate('window.__req.length');c('두 번 눌러도 결제창을 한 번만 부름',z==1,z)
        for m,n in(('TRANSFER','계좌이체'),('VIRTUAL_ACCOUNT','가상계좌')):
            g.evaluate("m=>{const e=document.querySelector('input[value='+m+']');e.checked=true}",m);g.evaluate("window.__req=[]");g.click('#oPay');g.wait_for_timeout(80);z=g.evaluate("window.__req[0]");c(n+'로 부르고 현금영수증이 붙음',z and z['method']==m and 'cashReceipt' in json.dumps(z),z)
        g.click('#oCancel');lo=next((k for k in Q if next(v['price'] for v in P if v['id']==k)<10000),None)
        if lo:op(lo);c('1만 원 아래에는 가상계좌가 보이지 않음',g.evaluate("document.querySelector('input[value=VIRTUAL_ACCOUNT]').closest('label').hidden"));g.click('#oCancel')
        op();z=g.evaluate("(()=>{const r=document.getElementById('dlg').getBoundingClientRect(),b=document.getElementById('oPay').getBoundingClientRect();return [r.left>=0,r.right<=innerWidth,b.height>=44]})()");c('휴대폰에서 주문 창이 넘치지 않음',all(z[:2]),z);c('결제 단추가 손가락 크기',z[2]);c('주문 창에 환불 규정 동의가 있음','환불' in g.inner_text('#dlg'));c('카드번호를 우리 화면에서 묻지 않음',g.evaluate("![...document.querySelectorAll('#dlg input')].some(e=>/카드번호|cvc|주민/i.test(e.placeholder+e.name+e.id))"));c('주문 창에 오류 없음',not er,er[:2]);x.close()
        # 결제가 열리기 전 화면
        G('심사 동안의 화면');x=ctx(b,1280,900,False);g=x.new_page();er=[];g.on('pageerror',lambda e:er.append(str(e)[:120]));g.goto('https://www.gipax.kr/pay/');g.wait_for_timeout(500);c('승인 서버가 없으면 팔지 않음',D['url'] or (g.evaluate('()=>GIPAX_PAY.groups.forEach(x=>window.GPXLADDER&&GPXLADDER.open(x.id,1))'),g.evaluate("[...document.querySelectorAll('button[data-id]')].every(e=>e.disabled)"))[1]);g.goto('https://www.gipax.kr/pay/shop/');g.wait_for_timeout(700)
        c('지팍스 스토어가 열림',len(g.inner_text('body'))>400);c('시험 결제라고 알림',not D['test'] or bool(D['key']) or g.evaluate("!document.getElementById('testnote').hidden"));z=g.evaluate("document.body.innerText.includes('868-15-02223')&&document.body.innerText.includes('조찬우')");c('스토어에 판매자 정보가 있음',z);c('스토어에 오류 없음',not er,er[:2]);x.close()
        x=ctx(b,390,844);g=x.new_page();g.goto('https://www.gipax.kr/pay/shop/');g.wait_for_timeout(600);c('휴대폰에서 스토어가 넘치지 않음',g.evaluate("document.documentElement.scrollWidth<=innerWidth+1"));g.goto('https://www.gipax.kr/pay/');g.wait_for_timeout(600);c('휴대폰에서 결제 센터가 넘치지 않음',g.evaluate("document.documentElement.scrollWidth<=innerWidth+1"));x.close()
        G('안내와 약속');z=rd('pay/index.html');c('환불 규정과 약관이 결제 화면에 있음','id="refund"' in z and 'id="terms"' in z);c('실패 화면에 고객센터가 있음','02-783-3114' in rd('pay/fail.html'));rl=json.load(open('pay/release.json'));c('승인 서버 없이 판매 사인을 하지 않음',bool(D['url']) or not rl['ok'],len(rl['ok']))
        for f,n in(('cart100','24개국 장바구니 검증 100이 통과'),('home200','국내 홈 200 상품과 장바구니 검증 100이 통과')):z=json.load(open(f'ops/{f}/today/result.json'));old=(now().replace(tzinfo=None)-datetime.datetime.strptime(z['at'],'%Y-%m-%d %H:%M')).total_seconds()/3600;c(n,not z['fail'] and old<36,f"틀림 {str(z['fail'])[:160]}, {old:.0f}시간 전")
        G('안전');pub=''.join(rd(f) for f in('pay/products.js','pay/index.html','pay/shop/index.html','pay/success.html','pay/fail.html','pay/worker/confirm.js','pay/gpx-dl.js','global/cart.js'))
        c('비밀 열쇠가 공개 파일에 없음',not re.search(r'(?:test|live)_g?sk_[A-Za-z0-9]{8,}',pub));c('시험 열쇠와 진짜 열쇠가 섞이지 않음',not(D['key'] and D['test']) and not str(D['key']).startswith('test_'),'clientKey 와 testKey');c('승인은 서버 값으로 다시 맞춤','결제 금액이 상품 가격과 다릅니다' in W);c('허락한 주소에서만 승인 서버를 부름','허용되지 않은 출처' in W)
        c('결제창 프로그램을 토스 주소에서만 받음',all('js.tosspayments.com/v2/standard' in rd(f) for f in('pay/index.html','pay/shop/index.html')));c('승인 서버 주소는 https',not D['url'] or D['url'].startswith('https://'))
        for f,n in(('ops/release100/server_test.mjs','승인 서버 시험을 모두 통과'),('ops/release100/coupon_test.mjs','할인 쿠폰 시험을 모두 통과')):
            z=json.loads(subprocess.run(['node',f],capture_output=True,text=True,timeout=300).stdout.strip().split('\n')[-1]);c(n,(z.get('good') and not z.get('miss') and all(z['ct'].values())) if 'ct' in z else z.get('ok') and not z.get('bad'),json.dumps(z,ensure_ascii=False)[:200])
        G('실제 주소와 토스 결제창')
        if LIVE:live(b,Q)
        else:
            for n in LN:c(n,False,'--live 로 돌릴 때만 봄',True)
        b.close()
    G('사람이 마칠 일');c('승인 서버가 연결됨',D['url'],'토스 심사가 끝나면 대표님이 열쇠를 서버에 넣습니다',not D['url']);pt=json.load(open('ops/release100/paytest.json')) if os.path.isfile('ops/release100/paytest.json') else {};c('진짜 카드로 사고 취소하는 시험',pt.get('ok'),'승인 서버를 켠 뒤 대표님이 한 번 합니다',not pt.get('ok'))
LN=['결제 센터가 실제로 열림','스토어가 실제로 열림','완료 화면이 실제로 열림','실제 상품표가 저장소와 같음','토스 결제창 프로그램이 받아짐','토스 결제창이 상품마다 열림','토스 결제창 금액이 상품 값과 같음','시험 결제창이라고 적혀 있음']
def live(b,Q):
    def get(u):
        for _ in range(3):
            try:
                with urllib.request.urlopen(urllib.request.Request(u+'?t=%d'%time.time(),headers={'User-Agent':'gip-paycheck'}),timeout=30) as r:return r.status,r.read()
            except Exception as e:er=e;time.sleep(3)
        return 0,str(er).encode()
    for n,u in zip(LN[:3],('pay/','pay/shop/','pay/success.html')):s,t=get('https://www.gipax.kr/'+u);c(n,s==200 and len(t)>2000,s)
    s,t=get('https://www.gipax.kr/pay/products.js');c(LN[3],t==open('pay/products.js','rb').read(),'배포가 끝나지 않았거나 다름')
    key=D['key'] or D['test'];s,t=get('https://js.tosspayments.com/v2/standard');c(LN[4],s==200 and len(t)>5000,s)
    if not key:
        for n in LN[5:]:c(n,False,'열쇠가 없음',True)
        return
    # 하루 세 번, 돌아가며 모든 상품의 결제창을 진짜로 띄운다. 창 안의 단추는 누르지 않는다
    L=[x for x in P if x['id'] in Q];d=now();k=((d.timetuple().tm_yday*3+d.hour//8)*PICK)%len(L);S=(L+L)[k:k+PICK];A=[];M=[];TX=0;x=b.new_context(viewport=dict(width=1280,height=900),locale='ko-KR')
    for i in S:
        g=x.new_page()
        try:
            g.goto('https://www.gipax.kr/pay/fail.html',timeout=30000);g.add_script_tag(url='https://js.tosspayments.com/v2/standard');g.wait_for_function('window.TossPayments',timeout=15000)
            g.evaluate("""([k,n,v,o])=>{TossPayments(k).payment({customerKey:TossPayments.ANONYMOUS}).requestPayment({method:'CARD',amount:{currency:'KRW',value:v},orderId:o,orderName:n,successUrl:location.origin+'/pay/success.html',failUrl:location.origin+'/pay/fail.html',card:{useEscrow:false,flowMode:'DEFAULT',useCardPoint:false,useAppCardOnly:false}}).catch(e=>window.__e=e.message)}""",[key,i['name'],i['price'],f"GPX-{i['id']}-open{int(time.time()*1000):x}"])
            t='';ok=False
            for _ in range(24):
                g.wait_for_timeout(500);t=''
                for f in g.frames:
                    try:t+=' '+f.inner_text('body',timeout=1500)
                    except Exception:pass
                for o in x.pages:
                    if o is not g:
                        try:t+=' '+o.inner_text('body',timeout=1500)
                        except Exception:pass
                if f"{i['price']:,}" in t and re.search('카드',t):ok=True;break
            e=g.evaluate('window.__e||""') if 'gipax.kr' in g.url else ''
            if not re.search('카드',t):A.append(f"{i['id']} {e or t[:60]}")
            elif not ok:M.append(i['id'])
            if re.search('테스트|시험|TEST',t):TX+=1
        except Exception as e:A.append(i['id']+' '+str(e)[:80])
        for o in x.pages[1:] if x.pages[0] is g else [o for o in x.pages if o is not g]:o.close()
        g.close()
    c(LN[5],not A,f'{len(A)}/{len(S)} {A[:3]}');c(LN[6],not A and not M,f'{M[:4]}');c(LN[7],bool(D['key']) or TX>=len(S)-len(A) and TX>0,f'{TX}/{len(S)}');global OPENED;OPENED=[i['id'] for i in S]
OPENED=[]
def main():
    s=subprocess.Popen(['node','ops/paycheck/server.mjs',str(PORT)],stdout=subprocess.PIPE,stderr=subprocess.DEVNULL,text=True);s.stdout.readline();t=time.time()
    try:go()
    except Exception as e:
        import traceback;traceback.print_exc();c('시험이 끝까지 돎',False,repr(e))
    finally:s.kill()
    f=[x for x in CK if x['ok'] is False];w=[x for x in CK if x['ok'] is None];p=[x for x in CK if x['ok']];at=now().strftime('%Y-%m-%d %H:%M')
    O=dict(at=at,live=LIVE,sec=round(time.time()-t),products=len(P),n=len(CK),ok=len(p),fail=len(f),wait=len(w),opened=OPENED,items=CK);os.makedirs(H+'/today',exist_ok=True);json.dump(O,open(H+'/today/result.json','w',encoding='utf8'),ensure_ascii=False,indent=0)
    L=[f'# 결제 시스템 점검 {at}','',f'상품 {len(P)}개, 항목 {len(CK)}가지: 통과 {len(p)}, 틀림 {len(f)}, 기다림 {len(w)}. {O["sec"]}초','']+[f"- 틀림 {x['n']}. {x['name']}: {x['why']}" for x in f]+[f"- 기다림 {x['n']}. {x['name']}: {x['why']}" for x in w];open(H+'/today/result.md','w',encoding='utf8').write('\n'.join(L)+'\n');print('\n'.join(L));sys.exit(1 if f else 0)
if __name__=='__main__':main()
