#!/usr/bin/env python3
"""네 홈(인사도움·받을돈 지킴이·조달도움·안전도움) 검수 100 × 4.
사용: python3 ops/qa3/qa3.py [--local DIR] [--out ops/qa3/report]
--local 을 주면 DIR/<home>/index.html 을 파일로 열고(공용 스크립트는 막음), 없으면 실제 사이트를 엽니다.
종료 코드: 실패가 있으면 1."""
import asyncio, json, re, sys, time, urllib.request, os
from playwright.async_api import async_playwright

HOMES = {
 'insa':   {'url': 'https://www.gipax.kr/insa/',   'name': '인사도움',      'en': 'INSADOUM'},
 'baddon': {'url': 'https://www.gipax.kr/baddon/', 'name': '받을돈 지킴이', 'en': 'RECEIVABLES AUTO'},
 'jodal':  {'url': 'https://www.gipax.kr/jodal/',  'name': '조달도움',      'en': 'PROCUREMENT AUTO'},
 'safety': {'url': 'https://www.gipax.kr/safety/', 'name': '안전도움',      'en': 'SAFETY DOUM'},
}
BANNED = ['최초', '최고', '유일', '1위', '보장합니다', '100%', '무조건', '벤치마킹']
args = sys.argv[1:]
LOCAL = args[args.index('--local') + 1] if '--local' in args else None
OUT = args[args.index('--out') + 1] if '--out' in args else 'ops/qa3/report'

def products():
    src = None
    if LOCAL and os.path.exists(os.path.join(LOCAL, 'pay/products.js')):
        src = open(os.path.join(LOCAL, 'pay/products.js'), encoding='utf-8').read()
    else:
        src = urllib.request.urlopen('https://www.gipax.kr/pay/products.js?x=%d' % time.time(), timeout=30).read().decode('utf-8')
    return {m.group(1): int(m.group(2)) for m in re.finditer(r"id: '([A-Z0-9-]+)', name: '[^']*', price: (\d+)", src)}

class R:
    def __init__(s, home): s.home = home; s.items = []
    def add(s, name, ok, info=''):
        s.items.append({'n': len(s.items) + 1, 'name': name, 'ok': bool(ok), 'info': str(info)[:200]})

async def safe(r, name, coro):
    try:
        v = await coro
        if isinstance(v, tuple): r.add(name, v[0], v[1])
        else: r.add(name, v)
    except Exception as e:
        r.add(name, False, 'error: ' + str(e).split('\n')[0])

