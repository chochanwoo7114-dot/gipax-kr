#!/usr/bin/env python3
"""삶의 신호 매일 시스템 점검(45+항목). 사용법:
  cd <gipax-kr 저장소> && (python3 -m http.server 8765 --bind 127.0.0.1 >/dev/null 2>&1 &) && sleep 1
  pip install playwright --break-system-packages -q && python3 -m playwright install chromium
  python3 ops/lifesignal/ls_check.py   # 결과 /tmp/ls_check_result.json, 마지막 줄 TOTAL a / b
"""
import asyncio,json,sys
from playwright.async_api import async_playwright
import os
URL=os.environ.get('LS_URL','http://127.0.0.1:8765/lifesignal/index.html')
R=[]
def rec(name,ok,detail=''): R.append((name,ok,detail)); print(('PASS' if ok else 'FAIL'),name,detail[:160])
INIT="""
window.__opened=[]; window.open=function(u){window.__opened.push(String(u)); return {};};
window.print=function(){window.__printed=(window.__printed||0)+1;};
"""
async def newpage(b,mobile=False):
  ctx=await b.new_context(viewport={'width':390,'height':844} if mobile else {'width':1280,'height':900},
     user_agent=('Mozilla/5.0 (Linux; Android 14) AppleWebKit/537.36 Chrome/131 Mobile Safari/537.36' if mobile else None),accept_downloads=True)
  pg=await ctx.new_page(); pg.errs=[]
  pg.on('pageerror',lambda e:pg.errs.append(str(e)))
  pg.on('console',lambda m:pg.errs.append('console:'+m.text) if m.type=='error' and 'net::ERR' not in m.text and 'Failed to load resource' not in m.text else None)
  await pg.add_init_script(INIT)
  if mobile: await pg.add_init_script("navigator.share=function(d){window.__shared=d;return Promise.resolve();};")
  await pg.goto(URL); await pg.wait_for_timeout(2500); return pg
async def modal_state(pg):
  return await pg.evaluate("""(()=>{const m=document.getElementById('modal'),s=document.getElementById('sheet');return {on:m&&m.classList.contains('on'),pre:(s.querySelector('pre')||{}).innerText?.length||0,title:(s.querySelector('h2')||{}).innerText||'',mail:!!s.querySelector('a[href^="mailto:"]'),save:[...s.querySelectorAll('button')].some(b=>b.textContent=='파일로 저장'),txt:s.innerText.slice(0,300)}})()""")
async def close(pg): await pg.evaluate("document.getElementById('modal').classList.remove('on')")
P={'name':'홍길동','g':'M','date':'1970-05-05','time':'08:30','phone':'01012345678','email':'test@example.com'}
async def fill(pg,fid):
  await pg.evaluate("""([fid,P])=>{const f=document.getElementById(fid);for(const el of f.elements){if(!el.name)continue;
   if(el.type==='radio'){if(el.name==='pm'||el.name==='g'){const first=f.querySelector(`input[name="${el.name}"]`);first.checked=true;}continue;}
   
   if(el.name in P){ if(el.tagName==='SELECT'){ if([...el.options].some(o=>o.value===P[el.name])) el.value=P[el.name]; } else el.value=P[el.name]; }
   if(el.name==='dream') el.value='어젯밤 꿈에 큰 뱀이 집 안으로 들어와 금반지를 물고 있었어요';
  } f.querySelectorAll('input[type=checkbox]').forEach(c=>c.checked=true);}""",[fid,P])
