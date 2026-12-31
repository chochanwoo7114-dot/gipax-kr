"""국내 홈 200곳 기능, 찾기 창, 상품 10가지, 장바구니, 결제 매일 검증 100 (2026-12-28 대표 지시).
쓰는 법: python3 ops/home200/check.py [--live] [--sign] [--part 묶음/전체]   결과: ops/home200/today/result.json
실제 주소를 저장소 파일로 바꿔치기해 브라우저로 연다. 바깥으로는 아무것도 보내지 않는다. 다른 홈 저장소는 gipax-kr 옆이나 HOMES 폴더에 받아 둔다.
100가지가 모두 맞고 Claude 가 결과를 읽은 뒤 --sign 을 해야 OK 사인이 되고, 하나라도 틀리면 사인이 풀린다. 기준을 느슨하게 해서 통과시키지 않는다."""
import sys,os,re,json,mimetypes,datetime,subprocess,collections,urllib.request
from urllib.parse import urlparse,unquote,quote
R=os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))));UP=os.path.dirname(R);W=os.environ.get('HOMES',UP);OUT=R+'/ops/home200/today';LIVE='--live' in sys.argv;os.makedirs(OUT,exist_ok=True)
NOW=lambda:datetime.datetime.now(datetime.timezone(datetime.timedelta(hours=9)))
if '--sign' in sys.argv:
    d=json.load(open(OUT+'/result.json',encoding='utf8'));old=NOW().replace(tzinfo=None)-datetime.datetime.strptime(d['at'],'%Y-%m-%d %H:%M')
    if d['pass']!=100 or not d['live'] or old>datetime.timedelta(hours=20):sys.exit('사인하지 않음: 실제 주소까지 본 100/100 결과가 20시간 안에 있어야 합니다. 지금 %d/100, %s'%(d['pass'],d['at']))
    json.dump({'ok':True,'at':NOW().strftime('%Y-%m-%d %H:%M')},open(OUT+'/sign.json','w'));sys.exit('클로드 OK 사인 '+d['at'])
pick=lambda n:next((p+'/'+n for p in(UP,W) if os.path.isdir(p+'/'+n)),W+'/'+n)
HO={'www.gipax.kr':R,'gipax.kr':R,**{k:pick(v) for k,v in{'baroapp.kr':'baroapp-kr','intelcore.kr':'intelcore-kr','matgimai.com':'matgimai-com','bizauto.co.kr':'bizauto-co-kr','bojo24.co.kr':'bojo24','ceo100portal.kr':'ceo100portal-com','gipguard.kr':'gipguard-kr','globalinvestpartner.com':'globalinvestpartner-com','kidsmoneyai.com':'kidsmoneyai-kr','newsengineai.com':'newsengineai-com','policyfund.co.kr':'policyfund-co-kr','stockdojo.kr':'stockdojo'}.items()}}
def loc(u):
    p=urlparse(u);h=p.netloc.removeprefix('www.');a=unquote(p.path)
    if h=='chochanwoo7114-dot.github.io':
        z=a.strip('/').split('/',1);f=pick(z[0])+'/'+(z[1] if len(z)>1 else '')
    elif h in HO:f=HO[h]+a
    else:return None
    return next((q for q in((f if f.endswith('/') else f+'/')+'index.html',f,f+'.html') if os.path.isfile(q)),'')
rd=lambda p:open(p,encoding='utf8').read();t=rd(R+'/200/index.html');J=json.JSONDecoder();H=J.raw_decode(t[t.index('H=[[')+2:])[0];B=HO['baroapp.kr']+'/shared/'
SENT=[];FAIL=[False]
def serve(o):
    u=o.request.url
    if u.startswith(('data:','blob:')):return o.fallback()
    if o.request.method!='GET':
        SENT.append(u);return o.abort() if FAIL[0] else o.fulfill(content_type='application/json',headers={'Access-Control-Allow-Origin':'*'},body='{"success":true}')
    f=loc(u)
    if f is None:return o.abort()
    if f=='':return o.fulfill(status=404,body='')
    o.fulfill(status=200,body=open(f,'rb').read(),content_type=(mimetypes.guess_type(f)[0] or 'text/html')+('; charset=utf-8' if f.endswith(('.html','.js','.json','.css','.svg')) else ''),headers={'Access-Control-Allow-Origin':'*'})