async def run_home(b, key, H, PR):
    r = R(key)
    url = ('file://' + os.path.abspath(os.path.join(LOCAL, key, 'index.html'))) if LOCAL else H['url'] + '?qa=%d' % time.time()
    errs, errs_m, bad_req = [], [], []
    pg = await b.new_page(viewport={'width': 1280, 'height': 900})
    pg.on('pageerror', lambda e: errs.append(str(e)))
    pg.on('console', lambda m: errs.append(m.text) if m.type == 'error' and 'favicon' not in m.text and 'net::' not in m.text else None)
    if LOCAL:
        await pg.route('**/*', lambda rt: rt.continue_() if rt.request.url.startswith('file:') else rt.abort())
    else:
        # 도구 검사는 홈 자체 화면으로(공용 레이어의 떠 있는 버튼·레일이 클릭을 가리지 않게). 공용 레이어는 390px 화면에서 따로 검사.
        await pg.route('**/baroapp.kr/**', lambda rt: rt.abort())
    pg.on('response', lambda resp: bad_req.append(resp.url) if resp.status >= 400 and ('gipax.kr' in resp.url or 'baroapp.kr' in resp.url) else None)
    resp = await pg.goto(url, wait_until='load', timeout=60000)
    await pg.wait_for_timeout(1500 if LOCAL else 4000)
    E = pg.evaluate
    # ── 공통 40
    r.add('페이지 응답 정상', LOCAL or (resp and resp.status == 200), resp.status if resp else '')
    t = await pg.title(); r.add('제목에 홈 이름', H['name'] in t, t)
    d = await E("(document.querySelector('meta[name=description]')||{}).content||''"); r.add('설명 50~200자', 50 <= len(d) <= 200, len(d))
    r.add('대표 주소(canonical)', await E("(document.querySelector('link[rel=canonical]')||{}).href||''") == H['url'])
    r.add('공유 제목(og:title)', bool(await E("(document.querySelector('meta[property=\"og:title\"]')||{}).content")))
    r.add('공유 주소(og:url)', await E("(document.querySelector('meta[property=\"og:url\"]')||{}).content||''") == H['url'])
    r.add('모바일 화면 설정', bool(await E("!!document.querySelector('meta[name=viewport]')")))
    r.add('언어 ko', await E("document.documentElement.lang") == 'ko')
    r.add('파비콘 지정', bool(await E("!!document.querySelector('link[rel=icon]')")))
    h1 = await E("document.querySelectorAll('h1').length"); r.add('큰 제목(h1) 1개', h1 == 1, h1)
    r.add('본문 바로가기', bool(await E("!!document.querySelector('a.skip[href=\"#main\"]')")))
    r.add('본문 영역(main)', bool(await E("!!document.querySelector('main#main')")))
    ft = await E("(document.querySelector('footer')||{}).innerText||''")
    r.add('사업자등록번호 표기', '868-15-02223' in ft); r.add('운영 국회일보사 표기', '국회일보사' in ft); r.add('전화 02-783-3114', '02-783-3114' in ft); r.add('이메일 표기', 'news@dailypress.co.kr' in ft)
    r.add('영문 표기(로고)', H['en'] in (await E("document.body.innerText")))
    r.add('화면 오류 없음(1280)', not errs, errs[:2])
    ov = await E("document.documentElement.scrollWidth-innerWidth"); r.add('가로 넘침 없음(1280)', ov <= 1, ov)
    noalt = await E("[...document.images].filter(i=>!i.hasAttribute('alt')).length"); r.add('이미지 대체 글', noalt == 0, noalt)
    broken = await E("[...document.querySelectorAll('main img')].filter(i=>i.complete&&i.naturalWidth===0&&!i.loading).length"); r.add('본문 이미지 열림', broken == 0, broken)
    miss = await E("[...document.querySelectorAll('a[href^=\"#\"]')].map(a=>a.getAttribute('href')).filter(h=>h.length>1&&!document.getElementById(h.slice(1)))")
    r.add('안쪽 이동 링크 대상 있음', not miss, miss[:3])
    nr = await E("[...document.querySelectorAll('a[target=_blank]')].filter(a=>!/noopener/.test(a.rel)).length"); r.add('새 창 링크 안전', nr == 0, nr)
    body = await E("document.body.innerText")
    r.add('undefined 글자 없음', 'undefined' not in body); r.add('NaN 글자 없음', not re.search(r'\bNaN\b', body)); r.add('[object 글자 없음', '[object' not in body)
    for w in BANNED: r.add('금지 표현 없음: ' + w, w not in body)
    r.add('공유 이미지(og:image)', bool(await E("(document.querySelector('meta[property=\"og:image\"]')||{}).content")))
    r.add('테마 색 지정', bool(await E("!!document.querySelector('meta[name=theme-color]')")))
    ld = await E("(()=>{try{return JSON.parse(document.querySelector('script[type=\"application/ld+json\"]').textContent)}catch(e){return null}})()")
    r.add('구조화 데이터 읽힘', bool(ld) and ld.get('name') == H['name'], (ld or {}).get('name'))
    r.add('키보드 초점 표시 CSS', '.focus-visible' in '' or await E("[...document.styleSheets].some(ss=>{try{return [...ss.cssRules].some(x=>/focus-visible/.test(x.cssText))}catch(e){return false}})"))
    r.add('움직임 줄이기 설정', await E("[...document.styleSheets].some(ss=>{try{return [...ss.cssRules].some(x=>/prefers-reduced-motion/.test(x.cssText))}catch(e){return false}})"))
    r.add('부가세 표기', '부가세' in body)
    pl = await E("[...document.querySelectorAll('#shop .pc a')].map(a=>a.getAttribute('href'))")
    r.add('구매 버튼이 결제 센터로', bool(pl) and all(h and '/pay/' in h for h in pl), pl[:2])
    r.add('빈 버튼 없음', await E("[...document.querySelectorAll('button')].filter(b=>!b.textContent.trim()&&!b.getAttribute('aria-label')).length") == 0)
    r.add('상담 신청 양식', bool(await E("!!document.querySelector('#ask-f')")))
    r.add('CI 소개 상자', bool(await E("!!document.querySelector('#ci img')")))
    r.add('상품 상자', bool(await E("!!document.querySelector('#shop')")))
    # ── 상품 22 (무료 코너 2 + 상품 10 존재 + 가격 10)
    fc = await E("[...document.querySelectorAll('#shop .fc')].map(a=>a.getAttribute('href'))")
    r.add('무료 코너 2개', len(fc) == 2, fc)
    okfc = bool(fc)
    for h in fc:
        if not (h.startswith('#') and await E("!!document.getElementById(%s)" % json.dumps(h[1:]))): okfc = False
    r.add('무료 코너 이동 대상', okfc, fc)
    cards = await E("[...document.querySelectorAll('#shop .pc')].map(c=>({h:c.querySelector('a').getAttribute('href'),p:c.querySelector('small').innerText}))")
    r.add('유료 상품 10개', len(cards) == 10, len(cards))
    for i in range(10):
        c = cards[i] if i < len(cards) else None
        if not c: r.add('상품 %d 가격 일치' % (i + 1), False, '없음'); continue
        pid = c['h'].split('#')[-1]; pay = int(re.sub(r'[^\d]', '', c['p'].split('결제')[-1]) or 0)
        r.add('상품 %d 가격 일치(%s)' % (i + 1, pid), PR.get(pid) == pay, '%s 화면 %s / 결제표 %s' % (pid, pay, PR.get(pid)))
    # ── 홈별 기능 (나머지)
    await HOME_TESTS[key](pg, r, E)
    # ── 휴대폰 화면
    pm = await b.new_page(viewport={'width': 390, 'height': 844})
    pm.on('pageerror', lambda e: errs_m.append(str(e)))
    if LOCAL: await pm.route('**/*', lambda rt: rt.continue_() if rt.request.url.startswith('file:') else rt.abort())
    await pm.goto(url, wait_until='load', timeout=60000); await pm.wait_for_timeout(1200 if LOCAL else 14000)
    ovm = await pm.evaluate("document.documentElement.scrollWidth-innerWidth")
    wide = await pm.evaluate("(()=>{const W=document.documentElement.clientWidth,o=[];document.querySelectorAll('body *').forEach(e=>{const r=e.getBoundingClientRect();if(r.right>W+1&&r.width>0&&getComputedStyle(e).position!=='fixed'){let p=e.parentElement,c=false;while(p&&p!==document.body){if(getComputedStyle(p).overflowX!=='visible'&&p.getBoundingClientRect().right<=W+1){c=true;break}p=p.parentElement}if(!c)o.push((e.id||String(e.className)||e.tagName).slice(0,30)+'@'+((e.parentElement.closest('[id]')||{}).id||''))}});return o.slice(0,4)})()") if ovm > 1 else []
    r.add('가로 넘침 없음(390)', ovm <= 1, '%s %s' % (ovm, wide))
    r.add('화면 오류 없음(390)', not errs_m, errs_m[:2])
    sm = await pm.evaluate("[...document.querySelectorAll('main *')].filter(e=>{const s=getComputedStyle(e);return e.childElementCount===0&&e.innerText&&e.innerText.trim()&&parseFloat(s.fontSize)<11&&e.offsetParent}).length")
    r.add('11px 미만 글자 없음(390)', sm == 0, sm)
    if not LOCAL:
        try: await pm.wait_for_function("(()=>{const b=document.getElementById('gip-fambanner')||document.getElementById('gip-fam30'),a=document.getElementById('gip-awards-notice'),i=document.getElementById('gip-ai100');return !!(a&&b&&i&&a.nextElementSibling===b&&b.nextElementSibling===i)})()", timeout=25000)
        except Exception: pass
        r.add('하단 순서: 어워즈→AI 100→안내 데스크 + 우측 패밀리 배너', await pm.evaluate("(()=>{const a=document.getElementById('gip-awards-notice'),i=document.getElementById('gip-ai100'),d=document.getElementById('gip-desk'),g=document.getElementById('gbr');/* 2026-12-19 하단 39곳 상자는 삭제됨, 패밀리 링크는 우측 배너(#gbr) */return !!(a&&i&&d&&a.nextElementSibling===i&&i.nextElementSibling===d&&!document.getElementById('gip-fambanner')&&!document.getElementById('gip-fam30')&&g&&g.querySelectorAll('a[href]').length>=30)})()"), await pm.evaluate("(()=>{const f=id=>{const e=document.getElementById(id);return e?(e.nextElementSibling||{}).id||'끝':'없음'},g=document.getElementById('gbr');return 'aw→'+f('gip-awards-notice')+' ai→'+f('gip-ai100')+' 하단배너 '+(document.getElementById('gip-fambanner')||document.getElementById('gip-fam30')?'있음':'없음')+' 우측 '+(g?g.querySelectorAll('a[href]').length:'없음')})()"))
        r.add('본문 GIP 자원 404 없음', not bad_req, bad_req[:3])
    else:
        r.add('하단 순서(로컬 생략)', True, 'local'); r.add('본문 GIP 자원 404 없음(로컬 생략)', True, 'local')
    await pm.close(); await pg.close()
    return r

