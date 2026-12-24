'''현지어 앱 검수 100. 쓰는 법: python3 ops/localqa/run.py [나라/앱 ...]
90가지는 화면을 직접 열어 자동으로, 10가지(91~100)는 Claude 가 원문을 읽고 review.json 에 적는다.
글이나 계산이 바뀌면 지문(hash)이 달라져 OK 가 저절로 풀린다. 100가지를 모두 통과해야 ok.json 에 오른다.'''
import os,re,sys,json,time,hashlib,subprocess,datetime,tempfile
from playwright.sync_api import sync_playwright
H=os.path.dirname(os.path.abspath(__file__));R=os.path.abspath(H+'/../..')+'/';sys.path.insert(0,H)
from countries import C,SCRIPT,LS,BAD
import golden
CK='''html 언어 표시|화면 제목이 현지 문자|검색 설명이 현지어|첫 제목이 현지 문자|현지어 화면에 한글 없음|현지어 화면에 영어 문장 안 섞임|한국어 화면이 한국어로 나옴|다른 나라 문자 안 섞임|깨진 글자 없음|같은 낱말 겹침 없음
전각·반각 문장부호|라틴 글에 전각 부호 없음|괄호 짝|따옴표 짝|부호 앞 빈칸 없음|안내문 끝맺음|그 나라 철자|자주 틀리는 표기 없음|단수와 복수|글자 체계(간체·일본 한자)
돈 표시 기호|다른 나라 돈 기호 없음|천 단위 쉼표·점|날짜 순서와 달 이름|연도 네 자리|퍼센트 표기|거리·무게 단위|소수 자리|예시 값이 채워짐|전화 글자와 거는 번호 일치
모든 칸에 이름|처음 값으로 결과 나옴|0을 넣어도 정상|빈칸이어도 정상|아주 큰 수도 정상|음수를 막음|소수점 입력|모든 선택지|빈 날짜|긴 글 입력
결과 제목 있음|이상한 값 없음|결과 줄에 이름과 값|날짜 순서대로|날짜가 올바름|바꾸면 결과가 바뀜|처음 값으로 되돌리기|같은 값이면 같은 결과|음수 날짜 안 보임|검산값과 일치
글이 만들어짐|편지는 언제나 현지어|날짜가 들어감|이름이 들어감|금액 자리 표기|빈 자리 없음|복사|파일로 받기|보내기 단추|인쇄 화면
달력 파일|달력 형식|하루 전 알림|다시 열어도 남음|기록 넣기|기록 지우기|빈 기록 막기|입력을 밖으로 안 보냄|고른 언어 기억|저장이 막혀도 열림
컴퓨터 1280 넘침 없음|휴대폰 390 넘침 없음|작은 휴대폰 320 넘침 없음|글자 크기|글자 대비|누르는 크기|그림 설명|큰 제목 하나|키보드로 이동|글자 확대 200%
안쪽 연결 정상|바깥 연결 https|대표 주소|공유 그림|설치 정보|아이콘|검색 정보|사이트맵|나라 목록에 있음|오류 없음
현지인이 쓰는 자연스러운 문장|말투와 높임|제목과 실제 기능이 같음|한국어판과 뜻이 같음|계산이 적힌 규칙과 같음|법 이름과 조항|기관 이름과 번호|과장·보장 표현 없음|예시 이름과 회사|책임 범위 안내'''.replace('\n','|').split('|')
assert len(CK)==100,len(CK)
GR=['언어','맞춤법과 부호','숫자·날짜·돈','입력','결과와 계산','완성되는 글','달력과 저장','화면','연결과 검색','Claude 가 읽고 확인']
TODAY=datetime.date.today()
def srcs():
    o={}
    for c in('us','cn','jp','in','id'):
        t=open(f'{R}local/{c}/t.js').read();o[c+'/']=t
        for d in os.listdir(f'{R}local/{c}'):
            if os.path.exists(f'{R}local/{c}/{d}/t.js'): o[f'{c}/{d}/']=open(f'{R}local/{c}/{d}/t.js').read()
    return o
