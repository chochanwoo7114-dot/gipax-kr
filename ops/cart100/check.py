"""GIPAX ORBIT 24 홈과 장바구니, 결제 시스템 매일 검증 100 (2026-12-28 대표 지시). 새벽 2:07 출고 검사 작업이 함께 돌린다.
쓰는 법: python3 ops/cart100/check.py [--live]   결과: ops/cart100/today/result.json, 결제 잠금: pay/cart-ok.js
하나라도 틀리면 여러 상품 결제가 저절로 잠긴다(주문 요청은 계속 된다). 여는 것은 Claude 가 결과를 읽고 'python3 ops/cart100/check.py --sign' 으로 OK 사인을 했을 때만 된다.
진짜 결제사에는 아무것도 보내지 않는다. 결제창과 승인 서버는 가짜로 바꿔 시험하고, 주문 요청도 보내기 직전에 가로챈다. 기준을 느슨하게 해서 통과시키지 않는다."""
import sys,os,re,json,subprocess,datetime,threading,http.server,functools,hashlib,urllib.request
R=os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))));LIVE='--live' in sys.argv;OUT=R+'/ops/cart100/today';os.makedirs(OUT,exist_ok=True)
NOW=lambda:datetime.datetime.now(datetime.timezone(datetime.timedelta(hours=9)))
def lock(ok,at):open(R+'/pay/cart-ok.js','w',encoding='utf8').write('window.GIPAX_CART='+json.dumps({'ok':ok,'at':at})+';\n')
if '--sign' in sys.argv:
    d=json.load(open(OUT+'/result.json',encoding='utf8'));old=NOW().replace(tzinfo=None)-datetime.datetime.strptime(d['at'],'%Y-%m-%d %H:%M')
    if d['pass']!=100 or len(d['items'])!=100 or not d['live'] or old>datetime.timedelta(hours=20):sys.exit('사인하지 않음: 실제 주소까지 본 100/100 결과가 20시간 안에 있어야 합니다. 지금 %d/100, %s'%(d['pass'],d['at']))
    json.dump({'ok':True,'at':NOW().strftime('%Y-%m-%d %H:%M')},open(OUT+'/sign.json','w'));lock(True,d['at']);sys.exit('클로드 OK 사인 '+d['at'])
CK=[]
def c(n,ok,why=''):CK.append([n,1 if ok else 0,'' if ok else str(why)[:200]])
def part(n,names,f):
    """한 묶음이 도중에 멈춰도 빠진 항목을 '틀림'으로 센다"""
    k=len(CK)
    try:f()
    except Exception as x:
        for m in names[len(CK)-k:]:c(m,False,'시험이 멈춤: '+str(x).split('\n')[0])
    got=[r[0] for r in CK[k:]];assert got==names,(n,[a for a in zip(got,names) if a[0]!=a[1]][:2],len(got),len(names))
rd=lambda p:open(R+'/'+p,encoding='utf8').read()
G=json.loads(subprocess.run(['node','-e',"require('./pay/gpx-global.js');global.window={};require('./pay/products.js');const g=globalThis.GPXGLOBAL||window.GPXGLOBAL,o={c:g.common(),n:{},p:{},s:window.GIPAX_PAY.seller,key:window.GIPAX_PAY.clientKey,url:window.GIPAX_PAY.confirmUrl};g.nations().forEach(x=>o.n[x[0]]={ko:x[1],l:g.nation(x[0]).map(y=>({...y,again:(g.item(y.id)||{}).price}))});window.GIPAX_PAY.groups.forEach(a=>a.items.forEach(b=>o.p[b.id]=b.price));o.bad=['GC-00','GC-11','G-XX-01','G-JP-11','G-KR-01','__proto__',''].map(x=>g.price(x)||0);console.log(JSON.stringify(o))"],cwd=R,capture_output=True,text=True,check=True).stdout)
ALLP=G['c']+[x for v in G['n'].values() for x in v['l']];O='kr jp vn id in th sg tw hk au gb de fr it es ch ca br mx ae sa za us cn'.split()

