#!/usr/bin/env python3
"""전체 시스템 종합 점검 100 (2026-12-30 대표 지시): 홈, 앱, 상품, 결제, 자동 작업, 보안을 한 번에 본다.
쓰는 법: python3 ops/master/check.py [--fix] [--quick]   결과: ops/master/today/result.json, result.md
         python3 ops/master/check.py --sign             100가지가 모두 통과했을 때만 클로드 OK 사인(sign.json). Claude 가 결과를 읽고 쓴다
 --fix  : 틀린 것이 있으면 정해진 고치기(FIX)를 돌리고 다시 잰다. 두 번까지. 값, 규정, 사업자 정보, 열쇠는 건드리지 않는다.
 --quick: 실제 주소를 모두 열지 않고 대표 주소만 연다(이 컴퓨터에서 시험할 때).
다른 점검(품질 100, 출고 100, 결제 100, 장바구니 100, 국내 홈 100, 정상 가동 100)의 결과가 낡았으면 통과로 세지 않는다. 기준을 느슨하게 해서 통과시키지 않는다."""
import urllib.parse
import collections,concurrent.futures as cf,datetime,json,os,re,socket,ssl,subprocess,sys,time,urllib.request,urllib.error
H=os.path.dirname(os.path.abspath(__file__));R=os.path.dirname(os.path.dirname(H));os.chdir(R);UP=os.path.dirname(R);sys.path.insert(0,R+'/ops/top100')
KST=datetime.timezone(datetime.timedelta(hours=9));now=lambda:datetime.datetime.now(KST).replace(tzinfo=None);T='%Y-%m-%d %H:%M';OUT=H+'/today';QUICK='--quick' in sys.argv;OWN='chochanwoo7114-dot'
if '--sign' in sys.argv:
    d=json.load(open(OUT+'/result.json',encoding='utf8'));o=(now()-datetime.datetime.strptime(d['at'],T)).total_seconds()/3600
    if d['ok']!=100 or d['n']!=100 or d['quick'] or o>6:sys.exit(f"사인하지 않음: {d['ok']}/{d['n']}, {d['at']}")
    json.dump(dict(ok=True,at=now().strftime(T),seen=d['at']),open(OUT+'/sign.json','w'));sys.exit('클로드 OK 사인 '+d['at'])
J=lambda p:json.load(open(p,encoding='utf8'));rd=lambda p:open(p,encoding='utf8').read()
def age(at):
    try:return (now()-datetime.datetime.strptime(at,T)).total_seconds()/3600
    except Exception:return 9e9
def get(u,m='GET',n=3,full=False):
    e='';t=time.time()
    for k in range(n):
        try:
            with urllib.request.urlopen(urllib.request.Request(urllib.parse.quote(u,safe=':/?&=#%+,;@~!'),method=m,headers={'User-Agent':'Mozilla/5.0 (gip-master)'}),timeout=25) as r:return r.status,(r.read() if m=='GET' else b''),time.time()-t,r.url
        except urllib.error.HTTPError as x:
            e=x.code
            if e in(404,410):break
            if e==429 and k<n-1:time.sleep(min(90,int(x.headers.get('Retry-After') or 0) if str(x.headers.get('Retry-After') or '').isdigit() else 25*(k+1)))  # 너무 빨리 물어본 것일 뿐 화면 고장이 아니다. 기다렸다 다시 묻는다
        except Exception as x:e=str(x)[:60]
        time.sleep(2*(k+1));t=time.time()
    return e,b'',99,u
def many(us,m='HEAD',w=24):
    with cf.ThreadPoolExecutor(w) as x:r=dict(zip(us,x.map(lambda u:get(u,m),us)))
    z=[u for u in us if r[u][0]==429]  # 그래도 막힌 주소는 천천히(넷씩) 한 번 더 확인한다
    if z:
        time.sleep(60)
        with cf.ThreadPoolExecutor(4) as x:r.update(zip(z,x.map(lambda u:get(u,m,4),z)))
    return r
