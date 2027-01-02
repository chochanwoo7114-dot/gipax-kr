#!/usr/bin/env python3
"""배너를 실제처럼 공용 프로그램까지 켜고 본다: 새로 만든 홈 모두(1280)와 몇 곳(390). 칸 수, 크기가 같은지, 마크, 넘침. python3 ops/growth/desktest.py [그림]"""
import os,sys,mimetypes
from urllib.parse import urlparse
from playwright.sync_api import sync_playwright
R=os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))));W=os.path.dirname(R);M={'gipguard.kr':'gipguard-kr','www.gipax.kr':'gipax-kr','baroapp.kr':'baroapp-kr'};bad=n=0
def s(r):
    u=urlparse(r.request.url);d=M.get(u.hostname)
    if not d:return r.abort()
    f=W+'/'+d+u.path+('index.html' if u.path.endswith('/') else '')
    if not os.path.isfile(f):return r.fulfill(status=404,body='')
    r.fulfill(body=open(f,'rb').read(),content_type=mimetypes.guess_type(f)[0] or 'text/plain',headers={'Access-Control-Allow-Origin':'*'})
K=[l.split('|') for l in open(R+'/ops/growth/more90.txt',encoding='utf8').read().split('\n') if l];N=200+len(K)
L=[(1280,k[0]) for k in K if k[0] not in('dub-en','dubai','govkit','govkit/field')]+[(390,x) for x in('where','pro','money100','package','total','https://gipguard.kr/','https://gipguard.kr/now/')]+[(1280,x) for x in('insa','total','city')]
with sync_playwright() as p:
    b=p.chromium.launch()
    for w,u in L:
        g=b.new_page(viewport=dict(width=w,height=900));g.route('**/*',s);g.goto(u if u[:4]=='http' else f'https://www.gipax.kr/{u}/');q=g.locator('#gip-desk .d2')
        for _ in range(4 if u=='total' else 0):g.evaluate("document.getElementById('cross200').scrollIntoView()");g.wait_for_timeout(700)
        try:q.wait_for(state='attached',timeout=9000)
        except Exception:bad+=1;print('틀림 데스크 없음',u);g.close();continue
        f=g.evaluate("[[...document.querySelectorAll('#gip-desk .d2 a')].filter(e=>e.offsetWidth).length,document.querySelector('#gip-desk .d2m').textContent]")
        if len(sys.argv)>1 and u=='total':g.wait_for_timeout(900);g.locator('#gip-desk').screenshot(path=f'{sys.argv[1]}total{w}.png')
        g.evaluate("document.querySelector('#gip-desk .d2').scrollIntoView();[...document.querySelectorAll('#gip-desk .d2m')].forEach(b=>b.click())");g.wait_for_timeout(350)
        z=g.evaluate("(()=>{const a=[...document.querySelectorAll('#gip-desk .d2 a')],r=a.map(e=>e.getBoundingClientRect());return {n:a.length,w:[Math.min(...r.map(x=>x.width)),Math.max(...r.map(x=>x.width))],h:[Math.min(...r.map(x=>x.height)),Math.max(...r.map(x=>x.height))],o:a.filter(e=>[...e.children].some(c=>c.scrollWidth>c.clientWidth+1)).map(e=>e.title).slice(0,5),m:document.querySelectorAll('#gip-desk i.m2').length,on:a.filter(e=>e.getAttribute('aria-current')).map(e=>e.title),s:document.documentElement.scrollWidth-innerWidth}})()");n+=1
        e=[x for x,c in(('처음 30칸과 문구',f==[30,f'전체 홈페이지 배너 펼쳐보기 ({N}개)']),('칸 수',z['n']==N),('너비',z['w'][1]-z['w'][0]<2),('높이',z['h'][1]-z['h'][0]<30),('글 넘침',not z['o']),('새 마크',z['m']==len(K)),('옆 넘침',z['s']<=1)) if not c]
        if e:bad+=1;print('틀림',w,u,e,z)
        if len(sys.argv)>1 and (w,u) in((1280,'where'),(390,'pro')):q.screenshot(path=f'{sys.argv[1]}{w}.png')
        g.close()
    b.close()
print('본 홈',n,'배너',N,'틀림',bad);sys.exit(bool(bad))