A=['나라 24곳과 이름','공통 상품 10가지','나라마다 상품 10가지','공통 상품과 나라 상품을 더해 250가지','상품 코드가 겹치지 않음','빈 상품 이름 없음','값이 모두 0보다 큰 정수','해외 값은 세금 별도 값에 10%를 더한 것','공통 값은 값 원본(price.json)과 같음','상품 이름이 겹치지 않음','국내 상품 값이 결제 상품표와 같음','없는 코드는 값이 나오지 않음','코드로 다시 찾은 값이 같음','상품표가 만드는 파일과 같음','판매자 이름, 대표, 사업자등록번호','환불 규정이 있음','비밀 열쇠가 공개 파일에 없음','수익 보장이나 과장 표현 없음']
def a_():
    n=G['n'];pj=json.loads(rd('ops/global/price.json'));base=[v for k in('pk','pk2') for v in pj[k]]
    c('나라 24곳과 이름',sorted(n)==sorted(O) and len({v['ko'] for v in n.values()})==24,list(n));c(A[1],len(G['c'])==10,len(G['c']));z=[k for k,v in n.items() if len(v['l'])!=10];c(A[2],not z,z);c(A[3],len(ALLP)==250,len(ALLP))
    ids=[x['id'] for x in ALLP];c(A[4],len(set(ids))==len(ids),[i for i in ids if ids.count(i)>1][:4]);z=[x['id'] for x in ALLP if not x['name'].strip()];c(A[5],not z,z);z=[x['id'] for x in ALLP if type(x['price']) is not int or x['price']<=0];c(A[6],not z,z)
    z=[x['id'] for x in ALLP if x['base'] and x['price']*10!=x['base']*11];c(A[7],not z,z);c(A[8],[x['base'] for x in G['c']]==base,[x['base'] for x in G['c']]);z=[k for k,v in n.items() if len({x['name'] for x in v['l']})!=10];c('상품 이름이 겹치지 않음',not z and len({x['name'] for x in G['c']})==10,z)
    fj={(x[5],x[1]):x[3] for x in json.loads(rd('200/find.json'))['p']};z=[(x['id'],x['price']) for x in n['kr']['l'] if (G['p'].get(x['id']) if x['id'] in G['p'] else fj.get((x.get('url'),x['name'])))!=x['price']];c(A[10],not z,z);c(A[11],not any(G['bad']),G['bad']);z=[x['id'] for v in n.values() for x in v['l'] if x['again']!=x['price']];c(A[12],not z,z)
    t=rd('ops/global/gpx-global.js.tpl').split('__D__');s=rd('pay/gpx-global.js');c(A[13],s.startswith(t[0]) and s.endswith(t[1]))
    k=rd('global/cart/index.html');c(A[14],all(q in k for q in('국회일보사','조찬우','868-15-02223')));c(A[15],'id="refund"' in rd('pay/index.html') and '/pay/#refund' in k)
    pub=''.join(rd(f) for f in('pay/products.js','pay/gpx-global.js','pay/release.js','global/index.html','global/cart/index.html','global/shop.js','global/cart.js','pay/success.html'));z=re.findall(r'(?:live|test)_(?:sk|gsk)_\w+|BEGIN [A-Z ]*PRIVATE|TOSS_SECRET_KEY\s*=|DL_MASTER\s*=',pub);c(A[16],not z,'열쇠로 보이는 글 %d곳'%len(z))
    z=re.findall(r'수익 ?보장|원금 ?보장|무조건|업계 ?최고|국내 ?유일|세계 ?최초',json.dumps(ALLP,ensure_ascii=False)+rd('global/index.html'));c(A[17],not z,z[:3])

