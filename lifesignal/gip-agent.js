/* GIP 맡김 비서 v1 (2026-12-10) — 피클(Pickle) AI 비서 강점 10가지를 GIP 홈페이지 공통으로 적용
   1 한 줄로 일 맡기기  2 제안 카드  3 나를 기억  4 들고 다니는 기억 코드  5 사람 승인 단계
   6 작업 기록·상태  7 하루 무료 한도·새벽 4시 초기화  8 친구 초대 티켓  9 패밀리 사이트끼리 연결  10 전화·상담 요청 */
(function () {
  'use strict';
  if (window.__gipAgent) return; window.__gipAgent = 1;
  function boot() {
    var A = 'https://claude.ai/artifact/';
    var S = [
      ['삶의 신호', 'VkHuq26A8qzm6vszshmUes', '사주 운세 타로 궁합 작명 별자리 띠 일진', '사주·운세·타로를 AI가 풀이'],
      ['보조24', 'LYTxFzc8EP2DuZLCEMLBLz', '지원금 보조금 정부 혜택 연금 바우처 청년 출산', '내가 받을 정부 지원금 3분 조회'],
      ['GIP TERMINAL', '5tKKqt4D4DgjX7DELSz2SQ', '정책자금 중소기업 산업 공고 자금 대출', '중소기업 정책·산업 정보 화면'],
      ['K-메디투어', 'P1F8fpRrRJoZsqDiZQTz6q', '병원 외국인 환자 피부과 의료관광 통역', '병원용 다국어 상담'],
      ['GIP-AITX', 'TgWnBLQfi6399LEz85yqrE', 'AI 전환 도입 중소기업 업무 자동화 프로그램', '업종별 AI 전환 프로그램'],
      ['AGENT BUILD', '4gxmxYVyvyHAtTpMHmd9ey', '에이전트 챗봇 구축 업종', '업종별 AI 에이전트 구축'],
      ['AGENT OPS', '7V3zP4fBj2JuZNYR2fQw5X', '에이전트 운영 승인 관리', 'AI 에이전트 운영·사람 승인'],
      ['NICHE LAB', '4RmyBQww7FPG7nJfAm8AfC', '컨설팅 업종 교육 도입', '한 업종 전문 AI 도입 컨설팅'],
      ['MICRO SAAS', 'QBigPzUV3pnPXKqtxHgEfF', '구독 도구 saas 개발 서비스', 'AI 구독 도구 기획·개발'],
      ['VIBE BUILD', 'DBAPS7nrXiUKLhEPkgBxxU', '코딩 앱 게임 만들기 바이브', '코딩 몰라도 AI로 앱·게임'],
      ['GIP 앱 백화점', 'QAe6fUn5y3E5a4KKMqatAc', '앱 계산기 도구 무료 웹앱', '검증된 웹 앱 모음'],
      ['MONTHLY CREW', 'JNM8QfZoCQX53LFcncN7Nz', '디자인 영상 카피 외주 정액', '월 정액 디자인·영상·카피'],
      ['CONTENT FACTORY', 'CL5hYTNGzbsk1db6M9SYhE', '콘텐츠 블로그 sns 마케팅 대행', 'AI 콘텐츠 에이전시'],
      ['D2C LAB', 'CT6nhTj9169WdYqw4rUdns', '쇼핑몰 브랜드 온라인 판매 스토어', 'AI로 운영하는 온라인 브랜드'],
      ['LENS AI', 'EL8ejigBdkkhW5iPkJ7Wzi', '사진 프로필 제품 촬영 이미지', 'AI 프로필·제품 사진'],
      ['CREATOR SCHOOL', 'ESvd5eiE5ubgEsBmT2QZ4o', '유튜브 크리에이터 강의 강사 지식', '지식 크리에이터 과정'],
      ['GIP Media & IR', '7AdFCWWw9uUgFDaF1eFsCa', '보도자료 홍보 언론 pr ir 투자자', '언론 PR·IR 스토리'],
      ['GIP PROVEN', 'UZfLCfJY3mh8LhVmEWCAHE', '사업 아이템 모델 창업 벤치마크', '돈이 증명된 사업 모델'],
      ['GIP PRESS', '71BPjFTrVinr3bZTsbW7a1', '출판 저자 책 쓰기 전자책 출간', '1인 저자 전자책 출판'],
      ['GIP 전자책 공장', '9JeesKZ16LcvBtmq4vxyJ2', '전자책 원고 자동 집필 목차', 'AI 전자책 자동 제작'],
      ['GIP BOOKS', 'UmzJpryB5S179gB1U1x5y8', '책 조찬우 예약 신간 도서', '조찬우 1,000권 서재'],
      ['마이이북스토어', 'Biugd9fxJLiFse27uyTizg', '전자책 구매 이북 서점', '전자책 스토어'],
      ['주식도장', '5VdphMjdrozJ2BhKpiUhZm', '주식 모의투자 매매 연습 가상', '가상 자금 주식 연습'],
      ['StockRadar', 'DCtFWyqe3bGytjfkjqtAfF', '상한가 급등 종목 canslim', '상한가 복기 레이더'],
      ['Q-Lens', 'SyqczcMPmX463t22anigJk', '증권 분석 정량 수급 외국인 기관', '숫자로 읽는 시장'],
      ['MegaSector 30', 'Er8LbwBx1rW4Tz8nk9esYH', '산업 섹터 리서치 업종 전망', '미래 30대 산업 리서치'],
      ['GIP MORNING', 'XPcsYBEE1k5CN9v6K7gtLn', '아침 브리핑 경제 뉴스', '매일 아침 5분 경제'],
      ['오분경제', 'MBsGwQi1Wxpe6p3Yg4QQW8', '경제 공부 습관 5분 기초', '매일 5분 경제 습관'],
      ['직설 PLUS', '2RxEoZTffwt3Xv5oRQw91p', '칼럼 구독 조찬우 직설', '「조찬우의 직설」 구독'],
      ['GIP ALL-ACCESS', 'Cqc4brbmRMkj97FH5u68vx', '통합 구독 패스 전체', '칼럼·브리핑·책·교육 한 번에'],
      ['CLUB 1997', 'FH9Lpsr98sFz2y9WAqQEE6', '멤버십 독자 30주년 회원', '창간 30주년 독자 멤버십'],
      ['FINGAME', 'XH4vV2QZuALR3wDYRag287', '게임 어린이 금융 교육 용돈', '게임으로 배우는 금융'],
      ['GIP 지주', 'TSKRkhbGAuaSmudGQLdWWs', 'gip 회사 소개 지주 전체 패밀리', '패밀리 사이트 관문']
    ].map(function (r) { return { n: r[0], u: A + r[1], k: r[2], d: r[3] }; });

    var KEY = 'gipAgent_v1', mem = {};
    function load() { try { return JSON.parse(localStorage.getItem(KEY)) || {}; } catch (_) { return mem; } }
    function save(o) { mem = o; try { localStorage.setItem(KEY, JSON.stringify(o)); } catch (_) {} }
    function esc(s) { return String(s == null ? '' : s).replace(/[&<>"']/g, function (c) { return { '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;', "'": '&#39;' }[c]; }); }
    var st = load(); st.me = st.me || {}; st.log = st.log || []; st.tk = st.tk == null ? 1 : st.tk;
    var LIMIT = 10;
    function dayKey() { var d = new Date(Date.now() - 4 * 3600e3); return d.getFullYear() + '-' + (d.getMonth() + 1) + '-' + d.getDate(); } // 새벽 4시 초기화
    if (st.day !== dayKey()) { st.day = dayKey(); st.used = 0; }
    if (!st.code) st.code = 'GIP' + Math.random().toString(36).slice(2, 7).toUpperCase();
    save(st);

    var title = (document.title || '') + ' ' + ((document.querySelector('meta[name=description]') || {}).content || '');
    var here = S.filter(function (s) { return title.indexOf(s.n.split(' ')[0]) >= 0; })[0];

    function match(q) {
      var w = q.toLowerCase().split(/[\s,.?!]+/).filter(function (x) { return x.length > 1; });
      return S.map(function (s) {
        var sc = 0; w.forEach(function (x) { s.k.split(' ').forEach(function (k) { if (k.indexOf(x) >= 0 || x.indexOf(k) >= 0) sc++; }); if (s.n.toLowerCase().indexOf(x) >= 0) sc += 2; });
        return { s: s, sc: sc };
      }).filter(function (x) { return x.sc > 0; }).sort(function (a, b) { return b.sc - a.sc; }).slice(0, 3).map(function (x) { return x.s; });
    }
    var RISK = /결제|구매|예약|신청|제출|송금|이체|가입|해지|탈퇴|전화|계약|주문/;

    /* ---------- 화면 ---------- */
    var css = document.createElement('style');
    css.textContent =
      '.gpa,.gpa *{box-sizing:border-box;font-family:inherit}' +
      '.gpa-fab{position:fixed;left:14px;bottom:14px;z-index:2147482000;display:flex;align-items:center;gap:8px;min-height:48px;padding:6px 16px 6px 6px;border:0;border-radius:999px;background:#0F5132;color:#fff;font:800 15px/1 inherit;box-shadow:0 8px 24px rgba(0,0,0,.25);cursor:pointer}' +
      '.gpa-fab i{display:grid;place-items:center;width:36px;height:36px;border-radius:50%;background:#B7E4A8;color:#0F5132;font:900 13px/1 inherit;font-style:normal}' +
      '.gpa-pn{position:fixed;left:14px;bottom:72px;z-index:2147482001;width:min(400px,calc(100vw - 28px));max-height:min(640px,calc(100vh - 96px));display:none;flex-direction:column;background:#fff;color:#14211A;border-radius:18px;box-shadow:0 18px 48px rgba(0,0,0,.3);overflow:hidden;font-size:14.5px;line-height:1.5;text-align:left}' +
      '.gpa-pn.on{display:flex}' +
      '.gpa-hd{background:#0F5132;color:#fff;padding:12px 14px;display:flex;align-items:center;gap:8px}.gpa-hd b{font-size:16px;flex:1}.gpa-hd small{opacity:.85;font-size:12px}' +
      '.gpa-x{border:0;background:rgba(255,255,255,.15);color:#fff;width:34px;height:34px;border-radius:50%;cursor:pointer;font-size:16px}' +
      '.gpa-tb{display:flex;gap:4px;padding:8px 10px 0;background:#F1F7EE;overflow-x:auto}' +
      '.gpa-tb button{flex:none;border:0;background:none;padding:8px 10px;border-radius:10px 10px 0 0;font:700 13px/1 inherit;color:#3D5A47;cursor:pointer}.gpa-tb button[aria-selected=true]{background:#fff;color:#0F5132}' +
      '.gpa-bd{flex:1;overflow-y:auto;padding:12px 14px}' +
      '.gpa-card{border:1px solid #DCE9D8;border-radius:12px;padding:10px 12px;margin:0 0 8px;background:#FBFDF9}' +
      '.gpa-card b{display:block}.gpa-card a{color:#0F5132;font-weight:800}' +
      '.gpa-sg{display:grid;grid-template-columns:1fr 1fr;gap:6px;margin:0 0 10px}.gpa-sg button{text-align:left;border:1px solid #DCE9D8;background:#fff;border-radius:12px;padding:8px 10px;font:600 13px/1.35 inherit;color:#14211A;cursor:pointer;min-height:44px}' +
      '.gpa-in{display:flex;gap:6px;padding:10px;border-top:1px solid #E3EEE0}.gpa-in input{flex:1;min-height:44px;border:1px solid #C9DCC4;border-radius:12px;padding:8px 10px;font:16px inherit;min-width:0}' +
      '.gpa-btn{min-height:44px;border:0;border-radius:12px;padding:8px 14px;background:#0F5132;color:#fff;font:800 14px inherit;cursor:pointer}.gpa-btn.l{background:#E6F2E1;color:#0F5132}' +
      '.gpa-me{max-width:85%;margin:0 0 8px auto;background:#0F5132;color:#fff;padding:8px 12px;border-radius:14px 14px 4px 14px}' +
      '.gpa-ok{display:inline-block;font-size:11.5px;font-weight:800;padding:2px 8px;border-radius:999px;background:#FFF3CD;color:#7A4B00;margin:4px 0}' +
      '.gpa-lim{font-size:12px;color:#5B7363;padding:0 14px 6px}' +
      '.gpa-f label{display:block;font-size:13px;font-weight:700;margin:8px 0 2px}.gpa-f input,.gpa-f textarea{width:100%;min-height:42px;border:1px solid #C9DCC4;border-radius:10px;padding:8px;font:16px inherit}' +
      '@media (max-width:600px){.gpa-fab{bottom:10px;left:10px;padding-right:12px}.gpa-fab span{display:none}.gpa-pn{left:8px;bottom:66px;width:calc(100vw - 16px)}}' +
      '@media print{.gpa{display:none!important}}';
    document.head.appendChild(css);

    var root = document.createElement('div'); root.className = 'gpa';
    root.innerHTML = '<button class="gpa-fab" type="button" aria-expanded="false" aria-controls="gpaPn"><i>맡김</i><span>맡김 비서에게 맡기기</span></button>' +
      '<section class="gpa-pn" id="gpaPn" role="dialog" aria-label="GIP 맡김 비서"><div class="gpa-hd"><div style="flex:1"><b>GIP 맡김 비서</b><br><small>한 줄로 맡기면 할 일을 정리하고 맞는 곳으로 안내합니다</small></div><button class="gpa-x" type="button" aria-label="닫기">✕</button></div>' +
      '<div class="gpa-tb" role="tablist">' + ['맡기기', '기억', '기록', '초대', '연결'].map(function (t, i) { return '<button role="tab" data-t="' + i + '" aria-selected="' + (i === 0) + '">' + t + '</button>'; }).join('') + '</div>' +
      '<div class="gpa-bd"></div><div class="gpa-lim"></div><form class="gpa-in"><input placeholder="예: 우리 회사가 받을 정책자금 찾아줘" aria-label="맡길 일"><button class="gpa-btn">맡기기</button></form></section>';
    document.body.appendChild(root);
    var fab = root.querySelector('.gpa-fab'), pn = root.querySelector('.gpa-pn'), bd = root.querySelector('.gpa-bd'), form = root.querySelector('.gpa-in'), inp = form.querySelector('input'), lim = root.querySelector('.gpa-lim');
    var chat = [];
    function limTxt() { lim.textContent = '오늘 무료 ' + Math.max(0, LIMIT - st.used) + '/' + LIMIT + '회 남음 · 매일 새벽 4시 초기화 · 초기화 티켓 ' + st.tk + '장'; }
    function toggle(o) { pn.classList.toggle('on', o); fab.setAttribute('aria-expanded', String(o)); if (o) { tab(0); inp.focus(); } }
    fab.addEventListener('click', function () { toggle(!pn.classList.contains('on')); });
    root.querySelector('.gpa-x').addEventListener('click', function () { toggle(false); });
    document.addEventListener('keydown', function (e) { if (e.key === 'Escape') toggle(false); });
    root.querySelectorAll('[role=tab]').forEach(function (b) { b.addEventListener('click', function () { tab(+b.dataset.t); }); });

    function sugg() {
      var base = here ? [here.d + ' 바로 시작', '이 사이트에서 무엇을 할 수 있어?'] : ['이 사이트에서 무엇을 할 수 있어?'];
      var me = st.me;
      if (me.job) base.push(me.job + '에 맞는 서비스 추천');
      base.push('우리 회사가 받을 정책자금 찾아줘', '오늘의 운세 보고 싶어', '상한가 종목 공부하고 싶어', '전자책을 내고 싶어');
      return base.slice(0, 6);
    }
    function tab(i) {
      root.querySelectorAll('[role=tab]').forEach(function (b) { b.setAttribute('aria-selected', String(+b.dataset.t === i)); });
      form.style.display = i === 0 ? 'flex' : 'none'; limTxt();
      if (i === 0) {
        bd.innerHTML = (chat.length ? '' : '<p style="margin:0 0 8px">무엇을 맡기시겠어요? 아래 제안 카드를 누르거나 한 줄로 적어 주세요.</p><div class="gpa-sg">' + sugg().map(function (s) { return '<button type="button">' + esc(s) + '</button>'; }).join('') + '</div>') + chat.join('');
        bd.querySelectorAll('.gpa-sg button').forEach(function (b) { b.addEventListener('click', function () { ask(b.textContent); }); });
        bd.scrollTop = bd.scrollHeight;
      } else if (i === 1) {
        var m = st.me;
        bd.innerHTML = '<div class="gpa-f"><p style="margin:0">알려 주신 내용만 이 기기에 기억해 다음 제안에 씁니다. 서버로 보내지 않습니다.</p>' +
          '<label>부르는 이름</label><input data-k="name" value="' + esc(m.name) + '"><label>업종·직업</label><input data-k="job" value="' + esc(m.job) + '" placeholder="예: 카페 운영, 직장인"><label>관심사</label><input data-k="like" value="' + esc(m.like) + '" placeholder="예: 주식, 지원금, 전자책"><label>기억할 메모</label><textarea data-k="memo" rows="2">' + esc(m.memo) + '</textarea>' +
          '<button class="gpa-btn" type="button" data-save style="margin-top:10px">기억하기</button> <button class="gpa-btn l" type="button" data-forget>모두 잊기</button>' +
          '<div class="gpa-card" style="margin-top:12px"><b>들고 다니는 기억 코드</b>다른 GIP 사이트의 맡김 비서에 붙여 넣으면 같은 기억으로 이어집니다.<br><input data-code readonly value="' + esc(btoa(unescape(encodeURIComponent(JSON.stringify(m))))) + '"><button class="gpa-btn l" type="button" data-copy style="margin-top:6px">코드 복사</button><label>받은 코드 붙여 넣기</label><input data-imp><button class="gpa-btn l" type="button" data-load style="margin-top:6px">기억 불러오기</button></div></div>';
        bd.querySelector('[data-save]').addEventListener('click', function () { bd.querySelectorAll('[data-k]').forEach(function (x) { st.me[x.dataset.k] = x.value.trim().slice(0, 200); }); save(st); tab(1); note('기억했습니다.'); });
        bd.querySelector('[data-forget]').addEventListener('click', function () { st.me = {}; save(st); tab(1); note('모두 잊었습니다.'); });
        bd.querySelector('[data-copy]').addEventListener('click', function () { var v = bd.querySelector('[data-code]').value; try { navigator.clipboard.writeText(v).then(function () { note('복사했습니다.'); }, function () { note('코드를 길게 눌러 복사해 주세요.'); }); } catch (_) { note('코드를 길게 눌러 복사해 주세요.'); } });
        bd.querySelector('[data-load]').addEventListener('click', function () { try { var o = JSON.parse(decodeURIComponent(escape(atob(bd.querySelector('[data-imp]').value.trim())))); if (typeof o !== 'object' || !o) throw 0; st.me = { name: String(o.name || ''), job: String(o.job || ''), like: String(o.like || ''), memo: String(o.memo || '') }; save(st); tab(1); note('기억을 불러왔습니다.'); } catch (_) { note('코드가 올바르지 않습니다.'); } });
      } else if (i === 2) {
        bd.innerHTML = st.log.length ? st.log.map(function (l, k) { return '<div class="gpa-card"><small>' + esc(l.t) + '</small><b>' + esc(l.q) + '</b>상태: ' + esc(l.s) + (l.s !== '완료' ? ' <button class="gpa-btn l" type="button" data-done="' + k + '" style="min-height:32px;padding:4px 10px">완료로 표시</button>' : '') + '</div>'; }).join('') + '<button class="gpa-btn l" type="button" data-clr>기록 지우기</button>' : '<p>아직 맡긴 일이 없습니다.</p>';
        bd.querySelectorAll('[data-done]').forEach(function (b) { b.addEventListener('click', function () { st.log[+b.dataset.done].s = '완료'; save(st); tab(2); }); });
        var c = bd.querySelector('[data-clr]'); if (c) c.addEventListener('click', function () { st.log = []; save(st); tab(2); });
      } else if (i === 3) {
        bd.innerHTML = '<div class="gpa-card"><b>친구 초대</b>내 초대 코드를 친구에게 보내세요. 친구가 맡김 비서에 코드를 넣으면 두 사람 모두 하루 한도 초기화 티켓 1장을 받습니다.<br><b style="font-size:22px;letter-spacing:.08em;margin:6px 0">' + esc(st.code) + '</b><button class="gpa-btn l" type="button" data-cp>코드 복사</button></div>' +
          '<div class="gpa-card gpa-f"><b>받은 초대 코드 넣기</b><input data-inv placeholder="GIP로 시작하는 코드"><button class="gpa-btn" type="button" data-use style="margin-top:6px">티켓 받기</button></div>' +
          '<div class="gpa-card"><b>초기화 티켓 ' + st.tk + '장</b><button class="gpa-btn l" type="button" data-reset' + (st.tk ? '' : ' disabled') + '>티켓으로 오늘 한도 다시 채우기</button></div><small>초대 보상은 이 기기에 기록됩니다. 회원·적립금 연동은 결제 시스템 개통 후 안내합니다.</small>';
        bd.querySelector('[data-cp]').addEventListener('click', function () { try { navigator.clipboard.writeText('GIP 맡김 비서 초대 코드: ' + st.code).then(function () { note('복사했습니다.'); }, function () { note('코드를 직접 적어 보내 주세요.'); }); } catch (_) {} });
        bd.querySelector('[data-use]').addEventListener('click', function () { var v = bd.querySelector('[data-inv]').value.trim().toUpperCase(); if (!/^GIP[A-Z0-9]{5}$/.test(v) || v === st.code) return note('코드를 다시 확인해 주세요.'); if (st.inv) return note('초대 코드는 한 번만 쓸 수 있습니다.'); st.inv = v; st.tk++; save(st); tab(3); note('티켓 1장을 받았습니다.'); });
        bd.querySelector('[data-reset]').addEventListener('click', function () { if (!st.tk) return; st.tk--; st.used = 0; save(st); tab(3); note('오늘 한도를 다시 채웠습니다.'); });
      } else {
        bd.innerHTML = '<div class="gpa-card"><b>사람 상담 연결</b>전화 02-783-3114 · 이메일 chochanwoo7114@gmail.com<br><small>평일 업무 시간에 담당자가 직접 답합니다.</small></div><p style="margin:8px 0 6px;font-weight:800">GIP 패밀리 사이트 ' + S.length + '곳</p>' +
          S.map(function (s) { return '<div class="gpa-card"><a href="' + s.u + '" target="_blank" rel="noopener">' + esc(s.n) + ' →</a><small>' + esc(s.d) + '</small></div>'; }).join('');
      }
    }
    var toastT;
    function note(t) { var n = document.createElement('div'); n.textContent = t; n.setAttribute('role', 'status'); n.style.cssText = 'position:fixed;left:50%;bottom:90px;transform:translateX(-50%);z-index:2147483000;background:#0F5132;color:#fff;padding:10px 16px;border-radius:999px;font-weight:700;font-size:14px'; document.body.appendChild(n); clearTimeout(toastT); toastT = setTimeout(function () { n.remove(); }, 1800); }

    function ask(q) {
      q = String(q).trim().slice(0, 200); if (!q) return;
      if (st.used >= LIMIT) { chat.push('<div class="gpa-card">오늘 무료 사용량을 모두 썼습니다. 새벽 4시에 다시 채워지거나, 초대 탭의 초기화 티켓으로 바로 채울 수 있습니다.</div>'); tab(0); return; }
      st.used++;
      var hits = /무엇을 할 수|뭘 할 수/.test(q) && here ? [here] : match(q + ' ' + (st.me.like || ''));
      var risky = RISK.test(q), name = st.me.name ? esc(st.me.name) + '님, ' : '';
      var html = '<div class="gpa-me">' + esc(q) + '</div><div class="gpa-card">';
      if (hits.length) {
        html += name + '이 일은 아래 순서로 처리하면 됩니다.<ol style="margin:6px 0;padding-left:20px"><li>맞는 곳 열기: ' + hits.map(function (s) { return '<a href="' + s.u + '" target="_blank" rel="noopener">' + esc(s.n) + '</a>'; }).join(', ') + '</li><li>필요한 정보 준비: ' + (/지원금|정책자금|보조/.test(q) ? '사업자 여부, 지역, 업종, 매출 규모' : /사주|운세|궁합|작명/.test(q) ? '생년월일, 태어난 시간, 양력·음력' : /주식|종목|상한가/.test(q) ? '관심 종목명 또는 종목코드' : '원하는 결과와 기한') + '</li><li>' + esc(hits[0].n) + '에서 결과 확인</li></ol>';
      } else {
        html += name + '딱 맞는 서비스를 바로 찾지 못했습니다. 조금 더 구체적으로 적어 주시거나 연결 탭에서 사람 상담(02-783-3114)을 이용해 주세요.';
      }
      if (risky) html += '<span class="gpa-ok">사람 승인 필요</span><br><small>결제·예약·신청·전화처럼 돈이나 약속이 걸린 일은 비서가 대신 확정하지 않습니다. 마지막 확인과 본인인증은 직접 해 주세요.</small>';
      html += '</div>';
      chat.push(html);
      st.log.unshift({ t: new Date().toLocaleString('ko-KR'), q: q, s: hits.length ? (risky ? '승인 대기' : '안내 완료') : '정보 더 필요' }); st.log = st.log.slice(0, 40); save(st);
      tab(0);
    }
    form.addEventListener('submit', function (e) { e.preventDefault(); ask(inp.value); inp.value = ''; });
  }
  if (document.readyState === 'loading') document.addEventListener('DOMContentLoaded', boot); else boot();
})();