# 저장소에 올릴 길이 아직 없어 안내 데스크와 찾기 창이 들어가지 못한 홈. 늘리지 않는다(늘면 점검을 피하는 셈)
SKIP={194:'주식도장'};APP={57}   # 앱처럼 쓰는 화면이라 큰 소개 칸이 없다(맨 위에 놓는다)
OWN={109:'GIPAX ORBIT 24 는 ops/cart100 이 따로 본다'}
# 홈마다 보는 것: 이름 → 항목. 200곳을 모두 열어 하나라도 틀리면 그 항목이 틀린 것
PER=['열림','제목과 큰 제목','설명 글','한국어 표시','휴대폰 화면 설정','자바스크립트 오류 없음(컴퓨터)','자바스크립트 오류 없음(휴대폰)','가로 넘침 없음(컴퓨터)','가로 넘침 없음(휴대폰)','우리 홈으로 가는 주소가 모두 살아 있음','그림과 부품 파일이 모두 있음','화면 안 이동 단추의 자리가 있음','단추를 눌러도 오류가 없음','입력 칸에 글과 수를 넣어도 오류가 없음','전화 주소 모양','메일 주소 모양','누르는 것에 이름이 있음','빈 주소 단추 없음','안내 데스크 200칸','안내 데스크의 국기 띠','찾기 창이 있음','찾기 창 문구와 빈 칸','찾기 창이 위쪽 큰 소개 칸 바로 아래에 있음(컴퓨터)','찾기 창이 위쪽 큰 소개 칸 바로 아래에 있음(휴대폰)','찾기 칸을 다른 것이 가리지 않음','찾기 창이 본문 폭을 채움','상품 10가지','상품 이름과 값이 표와 같음','같은 상품이 두 번 나오지 않음','상품에 체크하면 담기고 수가 맞음','장바구니 칸의 합계와 순서 네 단계','결제 완료 표시','찾기 창 위에 다른 찾기 단추가 없음','결제하기 주소에 체크한 상품이 실림','되돌리기','휴대폰에서 상품 줄을 옆으로 밀 수 있음','휴대폰에서 누르는 칸 44px 이상','저절로 바깥으로 보내는 것 없음']
assert len(PER)==38,len(PER)
BAD=collections.defaultdict(list);SEEN=collections.Counter()
def m(n,i,ok,why=''):
    SEEN[n]+=1
    if not ok:BAD[n].append(f"{H[i-1][0]} {why}".strip()[:140])