B=['결제 서버: 판매 상품 모두 정상 결제','결제 서버: 값을 바꾼 주문과 다른 사이트를 막음','결제 서버: 검사를 통과하지 않은 상품을 막음','결제 서버: 같은 주문을 두 번 받지 않음','결제 서버: 상품 파일 열쇠','장바구니: 여러 상품을 한 번에 승인','장바구니: 합계를 낮추면 막음','장바구니: 결제 뒤 상품을 바꿔치기하지 못함','장바구니: 상품 목록이 없으면 막음','장바구니: 같은 상품을 두 번 넣은 주문을 막음','장바구니: 없는 상품을 막음','장바구니: 20개가 넘으면 막음','장바구니: 가짜 쿠폰을 막음','장바구니: 파일 상품만 열쇠를 줌','장바구니: 같은 주문을 두 번 받지 않음','장바구니: 산 파일을 다시 받을 수 있음','장바구니: 다시 받을 때 바꿔치기하지 못함','장바구니: 취소한 주문은 파일을 주지 않음','장바구니: 하나라도 검사를 통과하지 않으면 전체를 막음','장바구니: 검사 결과를 못 읽으면 막음','장바구니: 다른 사이트에서 온 주문을 막음']
def b_():
    d=json.loads(subprocess.run(['node','ops/release100/server_test.mjs'],cwd=R,capture_output=True,text=True,timeout=300).stdout.strip().split('\n')[-1]);t=d['ct'];v=[d[k] for k in('good','tamper','gate','replay','dlkey')]+[t[k] for k in('good','low','swap','noitems','dup','unknown','many','coupon','keys','replay','redl','redlswap','cancel','gate','blind','origin')]
    for n,x in zip(B,v):c(n,x is True,d['miss'])

TOSS="window.TossPayments=function(k){return{payment:function(){return{requestPayment:function(q){window.__q=q;window.__k=k;return Promise.resolve()}}}}};window.TossPayments.ANONYMOUS='A';"
SV=None
class Q(http.server.SimpleHTTPRequestHandler):
    def log_message(s,*a):pass
def ctx(b,w=1280,h=900,**k):
    """바깥으로는 아무것도 나가지 않게 막은 화면. 접수함으로 가는 요청은 따로 모은다"""
    x=b.new_context(viewport={'width':w,'height':h},locale='ko-KR',**k);x.sent=[];x.err=[];x.fail=False
    def r(o):
        u=o.request.url
        if u.startswith(U):return o.fallback()
        if 'script.google.com' in u:
            x.sent.append(json.loads(o.request.post_data));return o.abort() if x.fail else o.fulfill(content_type='application/json',headers={'Access-Control-Allow-Origin':'*'},body='{"success":true}')
        if 'js.tosspayments.com' in u:return o.fulfill(content_type='application/javascript',body=TOSS)
        return o.abort()
    x.route('**/*',r);return x
def pg(x,path):
    p=x.new_page();p.on('pageerror',lambda e:x.err.append(str(e)[:160]));p.on('console',lambda m:x.err.append(m.text[:160]) if m.type=='error' and 'Failed to load resource' not in m.text and 'net::' not in m.text else None);p.goto(U+path,wait_until='load');p.wait_for_timeout(500);p.evaluate("document.querySelectorAll('dialog[open]').forEach(d=>d.close())");return p
bag=lambda p:p.evaluate("JSON.parse(localStorage.getItem('gpx-g-bag')||'[]')")
over=lambda p:p.evaluate('document.documentElement.scrollWidth-document.documentElement.clientWidth')
won=lambda s:int(re.sub(r'\D','',s) or 0)