async def val(pg, sel): return (await pg.inner_text(sel)).strip()
def money(s): return int(re.sub(r'[^\d]', '', s) or 0)

async def t_insa(pg, r, E):
    s = await val(pg, '#s-net'); r.add('명세서 실지급액 계산', money(s) > 0, s)
    rows = await E("document.querySelectorAll('#s-body tr').length"); r.add('명세서 항목 8줄 이상', rows >= 8, rows)
    await pg.fill('#i-ot', '10'); await pg.wait_for_timeout(100); r.add('연장수당 반영', '연장' in await val(pg, '#s-body'))
    await pg.uncheck('#i-ins'); await pg.wait_for_timeout(100); r.add('4대보험 끄면 공제 줄어듦', '국민연금' not in await val(pg, '#s-body')); await pg.check('#i-ins'); await pg.fill('#i-ot', '0')
    r.add('인쇄 버튼', await E("!!document.getElementById('b-print')")); r.add('공유 버튼', await E("!!document.getElementById('b-share')"))
    for tab, out, name in [('t-ju', 'ju-o', '주휴수당'), ('t-yc', 'yc-o', '연차'), ('t-tj', 'tj-o', '퇴직금'), ('t-mw', 'mw-o', '최저임금'), ('t-hm', 'hm-o', '시급↔월급'), ('t-ye', 'ye-o', '해고예고'), ('t-ua', 'ua-o', '남은 연차수당'), ('t-du', 'du-o', '두루누리')]:
        await pg.click('#' + tab); await pg.wait_for_timeout(60); v = await val(pg, '#' + out); r.add('계산기: ' + name, v not in ('', '-'), v)
    await pg.click('#t-ju'); await pg.fill('#ju-h', '40'); await pg.fill('#ju-w', '10700'); r.add('주휴 40시간 = 85,600원', money(await val(pg, '#ju-o')) == 85600, await val(pg, '#ju-o'))
    await pg.click('#t-hm'); await pg.fill('#hm-h', '10700'); await pg.fill('#hm-w', '40'); r.add('월 209시간 = 2,236,300원', money(await val(pg, '#hm-o')) == 2236300, await val(pg, '#hm-o'))
    await pg.click('#t-mw'); await pg.fill('#mw-w', '10000'); r.add('최저임금 미달 경고', '미달' in await val(pg, '#mw-o'))
    await pg.fill('#bk-nm', 'QA직원'); await pg.fill('#bk-amt', '2236300'); await pg.click('#bk-f button[type=submit]'); await pg.wait_for_timeout(80)
    r.add('급여대장 넣기', 'QA직원' in await val(pg, '#bk-b')); r.add('급여대장 합계', money(await val(pg, '#bk-sum')) > 0)
    r.add('출퇴근 기록 계산', money(await val(pg, '#tm-o')) > 0); r.add('야간시간 계산', '야간' in await val(pg, '#tm-why'))
    await pg.fill('#ct-nm', 'QA'); r.add('근로계약서 작성', 'QA' in await val(pg, '#ct-out'))
    r.add('신고 일정 달력 버튼', await E("!!document.getElementById('b-ics')"))
    for x, name, act in [('x1', '노무 건강검진', None), ('x2', '진짜 비용', 'tc-o'), ('x3', '최저임금 인상', None), ('x4', '두루누리 일괄', None), ('x5', '퇴사 정산서', 'qs-o'), ('x6', '월급날 달력', 'pd-list'), ('x7', '한·영 명세서', None), ('x8', '읽어 주기', None), ('x9', 'AI 질문', None), ('x10', '다음 할 일', None)]:
        await pg.click('#plus [aria-controls=%s]' % x); await pg.wait_for_timeout(60); vis = await E("!document.getElementById('%s').hidden" % x)
        ok = vis and (await val(pg, '#' + act) not in ('', '-') if act else True); r.add('도구: ' + name, ok)
    await pg.click('#plus [aria-controls=x3]'); await pg.click('#mw2-run'); r.add('최저임금 인상 계산', (await val(pg, '#mw2-o')) != '-')
    await pg.click('#plus [aria-controls=x7]'); await pg.click('#en-make'); r.add('한·영 명세서 생성', 'Net pay' in await val(pg, '#en-o'))
    await pg.click('#plus [aria-controls=x9]'); await pg.fill('#ai-in', '010-1234-5678 문의'); await pg.click('#ai-make'); r.add('AI 질문 개인정보 지움', '010-1234' not in await val(pg, '#ai-o'))
    await pg.click('#plus [aria-controls=x10]'); await pg.click('#nx-run'); r.add('다음 할 일 추천', await E("document.querySelectorAll('#nx-o li').length") >= 3)