fp=lambda s:hashlib.sha256(s.encode()).hexdigest()[:16]
TXT='''()=>{const a=[...document.querySelectorAll('header,main,footer')].map(e=>e.innerText).join('\\n');return a}'''
def run(only=None):
    S=srcs();gold=golden.G();rev=json.load(open(H+'/review.json')) if os.path.exists(H+'/review.json') else {}
    sm=open(R+'sitemap.xml').read();res={}
    port=8143;sv=subprocess.Popen(['python3','-m','http.server',str(port),'-d',R],stdout=-3,stderr=-3);time.sleep(1);B=f'http://127.0.0.1:{port}/'
    with sync_playwright() as p:
        b=p.chromium.launch()
        def ctx(w,**k):
            x=b.new_context(viewport=dict(width=w,height=900),accept_downloads=True,service_workers='block',**k);x.route('**/*',lambda r:r.continue_() if '127.0.0.1' in r.request.url else r.abort());return x
        X=ctx(1280,permissions=['clipboard-read','clipboard-write']);X9=ctx(390)
        XN=ctx(1280);XN.add_init_script("Object.defineProperty(window,'localStorage',{get(){throw new Error('no')}})")
        for u,src in sorted(S.items()):
            if only and u.strip('/') not in only: continue
            print('.',u,file=sys.stderr,flush=True);c=u[:2];kr,langs,loc,cur,num,script,dr,dist,sp=C[c];F={};
            def f(n,ok,why=''):
                if not ok: F.setdefault(n,str(why)[:160])
            html=open(f'{R}local/{u}index.html').read();er=[];ext=[]
            g=X.new_page();g.set_default_timeout(8000);g.on('pageerror',lambda e:er.append(str(e)));g.on('console',lambda m:er.append(m.text) if m.type=='error' and 'ERR_FAILED' not in m.text else None);g.on('request',lambda r:ext.append((r.method,r.url,r.post_data or '')))
            g.goto(B+'local/'+u,wait_until='domcontentloaded');g.evaluate('localStorage.clear()');g.reload(wait_until='domcontentloaded')
            T=g.evaluate("({def:T.def,cur:T.cur,id:T.id,share:T.share||'',langs:T.langs.map(x=>x[0]),f:T.f.map(x=>[x.k,x.t]),doct:T.x.doct[T.def]||'',dk:T.x.doct.ko||''})")
            for lg in T['langs']:
                g.goto(B+'local/'+u+'?l='+lg,wait_until='domcontentloaded');g.wait_for_timeout(20)
                t=g.evaluate(TXT);m=g.inner_text('.m');doc=g.inner_text('#doc');call=g.inner_text('#call');vals=' '.join(g.evaluate("[...document.querySelectorAll('#fm input:not([type=checkbox])')].map(e=>e.value)"));opts=g.evaluate("[...document.querySelectorAll('#fm option')].map(e=>e.textContent)");full0=t.replace(doc,'').replace(call,'') if lg not in(T['def'],'ko') else '';full=t+'\n'+doc+'\n'+call+'\n'+'\n'.join(opts)
                sc=SCRIPT[LS.get(lg,'Latn')];body=re.sub(r'한국어|中文|日本語|हिन्दी|English|Español|Bahasa Indonesia','',full0 or full)
                f(1,g.evaluate('document.documentElement.lang').split('-')[0]==lg,lg)
                h1=g.inner_text('.hero h1');f(4,re.search(sc,h1),h1)
                if lg!='ko':
                    k=re.search('[가-힣][^\n]{0,20}',body);f(5,not k,k and k[0])
                else: f(7,all(re.search('[가-힣]',x) for x in [h1,g.inner_text('#oh') if not re.fullmatch(r'(?:Rp|[\W\d])*',g.inner_text('#oh')) else '가']+g.evaluate("[...document.querySelectorAll('#fm label')].map(e=>e.textContent)") if x.strip() not in('GST',)),h1)
                if lg in('zh','ja','hi'):
                    z=re.sub(r'https?://\S+|\S+@\S+|[\w.]+\.(?:gov|org|jp|cn|kr|in|com|go)\S*|Assembly Daily News|RBI Responsible[^.,।]*Directions, 2026','',full0 or t);k=re.search(r'(?:\b[A-Za-z]{3,}\b[ ,]+){4,}',z);f(6,not k,k and k[0])
                if lg=='id': k=re.search(r'\b(the|your|and|with|please|for the)\b',body,re.I);f(6,not k,k and k[0])
                if lg in('en','es'): k=re.search(r'[\u0600-\u06ff\u0e00-\u0e7f\u0400-\u04ff\u3040-\u30ff\u4e00-\u9fff]',body.replace('ja',''));f(8,not k,k and k[0])
                else: k=re.search(r'[\u0600-\u06ff\u0e00-\u0e7f\u0400-\u04ff]',body);f(8,not k,k and k[0])
                f(9,not re.search('\ufffd|&amp;|&lt;|\\\\n|\\\\u',full),'깨짐')
                k=re.search(r'\b([A-Za-z]{2,})[ ]+\1\b',body);f(10,not k or k[1].lower() in('masing',),k and k[0])
                if lg in('zh','ja'):
                    J='[\u3040-\u30ff\u4e00-\u9fff]';k=re.search(J+r'[,:?!;(]|[,:?!;)]'+J+r'|"[^"\n]*'+J,body);f(11,not k,k and body[max(0,k.start()-8):k.end()+8])
                    enc='gb2312' if lg=='zh' else 'cp932';q=''.join(sorted({z for z in body if '\u4e00'<=z<='\u9fff' and not z.encode(enc,'ignore')}));f(20,not q,q)
                elif lg!='ko': k=re.search('[，。：；？！（）]',body);f(12,not k,k and k[0])
                for a,z in('()','（）','「」','[]'): f(13,body.count(a)==body.count(z),a+z)
                f(14,body.count('“')==body.count('”') and body.count('"')%2==0,'따옴표')
                k=re.search(r'[A-Za-z가-힣\u4e00-\u9fff] [,;:?!。，](?=\s|$)',body);f(15,not k,k and body[max(0,k.start()-8):k.end()+3])
                no=g.evaluate("[...document.querySelectorAll('#no li')].map(e=>e.textContent)");f(16,no and all(re.search(r'[.。।)）]$',x) for x in no),[x[-8:] for x in no])
                spx=('en-US' if c=='us' else 'en-GB') if lg=='en' else lg;pat=BAD.get(spx);k=pat and re.search(pat,body,re.I)
                f(17 if lg in('en',) else 18,not k,k and k[0])
                if lg!='ko' and BAD.get('ko'): pass
                k=lg=='en' and re.search(r'(?:^|[^\d.,])1 (?:days|months|years|weeks|hours|steps|chapters)\b|\b[2-9]\d* (?:day|month|year|week|hour)\b(?! (?:wage|limit|window|inquiry|period|rule))',body);f(19,not k,k and k[0])
                sym={'USD':r'\$','CNY':'[¥￥元]','JPY':'[¥￥円]','INR':'₹','IDR':'Rp'}
                if re.search(r'money|M\(',src): 
                    f(21,re.search(sym[T['cur']],full) or T['cur'] and not re.search(r"M\(|money\(",src.split('function(v)')[-1]),'기호 없음')
                    bad={k_:v for k_,v in dict(USD=r'\$\d',INR=r'₹',IDR=r'Rp\s?\d',EUR='€',KRW='₩').items() if k_!=T['cur']};k=[a for a,v in bad.items() if re.search(v,full)];f(22,not k,k)
                nums=re.findall(r'(?<![\d.,])\d{1,3}(?:[.,]\d{2,3})+(?![\d])',re.sub(r'\d{4,}[-\d]*','',m+doc))
                ok=dict(us=r'\d{1,3}(,\d{3})*(\.\d+)?',cn=r'\d{1,3}(,\d{3})*(\.\d+)?',jp=r'\d{1,3}(,\d{3})*(\.\d+)?',id=r'\d{1,3}(\.\d{3})*(,\d+)?').get(c,r'\d{1,2}(,\d{2})*,\d{3}(\.\d+)?|\d{1,3}(\.\d+)?');k=[x for x in nums if not re.fullmatch(ok,x)];f(23,not k,k[:3])
                ts=g.evaluate("[...document.querySelectorAll('#tl time')].map(e=>[e.dateTime,e.textContent])")
                dp=dict(en=r'[A-Z][a-z]+ \d{1,2}, \d{4}' if c=='us' or c in('jp',) else r'(?:\d{1,2} [A-Z][a-z]+ \d{4}|[A-Z][a-z]+ \d{1,2}, \d{4})',es=r'\d{1,2} de [a-z]+ de \d{4}',zh=r'\d{4}年\d{1,2}月\d{1,2}日',ja=r'\d{4}年\d{1,2}月\d{1,2}日',hi=r'\d{1,2} \S+ \d{4}',id=r'\d{1,2} [A-Z][a-z]+ \d{4}',ko=r'\d{4}년 \d{1,2}월 \d{1,2}일')[lg]
                k=[x[1] for x in ts if not re.fullmatch(dp,x[1])];f(24,not k,k[:2]);f(25,all(re.search(r'\b20\d\d|20\d\d年|20\d\d년',x[1]) for x in ts),ts[:1])
                k=re.search(r'% \d|\d\s+%',body);f(26,not k,k and k[0])
                k=re.search(r'\b(km|kilomet\w+|litres?|kg)\b',body) if c=='us' else re.search(r'\b(miles?|gallons?|pounds|ounces?|sq ft)\b',body);f(27,not k,k and k[0])
                if T['cur'] in('JPY','IDR'): k=re.search(r'[¥￥]\s?[\d,]+\.\d\d' if c=='jp' else r'Rp\s?[\d.]+,\d\d\b',m+doc);f(28,not k,k and k[0])
                k=g.evaluate("[...document.querySelectorAll('#ct a[href^=\"tel:\"]')].filter(a=>decodeURIComponent(a.getAttribute('href').slice(4)).replace(/[^\\d#]/g,'')!=a.textContent.replace(/[^\\d#]/g,'')).map(a=>a.textContent)");f(30,not k,k)
                f(31,g.evaluate("[...document.querySelectorAll('#fm input,#fm select')].every(e=>{const l=document.querySelector('label[for=\"'+e.id+'\"]');return l&&l.textContent.trim()})"),'이름 없는 칸')
                f(32,g.inner_text('#oh').strip(),'');f(41,g.inner_text('#oh').strip(),'')
                k=re.search(r'undefined|NaN|Invalid|\[object|Infinity|∞|\bnull\b',full);f(42,not k,k and k[0])
                f(43,g.evaluate("[...document.querySelectorAll('#or div')].every(d=>d.children[0].textContent.trim()&&d.children[1].textContent.trim())"))
                f(44,[x[0] for x in ts]==sorted(x[0] for x in ts));f(45,all(re.fullmatch(r'20\d\d-\d\d-\d\d',x[0]) for x in ts),ts[:2])
                if u.strip('/')[3:] in gold[c] or u==c+'/':
                    k=[x for x in gold[c].get(u.strip('/')[3:] or T['id'],[]) if not re.search(r'(?<![\d.,])'+re.escape(x)+r'(?![\d])',m)];f(50,not k,k)
                let=T['doct'] and re.search('편지|신청서|글|영수증',T['dk']) and '저장하거나' not in T['dk']
                f(51,len(doc.strip())>20,len(doc))
                if lg=='ko' and let: k=re.search('[가-힣]+',doc);f(52,not k,k and k[0])
                if let: 
                    f(53,re.search(r'20\d\d|days?|日|hari|か月',doc),'날짜');nmv=g.evaluate("document.getElementById('f-nm')?document.getElementById('f-nm').value:''");f(54,not nmv or nmv in doc,nmv)
                if re.search(r'M\(v\.|N\(v\.a',src) and let: f(55,re.search(r'\d',doc),'금액')
                f(56,not re.search(r': ?\n\n\n|\(\)|（）|  ,',doc.replace('Address:\nPhone:','')),'빈 자리')
                f(74,g.evaluate("[...document.querySelectorAll('main *,footer *')].filter(e=>e.offsetParent&&[...e.childNodes].some(n=>n.nodeType==3&&n.data.trim())).every(e=>parseFloat(getComputedStyle(e).fontSize)>=14)"),'작은 글자')
                f(78,g.locator('h1').count()==1)
                f(71,g.evaluate('document.documentElement.scrollWidth-innerWidth')<=0)
                # 휴대폰
                q=X9.new_page();q.goto(B+'local/'+u+'?l='+lg,wait_until='domcontentloaded');f(72,q.evaluate('document.documentElement.scrollWidth-innerWidth')<=0,lg)
                q.set_viewport_size(dict(width=320,height=800));f(73,q.evaluate('document.documentElement.scrollWidth-innerWidth')<=0,lg)
                if lg==T['def']:
                    q.set_viewport_size(dict(width=390,height=800));k=q.evaluate("[...document.querySelectorAll('button,input,select,.rel a,.gp')].filter(e=>e.offsetParent&&e.type!='checkbox'&&e.getBoundingClientRect().height<44).map(e=>e.id||e.textContent)");f(76,not k,k)
                    q.set_viewport_size(dict(width=640,height=800));q.evaluate("document.documentElement.style.zoom='1';document.body.style.fontSize='34px'");f(80,q.evaluate('document.documentElement.scrollWidth-innerWidth')<=0,'확대')
                q.close()
            # 한 번만 보는 것 (현지어)
            d=T['def'];g.goto(B+'local/'+u+'?l='+d,wait_until='domcontentloaded');sc=SCRIPT[LS.get(d,'Latn')]
            ti=re.search('<title>(.*?)</title>',html)[1];de=re.search('name="description" content="(.*?)"',html)[1];f(2,re.search(sc,ti) and not re.search('[가-힣]',ti),ti);f(3,re.search(sc,de) and not re.search('[가-힣]',de) and 8<=len(de)<=220,len(de))
            f(29,all(g.evaluate("[...document.querySelectorAll('#fm input:not([type=checkbox])')].map(e=>e.value!=='')")))
            snap="()=>document.getElementById('res').innerText+document.getElementById('tl').innerText+document.getElementById('doc').textContent"
            z0=g.evaluate(snap)
            r=g.evaluate('''()=>{const o={},bad=/undefined|NaN|Invalid|\\[object|Infinity|∞|null/,T=()=>document.querySelector('.m').innerText+document.getElementById('doc').textContent+document.getElementById('call').textContent;const run=(k,sel,vals,ev)=>{document.querySelectorAll(sel).forEach(s=>{const v=s.value;(vals||[...s.options].map(x=>x.value)).forEach(z=>{s.value=z;s.dispatchEvent(new Event(ev));if(bad.test(T())||!document.getElementById('oh').textContent.trim())(o[k]=o[k]||[]).push(s.id+'='+z)});s.value=v;s.dispatchEvent(new Event(ev))})};
run(33,'#fm input[type=number]',['0'],'input');run(34,'#fm input[type=number]',[''],'input');run(35,'#fm input[type=number]',['1000000000'],'input');run(36,'#fm input[type=number]',['-5'],'input');run(37,'#fm input[type=number]',['1.5'],'input');run(38,'#fm select',null,'change');run(39,'#fm input[type=date]',['','2015-01-01','2040-12-31'],'input');run(40,'#fm input[type=text],#fm input:not([type])',['x'.repeat(300)],'input');
document.querySelectorAll('#fm input[type=date]').forEach(s=>{const v=s.value;['2020-01-01','2039-01-01'].forEach(z=>{s.value=z;s.dispatchEvent(new Event('input'));const t=document.getElementById('res').innerText;if(/(^|[\\s약あ剩])-\\d+ ?(day|日|天|hari|일|周|week|か月|month)/.test(t))(o[49]=o[49]||[]).push(s.id+' '+t.slice(0,60))});s.value=v;s.dispatchEvent(new Event('input'))});
document.querySelectorAll('#fm input[type=number]').forEach(s=>{const v=s.value;s.value='-7';s.dispatchEvent(new Event('input'));const a=document.getElementById('res').innerText;s.value='0';s.dispatchEvent(new Event('input'));if(a!=document.getElementById('res').innerText)(o[36]=o[36]||[]).push(s.id);s.value=v;s.dispatchEvent(new Event('input'))});return o}''')
            for k,v in r.items(): f(int(k),False,v[:4])
            f(48,g.evaluate(snap)==z0,'같은 값인데 다름')
            ch=g.evaluate("()=>{const S=()=>document.getElementById('res').innerText+document.getElementById('tl').innerText+document.getElementById('doc').textContent;const z=S();let n=0;document.querySelectorAll('#fm input[type=number],#fm input[type=date],#fm input:not([type=checkbox])').forEach(s=>{const v=s.value;s.value=s.type=='number'?(+v+37)*3:s.type=='date'?'2027-03-19':'Zed';s.dispatchEvent(new Event('input'));if(S()!=z)n++;s.value=v;s.dispatchEvent(new Event('input'))});return n}");f(46,ch>0,ch)
            i=g.locator('#fm input[type=number],#fm input[type=date]').first
            if i.count(): i.evaluate("e=>{e.value=e.type=='date'?'2027-03-19':'12345';e.dispatchEvent(new Event('input'))}")
            ks=g.evaluate("document.querySelector('#fm input').value");g.reload(wait_until='domcontentloaded');f(64,g.evaluate("document.querySelector('#fm input').value")==ks,ks);g.click('#rs');f(47,g.evaluate(snap)==z0)
            g.click('#cp');g.wait_for_timeout(30);cb=g.evaluate('navigator.clipboard.readText()');f(57,cb.replace('\r','').strip()==g.evaluate("document.getElementById('doc').textContent").strip(),'복사 다름')
            with g.expect_download(timeout=5000) as dl: g.click('#sv')
            path=dl.value.path();f(58,dl.value.suggested_filename.endswith('.txt') and len(open(path,encoding='utf-8-sig').read())>20,dl.value.suggested_filename)
            sh=g.locator('#sh');f(59,(not T['share'])==(not sh.is_visible()) and (not T['share'] or sh.inner_text().strip()))
            g.emulate_media(media='print');f(60,g.evaluate("getComputedStyle(document.querySelector('header')).display=='none'&&getComputedStyle(document.getElementById('doc')).visibility=='visible'"));g.emulate_media(media='screen')
            if g.locator('#ic').is_visible() and g.evaluate("[...document.querySelectorAll('#tl time')].some(e=>e.dateTime>=U.today)"):
                with g.expect_download(timeout=5000) as dl: g.click('#ic')
                y=open(dl.value.path(),encoding='utf-8',newline='').read();f(61,dl.value.suggested_filename.endswith('.ics'));f(62,y.startswith('BEGIN:VCALENDAR') and y.count('BEGIN:VEVENT')==y.count('END:VEVENT')>0 and re.search(r'DTSTART;VALUE=DATE:\d{8}\r\n',y));f(63,y.count('TRIGGER:-P1D')==y.count('BEGIN:VEVENT'))
            g.click('#rf button');f(67,g.locator('#rl li').count()==0);g.fill('#r1','test 1');g.fill('#r2','A-1');g.click('#rf button');f(65,g.locator('#rl li').count()==1);g.reload(wait_until='domcontentloaded');f(65,g.locator('#rl li').count()==1,'새로 고침 뒤');g.click('#rl button');f(66,g.locator('#rl li').count()==0)
            g.click('.lg button[data-l=ko]');g.goto(B+'local/'+u,wait_until='domcontentloaded');f(69,g.evaluate('document.documentElement.lang')=='ko')
            out=[x for x in ext if x[0]!='GET' or ('127.0.0.1' not in x[1] and 'fonts.g' not in x[1])];f(68,not out,out[:1])
            f(77,g.evaluate("[...document.images].every(i=>i.hasAttribute('alt'))"))
            k=g.evaluate('''()=>{const L=c=>{const a=c.map(v=>{v/=255;return v<=.03928?v/12.92:Math.pow((v+.055)/1.055,2.4)});return .2126*a[0]+.7152*a[1]+.0722*a[2]},P=s=>{const m=s.match(/[\\d.]+/g);if(!m)return[0,0,0,0];const n=m.map(Number);return/^color/.test(s)?n.slice(0,3).map(x=>x*255).concat(n[3]==null?[1]:[n[3]]):n},o=[];document.querySelectorAll('header *,main *,footer *').forEach(e=>{if(!e.offsetParent||![...e.childNodes].some(n=>n.nodeType==3&&n.data.trim()))return;let b=e,c;while(b){c=P(getComputedStyle(b).backgroundColor);if(c.length<4||c[3]>.9)break;b=b.parentElement}if(!b)c=[255,255,255];const cs=getComputedStyle(e);const x=L(P(cs.color)),y=L(c),r=(Math.max(x,y)+.05)/(Math.min(x,y)+.05);if(r<4.5)o.push(e.textContent.slice(0,20)+r.toFixed(1))});return o}''');f(75,not k,k[:3])
            g.keyboard.press('Tab');g.keyboard.press('Tab');f(79,g.evaluate("document.activeElement!=document.body&&getComputedStyle(document.activeElement).outlineStyle!='none'"))
            n=XN.new_page();ne=[];n.on('pageerror',lambda e:ne.append(str(e)));n.goto(B+'local/'+u,wait_until='domcontentloaded');f(70,n.inner_text('#oh').strip() and not ne,ne[:1]);n.close()
            hr=re.findall(r'(?:href|src)="([^"]+)"',html)
            for a in hr:
                a0=a.split('?')[0].split('#')[0]
                if a.startswith('http'): f(82,a.startswith('https://'),a);continue
                if not a0 or re.match('mailto|tel|data',a): continue
                q_=R+a0.lstrip('/') if a0[0]=='/' else f'{R}local/{u}'+a0;f(81,os.path.exists(q_) and (os.path.isfile(q_) or os.path.exists(q_.rstrip('/')+'/index.html')),a)
            f(82,all(x.startswith(('https://','tel:','mailto:')) for x in g.evaluate("[...document.querySelectorAll('#ct a')].map(a=>a.getAttribute('href'))")))
            U_=f'https://www.gipax.kr/local/{u}';f(83,f'rel="canonical" href="{U_}"' in html);og=re.search('og:image" content="https://www.gipax.kr/([^"?]+)',html);f(84,og and os.path.exists(R+og[1]),og and og[1])
            try: mf=json.load(open(f'{R}local/{u}app.webmanifest'));f(85,mf['name'] and mf['start_url']==f'/local/{u}' and mf['display']=='standalone');f(86,all(os.path.exists(f'{R}local/{u}'+i['src'].split('/')[-1]) for i in mf['icons']))
            except Exception as e: f(85,False,e)
            try: ld=json.loads(re.search(r'ld\+json">(.*?)</script>',html,re.S)[1]);f(87,ld['url']==U_ and ld['name'])
            except Exception as e: f(87,False,e)
            f(88,f'<loc>{U_}</loc>' in sm);f(89,f'href="/local/{u}"' in open(f'{R}local/{c}/apps/index.html').read());f(90,not er,er[:1])
            rv=rev.get(u.strip('/'),{});h=fp(src)
            for k in range(91,101): f(k,rv.get('hash')==h and k in rv.get('ok',[]),'아직 읽지 않았거나 글이 바뀜')
            g.evaluate('localStorage.clear()');g.close();res[u.strip('/')]=dict(hash=h,langs=T['langs'],score=100-len(F),fail={str(k):v for k,v in sorted(F.items())})
    sv.kill();return res
if __name__=='__main__':
    r=run(set(sys.argv[1:]) or None);json.dump(r,open(H+'/last.json','w'),ensure_ascii=False,indent=0)
    auto={k:{a:b for a,b in v['fail'].items() if int(a)<=90} for k,v in r.items()};import collections
    cc=collections.Counter(a for v in auto.values() for a in v)
    for a,n in cc.most_common(): print(a,CK[int(a)-1],n,[(k,v[a]) for k,v in auto.items() if a in v][:5])
    ok=[k for k,v in r.items() if v['score']==100];print('앱',len(r),'100점',len(ok),'자동 90 통과',sum(not v for v in auto.values()))
    if not sys.argv[1:]: json.dump({'date':str(TODAY),'ok':ok},open(H+'/ok.json','w'))
