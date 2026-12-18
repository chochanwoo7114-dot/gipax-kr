/* 삶의 신호 · 도사 30인 소개 영상 (2026-12-15)
   - 도사 카드(#mGrid)마다 '▶ 소개 영상' 버튼 → 영상 창
   - 이번 주 도사(#rpWeek) 카드에 소리 없는 반복 영상
   파일: dosa/dNN.mp4 + dosa/dNN.jpg (NN = 도사 번호 01~30). 매주 작업이 새 영상으로 바꿔 넣을 수 있음. */
(function () {
  'use strict';
  var D = document;
  function nn(i) { return (i + 1 < 10 ? '0' : '') + (i + 1); }
  function src(i) { return 'dosa/d' + nn(i) + '.mp4'; }
  function poster(i) { return 'dosa/d' + nn(i) + '.jpg'; }
  function esc(x) { return String(x).replace(/[&<>"]/g, function (c) { return { '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;' }[c]; }); }
  /* 2026-12-19: 숏폼처럼 이어 보기 + 본 영상 표시(이 기기만, localStorage try/catch) */
  var SEEN = 'ls_dv_seen';
  function seen() { try { return JSON.parse(localStorage.getItem(SEEN) || '[]') || []; } catch (e) { return []; } }
  function markSeen(i) { try { var a = seen(); if (a.indexOf(i) < 0) { a.push(i); localStorage.setItem(SEEN, JSON.stringify(a.slice(-30))); } } catch (e) {} }
  function seenMark() {
    var a = seen();
    [].forEach.call(D.querySelectorAll('#mGrid .dv-btn'), function (b) {
      var on = a.indexOf(+b.getAttribute('data-dv')) >= 0, t = on ? '▶ 소개 영상 ✓ 봤어요' : '▶ 소개 영상';
      if (b.textContent !== t) b.textContent = t;
    });
  }
  function openVideo(i) {
    var M = window.LS_M || [], m = M[i] || ['도사'], sheet = D.getElementById('sheet'), modal = D.getElementById('modal');
    if (!sheet || !modal) return;
    sheet.innerHTML = '<h2 id="mTitle" style="font-size:22px;margin:0 0 8px">' + esc(m[0]) + ' · 소개 영상</h2>' +
      '<video src="' + src(i) + '" poster="' + poster(i) + '" controls autoplay playsinline style="width:100%;max-width:360px;display:block;margin:0 auto;border-radius:16px;background:#3d0b12"></video>' +
      '<p class="small" style="text-align:center">가상 캐릭터 · AI 생성 참고용 콘텐츠</p><div style="display:flex;gap:8px;justify-content:center;flex-wrap:wrap"><button class="btn" type="button" data-dv-ask="' + i + '">' + esc(m[0]) + '에게 고민 보기</button>' +
      (M.length > 1 ? '<button class="btn ghost" type="button" data-dv="' + ((i + 1) % M.length) + '">다음 도사 영상 ▶</button>' : '') + '<button class="btn ghost" type="button" data-close>닫기</button></div>';
    modal.classList.add('on'); markSeen(i); seenMark();
  }
  function addButtons() {
    [].forEach.call(D.querySelectorAll('#mGrid [data-mi]'), function (card) {
      if (card.querySelector('.dv-btn')) return;
      var b = D.createElement('button'); b.type = 'button'; b.className = 'dv-btn'; b.setAttribute('data-dv', card.getAttribute('data-mi'));
      b.textContent = '▶ 소개 영상'; card.appendChild(b);
    });
    seenMark();
  }
  function weekVideos() {
    var M = window.LS_M; if (!M) return;
    [].forEach.call(D.querySelectorAll('#rpWeek .rp-wk a'), function (a) {
      if (a.querySelector('video')) return;
      var name = (a.querySelector('b') || {}).textContent, i = -1;
      for (var k = 0; k < M.length; k++) if (M[k][0] === name) { i = k; break; }
      if (i < 0) return;
      var v = D.createElement('video'); v.src = src(i); v.poster = poster(i); v.muted = true; v.loop = true; v.autoplay = true; v.playsInline = true; v.setAttribute('playsinline', ''); v.setAttribute('aria-label', name + ' 소개 영상');
      v.className = 'dv-wk'; a.insertBefore(v, a.firstChild);
      try { var p = v.play(); if (p && p.catch) p.catch(function () {}); } catch (e) {}
    });
  }
  D.addEventListener('click', function (e) {
    var b = e.target.closest && e.target.closest('[data-dv]');
    if (b) { e.preventDefault(); e.stopPropagation(); openVideo(+b.getAttribute('data-dv')); return; }
    var q = e.target.closest && e.target.closest('[data-dv-ask]');
    if (q) { var i = q.getAttribute('data-dv-ask'), c = D.querySelector('#mGrid [data-mi="' + i + '"]'); D.getElementById('modal').classList.remove('on'); if (c) c.click(); }
  }, true);
  var css = D.createElement('style'); css.id = 'dv-css';
  css.textContent = '.dv-btn{display:block;width:100%;margin-top:8px;min-height:40px;border-radius:999px;border:1.5px solid #e9b949;background:#3d0b12;color:#ffe08a;font-weight:800;cursor:pointer}.dv-btn:hover{background:#7a1621}' +
    '.dv-wk{display:block;width:100%;aspect-ratio:9/16;max-height:320px;object-fit:cover;border-radius:12px;margin-bottom:8px;background:#3d0b12}';
  D.head.appendChild(css);
  function go() {
    addButtons(); weekVideos();
    try { new MutationObserver(function () { addButtons(); weekVideos(); }).observe(D.body, { childList: true, subtree: true }); } catch (e) {}
  }
  if (D.readyState === 'loading') D.addEventListener('DOMContentLoaded', go); else go();
})();