async def t_baddon(pg, r, E):
    r.add('시효 시계 표시', (await val(pg, '#c-d')) not in ('', '-'), await val(pg, '#c-d'))
    await pg.select_option('#c-kind', '1'); await pg.wait_for_timeout(60); r.add('음식·숙박 1년 근거', '제164조' in await val(pg, '#c-info'))
    await pg.select_option('#c-kind', '3'); r.add('물건값 3년 근거', '제163조' in await val(pg, '#c-info'))
    await pg.click('#lg-demo'); await pg.wait_for_timeout(150)
    r.add('장부 예시 넣기', await E("document.querySelectorAll('#lg-b tr').length") >= 3)
    r.add('남은 돈 합계', money(await val(pg, '#s-all')) > 0); r.add('연체 합계', money(await val(pg, '#s-late')) > 0)
    r.add('연령표 5칸', await E("document.querySelectorAll('#ag > div').length") == 5); r.add('거래처 순위', await E("document.querySelectorAll('#rk li').length") >= 1)
    r.add('월별 막대 6개', await E("document.querySelectorAll('#mb > div').length") == 6)
    await pg.click('button[data-pay]'); await pg.wait_for_timeout(60); r.add('입금 기록 창 열림', await E("!!document.querySelector('.payrow form')"))
    await pg.fill('.payrow input[name=a]', '1000'); await pg.click('.payrow button[type=submit]'); await pg.wait_for_timeout(80); r.add('입금 기록 반영', '받음' in await val(pg, '#lg-b'))
    await pg.fill('#lg-q', '동네'); await pg.wait_for_timeout(60); r.add('거래처 찾기', await E("document.querySelectorAll('#lg-b tr').length") >= 1); await pg.fill('#lg-q', '')
    await pg.select_option('#m-who', index=1); await pg.wait_for_timeout(60); r.add('독촉 문자 자동 채움', '(거래처)' not in await val(pg, '#m-text'))
    await pg.select_option('#d-who', index=1); r.add('청구서 자동 작성', '청구' in await val(pg, '#d-text'))
    await pg.click('button[data-d=cert]'); r.add('내용증명 초안', '내 용 증 명' in await val(pg, '#d-text'))
    r.add('외상 전 체크 5', await E("document.querySelectorAll('#pv1 li').length") == 5); r.add('지급명령 준비 5', await E("document.querySelectorAll('#pv2 li').length") == 5)
    r.add('현금흐름 막대 3개', await E("document.querySelectorAll('#k-bars > div').length") == 3)
    for b in ['lg-csv', 'lg-ics', 'lg-print', 'lg-save']: r.add('버튼 있음: ' + b, await E("!!document.getElementById('%s')" % b))
    await pg.evaluate("document.querySelectorAll('details').forEach(d=>d.open=true)"); await pg.fill('#lg-paste', 'QA상회,300000,2026-11-30'); await pg.click('#lg-import'); r.add('엑셀 붙여 넣기', '1건' in await val(pg, '#lg-imsg'))
    for y, name, out in [('y1', '오늘 할 일', 'td'), ('y2', '신용 등급', 'cr'), ('y3', '버틸 수 있는 날', 'rw-o'), ('y4', '지연손해금', 'li-o'), ('y5', '지급명령 비용', 'pf-o'), ('y6', '조기 할인', 'ds-o'), ('y7', '분할 상환', 'in-o'), ('y8', '잔액 확인서', 'bc-o'), ('y9', '대손세액공제', None), ('y10', '다음 할 일', 'nx')]:
        await pg.click('#plus [aria-controls=%s]' % y); await pg.wait_for_timeout(80)
        ok = await E("!document.getElementById('%s').hidden" % y) and (await val(pg, '#' + out) not in ('', '-') if out else True); r.add('도구: ' + name, ok)
    await pg.click('#plus [aria-controls=y5]'); await pg.fill('#pf-a', '7600000'); r.add('지급명령 인지 3,800원', money(await val(pg, '#pf-o')) == 3800, await val(pg, '#pf-o'))
    await pg.fill('#pf-a', '50000000'); r.add('지급명령 인지 23,000원', money(await val(pg, '#pf-o')) == 23000, await val(pg, '#pf-o'))
    await pg.click('#plus [aria-controls=y4]'); r.add('지연손해금 이율 근거', '상법' in await E("document.getElementById('li-r').innerText"))
    r.add('대손 근거 조문', '제45조' in await val(pg, '#y9'))

