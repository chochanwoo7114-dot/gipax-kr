#!/usr/bin/env python3
"""현장 장부를 실제로 눌러 본다: 여섯 장부 × 다섯 말, 적기, 고치기, 빼기, 두 휴대폰 합치기, 좌표 파일, 엑셀, 인쇄, 인터넷 끊기. 틀림 0이어야 올린다. python3 ops/govkit/field/web.py [그림 폴더]"""
import os,sys,json,threading,http.server,functools
from playwright.sync_api import sync_playwright
R=os.path.dirname(os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))));SH=sys.argv[1] if len(sys.argv)>1 else ''
class H(http.server.SimpleHTTPRequestHandler):
    def log_message(s,*a):pass
S=http.server.ThreadingHTTPServer(('127.0.0.1',0),functools.partial(H,directory=R));threading.Thread(target=S.serve_forever,daemon=True).start();B=f'http://localhost:{S.server_port}/govkit/field/'
bad=[];n=0
def ok(c,m):
    global n;n+=1
    if not c:bad.append(m);print('틀림',m)
with sync_playwright() as p:
    b=p.chromium.launch()
    def phone(w=390,**k):
        c=b.new_context(viewport=dict(width=w,height=844),accept_downloads=True,permissions=['geolocation'],geolocation=dict(latitude=6.7318421,longitude=38.4102569,accuracy=8),locale='en-US',**k);g=c.new_page();g.er=[];g.on('pageerror',lambda e:g.er.append(str(e)));g.on('console',lambda m:g.er.append(m.text) if m.type=='error' and 'ERR_' not in m.text else 0);c.route(lambda u:'localhost' not in u,lambda r:r.abort());return c,g
    c,g=phone();g.goto(B)
    K=['PLOT','WELL','MED','FEE','BOX','WORK']
    for i,k in enumerate(K):
        g.locator('#ps button').nth(i).click();g.locator('#dm').wait_for();g.click('#dm');ok(g.locator('.ln').count()>=3,k+' 예시 줄');ok(g.locator('#fx li').count()>=1 or k=='BOX',k+' 먼저 고칠 것')
        for l in ['en','fr','es','pt','ko']:
            g.select_option('#lg',l);x=g.inner_text('main');ok('{' not in x and 'undefined' not in x and 'NaN' not in x and '[object' not in x,f'{k} {l} 글');ok(g.evaluate('document.documentElement.scrollWidth<=innerWidth'),f'{k} {l} 넘침')
        if SH and k in('PLOT','WELL'):g.select_option('#lg','ko');g.screenshot(path=f'{SH}/{k}-m.png',full_page=True)
        g.select_option('#lg','en')
        with g.expect_download() as d:g.click('#cv')
        t=open(d.value.path(),encoding='utf-8-sig').read();ok(len(t.splitlines())>=4,k+' 엑셀')
        g.evaluate("window.print=()=>{window._p=document.querySelector('#rc').innerText}");g.click('#pr');ok(len(g.evaluate('_p'))>80,k+' 보고서')
    # 좌표 파일: 예시 네 곳 가운데 둘(넓은데 한 점, 소수점 모자람)은 빠진다
    g.locator('#ps button').nth(0).click()
    with g.expect_download() as d:g.click('#ge')
    j=json.load(open(d.value.path()));ok(len(j['features'])==2 and '2 plots have a mistake' in g.inner_text('#say'),'좌표 파일 수');ok(j['features'][0]['geometry']['coordinates']==[38.410256,6.731842],'경도 먼저');q=j['features'][1]['geometry']['coordinates'][0];ok(q[0]==q[-1] and len(q)==5,'닫힌 모양')
    # 고치기: 소수점 모자란 밭을 고치면 셋이 된다
    r=g.locator('.ln',has_text='P-016');r.get_by_role('button',name='Change').click();ok(g.input_value('#f-id')=='P-016','고칠 줄 불러오기');g.fill('#f-xy','');g.get_by_role('button',name='Add the point where I stand').click();g.wait_for_function("document.querySelector('#f-xy').value!==''");ok(g.input_value('#f-xy')=='6.731842, 38.410257','서 있는 곳');g.click('#go')
    with g.expect_download() as d:g.click('#ge')
    ok(len(json.load(open(d.value.path()))['features'])==3,'고친 뒤 셋');ok(g.locator('.ln').count()==4,'줄 수 그대로')
    # 빈 칸은 받지 않는다
    g.fill('#f-id','');g.click('#go');ok('Please fill in' in g.inner_text('#say'),'빈 칸 안내')
    # 다시 열어도 남는다, 다른 휴대폰에서 합친다
    g.fill('#of','Kalumba');g.press('#of','Tab');g.reload();ok(g.locator('.ln').count()==4 and g.input_value('#of')=='Kalumba','다시 열기')
    with g.expect_download() as d:g.click('#sf')
    f=d.value.path();open('/tmp/fb1.json','w').write(open(f).read())
    c2,g2=phone(1280);g2.goto(B+'?l=ko#plot');ok(g2.input_value('#lg')=='ko','주소로 말 고르기');g2.set_input_files('#jf','/tmp/fb1.json');g2.wait_for_selector('.ln');ok(g2.locator('.ln').count()==4 and '새로' in g2.inner_text('#say'),'합치기')
    if SH:g2.screenshot(path=SH+'/PLOT-d.png',full_page=True)
    g2.set_input_files('#jf','/tmp/fb1.json');g2.wait_for_function("document.querySelector('#say').textContent.includes('새로 0줄')");ok(g2.locator('.ln').count()==4,'두 번 합쳐도 그대로')
    # 서울에서 뺀 줄은 옛 파일을 합쳐도 돌아오지 않는다
    x=g2.locator('.ln').first.get_by_role('button',name='빼기');x.click();g2.locator('.ln').first.get_by_role('button',name='한 번 더').click();ok(g2.locator('.ln').count()==3,'빼기');g2.set_input_files('#jf','/tmp/fb1.json');g2.wait_for_timeout(300);ok(g2.locator('.ln').count()==3,'뺀 줄이 돌아오지 않음')
    open('/tmp/fb2.json','w').write('{"app":"x","r":{"PLOT":[{"_":"<img src=x onerror=alert(1)>"}]}}');g2.set_input_files('#jf','/tmp/fb2.json');g2.wait_for_timeout(300);ok('이 장부에서 만든 파일이 아닙니다' in g2.inner_text('#say'),'다른 파일')
    for h in range(6):
        g2.locator('#ps button').nth(h).click();ok(g2.evaluate('document.documentElement.scrollWidth<=innerWidth'),f'넓은 화면 넘침 {h}')
    # 글자로 적은 꼬리표는 그대로 글자로 나온다
    g2.locator('#ps button').nth(5).click();g2.fill('#f-id','<b>x</b>');g2.fill('#f-u','=1+1');g2.fill('#f-plan','3');g2.fill('#f-did','1');g2.fill('#f-due','2026-01-01');g2.click('#go');ok(g2.locator('.ln h3',has_text='<b>x</b>').count()==1,'글자 그대로')
    with g2.expect_download() as d:g2.click('#cv')
    ok('"\'=1+1"' in open(d.value.path(),encoding='utf-8-sig').read(),'엑셀 수식 막기')
    ok(not g.er and not g2.er,'콘솔 '+str(g.er+g2.er));b.close()
    # 인터넷 끊기: 저장 일꾼은 https 에서만 켜지므로 여기서는 직접 켜고 끊어 본다
    b=p.chromium.launch();c=b.new_context();g=c.new_page();g.goto(B);g.evaluate("navigator.serviceWorker.register('/govkit/sw.js',{scope:'/govkit/'}).then(()=>navigator.serviceWorker.ready)");g.wait_for_timeout(1500);c.set_offline(True);S.shutdown();S.server_close();g.goto(B);g.wait_for_timeout(500);ok(g.locator('#ps button').count()==6 and g.locator('#ff input').count()>3,'인터넷 없이 열기');b.close()
print('현장 장부 눌러 보기',n,'가지, 틀림',len(bad));sys.exit(bool(bad))
