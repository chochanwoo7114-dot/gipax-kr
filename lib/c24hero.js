/* GIP 상단 큰 상자 — 국내 10대 그룹 홈페이지 첫 화면의 구성·서체 느낌·움직임 벤치마킹 (2026-12-19)
   상표·로고·그룹 고유 문구는 쓰지 않고 각 홈 CI 색을 씀.
   공통: 도는 문양(홈마다 다름) + 큰 제목 단어 롤링 + 머리표 + 바로가기 */
(function () {
  var D = document, P = location.pathname;
  var GF = 'https://fonts.googleapis.com/css2?family=';
  var PRE = 'https://cdn.jsdelivr.net/gh/orioncactus/pretendard@v1.3.9/dist/web/variable/pretendardvariable-dynamic-subset.min.css';
  var C = {
    // 삼성형: 흰 바탕·제품 중심 분할·작은 파란 머리표 + 굵은 검정 제목
    halfday:  { t: 'clean', bg: '#FFFFFF', fg: '#0B1020', ac: '#2541A8', ac2: '#D9790E', f: '"Pretendard Variable",Pretendard,sans-serif', fu: PRE, fw: 700, m: 'ring',
                e: 'Available now · 반나절임원', a: '임원은 필요한데', r: ['연봉은 부담될 때', '재무 임원을 반나절', '마케팅 임원을 반나절', '필요한 만큼만'], b: '무료 비교하기' },
    // SK형: 어두운 사진 톤·가운데 한 줄·가는 글씨 속 굵은 핵심어
    ceoclass: { t: 'lite', bg: 'linear-gradient(180deg,#F5F9FD 0%,#E8F2F9 100%)', fg: '#0B1120', ac: '#1FB5D6', ac2: '#F2A516', f: '"Gothic A1",sans-serif', fu: GF + 'Gothic+A1:wght@300;400;700;900&display=swap', fw: 300, kw: 1, center: 1, m: 'wings',
                e: 'CEO CLASS', a: '대표가 배우면', r: ['회사가 바뀝니다', '하루 10분 AI 경영', '숫자가 보이고', '일손이 줄고'], b: '무료 수업표 받기' },
    // 현대차형: 밝은 회색 캐러셀·좌우 화살표와 옆 슬라이드 이름·점 표시
    export:   { t: 'carousel', bg: '#F2F0EE', fg: '#0E2C4B', ac: '#12395E', ac2: '#D83838', f: '"IBM Plex Sans KR",sans-serif', fu: GF + 'IBM+Plex+Sans+KR:wght@300;500;700&display=swap', fw: 500, m: 'ellipse',
                e: 'EXPORT ROUTE', a: '국내가 막히면', r: ['바다 건너로', '첫 바이어까지', '서류는 함께', '업종 상관없이'], b: '무료 진단하기' },
    // LG형: 꽉 찬 빛 그라데이션 + 흰 큰 제목 + 흰 ㄱ자 틀
    review:   { t: 'mesh', bg: '#F4FBF9', fg: '#0E3B35', ac: '#138F7F', ac2: '#F86868', f: '"Noto Sans KR",sans-serif', fu: GF + 'Noto+Sans+KR:wght@400;700;900&display=swap', fw: 700, m: 'mesh', mc: ['#FFD6D6', '#C4EDE6', '#DCE0F7', '#FFE6CC'],
                e: '평판도움', a: '별점 하나에', r: ['밤잠 설치는 사장님께', '답글은 정성껏', '불만은 기회로', '평판은 꾸준히'], b: '무료 답글 만들기' },
    // 롯데형: 어두운 배경·명조 영문 머리말(한 단어 강조 상자)·가운데 큰 제목·둥근 아이콘 3개·옆 점 메뉴·SCROLL
    ieum:     { t: 'lite', bg: 'radial-gradient(120% 90% at 50% 0%,#FFFFFF 0%,#FAF5EE 60%,#F1E8DC 100%)', fg: '#1B2550', ac: '#C8915A', ac2: '#2FA08C', f: '"Noto Serif KR",serif', fu: GF + 'Noto+Serif+KR:wght@400;700;900&display=swap', fw: 700, m: 'circle', center: 1, scroll: 1, side: 1,
                eh: 'Legacy <mark>Connected</mark> Forward', icons: [['#tips', '∞', '승계 꿀팁'], ['#quiz', '✓', '준비 진단'], ['#ask', '✉', '비공개 상담']],
                a: '평생 일군 회사', r: ['다음 사람에게 잇습니다', '자녀에게', '함께 일한 직원에게', '새 주인에게'], b: '무료 진단하기' },
    // 한화형: 꽉 찬 장면·왼쪽 아래 흰 제목·작은 알약 표시
    academy:  { t: 'lite', bg: 'linear-gradient(160deg,#FFFBF1 0%,#F4F7FC 100%)', fg: '#0B192C', ac: '#F2B233', ac2: '#E2672B', f: '"Gothic A1",sans-serif', fu: GF + 'Gothic+A1:wght@400;700;900&display=swap', fw: 700, m: 'orbit3', tag: 1,
                e: '창업 소개', a: '취업 문이 좁아질수록', r: ['창업은 넓어집니다', '아이템 선정부터', '정부 지원까지', 'AI와 함께'], b: '무료로 시작하기' },
    // HD현대형: 검은 영화 장면·가운데 굵은 제목이 흐릿하게 드러남
    safety:   { t: 'lite', bg: 'linear-gradient(180deg,#FFF6EE 0%,#FFFFFF 100%)', fg: '#1A1A1A', ac: '#E25D19', ac2: '#FFC145', f: '"Black Han Sans",sans-serif', fu: GF + 'Black+Han+Sans&display=swap', fw: 400, m: 'beam', reveal: 1,
                e: 'SAFETY', a: '직원 5명부터', r: ['중대재해처벌법 대상입니다', '위험성평가부터', '안전 서류까지', '오늘 시작합니다'], b: '무료 점검하기' },
    // 포스코형: 검은 바탕 쇳물 빛·흰 테두리 버튼
    stock:    { t: 'lite', bg: 'radial-gradient(90% 80% at 80% 70%,#FFEFD2 0%,#FFF8EC 50%,#FFFFFF 100%)', fg: '#2A1606', ac: '#F2B01E', ac2: '#FF6A1F', f: '"IBM Plex Sans KR",sans-serif', fu: GF + 'IBM+Plex+Sans+KR:wght@400;700&display=swap', fw: 700, m: 'glow', outline: 1,
                e: 'STOCK CASH', a: '창고에 잠든 재고', r: ['현금으로 깨우고', '보관비는 줄이고', '판로는 넓히고', '팔린 뒤에만 수수료'], b: '무료 계산하기' },
    // GS형: 하얀 여백·왼쪽 정렬 굵은 두 줄
    margin:   { t: 'clean', bg: '#FFFFFF', fg: '#111827', ac: '#C8102E', ac2: '#14213D', f: '"Noto Sans KR",sans-serif', fu: GF + 'Noto+Sans+KR:wght@400;700;900&display=swap', fw: 900, m: 'dotted',
                e: '남는장사', a: '원가가 올라도', r: ['단가를 지키고', '고정비를 덜고', '서로 사 주고', '남는 장사로'], b: '무료 점검하기' },
    // CJ형: 어두운 무대·굵은 영문+한글·세 색 점
    together: { t: 'lite', bg: 'radial-gradient(100% 80% at 30% 0%,#E6F1FF 0%,#F3F8FF 55%,#FFFFFF 100%)', fg: '#13284A', ac: '#F86808', ac2: '#48A9D8', f: '"Montserrat","Noto Sans KR",sans-serif', fu: GF + 'Montserrat:wght@800&family=Noto+Sans+KR:wght@400;700;900&display=swap', fw: 900, m: 'dots3', mc: ['#F86808', '#48A9D8', '#22477A'],
                e: 'MAKE IT TOGETHER', a: '혼자 사면 소매가', r: ['함께 사면 도매가', '묶으면 큰 회사 가격', '견적은 한 번에', '회원 수수료 0원'], b: '무료로 시작하기' }
  };
  var k = (P.match(/^\/([a-z]+)/) || [])[1];
  var c = C[k]; if (!c || k === 'margin') return; /* 남는장사는 가비아형 배너(gip-gbb.js) */
  var hero = D.querySelector('section.hero'); if (!hero || hero.getAttribute('data-g10')) return;
  hero.setAttribute('data-g10', c.t);
  var RM = matchMedia('(prefers-reduced-motion: reduce)').matches;
  var dark = c.t === 'dark' || c.t === 'lite';

  if (!D.getElementById('g10-font')) { var l = D.createElement('link'); l.id = 'g10-font'; l.rel = 'stylesheet'; l.href = c.fu; D.head.appendChild(l); }
  var H = 'section.hero[data-g10]', T = H + ' .w>:first-child';
  var css2, css =
    H + '{position:relative;overflow:hidden;isolation:isolate;background:' + (c.img ? (c.t === 'clean' ? 'linear-gradient(90deg,#fff 0,#fff 38%,rgba(255,255,255,.78) 58%,rgba(255,255,255,.25) 100%),url(' + c.img + ') right center/cover no-repeat,#fff' : 'linear-gradient(' + (c.center ? '180deg,rgba(8,12,28,.72),rgba(8,12,28,.55) 50%,rgba(8,12,28,.85)' : '90deg,rgba(5,8,16,.9) 0,rgba(5,8,16,.7) 45%,rgba(5,8,16,.35) 100%') + '),url(' + c.img + ') center/cover no-repeat,#05070C') : c.bg) + '!important;color:' + c.fg + '}' +
    H + '>.w{position:relative;z-index:1}' +
    H + ' h1,' + H + ' .g10-e,' + H + ' .g10-cta,' + H + ' .g10-ic,' + H + ' .g10-car{font-family:' + c.f + '!important}' +
    (dark ? T + ',' + T + ' p,' + T + ' li,' + T + ' small,' + T + ' span:not(.g10-w){color:' + c.fg + '!important}' + T + ' p{opacity:1}' + (c.t === 'lite' ? H + ' .facts span,' + H + ' .facts small{color:' + c.fg + '!important;opacity:.78}' : '') + T + ' a:not(.g10-cta):not(.g10-cta2){color:inherit}' : '') +
    (c.t === 'carousel' ? T + '>p{color:' + c.fg + '!important}' : '') +
    '.g10-h{margin:10px 0 20px!important;font-weight:' + c.fw + '!important;font-size:clamp(36px,5.2vw,74px)!important;line-height:1.16!important;letter-spacing:' + (c.t === 'carousel' ? '-.01em' : '-.035em') + '!important;word-break:keep-all;color:' + c.fg + '!important}' +
    '.g10-h .a{display:block}.g10-h .rl{display:grid;color:' + c.ac + '}' +
    (c.kw ? '.g10-h{font-size:clamp(30px,4.2vw,58px)!important}.g10-h .rl{font-weight:900}' : '') +
    '.g10-h .rl>span{grid-area:1/1;transition:transform .8s cubic-bezier(.2,.7,.2,1),opacity .8s ease,filter .8s ease}' +
    '.g10-h .rl>span.off{opacity:0;transform:translateY(40%);filter:blur(8px)}.g10-h .rl>span.gone{opacity:0;transform:translateY(-40%);filter:blur(8px)}' +
    (c.t === 'carousel' ? '.g10-h .rl>span.off{transform:translateX(30%);filter:none}.g10-h .rl>span.gone{transform:translateX(-30%);filter:none}' : '') +
    '.g10-sr{position:absolute!important;width:1px;height:1px;overflow:hidden;clip:rect(0 0 0 0);white-space:nowrap}' +
    '.g10-e{display:inline-flex;align-items:center;gap:8px;font-size:14px;font-weight:700;letter-spacing:.06em;color:' + c.ac + '}' +
    '.g10-e.tag{background:rgba(0,0,0,.45);color:#fff;border-radius:999px;padding:6px 14px 6px 10px;letter-spacing:0;font-weight:600}.g10-e.tag:before{content:"";width:8px;height:8px;border-radius:50%;background:' + c.ac2 + '}' +
    '.g10-e.lt{font-family:"Noto Serif KR",serif!important;font-size:clamp(17px,1.8vw,22px);font-weight:400;letter-spacing:0;color:' + c.fg + '}.g10-e.lt mark{background:' + c.ac + ';color:#fff;padding:0 6px;margin:0 4px}' +
    '.g10-cta{display:inline-flex;align-items:center;gap:10px;margin:4px 0 18px;text-decoration:none;font-weight:700;font-size:16px;padding:14px 24px;' +
      (c.outline ? 'border:1px solid ' + c.fg + ';color:' + c.fg + '!important;background:transparent' : c.t === 'clean' ? 'background:' + c.ac + ';color:#fff!important;border-radius:999px' : c.t === 'carousel' ? 'background:' + c.ac + ';color:#fff!important' : 'background:' + c.ac + ';color:' + (c.t === 'mesh' ? '#fff' : '#0B1120') + '!important;border-radius:' + (c.t === 'mesh' ? '0' : '999px')) + '}' +
    '.g10-cta:after{content:"→";transition:transform .2s}.g10-cta:hover:after{transform:translateX(4px)}.g10-cta:focus-visible{outline:3px solid ' + c.ac2 + ';outline-offset:3px}' +
    '.g10-m{position:absolute;z-index:0;pointer-events:none}' +
    '.g10-scroll{position:absolute;z-index:1;left:50%;bottom:14px;transform:translateX(-50%);font:600 11px/1 sans-serif;letter-spacing:.2em;color:' + c.fg + ';opacity:.7}.g10-scroll:after{content:"";display:block;width:1px;height:26px;margin:8px auto 0;background:currentColor;animation:g10d 1.8s ease-in-out infinite}' +
    '@keyframes g10d{0%{transform:scaleY(0);transform-origin:top}50%{transform:scaleY(1);transform-origin:top}51%{transform-origin:bottom}100%{transform:scaleY(0);transform-origin:bottom}}' +
    '@keyframes g10r{to{transform:rotate(360deg)}}@keyframes g10rr{to{transform:rotate(-360deg)}}' +
    '.g10-ic{display:flex;justify-content:center;gap:22px;margin:6px 0 20px;flex-wrap:wrap}.g10-ic a{display:flex;flex-direction:column;align-items:center;gap:8px;text-decoration:none;color:' + c.fg + '!important;font-size:14px;font-weight:700}.g10-ic b{display:grid;place-items:center;width:66px;height:66px;border-radius:50%;background:rgba(255,255,255,.12);border:1px solid rgba(255,255,255,.35);font-size:24px;color:' + c.ac + ';transition:background .2s}.g10-ic a:hover b{background:rgba(255,255,255,.22)}' +
    '.g10-side{position:absolute;z-index:1;left:22px;top:50%;transform:translateY(-50%);display:flex;flex-direction:column;gap:14px}.g10-side i{width:7px;height:7px;border-radius:50%;background:' + c.ac + ';opacity:.5}.g10-side i:first-child{opacity:1;box-shadow:0 0 0 4px ' + c.ac + '40}' +
    '.g10-car{display:flex;align-items:center;gap:14px;margin:0 0 16px;font-size:14px;color:' + c.fg + '}.g10-car button{width:40px;height:40px;border:1px solid ' + c.fg + '40;background:transparent;border-radius:50%;cursor:pointer;color:' + c.fg + ';font-size:18px}.g10-car button:hover{background:' + c.fg + '10}.g10-car .nm{min-width:7em;opacity:.7}.g10-car .dt{display:flex;gap:6px}.g10-car .dt i{width:7px;height:7px;border-radius:50%;background:' + c.fg + '30}.g10-car .dt i.on{background:' + c.ac + ';width:20px;border-radius:4px}' +
    (c.center ? T + '{text-align:center}' + H + ' .g10-h .rl{justify-items:center}' : '') +
    '@media (max-width:700px){.g10-m{transform:scale(.6);transform-origin:right bottom}.g10-cta{padding:12px 18px;font-size:15px}.g10-side{display:none}.g10-ic{gap:14px}.g10-ic b{width:54px;height:54px}.g10-car .nm{display:none}}' +
    '@media (prefers-reduced-motion:reduce){.g10-m,.g10-m *{animation:none!important}.g10-h .rl>span{transition:none}.g10-scroll:after{animation:none}}';

  var M = '';
  switch (c.m) {
    case 'ring':
      css += '.g10-ring{right:-120px;top:50%;width:620px;height:620px;margin-top:-310px;border:1px solid ' + c.ac + '33;border-radius:50%;animation:g10r 40s linear infinite}.g10-ring:before{content:"";position:absolute;top:-7px;left:50%;width:14px;height:14px;border-radius:50%;background:' + c.ac + '}.g10-ring:after{content:"";position:absolute;inset:70px;border:1px dashed ' + c.ac2 + '55;border-radius:50%;animation:g10rr 26s linear infinite}';
      M = '<div class="g10-m g10-ring"></div>'; break;
    case 'wings':
      css += '.g10-wing{left:50%;top:50%;width:620px;height:620px;margin:-310px 0 0 -310px;border-radius:50%;background:conic-gradient(from 0deg,transparent 0 55%,' + c.ac + 'CC 70%,transparent 85%);opacity:.5;animation:g10r 18s linear infinite;-webkit-mask:radial-gradient(circle,transparent 60%,#000 61%,#000 70%,transparent 71%);mask:radial-gradient(circle,transparent 60%,#000 61%,#000 70%,transparent 71%)}.g10-wing.b{width:460px;height:460px;margin:-230px 0 0 -230px;background:conic-gradient(from 180deg,transparent 0 55%,' + c.ac2 + 'CC 72%,transparent 88%);animation:g10rr 12s linear infinite}';
      M = '<div class="g10-m g10-wing"></div><div class="g10-m g10-wing b"></div>'; break;
    case 'ellipse':
      css += '.g10-ell{right:-160px;bottom:-140px;width:760px;height:760px;animation:g10r 60s linear infinite}.g10-ell i{position:absolute;inset:0;border:1px solid ' + c.ac + '40;border-radius:50%;transform:scaleY(.42)}.g10-ell i+i{transform:scaleY(.42) rotate(60deg)}.g10-ell i+i+i{transform:scaleY(.42) rotate(120deg)}.g10-ell b{position:absolute;left:50%;top:29%;width:10px;height:10px;border-radius:50%;background:' + c.ac2 + ';box-shadow:0 0 18px ' + c.ac2 + '}';
      M = '<div class="g10-m g10-ell"><i></i><i></i><i></i><b></b></div>'; break;
    case 'mesh':
      var mc = c.mc;
      css += '.g10-mesh{inset:-30%;animation:g10r 30s linear infinite}.g10-mesh i{position:absolute;width:55%;height:55%;border-radius:50%;filter:blur(70px);opacity:.85}.g10-mesh i:nth-child(1){left:5%;top:5%;background:' + mc[0] + '}.g10-mesh i:nth-child(2){right:5%;top:15%;background:' + mc[1] + '}.g10-mesh i:nth-child(3){left:20%;bottom:5%;background:' + mc[2] + '}.g10-mesh i:nth-child(4){right:15%;bottom:10%;background:' + mc[3] + '}' +
        H + ':after{content:"";position:absolute;z-index:0;left:24px;top:24px;width:54px;height:54px;border-left:10px solid rgba(19,143,127,.85);border-top:10px solid rgba(19,143,127,.85);pointer-events:none}';
      M = '<div class="g10-m g10-mesh"><i></i><i></i><i></i><i></i></div>'; break;
    case 'circle':
      css += '.g10-cir{left:50%;top:50%;width:640px;height:640px;margin:-320px 0 0 -320px;border-radius:50%;border:1px solid ' + c.ac + '55;border-top-color:transparent;border-right-color:' + c.ac + ';animation:g10r 24s linear infinite;opacity:.6}.g10-cir.b{width:820px;height:820px;margin:-410px 0 0 -410px;border-color:' + c.ac2 + '30;border-left-color:' + c.ac2 + '90;animation:g10rr 40s linear infinite}';
      M = '<div class="g10-m g10-cir"></div><div class="g10-m g10-cir b"></div>'; break;
    case 'orbit3':
      css += '.g10-o3{right:-60px;bottom:-60px;width:460px;height:460px}.g10-o3 i{position:absolute;inset:0;border:2px solid ' + c.ac + '55;border-radius:50%;animation:g10r 14s linear infinite}.g10-o3 i:nth-child(2){inset:60px;border-color:' + c.ac2 + '66;animation-duration:10s;animation-direction:reverse}.g10-o3 i:nth-child(3){inset:120px;border-color:#ffffff44;animation-duration:7s}.g10-o3 i:before{content:"";position:absolute;top:-6px;left:50%;width:12px;height:12px;border-radius:50%;background:' + c.ac + '}.g10-o3 i:nth-child(2):before{background:' + c.ac2 + '}.g10-o3 i:nth-child(3):before{background:#fff}';
      M = '<div class="g10-m g10-o3"><i></i><i></i><i></i></div>'; break;
    case 'beam':
      css += '.g10-beam{left:50%;top:-40%;width:1400px;height:1400px;margin-left:-700px;background:conic-gradient(from 0deg,transparent 0 40%,' + c.ac + '30 46%,' + c.ac2 + '25 50%,transparent 56%);animation:g10r 20s linear infinite;opacity:.9}';
      M = '<div class="g10-m g10-beam"></div>'; break;
    case 'glow':
      css += '.g10-glow{right:-200px;bottom:-260px;width:720px;height:720px;border-radius:50%;background:conic-gradient(from 90deg,transparent 0 30%,' + c.ac2 + ' 45%,' + c.ac + ' 52%,transparent 66%);filter:blur(28px);opacity:.75;animation:g10r 16s linear infinite}';
      M = '<div class="g10-m g10-glow"></div>'; break;
    case 'dotted':
      css += '.g10-dot{right:-100px;top:50%;width:560px;height:560px;margin-top:-280px;border-radius:50%;border:3px dotted ' + c.ac + '55;animation:g10r 50s linear infinite}.g10-dot.b{right:10px;width:340px;height:340px;margin-top:-170px;border-color:' + c.ac2 + '40;animation:g10rr 30s linear infinite}';
      M = '<div class="g10-m g10-dot"></div><div class="g10-m g10-dot b"></div>'; break;
    case 'dots3':
      var dc = c.mc;
      css += '.g10-d3{right:-40px;top:50%;width:420px;height:420px;margin-top:-210px;border:1px solid rgba(19,40,74,.14);border-radius:50%;animation:g10r 12s linear infinite}.g10-d3 i{position:absolute;width:26px;height:26px;border-radius:50%;box-shadow:0 0 24px currentColor}.g10-d3 i:nth-child(1){top:-13px;left:197px;background:' + dc[0] + ';color:' + dc[0] + '}.g10-d3 i:nth-child(2){bottom:40px;left:20px;background:' + dc[1] + ';color:' + dc[1] + '}.g10-d3 i:nth-child(3){bottom:40px;right:20px;background:' + dc[2] + ';color:' + dc[2] + '}';
      M = '<div class="g10-m g10-d3"><i></i><i></i><i></i></div>'; break;
  }
  var st = D.createElement('style'); st.id = 'g10-css'; st.textContent = css; D.head.appendChild(st);
  var wrap = D.createElement('div'); wrap.innerHTML = M;
  [].forEach.call(wrap.children, function (e) { e.setAttribute('aria-hidden', 'true'); });
  while (wrap.firstChild) hero.insertBefore(wrap.firstChild, hero.firstChild);
  if (c.scroll) { var sc = D.createElement('div'); sc.className = 'g10-scroll'; sc.setAttribute('aria-hidden', 'true'); sc.textContent = 'SCROLL'; hero.appendChild(sc);
    // 2026-12-20: 'SCROLL' 표시가 본문 글자(승계 이음 '성장' 등)와 겹치면 숨김
    setTimeout(function () { try { var a = sc.getBoundingClientRect(); [].some.call(hero.querySelectorAll('*'), function (o) { if (o === sc || sc.contains(o) || o.children.length || !o.textContent.trim()) return false; var b = o.getBoundingClientRect(); if (Math.min(a.right, b.right) - Math.max(a.left, b.left) > 0 && Math.min(a.bottom, b.bottom) - Math.max(a.top, b.top) > -6) { sc.style.display = 'none'; return true; } }); } catch (e) {} }, 1500); }
  if (c.side) { var sd = D.createElement('div'); sd.className = 'g10-side'; sd.setAttribute('aria-hidden', 'true'); sd.innerHTML = '<i></i><i></i><i></i><i></i>'; hero.appendChild(sd); }

  // 문구는 각 홈의 기존 문구 그대로: 제목(h1)·버튼·메뉴 이름을 바꾸지 않고 모양·움직임만 바꿈
  var h1 = hero.querySelector('h1'); if (!h1) return;
  var brand = (D.title.split(/\s[—|-]\s/)[0] || '').trim();
  var ey = D.createElement('div');
  if (c.eh) { ey.className = 'g10-e lt'; ey.innerHTML = '<mark></mark>'; ey.firstChild.textContent = brand; }
  else { ey.className = 'g10-e' + (c.tag ? ' tag' : ''); ey.textContent = brand; }
  if (brand && !hero.querySelector('.kick,.eyebrow,.badge')) h1.parentNode.insertBefore(ey, h1);
  h1.classList.add('g10-h');
  // 제목 줄(br 기준)을 감싸서 한 줄씩 흐릿하게 드러나는 롤링
  var parts = h1.innerHTML.split(/<br\s*\/?>/i);
  h1.innerHTML = parts.map(function (x, i) { return '<span class="g10-ln" style="--d:' + (i * 0.35) + 's">' + x + '</span>'; }).join('');
  css2 = '.g10-h .g10-ln{display:block;animation:g10in 1s cubic-bezier(.2,.7,.2,1) var(--d) both}.g10-h .g10-ln:last-child{color:' + c.ac + '}' +
    (c.kw ? '.g10-h .g10-ln:last-child{font-weight:900}' : '') +
    '.g10-h.again .g10-ln{animation:none}' +
    '@keyframes g10in{from{opacity:0;transform:translateY(30%);filter:blur(10px)}to{opacity:1;transform:none;filter:none}}' +
    '@media (prefers-reduced-motion:reduce){.g10-h .g10-ln{animation:none}}';
  var st2 = D.createElement('style'); st2.textContent = css2; D.head.appendChild(st2);
  if (!RM) setInterval(function () { if (D.hidden) return; h1.classList.add('again'); void h1.offsetWidth; h1.classList.remove('again'); }, 7000);
  // 기존 버튼 모양만 바꿈
  var btns = [].filter.call(hero.querySelectorAll('.w>:first-child a, .w>:first-child button'), function (b) { return /btn/.test(b.className) && !b.closest('form'); });
  btns.forEach(function (b, i) { b.classList.add(i ? 'g10-cta2' : 'g10-cta'); });
  var css3 = '.g10-cta2{border-radius:' + (c.t === 'clean' ? '999px' : '0') + '!important}' + (dark ? '.g10-cta2{background:transparent!important;color:' + c.fg + '!important;box-shadow:inset 0 0 0 1px ' + c.fg + '80!important}' : '');
  var st3 = D.createElement('style'); st3.textContent = css3; D.head.appendChild(st3);
  // 현대차형: 기존 메뉴 이름으로 좌우 화살표 넘기기(누르면 그 칸으로 이동)
  var navs = [].filter.call(D.querySelectorAll('header nav a[href^="#"], nav.gnb a[href^="#"]'), function (a) { var t = D.querySelector(a.getAttribute('href')); return t && a.textContent.trim(); });
  if (c.t === 'carousel' && navs.length > 1) {
    var car = D.createElement('div'); car.className = 'g10-car'; var ci = 0;
    car.innerHTML = '<button type="button" aria-label="이전">‹</button><a class="nm" href="#"></a><span class="dt"></span><button type="button" aria-label="다음">›</button>';
    var dt = car.querySelector('.dt'), nm = car.querySelector('.nm'); navs.forEach(function () { dt.appendChild(D.createElement('i')); });
    var paint = function () { [].forEach.call(dt.children, function (d, i) { d.className = i === ci ? 'on' : ''; }); nm.textContent = navs[ci].textContent.trim(); nm.href = navs[ci].getAttribute('href'); };
    var bs = car.querySelectorAll('button');
    bs[0].addEventListener('click', function () { ci = (ci - 1 + navs.length) % navs.length; paint(); });
    bs[1].addEventListener('click', function () { ci = (ci + 1) % navs.length; paint(); });
    if (!RM) setInterval(function () { if (!D.hidden) { ci = (ci + 1) % navs.length; paint(); } }, 3500);
    h1.parentNode.insertBefore(car, h1.nextSibling); paint();
  }
  // 롯데형: 기존 메뉴로 둥근 아이콘 3개
  if (c.icons && navs.length) {
    var ic = D.createElement('div'); ic.className = 'g10-ic'; var G = ['∞', '✓', '✉', '◎'];
    navs.slice(-3).forEach(function (a, i) { var x = D.createElement('a'); x.href = a.getAttribute('href'); x.innerHTML = '<b aria-hidden="true"></b><span></span>'; x.querySelector('b').textContent = G[i]; x.querySelector('span').textContent = a.textContent.trim(); ic.appendChild(x); });
    var lastBtn = btns[btns.length - 1]; var anc = lastBtn ? (lastBtn.parentNode === h1.parentNode ? lastBtn : lastBtn.parentNode) : h1;
    anc.parentNode.insertBefore(ic, anc.nextSibling);
  }
})();