async def t_jodal(pg, r, E):
    SAMPLE = "공고번호: R26BK01234567-000\n공고명: QA 홍보물 제작 용역\n기초금액: 48,500,000원\n추정가격: 44,090,909원\n예비가격 기초금액 ±2%\n낙찰하한율 87.745%\n시각디자인업 등록 업체\n지역제한: 경기도 소재 업체\n공동수급 불허\n입찰서 제출 마감: 2099. 12. 28. 10:00\n적격심사 서류: 이행실적 증명서, 신용평가 등급 확인서, 국세 완납 증명"
    r.add('공고 표 4줄', await E("document.querySelectorAll('.sheet table.gz tr').length") == 4)
    r.add('출처 표기', '조달청' in await val(pg, '.sheet .src'))
    await pg.fill('#an-in', SAMPLE); await pg.click('#an-go'); a = await val(pg, '#an-o')
    for k, name in [('R26BK01234567-000', '공고번호'), ('QA 홍보물', '공고명'), ('2099-12-28 10:00', '마감'), ('48,500,000원', '기초금액'), ('87.745%', '하한율'), ('±2%', '범위'), ('적격심사', '계약 방법'), ('경기도', '지역 제한'), ('불허', '공동수급'), ('시각디자인업', '업종')]:
        r.add('공고문 읽기: ' + name, k in a, k)
    await pg.click('#an-fill'); r.add('계산기 채움', await pg.input_value('#k-base') == '48500000'); r.add('서류가방 채움', await pg.input_value('#bg-no') == 'R26BK01234567-000')
    r.add('투찰 안전액 계산', money(await val(pg, '#o-safe')) > 0)
    await pg.click('#plus [aria-controls=z2]'); await pg.select_option('#pr-rg', '서울'); await pg.fill('#pr-ind', '시각디자인업')
    await pg.click('#plus [aria-controls=z3]'); m = await val(pg, '#mt-o'); r.add('자격: 지역 불일치 잡음', '서울' in m and '안 맞음' in m); r.add('자격: 업종 맞음', '업종이 맞습니다' in m)
    await pg.click('#plus [aria-controls=z4]'); r.add('할까 말까 점수', '점' in await val(pg, '#go-o'))
    await pg.click('#plus [aria-controls=z5]'); r.add('공고 서류 목록', await E("document.querySelectorAll('#dc-o li').length") >= 5)
    await pg.click('#plus [aria-controls=z6]'); r.add('남는 돈 계산', money(await val(pg, '#pm-o')) != 0)
    await pg.click('#plus [aria-controls=z7]'); r.add('계약 뒤 일정', await E("document.querySelectorAll('#sc-o li').length") >= 6)
    await pg.click('#plus [aria-controls=z8]'); r.add('발표 예상 질문 10', await E("document.querySelectorAll('#pt-q li').length") == 10)
    await pg.click('#plus [aria-controls=z9]'); await pg.click('#ai-copy'); r.add('AI 요약 요청문', '지어내지' in await val(pg, '#ai-o'))
    await pg.click('#plus [aria-controls=z10]'); r.add('다음 할 일 연결', await E("document.querySelectorAll('#nx-o li').length") >= 5)
    await pg.click('#bg-f button[type=submit]'); await pg.wait_for_timeout(80); r.add('서류가방 담기', 'QA 홍보물' in await val(pg, '#bg-b')); r.add('오늘 요약', '진행 중' in await val(pg, '#bg-today'))
    for b in ['bg-ics', 'bg-csv', 'bg-save']: r.add('버튼 있음: ' + b, await E("!!document.getElementById('%s')" % b))
    for i in range(10): await pg.click('#qs button[data-i="%d"][data-v="1"]' % i)
    r.add('준비도 10/10 도장', await E("!document.getElementById('dx-seal').hidden"))
    await pg.click('#sm-run'); r.add('복수예가 연습', '원' in await val(pg, '#sm-t')); r.add('분포 막대 30', await E("document.querySelectorAll('#sm-h i').length") == 30)
    await pg.fill('#hs-nm', 'QA'); await pg.fill('#hs-base', '100000000'); await pg.fill('#hs-pre', '99500000'); await pg.fill('#hs-me', '87400000'); await pg.click('#hs-f button[type=submit]'); r.add('투찰 기록', '-0.500%' in await val(pg, '#hs-sum'))
    await pg.fill('#cp-nm', 'QA사'); await pg.fill('#cp-rt', '87.9'); await pg.click('#cp-f button[type=submit]'); r.add('경쟁사 메모', 'QA사' in await val(pg, '#cp-sum'))
    await pg.fill('#w-req', '시안 3종'); r.add('요구사항 대응표', '시안 3종' in await val(pg, '#w-req-t')); r.add('제안서 6장', '6장' in await val(pg, '#w-out'))
    r.add('제출 전 확인 8', await E("document.querySelectorAll('#w-ck li').length") == 8)

