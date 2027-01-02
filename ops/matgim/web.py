# 맡김 비서 화면 시험: 기능 120가지를 모두 눌러 보고, 맡기기부터 끝내기까지 해 본다
import os,sys,json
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
U='https://www.gipax.kr/matgimai/do/'
with sync_playwright() as p:
    b=p.chromium.launch();c=b.new_context(viewport=dict(width=1280,height=900),timezone_id='Asia/Seoul',permissions=['clipboard-read','clipboard-write'],accept_downloads=True);c.route('**/*',route);g=c.new_page();er=[];g.on('pageerror',lambda e:er.append(str(e)[:200]))
    g.clock.install(time='2027-01-04T10:00:00+09:00');g.goto(U);g.wait_for_timeout(300);tick=lambda n=60:g.clock.run_for(n)
    ms=lambda:g.inner_text('#ms')
    def add(s):g.fill('#q',s);g.click('#f .go');tick()
    def job(t):g.click('#t-jobs');g.click(f'#jl .t:has-text("{t}")');tick()
    add('금요일까지 견적서 보내기');ok('한 줄 맡기기','1월 8일(금)' in ms(),ms())
    add('비밀번호는 abcd1234');ok('비밀번호 막기','저장하지 않습니다' in ms() and 'abcd1234' not in (g.evaluate("localStorage.getItem('mg1')") or ''),ms());g.fill('#q','')
    add('오늘 프린터 12만 원 구매');ok('급한 일','프린터' in g.inner_text('#b0'));g.click('#b0 li:has-text("프린터") [data-a=go]');tick();ok('확인 카드','120,000원' in g.inner_text('.ok'),g.inner_text('#pn')[:200]);g.click('.ok [data-a=yes]');tick();ok('확인 뒤 시작',g.locator('.ok').count()==0)
    job('프린터');g.fill('#e3','150000');g.click('#jb [data-a=sv]');tick();g.keyboard.press('Escape');g.click('#t-today');ok('늘어난 금액 다시 묻기','30,000원 늘었습니다' in g.inner_text('.ok'),g.inner_text('#pn')[:300]);g.click('.ok [data-a=no]');tick();ok('그만두기',g.locator('.ok').count()==0)
    add('오늘 오후 2시 거래처 회의');add('오늘 오후 2시 30분 치과 예약');ok('겹친 약속','겹칩니다' in g.inner_text('#clash'));g.click('#clash [data-a=mv]');tick();ok('옮기면 풀림','없습니다' in g.inner_text('#clash'),g.inner_text('#clash'))
    g.click('#ms [data-a=undo]');tick();ok('되돌리기','겹칩니다' in g.inner_text('#clash'))
    add('매주 월요일 9시 재고 세기');job('재고');g.fill('#pf','장부 확인');g.click('#jb [data-a=fin2]');tick();ok('되풀이 다음 일','1월 11일(월)' in ms(),ms())
    job('견적서');g.fill('#sn','값 확인');g.click('#jb [data-a=sta]');tick();g.fill('#sn','보내기');g.click('#jb [data-a=sta]');tick();g.click('#jb [data-a=bck]');tick();ok('거꾸로 날짜','1월 6일' in g.inner_text('#j-steps'),g.inner_text('#j-steps'))
    g.click('#jb [data-a=shv]');tick();u=g.evaluate('navigator.clipboard.readText()');ok('보내기 주소','#add=' in u,u);g.click('#j-app [data-a=app]');g.wait_for_timeout(700);tick();ok('앱 찾기',g.locator('#apo a').count()>0,g.inner_text('#apo'));g.keyboard.press('Escape')
    g2=c.new_page();g2.goto(u);g2.wait_for_timeout(300);ok('보기만 하는 주소','견적서' in g2.inner_text('#in') and g2.locator('#in [data-a=acc]').count()==0,g2.inner_text('#in'));g2.close()
    import base64
    en=lambda o:base64.urlsafe_b64encode(json.dumps(o,ensure_ascii=False).encode()).decode().rstrip('=')
    g3=c.new_page();g3.goto(U+'#add='+en({'t':'<img src=x onerror=alert(1)> 확인','url':'https://evil.com/'}));g3.wait_for_timeout(300);ok('끼워 넣은 글 막기',g3.locator('#in img').count()==0 and 'evil' not in g3.inner_text('#in'));g3.click('#in [data-a=acc]');ok('받기','받았습니다' in g3.inner_text('#ms'));g3.close()
    g.goto('about:blank');g.goto(U);tick(300);ok('닫았다 열어도 남음','견적서' in g.inner_text('#pn'))
    # 글 도구 모두
    g.click('#t-write')
    for k in g.eval_on_selector_all('#wm [data-a=wk]','e=>e.map(x=>x.dataset.i)'):
        g.click(f'#wm [data-i={k}]');g.click('#wp [data-a=mk]');tick();t=g.inner_text('#wo');ok('글 도구 '+k,len(t)>12 and 'undefined' not in t and 'NaN' not in t,t[:200])
    g.click('#wm [data-i=promise]');g.click('#wp [data-a=mk]');g.click('#wo [data-a=prx]');tick();ok('약속 모두 맡기기','3건' in ms(),ms())
    # 목표, 기록, 돈
    g.click('#t-goal');g.fill('#gt','여행 갈 돈 모으기');g.fill('#gb','2027-04-04');g.fill('#ga','900,000');g.click('#gn [data-a=goal]');tick();ok('목표 셈','한 주에' in g.inner_text('#gl'),g.inner_text('#gl')[:200]);g.check('#gl ol input >> nth=0');tick();ok('걸음 끝내기','1걸음' in g.inner_text('#gl'))
    g.fill('#tn','손님');g.fill('#tu','명');g.click('#track [data-a=tra]');tick();g.fill('#track input[type=number]','14');g.click('#track [data-a=trv]');tick();ok('기록판','2명' in g.inner_text('#track'),g.inner_text('#track'));g.click('#cmp [data-a=cmp]');ok('견주기','큰 상자' in g.inner_text('#cmo .s'),g.inner_text('#cmo'))
    g.fill('#mn','창고 구독');g.fill('#ma','9900');g.check('#mr');g.click('#money [data-a=moa]');tick();ok('쓴 돈','9,900원' in g.inner_text('#money'))
    # 기능 120가지 누르기
    n=g.locator('.f4 a[data-f]').count();L=g.locator('.f4 li a').count();ok('기능 수',L==120,L);w=0
    for i in range(n):
        a=g.locator('.f4 a[data-f]').nth(i);f=a.get_attribute('data-f');before=len(er);a.evaluate('e=>e.click()');tick(80);m=ms();dl=g.evaluate("document.getElementById('jb').open");act=g.evaluate("document.activeElement&&document.activeElement.id||''")
        if len(er)>before or not(act or dl):w+=1;print('틀림 기능',f,act,er[-1:] )
        if dl:g.keyboard.press('Escape')
    ok(f'기능 {n}가지가 제자리로 감',w==0,w)
    # 규칙
    g.click('#t-rule');g.fill('#blk','대출');g.click('#block [data-a=rbl]');tick();add('내일 대출 서류 내기');job('대출');g.click('#jb [data-a=go]');tick();ok('막을 말','시작하지 않기로' in ms(),ms());g.keyboard.press('Escape')
    g.click('#t-rule')
    with g.expect_download() as d:g.click('[data-a=exp]')
    f=d.value.path();g.click('[data-a=cla]');tick();ok('모두 지우기','모두 지웠습니다' in ms());g.set_input_files('#imf',f);g.wait_for_timeout(300);tick();ok('파일 합치기','합쳤습니다' in ms(),ms());g.click('#t-rule');g.check('#temp input');tick();g.click('#t-jobs');ok('흔적 안 남기기',' 0건' in g.inner_text('#jl'),g.inner_text('#jl'));g.click('#t-rule');g.uncheck('#temp input');tick();g.click('#t-jobs');ok('돌아오기','견적서' in g.inner_text('#jl'))
    # 배우기
    g.evaluate("""()=>{let s=JSON.parse(localStorage.getItem('mg1'));for(let i=0;i<3;i++)s.t.push({id:'zz'+i,t:'거래처 미팅 '+i,kind:'회의',due:'2027-01-0'+(i+1),fd:'2027-01-0'+(i+3),time:'14:00',st:4,steps:[],c:'2027-01-01',mv:'2027-01-01',m:1,ro:'나',sec:0});localStorage.setItem('mg1',JSON.stringify(s))}""");g.goto('about:blank');g.goto(U);tick(300);g.click('#t-mem');t=g.inner_text('#mn2');ok('배우기','평균 2일 늦게' in t and '오후 2시에 자주' in t,t);add('다음 주 수요일 협회 회의');ok('배운 시간 넣기','오후 2시' in ms(),ms())
    g.click('#t-today');g.screenshot(path='/tmp/m1.png',full_page=True);g.click('#t-jobs');g.screenshot(path='/tmp/m2.png')
    for k in('today','jobs','goal','write','mem','rule'):
        g.click('#t-'+k);tick();ok('가로 넘침 없음 '+k,g.evaluate('document.documentElement.scrollWidth')<=1280)
    s=c.storage_state();m=b.new_context(viewport=dict(width=390,height=844),timezone_id='Asia/Seoul',storage_state=s);m.route('**/*',route);q=m.new_page();q.on('pageerror',lambda e:er.append('휴대폰 '+str(e)[:150]));q.goto(U);q.wait_for_timeout(500)
    for k in('today','jobs','goal','write','mem','rule'):
        q.click('#t-'+k);q.wait_for_timeout(50);ok('휴대폰 넘침 없음 '+k,q.evaluate('document.documentElement.scrollWidth')<=390,q.evaluate("[...document.querySelectorAll('#pn *')].filter(e=>e.getBoundingClientRect().right>391).slice(0,3).map(e=>e.outerHTML.slice(0,90))"))
    q.click('#t-today');q.evaluate('scrollTo(0,0)');q.screenshot(path='/tmp/m3.png');q.click('#t-jobs');q.click('#jl .t >> nth=0');q.wait_for_timeout(100);q.screenshot(path='/tmp/m4.png')
    ok('화면 오류 없음',not er,er[:5]);b.close()
print('틀림',bad);sys.exit(bad>0)