CLICK="""async()=>{const er=[];const on=e=>er.push(String(e.message||e.reason).slice(0,120));addEventListener('error',on);addEventListener('unhandledrejection',on);window.print=()=>{};window.open=()=>null;window.confirm=()=>false;window.alert=()=>{};window.prompt=()=>null;
addEventListener('submit',e=>e.preventDefault(),true);const vis=e=>e.offsetParent!==null&&e.getBoundingClientRect().width>0;
let k=0;for(const e of[...document.querySelectorAll('main input,main textarea,main select,section input,section textarea,section select')].filter(vis).slice(0,25)){try{if(e.tagName==='SELECT'){if(e.options.length>1)e.selectedIndex=1}else if(e.type==='radio')e.checked=true;else if(e.type==='checkbox')e.checked=!e.checked;else if(/file|submit|button|hidden|password|color/.test(e.type))continue;else e.value=e.type==='number'||e.type==='range'||e.inputMode==='numeric'?'12':e.type==='date'?'2027-01-15':e.type==='month'?'2027-01':e.type==='time'?'09:30':e.type==='email'?'test@example.com':e.type==='tel'?'0212345678':'시험';e.dispatchEvent(new Event('input',{bubbles:true}));e.dispatchEvent(new Event('change',{bubbles:true}));k++}catch(x){er.push('입력 '+x)}}
await new Promise(r=>setTimeout(r,120));const a=er.length;let n=0;for(const b of[...document.querySelectorAll('button')].filter(e=>vis(e)&&!e.disabled&&!e.closest('#gip-find')).slice(0,30)){if(/삭제|지우|초기화|보내기|신청|접수|결제|구매|제출|내려받|인쇄|음성|마이크|녹음|공유/.test(b.textContent+(b.getAttribute('aria-label')||'')))continue;try{b.click();n++}catch(x){er.push('단추 '+x)}}
await new Promise(r=>setTimeout(r,200));return{inp:er.slice(0,a),btn:er.slice(a),n,k}}"""
def one(P,i,w):
    pc=w>800;h=H[i-1];g=P.new_page();er=[];miss=[];g.on('pageerror',lambda e:er.append(str(e)[:120]));g.on('dialog',lambda d:d.dismiss());g.on('response',lambda r:r.status==404 and miss.append(r.url[:90]));SENT.clear()
    try:g.goto(h[3],wait_until='load',timeout=30000);g.wait_for_timeout(1300 if i in SKIP or i in OWN else 200)
    except Exception as x:
        if pc:m('열림',i,False,str(x)[:60])
        g.close();return
    if i not in SKIP and i not in OWN:
        try:g.wait_for_function("document.getElementById('gip-find')&&document.getElementById('gip-find').shadowRoot.querySelectorAll('.t li').length>0&&document.querySelectorAll('#gip-desk .d2 li').length>0",timeout=15000)
        except Exception:pass
        g.wait_for_timeout(1000)
        # 늦게 뜨는 띠가 모두 자리를 잡은 뒤의 모습을 본다
        try:g.wait_for_function("()=>{const h=document.getElementById('gip-find');let p=h.previousElementSibling;return h.dataset.at==='hero'&&p&&!/^gip-/.test(p.id)}",timeout=6000)
        except Exception:pass
    g.evaluate("document.querySelectorAll('dialog[open]').forEach(d=>d.close())")
    er=[e for e in er if 'serviceWorker' not in e];ov=g.evaluate('document.documentElement.scrollWidth-innerWidth')
    m('자바스크립트 오류 없음(%s)'%('컴퓨터' if pc else '휴대폰'),i,not er,er[:1]);m('가로 넘침 없음(%s)'%('컴퓨터' if pc else '휴대폰'),i,ov<=0,ov)
    if pc:
        g.evaluate("()=>{const b=document.querySelector('#gip-desk button.d2m');if(b){b.click();b.click()}}")  # 나머지 150곳은 펼칠 때 만들어진다(2026-12-30). 펼쳤다 접어 200칸이 다 나오는지 본다
        d=g.evaluate("""()=>{const q=s=>[...document.querySelectorAll(s)],v=e=>e.offsetParent!==null;return{t:document.title,h1:q('h1').length,ds:(document.querySelector('meta[name=description]')||{}).content||'',lang:document.documentElement.lang,vp:(document.querySelector('meta[name=viewport]')||{}).content||'',a:q('a[href]').map(e=>e.getAttribute('href')),abs:q('a[href]').map(e=>typeof e.href==='string'?e.href:new URL(e.href.baseVal,location.href).href),hash:q('a[href^="#"]').map(e=>e.getAttribute('href').slice(1)).filter(x=>x&&x!=='top'&&!/^lang-/.test(x)&&!/[!\\/=]/.test(x)&&!document.getElementById(decodeURIComponent(x))&&!document.getElementsByName(x).length),nm:q('a[href],button').filter(e=>v(e)&&!(e.textContent.trim()||e.getAttribute('aria-label')||e.title||e.querySelector('img[alt]:not([alt=""]),svg title'))).length,desk:q('#gip-desk .d2 li').length,flag:q('#gip-desk .g24:not(.gho)').length}}""")
        m('열림',i,True);m('제목과 큰 제목',i,len(d['t'].strip())>2 and d['h1']>0,d['h1']);m('설명 글',i,len(d['ds'])>9);m('한국어 표시',i,d['lang'].startswith('ko'),d['lang']);m('휴대폰 화면 설정',i,'width=device-width' in d['vp'])
        z=sorted({u for u in d['abs'] if u.startswith('http') and loc(u.split('#')[0].split('?')[0])==''});m('우리 홈으로 가는 주소가 모두 살아 있음',i,not z,z[:2]);m('그림과 부품 파일이 모두 있음',i,not miss,miss[:2]);m('화면 안 이동 단추의 자리가 있음',i,not d['hash'],d['hash'][:3])
        z=[a for a in d['a'] if a.startswith('tel:') and not re.fullmatch(r'tel:(?:\+?[\d-]{8,15}|1\d{2,3})',a)];m('전화 주소 모양',i,not z,z[:2]);z=[a for a in d['a'] if a.startswith('mailto:') and a.split('?')[0]!='mailto:' and not re.match(r'mailto:[^\s@?]+@[^\s@?]+\.[a-z]+',a)];m('메일 주소 모양',i,not z,z[:2]);m('누르는 것에 이름이 있음',i,not d['nm'],d['nm']);z=[a for a in d['a'] if a.strip()=='' or re.match(r'javascript:(?!\(function)',a.lower())];m('빈 주소 단추 없음',i,not z,len(z))
        m('저절로 바깥으로 보내는 것 없음',i,not [u for u in SENT if 'google-analytics' not in u],SENT[:1])
        if i not in SKIP:m('안내 데스크 200칸',i,d['desk']==200,d['desk']);m('안내 데스크의 국기 띠',i,d['flag']==(0 if i in OWN else 1),d['flag'])
    if i not in SKIP and i not in OWN:
        MEAS="""()=>{const h=document.getElementById('gip-find');if(!h)return null;scrollTo(0,0);const y0=h.getBoundingClientRect().top;let pv=h.previousElementSibling;while(pv&&(/^gip-/.test(pv.id)&&pv.offsetHeight<70||pv.offsetHeight<2))pv=pv.previousElementSibling;const ph=pv?/^(P|H1|H2)$/.test(pv.tagName)&&document.querySelector('h1')?Math.max(120,pv.offsetHeight):pv.offsetHeight:0,at=h.dataset.at;h.scrollIntoView({behavior:'instant'});scrollBy({top:-260,behavior:'instant'});const S=h.shadowRoot,r=h.getBoundingClientRect(),q=S.getElementById('q').getBoundingClientRect(),e=document.elementFromPoint(q.left+Math.min(60,q.width/3),q.top+q.height/2),T=S.getElementById('t');const up=[...document.querySelectorAll('#gip-hub button')].filter(b=>/^(🔍 ?)?찾기$/.test(b.textContent.trim())&&b.getBoundingClientRect().height>0).length+(document.getElementById('gip-hubtop')&&document.getElementById('gip-hubtop').offsetHeight?1:0);return{up,at,ph,y:y0+S.querySelector('.b').offsetHeight,w:r.width,bw:Math.max(...[h.parentElement.clientWidth-parseFloat(getComputedStyle(h.parentElement).paddingLeft)-parseFloat(getComputedStyle(h.parentElement).paddingRight)]),hit:e===h,wh:e&&e!==h?e.tagName+'.'+e.className:'',l:S.querySelector('label').textContent,v:S.getElementById('q').value,p:[...S.querySelectorAll('.t li button')].map(b=>[b.dataset.id,b.querySelector('b').textContent,+b.querySelector('strong').textContent.replace(/\\D/g,'')]),sw:T.scrollWidth>T.clientWidth,mh:Math.min(...[...S.querySelectorAll('.p,.i input,.i button,.h a')].map(b=>b.getBoundingClientRect().height))}}"""
        g.evaluate("document.querySelectorAll('dialog[open]').forEach(d=>d.close())")  # 안내 창(모집 알림)은 늦게 뜨므로 재기 바로 앞에서 한 번 더 닫는다
        for _ in range(6):   # 다른 띠가 끼어드는 찰나(0.3초 안)에 재면 다시 잰다. 끝내 제자리가 아니면 틀림
            f=g.evaluate(MEAS)
            if not f or f["at"]=="hero" and f["ph"]>=120 and f["hit"]:break
            g.evaluate("document.querySelectorAll('dialog[open]').forEach(d=>d.close());scrollTo({top:0,behavior:'instant'})");g.wait_for_timeout(900)
        if not f:
            if pc:m('찾기 창이 있음',i,False)
        else:
            m('찾기 창이 위쪽 큰 소개 칸 바로 아래에 있음(%s)'%('컴퓨터' if pc else '휴대폰'),i,(f['at']=='hero' and f['ph']>=120 or i in APP) and f['y']<=(3000 if pc else 3600),(f['at'],round(f['ph']),round(f['y'])))
            if pc:
                m('찾기 창이 있음',i,True);m('찾기 창 문구와 빈 칸',i,f['l']=='여러분이 필요한 앱 검색하면 찾아 드립니다' and f['v']=='');m('찾기 창 위에 다른 찾기 단추가 없음',i,not f['up'],f['up']);m('찾기 칸을 다른 것이 가리지 않음',i,f['hit'],f['wh']);m('찾기 창이 본문 폭을 채움',i,f['w']>=f['bw']-2,(f['w'],f['bw']));m('상품 10가지',i,len(f['p'])==10,len(f['p']))
                T=json.load(open(f'{B}ten/{i}.json',encoding='utf8'));z=[p for p in f['p'] if PR.get(p[0],[0,0,0])[::2]!=[p[1],p[2]]];m('상품 이름과 값이 표와 같음',i,not z and [p[0] for p in f['p']]==[x[0] for x in T],z[:1]);m('같은 상품이 두 번 나오지 않음',i,len({p[0] for p in f['p']})==len(f['p'])==len({p[1] for p in f['p']}))
                b=g.evaluate("""async()=>{const S=document.getElementById('gip-find').shadowRoot,B=[...S.querySelectorAll('.t button')],w=()=>new Promise(r=>setTimeout(r,20)),rd=()=>JSON.parse(localStorage.getItem('gpx-g-bag')||'[]');localStorage.removeItem('gpx-g-bag');dispatchEvent(new Event('pageshow'));B[0].click();B[1].click();await w();const a=rd(),n=S.getElementById('n').textContent,h=S.getElementById('kp').href,tt=+S.getElementById('kt').textContent.replace(/\\D/g,''),st=S.querySelectorAll('#ks li').length;localStorage.setItem('gpx-paid',JSON.stringify({o:'GPX-CART-'+'a'.repeat(24)+'-m0test00000000',t:1000,at:Date.now()}));dispatchEvent(new Event('pageshow'));const pd=!S.getElementById('kd').hidden&&/결제가 완료되었습니다/.test(S.getElementById('kdt').textContent);localStorage.removeItem('gpx-paid');S.getElementById('z').click();await w();const c=rd();localStorage.removeItem('gpx-g-bag');return[a,n,h,c,[B[0].dataset.id,B[1].dataset.id],tt,st,pd]}""")
                m('상품에 체크하면 담기고 수가 맞음',i,b[0]==b[4] and b[1]=='2',b[:2]);m('장바구니 칸의 합계와 순서 네 단계',i,b[5]==sum(PR[k][2] for k in b[4]) and b[6]==4,b[5:7]);m('결제 완료 표시',i,b[7] is True);m('결제하기 주소에 체크한 상품이 실림',i,re.search(r'\?(pick|add)='+','.join(b[4])+r'&h=\d+$',b[2]) is not None and ('pick=' in b[2])==('gipax.kr' in h[3].split('/')[2]),b[2]);m('되돌리기',i,b[3]==b[4][:1],b[3])
            else:m('휴대폰에서 상품 줄을 옆으로 밀 수 있음',i,f['sw']);m('휴대폰에서 누르는 칸 44px 이상',i,f['mh']>=43.5,f['mh'])
    if pc:
        try:c=g.evaluate(CLICK)
        except Exception as x:c={'inp':[],'btn':[] if 'context was destroyed' in str(x) or 'navigat' in str(x) else [str(x)[:80]]}
        c={k:[e for e in c.get(k) or [] if 'serviceWorker' not in e and 'fetch' not in e and 'Load failed' not in e and 'play()' not in e and 'NetworkError' not in e and 'ResizeObserver loop' not in e] for k in('inp','btn')};m('입력 칸에 글과 수를 넣어도 오류가 없음',i,not c['inp'],c['inp'][:1]);m('단추를 눌러도 오류가 없음',i,not c['btn'],c['btn'][:1])
    g.close()
