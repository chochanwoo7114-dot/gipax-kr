#!/usr/bin/env python3
"""/300/ 을 넓은 화면과 휴대폰으로 열어 겹침, 잘린 글, 넘침, 길, 찾기를 본다. python3 ops/radial/test.py [그림]"""
import os,sys,re,mimetypes
from urllib.parse import urlparse
from playwright.sync_api import sync_playwright
R=os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))));W=os.path.dirname(R);bad=[]
def s(r):
    u=urlparse(r.request.url);d={'www.gipax.kr':'gipax-kr','baroapp.kr':'baroapp-kr'}.get(u.hostname)
    f=d and W+'/'+d+u.path+('index.html' if u.path.endswith('/') else '')
    if not d or not os.path.isfile(f):return r.abort()
    r.fulfill(body=open(f,'rb').read(),content_type=mimetypes.guess_type(f)[0] or 'text/plain')
t=open(R+'/300/index.html',encoding='utf8').read()
for u in set(re.findall(r'href="https://www\.gipax\.kr(/[^"#?]*)',t)):
    if not any(os.path.isfile(R+u+x) for x in('','index.html','/index.html','.html')):bad.append(('길 없음',u))
with sync_playwright() as p:
    b=p.chromium.launch()
    for w in(1280,1000,390):
      for q in('','?in=1'):
        g=b.new_page(viewport=dict(width=w,height=900));er=[];g.on('pageerror',lambda x:er.append(str(x)));g.route('**/*',s);g.goto('https://www.gipax.kr/300/'+q);g.wait_for_timeout(500)
        z=g.evaluate('''()=>{const o=[];document.querySelectorAll('.st').forEach(s=>{const B=[...s.querySelectorAll('li>*'),s.querySelector('.cn')].filter(e=>e.offsetWidth),r=B.map(e=>e.getBoundingClientRect()),S=s.getBoundingClientRect();for(let i=0;i<B.length;i++){if(r[i].left<S.left-1||r[i].right>S.right+1||r[i].top<S.top-1||r[i].bottom>S.bottom+1)o.push('밖 '+B[i].textContent);if(B[i].scrollWidth>B[i].clientWidth+1||B[i].scrollHeight>B[i].clientHeight+1)o.push('잘림 '+B[i].textContent);for(let j=0;j<i;j++)if(r[i].left<r[j].right-1&&r[j].left<r[i].right-1&&r[i].top<r[j].bottom-1&&r[j].top<r[i].bottom-1&&!B[i].matches('.cn'))o.push('겹침 '+B[i].textContent+' / '+B[j].textContent)}});const A=[...document.querySelectorAll('.t3 .a')],Q=A.map(e=>e.getBoundingClientRect());if(A.length!==301)o.push('3단 표 마크 '+A.length);for(let i=0;i<A.length;i++)for(let j=0;j<i;j++)if(Math.hypot(Q[i].x+Q[i].width/2-Q[j].x-Q[j].width/2,Q[i].y+Q[i].width/2-Q[j].y-Q[j].width/2)<(Q[i].width+Q[j].width)/2-1)o.push('3단 겹침 '+A[i].dataset.n+' / '+A[j].dataset.n);return [o,document.documentElement.scrollWidth-innerWidth,[...document.querySelectorAll('.g')].filter(e=>e.offsetWidth).length]}''')
        if z[0] or z[1]>1 or er or z[2]!=(1 if q else 10):bad.append((w,q,z,er))
        g.fill('#q','전세');g.press('#q','Enter');g.wait_for_timeout(500);n=g.locator('.hit').count()
        if n<2:bad.append((w,q,'찾기',n))
        if q:
            g.click('.t3 [data-g=home]');assert g.locator('.g.now').get_attribute('id')=='home'
        if len(sys.argv)>1:
            g.goto('about:blank');g.goto('https://www.gipax.kr/300/'+q);g.wait_for_timeout(400);g.screenshot(path=f'{sys.argv[1]}{w}{"in" if q else ""}.png',full_page=True)
        g.close()
    for w in(1280,1100,390):
        g=b.new_page(viewport=dict(width=w,height=900));er=[];g.on('pageerror',lambda x:er.append(str(x)));g.route('**/*',s);g.goto('https://www.gipax.kr/300/arrow/');g.wait_for_timeout(400)
        if w==390:
            for k in range(1,10):g.locator('.f h2 button').nth(k).click()
        z=g.evaluate('''()=>{const A=[...document.querySelectorAll('.rw li>*,.lp li a')].filter(e=>e.offsetWidth);return [A.length,A.filter(e=>e.scrollWidth>e.clientWidth+1||e.scrollHeight>e.clientHeight+1).map(e=>e.textContent),document.documentElement.scrollWidth-innerWidth]}''')
        if z[0]!=310 or z[1] or z[2]>1 or er:bad.append(('화살표',w,z,er))
        if len(sys.argv)>1:g.screenshot(path=f'{sys.argv[1]}a{w}.png',full_page=True)
        g.close()
    b.close()
for x in bad:print('틀림',str(x)[:900])
print('틀림',len(bad));sys.exit(bool(bad))
