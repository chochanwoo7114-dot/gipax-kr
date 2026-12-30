"""브라우저로 여는 항목. 실제 주소를 저장소 파일로 바꿔치기해 연다. 바깥으로는 아무것도 보내지 않는다."""
import os,mimetypes,json,sys,time
JS=r"""(W)=>{const q=s=>[...document.querySelectorAll(s)],R=document.documentElement,B=document.body,O={};
const vis=e=>{const r=e.getBoundingClientRect(),c=getComputedStyle(e);return r.width>0&&r.height>0&&c.visibility!=='hidden'&&+c.opacity>.05&&(!e.checkVisibility||e.checkVisibility())};
const nm=e=>(e.tagName.toLowerCase()+(e.id?'#'+e.id:'')+(typeof e.className==='string'&&e.className?'.'+e.className.trim().split(/\s+/)[0]:'')+' '+(e.textContent||'').trim().slice(0,14));
const clip=e=>{for(let p=e.parentElement;p&&p!==B;p=p.parentElement)if(getComputedStyle(p).overflowX!=='visible')return true;return false};
const sw=Math.max(R.scrollWidth,B.scrollWidth);O.over=sw>W+1?sw+' '+q('body *').filter(e=>e.getBoundingClientRect().right>W+1&&getComputedStyle(e).position!=='fixed'&&!clip(e)).slice(0,2).map(nm).join('|'):'';
if(W===320)return O;
const txt=(B.innerText||'');O.text=txt.replace(/\s/g,'').length;const h=q('h1').find(vis);O.h1=h?h.innerText.trim().length:0;O.h1y=h?Math.round(h.getBoundingClientRect().top+scrollY):-1;
O.bad=[...new Set((txt.match(/[^\n]{0,14}(\bNaN\b|\bundefined\b|\[object Object\]|\bInfinity\b)[^\n]{0,14}/g)||[]))].filter(x=>!/오류|뜻|예:|표시|글자/.test(x)).slice(0,2);
if(W>800)return O;
O.anchor=[...new Set(q('a[href^="#"]').map(a=>{try{return decodeURIComponent(a.getAttribute('href').slice(1))}catch(e){return''}}).filter(h=>h&&!/^([!/]|lang-|top$)/.test(h)&&!/[=&]/.test(h)&&!document.getElementById(h)&&!document.getElementsByName(h)[0]))].slice(0,3);
const name=e=>(e.innerText||e.textContent||'').trim()||e.getAttribute('aria-label')||e.title||e.querySelector('img[alt]:not([alt=""]),svg[aria-label],svg title');
O.btn=q('button,a[href]').filter(e=>vis(e)&&!name(e)&&e.getAttribute('aria-hidden')!=='true').slice(0,3).map(nm);
O.lab=q('input,select,textarea').filter(e=>!/hidden|submit|button|image/.test(e.type)&&vis(e)&&!(e.labels&&e.labels.length)&&!e.getAttribute('aria-label')&&!e.getAttribute('aria-labelledby')&&!e.title).slice(0,3).map(nm);
const rgb=s=>{const m=s.match(/[\d.]+/g);if(!m)return[0,0,0,0];const v=m.map(Number);return /^color\(srgb/.test(s)?[v[0]*255,v[1]*255,v[2]*255,...v.slice(3)]:v},L=c=>{const f=c.slice(0,3).map(v=>{v/=255;return v<=.03928?v/12.92:((v+.055)/1.055)**2.4});return .2126*f[0]+.7152*f[1]+.0722*f[2]};
const low=[];let tiny=[],lh=[];for(const e of q('p,li,td,th,h1,h2,h3,h4,button,a,label,span,b,small,dd,dt')){if(![...e.childNodes].some(n=>n.nodeType===3&&n.data.trim().length>1)||!vis(e)||e.disabled||getComputedStyle(e).pointerEvents==='none'||e.closest('[aria-hidden=true],svg,[disabled],.skip'))continue;const c=getComputedStyle(e),z=parseFloat(c.fontSize);
if(e.tagName==='P'&&e.innerText.trim().length>24){if(z<13.9)tiny.push(nm(e)+' '+z.toFixed(1));const l=parseFloat(c.lineHeight);if(e.getBoundingClientRect().height>z*2.2&&l&&l/z<1.39)lh.push(nm(e)+' '+(l/z).toFixed(2))}
if(low.length>5||c.position==='absolute')continue;let bg=null,no=false;for(let p=e;p;p=p.parentElement){const s=getComputedStyle(p);if(s.backgroundImage!=='none'||+s.opacity<1||s.mixBlendMode!=='normal'){no=true;break}const b=rgb(s.backgroundColor);if(b.length<4||b[3]>.98){bg=b;break}if(b[3]>0){no=true;break}if(s.position==='absolute'||s.position==='fixed'){no=true;break}}
if(no)continue;bg=bg||[255,255,255];const f=rgb(c.color);if(f.length>3&&f[3]<1)continue;const a=L(f),b=L(bg),r=(Math.max(a,b)+.05)/(Math.min(a,b)+.05),big=z>=24||z>=18.6&&+c.fontWeight>=700;if(r<(big?3:4.5)-.05)low.push(nm(e)+' '+r.toFixed(2))}
O.low=low.slice(0,3);O.tiny=[...new Set(tiny)].slice(0,4);O.lh=lh.slice(0,2);
const bx=q('button,input[type=submit],select,summary').filter(e=>vis(e)&&!e.disabled),sz=e=>nm(e)+' '+Math.round(e.getBoundingClientRect().width)+'x'+Math.round(e.getBoundingClientRect().height);
O.s24=bx.filter(e=>{const r=e.getBoundingClientRect();return r.height<24||r.width<24}).slice(0,3).map(sz);O.nb=bx.length;
const act=q('main button,main select,main input[type=submit],main .btn,main .cta').filter(e=>vis(e)&&!e.disabled);O.na=act.length;O.s40=act.filter(e=>e.getBoundingClientRect().height<39.5).slice(0,3).map(sz);
const inp=q('input,select,textarea').filter(e=>!/hidden|checkbox|radio|range|color|submit|button|file/.test(e.type)&&vis(e));O.ni=inp.length;O.f16=inp.filter(e=>parseFloat(getComputedStyle(e).fontSize)<15.9).slice(0,2).map(e=>nm(e)+' '+getComputedStyle(e).fontSize);
O.dom=q('*').length;O.cls=window.__cls||0;O.first=q('button,a[href],input,select,textarea').some(e=>{const r=e.getBoundingClientRect();return vis(e)&&r.top>=0&&r.top<844&&!e.closest('header,nav,.skip')&&r.height>20})||q('#gip-find').some(e=>{const r=e.getBoundingClientRect();return r.top<600&&r.height>100});
const id={};q('[id]').forEach(e=>id[e.id]=(id[e.id]||0)+1);O.dup=Object.keys(id).filter(k=>k&&id[k]>1).slice(0,3);
O.cookie=document.cookie.slice(0,60);O.ls=Object.keys(localStorage).filter(k=>/01[016789]-?\d{3,4}-?\d{4}|@[\w-]+\.\w/.test(localStorage[k])).slice(0,2);
let cov=0;q('body *').filter(e=>getComputedStyle(e).position==='fixed'&&vis(e)&&getComputedStyle(e).pointerEvents!=='none').forEach(e=>{const r=e.getBoundingClientRect();if(e.parentElement.closest('[style*=fixed]'))return;cov+=Math.max(0,Math.min(r.right,innerWidth)-Math.max(r.left,0))*Math.max(0,Math.min(r.bottom,innerHeight)-Math.max(r.top,0))});O.cov=cov/(innerWidth*innerHeight);
O.img=q('img').filter(i=>i.complete&&!i.naturalWidth&&i.getAttribute('src')&&!/^https?:\/\/(?!([\w.]*gipax|baroapp|intelcore|matgimai|bizauto|bojo24))/.test(i.src)).slice(0,2).map(i=>i.src.slice(-40));
O.help=!!q('a[href^="tel:"],a[href^="mailto:"],[data-gip-bug],#gip-desk,#gip-bug,[id^=gip-bug]').length||/02-783|문의|고객센터|신고|contact|support/i.test(txt);return O}"""
ACT=r"""async()=>{const er=[];addEventListener('error',e=>er.push(String(e.message).slice(0,90)));addEventListener('unhandledrejection',e=>er.push(String(e.reason).slice(0,90)));window.print=()=>{};Element.prototype.requestFullscreen=async()=>{};window.open=()=>null;window.confirm=()=>false;window.alert=()=>{};window.prompt=()=>null;HTMLAnchorElement.prototype.click=function(){};
addEventListener('submit',e=>e.preventDefault(),true);addEventListener('click',e=>{if(e.target.closest&&e.target.closest('a[href]'))e.preventDefault()},true);const vis=e=>e.offsetParent!==null&&e.getBoundingClientRect().width>0,q=s=>[...document.querySelectorAll(s)];
q('main select').slice(0,8).forEach(s=>{if(s.options.length>1){s.selectedIndex=s.options.length-1;s.dispatchEvent(new Event('change',{bubbles:true}))}});
const ni=q('main input[type=number],main input[inputmode]').filter(vis).slice(0,10);for(const v of['','0','99999999'])ni.forEach(i=>{i.value=v;i.dispatchEvent(new Event('input',{bubbles:true}));i.dispatchEvent(new Event('change',{bubbles:true}))});
let n=0;for(const b of q('main button').filter(e=>vis(e)&&!e.disabled).slice(0,12)){if(/삭제|지우|초기화|보내기|신청|접수|결제|구매|제출|카메라|녹음|마이크|위치/.test(b.innerText))continue;try{b.click();n++}catch(e){er.push(String(e).slice(0,90))}await new Promise(r=>setTimeout(r,8))}
await new Promise(r=>setTimeout(r,120));const bad=[...new Set((document.body.innerText.match(/[^\n]{0,14}(\bNaN\b|\bundefined\b|\[object Object\]|\bInfinity\b)[^\n]{0,14}/g)||[]))].filter(x=>!/오류|뜻|예:|표시|글자/.test(x)).slice(0,2);return{er:er.slice(0,2),bad,n,ni:ni.length+q('main select').length}}"""
INIT="window.__cls=0;try{new PerformanceObserver(l=>{for(const e of l.getEntries())if(!e.hadRecentInput){window.__cls+=e.value;(window.__sh=window.__sh||[]).push([e.value,e.sources.slice(0,3).map(s=>s.node?((s.node.tagName||'#t')+(s.node.id?'#'+s.node.id:'')+'.'+String(s.node.className||'').split(' ')[0]+' '+Math.round(s.previousRect.y)+'>'+Math.round(s.currentRect.y)):'').join(',')])}}).observe({type:'layout-shift',buffered:true})}catch(e){}"
def run(rows,k,n,loc):
    from playwright.sync_api import sync_playwright
    todo=[x for i,x in enumerate(rows) if i%n==k-1];C={};t0=time.time()
    with sync_playwright() as pw:
        b=pw.chromium.launch()
        for j,(u,O,W,_) in enumerate(todo):
            for k2 in range(3):   # 브라우저가 멈춘 것이면 새로 켜서 다시 잰다. 세 번 모두 못 열면 틀린 것으로 적는다
                try:one(b,u,O,W,loc,C);O.pop(30) if W.pop(30,'').startswith('열지 못함') and 30 in O and not O[30] else 0;break
                except Exception as e:
                    O[30]=False;W[30]='열지 못함 '+str(e)[:60]
                    try:b.close()
                    except Exception:pass
                    b=pw.chromium.launch()
            if j%100==99:print(j+1,len(todo),round(time.time()-t0),file=sys.stderr,flush=True)
        b.close()