s=rd(R+'/pay/gpx-shop.js');PR=json.JSONDecoder().raw_decode(s[s.index('GPXSHOP=')+8:])[0]
from playwright.sync_api import sync_playwright
if '--part' in sys.argv:   # 200곳을 나눠 연다
    k,n=map(int,sys.argv[sys.argv.index('--part')+1].split('/'))
    with sync_playwright() as p:
        br=p.chromium.launch()
        for w,hh in((1280,800),(390,844)):
            for a in range(k+1,201,n*25):   # 메모리를 아끼려고 25곳마다 새 창
                x=br.new_context(viewport={'width':w,'height':hh},locale='ko-KR',service_workers='block',permissions=['clipboard-read','clipboard-write']);x.route('**/*',serve)
                for i in range(a,min(201,a+n*25),n):
                    try:one(x,i,w)
                    except Exception as e:m('열림',i,False,'점검이 멈춤 '+str(e)[:80])
                x.close()
        br.close()
    json.dump([BAD,SEEN],open(f'/tmp/home200_{k}.json','w'),ensure_ascii=False);sys.exit()
CPU=min(4,os.cpu_count() or 2)
for k in range(CPU):
    if os.path.exists(f'/tmp/home200_{k}.json') and '--keep' not in sys.argv:os.remove(f'/tmp/home200_{k}.json')
