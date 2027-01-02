#!/usr/bin/env python3
"""혁신 앱 1,000개를 모두 열어 진짜로 써 본다: 적고, 누르고, 결과를 읽고, 다시 열어 남았는지 본다. 틀림 0이어야 올린다. python3 ops/app1000/web.py [a1 b2 ...]"""
import http.server,threading,os,sys,json,re,time
from playwright.sync_api import sync_playwright
O=os.path.dirname(os.path.abspath(__file__));os.chdir(os.path.dirname(os.path.dirname(O)));A=json.load(open(O+'/apps.json',encoding='utf8'));only=sys.argv[1:]
class H(http.server.SimpleHTTPRequestHandler):
    def log_message(s,*a):pass
s=http.server.ThreadingHTTPServer(('127.0.0.1',0),H);P=s.server_address[1];threading.Thread(target=s.serve_forever,daemon=True).start();B=f'http://127.0.0.1:{P}';bad=[]
def use(p,x):
    k=x[4];cl=lambda t:p.locator('#t button',has_text=t).first.click();T=lambda q='#t':p.locator(q).inner_text();clip=lambda:p.evaluate('window.__c')
    def need(c,m):
        if not c:raise AssertionError(m)
    if k=='F':
        f=p.locator('#t form input[type=text]')
        for i in range(3):f.nth(i).fill(f'시험{i}')
        cl('장부에 넣기');need('1건' in T('#t .big'),'접수 수');n=p.locator('#t .cs .st li').count()
        for i in range(n-1):p.locator('#t .cs .row button').first.click()
        need('끝남 1건' in T('#t .big'),'끝까지 넘기기');f.nth(0).fill('둘째');cl('장부에 넣기');cl('보고할 글 복사');need('둘째' in clip(),'보고 글');p.reload();need('둘째' in T(),'다시 열기')
    elif k=='C':
        a=T('#t .rs');need(re.search(r'\d',a) and 'NaN' not in a,'셈');i=p.locator('#t .gr input').all();
        for z in i:z.fill('0')
        need('NaN' not in T('#t .rs') and 'Infinity' not in T('#t .rs'),'0 넣기');i[0].fill('12345');cl('예시로 되돌리기');need(T('#t .rs')==a,'되돌리기');cl('결과 복사');need(x[1] in clip(),'복사')
    elif k=='K':
        c=p.locator('#t .ck input[type=checkbox]');c.nth(0).check();cl('남은 것만 복사');need('남은 것' in clip(),'남은 것');
        for i in range(1,c.count()):c.nth(i).check()
        need('모두 됐습니다' in T('#t .big'),'모두');p.reload();need('모두 됐습니다' in T('#t .big'),'다시 열기')
    elif k=='T':
        i=p.locator('#t .gr input')
        for n in range(i.count()):i.nth(n).fill(f'칸{n}값')
        t=T('#t .pp');need(all(f'칸{n}값' in t for n in range(i.count())) and '{' not in t and '채우세요' not in t,'글');cl('글 복사');need('칸0값' in clip(),'복사');i.nth(0).fill('900101-1234567');p.evaluate('window.__c=""');cl('글 복사');need(not clip(),'주민번호 막기')
    elif k=='R':
        p.locator('#t tbody tr').nth(1).locator('select').first.select_option('5');need(p.locator('#t .rk li').count()==3,'순서');cl('견줄 것 더하기');need(p.locator('#t .rk li').count()==4,'더하기');v=[int(re.sub(r'\D','',z)) for z in p.locator('#t .rk span').all_inner_texts()];need(v==sorted(v,reverse=True),'차례')
    elif k=='S':
        p.locator('#t input[type=date]').fill('2027-06-16');p.locator('#t input[type=date]').dispatch_event('change');need('일(' in T('#t .pl') and '(토)' not in T('#t .pl') and '(일)' not in T('#t .pl'),'날짜');p.locator('#t .pl input').first.check();cl('일정 복사');need('202' in clip(),'복사')
        with p.expect_download() as d:cl('달력에 넣기')
        t=open(d.value.path(),encoding='utf8').read();need(t.count('BEGIN:VEVENT')==p.locator('#t .pl li').count(),'달력')
    elif k=='D':
        for i in range(3):
            p.locator('#t .sg button').nth(i).click();need(p.locator('#t .dd li').count()>=3,'할 일')
            while p.locator('#t .dd button').count():p.locator('#t .dd button').first.click()
        cl('한 일과 시각 복사');need(clip().count('202')>=9,'기록')
    elif k=='E':
        c=p.locator('#t .ck input')
        for i in range(c.count()):
            c.nth(i).check();need(p.locator('#t .bf li').count()>=1,'혜택')
        p.locator('#t .bf button').first.click();need('물어봄' in T('#t .bf'),'물어봄');cl('물어볼 것 복사');need('마감' in clip(),'복사')
    elif k=='M':
        need(p.locator('#t tbody tr').count()>=1,'예시');cl('결과 복사');need(x[1] not in clip() and len(clip())>10,'복사')
        with p.expect_download() as d:cl('엑셀로 받기')
        need(open(d.value.path(),encoding='utf8').read().startswith('\ufeff"'),'엑셀');cl('칸 비우기');need('NaN' not in T(),'빈칸')
    elif k=='G':
        a=p.locator('#t tbody').inner_text();cl('차례 바꾸기');need(p.locator('#t tbody').inner_text()!=a,'차례');n=p.locator('#t .ch button').first;w=n.inner_text();n.click();need(w not in [z.split('\t')[-1] for z in p.locator('#t tbody').inner_text().split('\n')],'빼기')
    elif k=='L':
        need('예시' in T(),'예시');b=float(p.locator('#t .fd input').nth(1).input_value());up=p.evaluate("C1.parse('L',AP.p).o")=='>'
        for z,h in((b+1 if up else b-1,1),(b-1 if up else b+1,0)):
            p.locator('#t form input').fill(str(z));cl('기록하기');need((p.locator('#t .jd.hit').count()==1)==bool(h),'알림')
        p.reload();need('기록 2번' in T(),'다시 열기')
    elif k=='O':
        cl('명령 만들기');cl('보낼 글과 주소 복사');u=re.search(r'#m=[\w-]+',clip())[0];n=p.locator('#t .cs tbody tr').count();q=p.context.new_page();q.goto(p.url.split('#')[0]+u);q.locator('#t select').select_option(index=1)
        for c in q.locator('#t .ck input').all():c.check()
        q.locator('#t .sg button',has_text='끝남').click();q.locator('#t button',has_text='회신 글 만들어 복사').click();r=q.evaluate('window.__c');q.close();need(r and r.startswith('[회신]'),'회신 글');p.locator('#t .cs textarea').fill(r);cl('회신 넣기');need(f'끝남 1곳, 답 없음 {n-1}곳' in T('#t .cs .big'),'모으기');cl('답 없는 곳에 다시 알리기');need('다시 알림' in clip(),'다시 알림');p.reload();need('끝남 1곳' in T(),'다시 열기')