SHIFT="(window.__sh||[]).sort((a,b)=>b[0]-a[0]).slice(0,2).map(x=>x[0].toFixed(2)+' '+x[1]).join(' / ')"
def one(b,u,O,W,loc,C):
    def c(i,ok,why=''):
        O[i]=bool(ok)
        if not ok:W[i]=(why if isinstance(why,str) else ' / '.join(map(str,why)) if isinstance(why,(list,tuple)) else str(why))[:170]
    cx=b.new_context(viewport={'width':390,'height':844},service_workers='block',locale='ko-KR');cx.add_init_script(INIT);cx.grant_permissions(['clipboard-read','clipboard-write']);got=set();sent=[];miss=[];size=[0];dlg=[]
    def serve(o):
        r=o.request;x=r.url
        if x.startswith(('data:','blob:')):return o.fallback()
        if r.method!='GET':sent.append(x);return o.abort()
        f=loc(x)
        if f is None:return o.abort()
        if f=='':miss.append(x);return o.fulfill(status=404,body='')
        if f not in C:
            if len(C)>4000:C.clear()
            C[f]=open(f,'rb').read()
        if x.split('#')[0] not in got:got.add(x.split('#')[0]);size[0]+=len(C[f])   # 같은 주소는 브라우저가 한 번만 받는다
        o.fulfill(status=200,body=C[f],content_type=(mimetypes.guess_type(f)[0] or 'text/html')+('; charset=utf-8' if f.endswith(('.html','.js','.json','.css','.svg')) else ''),headers={'Access-Control-Allow-Origin':'*'})
    cx.route('**/*',serve);g=cx.new_page();er=[];g.on('pageerror',lambda e:'Service worker is disabled because the context is sandboxed' in str(e) or er.append(str(e)[:110]));g.on('dialog',lambda d:(dlg.append(d.message[:40]),d.dismiss()))
    try:
        t=time.time();g.goto(u,wait_until='load',timeout=25000);el=time.time()-t;g.wait_for_timeout(450)
        X=g.evaluate(JS,390)
        if X['h1']<2 or X['over']:g.wait_for_timeout(1200);X=g.evaluate(JS,390)   # 화면이 자리 잡은 뒤 다시 잰다
        e0=list(er);c(51,not e0,e0[:2]);c(82,el<=1.5,'%.1f초'%el);c(84,size[0]<=2e6,'%dKB'%(size[0]//1024));c(58,not miss,[x.split('/',3)[-1] for x in miss[:2]]);c(89,not dlg,dlg);c(90,not sent,sent[:2])
        fr='/embed' in u;c(6,X['h1']>=2 or fr,'안 보임');c(86,0<=X['h1y']<844 or fr,X['h1y']);c(30,X['text']>=80,X['text']);c(28,not X['anchor'],X['anchor']);c(56,not X['over'],X['over']);c(53,not X['bad'],X['bad'])
        if X['nb']:c(76,not X['s24'],X['s24'])
        if X['na']:c(77,not X['s40'],X['s40'])
        if X['ni']:c(60,not X['lab'],X['lab']);c(78,not X['f16'],X['f16'])
        c(59,not X['btn'],X['btn']);c(75,not X['low'],X['low']);c(79,not X['tiny'],X['tiny']);c(80,not X['lh'],X['lh']);c(81,X['cls']<=.1,'%.2f '%X['cls']+(g.evaluate(SHIFT) if X['cls']>.1 else ''));c(83,X['dom']<=3000,X['dom']);c(85,X['first'],'첫 화면에 없음')
        c(88,not X['dup'],X['dup']);c(91,not X['cookie'],X['cookie']);c(92,not X['ls'],X['ls']);c(97,X['cov']<=.35,'%d%%'%(X['cov']*100));c(98,not X['img'],X['img']);c(100,X['help'],'없음')
        g.keyboard.press('Tab');g.keyboard.press('Tab');F=g.evaluate("()=>{let e=document.activeElement;while(e&&e.shadowRoot&&e.shadowRoot.activeElement)e=e.shadowRoot.activeElement;if(!e||e===document.body)return 'x';const c=getComputedStyle(e);return (c.outlineStyle!=='none'&&parseFloat(c.outlineWidth)>0)||c.boxShadow!=='none'?'':e.tagName+'.'+e.className}")
        if F!='x':c(29,not F,F)
        g.evaluate("document.documentElement.style.fontSize='125%'");o=g.evaluate(JS.split('if(W===320)')[0]+'return O}',390);c(95,not o['over'],o['over']);g.evaluate("document.documentElement.style.fontSize=''")
        g.emulate_media(media='print');h=g.evaluate("()=>(document.body.innerText||'').replace(/\\s/g,'').length");d=g.evaluate("()=>{const e=document.querySelector('#doc');if(!e)return 0;const n=e.textContent.replace(/\\s/g,'').length;return n>=20&&e.innerText.replace(/\\s/g,'').length===n&&e.getBoundingClientRect().height>10?n:0}");c(96,h>=60 or d>0,h)   # 문자나 표지판처럼 짧은 글은 쓴 글이 한 글자도 빠지지 않고 인쇄되면 통과;g.emulate_media(media='screen')
        g.set_viewport_size({'width':320,'height':640});g.wait_for_timeout(60);o=g.evaluate(JS,320);c(55,not o['over'],o['over'])
        
        try:A=g.evaluate(ACT)
        except Exception as x:
            if 'context was destroyed' not in str(x):raise
            A={'n':0,'ni':0}   # 단추가 다른 화면으로 옮긴 곳
        if A['n']:c(87,not A['er'],A['er'])
        if A['ni']:c(54,not A['bad'],A['bad'])
        er.clear();g.set_viewport_size({'width':1280,'height':900});g.goto(u,wait_until='load',timeout=25000);g.wait_for_timeout(250);X=g.evaluate(JS,1280);c(52,not er,er[:2]);c(93,not er,er[:2]);c(57,not X['over'],X['over'])
    finally:cx.close()