if '--keep' not in sys.argv:
    q=[subprocess.Popen([sys.executable,os.path.abspath(__file__),'--part',f'{k}/{CPU}']) for k in range(CPU)];[x.wait() for x in q]
for k in range(CPU):
    b,s=json.load(open(f'/tmp/home200_{k}.json'));[BAD[n].extend(v) for n,v in b.items()];SEEN.update(s)
CK=[]
def c(n,ok,why=''):CK.append([n,1 if ok else 0,'' if ok else str(why)[:600]])
for n in PER:c('홈 200곳: '+n,not BAD[n] and SEEN[n]==(200-len(SKIP) if '데스크' in n else 200-len(SKIP)-len(OWN) if re.search('찾기|상품|담|장바구니|되돌리기|44px|결제',n) else 200),f"{len(BAD[n])}곳: "+' / '.join(BAD[n][:6]) if BAD[n] else f'본 홈 {SEEN[n]}곳')
# 자료 10
F=json.loads(rd(B+'gip-find.json'));T=[json.loads(rd(f'{B}ten/{i}.json')) for i in range(201)];fj={p[0]:p for p in json.loads(rd(R+'/200/find.json'))['p'] if p[3]>0};aa=json.loads(rd(R+'/global/all-apps.json'))
c('자료: 홈 200곳',len(H)==200 and len({h[3] for h in H})==200);c('자료: 찾기에 앱이 모두 들어 있음',len(F['a'])==sum(len(x[2]) for x in aa['g']));c('자료: 찾기에 홈 200곳이 모두 들어 있음',[x[0] for x in F['h']]==[h[0] for h in H]);c('자료: 찾기에 상품이 모두 들어 있음',{p[0] for p in F['p']}==set(fj));z=[p[0] for p in F['p'] if fj[p[0]][3]!=p[3]];c('자료: 찾기의 값이 상품표와 같음',not z,z[:4]);z=[k for k,v in PR.items() if k not in fj or fj[k][3]!=v[2]];c('자료: 장바구니의 값이 상품표와 같음',not z and set(PR)==set(fj),z[:4]);z=[i for i,x in enumerate(T) if len(x)!=10 or any(p[0] not in fj or p[3]!=fj[p[0]][3] for p in x)];c('자료: 홈마다 상품 10가지',not z,z[:5]);z=[(i,x[4]) for i,v in enumerate(T) for x in v if x[5] and x[4]!=H[i-1][0]];c('자료: 자기 상품과 함께 쓰는 상품을 바르게 구분',not z,z[:3])
z=[x[2] for x in F['a'] if x[2].startswith('/') and loc('https://www.gipax.kr'+x[2].split('#')[0].split('?')[0])==''];c('자료: 찾기에 나오는 앱 주소가 모두 있음',not z,z[:4]);c('자료: 저장된 스크립트 문법',all(subprocess.run(['node','--check',f],capture_output=True).returncode==0 for f in(B+'gip-find.js',B+'gip-desk200.js',R+'/pay/gpx-shop.js',R+'/global/cart.js')))
# 찾기 12, 장바구니와 결제 28, 서버 10, 실제 주소 2
def E(n,f):
    try:r=f();ok,why=r if isinstance(r,tuple) else (r,'')
    except Exception as x:ok,why=False,'시험이 멈춤: '+str(x).split('\n')[0]
    c(n,ok,why)
