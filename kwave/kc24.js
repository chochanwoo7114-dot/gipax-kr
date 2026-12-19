/* 한류지금 · K-컬처 24 영상관 위젯 — data/kc24.json 을 읽어 24개 분야 탭, 롱폼·쇼츠·틱톡, 관련 GIP 홈 버튼을 그린다.
   유튜브는 썸네일을 먼저 보여 주고 누를 때만 영상을 불러온다(페이지를 가볍게). */
(function () {
  var D = document, root = D.getElementById('kc24');
  if (!root) return;
  var CSS = '#kc24{font-family:"Pretendard Variable",Pretendard,"Noto Sans KR",system-ui,sans-serif}' +
    '#kc24 .kc-chips{display:flex;gap:8px;overflow-x:auto;padding:4px 0 14px;scrollbar-width:none}#kc24 .kc-chips::-webkit-scrollbar{display:none}' +
    '#kc24 .kc-chips button{flex:0 0 auto;min-height:44px;padding:0 16px;border-radius:999px;border:1px solid #d6dbe6;background:#fff;color:#0B1F3A;font:700 14.5px/1 inherit;cursor:pointer}' +
    '#kc24 .kc-chips button[aria-selected=true]{background:#0B1F3A;color:#fff;border-color:#0B1F3A}' +
    '#kc24 .kc-chips button:focus-visible,#kc24 a:focus-visible,#kc24 .kc-play:focus-visible{outline:3px solid #D4AF37;outline-offset:2px}' +
    '#kc24 .kc-grid{display:grid;grid-template-columns:2fr 1fr;gap:18px}@media(max-width:820px){#kc24 .kc-grid{grid-template-columns:1fr}}' +
    '#kc24 .kc-long,#kc24 .kc-side{background:#fff;border:1px solid #e5e7eb;border-radius:18px;padding:14px}' +
    '#kc24 .kc-play{position:relative;display:block;width:100%;aspect-ratio:16/9;border:0;border-radius:12px;overflow:hidden;background:#0B1F3A center/cover;cursor:pointer}' +
    '#kc24 .kc-play.v{aspect-ratio:9/16}#kc24 .kc-play::after{content:"▶";position:absolute;inset:0;margin:auto;width:64px;height:64px;border-radius:50%;background:rgba(0,0,0,.6);color:#fff;font-size:26px;line-height:64px;text-align:center}' +
    '#kc24 iframe{width:100%;aspect-ratio:16/9;border:0;border-radius:12px}#kc24 iframe.v{aspect-ratio:9/16}' +
    '#kc24 h3{margin:12px 0 6px;font-size:18px;color:#0B1F3A}#kc24 p{margin:0 0 10px;color:#4b5563;font-size:14.5px}' +
    '#kc24 .kc-shorts{display:grid;grid-template-columns:1fr 1fr;gap:10px}' +
    '#kc24 .kc-gip{display:flex;flex-wrap:wrap;gap:8px;margin-top:10px}#kc24 .kc-gip a{display:inline-flex;align-items:center;min-height:40px;padding:0 14px;border-radius:999px;background:#0B1F3A;color:#fff;text-decoration:none;font-weight:700;font-size:14px}' +
    '#kc24 .kc-tt{display:inline-flex;align-items:center;min-height:40px;padding:0 14px;border-radius:999px;background:#111;color:#fff;text-decoration:none;font-weight:700;font-size:14px;margin-top:8px}' +
    '#kc24 .kc-empty{padding:28px;text-align:center;color:#6b7280}';
  var st = D.createElement('style'); st.textContent = CSS; D.head.appendChild(st);
  function el(t, c, x) { var e = D.createElement(t); if (c) e.className = c; if (x) e.textContent = x; return e; }
  function play(id, vertical, title) {
    var b = el('button', 'kc-play' + (vertical ? ' v' : '')); b.type = 'button';
    b.style.backgroundImage = 'url(https://i.ytimg.com/vi/' + id + '/hqdefault.jpg)';
    b.setAttribute('aria-label', (title || '영상') + ' 재생');
    b.addEventListener('click', function () {
      var f = D.createElement('iframe'); if (vertical) f.className = 'v';
      f.src = 'https://www.youtube-nocookie.com/embed/' + id + '?autoplay=1&rel=0';
      f.allow = 'autoplay; encrypted-media; picture-in-picture'; f.allowFullscreen = true; f.title = title || '영상';
      b.replaceWith(f);
    });
    return b;
  }
  fetch((root.getAttribute('data-src') || 'data/kc24.json') + '?v=' + Date.now()).then(function (r) { return r.json(); }).then(function (data) {
    var cats = data.categories, chips = el('div', 'kc-chips'), body = el('div');
    chips.setAttribute('role', 'tablist'); chips.setAttribute('aria-label', 'K-컬처 24개 분야');
    function show(c) {
      [].forEach.call(chips.children, function (b) { b.setAttribute('aria-selected', b.dataset.id === c.id); });
      body.textContent = '';
      var items = (data.items[c.id] || []);
      if (!items.length) { var e0 = el('div', 'kc-empty', c.ko + ' 영상이 곧 올라옵니다. · Coming soon'), g0 = el('div', 'kc-gip'); g0.style.justifyContent = 'center'; (c.gip || []).forEach(function (x) { var a = el('a', '', x[0] + ' →'); a.href = x[1]; a.target = '_blank'; a.rel = 'noopener'; g0.appendChild(a); }); e0.appendChild(g0); body.appendChild(e0); return; }
      var it = items[0], g = el('div', 'kc-grid'), L = el('div', 'kc-long'), S = el('div', 'kc-side');
      if (it.youtube) L.appendChild(play(it.youtube, false, it.title));
      L.appendChild(el('h3', '', it.title)); if (it.summary) L.appendChild(el('p', '', it.summary));
      var gp = el('div', 'kc-gip');
      (it.gip || c.gip || []).forEach(function (x) { var a = el('a', '', x[0] + ' →'); a.href = x[1]; a.target = '_blank'; a.rel = 'noopener'; gp.appendChild(a); });
      L.appendChild(gp);
      S.appendChild(el('h3', '', '쇼츠 · Shorts'));
      var sh = el('div', 'kc-shorts');
      items.filter(function (x) { return x.short; }).slice(0, 2).forEach(function (x) { sh.appendChild(play(x.short, true, x.short_title || x.title)); });
      S.appendChild(sh);
      if (it.tiktok) { var t = el('a', 'kc-tt', 'TikTok에서 보기'); t.href = it.tiktok; t.target = '_blank'; t.rel = 'noopener'; S.appendChild(t); }
      g.appendChild(L); g.appendChild(S); body.appendChild(g);
    }
    cats.forEach(function (c, i) {
      var b = el('button', '', c.ko); b.type = 'button'; b.dataset.id = c.id; b.setAttribute('role', 'tab'); b.title = c.en;
      b.addEventListener('click', function () { show(c); }); chips.appendChild(b);
    });
    root.appendChild(chips); root.appendChild(body);
    var latest = cats.filter(function (c) { return (data.items[c.id] || []).length; })
      .sort(function (a, b) { return (data.items[b.id][0].date || '').localeCompare(data.items[a.id][0].date || ''); })[0];
    show(latest || cats[0]);
  }).catch(function () { root.appendChild(el('div', 'kc-empty', '영상 목록을 불러오지 못했습니다.')); });
})();