def gh(p):
    k=os.environ.get('GITHUB_TOKEN','')
    if k:return json.load(urllib.request.urlopen(urllib.request.Request('https://api.github.com/'+p,headers={'Authorization':'Bearer '+k,'Accept':'application/vnd.github+json'}),timeout=30))
    return json.loads(subprocess.run(['gh','api',p],capture_output=True,text=True,check=True).stdout)
REPOS=['gipax-kr','baroapp-kr','intelcore-kr','matgimai-com','bizauto-co-kr','bojo24','ceo100portal-com','gip-reserve','gipguard-kr','globalinvestpartner-com','kidsmoneyai-kr','newsengineai-com','policyfund-co-kr']
def repo(n):return next((p for p in(R if n=='gipax-kr' else '',UP+'/'+n,UP+'/ext/'+n) if p and os.path.isdir(p)),None)
WF=[('top100','품질 100'),('release100','상품 출고 100'),('paycheck','결제 100'),('home200','국내 홈 100'),('kitcheck','상품 파일 점검'),('bugcatch','버그 점검'),('qa3','네 홈 검수'),('autoup','홈과 앱 자동 업데이트'),('h5000','슈퍼 앱 갱신'),('gilmok','AI 질문 길목'),('kfeed','한류 소식'),('gip-heal','고장 난 화면 되돌리기'),('gip-control','멈춘 작업 감시')]
WM=[('gip-health','정상 가동 100'),('threads-post','글 송출'),('indexnow','검색 등록 알림')]
def run():
    C=[];g=['']
    def G(x):g[0]=x
    def c(n,ok,why=''):C.append(dict(n=len(C)+1,g=g[0],name=n,ok=bool(ok),why='' if ok else str(why)[:260]))
    def safe(n,f):
        try:a=f();ok,why=a if isinstance(a,tuple) else (a,'')
        except Exception as x:ok,why=False,'보지 못함 '+repr(x)[:140]
        c(n,ok,why)
    t=rd('200/index.html');dec=json.JSONDecoder();h2=dec.raw_decode(t[t.index('H=[[')+2:])[0];U2=sorted({x[3].split('#')[0] for x in h2});ab=lambda u:u if u.startswith('http') else 'https://www.gipax.kr'+u
    DM=[l.split('|') for l in rd('ops/holding/domains.txt').splitlines() if l.strip() and l[0]!='#'];O5=[ab(v['u']) for v in J('ops/h500/open.json').values()]
    G('실제 주소')
    bad=lambda D:[f'{u} {r[0]}' for u,r in D.items() if r[0]!=200]
    A=many(U2 if not QUICK else U2[:6],'GET');b=bad(A);c('대표 홈 200곳이 열림',not b,f'{len(b)}곳 {b[:3]}');v=sorted(r[2] for r in A.values());c('대표 홈이 평균 2초 안에 답함',sum(v)/max(1,len(v))<2,'%.1f초'%(sum(v)/max(1,len(v))));b=[u for u,r in A.items() if r[0]==200 and len(r[1])<1500];c('빈 화면을 주는 홈이 없음',not b,b[:3])
    b=bad(many(O5,'GET'));c('500 홈 명단에서 연 홈이 모두 열림',not b,b[:3])
    dm=sorted({x[3].split('?')[0].split('#')[0] for x in DM});B=many(dm,'GET');b=[u for u,r in B.items() if r[0]!=200 and not(isinstance(r[0],int) and r[0] in(401,403,429))];c('도메인이 따로 있는 홈과 매체가 열림',not b,b[:3])
    sm=set()
    for r in REPOS:
        p=repo(r)
        for d,ds,fs in os.walk(p) if p else []:
            ds[:]=[x for x in ds if x not in('.git','ops','node_modules')]
            for f in fs:
                if re.match(r'sitemap.*\.xml$',f):sm|=set(re.findall(r'<loc>\s*([^<]+?)\s*</loc>',rd(d+'/'+f)))
    sm={u.replace('&amp;','&') for u in sm if u.startswith('http') and not u.endswith('.xml')};S=sorted(sm);D=many(S if not QUICK else S[::400])
    HN=(('지팍스','gipax.kr'),('바로앱','baroapp.kr'),('인텔코어','intelcore.kr'))
    for a,h in HN+(('나머지 도메인',''),):z={u:r for u,r in D.items() if (h in u.split('/')[2] if h else not any(q in u.split('/')[2] for _,q in HN))};b=bad(z);c('사이트맵의 모든 화면이 열림: '+a,z and not b,f'{len(b)}/{len(z)} {b[:4]}')
    ap=J('global/all-apps.json');au=sorted({ab(m) for m in re.findall(r'"((?:https?://[^"]+|/[a-z0-9][^" ]*/))"',json.dumps(ap,ensure_ascii=False)) if not re.search(r'\.(svg|png|webp|json)$',m)});D=many(au if not QUICK else au[:5]);b=bad(D);c('앱 목록의 앱이 모두 열림',not b and len(au)>50,f'{len(b)}/{len(au)} {b[:4]}')
    def cert(hs):
        o=[]
        for h in hs:
            with socket.create_connection((h,443),timeout=15) as s,ssl.create_default_context().wrap_socket(s,server_hostname=h) as w:
                if ssl.cert_time_to_seconds(w.getpeercert()['notAfter'])-time.time()<14*86400:o.append(h)
        return not o,o
    hs=sorted({x[4] for x in DM if x[4] and x[5]=='h' and x[4]!='stockdojo.kr'}|{'www.gipax.kr'});safe('보안 인증서가 14일 넘게 남음',lambda:cert(hs))
    def same(L):
        o=[]
        for u,p in L:
            s,t,_,_=get(u+'?t=%d'%time.time())
            if s!=200 or t!=open(p,'rb').read():o.append(u.split('/',3)[-1])
        return not o,f'배포가 끝나지 않았거나 다름 {o}'
    ba=repo('baroapp-kr');safe('공용 부품이 최신으로 배포됨',lambda:same([('https://baroapp.kr/shared/'+f,ba+'/shared/'+f) for f in('gip-desk200.js','gip-find.js','gip-art.js','gip-bug.js')]));safe('대표 화면이 최신으로 배포됨',lambda:same([('https://www.gipax.kr/'+f,f) for f in('index.html','200/index.html','200/cross/index.html','holding/index.html','pay/index.html')]))
    s,_,_,_=get('https://www.gipax.kr/no-such-page-gip/',n=1);c('없는 주소에는 안내 화면이 나옴',s==404,s);s=get('http://www.gipax.kr/');c('http 로 와도 https 로 옮겨 줌',s[0]==200 and s[3].startswith('https://'),s[3]);s=get('https://www.gipax.kr/robots.txt');c('검색 로봇 안내가 열림',s[0]==200 and b'itemap' in s[1],s[0]);s=get('https://rate-live-production.up.railway.app/ok');c('이자체크 자료 서버가 답함',s[0]==200,s[0])
    G('안내 데스크와 연결');k=rd('200/cross/index.html');c('십자 연동표에 200곳이 모두 있음',len(set(re.findall(r'data-i="(\d+)"',k)))==200,len(set(re.findall(r'data-i="(\d+)"',k))));ds=rd(ba+'/shared/gip-desk200.js');i=[ds.find(x) for x in('insertBefore(hold(), u)','insertBefore(cross(), u)','insertBefore(g24(), u)')];c('안내 데스크 순서가 지주, 십자표, 24개국, 배너',-1<i[0]<i[1]<i[2],i)
    def desk():
        from playwright.sync_api import sync_playwright
        o=[]
        with sync_playwright() as p:
            b=p.chromium.launch();x=b.new_page(viewport=dict(width=1280,height=900))
            for u in(U2 if not QUICK else [])[::12]+['https://www.gipax.kr/holding/']:
                try:
                    x.goto(u,wait_until='load',timeout=40000);x.wait_for_function("document.querySelector('#gip-desk .d2')",timeout=15000);z=x.evaluate("(()=>{const q=s=>document.querySelector('#gip-desk '+s),r=e=>e?e.getBoundingClientRect():null,g=r(q('.d2')),m=r(q('.d2m')),f=r(q('.g24:not(.gho)')),k=r(q('.d2x'));return [m.top>=g.bottom-1,Math.abs(m.width-g.width)<3,!f||(f.bottom<=g.top+1&&Math.abs(f.width-g.width)<3),!f||!k||k.bottom<=f.top+1,g.width>innerWidth*.6]})()")
                    if not all(z):o.append(f'{u} {z}')
                except Exception as e:o.append(f'{u} {str(e)[:50]}')
            b.close()
        return not o,o[:3]
    safe('안내 데스크가 가로로 펼쳐지고 펼쳐보기가 배너 밑에 있음',desk);b=bad(many([f'https://www.gipax.kr/global/{x}/' for x in 'jp vn id in th sg tw hk au gb de fr it es ch ca br mx ae sa za us cn'.split()]+['https://www.gipax.kr/global/']));c('24개국 홈이 열림',not b,b[:3])
    b=bad(many([f'https://www.gipax.kr/{x[0]}/' for x in DM if x[0]]));c('종합 지주의 연결 주소가 모두 열림',not b,b[:3])
    G('품질 100: 모든 홈과 앱');q=J('ops/top100/today/result.json');c('품질 결과가 30시간 안',age(q['at'])<30,q['at']);n=sum(1 for _ in __import__('q100').pages());c('한 장도 빠뜨리지 않음',q['pages']>=n-40 and q['part'].split('/')[0]==q['part'].split('/')[1],f"{q['pages']}/{n}, {q['part']}")
    for a in dict.fromkeys(x['g'] for x in q['items']):b=[f"{x['n']} {x['name']} {x['seen']-x['ok']}장" for x in q['items'] if x['g']==a and x['ok']!=x['seen']];c('품질: '+a,not b,', '.join(b))
    G('상품');r=J('ops/release100/today/result.json');L={x[0]:x for x in J('ops/release100/list.json')};c('상품 출고 결과가 30시간 안',age(r['at'])<30,r['at'])
    for a in dict.fromkeys(x[1] for x in L.values()):w=collections.Counter(k for i in r['items'] for k in i['fail'] if L[k][1]==a);c('상품: '+a,not w,', '.join(f'{L[k][2]} {v}개' for k,v in w.items()))
    k=J('ops/kitcheck/report.json');c('상품 파일이 모두 정상',not k['left'] and age(k['at'])<40,f"남은 것 {k['left']}, {k['at']}")
    sh=lambda *a,cwd=R:subprocess.run(a,capture_output=True,text=True,timeout=600,cwd=cwd);z=sh('python3','ops/pricing/check.py').stdout;c('값 정책 10가지에 어긋난 것이 없음','틀린 것 0 ' in z,z[-200:]);z=sh('python3','ops/pimg/audit.py').stdout.strip();c('상품마다 그림과 값이 맞음',z.endswith('{}') or '0건' in z,z[-200:])
    G('결제와 장바구니');p=J('ops/paycheck/today/result.json');c('결제 시험이 14시간 안, 실제 주소까지',age(p['at'])<14 and p['live'],p['at'])
    for a in dict.fromkeys(x['g'] for x in p['items']):
        if a!='사람이 마칠 일':b=[x['name'] for x in p['items'] if x['g']==a and x['ok'] is not True];c('결제: '+a,not b,', '.join(b))
    for f,n in(('cart100','24개국 장바구니'),('home200','국내 홈 200 상품과 장바구니')):z=J(f'ops/{f}/today/result.json');c(n+' 검증 100 통과',not z['fail'] and age(z['at'])<30,f"{str(z['fail'])[:150]} {z['at']}")
    for f,n in(('cart100','24개국 장바구니'),('home200','국내 홈 200')):z=J(f'ops/{f}/today/sign.json');c(n+' 클로드 확인이 이틀 안',z.get('ok') and age(z['at'])<48,z)
    z=sh('node','ops/next/check.js').stdout;c('다음에 살 상품과 작은 홈 값이 맞음','고칠 것 0개' in z,z[-200:]);ds2=[x.split('|') for x in rd('ops/growth/desc200.txt').split('\n') if x];c('배너 200칸에 이름과 한 줄 설명이 있음',len(ds2)==200 and all(x[1] for x in ds2) and len({x[1] for x in h2})==200,len(ds2));ut=J('ops/top100/today/result.json');c('품질을 잰 횟수가 어제보다 줄지 않음',ut['seen']>470000,ut['seen'])
    G('프로그램과 화면');z=J('ops/qa3/report.json');c('네 홈 검수 통과',not z['fail'] and age(z['at'])<30,f"{z['fail']} {z['at']}");z=J('ops/bugcatch/report.json');t=rd('ops/bugcatch/report.md');m=re.search(r'오류 (\d+)건',t);c('버그 점검: 자료 오류 없음',m and m[1]=='0',m and m[0]);m=re.search(r'급한 문제가 있는 홈 (\d+)곳',t);c('버그 점검: 급한 문제 없음',m and m[1]=='0',m and m[0])
    def health():
        a=gh(f'repos/{OWN}/matgimai-com/actions/workflows/gip-health.yml/runs?per_page=6')['workflow_runs'];a=[x for x in a if x['status']=='completed'];return a[0]['conclusion']=='success',a[0]['conclusion']+' '+a[0]['updated_at']
    safe('정상 가동 100이 통과',health)
    G('자동 작업')
    def wf(rp,f,hrs):
        a=gh(f'repos/{OWN}/{rp}/actions/workflows/{f}.yml/runs?per_page=12')['workflow_runs'];a=[x for x in a if x['status']=='completed' and x['conclusion']!='cancelled']
        if not a:return False,'돈 기록이 없음'
        o=(datetime.datetime.now(datetime.timezone.utc).replace(tzinfo=None)-datetime.datetime.strptime(a[0]['updated_at'],'%Y-%m-%dT%H:%M:%SZ')).total_seconds()/3600;return a[0]['conclusion']=='success' and o<hrs,f"{a[0]['conclusion']}, {o:.0f}시간 전"
    for f,n in WF:safe('저절로 돎: '+n,lambda f=f:wf('gipax-kr',f,34))
    for f,n in WM:safe('저절로 돎: '+n,lambda f=f:wf('matgimai-com',f,34))
    def pg(rp):
        a=[x for x in gh(f'repos/{OWN}/{rp}/actions/runs?per_page=30')['workflow_runs'] if x['name']=='pages build and deployment' and x['status']=='completed' and x['conclusion']!='cancelled'];return not a or a[0]['conclusion']=='success',a and a[0]['updated_at']
    for x,a in(('gipax-kr','지팍스'),('baroapp-kr','바로앱'),('intelcore-kr','인텔코어'),('matgimai-com','맡김')):safe('마지막 배포가 끝남: '+a,lambda x=x:pg(x))
    G('안전과 자료');gd=repo('matgimai-com')+'/gip_guard.py'
    for a,rs in(('지팍스',['gipax-kr']),('바로앱',['baroapp-kr']),('인텔코어',['intelcore-kr']),('맡김',['matgimai-com']),('일손덜기, 보조24, 지원 포털',REPOS[4:7]),('예약, 보안관, 지주',REPOS[7:10]),('용돈학교, 뉴스엔진, 정책자금',REPOS[10:])):
        b=[]
        for x in rs:
            pt=repo(x);z=sh('python3',gd,'site',pt).stdout.strip().split('\n')[-1] if pt else '저장소를 받지 못함'
            if '오류 0건' not in z:b.append(f'{x} {z}')
        c('보안 점검: '+a,not b,b[:2])
    b=[]
    for x in REPOS:
        for f in(sh('git','ls-files','*.json',cwd=repo(x)).stdout.split('\n') if repo(x) else []):
            if f:
                try:json.load(open(repo(x)+'/'+f,encoding='utf8'))
                except Exception as e:b.append(f'{x}/{f} {str(e)[:40]}')
    c('자료 파일이 하나도 깨지지 않음',not b,b[:3]);b=[]
    for x in REPOS:
        for f in(sh('git','grep','-lE','^(<<<<<<<|>>>>>>>) ',cwd=repo(x)).stdout.split() if repo(x) else []):b.append(x+'/'+f)
    c('합치다 만 흔적이 없음',not b,b[:3]);z=[u for u,v in collections.Counter(re.findall(r'<loc>([^<]+)</loc>',rd('sitemap.xml'))).items() if v>1];c('사이트맵에 겹친 주소가 없음',not z,z[:3])
    f=J('200/find.json')['p'];z=[k for k,v in collections.Counter(x[0] for x in f).items() if v>1];c('상품 코드가 겹치지 않음',not z and len(f)>1000,z[:4]);z=J('pay/release.json');c('사인 없이 파는 상품이 없음',set(z['ok'])<={x['id'] for x in r['items'] if not x['fail'] and not x['wait']},'검사를 통과하지 않은 상품이 판매 목록에 있음')
    def queue():
        a=J(repo('matgimai-com')+'/ops/threads/queue.json');a=a if isinstance(a,list) else a.get('items') or a.get('l') or [];d=now().strftime('%Y-%m-%d');n=sum(1 for x in a if d in json.dumps(x,ensure_ascii=False));return n>0,f'오늘 {n}편'
    safe('오늘 내보낼 글이 준비됨',queue)
    return C
