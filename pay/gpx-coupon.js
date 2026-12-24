/* 지팍스 구매 쿠폰 — 결제가 끝나면 서버가 추첨해 쿠폰을 줍니다(10번 중 1번 50%, 나머지 40%).
   다음에 '내려받는 다른 상품'을 살 때 1번 쓸 수 있고, 90일 동안 유효합니다. 쿠폰은 이 브라우저에 저장되고 그림 파일로 내려받을 수 있습니다.
   금액 검증·사용 처리는 결제 승인 서버가 합니다(이 파일은 보여 주기만 합니다). */
(function () {
  var KEY = 'gpx_coupons_v1';
  function list() { try { return JSON.parse(localStorage.getItem(KEY) || '[]'); } catch (e) { return []; } }
  function save(L) { try { localStorage.setItem(KEY, JSON.stringify(L.slice(0, 30))); } catch (e) {} }
  function today() { return new Date().toISOString().slice(0, 10); }
  function parse(code) {
    try {
      var body = String(code).trim().split('.')[0];
      var j = JSON.parse(decodeURIComponent(escape(atob(body.replace(/-/g, '+').replace(/_/g, '/')))));
      if ((j.r === 40 || j.r === 50) && j.p && j.e) return { code: String(code).trim(), rate: j.r, from: j.p, exp: j.e };
    } catch (e) {}
    return null;
  }
  function keep(c) { if (!c || !c.code) return; var L = list().filter(function (x) { return x.code !== c.code; }); L.unshift(c); save(L); }
  function ok(id) { var P = window.GIPAX_PAY; return !!(P && P.couponOk && P.couponOk.indexOf(id) >= 0); }
  function usable(productId) { if (!ok(productId)) return []; var t = today(); return list().filter(function (c) { return !c.used && c.exp >= t && c.from !== productId; }); }
  function markUsed(code) { var L = list(); L.forEach(function (c) { if (c.code === code) c.used = today(); }); save(L); }
  function price(p, rate) { return Math.round(p * (100 - rate) / 100 / 10) * 10; }
  function image(c, cb) {
    var w = 1080, h = 600, cv = document.createElement('canvas'); cv.width = w; cv.height = h; var x = cv.getContext('2d');
    var big = c.rate === 50;
    x.fillStyle = big ? '#B91C1C' : '#1E3A5F'; x.fillRect(0, 0, w, h);
    x.fillStyle = '#FFF8E7'; x.fillRect(40, 40, w - 80, h - 80);
    x.setLineDash([14, 10]); x.strokeStyle = big ? '#B91C1C' : '#1E3A5F'; x.lineWidth = 4; x.strokeRect(70, 70, w - 140, h - 140); x.setLineDash([]);
    x.fillStyle = big ? '#B91C1C' : '#1E3A5F'; x.font = '700 40px Pretendard, "Noto Sans KR", sans-serif'; x.fillText('지팍스 구매 쿠폰' + (big ? ' · 당첨' : ''), 110, 150);
    x.font = '800 170px Pretendard, "Noto Sans KR", sans-serif'; x.fillText(c.rate + '% 할인', 104, 330);
    x.fillStyle = '#0F172A'; x.font = '500 34px Pretendard, "Noto Sans KR", sans-serif';
    x.fillText('다음에 내려받는 상품을 살 때 1번 사용 · ' + c.exp + '까지', 110, 400);
    x.font = '500 24px monospace'; var code = c.code, y = 460; while (code.length) { x.fillText(code.slice(0, 64), 110, y); code = code.slice(64); y += 30; if (y > 520) break; }
    x.font = '500 22px Pretendard, sans-serif'; x.fillStyle = '#475569'; x.fillText('www.gipax.kr/pay · 문의 02-783-3114', 110, h - 50);
    cv.toBlob(function (b) { cb(b); }, 'image/png');
  }
  function download(c) {
    image(c, function (b) {
      var a = document.createElement('a'); a.href = URL.createObjectURL(b); a.download = '지팍스_쿠폰_' + c.rate + '퍼센트_' + c.exp + '.png';
      document.body.appendChild(a); a.click(); setTimeout(function () { URL.revokeObjectURL(a.href); a.remove(); }, 500);
    });
  }
  window.GPXCOUPON = { ok: ok, list: list, keep: keep, usable: usable, markUsed: markUsed, parse: parse, price: price, download: download };
})();
