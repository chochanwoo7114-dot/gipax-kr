"""앱마다 세 폭에서 열어 오류, 넘침, 이상한 글자를 보고 모든 단추와 칸을 눌러 본다. python3 ops/need/qa.py [주소 ...]"""
import json,sys,os,re
from playwright.sync_api import sync_playwright
D=os.path.dirname(os.path.abspath(__file__));L=[a['id'] for a in json.load(open(D+'/apps.json'))];L=[x for x in L if not sys.argv[1:] or x in sys.argv[1:]];B='http://127.0.0.1:8099/in/t/';BAD=re.compile(r'NaN|undefined|Infinity|\[object|null|Invalid')
P=[];ok=0
with sync_playwright() as p:
    b=p.chromium.launch(args=['--use-fake-ui-for-media-stream','--use-fake-device-for-media-stream','--autoplay-policy=no-user-gesture-required'])
    for w in(1280,390,320):
        c=b.new_context(viewport=dict(width=w,height=820),permissions=['geolocation','microphone','camera'],geolocation=dict(latitude=37.5,longitude=127),accept_downloads=True,service_workers='block');c.route(lambda u:'127.0.0.1' not in u,lambda r:r.abort())
        for i in L:
            g=c.new_page();er=[];g.on('pageerror',lambda e:er.append(str(e)[:140]));g.on('dialog',lambda d:d.dismiss());g.goto(B+i+'/',wait_until='load')
            def chk(s):
                r=g.evaluate("[document.documentElement.scrollWidth-innerWidth,document.querySelector('#ap').innerText]")
                if r[0]>0:P.append((w,i,s,'넘침',r[0]))
                m=BAD.search(r[1])
                if m:P.append((w,i,s,'글자',r[1][max(0,m.start()-40):m.start()+40]))
                if er:P.append((w,i,s,'오류',er[0]));er.clear()
            chk('처음')
            if len(g.inner_text('#ap'))<40:P.append((w,i,'처음','비었음'))
            sm=g.evaluate("[...document.querySelectorAll('#ap button:not(.vh),#ap .b')].filter(e=>e.offsetHeight&&e.offsetHeight<44).map(e=>e.textContent)")
            if sm:P.append((w,i,'작은 단추',sm[:3]))
            nl=g.evaluate("[...document.querySelectorAll('#ap input,#ap select,#ap textarea')].filter(e=>!e.labels.length&&!e.getAttribute('aria-label')).length")
            if nl:P.append((w,i,'이름 없는 칸',nl))
            FILL="""v=>{document.querySelectorAll('#ap input:not([type=file]):not([type=range]):not([type=checkbox]),#ap textarea').forEach(e=>{const d=e.type=='date',t=e.type=='time';e.value=d?(v=='0'?'':'2001-01-01'):t?(v=='0'?'00:00':'23:59'):v;e.dispatchEvent(new Event('input',{bubbles:true}))})}"""
            CL="""()=>{const skip=/카메라|사진 고르기|영상|인쇄/;const n=[...document.querySelectorAll('#ap button')].filter(e=>e.offsetHeight&&!e.disabled&&!skip.test(e.textContent)).slice(0,26);window.print=()=>{};let k=0;for(const x of n){if(x.isConnected){x.click();k++}}return k}"""
            if w!=320:
                g.evaluate(CL);g.wait_for_timeout(350);chk('단추');g.keyboard.press('Escape');g.evaluate(CL);g.wait_for_timeout(80);chk('단추 두 번');g.keyboard.press('Escape')
            for v in('0','999999999999','가나다라마바사아자차카타파하'*8,'-5',''):
                g.evaluate(FILL,v);g.wait_for_timeout(20);chk('값 '+v[:12])
                if w==390:g.evaluate(CL);g.wait_for_timeout(60);chk('값 넣고 단추 '+v[:12]);g.keyboard.press('Escape')
            if w==390:
                g.reload(wait_until='load');g.wait_for_timeout(60);chk('다시 열기')
            ok+=1;g.close()
        c.close()
    b.close()
seen=set()
for x in P:
    k=(x[1],x[3])
    if k in seen:continue
    seen.add(k);print(x)
print('화면',ok,'문제',len(P),'앱',len({x[1] for x in P}))