D=['첫 화면이 열리고 오류가 없음','찾기 창 문구','찾기 칸이 흰색으로 비어 있고 둘레가 군청색','찾기 창이 화면 폭의 90%를 넘음','‘월급’으로 앱을 찾음','‘베트남’으로 나라 상품을 찾음','‘세무도움’으로 홈을 찾음','없는 말은 안내 글이 나옴','찾기 칸에 넣은 코드가 실행되지 않음','앱 모두 보기로 이어짐','찾은 앱 주소가 실제로 있음','주소에 넣은 말로 바로 찾음','목록을 못 받으면 까닭을 알려 줌','공통 상품이 홈 배너보다 위에 있음','공통 상품 10칸의 이름과 값','국기 24개','국기를 누르면 그 나라 상품이 나옴','나라 24곳 모두 상품 10개와 값이 맞음','나라 말 홈으로 가는 주소 24개가 있음','상품을 누르면 담김','한 번 더 누르면 빠지고 다시 누르면 담김','되돌리기','장바구니 수가 맞음','위쪽 상품 메뉴에서도 담김','20개까지만 담김','키보드만으로 담김','앱 목록과 십자 연결표가 그대로 열림']
def d_():
    b=BR;x=ctx(b);p=pg(x,'/global/');c(D[0],not x.err and p.locator('h1').count()==1,x.err)
    c(D[1],p.inner_text('.sbar label')=='여러분이 필요한 앱 검색하면 찾아 드립니다');s="getComputedStyle(document.querySelector('%s')).backgroundColor";q=[int(v) for v in re.findall(r'\d+',p.evaluate(s%'.sin'))];c(D[2],p.input_value('#sq')=='' and not p.get_attribute('#sq','placeholder') and p.evaluate(s%'#sq')=='rgb(255, 255, 255)' and q[2]>q[0]*2 and q[2]>q[1] and sum(q)<260,q);w=p.locator('.sbar').bounding_box()['width'];c(D[3],w>=1280*.9,w)
    def find(t):p.fill('#sq',t);p.wait_for_function("t=>document.getElementById('ss').textContent.includes('‘'+t+'’')",arg=t,timeout=15000);return p.inner_text('#sr') if p.is_visible('#sr') else ''
    c(D[4],'앱' in find('월급') and p.locator('#sr a.sx').count()>=5);r=p.locator('#sr .sg').first.locator('a').evaluate_all('a=>a.map(x=>x.getAttribute("href"))')
    find('베트남');c(D[5],p.locator('#sr [data-add^="G-VN-"]').count()>=3);c(D[6],p.locator('#sr a',has_text='세무도움').count()>0 if find('세무도움') else False);find('쀍쀍');c(D[7],'맞는 것이 없습니다' in p.inner_text('#ss'))
    find('<img src=x onerror=window.__z=1>');c(D[8],p.evaluate('window.__z')is None and p.locator('#ss img').count()==0)
    find('월급');p.locator('#sr button',has_text='모두 보기').click();p.wait_for_timeout(900);c(D[9],p.input_value('#aq')=='월급' and p.locator('#al li').count()>8)
    z=[u for u in r if u.startswith('/') and not os.path.exists(R+u.split('#')[0].split('?')[0]+('index.html' if u.split('#')[0].split('?')[0].endswith('/') else ''))];c(D[10],r and not z,z)
    y=pg(x,'/global/?q=%EB%AF%BC%EB%B0%95');y.wait_for_timeout(1500);c(D[11],'민박' in y.inner_text('#ss') and y.locator('#sr [data-add]').count()>0);y.close()
    y=x.new_page();y.route('**/all-apps.json*',lambda o:o.abort());y.goto(U+'/global/');y.wait_for_timeout(400);y.fill('#sq','월급');y.wait_for_timeout(1200);c(D[12],'불러오지 못했습니다' in y.inner_text('#ss'),y.inner_text('#ss'));y.close()
    c(D[13],p.evaluate("!!(document.getElementById('com').compareDocumentPosition(document.getElementById('homes'))&4)"));t=[(e.locator('b').inner_text(),won(e.locator('strong').inner_text())) for e in p.locator('#com .pr').all()];c(D[14],t==[(g['name'],g['price']) for g in G['c']],t)
    c(D[15],p.locator('.fb a').count()==24);p.locator('.fb a').nth(2).click();p.wait_for_timeout(200);c(D[16],p.url.startswith(U+'/global/') and p.inner_text('#nh').startswith('베트남') and p.locator('#nl li').count()==10,p.inner_text('#nh'))
    z=[];h=[]
    for k in O:
        p.locator(f'[data-c={k}]').click();t=[(e.locator('b').inner_text(),won(e.locator('strong').inner_text())) for e in p.locator('#nl .pr').all()]
        if t!=[(g['name'],g['price']) for g in G['n'][k]['l']]:z.append(k)
        u=p.get_attribute('#nz','href')
        if not os.path.exists(R+u+'index.html'):h.append(u)
    c(D[17],not z,z);c(D[18],not h,h)
    p.locator('[data-c=jp]').click();p.locator('#nl .pr').nth(2).click();c(D[19],bag(p)==['G-JP-03'],bag(p));p.locator('#nl .pr').nth(2).click();z=bag(p);p.locator('#nl .pr').nth(2).click();c(D[20],z==[] and bag(p)==['G-JP-03'],z);p.locator('#nl .pr').nth(3).click();p.click('#gu');c(D[21],bag(p)==['G-JP-03'],bag(p))
    p.locator('#com .pr').first.click();c(D[22],set(p.locator('[data-bagn]').all_inner_texts())=={'2'},p.locator('[data-bagn]').all_inner_texts())
    p.locator('.mn.wide summary').click();p.locator('.mp [data-n=vn]').click();p.locator('.mp ol[data-l=vn] a').nth(1).click();c(D[23],'G-VN-02' in bag(p) and p.url.split('#')[0]==U+'/global/',bag(p))
    p.evaluate("localStorage.setItem('gpx-g-bag',JSON.stringify(GPXGLOBAL.common().concat(GPXGLOBAL.nation('de')).map(x=>x.id)))");p.locator('[data-c=fr]').click();p.locator('#nl .pr').first.click();c(D[24],len(bag(p))==20 and '20개까지' in p.inner_text('#gm'))
    p.evaluate("localStorage.removeItem('gpx-g-bag')");p.locator('#nl .pr').nth(1).focus();p.keyboard.press('Enter');c(D[25],bag(p)==['G-FR-02'],bag(p))
    p.fill('#aq','');p.wait_for_timeout(300);p.locator('.ac button').nth(1).click();p.wait_for_timeout(500);n=p.locator('#al li').count();p.locator('#bd a').nth(5).click();p.wait_for_timeout(500);c(D[26],n>5 and p.evaluate("document.getElementById('xd').open") and not x.err,x.err);x.close()