TOSS="window.TossPayments=function(k){return{payment:function(){return{requestPayment:function(q){window.__q=q;return Promise.resolve()}}}}};window.TossPayments.ANONYMOUS='A';";CT='https://www.gipax.kr/global/cart/';JS='application/javascript';PJ=rd(R+'/pay/products.js')
with sync_playwright() as p:
    br=p.chromium.launch()
    def ctx(w=1280,h=900):x=br.new_context(viewport={'width':w,'height':h},locale='ko-KR',service_workers='block');x.route('**/*',serve);x.route('**/js.tosspayments.com/**',lambda o:o.fulfill(content_type=JS,body=TOSS));return x
    x=ctx();g=x.new_page();g.goto('https://www.gipax.kr/annual/');S=g.locator('#gip-find');S.locator('.t li').first.wait_for(timeout=15000)
    def find(q):
        S.locator('#q').fill(q);g.wait_for_function("q=>/찾은 결과|맞는 것이/.test(document.getElementById('gip-find').shadowRoot.getElementById('s').textContent)&&document.getElementById('gip-find').shadowRoot.getElementById('s').textContent.includes(q)",arg=q,timeout=20000);return S.locator('#s').inner_text(),S.locator('#r').inner_text() if S.locator('#r').is_visible() else ''
    E('찾기: ‘월급’으로 앱',lambda:'앱' in find('월급')[1] and S.locator('#r a.x').count()>4);E('찾기: ‘근로계약서’로 상품과 값',lambda:S.locator('#r [data-id]').count()>0 if '원' in find('근로계약서')[1] else False);E('찾기: ‘세무도움’으로 홈',lambda:'세무도움' in find('세무도움')[1]);E('찾기: 두 낱말',lambda:'찾은 결과' in find('연차 계산')[0]);E('찾기: 없는 말',lambda:'맞는 것이 없습니다' in find('쀍쀍')[0]);E('찾기: 코드를 넣어도 실행되지 않음',lambda:(find('<img src=x onerror=window.__z=1>'),g.evaluate('window.__z')is None)[1])
    def e1():find('근로계약서');S.locator('#r [data-id]').first.click();return len(g.evaluate("JSON.parse(localStorage.getItem('gpx-g-bag')||'[]')"))==1
    E('찾기: 찾은 상품을 바로 담음',e1)
    def e2():S.locator('#q').fill('');g.wait_for_timeout(400);return not S.locator('#r').is_visible() and S.locator('#s').inner_text()==''
    E('찾기: 지우면 닫힘',e2);E('찾기: 엔터로 찾음',lambda:(S.locator('#q').fill('퇴직금'),S.locator('#q').press('Enter'),g.wait_for_timeout(900),g.url.rstrip('/')=='https://www.gipax.kr/annual' and '퇴직금' in S.locator('#s').inner_text())[-1])
    E('찾기: 모두 보기 주소',lambda:(find('월급'),(S.locator('#r .al').first.get_attribute('href') or '').startswith('https://www.gipax.kr/global/?q='))[1])
    def e3():y=ctx();y.route('**/gip-find.json*',lambda o:o.abort());q=y.new_page();q.goto('https://www.gipax.kr/annual/');k=q.locator('#gip-find');k.locator('#q').fill('월급');q.wait_for_timeout(1500);r='불러오지 못했습니다' in k.locator('#s').inner_text();y.close();return r
    E('찾기: 목록을 못 받으면 알려 줌',e3)
    def e4():y=ctx();y.route('**/ten/*.json*',lambda o:o.abort());q=y.new_page();q.goto('https://www.gipax.kr/annual/');k=q.locator('#gip-find');k.locator('#q').wait_for();q.wait_for_timeout(700);r=k.locator('#q').is_visible() and not k.locator('#t').is_visible();y.close();return r
    E('찾기: 상품을 못 받아도 찾기는 됨',e4);x.close()
    A3=['FXG-MONTH','INSA-KIT','G-JP-03'];price=lambda i:PR[i][2] if i in PR else GP[i];GP=json.loads(subprocess.run(['node','-e',"require('./pay/gpx-global.js');console.log(JSON.stringify(Object.fromEntries(GPXGLOBAL.common().concat(GPXGLOBAL.nation('jp')).map(x=>[x.id,x.price]))))"],cwd=R,capture_output=True,text=True).stdout);won=lambda s:int(re.sub(r'\D','',s) or 0)
    x=ctx();g=x.new_page();er=[];g.on('pageerror',lambda e:er.append(str(e)[:100]));bag=lambda q=None:(q or g).evaluate("JSON.parse(localStorage.getItem('gpx-g-bag')||'[]')");T1=lambda i,q=None:won((q or g).inner_text('#c%d'%i))
    def put(a,q=None):q=q or g;q.goto(CT);q.evaluate("a=>localStorage.setItem('gpx-g-bag',a)",json.dumps(a));q.reload();q.wait_for_timeout(250)
    def f0():
        y=ctx();q=y.new_page();q.goto('https://matgimai.com/');k=q.locator('#gip-find');k.locator('.t li').first.wait_for(timeout=15000);k.locator('.t button').nth(0).click();k.locator('.t button').nth(1).click();ids=k.locator('.t button').evaluate_all('b=>b.slice(0,2).map(x=>x.dataset.id)');k.locator('#kp').click();q.wait_for_url('**/global/cart/**');q.wait_for_timeout(500);r=(bag(q)==ids and 'add=' not in q.url and q.get_attribute('#bk','href')=='https://matgimai.com/',(bag(q),q.url));q.goto('https://matgimai.com/');q.wait_for_timeout(300);z=bag(q);y.close();return r[0] and z==[],(r[1],z)
    E('장바구니: 다른 주소의 홈에서 담아 넘어옴',f0);g.goto(CT+'?add=INSA-KIT,NOPE-1,%3Cb%3E');g.wait_for_timeout(300);E('장바구니: 주소에 넣은 없는 상품은 버림',lambda:(bag()==['INSA-KIT'],bag()));E('장바구니: 담은 뒤 주소를 깨끗이 지움',lambda:g.url==CT);put(A3);N=sum(map(price,A3))
    E('장바구니: 국내와 해외 상품을 함께 담음',lambda:g.locator('#cl li').count()==3);E('장바구니: 상품마다 값',lambda:[won(t) for t in g.locator('#cl strong').all_inner_texts()]==[price(i) for i in A3]);E('장바구니: 합계',lambda:T1(3)==N);E('장바구니: 공급가와 부가세를 더하면 합계',lambda:T1(1)+T1(2)==N and abs(T1(2)*10-T1(1))<=30);E('장바구니: 어느 홈 상품인지 표시',lambda:PR['FXG-MONTH'][3] in g.inner_text('#cl'))
    E('장바구니: 표시를 끄면 빠짐',lambda:(g.locator('#cl input').first.uncheck(),T1(3)==N-price('FXG-MONTH'))[1]);E('장바구니: 모두 표시',lambda:(g.check('#ca'),T1(3)==N)[1]);E('장바구니: 모두 끄면 주문 단추 잠김',lambda:(g.uncheck('#ca'),g.is_disabled('#cb'))[1]);E('장바구니: 빼기',lambda:(g.check('#ca'),g.locator('.rm').first.click(),bag()==A3[1:])[2]);E('장바구니: 다시 열어도 남음',lambda:(g.reload(),g.wait_for_timeout(250),g.locator('#cl li').count()==2)[2])
    E('장바구니: 이름, 메일, 동의 확인',lambda:(SENT.clear(),g.click('#cb'),'이름' in g.inner_text('#co'),g.fill('#on','매일 시험'),g.fill('#oe','x@'),g.click('#cb'),'이메일' in g.inner_text('#co'),g.fill('#oe','test@example.com'),g.click('#cb'),'동의' in g.inner_text('#co') and not SENT)[-1])
    def f1():FAIL[0]=True;g.check('#oa');g.click('#cb');g.wait_for_timeout(500);FAIL[0]=False;return '보내지 못했습니다' in g.inner_text('#co') and bag()==A3[1:]
    E('장바구니: 못 보내면 지우지 않음',f1);E('장바구니: 주문 요청이 접수됨',lambda:(SENT.clear(),g.click('#cb'),g.wait_for_timeout(600),any('script.google.com' in u for u in SENT) and bag()==[] and '받았습니다' in g.inner_text('#cd'))[-1]);E('장바구니: 오류 없음',lambda:(not er,er));x.close()
    def shop(key=1,cart=1,rel=('INSA-KIT','FXG-MONTH'),a=('INSA-KIT','FXG-MONTH')):
        y=ctx();b=re.sub(r"clientKey: '[^']*'","clientKey: 'mock'" if key else "clientKey: ''",PJ,count=1);b=re.sub(r"confirmUrl: '[^']*'","confirmUrl: 'https://www.gipax.kr/mock'",b,count=1);y.route('**/pay/products.js*',lambda o:o.fulfill(content_type=JS,body=b));y.route('**/pay/release.js*',lambda o:o.fulfill(content_type=JS,body='window.GIPAX_OK='+json.dumps({'ok':list(rel)})));y.route('**/pay/cart-ok.js*',lambda o:o.fulfill(content_type=JS,body='window.GIPAX_CART={"ok":%s}'%('true' if cart else 'false')));q=y.new_page();put(list(a),q);return y,q
    def pay(**k):y,q=shop(**k);r='결제하기' in q.inner_text('#cb');y.close();return r
    E('결제: 열쇠가 없으면 잠김',lambda:not pay(key=0));E('결제: 매일 검증을 통과하지 않으면 잠김',lambda:not pay(cart=0));E('결제: 출고 검사를 통과하지 않은 상품이 있으면 잠김',lambda:not pay(rel=('INSA-KIT',)));E('결제: 이용권 상품과 주문 제작 상품은 바로 결제하지 않음',lambda:not pay(a=('INSA-KIT','G-JP-03')) and not pay(a=('UNIV-P001',)))
    y,q=shop();E('결제: 조건이 맞으면 결제 단추',lambda:q.inner_text('#cb').startswith(f"{price('INSA-KIT')+price('FXG-MONTH'):,}원") and q.is_visible('#pm'))
    def f2():q.fill('#on','시험');q.fill('#oe','a@b.co');q.check('#oa');q.click('#cb');q.wait_for_function('window.__q',timeout=5000);w=q.evaluate('window.__q');return w['amount']['value']==price('INSA-KIT')+price('FXG-MONTH') and w['orderId'].startswith('GPX-CART-'),w
    E('결제: 결제창 금액과 주문번호',f2);E('결제: 계좌이체를 고를 수 있음',lambda:(q.check('[value=TRANSFER]'),q.evaluate('window.__q=0'),q.click('#cb'),q.wait_for_function('window.__q',timeout=5000),q.evaluate('window.__q.method')=='TRANSFER')[-1]);y.close()
    y=ctx(320,700);q=y.new_page();put(A3,q);E('장바구니: 320px에서 넘치지 않음',lambda:q.evaluate('document.documentElement.scrollWidth-innerWidth')<=0);q.set_viewport_size({'width':390,'height':800});E('장바구니: 390px에서 넘치지 않음',lambda:q.evaluate('document.documentElement.scrollWidth-innerWidth')<=0);E('장바구니: 20개까지만 주문',lambda:(put(list(PR)[:30],q),q.locator('#cl li').count()==20)[1]);y.close()
    def done(st,body):
        y,q=shop();y.route('**/mock',lambda o:o.fulfill(status=st,content_type='application/json',body=json.dumps(body)));o='GPX-CART-'+'a'*24+'-m0test00000000';n=price('INSA-KIT');q.evaluate("a=>sessionStorage.setItem('gpx_order',JSON.stringify(a))",{'orderId':o,'name':'x','price':n,'items':['INSA-KIT']});q.goto(f'https://www.gipax.kr/pay/success.html?paymentKey=k&orderId={o}&amount={n}');q.wait_for_timeout(900);r=q.inner_text('#h'),bag(q),q.locator('#dlb button:visible').count();y.close();return r
    E('결제: 끝나면 산 상품만 빠지고 내려받기가 나옴',lambda:(lambda r:('완료' in r[0] and r[1]==['FXG-MONTH'] and r[2]==1,r))(done(200,{'status':'DONE','method':'카드','dls':[{'code':'INSA-KIT','key':'k','file':'f'}]})));E('결제: 승인이 거절되면 완료라고 하지 않음',lambda:(lambda r:('완료' not in r[0] and len(r[1])==2,r))(done(400,{'message':'거절'})));br.close()
