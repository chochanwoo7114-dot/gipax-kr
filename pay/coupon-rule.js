/* 쿠폰 규칙 한 곳(2026-12-29). 결제 화면과 승인 서버(worker/confirm.js)가 같은 파일로 계산합니다. 값을 바꿀 때는 여기만 고칩니다.
   up    낸 값 빼주기: 1만 원 안팎 맞춤 상품을 사면, 낸 값을 30일 안에 30,000원 이상 다른 상품에서 빼 줌(그 상품 값의 30%까지)
   first 첫 구매: 회원이 처음 사는 10,000원 이상 상품에서 3,000원. 가입하고 14일 안에 한 번
   org   단체: 단체마다 코드 하나, 10%. 내려받는 파일과 자동으로 쓰는 이용권, 온라인 강의만
   한 주문에 쿠폰은 하나. 장바구니에는 쓰지 못함. 40%·50% 쿠폰은 confirm.js 와 gpx-coupon.js 에 있음 */
(function (g) {
  'use strict';
  var UP = { days: 30, min: 30000, cap: 30 }, FIRST = { won: 3000, min: 10000, days: 14 }, ORG = { rate: 10 };
  // 쿠폰을 쓰지도 주지도 않는 상품: 응원 결제, 충전권, 법률·세무·투자 정보, 이미 묶어 값을 낮춘 이용권
  var NONE = /^(BAL-|BALLOON-|MTG-|CDR-|LAW-TENK|TAX-|BADDON-|BAD-CASH|BAD-CREDIT|BAD-CLASS|BUNDLE-|ALL-|QL-|QLENS-)/;
  var ORG_OK = /^(TEUM-S\d+-[MY]|SUB-DUTY-[MY]1|SUB-BOOK-S[12]|PASS-FAMILY-M1|CASH-WEEKLY|DIG-MONTH|LL-MONTH|BJ-MANAGE|GOV-MONTH|RK-MONTH|CTR-GUARD|INSA-CLASS|JODAL-(CLASS|PRO|SUB)|SAFE-PRO|SAFE-PRO-SUB|AA-MONTH|AA-YEAR|TS-MONTH)$/;
  // file: 내려받는 상품(40%·50% 쿠폰도 쓰는 상품)이면 true
  function kind(id, price, file) { return NONE.test(id) || !(price > 0) ? 'none' : price <= 5000 ? 'low' : file ? 'file' : price <= 11000 ? 'lift' : 'work'; }
  function ten(n) { return Math.floor(n / 10) * 10; }
  // 얼마를 빼 주는지(원). 쓸 수 없으면 0. c = { k, w(낸 값), p(산 상품) }
  function off(c, id, price, file) {
    var k = kind(id, price, file); if (!c || k === 'none' || k === 'low') return 0;
    if (c.k === 'up') return id !== c.p && price >= UP.min && c.w > 0 ? ten(Math.min(c.w, price * UP.cap / 100)) : 0;
    if (c.k === 'first') return k !== 'work' && price >= FIRST.min ? FIRST.won : 0;
    if (c.k === 'org') return k === 'file' || ORG_OK.test(id) ? ten(price * (c.r || ORG.rate) / 100) : 0;
    return 0;
  }
  g.CPRULE = { UP: UP, FIRST: FIRST, ORG: ORG, kind: kind, off: off, gives: function (id, price, file) { return kind(id, price, file) === 'lift'; } };
})(typeof window !== 'undefined' ? window : globalThis);
