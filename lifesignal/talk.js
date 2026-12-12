/* 삶의 신호 · 도사 30인 공통 기능 (2026-12-12)
   1) 도사 카드마다 '인사 듣기' — 캐릭터 말투에 맞춘 인사말을 그 도사 목소리 설정으로 읽고, 입이 말소리에 맞춰 움직임
   2) 개인 정보로 만든 리포트를 도사가 말로 설명(자막 동시 표시) + 글 리포트 인쇄
   기존 전역 M · avatar · speak · stopSpeak · esc · sheet 를 그대로 씀. 없으면 조용히 건너뜀. */
(function () {
  'use strict';
  var M; function ready(fn) { M = window.LS_M || (typeof window.M !== 'undefined' ? window.M : undefined); if (M && typeof avatar === 'function' && typeof speak === 'function') fn(); else setTimeout(function () { ready(fn); }, 300); }
  function ga(w){var c=String(w).charCodeAt(String(w).length-1)-44032;return (c>=0&&c<=11171&&c%28)?'이':'가';}
  var E = function (t) { return String(t == null ? '' : t).replace(/[&<>"]/g, function (c) { return { '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;' }[c]; }); };

  /* 말투별 여는 말·닫는 말 — 캐릭터 설정(M[i][5])을 보고 고름 */
  function tone(m) {
    var t = (m[5] || '') + ' ' + m[0];
    if (/할머니|할매|할미/.test(t)) return ['아이고, 우리 손주 왔구나.', '할미가 차근차근 풀어 줄 테니 걱정 말거라.'];
    if (/할아버지|노인|느긋/.test(t)) return ['허허, 어서 오시게.', '서두르지 말고 한 계절씩 같이 살펴보세.'];
    if (/선비|훈장|점잖/.test(t)) return ['반갑습니다. 먼저 인사 올립니다.', '여덟 글자 속 이치를 하나씩 짚어 드리겠습니다.'];
    if (/장군|시원/.test(t)) return ['반갑소!', '돌려 말하지 않고 시원하게 짚어 드리겠소.'];
    if (/단호|숫자/.test(t)) return ['반갑습니다.', '숫자와 흐름으로 분명하게 말씀드리겠습니다.'];
    if (/설레|부드럽/.test(t)) return ['어서 오세요, 반가워요.', '마음 편히 이야기 들려주세요. 인연의 실을 함께 읽어 볼게요.'];
    if (/공감|차분|느린|따뜻/.test(t)) return ['오느라 고생 많으셨어요.', '천천히, 마음부터 살피면서 함께 볼게요.'];
    if (/밝고|상냥/.test(t)) return ['안녕하세요! 반가워요.', '오늘 별들이 전하는 이야기를 밝게 풀어 드릴게요.'];
    if (/신비|직관/.test(t)) return ['어서 오세요. 카드가 기다리고 있었어요.', '마음속 질문 하나만 떠올려 주세요.'];
    if (/야무진|솔직/.test(t)) return ['반가워요!', '솔직하고 야무지게 말씀드릴게요.'];
    return ['안녕하세요, 반갑습니다.', '고민을 고르시면 정성껏 풀어 드리겠습니다.'];
  }
  function greeting(m) {
    var t = tone(m);
    return t[0] + ' 저는 ' + m[0] + '입니다. ' + m[1] + '을 전담하고 있습니다. ' + (m[4] || '') + ' ' + t[1] + ' 이 풀이는 AI가 만든 참고용입니다.';
  }

  function css() {
    if (document.getElementById('ls-talk-css')) return;
    var s = document.createElement('style'); s.id = 'ls-talk-css';
    s.textContent = '.ls-hear{display:inline-flex;align-items:center;gap:6px;margin-top:8px;min-height:40px;padding:6px 14px;border-radius:999px;border:1.5px solid currentColor;background:transparent;color:inherit;font:inherit;font-weight:700;cursor:pointer}.ls-hear[aria-pressed=true]{background:#8e1b24;color:#fff;border-color:#8e1b24}' +
      '.ls-talk{display:grid;grid-template-columns:120px 1fr;gap:14px;align-items:center;margin:12px 0;padding:14px;border-radius:16px;background:linear-gradient(135deg,#3d0b12,#5a1520);color:#fff}.ls-talk svg{width:120px;height:120px}.ls-talk .sub{min-height:3.2em;font-size:16px;line-height:1.6;margin:0 0 10px}.ls-talk .b{display:flex;flex-wrap:wrap;gap:8px}.ls-talk button{min-height:42px;padding:8px 14px;border-radius:999px;border:0;font:inherit;font-weight:700;cursor:pointer;background:#e9b949;color:#3d0b12}.ls-talk button.g{background:#fff2;color:#fff;border:1px solid #fff6}' +
      '.ls-talk .mouth{transition:transform .08s}.ls-talk.say .mouth{transform:scaleY(2.6);transform-box:fill-box;transform-origin:center}@media(max-width:520px){.ls-talk{grid-template-columns:84px 1fr}.ls-talk svg{width:84px;height:84px}}';
    document.head.appendChild(s);
  }

  /* 단어 경계마다 입을 열고 닫아 소리와 입 모양을 맞춤(브라우저 음성이 경계 신호를 줄 때) */
  function talk(text, box, m, sub) {
    var parts = text.split(/(?<=[.!?。])\s+|\n+/).map(function (x) { return x.replace(/^■\s*/, '').trim(); }).filter(Boolean);
    var i = 0, tok = {}; talk.cur = tok;
    try { speechSynthesis.cancel(); } catch (e) {}
    var old = /할매|할미|노인|도사|선생|대감|처사|선인|거사|산인/.test(m[0]), young = /동자|꽃님|루나|세라/.test(m[0]);
    function voice() { try { var v = speechSynthesis.getVoices().filter(function (x) { return /ko/i.test(x.lang); }); return v.length ? v[(M.indexOf(m) % v.length)] : null; } catch (e) { return null; } }
    function next() {
      if (talk.cur !== tok) return;
      if (i >= parts.length) { box.classList.remove('say', 'talking'); sub.textContent = '— 끝 —'; return; }
      var t = parts[i++]; sub.textContent = t; box.classList.add('talking');
      if (!('speechSynthesis' in window)) { setTimeout(next, Math.max(1500, 90 * t.length)); return; }
      var u = new SpeechSynthesisUtterance(t); u.lang = 'ko-KR'; var v = voice(); if (v) u.voice = v;
      u.pitch = old ? .8 : young ? 1.35 : 1; u.rate = old ? .92 : 1.02;
      u.onboundary = function () { box.classList.add('say'); clearTimeout(talk.t); talk.t = setTimeout(function () { box.classList.remove('say'); }, 120); };
      u.onend = next; u.onerror = function () { setTimeout(next, 50 * t.length); };
      speechSynthesis.speak(u);
    }
    next();
  }
  function stop(box) { talk.cur = null; try { speechSynthesis.cancel(); } catch (e) {} if (box) box.classList.remove('say', 'talking'); }

  function printReport(title, html) {
    var f = document.createElement('iframe'); f.setAttribute('aria-hidden', 'true'); f.style.cssText = 'position:fixed;width:0;height:0;border:0;right:0;bottom:0';
    document.body.appendChild(f);
    var d = f.contentWindow.document;
    d.open(); d.write('<!doctype html><html lang="ko"><head><meta charset="utf-8"><title>' + E(title) + '</title><style>@page{size:A4;margin:18mm}body{font-family:"Noto Sans KR","Malgun Gothic",sans-serif;color:#222;line-height:1.75;font-size:11.5pt}h1{font-family:"Gowun Batang",serif;font-size:20pt;color:#8e1b24;margin:0 0 6px}.meta{color:#666;font-size:9.5pt;margin-bottom:14px;border-bottom:2px solid #e9b949;padding-bottom:8px}pre{white-space:pre-wrap;font:inherit}footer{margin-top:18px;border-top:1px solid #ddd;padding-top:8px;font-size:9pt;color:#666}</style></head><body>' + html + '<footer>삶의 신호 LIFE SIGNAL · AI가 생성한 참고용 풀이입니다 · 운영 지팍스(GIPAX) · 고객센터 02-783-3114 · www.gipax.kr/lifesignal</footer></body></html>');
    d.close();
    setTimeout(function () { try { f.contentWindow.focus(); f.contentWindow.print(); } catch (e) { window.print(); } setTimeout(function () { f.remove(); }, 60000); }, 300);
  }

  ready(function () {
    css();
    /* 1) 도사 카드에 '인사 듣기' */
    function decorate() {
      document.querySelectorAll('#mGrid .md-card').forEach(function (card) {
        if (card.querySelector('.ls-hear')) return;
        var i = +card.dataset.mi, m = M[i]; if (!m) return;
        var b = document.createElement('button'); b.type = 'button'; b.className = 'ls-hear'; b.setAttribute('aria-pressed', 'false');
        b.setAttribute('aria-label', m[0] + ' 인사 듣기'); b.textContent = '🔊 인사 듣기';
        var sub = document.createElement('p'); sub.className = 'small ls-sub'; sub.style.cssText = 'margin:6px 0 0;min-height:1.4em'; sub.setAttribute('aria-live', 'polite');
        card.appendChild(b); card.appendChild(sub);
        b.addEventListener('click', function (e) {
          e.stopPropagation(); e.preventDefault();
          var on = b.getAttribute('aria-pressed') === 'true';
          document.querySelectorAll('.ls-hear[aria-pressed=true]').forEach(function (x) { x.setAttribute('aria-pressed', 'false'); x.textContent = '🔊 인사 듣기'; });
          if (on) { stop(card); sub.textContent = ''; return; }
          b.setAttribute('aria-pressed', 'true'); b.textContent = '⏹ 멈춤';
          talk(greeting(m), card, m, sub);
        });
        b.addEventListener('keydown', function (e) { e.stopPropagation(); });
      });
    }
    var grid = document.getElementById('mGrid');
    if (grid) { decorate(); new MutationObserver(decorate).observe(grid, { childList: true }); }

    /* 2) 리포트: 도사가 말로 설명 + 인쇄 */
    function enhance() {
      var rep = sheet.querySelector('.report');
      var st = window.LS_STATE && window.LS_STATE();
      if (!rep || rep.querySelector('.ls-talk') || !st) return;
      var m = M[st.i]; if (!m) return;
      var pre = rep.querySelector('pre'), h = rep.querySelector('h2');
      var body = pre ? pre.textContent : rep.textContent, title = h ? h.textContent : '삶의 신호 리포트';
      var box = document.createElement('div'); box.className = 'ls-talk';
      box.innerHTML = avatar(m, st.i, true).replace('<svg', '<svg width="120" height="120"') + '<div><p class="sub" aria-live="polite">▶ 눌러서 ' + E(m[0]) + '의 목소리로 리포트를 들어 보세요.</p><div class="b"><button type="button" data-a="play">🔊 ' + E(m[0]) + ga(m[0]) + ' 말로 설명</button><button type="button" class="g" data-a="stop">⏹ 멈춤</button><button type="button" class="g" data-a="print">🖨 리포트 인쇄·PDF 저장</button></div></div>';
      var anchor = rep.querySelector('.ap-ok') || h;
      if (anchor && anchor.parentNode === rep) rep.insertBefore(box, anchor.nextSibling); else rep.insertBefore(box, rep.firstChild);
      var sub = box.querySelector('.sub');
      box.addEventListener('click', function (e) {
        var a = e.target.closest('button'); if (!a) return;
        if (a.dataset.a === 'play') talk(body, box, m, sub);
        if (a.dataset.a === 'stop') { stop(box); sub.textContent = '멈췄습니다.'; }
        if (a.dataset.a === 'print') printReport(title, '<h1>' + E(title) + '</h1><div class="meta">' + E((rep.querySelector('.small') || {}).textContent || '') + '</div><pre>' + E(body) + '</pre>');
      });
    }
    if (typeof sheet !== 'undefined' && sheet) new MutationObserver(enhance).observe(sheet, { childList: true, subtree: true });
    /* 모달을 닫으면 말 멈춤 */
    document.addEventListener('click', function (e) { if (e.target.closest('[data-close]')) stop(); });
    try { speechSynthesis.getVoices(); speechSynthesis.onvoiceschanged = function () {}; } catch (e) {}
  });
})();
