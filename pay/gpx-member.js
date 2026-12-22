/* 지팍스 회원·무료 쿠폰 화면 도구. API 주소가 비어 있으면 회원 기능은 닫혀 있고 홈의 무료 상품은 지금처럼 열려 있습니다.
   홈에 넣는 법: <script src="/pay/gpx-member.js" data-home="cashflow" defer></script> */
(function () {
  var API = '';
  var T = [[10000, 1], [19900, 2], [29900, 3], [39900, 4], [49900, 5], [99000, 10], [199000, 20], [299000, 30], [399000, 40], [499000, 50], [999000, 100]];
  var KEY = 'gip_member_v1', OPEN = 'gip_free_open_v1', ORD = 'gip_orders_v1', me = null, asked = null, S = document.currentScript;
  function get(k) { try { return localStorage.getItem(k) || ''; } catch (e) { return ''; } }
  function put(k, v) { try { v ? localStorage.setItem(k, v) : localStorage.removeItem(k); } catch (e) {} }
  function arr(k) { try { return JSON.parse(get(k) || '[]'); } catch (e) { return []; } }
  function el(t, x, c) { var n = document.createElement(t); if (x != null) n.textContent = x; if (c) n.className = c; return n; }
  function call(path, b) {
    var h = { 'Content-Type': 'application/json' }; if (get(KEY)) h.Authorization = 'Bearer ' + get(KEY);
    return fetch(API + path, { method: 'POST', headers: h, body: JSON.stringify(b || {}) }).then(function (r) {
      return r.json().then(function (j) { if (!r.ok) { if (r.status === 401) { put(KEY, ''); me = null; asked = null; } var e = new Error(j.message || '잠시 뒤 다시 해 주세요.'); e.code = j.code; throw e; } if (j.items) me = j; return j; });
    }, function () { throw new Error('연결하지 못했습니다. 잠시 뒤 다시 해 주세요.'); });
  }
  function load() { if (!get(KEY)) return Promise.resolve(null); return asked || (asked = call('/me').catch(function (e) { asked = null; if (e.message && get(KEY)) throw e; return null; })); }
  function coupons(price) { var n = 0; T.forEach(function (t) { if (price >= t[0]) n = t[1]; }); return n; }
  function joinUrl() { return '/member/?back=' + encodeURIComponent(location.pathname + location.hash); }
  function btn(t, f, o) { var b = el('button', t, 'gm-b' + (o ? ' gm-o' : '')); b.type = 'button'; b.onclick = f; return b; }
  function style() { if (document.getElementById('gm-css')) return; var s = el('style'); s.id = 'gm-css'; s.textContent = '.gm{border:2px solid #1E3A5F;border-radius:10px;padding:16px;margin:14px 0;background:#fff;color:#0F172A;line-height:1.6}.gm-g{width:calc(100% - 32px);max-width:960px;margin:14px auto}.gm p{margin:0 0 8px}.gm-r{display:flex;flex-wrap:wrap;gap:8px}.gm-b{display:inline-flex;align-items:center;justify-content:center;min-height:46px;padding:8px 16px;border:2px solid #1E3A5F;border-radius:8px;background:#1E3A5F;color:#fff;font:inherit;font-weight:700;text-decoration:none;cursor:pointer}.gm-o{background:#fff;color:#1E3A5F}.gm-b:disabled{opacity:.6;cursor:default}'; document.head.append(s); }
  // 서식 1종 받기 상자. o = {scope:'library'|'forms'|'', item:'F041', done:function(서식){}}
  function panel(box, o) {
    style(); var d = el('div', null, 'gm'), p = el('p'), r = el('div', null, 'gm-r'); d.setAttribute('role', 'status'); d.append(p, r); box.replaceChildren(d);
    function busy(f) { return function () { [].forEach.call(r.children, function (b) { b.disabled = true; }); f().catch(function (e) { return draw(e.message); }); }; }
    function open() { return call('/form', { item: o.item }).then(function (f) { box.replaceChildren(); o.done(f); }); }
    function draw(msg) {
      r.replaceChildren();
      if (!API) { p.textContent = '회원이 받는 무료 서식입니다. 회원 가입은 결제와 함께 열립니다.'; var a = el('a', '무료 쿠폰 안내', 'gm-b gm-o'); a.href = '/member/'; r.append(a); return; }
      if (!get(KEY)) { p.textContent = '회원 가입하면 홈마다 무료 상품 1개를 받습니다.'; var j = el('a', '회원 가입하고 받기', 'gm-b'); j.href = joinUrl(); r.append(j); return; }
      p.textContent = '회원 정보를 확인하고 있습니다.';
      load().then(function () {
        if (!me) return draw();
        if (me.items.indexOf(o.item) >= 0) { p.textContent = '이미 받은 서식입니다.'; return open(); }
        var used = !o.scope || me.free.some(function (f) { return f.scope === o.scope; });
        p.textContent = msg || (!used ? '이 홈의 무료 상품 1개로 받을 수 있습니다.' + (me.left ? ' 쿠폰은 ' + me.left + '장 있습니다.' : '') : me.left ? '쿠폰 1장으로 받습니다. 지금 ' + me.left + '장 있습니다.' : '이 홈의 무료 상품 1개를 이미 받으셨습니다. 1만 원 이상 상품을 사면 무료 쿠폰을 드립니다.');
        if (!used) r.append(btn('무료로 받기', busy(function () { return call('/free', { scope: o.scope, item: o.item }).then(open); })));
        if (me.left) r.append(btn('쿠폰 1장 쓰고 받기', busy(function () { return call('/coupon', { item: o.item }).then(open); }), !used));
        if (used && !me.left) { var a = el('a', '쿠폰 주는 상품 보기', 'gm-b'); a.href = '/forms/#f10'; r.append(a); }
      }).catch(function (e) { p.textContent = e.message; r.replaceChildren(btn('다시 하기', function () { draw(); })); });
    }
    draw();
  }
  // 홈의 무료 도구: 회원이 '무료로 쓰기'를 누르면 열림
  function gate(home) {
    var t = document.querySelector('#tool,#free,#calc,#diag,#check,#sym,#try'); if (!t || arr(OPEN).indexOf(home) >= 0) return; style();
    var box = el('div', null, 'gm gm-g'), p = el('p', '이 홈의 무료 상품입니다. 회원 가입하면 바로 쓸 수 있습니다.'), r = el('div', null, 'gm-r'), was = [].filter.call(t.children, function (c) { return !c.hidden && !/^H[1-6]$/.test(c.tagName); });
    was.forEach(function (c) { c.hidden = true; c.style.setProperty('display', 'none', 'important'); }); box.append(p, r); t.append(box);
    function show() { var L = arr(OPEN); if (L.indexOf(home) < 0) L.push(home); put(OPEN, JSON.stringify(L)); box.remove(); was.forEach(function (c) { c.hidden = false; c.style.removeProperty('display'); }); }
    function draw() {
      r.replaceChildren(); if (!get(KEY)) { var a = el('a', '회원 가입하고 무료로 쓰기', 'gm-b'); a.href = joinUrl(); r.append(a); return; }
      load().then(function (m) { if (!me) return draw(); if (me.free.some(function (f) { return f.scope === home; })) return show(); r.replaceChildren(btn('무료로 쓰기', function () { call('/free', { scope: home }).then(show, function (e) { p.textContent = e.message; draw(); }); })); }, function (e) { p.textContent = e.message; r.replaceChildren(btn('다시 하기', draw)); });
    }
    draw();
  }
  window.GIPM = { on: !!API, api: API, tiers: T, coupons: coupons, call: call, load: load, panel: panel, gate: gate, token: function () { return get(KEY); }, setToken: function (t) { put(KEY, t); asked = null; me = null; if (!t) put(OPEN, ''); },
    orders: function () { return arr(ORD); }, keepOrder: function (o) { put(ORD, JSON.stringify([o].concat(arr(ORD).filter(function (x) { return x.orderId !== o.orderId; })).slice(0, 30))); }, dropOrder: function (id) { put(ORD, JSON.stringify(arr(ORD).filter(function (x) { return x.orderId !== id; }))); } };
  var home = S && S.getAttribute('data-home'); if (API && home) { if (document.readyState === 'loading') document.addEventListener('DOMContentLoaded', function () { gate(home); }); else gate(home); }
})();
