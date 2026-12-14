import asyncio,json,sys,re,os
from playwright.async_api import async_playwright
site=sys.argv[1]; URL=sys.argv[2]; SRCF=sys.argv[3]
FIN=site in ('02_intelcore','03_qlens','09_kidsmoney','12_solo','01_hub','04_allaccess')
BAD404=[]
INIT="""window.__opened=[];window.open=function(u){window.__opened.push(String(u));return {closed:false,focus(){},close(){},document:{write(){},close(){},open(){}},print(){}}};window.print=function(){};
window.alert=function(m){(window.__alerts=window.__alerts||[]).push(String(m))};window.confirm=function(){return true};window.prompt=function(){return ''};
try{Object.defineProperty(navigator,'clipboard',{value:{writeText:()=>Promise.resolve(),readText:()=>Promise.resolve('')}});}catch(e){}"""

BAD404=[]
REPOS=sorted(set(l.split('\t')[1] for l in open('/home/claude/sitemap.tsv',encoding='utf-8').read().strip().split('\n')))
PORT={r:8100+i for i,r in enumerate(REPOS)}
DOM={'baroapp.kr':'baroapp-kr','www.baroapp.kr':'baroapp-kr','gipax.kr':'gipax-kr','www.gipax.kr':'gipax-kr','intelcore.kr':'intelcore-kr','www.intelcore.kr':'intelcore-kr','bizauto.co.kr':'bizauto-co-kr','bojo24.co.kr':'bojo24','policyfund.co.kr':'policyfund-co-kr','kidsmoneyai.com':'kidsmoneyai-kr','newsengineai.com':'newsengineai-com','globalinvestpartner.com':'globalinvestpartner-com','matgimai.com':'matgimai-com','gipguard.kr':'gipguard-kr','www.fingame.kr':'fingame-kr','fingame.kr':'fingame-kr'}
async def router(route):
  u=route.request.url
  if u.startswith('http://127.0.0.1') or u.startswith('data:') or u.startswith('blob:'): return await route.continue_()
  m=re.match(r'https?://([^/]+)(/[^?#]*)?',u)
  if m and m.group(1)=='chochanwoo7114-dot.github.io':
    fp=os.path.join('/home/claude/repos',(m.group(2) or '/').lstrip('/'))
    if fp.endswith('/') or os.path.isdir(fp): fp=os.path.join(fp,'index.html')
    if not os.path.exists(fp): BAD404.append('외부:'+u[:60]); return await route.fulfill(status=404,body='')
    import mimetypes
    return await route.fulfill(status=200,body=open(fp,'rb').read(),headers={'content-type':mimetypes.guess_type(fp)[0] or 'text/html'})
  if m and m.group(1) in DOM:
    path=(m.group(2) or '/'); fp=os.path.join('/home/claude/repos',DOM[m.group(1)],path.lstrip('/'))
    if fp.endswith('/'): fp+='index.html'
    if not os.path.exists(fp) and os.path.exists(fp+'.html'): fp+='.html'
    if os.path.isdir(fp): fp=os.path.join(fp,'index.html')
    if not os.path.exists(fp):
      BAD404.append('외부:'+m.group(1)+path[:50]); return await route.fulfill(status=404,body='')
    import mimetypes
    ct=mimetypes.guess_type(fp)[0] or 'application/octet-stream'
    return await route.fulfill(status=200,body=open(fp,'rb').read(),headers={'content-type':ct,'access-control-allow-origin':'*'})
  return await route.abort()