d=json.loads(subprocess.run(['node','ops/release100/server_test.mjs'],cwd=R,capture_output=True,text=True,timeout=300).stdout.strip().split('\n')[-1]);ct=d['ct']
for n,v in(('판매 상품 모두 정상 결제',d['good']),('값을 바꾼 주문을 막음',d['tamper']),('검사를 통과하지 않은 상품을 막음',d['gate']),('같은 주문을 두 번 받지 않음',d['replay']),('파일 열쇠',d['dlkey']),('장바구니 합계 검증',ct['good'] and ct['low']),('장바구니 바꿔치기 막음',ct['swap'] and ct['redlswap']),('장바구니 취소 주문',ct['cancel']),('장바구니 출고 검사',ct['gate'] and ct['blind'])):c('결제 서버: '+n,v is True)
at=NOW().strftime('%Y-%m-%d %H:%M')
def live(us):
    z=[]
    for u,f in us:
        try:b=urllib.request.urlopen(urllib.request.Request(u+('&' if '?' in u else '?')+'t='+at.replace(' ','').replace(':',''),headers={'User-Agent':'Mozilla/5.0 gip-check'}),timeout=30).read()
        except Exception as x:z.append((u,str(x)[:50]));continue
        if f and b!=open(f,'rb').read():z.append((u,'저장소와 다름'))
    return z