t0=time.time()
with sync_playwright() as q:
    b=q.chromium.launch();N=0
    for w in((1280,390) if not only else (390,1280)):
        c=None
        for i,x in enumerate(A):
            if only and x[0] not in only:continue
            if c is None or i%100==0:
                if c:c.close()
                c=b.new_context(viewport=dict(width=w,height=800),accept_downloads=True);c.add_init_script("window.__c='';try{Object.defineProperty(navigator,'clipboard',{value:{writeText:function(t){window.__c=t;return Promise.resolve()}}})}catch(e){}");c.route('**/*',lambda r:r.continue_() if '127.0.0.1' in r.request.url else r.abort());p=c.new_page();p.set_default_timeout(4000);er=[];p.on('pageerror',lambda e:er.append(str(e)))
            er.clear()
            try:
                p.goto(f'{B}/app1000/{x[0]}/')
                if w==1280 or only:use(p,x)
                elif x[4] in 'OF':use(p,x)
                if p.evaluate('document.documentElement.scrollWidth>innerWidth+1'):raise AssertionError(f'{w} 옆으로 넘침')
                m=p.evaluate("[].filter.call(document.querySelectorAll('#t button,#t select,#t input:not([type=checkbox])'),e=>e.offsetHeight&&e.getBoundingClientRect().height<43.5).length")
                if m:raise AssertionError('누르는 곳 44픽셀 미만 %d'%m)
                if er:raise AssertionError('오류 '+er[0][:120])
            except Exception as e:bad.append((x[0],x[1],w,str(e).split('\n')[0][:160]));print('틀림',bad[-1],flush=True)
            N+=1
        c.close()
    if not only:
        for w in(1280,390):
            p=b.new_page(viewport=dict(width=w,height=800));p.route('**/*',lambda r:r.continue_() if '127.0.0.1' in r.request.url else r.abort());er=[];p.on('pageerror',lambda e:er.append(str(e)));p.goto(B+'/app1000/')
            for v,o in(('me','org'),('org','me')):
                p.click('#g-'+v);p.wait_for_timeout(80)
                if not p.locator('#'+v).is_visible() or p.locator('#'+o).is_visible() or p.locator(f'#{v} a[href^="/app1000/"]').count()!=10 or p.locator('#order').is_visible()!=(v=='org'):bad.append(('홈',v,w,'주민과 기관 나누기'))
                if p.evaluate('document.documentElement.scrollWidth>innerWidth+1'):bad.append(('홈',v,w,'넘침'))
            for i in range(10):
                p.locator('.tb button').nth(i).click();p.wait_for_timeout(60)
                if p.locator('#fo .mo a').count()!=12:bad.append(('홈',i,w,'목록'))
            for i in range(p.locator('.qk button').count()):
                p.locator('.qk button').nth(i).click();p.wait_for_timeout(40)
                if not p.locator('#fo .mo a').count():bad.append(('홈',p.locator('.qk button').nth(i).inner_text(),w,'찾기 없음'))
            p.locator('#q').fill('ㅁㄴㅇㄹ');p.wait_for_timeout(300)
            if '다른 낱말' not in p.locator('#fo').inner_text():bad.append(('홈','없는 말',w,''))
            p.locator('#q').fill('');p.wait_for_timeout(300)
            for g in 'abcdefghij':
                p.goto(f'{B}/app1000/{g}/')
                if p.locator('.mo a').count()!=100 or p.evaluate('document.documentElement.scrollWidth>innerWidth+1'):bad.append((g,'분야',w,'목록이나 넘침'))
            if er:bad.append(('홈',er[0],w,''))
            p.goto(B+'/app1000/our/#'+__import__('base64').urlsafe_b64encode('{"n":"시험시청","g":"ef"}'.encode()).decode().rstrip('='));p.wait_for_timeout(300)
            if '시험시청' not in p.inner_text('h1') or p.locator('#o a').count()!=200:bad.append(('첫 화면','',w,''))
    b.close()
json.dump(dict(n=N,bad=bad,t=round(time.time()-t0)),open(O+'/web.json','w',encoding='utf8'),ensure_ascii=False)
print('눌러 본 횟수',N,'틀림',len(bad),round(time.time()-t0),'초');sys.exit(bool(bad))
