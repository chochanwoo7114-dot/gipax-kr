# 초대장 시험: 보내는 분 → 주소 → 받는 분 → 열기, 이상한 주소, 상자의 단추, 휴대폰 크기
import os,sys,re,json
from playwright.sync_api import sync_playwright
R=os.path.abspath(os.path.join(os.path.dirname(__file__),'../..'));B=os.path.join(R,'../baroapp-kr');bad=0
def ok(n,c,x=''):
    global bad;bad+=not c;print('좋음' if c else '틀림',n,'' if c else x)
def route(r):
    u=r.request.url.split('?')[0].split('#')[0]
    for h,d in (('https://www.gipax.kr',R),('https://baroapp.kr',B)):
        if u.startswith(h+'/'):
            p=d+u[len(h):];p+='index.html' if p.endswith('/') else ''
            if os.path.isfile(p):return r.fulfill(path=p,headers={'access-control-allow-origin':'*'})
    r.abort()
U='https://www.gipax.kr/invite/'
with sync_playwright() as p:
    b=p.chromium.launch();c=b.new_context(viewport=dict(width=1280,height=900),permissions=['clipboard-read','clipboard-write']);c.route('**/*',route);g=c.new_page();er=[];g.on('pageerror',lambda e:er.append(str(e)[:150]))
    K=[];g.goto(U);P=json.loads(g.inner_text('#iv') or g.evaluate("document.getElementById('iv').textContent"))
    for x in P:
        if x.get('h'):continue
        g.click(f'[data-k="{x["k"]}"]');ok_=g.inner_text('#tn')==x['n'];g.click('#cp');g.wait_for_timeout(30);t=g.evaluate('navigator.clipboard.readText()');m=re.search(r'https://\S+$',t)
        K.append((x,m and m[0]));ok_=ok_ and x['n'] in t and bool(m);bad+=not ok_
        if not ok_:print('틀림',x['n'],t)
    for x,u in K:
        g.goto('about:blank');g.goto(u);g.wait_for_timeout(60);h=g.get_attribute('#go','href')
        if g.inner_text('#tn')!=x['n'] or g.inner_text('#go')!='바로 열기' or not os.path.isfile((B+h[len('https://baroapp.kr'):] if 'baroapp' in h else R+h[len('https://www.gipax.kr'):])+'index.html'):bad+=1;print('틀림 받는 화면',x,u,h)
    print('서른 가지 보내기와 받기 끝')
    for z,n in(('#t=//evil.com','모르는 주소'),('#t=%E0%A4%A','깨진 글자'),('#t=<img src=x onerror=alert(1)>','끼워 넣은 글')):
        g.goto('about:blank');g.goto(U+z);g.wait_for_timeout(500);ok(n,'찾지 못했습니다' in g.inner_text('#st') and g.get_attribute('#go','href').startswith('https://baroapp.kr/'),g.inner_text('#st'))
    g.goto('about:blank');g.goto(U);g.fill('#q','퇴직금');g.wait_for_timeout(900);n=g.locator('#r li').count();ok('말로 찾기',n>0);g.click('#r li button');ok('찾은 것이 초대장이 됨','퇴직' in g.inner_text('#tn'),g.inner_text('#tn'))
    g.fill('#q','ㅁㄴㅇㄹ');g.wait_for_timeout(500);ok('없는 말','맞는 도구가 없습니다' in g.inner_text('#n'))
    for v in('https://www.gipax.kr/teum/138/','https://baroapp.kr/apps/vat/','https://www.gipax.kr/minwage/','https://www.gipax.kr/proof/'):
        g.goto(v);g.wait_for_selector('#af-box a[href*="/invite/"]',timeout=5000,state='attached');h=g.get_attribute('#af-box a[href*="/invite/"]','href');g.goto(h);g.wait_for_timeout(700);ok('상자에서 보내기 '+v,g.inner_text('#st')=='',g.inner_text('#st')+h);print('   ',g.inner_text('#tn'))
    g.screenshot(path='/tmp/i1.png',full_page=True)
    m=b.new_context(viewport=dict(width=390,height=844));m.route('**/*',route);q=m.new_page();q.goto(K[2][1]);q.wait_for_timeout(900);ok('휴대폰에서 첫 화면에 바로 열기 단추',q.locator('#go').bounding_box()['y']<760,q.locator('#go').bounding_box());ok('가로 넘침 없음',q.evaluate('document.documentElement.scrollWidth')<=390);q.screenshot(path='/tmp/i2.png')
    ok('화면 오류 없음',not er,er);b.close()
print('틀림',bad);sys.exit(bad>0)
