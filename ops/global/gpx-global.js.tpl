/* 24개국 상품표. 만드는 곳: ops/global/build.py (손으로 고치지 않습니다). 홈, 장바구니, 승인 서버(worker/confirm.js)가 이 파일 하나를 같이 씁니다.
   코드: GC-01~GC-10 공통 상품 · G-JP-01 나라 상품(나라 두 글자와 차례). 표의 값은 세금 별도, price() 는 부가세 10%를 더한 낼 돈 */
(function(g){
  var D = __D__;
  var add = function(b){ return Math.round(b * 1.1); };
  // 국내 상품 값은 이미 부가세 포함
  function kr(x){ return { id: x[0], name: x[1], desc: x[2], price: x[3], base: 0, nation: '대한민국', url: x[4] }; }
  function item(id){
    for (var i = 0; i < D.kr.length; i++) if (D.kr[i][0] === id) return kr(D.kr[i]);
    var m = /^GC-(\d{2})$/.exec(id), x, k;
    if (m) { x = D.c[+m[1] - 1]; return x ? { id: id, name: x[0], desc: x[1], base: x[2], price: add(x[2]), nation: '24개국 공통', term: '1년' } : null; }
    m = /^G-([A-Z]{2})-(\d{2})$/.exec(id); if (!m) return null;
    k = m[1].toLowerCase();
    x = Object.prototype.hasOwnProperty.call(D.n, k) && D.n[k][1][+m[2] - 1];
    return x ? { id: id, name: x[0], desc: x[1], base: x[2], price: add(x[2]), nation: D.n[k][0], term: '' } : null;
  }
  var two = function(n){ return (n < 10 ? '0' : '') + n; };
  g.GPXGLOBAL = { item: item, price: function(id){ var x = item(id); return x ? x.price : undefined; },
    common: function(){ return D.c.map(function(x, i){ return item('GC-' + two(i + 1)); }); },
    nation: function(c){ return c === 'kr' ? D.kr.map(kr) : D.n[c][1].map(function(x, i){ return item('G-' + c.toUpperCase() + '-' + two(i + 1)); }); },
    nations: function(){ return [['kr', '대한민국']].concat(Object.keys(D.n).map(function(c){ return [c, D.n[c][0]]; })); } };
})(typeof window === 'undefined' ? globalThis : window);