async def t_safety(pg, r, E):
    async def ev(x): return await E(x)
    # 적용 진단 6
    await pg.fill('#ap-n', '7'); await pg.select_option('#ap-ind', '제조'); r.add('진단: 7명 적용 대상', '적용 대상입니다' in await val(pg, '#ap-res'))
    await pg.fill('#ap-n', '3'); r.add('진단: 3명 대상 아님', '대상이 아닙니다' in await val(pg, '#ap-res'))
    r.add('진단: 공사금액 칸 숨김(제조)', await ev("document.getElementById('ap-amt-w').offsetHeight===0"))
    await pg.select_option('#ap-ind', '건설'); r.add('진단: 공사금액 칸 표시(건설)', await ev("document.getElementById('ap-amt-w').offsetHeight>0"))
    r.add('진단: 건설 4명은 대상 아님', (await pg.fill('#ap-n', '4')) or '대상이 아닙니다' in await val(pg, '#ap-res'))
    await pg.fill('#ap-n', '12'); await pg.fill('#ap-amt', '30'); r.add('진단: 건설 50억 미만 안내', '50억 원 미만' in await val(pg, '#ap-res'))
    # 9대 조치 7
    r.add('9대 조치 9항목', await ev("document.querySelectorAll('#du-list li').length") == 9)
    r.add('9대 조치 버튼 27개', await ev("document.querySelectorAll('#du-list button').length") == 27)
    for i in range(9): await pg.click(f'#du-list li[data-i="{i}"] button[data-v="2"]')
    r.add('9대 조치 모두 했다 = 100점', (await val(pg, '#du-score')) == '100점', await val(pg, '#du-score'))
    await pg.click('#du-list li[data-i="3"] button[data-v="0"]'); r.add('9대 조치 빠진 항목 안내', '예산' in await val(pg, '#du-todo'))
    r.add('9대 조치 점수 갱신', (await val(pg, '#du-score')) == '89점', await val(pg, '#du-score'))
    r.add('반기 점검 달력 버튼', await ev("!!document.getElementById('du-ics')"))
    await pg.click('#du-save'); r.add('점검 결과 기록함 저장', '9대 조치 점검' in await val(pg, '#lg-l'))
    # 위험성평가 10
    for ind, n in [('음식점', 5), ('건설·인테리어', 5), ('사무실', 5)]:
        await pg.select_option('#rk-ind', ind); await pg.click('#rk-load'); r.add('위험성평가 예시: ' + ind, await ev("document.querySelectorAll('#rk-b tr').length") == n)
    await pg.click('#rk-add'); r.add('위험성평가 한 줄 추가', await ev("document.querySelectorAll('#rk-b tr').length") == 6)
    r.add('위험성 고 요약', '고 ' in await val(pg, '#rk-sum'))
    await pg.select_option('#rk-b tr:first-child select[data-k=st]', '완료'); await pg.wait_for_timeout(50); r.add('진행 상태 반영', '완료 1' in await val(pg, '#rk-sum'))
    await pg.select_option('#rk-m', 'c'); r.add('체크리스트 방식 전환', (await val(pg, '#rk-hl')) == '조치'); await pg.select_option('#rk-m', '3')
    for b in ['rk-print', 'rk-csv', 'rk-share']: r.add('버튼 있음: ' + b, await ev("!!document.getElementById('%s')" % b))
    # TBM 5
    r.add('TBM 위험요인 자동 반영', '→' in await val(pg, '#tb-out'))
    await pg.fill('#tb-w', 'QA 작업'); r.add('TBM 작업 입력 반영', 'QA 작업' in await val(pg, '#tb-out'))
    for lang, word in [('vi', 'Tiếng Việt'), ('en', 'English'), ('zh', '中文')]:
        await pg.select_option('#tb-l', lang); r.add('TBM 다국어: ' + lang, word in await val(pg, '#tb-out'))
    # 직원 의견 3
    await pg.fill('#vo-where', 'QA 계단'); await pg.fill('#vo-what', 'QA 미끄러움'); await pg.click('#vo-f button[type=submit]'); await pg.wait_for_timeout(50)
    r.add('직원 의견 저장', 'QA 계단' in await val(pg, '#vo-l'))
    n0 = await ev("document.querySelectorAll('#rk-b tr').length"); await pg.click('#vo-l button[data-to="0"]'); r.add('의견 → 위험성평가 추가', await ev("document.querySelectorAll('#rk-b tr').length") == n0 + 1)
    r.add('의견 기록함 반영', '직원 의견' in await val(pg, '#lg-l'))
    # 교육 3
    await pg.fill('#ed-a', '2'); await pg.fill('#ed-b', '5'); await pg.fill('#ed-c', '1'); await pg.fill('#ed-n', '0/1/2')
    o = await val(pg, '#ed-o'); r.add('교육: 반기 72시간', '72시간' in o, o[:60]); r.add('교육: 연 160시간', '160시간' in o); r.add('교육: 채용 시 20시간', '20시간' in o)
    # 사고·지원·기록 3
    r.add('사고 대응 5단계', await ev("document.querySelectorAll('#accident .steps li').length") == 5)
    r.add('공공 지원 4곳 공식 주소', await ev("[...document.querySelectorAll('#sup a')].length===4 && [...document.querySelectorAll('#sup a')].every(a=>/kosha\\.or\\.kr|moel\\.go\\.kr/.test(a.href))"))
    r.add('기록 내려받기 버튼', await ev("!!document.getElementById('lg-dl') && !!document.getElementById('lg-csv')"))