E_=['빈 장바구니 안내','담은 상품과 값이 맞음','합계는 공급가와 부가세를 더한 값','표시를 끄면 합계에서 빠지고 모두 표시하면 돌아옴','모두 끄면 주문할 수 없음','빼기','새로 고쳐도 남아 있음','망가진 기록이 있어도 열림','저장된 기록에 값을 적어 넣어도 바뀌지 않음','이름이 없거나 이메일이 틀리면 보내지 않음','동의가 없으면 보내지 않음','주문 요청에 상품, 값, 접수번호가 모두 들어감','보낸 뒤 표시한 상품만 비워짐','못 보내면 장바구니를 지우지 않고 알려 줌','빠르게 두 번 눌러도 한 번만 보냄','열쇠가 없으면 결제가 열리지 않음','매일 검증을 통과하지 않으면 결제가 잠김','검사를 통과하지 않은 상품은 결제가 잠김','조건이 맞으면 결제 단추와 결제 방법이 나옴','결제창에 보내는 금액이 합계와 같음','주문번호가 상품 목록과 맞음','결제 뒤 상품마다 내려받기가 나옴','결제 뒤 산 상품만 장바구니에서 빠짐','승인이 거절되면 완료라고 하지 않음']
def e_():
    b=BR;x=ctx(b);p=pg(x,'/global/cart/');c(E_[0],p.is_visible('#ce') and not p.is_visible('#cx'))
    put=lambda q,a:(q.evaluate("a=>localStorage.setItem('gpx-g-bag',a)",json.dumps(a) if not isinstance(a,str) else a),q.reload(),q.wait_for_timeout(300))
    price={g['id']:g['price'] for g in ALLP};A3=['GC-01','G-JP-03','INSA-KIT'];put(p,A3);t=[won(e.inner_text()) for e in p.locator('#cl strong').all()];c(E_[1],t==[price[i] for i in A3],t)
    s=sum(price[i] for i in A3);v=[won(p.inner_text('#c%d'%i)) for i in(1,2,3)];c(E_[2],v[2]==s and v[0]+v[1]==s and v[1]*10==v[0],v);p.locator('#cl input').first.uncheck();z=won(p.inner_text('#c3'));p.locator('#ca').check();c(E_[3],z==s-price['GC-01'] and won(p.inner_text('#c3'))==s);p.locator('#ca').uncheck();c(E_[4],p.is_disabled('#cb') and won(p.inner_text('#c3'))==0);p.locator('#ca').check();p.locator('.rm').nth(1).click();c(E_[5],bag(p)==['GC-01','INSA-KIT'],bag(p));p.reload();p.wait_for_timeout(300);c(E_[6],p.locator('#cl li').count()==2)
    put(p,'{"망가진');c(E_[7],p.is_visible('#ce') and not x.err,x.err);put(p,[{'id':'GC-01','price':10},'GC-01']);c(E_[8],won(p.inner_text('#c3'))==price['GC-01'],p.inner_text('#c3'))
    put(p,A3);p.click('#cb');z='이름' in p.inner_text('#co');p.fill('#on','매일 시험');p.fill('#oe','a@b');p.click('#cb');c(E_[9],z and '이메일' in p.inner_text('#co') and not x.sent);p.fill('#oe','test@example.com');p.click('#cb');c(E_[10],'동의' in p.inner_text('#co') and not x.sent)
    p.check('#oa');p.locator('#cl input').nth(1).uncheck();x.fail=True;p.click('#cb');p.wait_for_timeout(500);f=(len(x.sent)==1 and bag(p)==A3 and '보내지 못했습니다' in p.inner_text('#co'));x.fail=False;x.sent.clear();p.evaluate("()=>{const f=document.getElementById('cf');f.requestSubmit();f.requestSubmit()}");p.wait_for_timeout(700);m=x.sent[0] if x.sent else {}
    c(E_[11],all(q in m.get('고른 상품','') for q in('GC-01','INSA-KIT',f"{price['GC-01']:,}원")) and 'G-JP-03' not in m['고른 상품'] and re.match(r'G\d{6}-\d{4}-\w{4}$',m['접수번호']) and won(m['합계(부가세 포함)'])==price['GC-01']+price['INSA-KIT'],m);c(E_[12],bag(p)==['G-JP-03'] and '받았습니다' in p.inner_text('#cd'),bag(p));c(E_[13],f);c(E_[14],len(x.sent)==1,len(x.sent));x.close()
    J='application/javascript';PJ=rd('pay/products.js').replace("clientKey: ''","clientKey: 'mock_ck'",1).replace("confirmUrl: ''","confirmUrl: '"+U+"/mock-confirm'",1);assert 'mock_ck' in PJ or G['key']
    def shop(key=1,cart=1,rel=('INSA-KIT','SAFE-TBM'),conf=None):
        y=ctx(b)
        if key:y.route('**/pay/products.js*',lambda o:o.fulfill(content_type=J,body=PJ))
        else:y.route('**/pay/products.js*',lambda o:o.fulfill(content_type=J,body=re.sub(r"clientKey: '[^']*'","clientKey: ''",rd('pay/products.js'),count=1)))
        y.route('**/pay/release.js*',lambda o:o.fulfill(content_type=J,body='window.GIPAX_OK='+json.dumps({'ok':list(rel),'trial':[]})));y.route('**/pay/cart-ok.js*',lambda o:o.fulfill(content_type=J,body='window.GIPAX_CART={"ok":%s}'%('true' if cart else 'false')))
        y.body=[]
        if conf:y.route('**/mock-confirm',lambda o:(y.body.append(json.loads(o.request.post_data)),o.fulfill(status=conf[0],content_type='application/json',body=json.dumps(conf[1])))[1])
        q=pg(y,'/global/cart/');put(q,['INSA-KIT','SAFE-TBM']);return y,q
    y,q=shop(key=0);c(E_[15],'결제하기' not in q.inner_text('#cb'));y.close();y,q=shop(cart=0);c(E_[16],'결제하기' not in q.inner_text('#cb'));y.close();y,q=shop(rel=('INSA-KIT',));c(E_[17],'결제하기' not in q.inner_text('#cb') and not q.is_visible('#pm'));y.close()
    y,q=shop(conf=(200,{'status':'DONE','method':'카드','dls':[{'code':'INSA-KIT','key':'k1','file':'x'},{'code':'SAFE-TBM','key':'k2','file':'x'}]}));T=price['INSA-KIT']+price['SAFE-TBM'];c(E_[18],'결제하기' in q.inner_text('#cb') and q.is_visible('#pm'));q.fill('#on','매일 시험');q.fill('#oe','test@example.com');q.check('#oa');q.click('#cb');q.wait_for_function('window.__q',timeout=5000);w=q.evaluate('window.__q');c(E_[19],w['amount']=={'currency':'KRW','value':T} and w['method']=='CARD',w)
    c(E_[20],w['orderId'].split('-')[2]==hashlib.sha256(b'INSA-KIT,SAFE-TBM').hexdigest()[:24],w['orderId']);put(q,['INSA-KIT','SAFE-TBM','GC-02']);q.goto(f"{U}/pay/success.html?paymentKey=pk&orderId={w['orderId']}&amount={T}");q.wait_for_timeout(1200);n=q.locator('#dlb button:visible').count();c(E_[21],n==2 and '완료' in q.inner_text('#h') and y.body and y.body[0].get('items')==['INSA-KIT','SAFE-TBM'],(n,q.inner_text('#h'),y.body));c(E_[22],bag(q)==['GC-02'],bag(q));y.close()
    y,q=shop(conf=(400,{'message':'거절'}));q.evaluate("a=>sessionStorage.setItem('gpx_order',JSON.stringify(a))",{'orderId':w['orderId'],'name':'x','price':T,'items':['INSA-KIT','SAFE-TBM']});q.goto(f"{U}/pay/success.html?paymentKey=pk&orderId={w['orderId']}&amount={T}");q.wait_for_timeout(900);c(E_[23],'완료' not in q.inner_text('#h') and '승인되지' in q.inner_text('#h') and len(bag(q))==2,q.inner_text('#h'));y.close()