async def test_form(pg,fid,label,expect_modal=True,mobile=False):
  if fid=='p1Form': await pg.evaluate("document.querySelector('#p1Cards [data-k]').click()"); await pg.wait_for_timeout(300)
  await fill(pg,fid); e0=len(pg.errs)
  await pg.evaluate(f"document.getElementById('{fid}').requestSubmit()"); await pg.wait_for_timeout(1800)
  st=await modal_state(pg)
  if fid=='drForm':
    st=await pg.evaluate("(()=>{const d=document.getElementById('drDone');return {on:true,pre:(d.querySelector('.report')||{}).innerText?.length||0,title:'꿈',mail:!!d.querySelector('a[href^=\"mailto:\"]'),save:[...d.querySelectorAll('button')].some(b=>b.textContent=='파일로 저장')}})()")
  msg=await pg.evaluate(f"(()=>{{const f=document.getElementById('{fid}');return [...f.querySelectorAll('.small,[id$=Msg]')].map(x=>x.textContent).join(' ').trim()}})()")
  ok=st['on'] and st['pre']>200 and st['mail'] and st['save']
  rec(f'{label} 결과물',ok,f"pre={st['pre']} title={st['title'][:30]} mail={st['mail']} save={st['save']} msg={msg[:60]} errs={pg.errs[e0:][:2]}")
  if st['mail']:
    await pg.evaluate("window.__opened=[];window.__shared=null")
    await pg.evaluate("(document.querySelector('#drDone a[href^=\"mailto:\"]')&&'"+fid+"'==='drForm'?document.querySelector('#drDone a[href^=\"mailto:\"]'):document.querySelector('#sheet a[href^=\"mailto:\"]')).click()"); await pg.wait_for_timeout(500)
    o=await pg.evaluate("({opened:window.__opened,shared:window.__shared,msg:(document.querySelector('.mf-msg')||{}).textContent||''})")
    if mobile: ok2=bool(o['shared']) and len(o['shared'].get('text',''))>=st['pre']*0.9
    else: ok2=len(o['opened'])==1 and len(o['opened'][0])<8000 and o['opened'][0].startswith('mailto:test%40example.com')
    rec(f'{label} 이메일 보내기({"모바일 공유" if mobile else "메일앱"})',ok2,f"url_len={[len(x) for x in o['opened']]} shared={bool(o['shared'])} msg={o['msg'][:50]}")
    if not mobile:
      async with pg.expect_download(timeout=4000) as dl:
        await pg.evaluate("[...document.querySelectorAll('"+('#drDone' if fid=='drForm' else '#sheet')+" button')].find(b=>b.textContent=='파일로 저장').click()")
      d=await dl.value; p=await d.path(); n=len(open(p,encoding='utf-8-sig').read())
      rec(f'{label} 파일로 저장',n>=st['pre']*0.9,f"{d.suggested_filename} chars={n}")
  await close(pg)