HOME_TESTS = {'insa': t_insa, 'baddon': t_baddon, 'jodal': t_jodal, 'safety': t_safety}

async def main():
    PR = products(); res = {}
    async with async_playwright() as p:
        b = await p.chromium.launch()
        for k, H in HOMES.items():
            try: res[k] = (await run_home(b, k, H, PR)).items
            except Exception as e: res[k] = [{'n': 1, 'name': '검수 실행', 'ok': False, 'info': str(e)[:200]}]
        await b.close()
    now = time.strftime('%Y-%m-%d %H:%M', time.gmtime(time.time() + 9 * 3600))
    lines = ['# 네 홈 검수 100 — %s (KST)\n' % now]; fail = 0
    for k, items in res.items():
        f = [i for i in items if not i['ok']]; fail += len(f)
        lines.append('## %s — %d / %d 통과' % (HOMES[k]['name'], len(items) - len(f), len(items)))
        if len(items) != 100: lines.append('- 주의: 검사 항목 수 %d (100이어야 함)' % len(items))
        lines += ['- 실패 %d. %s — %s' % (i['n'], i['name'], i['info']) for i in f] or ['- 실패 없음']
        lines.append('')
    lines.append('**전체 실패 %d건**' % fail)
    os.makedirs(os.path.dirname(OUT) or '.', exist_ok=True)
    open(OUT + '.md', 'w', encoding='utf-8').write('\n'.join(lines) + '\n')
    json.dump({'at': now, 'fail': fail, 'homes': res}, open(OUT + '.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
    print('\n'.join(lines))
    sys.exit(1 if fail else 0)

asyncio.run(main())