N_=['나라 홈마다 상품 10가지 바로 아래에 장바구니 칸','나라 홈에서 체크하면 담기고 합계가 맞음','결제하기를 누르면 그 나라 말로 결제 화면이 열림','결제 완료가 나라 홈에 표시됨','나라 홈이 320px에서 넘치지 않고 오류가 없음']
def n_():
    b=BR;x=ctx(b,320,800);p=x.new_page();p.on('pageerror',lambda e:x.err.append(str(e)[:160]));z=[[],[],[],[],[]];pr={g['id']:g['price'] for g in ALLP};I=json.loads(rd('global/cart-i18n.json'))
    for k,u in I['u'].items():
        c0,l=k.split('-',1);p.goto(U+u);p.wait_for_timeout(120);p.evaluate("localStorage.removeItem('gpx-paid');document.querySelectorAll('dialog[open]').forEach(d=>d.close())")
        if not p.evaluate("(()=>{const g=document.getElementById('gb'),t=document.getElementById('ten');return !!g&&!!t&&(t===g.previousElementSibling||g.previousElementSibling.contains(t))})()&&document.querySelectorAll('#ten input[data-add]').length===10&&document.querySelectorAll('#pk input[data-add]').length===10&&document.querySelectorAll('.gs li').length===4"):z[0].append(k)
        A=[f'G-{c0.upper()}-02','GC-01'];p.evaluate("a=>a.forEach(i=>document.querySelector(`input[data-add=\"${i}\"]`).click())",A)
        if bag(p)!=A or won(p.inner_text('#gt2'))!=sum(pr[i] for i in A):z[1].append((k,bag(p),p.inner_text('#gt2')))
        if over(p)>0:z[4].append((k,over(p)))
        p.evaluate("localStorage.setItem('gpx-paid',JSON.stringify({o:'GPX-CART-'+'a'.repeat(24)+'-m0test00000000',t:1000,at:Date.now()}));dispatchEvent(new Event('gpxbag'))")
        if not p.is_visible('#gd') or I['s'][l][30] not in p.inner_text('#gdt'):z[3].append(k)
        p.evaluate("document.querySelectorAll('dialog[open]').forEach(d=>d.close());document.getElementById('gp').click()");p.wait_for_url('**/global/cart/**');p.wait_for_function("t=>document.querySelector('h1').textContent===t",arg=I['s'][l][7],timeout=5000)
        if won(p.inner_text('#c3'))!=sum(pr[i] for i in A) or p.get_attribute('#bk','href')!=u or over(p)>0 or (l!='ko' and re.search('[가-힣]',p.inner_text('main'))):z[2].append((k,p.inner_text('#c3'),over(p),re.findall('[가-힣]+',p.inner_text('main'))[:3]))
        p.evaluate("localStorage.removeItem('gpx-g-bag')")
    for i in range(5):c(N_[i],not z[i] and (i<4 or not x.err),(z[i][:3],x.err[:2]))
    x.close()