R={}
REV={'baroapp-kr':'baroapp.kr','gipax-kr':'www.gipax.kr','intelcore-kr':'intelcore.kr','bizauto-co-kr':'bizauto.co.kr','bojo24':'bojo24.co.kr','policyfund-co-kr':'policyfund.co.kr','kidsmoneyai-kr':'kidsmoneyai.com','newsengineai-com':'newsengineai.com','globalinvestpartner-com':'globalinvestpartner.com','matgimai-com':'matgimai.com','gipguard-kr':'gipguard.kr','fingame-kr':'www.fingame.kr'}
REPO=SRCF.split('/home/claude/repos/')[1].split('/')[0]
PATHQ=URL.split('/',3)[3] if URL.count('/')>=3 else ''
REAL=('https://chochanwoo7114-dot.github.io/gip-reserve/'+PATHQ) if REPO=='gip-reserve' else 'https://'+REV[REPO]+'/'+PATHQ
REAL=re.sub(r'/index\.html(?=$|[?#])','/',REAL)
def c(n,name,ok,detail=''): R[n]=(name,bool(ok),str(detail)[:220])
async def main():
  async with async_playwright() as p:
    b=await p.chromium.launch()
    ctx=await b.new_context(viewport={'width':1280,'height':900},accept_downloads=True)
    await ctx.route('**/*',router)
    pg=await ctx.new_page(); errs=[]; cons=[]
    pg.on('pageerror',lambda e:errs.append(str(e)[:150]))
    pg.on('console',lambda m:cons.append(m.text[:150]) if m.type=='error' and 'ERR_FILE_NOT_FOUND' not in m.text and 'Failed to load resource' not in m.text and 'net::' not in m.text and 'ERR_FAILED' not in m.text else None)
    pg.on('response',lambda r:BAD404.append(r.url.split('/',3)[-1][:60]) if r.status>=400 and r.url.startswith('http://127.0.0.1') and 'favicon' not in r.url else None)
    pg.on('dialog',lambda d:asyncio.ensure_future(d.dismiss()))
    await pg.add_init_script(INIT)
    await pg.goto(URL,wait_until='load',timeout=60000); await pg.wait_for_timeout(2500)
    src=open(SRCF,encoding='utf-8',errors='ignore').read()
    c(1,'로드 스크립트 오류 0',not errs,errs[:2]); load_errs=len(errs)
    c(2,'콘솔 오류 0',not cons,cons[:2])
    c(3,'HTML 문서 완결','</html>' in src[-3000:].lower() and src.lstrip()[:15].lower().startswith('<!doctype'),'')
    info=await pg.evaluate("""({title:document.title,vp:!!document.querySelector('meta[name=viewport]'),desc:!!document.querySelector('meta[name=description],meta[property="og:description"]'),lang:document.documentElement.lang,
      badAnchors:[...document.querySelectorAll('a[href^="#"]')].map(a=>a.getAttribute('href')).filter(h=>h.length>1&&!/^#[!\\/]/.test(h)&&!/^#lang-/.test(h)&&!document.getElementById(decodeURIComponent(h.slice(1)))&&!document.querySelector('[name="'+h.slice(1)+'"]')),
      http:[...document.querySelectorAll('a[href^="http:"],img[src^="http:"],script[src^="http:"]')].map(a=>a.href||a.src),
      empty:[...document.querySelectorAll('a')].filter(a=>{const h=a.getAttribute('href');return (h===null||h===''||h==='#'||/^javascript:/.test(h))&&!a.onclick&&!a.getAttribute('role')&&!a.dataset&&false}).length,
      blankNoRel:[...document.querySelectorAll('a[target=_blank]')].filter(a=>!/noopener|noreferrer/.test(a.rel)).length,
      noAlt:[...document.images].filter(i=>!i.hasAttribute('alt')).length,
      dupIds:(()=>{const m={};document.querySelectorAll('[id]').forEach(e=>m[e.id]=(m[e.id]||0)+1);return Object.keys(m).filter(k=>m[k]>1)})(),
      noNameBtn:[...document.querySelectorAll('button')].filter(b=>!(b.textContent.trim()||b.getAttribute('aria-label')||b.title)&&b.offsetParent).length,
      ov:document.documentElement.scrollWidth-innerWidth,
      text:document.body.innerText})""")
    T=info['text']
    c(4,'페이지 제목',len(info['title'])>3,info['title'][:40])
    c(5,'모바일 뷰포트 설정',info['vp'])
    c(6,'검색 설명문(메타)',info['desc'])
    c(7,'언어 표기(ko)',info['lang'].startswith('ko'),info['lang'])
    c(8,'내부 이동 링크 연결',not info['badAnchors'],sorted(set(info['badAnchors']))[:6])
    c(9,'보안 링크(https)',not info['http'],info['http'][:3])
    c(10,'새 창 링크 보안(noopener)',info['blankNoRel']==0,info['blankNoRel'])
    c(11,'이미지 대체문(alt)',info['noAlt']==0,info['noAlt'])
    c(12,'중복 id 0',not info['dupIds'],info['dupIds'][:6])
    c(13,'이름 없는 버튼 0',info['noNameBtn']==0,info['noNameBtn'])
    await pg.wait_for_timeout(500)
    broken=await pg.evaluate("[...document.images].filter(i=>i.complete&&i.naturalWidth===0&&(i.currentSrc||i.src)&&!/^https?:/.test(i.currentSrc||i.src)).map(i=>(i.currentSrc||i.src).split('/').slice(-2).join('/'))")
    c(14,'깨진 이미지·누락 파일 0',not broken and not BAD404,{'img':broken[:4],'404':sorted(set(BAD404))[:6]})
    c(15,'데스크톱 가로 넘침 0',info['ov']<=1,info['ov'])
    c(16,'사업자 정보 표기','868-15-02223' in T or '국회일보사' in T,'')
    c(17,'대표전화 02-783-3114','02-783-3114' in T,'')
    c(18,'개인정보처리방침 안내','개인정보' in T,'')
    c(19,'환불·청약철회 안내',('환불' in T) or ('청약철회' in T),'')
    c(20,'AI 참고용·투자 권유 아님 고지' if FIN else 'AI·참고용 고지',('투자 권유' in T or '투자권유' in T or '금융투자업' in T or '투자자문' in T) if FIN else ('참고용' in T or 'AI' in T),'')
    fam=await pg.evaluate("new Set([...document.querySelectorAll('.gbw a,[id^=gip-banners] a')].map(a=>a.href)).size")
    c(21,'GIP 패밀리 배너 24곳',fam>=24,fam)
    c(22,'소비자 안내 데스크','소비자 안내 데스크' in T,'')
    # 결제 버튼 전수
    pay=await pg.evaluate("""(()=>{const re=/결제|구매|구독|주문|신청|장바구니|담기|예약|buy|checkout/i;const els=[...document.querySelectorAll('button,a,[role=button],input[type=submit]')].filter(e=>e.offsetParent&&re.test((e.innerText||e.value||'').slice(0,40))&&!(e.tagName==='A'&&/^https?:/.test(e.getAttribute('href')||'')&&!(e.getAttribute('href')||'').includes(location.host)));els.forEach((e,i)=>e.dataset.__pay=i);return els.map(e=>[e.tagName,(e.innerText||e.value||'').trim().slice(0,30),e.getAttribute('href')||'',!!e.closest('form')])})()""")
    dead=[];ext=[];nores=[]
    for i,(tag,txt,href,inform) in enumerate(pay[:60]):
      if await pg.evaluate(f"(()=>{{const e=document.querySelector('[data-__pay=\"{i}\"]');return !e||e.hasAttribute('aria-pressed')}})()"): continue
      before=await pg.evaluate("[document.body.innerHTML.length,location.href,window.__opened.length,(window.__alerts||[]).length,[...document.querySelectorAll('dialog[open],.modal.on,.on[role=dialog],[aria-modal=true]')].length]")
      e0=len(errs)
      try:
        if tag=='A' and href.startswith('#') and len(href)>1:
          ok=await pg.evaluate(f"!!document.getElementById(decodeURIComponent('{href[1:]}'))") if len(href)>1 else False
          if not ok: dead.append(txt)
          continue
        await pg.evaluate(f"(()=>{{const e=document.querySelector('[data-__pay=\"{i}\"]');if(e){{e.addEventListener('click',ev=>{{if(e.tagName==='A'&&/^(https?:|mailto:)/.test(e.getAttribute('href')||''))ev.preventDefault()}},{{once:true}});e.click();}}}})()")
        await pg.wait_for_timeout(350)
        after=await pg.evaluate("[document.body.innerHTML.length,location.href,window.__opened.length,(window.__alerts||[]).length,[...document.querySelectorAll('dialog[open],.modal.on,.on[role=dialog],[aria-modal=true]')].length]")
        if after[1]!=before[1]: await pg.goto(URL); await pg.wait_for_timeout(1500)
        changed=after!=before
        if (tag=='A' and re.match(r'^https?:',href)): changed=True
        pressed=await pg.evaluate(f"(document.querySelector('[data-__pay=\"{i}\"]')||{{}}).getAttribute?.('aria-pressed')==='true'")
        if href.startswith('mailto:') or href.startswith('tel:'): changed=True
        if not changed and not inform and not pressed: nores.append(txt)
        if len(errs)>e0: dead.append(txt+':오류 '+errs[-1][:60])
        await pg.keyboard.press('Escape')
        await pg.evaluate("document.querySelectorAll('.modal.on').forEach(m=>m.classList.remove('on'));document.querySelectorAll('dialog[open]').forEach(d=>d.close())")
      except Exception as ex:
        if 'destroyed' in repr(ex) or 'navigat' in repr(ex).lower(): await pg.goto(URL); await pg.wait_for_timeout(1200)
        else: dead.append(txt+':'+repr(ex)[:60])
    c(23,f'결제·신청 버튼 반응({len(pay)}개)',not dead and not nores,{'무반응':nores[:6],'오류':dead[:4]})
    TC=await pg.evaluate('document.body.textContent'); c(24,'결제 연결 상태 안내(PG 전 표시)',(not pay) or bool(re.search(r'PG|결제 모듈|결제창|결제 연결|무료 공개|사전\s?예약|준비 중|판매 개시 후',TC)),'결제 버튼 없음(해당 없음)' if not pay else '')
    # 전 버튼 클릭 스모크
    nb=await pg.evaluate("(()=>{const b=[...document.querySelectorAll('button')].filter(x=>x.offsetParent&&!x.closest('form')&&!x.dataset.__pay);b.forEach((x,i)=>x.dataset.__b=i);return b.length})()")
    e0=len(errs); bad=[]
    for i in range(min(nb,250)):
      try:
        u0=pg.url
        r=await pg.evaluate(f"(()=>{{const e=document.querySelector('[data-__b=\"{i}\"]');if(!e||!e.offsetParent)return 0;e.click();return 1}})()")
        if r: await pg.wait_for_timeout(60)
        if pg.url!=u0: await pg.goto(URL); await pg.wait_for_timeout(1200)
        if len(errs)>e0: bad.append(errs[-1][:80]); e0=len(errs)
      except Exception as ex: bad.append(repr(ex)[:60])
    await pg.evaluate("document.querySelectorAll('.modal.on').forEach(m=>m.classList.remove('on'))")
    c(25,f'일반 버튼 전수 클릭({min(nb,250)}개) 오류 0',not bad,bad[:3])
    # 양식 전수
    forms=await pg.evaluate("[...document.querySelectorAll('form')].map((f,i)=>{f.dataset.__f=i;return [i,f.id||f.className||'form',!!f.offsetParent]})")
    fbad=[];fok=0
    for i,fid,vis in forms:
      try:
        e0=len(errs); b0=await pg.evaluate("document.body.innerHTML.length+'|'+window.__opened.length+'|'+(window.__alerts||[]).length")
        if not await pg.evaluate(f"!!document.querySelector('[data-__f=\"{i}\"]')"): fok+=1; continue
        await pg.evaluate(f"""(()=>{{const f=document.querySelector('[data-__f="{i}"]');for(const el of f.elements){{const t=el.type;if(el.disabled)continue;
          if(t==='checkbox'){{el.checked=true;continue}} if(t==='radio'){{const g=f.querySelector(`input[type=radio][name="${{el.name}}"]`);if(g)g.checked=true;continue}}
          if(el.tagName==='SELECT'){{if(!el.value&&el.options.length>1)el.selectedIndex=1;continue}}
          if(['submit','button','hidden','file','reset'].includes(t))continue;
          const v=t==='email'?'test@example.com':t==='tel'?'01012345678':t==='date'?'1980-03-15':t==='time'?'09:30':t==='number'?(el.min&&+el.min>0?el.min:'3'):t==='url'?'https://example.com':t==='month'?'2027-01':'홍길동 테스트 문의입니다';
          if(!el.value)el.value=v; if(el.pattern&&!el.checkValidity())el.value=t==='tel'?'010-1234-5678':el.value; el.dispatchEvent(new Event('input',{{bubbles:true}}));el.dispatchEvent(new Event('change',{{bubbles:true}}));}}
          f.requestSubmit?f.requestSubmit():f.submit();}})()""")
        await pg.wait_for_timeout(700)
        if pg.url.split('#')[0].split('?')[0]!=URL.split('?')[0]: await pg.goto(URL); await pg.wait_for_timeout(1200); fok+=1; continue
        b1=await pg.evaluate("document.body.innerHTML.length+'|'+window.__opened.length+'|'+(window.__alerts||[]).length")
        inval=await pg.evaluate(f"(()=>{{const f=document.querySelector('[data-__f=\"{i}\"]');return f?[...f.elements].filter(e=>!e.checkValidity()).map(e=>(e.name||e.id||e.type)+':'+e.validationMessage.slice(0,30)):[]}})()")
        if len(errs)>e0: fbad.append(f'{fid}:오류 {errs[-1][:60]}')
        elif b1==b0: fbad.append(f'{fid}:무반응 {inval[:2]}' + ('' if vis else '(숨김)'))
        else: fok+=1
        await pg.evaluate("document.querySelectorAll('.modal.on').forEach(m=>m.classList.remove('on'))")
      except Exception as ex: fbad.append(f'{fid}:{repr(ex)[:60]}')
    c(26,f'입력 양식 전수 제출({len(forms)}개) 결과 응답',not [x for x in fbad if '(숨김)' not in x],fbad[:5])
    c(27,'전체 시험 중 스크립트 오류 0',len(errs)==0,errs[:3])
    # 모바일
    mctx=await b.new_context(viewport={'width':390,'height':844},user_agent='Mozilla/5.0 (Linux; Android 14) Mobile Chrome/131')
    await mctx.route('**/*',router)
    mp=await mctx.new_page(); merr=[]; mp.on('pageerror',lambda e:merr.append(str(e)[:120])); await mp.add_init_script(INIT)
    await mp.goto(REAL); await mp.wait_for_timeout(2500)
    try: await mp.wait_for_selector('#gip-saju',timeout=6000,state='attached')
    except Exception: pass
    m=await mp.evaluate("({ov:document.documentElement.scrollWidth-innerWidth,small:[...document.querySelectorAll('p,li,span,a,button,td')].filter(e=>e.offsetParent&&e.innerText&&e.innerText.trim().length>8&&parseFloat(getComputedStyle(e).fontSize)<11).length,tap:[...document.querySelectorAll('button,a.btn,[role=button]')].filter(e=>{const r=e.getBoundingClientRect();return e.offsetParent&&r.width>0&&r.height>0&&r.height<28&&e.innerText.trim()}).length,bn:[...document.querySelectorAll('section.gbw,section.gbw-mob')].filter(s=>s.offsetParent&&getComputedStyle(s).display!=='none').map(s=>s.querySelectorAll('li').length)})")
    c(28,'모바일 가로 넘침 0',m['ov']<=1,m['ov'])
    c(29,'모바일 글자 크기(11px 이상)',m['small']<=3,f"11px 미만 {m['small']}곳, 터치 28px 미만 버튼 {m['tap']}개")
    c(30,'모바일 로드 오류 0 · 배너 4개씩',not merr and (not m['bn'] or (set(m['bn'][:-1])<={4} and 1<=m['bn'][-1]<=4)),{'err':merr[:2],'배너':m['bn']})

    # ===== 31~50 확대 항목 (2026-12-15) =====
    x=await mp.evaluate("""(()=>{const T=document.body.innerText,TC=document.body.textContent;
      const lbl=e=>e.labels&&e.labels.length||e.getAttribute('aria-label')||e.getAttribute('aria-labelledby')||e.placeholder||e.title;
      return {T,
      saveas:!!window.__gipSaveAs,saju:!!document.getElementById('gip-saju')&&/내 사주 보기|오늘의 일진 보기/.test(document.getElementById('gip-saju').textContent),
      shared:[...document.scripts].some(s=>/gip-shared\.js\?v=27/.test(s.src)),
      mk:!!document.getElementById('gip-mk'),
      tabpos:[...document.querySelectorAll('[tabindex]')].filter(e=>+e.getAttribute('tabindex')>0).length,
      nolabel:[...document.querySelectorAll('input:not([type=hidden]):not([type=submit]):not([type=button]):not([type=checkbox]):not([type=radio]),select,textarea')].filter(e=>e.offsetParent&&!lbl(e)).map(e=>e.name||e.id||e.type).slice(0,6),
      bad:(T.match(/(NaN|undefined|\bnull\b|\[object Object\])/g)||[]).length,
      h1:document.querySelectorAll('h1').length,
      fav:!!document.querySelector('link[rel~=icon]'),
      og:!!document.querySelector('meta[property="og:title"]'),
      dcl:Math.round(performance.getEntriesByType('navigation')[0]?.domContentLoadedEventEnd||0),
      links:[...document.querySelectorAll('a[href]')].map(a=>a.href).filter(h=>/^https?:\/\/(www\.)?(baroapp\.kr|gipax\.kr|intelcore\.kr|bizauto\.co\.kr|bojo24\.co\.kr|policyfund\.co\.kr|kidsmoneyai\.com|newsengineai\.com|globalinvestpartner\.com|matgimai\.com|gipguard\.kr|fingame\.kr)/.test(h))}})()""")
    MT=x['T']
    c(31,'판매 대행 지팍스 표기','지팍스' in MT or 'GIPAX' in MT,'')
    MT2=re.sub(r"최초 ?설치비|['‘][^'’]{0,40}['’]",'',MT)
    hype=re.findall(r'(최초|유일한?|업계 1위|공식 파트너|벤치마킹)',MT2)
    c(32,'과장 표현 0(최초·유일·업계 1위·공식 파트너·벤치마킹)',not hype,sorted(set(hype))[:5])
    guar=[g for g in re.finditer(r'(수익 ?보장|원금 ?보장|확정 ?수익|무조건 수익|100% 수익)',MT2) if not re.match(r'\s?(·|표현|서비스가 아|같은|금지|이 아|은 없|을 하지|하지 않)',MT2[g.end():g.end()+10]) and not re.search(r'(투자 권유|권유)\s?·\s?$',MT2[max(0,g.start()-8):g.start()])]
    guar=[g.group(0) for g in guar]
    c(33,'수익·원금 보장 표현 0',not guar,guar[:3])
    hasPrice=bool(re.search(r'\d{1,3}(,\d{3})+\s?원',MT))
    c(34,'가격 부가세 표기(가격 있는 경우)',(not hasPrice) or ('부가세' in MT or 'VAT' in MT),'가격 없음' if not hasPrice else '')
    c(35,'고객 이메일 표기','news@dailypress.co.kr' in MT,'')
    c(36,"'오늘의 제안' 마케팅 카드 표시",x['mk'],'')
    c(37,"'다른 이름으로 저장' 기능 탑재",x['saveas'],'')
    c(38,'공통 스크립트 최신판(v27)',x['shared'] or 'baroapp-kr/' in SRCF,'')
    c(39,"'삶의 신호' 연결 박스(한눈 메뉴 포함)",x['saju'] or '/lifesignal' in SRCF,'')
    miss=[]
    for h in sorted(set(x['links']))[:200]:
      mm=re.match(r'https?://([^/]+)(/[^?#]*)?',h); 
      if not mm or mm.group(1) not in DOM: continue
      fp=os.path.join('/home/claude/repos',DOM[mm.group(1)],(mm.group(2) or '/').lstrip('/'))
      if fp.endswith('/'): fp+='index.html'
      if os.path.isdir(fp): fp=os.path.join(fp,'index.html')
      if not (os.path.exists(fp) or os.path.exists(fp+'.html')): miss.append(h[:70])
    c(40,'패밀리 도메인 링크 대상 존재',not miss,miss[:5])
    dcl=x['dcl']
    if dcl>=3000:
      await mp.reload(); await mp.wait_for_timeout(1500); dcl=min(dcl,await mp.evaluate("Math.round(performance.getEntriesByType('navigation')[0].domContentLoadedEventEnd)"))
    c(41,'첫 화면 3초 이내',dcl<3000,f"{dcl}ms")
    sz=os.path.getsize(SRCF); c(42,'HTML 용량 3MB 이하',sz<3*1024*1024,f'{sz//1024}KB')
    c(43,'키보드 이동 순서(tabindex 양수 0)',x['tabpos']==0,x['tabpos'])
    c(44,'입력란 이름표(라벨) 100%',not x['nolabel'],x['nolabel'])
    c(45,'NaN·undefined 표시 0',x['bad']==0,x['bad'])
    c(46,'대표 제목(h1) 존재',x['h1']>=1,x['h1'])
    c(47,'결제 동의·환불 고지(결제 있는 경우)',(not pay) or ('동의' in TC and ('환불' in TC or '청약' in TC)),'결제 없음' if not pay else '')
    c(48,'파비콘',x['fav'],'')
    c(49,'공유 미리보기(og:title)',x['og'],'')
    c(50,'모바일 터치 버튼 28px 이상',m['tap']<=3,f"28px 미만 {m['tap']}개")
    await b.close()
  json.dump({'site':site,'R':R},open(f'/home/claude/audit_{site}.json','w'),ensure_ascii=False)
  print(site,sum(1 for v in R.values() if v[1]),'/50')
asyncio.run(main())