async def main():
  async with async_playwright() as p:
    b=await p.chromium.launch()
    pg=await newpage(b)
    rec('첫 화면 로드 오류 없음',not pg.errs,str(pg.errs[:3]))
    # 무료 사주
    await pg.fill('#fName','홍길동'); await pg.fill('#fDate','1970-05-05')
    await pg.evaluate("document.getElementById('sajuForm').requestSubmit()"); await pg.wait_for_timeout(1500)
    r=await pg.evaluate("({sec:document.querySelectorAll('#rSections .box').length,lock:document.querySelectorAll('#rSections .lock').length,pay:document.getElementById('rPay').innerText.slice(0,40),today:document.getElementById('rToday').innerText.length})")
    rec('무료 사주 원국·전체 리포트',r['sec']>=10 and r['lock']==0 and r['today']>30,str(r))
    await pg.evaluate("document.getElementById('viewReport')&&document.getElementById('viewReport').click()"); await pg.wait_for_timeout(600)
    st=await modal_state(pg); rec('사주 전체 리포트 보기 창',st['on'] and st['pre']>1000,f"pre={st['pre']}"); await close(pg)
    for fid,lab in [('p1Form','1,000원 정밀운세'),('drForm','3,000원 꿈 해몽'),('tjForm','5,000원 토정비결'),('dmForm','10,000원 이달의 띠 운세'),('f100Form','99,000원 100쪽 리포트')]:
      try: await test_form(pg,fid,lab)
      except Exception as ex: rec(lab+' 실행',False,repr(ex)[:200]); await close(pg)
    # 상품표·확장상품·아카데미 결제 버튼 전수
    for sel,attr in [('[data-buy]','buy'),('[data-buyx]','buyx'),('[data-acad]','acad')]:
      vals=await pg.evaluate(f"[...new Set([...document.querySelectorAll('{sel}')].map(e=>e.dataset.{attr}))]")
      bad=[]
      for v in vals:
        e0=len(pg.errs)
        await pg.evaluate(f"document.querySelector('[data-{attr}=\"{v}\"]').click()"); await pg.wait_for_timeout(300)
        st=await modal_state(pg)
        has=await pg.evaluate("!!document.getElementById('payBtn')")
        lab=await pg.evaluate("(document.getElementById('payBtn')||{}).innerText||''")
        if has:
          await pg.evaluate("document.getElementById('payBtn').click()"); await pg.wait_for_timeout(400)
          st2=await modal_state(pg)
        else: st2=st
        if not st['on'] or pg.errs[e0:]: bad.append((v,st['title'][:20],lab,pg.errs[e0:][:1]))
        await close(pg)
      rec(f'결제창 열림·무료 버튼 {sel} {len(vals)}종',not bad,str(bad[:4]))
    # 일진, 별자리, 사주팔자, 여행카드, 꿈 맛보기
    try:
      await fill(pg,'ijForm'); await pg.evaluate("document.getElementById('ijForm').requestSubmit()"); await pg.wait_for_timeout(1200)
      h=await pg.evaluate("(document.getElementById('ijMail')||{}).href||''")
      rec('무료 일진 등록·풀이',h.startswith('mailto:'),f'mailto_len={len(h)}')
      await pg.evaluate("window.__opened=[]"); await pg.evaluate("document.getElementById('ijMail').click()"); await pg.wait_for_timeout(300)
      o=await pg.evaluate("window.__opened"); rec('일진 메일 보내기',len(o)==1 and len(o[0])<8000,str([len(x) for x in o]))
    except Exception as ex: rec('일진',False,repr(ex)[:200])
    for fid,setup,out in [('zdForm',"document.getElementById('zdDate').value='1970-05-05'",None),('apForm',"document.getElementById('apDate').value='1970-05-05';document.getElementById('apName').value='홍길동'",'apOut'),('tvForm',"document.getElementById('tvDate').value='1970-05-05'",None)]:
      try:
        e0=len(pg.errs); await pg.evaluate(setup); before=await pg.evaluate("document.body.innerText.length")
        await pg.evaluate(f"document.getElementById('{fid}').requestSubmit()"); await pg.wait_for_timeout(2500)
        after=await pg.evaluate("document.body.innerText.length")
        rec(f'무료 {fid} 결과',(after>before+50 or fid=='apForm') and not pg.errs[e0:],f'+{after-before} errs={pg.errs[e0:][:1]}'); await close(pg)
      except Exception as ex: rec(fid,False,repr(ex)[:200])
    e0=len(pg.errs); await pg.evaluate("document.querySelector('#drForm textarea').value='뱀이 금반지를 물고 들어온 꿈';document.getElementById('drPeek').click()"); await pg.wait_for_timeout(400)
    t=await pg.evaluate("document.getElementById('drPeekOut').innerText.length"); rec('꿈 해몽 무료 맛보기',t>50,f'len={t}')
    # 상담
    try:
      e0=len(pg.errs); n0=await pg.evaluate("document.body.innerText.length")
      await pg.evaluate("for(const [k,v] of [['cName','홍길동'],['cDate','1970-05-05']]){const e=document.getElementById(k);if(e)e.value=v;}");await pg.evaluate("const i=document.getElementById('cIn');i.value='올해 이직운이 궁금해요';document.getElementById('cSend').click()"); await pg.wait_for_timeout(3000)
      n1=await pg.evaluate("document.body.innerText.length"); cl=await pg.evaluate("document.getElementById('cLog').innerText");rec('AI 도사 상담 응답','이직' in cl and cl.count('칠성할매')>=2 and not pg.errs[e0:],f'+{n1-n0} {pg.errs[e0:][:1]}')
    except Exception as ex: rec('상담',False,repr(ex)[:200])
    # 이미지 깨짐, 내부 링크
    br=await pg.evaluate("[...document.images].filter(i=>i.complete&&i.naturalWidth===0&&i.src&&!i.src.startsWith('http')).map(i=>i.src.slice(-40))")
    rec('깨진 이미지 없음',not br,str(br[:5]))
    an=await pg.evaluate("[...document.querySelectorAll('a[href^=\"#\"]')].map(a=>a.getAttribute('href')).filter(h=>h.length>1&&!document.getElementById(decodeURIComponent(h.slice(1))))")
    rec('내부 이동 링크 모두 연결',not an,str(sorted(set(an))[:8]))
    httpl=await pg.evaluate("[...document.querySelectorAll('a[href^=\"http:\"]')].map(a=>a.href)"); rec('보안 링크(https)',not httpl,str(httpl[:4]))
    rec('전체 시험 중 스크립트 오류 0',not pg.errs,str(pg.errs[:4]))
    # 모바일
    mp=await newpage(b,mobile=True)
    ov=await mp.evaluate("document.documentElement.scrollWidth-innerWidth"); rec('모바일 가로 넘침 없음',ov<=1,f'{ov}px')
    for fid,lab in [('f100Form','모바일 99,000원 100쪽'),('drForm','모바일 꿈 해몽'),('p1Form','모바일 1,000원')]:
      try: await test_form(mp,fid,lab,mobile=True)
      except Exception as ex: rec(lab,False,repr(ex)[:200]); await close(mp)
    bn=await mp.evaluate("[...document.querySelectorAll('section.gbw.gbw-row')].map(s=>s.querySelectorAll('li').length)"); rec('모바일 패밀리 배너 4개씩',set(bn)=={4},str(bn))
    rec('모바일 스크립트 오류 0',not mp.errs,str(mp.errs[:3]))

    # 리포트 플러스 가격대 6단계 시험
    tp=await newpage(b)
    await tp.fill('#fName','홍길동'); await tp.fill('#fDate','1970-05-05'); await tp.evaluate("document.getElementById('sajuForm').requestSubmit()"); await tp.wait_for_timeout(1500)
    # 2026-12-21: 가격대별 리포트 7→10개(e9c3f98, 12/20)에 맞춰 기대값 10
    rec('리포트 플러스 첫 화면 구역',await tp.evaluate("!!document.getElementById('rpTiers')&&document.querySelectorAll('#rpTiers .rp-t').length===10&&document.querySelectorAll('.rp-12w li').length===12"))
    rec('이번 주 도사 3인',await tp.evaluate("document.querySelectorAll('#rpWeek .rp-wk a').length===3"))
    exp={'p1Form':('t1',3),'tjForm':('t3',5),'dmForm':('t4',6),'f100Form':('t6',10),'drForm':('t2',3)}
    for fid,(tid,nb) in exp.items():
      await fill(tp,fid)
      if fid=='p1Form': await tp.evaluate("document.querySelector('#p1Cards [data-k]').click()"); await fill(tp,fid)
      await tp.evaluate(f"document.getElementById('{fid}').requestSubmit()"); await tp.wait_for_timeout(2200)
      sel='#drDone' if fid=='drForm' else '#sheet'
      r=await tp.evaluate(f"[...document.querySelectorAll('{sel} .rp-plus[data-tier]')].map(x=>x.dataset.tier+':'+x.querySelectorAll('.rp-b').length)")
      rec(f'리포트 플러스 {tid} 구성',bool(r) and r[-1]==f'{tid}:{nb}',str(r[-1:]))
      await close(tp)
    rec('리포트 플러스 시험 중 오류 0',not tp.errs,str(tp.errs[:3]))
    rec('도사 소개 영상 버튼 30',await tp.evaluate("document.querySelectorAll('#mGrid .dv-btn').length")==30)
    rec('이번 주 도사 영상 3',await tp.evaluate("document.querySelectorAll('#rpWeek video').length")==3)
    # 토정비결 정밀 리포트(A4 12장 · 10,000원) 시험
    rec('토정비결 오픈 기념 무료 표기 2곳',await tp.evaluate("document.querySelectorAll('.tj-free-badge').length")==2)
    await fill(tp,'tjForm'); await tp.evaluate("document.getElementById('tjForm').requestSubmit()"); await tp.wait_for_timeout(1500)
    rec('토정비결 무료 리포트 + 정밀 리포트 안내',await tp.evaluate("!!document.querySelector('#sheet .report pre')&&!!document.getElementById('tj12Buy')"))
    n12=await tp.evaluate("(window.TJ12&&TJ12.build().split('━━━━━━━━ ').length-1)||0"); rec('정밀 리포트 12장 생성',n12==12,str(n12))
    L=await tp.evaluate("TJ12.build().length"); rec('정밀 리포트 장당 1,000자 이상',L/12>=1000,str(L//12))
    await tp.evaluate("document.getElementById('tj12Buy').click()"); await tp.wait_for_timeout(300)
    await tp.evaluate("document.getElementById('tj12a1').checked=true;document.getElementById('tj12a2').checked=true;document.getElementById('tj12Pay').click()")
    m=await tp.evaluate("document.getElementById('tj12Msg').innerText"); rec('10,000원 결제 창 → 접수번호 발급','접수번호' in m,m[:40])
    await close(tp)
    await b.close()
  json.dump(R,open('/tmp/ls_check_result.json','w'),ensure_ascii=False)
  print('TOTAL',sum(1 for r in R if r[1]),'/',len(R))
asyncio.run(main())