F=['첫 화면이 320px에서 넘치지 않음','장바구니가 320px과 390px에서 넘치지 않음','휴대폰에서 누르는 칸 높이가 44px 이상','글자를 읽어 주는 이름표가 모두 있음','실제 주소에서 첫 화면, 장바구니, 상품표가 저장소와 같음']
def f_():
    b=BR;z=[]
    x=ctx(b,320,700);p=pg(x,'/global/');p.fill('#sq','베트남');p.wait_for_timeout(1500);p.locator('[data-c=za]').click();p.locator('#nl .pr').first.click();v=over(p);c(F[0],v<=0,v);h=p.evaluate("[...document.querySelectorAll('.sin input,.sin button,#com .pr,#nl .pr,[data-c],.gt a,.gt button,.cbn')].filter(e=>e.offsetParent!==null||e.closest('.gt')).map(e=>[e.className||e.id,e.getBoundingClientRect().height]).filter(x=>x[1]>0&&x[1]<43.5)")
    lab="[...document.querySelectorAll('main input,main select,main textarea')].filter(e=>!e.labels.length&&!e.getAttribute('aria-label')).map(e=>e.id)";l=p.evaluate(lab)
    for w in(320,390):
        p.set_viewport_size({'width':w,'height':800});p.goto(U+'/global/cart/');p.wait_for_timeout(400);v=over(p)
        if v>0:z.append((w,v))
    h+=p.evaluate("[...document.querySelectorAll('.rm,.ord .btn,#on,#oe,#oo')].filter(e=>!e.hidden).map(e=>[e.id,e.getBoundingClientRect().height]).filter(x=>x[1]<43.5)");l+=p.evaluate(lab);c(F[1],not z,z);c(F[2],not h,h[:4]);c(F[3],not l,l);x.close()
    if not LIVE:return c(F[4],True)
    z=[]
    for u in('global/index.html','global/cart/index.html','global/shop.js','global/cart.js','pay/gpx-global.js'):
        try:t=urllib.request.urlopen(urllib.request.Request('https://www.gipax.kr/'+u+'?t='+str(int(datetime.datetime.now().timestamp())),headers={'User-Agent':'Mozilla/5.0 gip-check'}),timeout=30).read()
        except Exception as x:z.append((u,str(x)[:60]));continue
        if t!=open(R+'/'+u,'rb').read():z.append((u,'다름'))
    c(F[4],not z,z)