z=live([('https://baroapp.kr/shared/'+n,B+n) for n in('gip-find.js','gip-desk200.js','gip-find.json','ten/1.json')]+[(CT,R+'/global/cart/index.html'),('https://www.gipax.kr/pay/gpx-shop.js',R+'/pay/gpx-shop.js')]) if LIVE else [];c('실제 주소: 찾기 창, 상품, 장바구니가 저장소와 같음',not z,z)
z=live([(quote(h[3].split('#')[0],safe=':/?=&%'),None) for h in H]) if LIVE else [];c('실제 주소: 홈 200곳이 모두 열림',not z,z[:5])
print('항목',len(CK))
assert len(CK)==100,len(CK)
bad=[(i,n,w) for i,(n,k,w) in enumerate(CK,1) if not k];json.dump({'at':at,'live':LIVE,'pass':100-len(bad),'fail':[{'no':i,'item':n,'why':w} for i,n,w in bad],'skip':list(SKIP.values()),'items':[[n,k] for n,k,_ in CK]},open(OUT+'/result.json','w',encoding='utf8'),ensure_ascii=False,indent=0)
sg=OUT+'/sign.json'
if bad:json.dump({'ok':False,'at':at},open(sg,'w'))
if any(re.match('자료|장바구니|결제',n) for _,n,_ in bad):   # 돈과 닿은 항목이 틀리면 장바구니 결제도 잠근다
    open(R+'/pay/cart-ok.js','w',encoding='utf8').write('window.GIPAX_CART='+json.dumps({'ok':False,'at':at})+';\n');json.dump({'ok':False,'at':at},open(R+'/ops/cart100/today/sign.json','w'))
print(f'국내 홈 200 매일 검증 {at}: {100-len(bad)}/100');[print(' ',*b) for b in bad]
