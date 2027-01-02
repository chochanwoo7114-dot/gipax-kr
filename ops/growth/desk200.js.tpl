/* GIP 패밀리 소비자 안내 데스크 200곳 (가로 10 × 세로 20) — 2026-12-27 대표 지시.
   만드는 곳: gipax-kr/ops/growth/desk200.py (명단: gipax.kr/200). 공용 데스크(#gip-desk)가 있으면 배너 줄만 바꾸고, 없는 홈에는 데스크를 새로 놓는다. */
(function () {
  var D = document; if (window.__gipDesk200 || window.top !== window.self) return; window.__gipDesk200 = 1;
  var L = __L__, C = __C__, HAS = !!D.querySelector('script[src*="gip-shared.js"]');
  // 2026-12-21 대표 지시: 결제사 심사 기간에는 삶의 신호 바로가기를 숨긴다(gip-shared.js 의 HIDE_LS 와 함께 false 로). 그동안 그 칸은 문의 전화로 채운다
  var HIDE_LS = true; if (HIDE_LS && !/\/lifesignal(\/|$)/.test(location.pathname)) L = L.filter(function (x) { return x[1] !== '/lifesignal/'; }).concat([['문의 전화 02-783-3114', 'tel:027833114', 0, 0, 'CALL US\n02-783-3114', '상담 전화']]);
  function E(s) { return String(s).replace(/[&<>"]/g, function (c) { return '&#' + c.charCodeAt(0) + ';'; }); }
  function U(u) { return u.charAt(0) === '/' ? 'https://www.gipax.kr' + u : u; }
  function N(u) { try { u = decodeURIComponent(u); } catch (e) {} return u.replace(/^https?:\/\/(www\.)?/, '').replace(/#.*$/, '').replace(/index\.html$/, '').replace(/\.html$/, '').replace(/\/(\?|$)/, '$1'); }
  var here = N(location.href), bare = here.replace(/\?.*$/, '').replace(/\/$/, '');
  function css() {
    if (D.getElementById('gip-d2-css')) return; var s = D.createElement('style'); s.id = 'gip-d2-css';
    s.textContent = '#gip-desk .d2{list-style:none!important;margin:0!important;padding:0!important;display:grid!important;grid-template-columns:repeat(10,minmax(0,1fr))!important;gap:5px!important;max-width:none!important;width:100%!important;border:0!important;background:none!important}' +
      '#gip-desk .d2 li{list-style:none!important;margin:0!important;padding:0!important;border:0!important;min-width:0;display:block!important;background:none!important}#gip-desk .d2 li::before,#gip-desk .d2 li::after{content:none!important}' +
      '#gip-desk .d2 a{display:flex!important;flex-direction:column;align-items:center;justify-content:center;gap:5px;width:100%;height:100%;min-height:98px;margin:0!important;padding:7px 3px!important;border:0!important;border-radius:7px!important;background:var(--k)!important;color:#0B2140!important;font:800 12.5px/1.2 "Pretendard Variable",Pretendard,"Noto Sans KR","Noto Sans CJK KR",system-ui,sans-serif!important;letter-spacing:-.02em!important;text-align:center!important;text-decoration:none!important;word-break:normal;overflow-wrap:break-word;box-shadow:none!important}' +
      '#gip-desk .d2 a:hover{filter:brightness(.93)}#gip-desk .d2 a:focus-visible{outline:3px solid #0F2A6B!important;outline-offset:1px}#gip-desk .d2 a[aria-current]{box-shadow:0 0 0 3px #0F2A6B!important}' +
      '#gip-desk .d2 small{display:block!important;flex:none;width:100%;margin:0!important;padding:0!important;color:#0B2140!important;font:600 12px/1.25 "Pretendard Variable",Pretendard,"Noto Sans KR","Noto Sans CJK KR",system-ui,sans-serif!important;letter-spacing:-.045em!important;text-align:center!important;text-transform:none!important;opacity:1!important;word-break:keep-all}' +
      '#gip-desk .d2 i{flex:none;width:24px;height:24px;border-radius:6px;background:#fff no-repeat;background-size:360px 360px}#gip-desk .d2.im i{background-image:url(https://www.gipax.kr/200/marks.webp)}#gip-desk .d2 i.m2{background-size:360px 144px}#gip-desk .d2.im i.m2{background-image:url(https://www.gipax.kr/200/marks2.webp?v=__MV__)}#gip-desk .d2 span{flex:none;width:100%;min-width:0;text-align:center!important;color:#0B2140!important;font:inherit!important;letter-spacing:-.02em!important}#gip-desk .d2 a[href^="tel:"] span{white-space:pre}#gip-desk .d2.c4 a[href^="tel:"] span{letter-spacing:-.07em!important}' +
      '#gip-desk a.g24{display:flex!important;flex-wrap:wrap;align-items:center;gap:6px 14px;margin:0 0 10px!important;padding:12px 14px!important;background:#0A3B73!important;color:#fff!important;border:0!important;border-radius:7px!important;text-decoration:none!important;font:700 16px/1.3 "Pretendard Variable",Pretendard,"Noto Sans KR","Noto Sans CJK KR",system-ui,sans-serif!important}#gip-desk .g24 b{color:#fff!important;font-size:19px!important;font-weight:900!important}#gip-desk .g24 span{color:#fff!important}#gip-desk .g24 em{display:grid!important;grid-template-columns:repeat(24,minmax(0,1fr));gap:12px 14px;flex:1 1 100%;min-width:0;margin:4px 0 0!important;padding:0!important;font-style:normal!important}#gip-desk .g24 i{display:block!important;width:100%!important;aspect-ratio:4/3;margin:0!important;border-radius:2px!important;background:url(https://www.gipax.kr/global/flags.webp) calc(var(--i)*100%/23) 0/2400% 100% no-repeat!important}@media(max-width:900px){#gip-desk .g24 em{grid-template-columns:repeat(12,minmax(0,1fr))}}@media(max-width:640px){#gip-desk .g24 em{grid-template-columns:repeat(8,minmax(0,1fr));gap:12px 12px}}#gip-desk .g24:hover{filter:brightness(1.12)}#gip-desk .g24:focus-visible{outline:3px solid #F2B632!important;outline-offset:2px}' +
      '#gip-desk .d2x{display:block!important;margin:0 0 10px!important;padding:0!important;color:#0B2140!important;font:600 16px/1.4 "Pretendard Variable",Pretendard,"Noto Sans KR","Noto Sans CJK KR",system-ui,sans-serif!important;text-align:left!important}#gip-desk .d2x b{display:inline-block;margin:6px 14px 0 0!important;color:#0B2140!important;font-size:19px!important;font-weight:900!important}#gip-desk .d2x span{color:#334155!important}#gip-desk .d2x em{display:none!important;font-style:normal!important}@media(max-width:800px){#gip-desk .d2x em{display:inline!important}}#gip-desk .d2x iframe{display:block!important;width:100%!important;max-width:none!important;height:1226px!important;margin:8px 0 0!important;border:0!important;background:#fff}@media(max-width:800px){#gip-desk .d2x iframe{height:680px!important}}' +
      '#gip-desk .d2:not(.all) li.h{display:none!important}#gip-desk button.d2m{all:unset;box-sizing:border-box;display:flex;align-items:center;justify-content:center;gap:12px;width:100%;min-height:56px;margin:8px 0 4px;padding:10px 14px;border:2px solid #0F2A6B;border-radius:7px;background:#fff;color:#0F2A6B;font:800 18px/1.3 "Pretendard Variable",Pretendard,"Noto Sans KR","Noto Sans CJK KR",system-ui,sans-serif;text-align:center;cursor:pointer}#gip-desk button.d2m::after{content:"";flex:none;width:9px;height:9px;border:solid currentColor;border-width:0 3px 3px 0;transform:translateY(-3px) rotate(45deg)}#gip-desk button.d2m[aria-expanded=true]::after{transform:translateY(3px) rotate(-135deg)}#gip-desk button.d2m:hover{background:#0F2A6B;color:#fff}#gip-desk button.d2m:focus-visible{outline:3px solid #F2B632;outline-offset:2px}' +
      '#gip-desk .d2.n{gap:3px!important}#gip-desk .d2.n a{padding:7px 1px!important}#gip-desk .d2.c4{grid-template-columns:repeat(4,minmax(0,1fr))!important}' +
      '@media(max-width:560px){#gip-desk .d2{grid-template-columns:repeat(4,minmax(0,1fr))!important;gap:4px!important}#gip-desk .d2 a{justify-content:center;text-align:center!important;min-height:88px;padding:5px 2px!important;font-size:12px!important;letter-spacing:-.03em!important}}' +
      '#gip-desk.d2s{all:initial;display:block;box-sizing:border-box;max-width:1240px;width:100%;margin:48px auto 24px;padding:0 12px;font:400 16px/1.6 "Pretendard Variable",Pretendard,"Noto Sans KR","Noto Sans CJK KR",system-ui,sans-serif;color:#0F172A}#gip-desk.d2s *{box-sizing:border-box}' +
      '#gip-desk.d2s .in{display:block!important;width:auto!important;max-width:none!important;border:1px solid #CBD5E1;border-radius:16px;background:#fff;padding:20px clamp(10px,2vw,22px) 0;overflow:hidden}#gip-desk.d2s h2{margin:0;padding:0;border:0;background:none;color:#0F2A4A;font:900 clamp(21px,2.4vw,27px)/1.3 inherit;font-family:inherit;letter-spacing:-.02em;text-align:left}#gip-desk.d2s p{display:block!important;margin:4px 0 14px;padding:0;max-width:none;color:#334155;font-size:16px;text-align:left}' +
      '#gip-desk.d2s .mr{display:flex;flex-wrap:wrap;gap:10px;margin:16px 0}#gip-desk.d2s .mr a{flex:1 1 240px;display:flex;align-items:center;justify-content:center;min-height:52px;padding:8px 14px;border:2px solid #0F2A4A;border-radius:10px;background:#fff;color:#0F2A4A;font-size:17px;font-weight:800;text-decoration:none;text-align:center}#gip-desk.d2s .mr a+a{background:#0F2A4A;color:#fff}' +
      '#gip-desk.d2s .ct{display:grid;grid-template-columns:repeat(auto-fit,minmax(136px,1fr));gap:4px 10px;margin:0 calc(-1*clamp(10px,2vw,22px));padding:14px clamp(10px,2vw,22px) 16px;background:#0B2140;color:#E2E8F0;font-size:15px}#gip-desk.d2s .ct a{display:block;color:#fff;font-weight:800;text-decoration:none;min-height:30px;white-space:nowrap}#gip-desk.d2s .ct a[href^=mailto]{font-size:13.5px;letter-spacing:-.02em}#gip-desk.d2s .ct a:hover{text-decoration:underline}@media print{#gip-desk{display:none!important}}';
    (D.head || D.documentElement).appendChild(s);
  }
  // 휴대폰 네 칸에서는 글자를 12px 아래로 줄이지 않는다. 칸보다 긴 낱말만 뜻이 나뉘는 자리에서 두 줄로 나눈다
  var BR = { SUBCONTRACT: 3, NEWSENGINE: 4, STYLISTPAY: 7, STOCKDOJO: 5, KIDSMONEY: 4, INTELCORE: 5, MAILORDER: 4, LOGISTICS: 5, CHALLENGE: 4, SEVERANCE: 5, WITHDRAW: 4, GRANTDUE: 5, DOCVAULT: 3, PRECHECK: 3, LANDLORD: 4, NEWSROOM: 4, NEWCOMER: 3, MEDITOUR: 4 };
  // 2027-01-03 대표 지시: 30곳만 먼저 보이고 나머지는 펼쳐 본다. 섹터 대표 홈을 먼저 넣고 열두 분야에서 앞 순서대로 고루 채운다. 지금 보는 홈은 늘 보인다
  function first() {
    var P = {}, n = 0, add = function (i) { if (i >= 0 && !P[i] && n < 30) { P[i] = 1; n++; } }, at = function (f) { for (var i = 0; i < L.length; i++) if (f(L[i])) return i; return -1; };
    add(at(function (x) { var h = N(U(x[1])); return h.indexOf('?') > 0 ? h === here : h === bare && x[1].indexOf('#') < 0; }));
    ['/cashflow/', '/insa/', 'https://bizauto.co.kr/', 'https://bizauto.co.kr/#webmall', '/forms/', 'https://bojo24.co.kr/', 'https://policyfund.co.kr/', '/city/', '/baddon/'].forEach(function (u) { add(at(function (x) { return x[1] === u; })); });
    for (var k = 0; n < 30 && k < 60; k++) for (var c = 0; c < C.length; c++) { var j = 0; for (var i = 0; i < L.length; i++) if (L[i][2] === c && !/^tel:/.test(L[i][1]) && j++ === k) add(i); }
    return P;
  }
  function more(u) {
    var b = D.createElement('button'), m = '전체 홈페이지 배너 펼쳐보기 (' + L.length + '개)'; b.type = 'button'; b.className = 'd2m'; b.setAttribute('aria-expanded', 'false'); b.textContent = m;
    b.onclick = function () { if (u.gipAll) { u.gipAll(); u.gipAll = null; } var o = u.classList.toggle('all'); b.setAttribute('aria-expanded', o); b.textContent = o ? '30개만 보기' : m; if (!o) u.parentNode.scrollIntoView({ block: 'start' }); }; return b;
  }
  function grid() {
    var P = first();
    var u = D.createElement('ul'); u.className = 'd2'; u.setAttribute('role', 'list'); u.setAttribute('aria-label', 'GIP 패밀리 홈 __NN__곳');
    // 2026-12-30: 숨은 칸은 펼칠 때 만든다. 처음 여는 화면이 그만큼 가볍다
    function li(x, n) { var i = x[3] - 1, h = N(U(x[1])), on = h.indexOf('?') > 0 ? h === here : h === bare && x[1].indexOf('#') < 0; return '<li' + (P[n] ? '' : ' class="h"') + '><a href="' + E(U(x[1])) + '" title="' + E(x[0]) + '" aria-label="' + E(x[4].replace('\n', ' ') + ', ' + x[0] + ', ' + x[5]) + '" style="--k:' + C[x[2]] + '"' + (on ? ' aria-current="page"' : '') + '>' + (i < 0 ? '' : (i > 199 ? (i -= 200, '<i class="m2"') : '<i') + ' style="background-position:-' + i % 15 * 24 + 'px -' + Math.floor(i / 15) * 24 + 'px"></i>') + '<span class="notranslate" translate="no" lang="en">' + E(x[4].replace(/[A-Z]+/g, function (w) { var k = BR[w]; return k ? w.slice(0, k) + '\u00AD' + w.slice(k) : w; })) + '</span><small>' + E(x[5]) + '</small></a></li>'; }
    u.innerHTML = L.map(function (x, n) { return P[n] ? li(x, n) : ''; }).join('');
    u.gipAll = function () { u.innerHTML = L.map(li).join(''); fit(); };
    // 10칸을 지키고, 가장 긴 낱말이 칸에 들어가도록 이름마다 글자 크기를 정한다 (2026-12-27 대표 지시)
    var W = 0, cx = D.createElement('canvas').getContext('2d');
    function fit() {
      if (!W) return; var c = W < 640 ? 'c4' : W < 800 ? 'n' : '', k = c === 'c4' ? 4 : 10; u.classList.remove('c4', 'n'); if (c) u.classList.add(c);
      var S = [].slice.call(u.querySelectorAll('span')), q = (S.filter(function (e) { return e.offsetWidth; })[0] || S[0]).getBoundingClientRect().width - 1; cx.font = '800 100px ' + getComputedStyle(S[0]).fontFamily;
      var z = S.map(function (e) { var t = /^tel:/.test(e.parentNode.getAttribute('href')) ? e.textContent.split('\n') : e.textContent.replace(/\u00AD/g, '').split(/[\s-]+/); if (k === 4) return 12; return Math.min(13, Math.floor(q * 1000 / Math.max.apply(0, t.map(function (x) { return cx.measureText(x).width; }))) / 10); });
      S.forEach(function (e, i) { e.style.setProperty('font-size', z[i] + 'px', 'important'); });
    }
    if ('ResizeObserver' in window) new ResizeObserver(function (e) { var w = Math.round(e[0].contentRect.width); if (w !== W) { W = w; fit(); } }).observe(u);
    if (D.fonts && D.fonts.addEventListener) D.fonts.addEventListener('loadingdone', fit);
    if ('IntersectionObserver' in window) { var io = new IntersectionObserver(function (e) { if (e.some(function (x) { return x.isIntersecting; })) { io.disconnect(); u.classList.add('im'); } }, { rootMargin: '500px' }); setTimeout(function () { io.observe(u); }, 0); } else u.classList.add('im');
    return u;
  }
  // 2026-12-27 대표 지시: 모든 홈에서 24개국 홈으로 가는 국기 띠
  function g24() {
    if (/^gipax\.kr\/global/.test(bare)) return D.createDocumentFragment(); var a = D.createElement('a'); a.className = 'g24'; a.href = 'https://www.gipax.kr/global/'; a.setAttribute('aria-label', 'GIPAX 24, 24개국 말로 열리는 홈');
    a.innerHTML = '<b>GIPAX ORBIT 24</b><span>24개국 말로 열리는 홈</span><em aria-hidden="true">' + '000000000000000000000000'.split('').map(function (x, k) { return '<i style="--i:' + k + '"></i>'; }).join('') + '</em>'; return a;
  }
  // 2026-12-30 대표 지시: 24개국 칸 위에 200개 홈 십자 연동표를 놓는다. 같은 표가 이미 있는 화면에는 넣지 않는다 (만드는 곳 ops/growth/cross200.py)
  function cross() {
    if (/^gipax\.kr\/global/.test(bare) || D.getElementById('bd')) return D.createDocumentFragment();
    var m = L.filter(function (x) { return x[3] && x[3] < 201 && N(U(x[1])).replace(/\?.*$/, '') === bare; })[0], b = D.createElement('div'); b.className = 'd2x';
    b.innerHTML = '<b>200개 홈 십자 연동표</b><span>맞닿은 다섯 곳을 함께 쓰면 일이 이어집니다. 칸을 누르면 홈이 열립니다.<em> 옆으로 밀면 더 나옵니다.</em></span><iframe title="GIPAX ORBIT 200개 홈 십자 연동표" loading="lazy" src="https://www.gipax.kr/200/cross/?v=__XV__#i=' + (m ? m[3] : 0) + '"></iframe>'; return b;
  }
  // 2026-12-30 대표 지시: 도메인이 따로 있는 홈도 지팍스 오르빗 종합 지주(gipax.kr/holding/)로 이어진다. 명단은 gipax-kr/ops/holding/domains.txt
  function at300() { var m = L.filter(function (x) { var h = N(U(x[1])); return x[3] && (h.indexOf('?') > 0 ? h === here : h === bare && x[1].indexOf('#') < 0); })[0]; return m ? m[3] : 0; }
  function hold() {
    var o = D.createDocumentFragment(), t = D.createElement('a'); t.className = 'g24 gho'; t.href = 'https://www.gipax.kr/total/'; t.innerHTML = '<b>GIPAX ORBIT</b><span>24개국 바이어를 위한 대표 홈. 상품, 값, 소셜 현황을 한 곳에서 봅니다</span>'; o.appendChild(t); var k = D.createElement('a'); k.className = 'g24 gho'; k.href = 'https://www.gipax.kr/aimarketing/'; k.innerHTML = '<b>GIPAX AI MARKETING</b><span>AI에게 물었을 때 우리 회사가 나오는지 재고, 회사 자료를 갖춥니다</span>'; o.appendChild(k);
    // 2027-01-03 대표 지시: 홈 300곳을 대표 홈 열 곳으로 묶은 방사형 연동표 (만드는 곳 ops/radial)
    var r = D.createElement('a'), ri = at300(); r.className = 'g24 gho'; r.href = 'https://www.gipax.kr/300/' + (ri ? '#i=' + ri : ''); r.innerHTML = '<b>홈 300 방사형 연동표</b><span>대표 홈 열 곳에서 필요한 홈으로 이어집니다. 지금 보시는 홈의 자리를 노란색으로 보여 드립니다</span>'; if (!ri) r.lastChild.textContent = '대표 홈 열 곳에서 필요한 홈으로 이어집니다'; o.appendChild(r);
    if (/^gipax\.kr\/holding/.test(bare)) return o; var a = D.createElement('a'); a.className = 'g24 gho'; a.href = 'https://www.gipax.kr/holding/';
    a.innerHTML = '<b>지팍스 오르빗 종합 지주</b><span>gipax.kr 하나로 홈, 앱, 책을 모두 찾습니다</span>'; o.appendChild(a); return o;
  }
  function swap() {
    var d = D.getElementById('gip-desk'); if (!d) return false; if (d.querySelector('.d2')) return true; var g = d.querySelector('.gd-grid'); if (!g) return false;
    css(); var u = grid(); g.parentNode.replaceChild(u, g); u.parentNode.insertBefore(hold(), u); u.parentNode.insertBefore(cross(), u); u.parentNode.insertBefore(g24(), u); u.parentNode.insertBefore(more(u), u.nextSibling); var p = d.querySelector('.gd-tt p'); if (p) p.textContent = '홈 __NN__곳 어디에서든 같은 창구로 안내해 드립니다. 아래에서 필요한 홈을 바로 고르세요.'; return true;
  }
  // 2027-01-03 대표 지시: 지팍스 오르빗 대표 홈에는 이미 연동표와 안내가 있으므로 배너와 펼쳐보기만 연동표 밑에 놓는다
  var ORB = /^gipax\.kr\/total$/.test(bare) && D.getElementById('cross200');
  function orbit() {
    css(); var d = D.createElement('div'), b = D.createElement('div'), u = grid(); d.id = 'gip-desk'; d.className = 'd2s'; d.style.cssText = 'max-width:none;margin:57px 0 0;padding:0'; d.setAttribute('role', 'region'); d.setAttribute('aria-label', '전체 홈페이지 배너'); b.appendChild(u); b.appendChild(more(u));
    var f = D.createElement('iframe'); f.title = '홈 300 방사형 연동표'; f.src = '/300/?in=1'; f.loading = 'lazy'; f.style.cssText = 'display:block;width:100%;height:' + (innerWidth < 1100 ? 2900 : 2700) + 'px;margin:0 0 57px;border:0'; addEventListener('message', function (e) { if (e.source === f.contentWindow && e.origin === location.origin && e.data && e.data.gip300 > 300) f.style.height = Math.ceil(e.data.gip300) + 'px'; }); d.appendChild(f); d.appendChild(b); var w = D.createElement('div'); w.className = 'w'; w.appendChild(d); ORB.appendChild(w);
  }
  function own() {
    if (D.getElementById('gip-desk')) return; css(); var d = D.createElement('div'); d.id = 'gip-desk'; d.className = 'd2s'; d.setAttribute('role', 'region'); d.setAttribute('aria-labelledby', 'gip-desk-h');
    d.innerHTML = '<div class="in"><h2 id="gip-desk-h">GIP 패밀리 소비자 안내 데스크</h2><p>홈 __NN__곳 어디에서든 같은 창구로 안내해 드립니다. 아래에서 필요한 홈을 바로 고르세요.</p><div class="mr"><a href="https://www.thedailymoney.com/" target="_blank" rel="noopener">더 자세한 기사는 데일리머니에서 확인</a><a href="https://www.gipax.kr/">더 자세한 내용은 지팍스 오르빗으로 이동</a></div>' +
      '<div class="ct">' + [['대표전화', '02-783-3114'], ['대표전화', '02-783-5114'], ['상품개발실', '02-782-7114'], ['제휴와 협력 문의', '02-783-7373'], ['소비자 불만 신고', '02-783-2999'], ['해외 협력 문의', '02-783-3353']].map(function (c) { return '<div>' + c[0] + '<a href="tel:' + c[1].replace(/-/g, '') + '">' + c[1] + '</a></div>'; }).join('') + '<div>이메일<a href="mailto:news@dailypress.co.kr">news@dailypress.co.kr</a></div></div></div>';
    d.querySelector('.in').insertBefore(hold(), d.querySelector('.mr')); d.querySelector('.in').insertBefore(cross(), d.querySelector('.mr')); d.querySelector('.in').insertBefore(g24(), d.querySelector('.mr')); var u = grid(); d.querySelector('.in').insertBefore(u, d.querySelector('.mr')); d.querySelector('.in').insertBefore(more(u), d.querySelector('.mr'));
    var f = D.querySelector('body > footer') || [].slice.call(D.querySelectorAll('footer')).pop(); if (f && f.parentNode) f.parentNode.insertBefore(d, f); else D.body.appendChild(d);
  }
  // 2026-12-28 대표 지시: 국내 홈 첫 화면 위쪽에 앱 찾기 창, 상품 10가지, 담기 (gip-find.js)
  function find() {
    if (/^gipax\.kr\/global/.test(bare) || D.getElementById('gip-find-js')) return; var m = L.filter(function (x) { var h = N(U(x[1])); return x[3] && x[3] < 201 && (h.indexOf('?') > 0 ? h === here : h === bare); }); m = m.filter(function (x) { return '#' + (x[1].split('#')[1] || '') === (location.hash || '#'); })[0] || m[0];
    if (!m && bare !== 'gipax.kr') return; var s = D.createElement('script'); s.id = 'gip-find-js'; s.setAttribute('data-i', m ? m[3] : 0); s.src = 'https://baroapp.kr/shared/gip-find.js?v=__FV__'; D.head.appendChild(s);
  }
  // 2026-12-29 대표 지시: 상품 칸마다 상품 그림 (gip-art.js, 만드는 곳 ops/pimg)
  function art() { if (window.GIPART || D.getElementById('gip-art-js') || !D.querySelector('a[href*="/pay/"][href*="#"],[data-id],[data-add],[data-code],[data-buy],table')) return; var s = D.createElement('script'); s.id = 'gip-art-js'; s.src = 'https://baroapp.kr/shared/gip-art.js?v=__AV__'; D.head.appendChild(s); }
  // 2026-12-28 대표 지시: 슈퍼 앱에서 고른 나라 말이 다른 홈에서도 이어진다 (gip-tr.js)
  function tr() {
    if (HAS || window.GIPTR || D.getElementById('gip-tr-js') || !/^ko/.test(D.documentElement.lang || 'ko') || !(/(?:^|; )googtrans=\/ko\/(?!ko)/.test(D.cookie) || /[?&]gtl=/.test(location.search))) return;
    var s = D.createElement('script'); s.id = 'gip-tr-js'; s.src = 'https://baroapp.kr/shared/gip-tr.js?v=1'; D.head.appendChild(s);
  }
  if (ORB) { orbit(); return; }
  tr();
  find();
  art();
  function go() { if (!HAS) return own(); var n = 0; (function t() { if (!swap() && ++n < 40) setTimeout(t, 500); })(); }
  if (D.readyState === 'loading') D.addEventListener('DOMContentLoaded', go); else go();
})();