part('상품',A,a_);part('서버',B,b_)
S=http.server.ThreadingHTTPServer(('127.0.0.1',0),functools.partial(Q,directory=R));U='http://localhost:%d'%S.server_port;threading.Thread(target=S.serve_forever,daemon=True).start()
from playwright.sync_api import sync_playwright
with sync_playwright() as P:
    BR=P.chromium.launch();part('홈',D,d_);part('장바구니',E_,e_);part('나라 홈',N_,n_);part('화면',F,f_);BR.close()
assert len(CK)==100,len(CK)
at=NOW().strftime('%Y-%m-%d %H:%M');bad=[(i,n,w) for i,(n,k,w) in enumerate(CK,1) if not k];ok=not bad
json.dump({'at':at,'live':LIVE,'pass':100-len(bad),'fail':[{'no':i,'item':n,'why':w} for i,n,w in bad],'items':[[n,k] for n,k,_ in CK]},open(OUT+'/result.json','w',encoding='utf8'),ensure_ascii=False,indent=0)
sg=OUT+'/sign.json';signed=os.path.exists(sg) and json.load(open(sg)).get('ok') is True
if not ok:json.dump({'ok':False,'at':at},open(sg,'w'))
lock(ok and signed,at)
print(f'GIPAX ORBIT 24 매일 검증 {at}: {100-len(bad)}/100');[print(' ',*b) for b in bad]