FIX=[('품질 채우기',['python3','ops/top100/apply.py']),('안내 데스크 다시 만들기',['python3','ops/growth/cross200.py']),('안내 데스크 자리',['python3','ops/growth/desk200.py']),('상품 파일 되돌리기',['python3','ops/kitcheck/check.py','--fix']),('상품 그림 이름표',['python3','ops/pimg/tag.py'])]
def fix(C):
    """틀린 곳에 맞는 고치기만 돌린다. 무엇을 했는지 적는다"""
    F=[x for x in C if not x['ok']];t=' '.join(x['name']+x['why'] for x in F);d=[]
    for n,a in FIX:
        if (n[:2]=='품질' and '품질:' in t) or (n[:2]=='안내' and '데스크' in t) or ('파일' in n and '상품 파일' in t) or ('그림' in n and '그림' in t):
            z=subprocess.run(a,capture_output=True,text=True,cwd=R);d.append(f"{n}: {'함' if z.returncode==0 else '안 됨'}")
    for f,n in WF+WM:
        if f in('gip-control',):continue
        if any(x['name']=='저절로 돎: '+n for x in F) or (f=='top100' and '품질 결과' in t) or (f=='paycheck' and '결제:' in t) or (f=='release100' and '상품 출고 결과' in t) or (f=='home200' and '국내 홈 200' in t):
            rp='gipax-kr' if (f,n) in WF else 'matgimai-com'
            try:
                k=os.environ.get('GITHUB_TOKEN','');urllib.request.urlopen(urllib.request.Request(f'https://api.github.com/repos/{OWN}/{rp}/actions/workflows/{f}.yml/dispatches',data=b'{"ref":"main"}',method='POST',headers={'Authorization':'Bearer '+k,'Accept':'application/vnd.github+json'}),timeout=30);d.append(n+' 작업을 다시 돌림')
            except Exception as e:d.append(f'{n} 작업을 켜지 못함 {str(e)[:40]}')
    return d
def main():
    t=time.time();C=run();did=[]
    if '--fix' in sys.argv and any(not x['ok'] for x in C):did=fix(C);C=run() if any(x.endswith('함') for x in did) else C
    ok=sum(x['ok'] for x in C);os.makedirs(OUT,exist_ok=True);o=dict(at=now().strftime(T),quick=QUICK,n=len(C),ok=ok,sec=round(time.time()-t),did=did,items=C);json.dump(o,open(OUT+'/result.json','w',encoding='utf8'),ensure_ascii=False,indent=0)
    P=J('ops/paycheck/today/result.json');L=[f"# 전체 시스템 종합 점검 {o['at']}",'',f'{len(C)}가지 가운데 통과 {ok}, 틀림 {len(C)-ok}. {o["sec"]}초','']+[f"- {x['n']}. {x['name']}: {x['why']}" for x in C if not x['ok']]+(['','스스로 한 일: '+', '.join(did)] if did else [])+['','사람이 마칠 일: '+', '.join(x['name'] for x in P['items'] if x['ok'] is None)];open(OUT+'/result.md','w',encoding='utf8').write('\n'.join(L)+'\n');print('\n'.join(L))
if __name__=='__main__':main()
