"""박스 검사: 모든 홈과 앱을 컴퓨터(1280)와 휴대폰(390) 화면으로 열어
박스끼리 겹침, 떠 있는 단추끼리 겹침, 글자끼리 겹침, 큰 박스 사이 간격(1.5cm=57픽셀), 잘린 글, 모든 단추의 반응을 잰다.
python3 ops/top100/box.py [--only 주소] [--part 1/10] [--n 최대장수]   바깥으로는 아무것도 보내지 않는다"""
import os,sys,json,time,mimetypes,datetime
HERE=os.path.dirname(os.path.abspath(__file__));sys.path.insert(0,HERE);import q100
JS=r"""()=>{const W=innerWidth,B=document.body,O={box:[],fix:[],txt:[],gap:[],cut:[]};
const vis=e=>e.checkVisibility({opacityProperty:true,visibilityProperty:true,contentVisibilityAuto:false});
const nm=e=>(e.tagName.toLowerCase()+(e.id?'#'+e.id:'')+(typeof e.className==='string'&&e.className?'.'+e.className.trim().split(/\s+/)[0]:'')+' '+(e.innerText||'').trim().replace(/\s+/g,' ').slice(0,18)).trim();
const CC=new Map(),cs=e=>{let c=CC.get(e);if(!c)CC.set(e,c=getComputedStyle(e));return c};
const clip=(e,r)=>{let a={l:r.left,t:r.top,r:r.right,b:r.bottom};for(let p=e.parentElement;p&&p!==B;p=p.parentElement){const c=cs(p);if(c.overflowX!=='visible'||c.overflowY!=='visible'){const q=p.getBoundingClientRect();a.l=Math.max(a.l,q.left);a.r=Math.min(a.r,q.right);a.t=Math.max(a.t,q.top);a.b=Math.min(a.b,q.bottom)}if(c.position==='fixed')break}return a};
const out=e=>{for(let p=e;p&&p!==B;p=p.parentElement){const c=cs(p);if(/fixed|absolute|sticky/.test(c.position)||c.transform!=='none'&&c.transform!=='matrix(1, 0, 0, 1, 0, 0)'||p.getAttribute('aria-hidden')==='true'||/^(svg|canvas|dialog|select)$/i.test(p.tagName))return true}return false};
const all=[...B.querySelectorAll('*')].filter(e=>!/^(SCRIPT|STYLE|BR|WBR|OPTION|PATH|G|RECT|CIRCLE|LINE|USE)$/i.test(e.tagName)&&vis(e));
const bgp=e=>{for(let p=e.parentElement;p;p=p.parentElement){const b=cs(p).backgroundColor;if(!/, 0\)$|transparent/.test(b))return b}return 'rgb(255, 255, 255)'};
const bx=[];for(const e of all){const c=cs(e);if(c.display==='inline'||c.display==='contents')continue;const r=e.getBoundingClientRect();if(r.width<60||r.height<26)continue;const bd=parseFloat(c.borderTopWidth)>0&&parseFloat(c.borderLeftWidth)>0&&parseFloat(c.borderBottomWidth)>0,bg=c.backgroundColor,fill=c.backgroundImage!=='none'||!/, 0\)$|transparent/.test(bg)&&bg!==bgp(e);if(!bd&&!fill&&c.boxShadow==='none')continue;if(out(e))continue;const a=clip(e,r);if(a.r-a.l<40||a.b-a.t<16)continue;bx.push({e,a,r,bd,fill})}
const pair=(L,mx,my,lim,dst)=>{L.sort((p,q)=>p.a.t-q.a.t);for(let i=0;i<L.length&&dst.length<lim;i++)for(let j=i+1;j<L.length;j++){const p=L[i].a,q=L[j].a;if(q.t>=p.b-my)break;const w=Math.min(p.r,q.r)-Math.max(p.l,q.l),h=Math.min(p.b,q.b)-Math.max(p.t,q.t);if(w<=mx||h<=my)continue;const x=L[i].e,y=L[j].e;if(x.contains(y)||y.contains(x)||(/^H[2-4]$/.test(x.tagName)||/^H[2-4]$/.test(y.tagName))&&x.parentElement===y.parentElement&&/grid|contents/.test(cs(x.parentElement).display))continue;dst.push(nm(x)+' ✕ '+nm(y)+' '+Math.round(w)+'x'+Math.round(h)+' @'+Math.round(q.t+scrollY));if(dst.length>=lim)break}};
pair(bx.slice(0,4000),4,4,4,O.box);
const tx=[];for(const e of all){if(tx.length>5000)break;if(!/^(P|LI|TD|TH|H1|H2|H3|H4|H5|BUTTON|A|LABEL|SPAN|B|STRONG|SMALL|DD|DT|SUMMARY|DIV|EM|I|FIGCAPTION|TIME|LEGEND)$/.test(e.tagName)||out(e))continue;const n=[...e.childNodes].filter(n=>n.nodeType===3&&n.data.trim().length>1);if(!n.length)continue;for(const t of n){const g=document.createRange();g.selectNodeContents(t);for(const r of g.getClientRects()){if(r.width<8||r.height<8)continue;const a=clip(e,r);{const oc=cs(e);if(oc.overflowX!=='visible'){const q=e.getBoundingClientRect();a.l=Math.max(a.l,q.left);a.r=Math.min(a.r,q.right);a.t=Math.max(a.t,q.top);a.b=Math.min(a.b,q.bottom)}}const m=(a.b-a.t)*.22;a.t+=m;a.b-=m;if(a.r-a.l>6&&a.b-a.t>3)tx.push({e:t.parentElement,a})}}}
{const T=tx;T.sort((p,q)=>p.a.t-q.a.t);for(let i=0;i<T.length&&O.txt.length<4;i++)for(let j=i+1;j<T.length;j++){const p=T[i].a,q=T[j].a;if(q.t>=p.b-3)break;const w=Math.min(p.r,q.r)-Math.max(p.l,q.l),h=Math.min(p.b,q.b)-Math.max(p.t,q.t);if(w<=5||h<=3||T[i].e===T[j].e)continue;O.txt.push(nm(T[i].e)+' ✕ '+nm(T[j].e)+' '+Math.round(w)+'x'+Math.round(h)+' @'+Math.round(q.t+scrollY));break}}
const big=bx.filter(x=>{const c=cs(x.e);return x.r.width>=Math.min(W*.6,640)&&x.r.width<W-6&&x.r.height>=90&&!/^(LI|TR|DETAILS|BUTTON|A|LABEL|INPUT|TEXTAREA|SELECT|TABLE|FIGURE|IMG|VIDEO|IFRAME|PRE|HEADER|NAV|UL|OL|DL)$/.test(x.e.tagName)}).filter((x,i,A)=>!A.some(y=>y!==x&&y.e.contains(x.e)));
big.sort((p,q)=>p.r.top-q.r.top);for(let i=1;i<big.length;i++){const p=big[i-1],q=big[i],g=q.r.top-p.r.bottom;if(Math.min(p.r.right,q.r.right)-Math.max(p.r.left,q.r.left)<W*.4||g<2||g>=56)continue;/* 붙여 놓은 한 덩어리와 한 묶음 안의 카드는 뺀다 */const P=q.e.parentElement;if(p.e.parentElement===P&&(/grid|flex/.test(cs(P).display)||p.e.className===q.e.className||p.e.tagName===q.e.tagName&&/^(ARTICLE|FIELDSET)$/.test(q.e.tagName)))continue;if(p.e.parentElement===q.e.parentElement&&p.e.className===q.e.className&&/^(DIV|ARTICLE)$/.test(q.e.tagName)&&p.e.className){continue}O.gap.push(nm(p.e)+' ↕ '+nm(q.e)+' '+Math.round(g))}
O.nbig=big.length;
for(const e of all){if(O.cut.length>3)break;const c=cs(e);if(c.overflowY!=='hidden'||c.textOverflow==='ellipsis'||c.webkitLineClamp!=='none'||e.clientHeight<14||e.clientHeight>400||out(e))continue;if(e.scrollHeight-e.clientHeight>8&&[...e.childNodes].some(n=>n.nodeType===3&&n.data.trim().length>3))O.cut.push(nm(e)+' '+e.clientHeight+'<'+e.scrollHeight)}
return O}"""
FIX=r"""()=>{const F=[...document.body.querySelectorAll('*')].filter(e=>getComputedStyle(e).position==='fixed'&&e.checkVisibility({opacityProperty:true,visibilityProperty:true})&&getComputedStyle(e).pointerEvents!=='none').filter(e=>{const r=e.getBoundingClientRect();return r.width>24&&r.height>16&&r.width*r.height<innerWidth*innerHeight*.6&&r.right>4&&r.bottom>4&&r.left<innerWidth-4&&r.top<innerHeight-4}),o=[],n=e=>e.tagName.toLowerCase()+(e.id?'#'+e.id:'')+'.'+String(e.className).split(' ')[0];for(let i=0;i<F.length;i++)for(let j=i+1;j<F.length;j++){if(F[i].contains(F[j])||F[j].contains(F[i]))continue;const a=F[i].getBoundingClientRect(),b=F[j].getBoundingClientRect(),w=Math.min(a.right,b.right)-Math.max(a.left,b.left),h=Math.min(a.bottom,b.bottom)-Math.max(a.top,b.top);if(w>3&&h>3)o.push(n(F[i])+' ✕ '+n(F[j])+' '+Math.round(w)+'x'+Math.round(h))}return o}"""
HOOK=r"""(()=>{const M=window.__fx={n:0},hit=()=>{M.n++};window.print=hit;window.open=()=>{hit();return null};window.alert=hit;window.confirm=()=>{hit();return true};window.prompt=()=>{hit();return null};try{navigator.share=async()=>hit()}catch(e){}
const w=(o,k)=>{try{const f=o[k];if(!f)return;o[k]=function(){hit();return f.apply(this,arguments)}}catch(e){}};w(window,'fetch');w(Element.prototype,'requestFullscreen');w(Element.prototype,'scrollIntoView');w(window,'scrollTo');w(HTMLMediaElement.prototype,'play');w(HTMLInputElement.prototype,'click');w(HTMLInputElement.prototype,'reportValidity');w(HTMLFormElement.prototype,'reportValidity');w(HTMLElement.prototype,'focus');w(HTMLTextAreaElement.prototype,'select');for(const k of['fillRect','clearRect','drawImage','fillText','stroke','fill'])w(CanvasRenderingContext2D.prototype,k);try{w(window.speechSynthesis,'speak');w(window.speechSynthesis,'cancel')}catch(e){}try{w(Clipboard.prototype,'writeText');w(MediaDevices.prototype,'getUserMedia');w(Storage.prototype,'setItem');w(Storage.prototype,'removeItem');w(AudioContext.prototype,'createOscillator');w(Geolocation.prototype,'getCurrentPosition');w(Navigator.prototype,'vibrate')}catch(e){}HTMLAnchorElement.prototype.click=hit;addEventListener('invalid',hit,true)})()"""
ACT=r"""async()=>{const er=[],dead=[];let n=0;addEventListener('error',e=>er.push(String(e.message).slice(0,90)));addEventListener('unhandledrejection',e=>er.push(String(e.reason).slice(0,90)));addEventListener('submit',e=>{window.__fx.n++;if(!e.defaultPrevented)setTimeout(()=>0);e.preventDefault()});addEventListener('click',e=>{const a=e.target.closest&&e.target.closest('a[href]');if(a){window.__fx.n++;e.preventDefault()}});
let mu=0;const ob=new MutationObserver(l=>mu+=l.length);ob.observe(document,{subtree:true,childList:true,attributes:true,characterData:true});const Z=t=>new Promise(r=>setTimeout(r,t));await Z(60);
const vis=e=>e.checkVisibility({opacityProperty:true,visibilityProperty:true})&&e.getBoundingClientRect().width>0,B=[...document.querySelectorAll('button,[role=button],summary,input[type=button],input[type=submit]')].filter(e=>vis(e)&&!e.disabled).slice(0,70);
const nm=e=>(e.tagName.toLowerCase()+(e.id?'#'+e.id:'')+'.'+String(e.className).split(' ')[0]+' '+((e.innerText||e.value||e.getAttribute('aria-label')||'').trim().replace(/\s+/g,' ').slice(0,20)));
for(const b of B){if(!b.isConnected||!vis(b)||b.disabled)continue;document.querySelectorAll('dialog[open]').forEach(d=>{if(!d.contains(b))d.close()});await Z(0);ob.takeRecords();mu=0;const f=window.__fx.n,y=scrollY,a=document.activeElement,v=[...document.querySelectorAll('input,select,textarea')].map(i=>i.type==='checkbox'||i.type==='radio'?i.checked:i.value).join('|'),h=location.href;const on=/^(true|page|step)$/.test(b.getAttribute('aria-selected')||b.getAttribute('aria-pressed')||b.getAttribute('aria-current')||'')||/\b(on|active|sel|cur|current|is-on)\b/.test(b.className);try{b.click?b.click():b.dispatchEvent(new MouseEvent('click',{bubbles:true}))}catch(e){er.push(String(e).slice(0,80))}n++;const ch=()=>{mu+=ob.takeRecords().length;return mu>0||window.__fx.n>f||scrollY!==y||document.activeElement!==a||location.href!==h||[...document.querySelectorAll('input,select,textarea')].map(i=>i.type==='checkbox'||i.type==='radio'?i.checked:i.value).join('|')!==v};let ok=false;for(const t of[0,20,60,180,400]){await Z(t);if(ch()){ok=true;break}}if(!ok&&!on&&!/메일|이메일|문자로|전화/.test(b.innerText||''))dead.push(nm(b));if(dead.length>5)break}
const bad=[...new Set((document.body.innerText.match(/[^\n]{0,14}(\bNaN\b|\bundefined\b|\[object Object\]|\bInfinity\b)[^\n]{0,14}/g)||[]))].filter(x=>!/오류|뜻|예:|표시|글자/.test(x)).slice(0,2);return{n,er:[...new Set(er)].slice(0,3),dead,bad}}"""
def one(b,u,C):
    R={}
    def serve(o):
        r=o.request;x=r.url
        if x.startswith(('data:','blob:')):return o.fallback()
        if r.method!='GET':return o.abort()
        f=q100.loc(x)
        if not f:return o.abort() if f is None else o.fulfill(status=404,body='')
        if f not in C:
            if len(C)>3000:C.clear()
            C[f]=open(f,'rb').read()
        o.fulfill(status=200,body=C[f],content_type=(mimetypes.guess_type(f)[0] or 'text/html')+('; charset=utf-8' if f.endswith(('.html','.js','.json','.css','.svg')) else ''),headers={'Access-Control-Allow-Origin':'*'})
    for w,h in((1280,900),(390,844)):
        cx=b.new_context(viewport={'width':w,'height':h},service_workers='block',locale='ko-KR');cx.set_default_timeout(20000)
        try:
            cx.route('**/*',serve);cx.add_init_script(HOOK);cx.grant_permissions(['clipboard-read','clipboard-write']);g=cx.new_page();g.on('dialog',lambda d:d.dismiss());g.goto(u,wait_until='load',timeout=25000);g.wait_for_timeout(500)
            fx=set();H=g.evaluate("document.documentElement.scrollHeight")
            for y in(0,1200,H//2,H):
                g.evaluate("y=>window.scrollTo({top:y,behavior:'instant'})",y);g.wait_for_timeout(140 if y else 0)
                if g.evaluate(FIX):g.wait_for_timeout(500);fx|=set(g.evaluate(FIX))
            g.evaluate("document.querySelectorAll('dialog[open]').forEach(d=>d.close());window.scrollTo({top:0,behavior:'instant'})");g.wait_for_timeout(200);X=g.evaluate(JS)
            if any(X[k] for k in('box','txt','gap')):g.wait_for_timeout(2500);X=g.evaluate(JS)   # 화면이 자리 잡은 뒤 다시 잰다
            X['fix']=sorted(fx)[:4];R[str(w)]={k:v for k,v in X.items() if v}
            if w==390 and '--noact' not in sys.argv:
                try:R['act']=g.evaluate(ACT)
                except Exception as e:R['act']={'n':1,'er':[],'dead':[],'bad':[],'moved':1} if 'destroyed' in str(e) or 'navigat' in str(e) else {'n':0,'er':[str(e)[:90]],'dead':[],'bad':[]}
        finally:cx.close()
    return R
def main():
    a=sys.argv;G=lambda k,d:next((a[i+1] for i,x in enumerate(a) if x==k),d);only=G('--only','');k,n=map(int,G('--part','1/1').split('/'));lim=int(G('--n','0'))
    us=[q100.url_of(r,f) for r,f,_ in q100.pages()];us=[u for u in us if only in u] if only else us;us=[u for i,u in enumerate(us) if i%n==k-1]
    if lim:us=us[::max(1,len(us)//lim)]
    if '--list' in a:us=[u for i,u in enumerate(open(G('--list','')).read().split()) if i%n==k-1]
    from playwright.sync_api import sync_playwright
    Z={};C={};t0=time.time()
    with sync_playwright() as pw:
        b=pw.chromium.launch()
        for i,u in enumerate(us):
            for _ in range(3):
                try:Z[u]=one(b,u,C);break
                except Exception as e:
                    Z[u]={'fail':str(e)[:90]}
                    try:b.close()
                    except Exception:pass
                    b=pw.chromium.launch()
            if i%100==99:print(i+1,len(us),round(time.time()-t0),file=sys.stderr,flush=True)
        b.close()
    os.makedirs(HERE+'/today',exist_ok=True);f=HERE+'/today/'+(f'boxpart{k}.json' if n>1 else 'boxonly.json');json.dump(Z,open(f,'w',encoding='utf8',errors='replace'),ensure_ascii=False,indent=0);show(Z)
def show(Z):
    from collections import Counter
    S=Counter();S['화면']=len(Z)
    for u,z in Z.items():
        if 'fail' in z:S['못 엶']+=1
        for w in('1280','390'):
            for k in('box','fix','txt','gap','cut'):
                if z.get(w,{}).get(k):S[k+w]+=1
        A=z.get('act',{});S['누른 단추']+=A.get('n',0)
        for k in('er','dead','bad'):
            if A.get(k):S[k]+=1
    print(dict(S))
if __name__=='__main__':main()
