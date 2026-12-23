/* 버그 퇴치 프로그램 즐겨찾기 버튼 — 지금 열린 화면을 그 자리에서 점검 */
(function () {
  var O = document.getElementById('gipbug-host'); if (O) { O.remove(); return; }
  function esc(s) { return String(s).replace(/[&<>"]/g, function (c) { return { '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;' }[c]; }); }
  function open() {
    var R = window.GIPBug.scan(document, true), h = document.createElement('div'); h.id = 'gipbug-host';
    h.style.cssText = 'position:fixed;right:12px;bottom:12px;z-index:2147483647;width:min(420px,calc(100vw - 24px))';
    var s = h.attachShadow ? h.attachShadow({ mode: 'open' }) : h, bad = R.length;
    s.innerHTML = '<style>.b{max-height:70vh;overflow:auto;background:#fff;color:#1b2430;border:2px solid #1b2430;border-radius:14px;font:15px/1.6 "Noto Sans KR","Malgun Gothic",sans-serif}.t{position:sticky;top:0;background:#1b2430;color:#fff;padding:12px 14px;display:flex;gap:8px;align-items:center}.t b{flex:1;font-size:16px}button{font:inherit;font-weight:700;min-height:40px;padding:0 12px;border:0;border-radius:8px;background:#ffd23f;color:#1b2430;cursor:pointer}details{padding:10px 14px;border-top:1px solid #dde3ea}summary{cursor:pointer;font-weight:700}p{margin:6px 0}li{word-break:break-all;font-size:13px}.o{padding:16px 14px}</style><div class="b" role="dialog" aria-label="버그 퇴치 프로그램 점검 결과"><div class="t"><b>' + (bad ? '문제 ' + bad + '가지를 찾았습니다' : '찾은 문제가 없습니다') + '</b><button id="d">점검표 저장</button><button id="x">닫기</button></div>' + (bad ? R.map(function (r) { return '<details><summary>[' + r.gn + '] ' + esc(r.n) + ' · ' + r.c + '곳</summary><p>' + esc(r.fix) + '</p><ul>' + r.w.map(function (w) { return '<li>' + esc(w) + '</li>'; }).join('') + '</ul></details>'; }).join('') : '<div class="o">자동으로 볼 수 있는 ' + (window.GIPBug.n + window.GIPBug.live) + '가지 항목에서는 문제가 없습니다. 결제·신청은 직접 눌러 확인하세요.</div>') + '</div>';
    document.body.appendChild(h);
    s.querySelector('#x').onclick = function () { h.remove(); };
    s.querySelector('#d').onclick = function () { var a = document.createElement('a'); a.href = URL.createObjectURL(new Blob(['\ufeff' + window.GIPBug.text(R, document.title + ' ' + location.href.split(/[?#]/)[0])], { type: 'text/plain' })); a.download = '버그퇴치프로그램_점검표.txt'; a.click(); };
  }
  if (window.GIPBug) return open();
  var s = document.createElement('script'); s.src = 'https://www.gipax.kr/bugcatch/core.js'; s.onload = open;
  s.onerror = function () { alert('이 사이트는 외부 점검 도구를 막아 두었습니다. 화면을 저장(Ctrl+S)한 파일을 www.gipax.kr/bugcatch 에 넣어 점검하세요.'); };
  document.head.appendChild(s);
})();
