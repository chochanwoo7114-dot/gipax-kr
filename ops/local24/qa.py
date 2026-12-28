import os,re,sys,http.server,threading,functools,json
from playwright.sync_api import sync_playwright
import build as B
class Q(http.server.SimpleHTTPRequestHandler):
    def log_message(s,*a):pass
sv=http.server.ThreadingHTTPServer(('127.0.0.1',0),functools.partial(Q,directory=B.R));threading.Thread(target=sv.serve_forever,daemon=True).start();U=f'http://127.0.0.1:{sv.server_port}'
only=sys.argv[1:];bad=[];n=0
SC={'th':r'[\u0e00-\u0e7f]','ar':r'[\u0600-\u06ff]','zh':r'[\u4e00-\u9fff]'}
with sync_playwright() as p:
    b=p.chromium.launch();x=b.new_context(viewport=dict(width=390,height=800),service_workers='block');x.route(lambda u:not u.startswith(U),lambda r:r.abort());g=x.new_page();er=[];g.on('pageerror',lambda e:er.append(str(e)))
    for c,v in B.C.items():
        if only and c not in only: continue
        lg=[y[1] for y in v[1]]+['ko']
        for a,s,_ in B.APPS+[('apps','apps','')]:
            for l in lg:
                er.clear();g.goto(f'{U}/local/{c}/{s}/?l={l}',wait_until='domcontentloaded');g.wait_for_timeout(15);w=f'{c}/{s}/{l}';n+=1
                def T(): return g.evaluate("document.body.innerText+' ## '+(document.querySelector('#doc')||{textContent:''}).textContent")
                t=T();m=re.search(r'undefined|NaN|\{\w\}|Infinity|\bnull\b|Invalid| ,|\(\)',t)
                if m: bad.append((w,'글',t[max(0,m.start()-30):m.end()+20]))
                if l!='ko' and re.search('[가-힣]',t.replace('한국어','')): bad.append((w,'한글',re.findall('[가-힣 ]+',t.replace('한국어',''))[:3]))
                if l in SC and s!='apps' and not re.search(SC[l],g.inner_text('#oh')+g.inner_text('#doc')): bad.append((w,'문자'))
                if a in('deposit','wages','repair','refund','cancel','scam','iou') and l=='ko' and re.search('[가-힣]',g.inner_text('#doc')): bad.append((w,'편지가 한국어',g.inner_text('#doc')[:80]))
                for z in(1280,390,320):
                    g.set_viewport_size(dict(width=z,height=800));o=g.evaluate("document.documentElement.scrollWidth-innerWidth")
                    if o>0: bad.append((w,f'넘침{z}',o,g.evaluate("[...document.querySelectorAll('body *')].filter(e=>{var r=e.getBoundingClientRect();return r.right>innerWidth+1||r.left<-1}).slice(0,2).map(e=>e.tagName+'.'+e.className+':'+e.textContent.slice(0,40))")))
                g.set_viewport_size(dict(width=390,height=800))
                if s!='apps' and l==lg[0]:
                    d0=g.inner_text('#oh')
                    for q in('0','','99999999999','1.5'):
                        g.evaluate("q=>{document.querySelectorAll('#fm input').forEach(i=>{if(i.type=='number'){i.value=q;i.dispatchEvent(new Event('input'))}if(i.type=='date'&&q==''){i.value='';i.dispatchEvent(new Event('input'))}})}",q)
                        t=T();m=re.search(r'undefined|NaN|\{\w\}|Infinity|∞|Invalid',t)
                        if m: bad.append((w,'입력 '+q,t[max(0,m.start()-40):m.end()+20]))
                    g.click('#rs')
                    if g.inner_text('#oh')!=d0: bad.append((w,'되돌리기'))
                    sm=g.evaluate("[...document.querySelectorAll('button,.rel a,input,footer .gp')].filter(e=>e.offsetParent&&e.getBoundingClientRect().height<44&&e.type!='checkbox').length")
                    if sm: bad.append((w,'작은 단추',sm))
                if er: bad.append((w,'오류',er[:2]))
print(n,'화면, 문제',len(bad))
for x in bad[:60]: print(x)
