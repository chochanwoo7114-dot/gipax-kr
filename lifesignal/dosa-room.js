/* 삶의 신호 · AI 도사 30인 영상 상담실 (2026-12-14)
   - 도사마다 말하는 영상 무대: 눈 깜빡임·숨쉬기·고개 끄덕임·말소리에 맞춘 입 모양·자막·하단 이름표
   - 도사마다 다른 목소리: 성별·나이에 맞는 음색을 고르고, 30명 모두 높낮이·빠르기를 다르게 설정
   - 정보 입력 → 내 사주 풀이를 도사가 직접 읽어 주고, 같은 내용을 PDF로 저장(인쇄 창에서 'PDF로 저장')
   - 고민 한 줄로 맞는 도사 추천, 지난 풀이 기억(이 기기에만 저장)
   기존 전역 M · avatar · SajuEngine 을 씀. 없으면 조용히 건너뜀. */
(function () {
  'use strict';
  var M, S;
  function ready(fn, n) {
    M = window.LS_M; S = window.SajuEngine;
    if (M && S && typeof avatar === 'function' && document.getElementById('masters')) fn();
    else if ((n || 0) < 80) setTimeout(function () { ready(fn, (n || 0) + 1); }, 150);
  }
  var E = function (t) { return String(t == null ? '' : t).replace(/[&<>"]/g, function (c) { return { '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;' }[c]; }); };
  function ga(w) { var c = String(w).charCodeAt(String(w).length - 1) - 44032; return (c >= 0 && c <= 11171 && c % 28) ? '이' : '가'; }
  function eun(w) { var c = String(w).charCodeAt(String(w).length - 1) - 44032; return (c >= 0 && c <= 11171 && c % 28) ? '은' : '는'; }

  /* ---------- 캐릭터 설정: 성별·나이·목소리 ---------- */
  var MALE0 = /동자도령|달빛집사|마스터 K/;
  function profile(m, i) {
    var n = m[0], male = !!m[8] || MALE0.test(n);
    var age = /할매|할미|노인|송학|자미|마고/.test(n) ? 'old' : /동자|꽃님/.test(n) ? 'kid' : /루나|세라|선녀|낭자|아씨|연화|꽃님|마스터/.test(n) ? 'young' : 'adult';
    if (/도사|선생|거사|처사|산인|대감|훈장|박사|대방|장군|술사|주역/.test(n) && age === 'adult') age = 'senior';
    var base = { old: [0.72, 0.86], senior: [0.86, 0.94], adult: [1.0, 1.0], young: [1.16, 1.04], kid: [1.42, 1.1] }[age];
    var pitch = Math.round((base[0] + ((i * 7) % 5 - 2) * 0.035) * 100) / 100;
    var rate = Math.round((base[1] + ((i * 3) % 5 - 2) * 0.025) * 100) / 100;
    var tag = (male ? '남성' : '여성') + ' · ' + { old: '나이 지긋한', senior: '중후한', adult: '차분한', young: '맑은', kid: '앳된' }[age] + ' 목소리';
    return { male: male, age: age, pitch: pitch, rate: rate, tag: tag };
  }
  var FEM = /heami|sunhi|yuna|jimin|seohyeon|sora|yujin|female|여성|여자|google 한국의/i, MAL = /injoon|hyunsu|bongjin|gookmin|minsu|male|남성|남자/i;
  function pickVoice(p, i) {
    var vs = []; try { vs = speechSynthesis.getVoices().filter(function (v) { return /^ko/i.test(v.lang); }); } catch (e) {}
    if (!vs.length) return null;
    var want = vs.filter(function (v) { return p.male ? MAL.test(v.name) : (FEM.test(v.name) && !MAL.test(v.name)); });
    var pool = want.length ? want : vs;
    var nat = pool.filter(function (v) { return /natural|online|neural|premium|enhanced/i.test(v.name); });
    if (nat.length) pool = nat;
    return pool[i % pool.length];
  }

  /* ---------- 말투 ---------- */
  function tone(m) {
    var t = (m[5] || '') + ' ' + m[0];
    if (/할머니|할매|할미/.test(t)) return ['아이고, 우리 손주 왔구나.', '할미 말 너무 무겁게 듣지 말고, 좋은 건 챙기고 조심할 건 살펴 가거라.'];
    if (/할아버지|노인|느긋/.test(t)) return ['허허, 어서 오시게.', '서두르지 말고 한 계절씩 차근차근 걸어가시게.'];
    if (/선비|훈장|점잖|학자|간결/.test(t)) return ['반갑습니다. 먼저 인사 올립니다.', '여덟 글자의 이치는 길잡이일 뿐, 걸음은 손님의 몫입니다.'];
    if (/장군|시원|힘찬|호탕|대감/.test(t)) return ['반갑소! 어서 오시오.', '돌려 말하지 않았소. 좋은 때를 놓치지 마시오.'];
    if (/단호|숫자|노련|상인/.test(t)) return ['반갑습니다.', '흐름을 숫자처럼 짚어 드렸습니다. 판단은 늘 신중하게 하십시오.'];
    if (/설레|부드럽|우아|마님/.test(t)) return ['어서 오세요, 반가워요.', '인연의 실은 서두르지 않을 때 더 단단해진답니다.'];
    if (/공감|차분|느린|따뜻|조곤/.test(t)) return ['오느라 고생 많으셨어요.', '오늘 들은 이야기 중 마음에 닿는 것 하나만 품고 가세요.'];
    if (/밝고|상냥|친절/.test(t)) return ['안녕하세요! 반가워요.', '별들은 늘 당신 편이에요. 오늘도 힘내세요!'];
    if (/신비|직관|몽환|신선/.test(t)) return ['어서 오세요. 기다리고 있었어요.', '마음에 남은 한 문장이 오늘의 신호랍니다.'];
    if (/야무진|솔직|직설|무뚝뚝/.test(t)) return ['반가워요. 바로 본론 갈게요.', '들은 대로 하나만 실천해 보세요. 그게 제일 빨라요.'];
    if (/아이|씩씩|장난/.test(t)) return ['안녕하세요! 반가워요!', '오늘도 좋은 일 가득하길 바랄게요!'];
    if (/반말|친근/.test(t)) return ['왔어? 반가워!', '너무 걱정하지 마. 너 생각보다 잘하고 있어.'];
    if (/공손|집사/.test(t)) return ['어서 오십시오, 주인님.', '언제든 다시 찾아 주십시오.'];
    return ['안녕하세요, 반갑습니다.', '오늘 풀이가 작은 길잡이가 되길 바랍니다.'];
  }
  function forWhom(m) {
    var first = m[1] === '대표 도사' ? '사주 전체 흐름을 한 번에 보고 싶은 분' : m[1] + ga(m[1]) + ' 궁금한 분';
    return [first, m[2] + ' 고민을 깊게 보고 싶은 분', '글보다 말로 차근차근 설명 듣고 싶은 분'];
  }
  function greeting(m) {
    var t = tone(m);
    return t[0] + ' 저는 ' + m[0] + '입니다. ' + m[1] + '을 맡고 있어요. ' + (m[4] || '') + ' 이름과 생년월일을 넣어 주시면 제가 직접 풀이를 읽어 드리고, PDF로도 정리해 드릴게요. 저는 AI 캐릭터이고, 풀이는 참고용입니다.';
  }

  /* ---------- 고민 → 도사 추천 ---------- */
  var KEY = [
    [/연애|썸|짝사랑|남친|여친|좋아하는/, ['월하선녀', '꽃님이', '홍련아씨']],
    [/재회|이별|헤어|다시/, ['해월낭자', '단비보살']],
    [/결혼|배우자|신랑|신부/, ['매화부인', '홍련아씨']],
    [/궁합/, ['홍련아씨', '월하선녀']],
    [/돈|재물|투자|주식|부동산|코인/, ['금강거사', '황금상단 대방']],
    [/사업|창업|가게|매출|회사 운영|경영/, ['백두산인', '황금상단 대방']],
    [/승진|이직|직장|취업|회사/, ['청룡장군', '학당훈장']],
    [/시험|합격|공부|수능|자격/, ['학당훈장']],
    [/이름|작명|개명/, ['묵향선생']],
    [/이사|집|방향|풍수/, ['풍수대감']],
    [/날짜|택일|결혼식|개업일|길일/, ['천문박사 이도']],
    [/가족|부모|자녀|아이|시댁|처가/, ['마고할미']],
    [/반려|강아지|고양이/, ['달빛집사']],
    [/건강|체질|음식|습관/, ['의녀 연화']],
    [/타로|카드/, ['타로 세라']],
    [/별자리|행성/, ['별빛 루나', '은하도사']],
    [/우울|힘들|지쳐|위로|불안|외로/, ['단비보살', '칠성할매']],
    [/신년|올해|내년|2027|정미/, ['운봉처사']],
    [/대운|10년|인생/, ['송학노인']],
    [/오늘|하루|일진/, ['동자도령']],
    [/영어|외국|english/i, ['마스터 K']],
    [/주역|괘|질문 하나/, ['주역선생']],
    [/팩폭|직설|솔직/, ['무쇠도사']],
    [/행운|개운|색|숫자/, ['개운술사']]
  ];
  function recommend(q) {
    var out = [];
    KEY.forEach(function (k) { if (k[0].test(q)) k[1].forEach(function (n) { if (out.indexOf(n) < 0) out.push(n); }); });
    if (!out.length) out = ['칠성할매', '청운도사'];
    return out.slice(0, 3).map(function (n) { return M.findIndex(function (m) { return m[0] === n; }); }).filter(function (i) { return i >= 0; });
  }

  /* ---------- 무대 그림 ---------- */
  var BG = {
    '정통사주': ['#2a0d10', '#5c1b22', 'hanji'], '연애·궁합': ['#3a0f24', '#7a2347', 'moon'], '재물·사업': ['#2b1d05', '#6b4a10', 'coin'],
    '신년·운세': ['#1d1030', '#4a2a6a', 'star'], '타로·별자리': ['#120c2c', '#33247a', 'star'], '작명·택일': ['#13202a', '#2c4a5e', 'hanji'], '가족·생활': ['#0f241f', '#245a4c', 'moon']
  };
  function stageSVG(m, i) {
    var b = BG[m[2]] || BG['정통사주'], k = 'dr' + i;
    var deco = '';
    if (b[2] === 'moon') deco = '<circle cx="470" cy="70" r="44" fill="#ffe9b8" opacity=".9"/><circle cx="488" cy="60" r="40" fill="' + b[0] + '" opacity=".55"/>';
    if (b[2] === 'coin') deco = [[60, 260], [520, 250], [90, 60], [500, 90]].map(function (p, j) { return '<g class="dr-tw" style="animation-delay:' + j * .5 + 's"><circle cx="' + p[0] + '" cy="' + p[1] + '" r="14" fill="#e9b949" opacity=".8"/><rect x="' + (p[0] - 4) + '" y="' + (p[1] - 4) + '" width="8" height="8" fill="' + b[0] + '"/></g>'; }).join('');
    if (b[2] === 'hanji') deco = '<path d="M0 250 L90 170 L150 215 L250 120 L350 210 L430 150 L560 250 Z" fill="#000" opacity=".25"/><path d="M0 270 L120 210 L230 250 L330 190 L460 240 L560 210 L560 320 L0 320Z" fill="#000" opacity=".3"/>';
    var stars = ''; for (var s = 0; s < 34; s++) stars += '<circle class="dr-tw" style="animation-delay:' + (s % 7) * .45 + 's" cx="' + ((s * 97) % 560) + '" cy="' + ((s * 53) % 200 + 6) + '" r="' + (s % 4 ? 1.1 : 2) + '" fill="#fff" opacity=".7"/>';
    var av = avatar(m, i, true).replace(/^<svg[^>]*>/, '').replace(/<\/svg>$/, '')
      .replace(/<path class="mouth"[^>]*\/>/, '<g class="dr-mouth"><path class="mouth" d="M90 116q10 8 20 0" stroke="#8e3b35" stroke-width="2.4" fill="none" stroke-linecap="round"/><ellipse class="dr-mo" cx="100" cy="118" rx="8" ry="0" fill="#5a1a1d"/></g>')
      .replace(/id="a(\d+)b"/g, 'id="' + k + 'g"').replace(/url\(#a\d+b\)/g, 'url(#' + k + 'g)');
    return '<svg viewBox="0 0 560 315" role="img" aria-label="' + E(m[0]) + ' 말하는 영상 화면"><defs><linearGradient id="' + k + 'bg" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="' + b[0] + '"/><stop offset="1" stop-color="' + b[1] + '"/></linearGradient>' +
      '<radialGradient id="' + k + 'sp" cx=".5" cy=".42" r=".5"><stop offset="0" stop-color="#ffe9b8" stop-opacity=".42"/><stop offset="1" stop-color="#ffe9b8" stop-opacity="0"/></radialGradient></defs>' +
      '<rect width="560" height="315" fill="url(#' + k + 'bg)"/>' + stars + deco + '<ellipse cx="280" cy="150" rx="210" ry="170" fill="url(#' + k + 'sp)"/>' +
      '<g class="dr-body"><g transform="translate(130 12) scale(1.5)"><g class="dr-head">' + av + '</g></g></g></svg>';
  }

  /* ---------- 말하기 엔진 ---------- */
  var cur = null;
  function stop() {
    if (cur) cur.dead = true; cur = null;
    try { speechSynthesis.cancel(); } catch (e) {}
    var st = document.getElementById('dsStage'); if (st) st.classList.remove('talking');
    var pl = document.getElementById('dsPlay'); if (pl) { pl.textContent = '▶ 다시 재생'; pl.setAttribute('aria-pressed', 'false'); }
    clearInterval(stop.iv);
  }
  function mouth(v) { var mo = document.querySelector('#dsStage .dr-mo'); if (mo) mo.setAttribute('ry', v.toFixed(1)); }
  function play(text, i, onDone) {
    stop();
    var m = M[i], p = profile(m, i), st = document.getElementById('dsStage'), sub = document.getElementById('dsSub'), bar = document.getElementById('dsBar');
    var parts = String(text).split(/(?<=[.!?。])\s+|\n+/).map(function (s) { return s.trim(); }).filter(Boolean);
    var job = { dead: false }; cur = job;
    var total = parts.length, k = 0, lastB = 0;
    st.classList.add('talking');
    var pl = document.getElementById('dsPlay'); if (pl) { pl.textContent = '⏸ 멈춤'; pl.setAttribute('aria-pressed', 'true'); }
    stop.iv = setInterval(function () { if (Date.now() - lastB > 260) mouth(st.classList.contains('talking') ? 2 + Math.random() * 6 : 0); }, 110);
    function next() {
      if (job.dead) return;
      if (k >= total) { st.classList.remove('talking'); mouth(0); clearInterval(stop.iv); if (sub) sub.textContent = ''; if (bar) bar.style.width = '100%'; if (pl) { pl.textContent = '▶ 다시 재생'; pl.setAttribute('aria-pressed', 'false'); } cur = null; if (onDone) onDone(); return; }
      var t = parts[k++]; if (sub) sub.textContent = t; if (bar) bar.style.width = Math.round(k / total * 100) + '%';
      if (!('speechSynthesis' in window)) { setTimeout(next, Math.max(1400, 85 * t.length)); return; }
      try {
        var u = new SpeechSynthesisUtterance(t); u.lang = 'ko-KR'; var v = pickVoice(p, i); if (v) u.voice = v;
        u.pitch = p.pitch; u.rate = p.rate;
        u.onboundary = function () { lastB = Date.now(); mouth(4 + Math.random() * 5); setTimeout(function () { if (Date.now() - lastB >= 120) mouth(1.5); }, 130); };
        u.onend = next; u.onerror = function () { setTimeout(next, 60 * t.length); };
        speechSynthesis.speak(u);
      } catch (e) { setTimeout(next, Math.max(1400, 85 * t.length)); }
    }
    next();
  }

  /* ---------- 풀이 만들기 ---------- */
  function trimBody(s, n) {
    var ss = String(s || '').replace(/\s+/g, ' ').split(/(?<=[.!?。])\s+/).filter(Boolean);
    return ss.slice(0, n).join(' ');
  }
  function build(m, i, f) {
    var chart = S.calcChart({ name: f.name, year: f.y, month: f.mo, day: f.d, hour: f.h === '' ? null : f.h, minute: f.mi || 0, gender: f.g });
    var rep = S.generateReport(chart, {});
    var secs = (rep.sections || []).filter(function (s) { return s && s.title && s.body; });
    var t = tone(m), nm = f.name || '손님';
    var spoken = [t[0], '저는 ' + m[0] + '입니다. ' + nm + '님의 사주를 펼쳐 볼게요.'];
    secs.slice(0, 7).forEach(function (s, j) {
      spoken.push((j + 1) + '번째, ' + s.title.replace(/\(.*?\)/g, '').replace(/—/g, ',') + '.');
      spoken.push(trimBody(s.body.replace(/\n/g, ' '), j === 0 ? 2 : 3));
    });
    spoken.push(t[1]); spoken.push('이 풀이는 AI가 만든 참고용 콘텐츠입니다. 건강·투자·법률 판단은 전문가와 상의하세요.');
    return { chart: chart, secs: secs, spoken: spoken.join('\n') };
  }
  function pdf(m, i, f, r) {
    var p = profile(m, i), d = new Date();
    var html = '<div class="cv"><div class="av">' + avatar(m, i, true) + '</div><div><p class="k">삶의 신호 · AI 도사 풀이 노트</p><h1>' + E(f.name || '손님') + '님의 사주 풀이</h1>' +
      '<p class="meta">풀이 도사: ' + E(m[0]) + ' (' + E(m[1]) + ') · ' + E(p.tag) + '<br>생년월일: ' + f.y + '년 ' + f.mo + '월 ' + f.d + '일(양력)' + (f.h === '' ? ' · 태어난 시 모름' : ' ' + f.h + '시 ' + (f.mi || 0) + '분') + ' · ' + (f.g === 'F' ? '여성' : '남성') +
      '<br>작성일: ' + d.getFullYear() + '. ' + (d.getMonth() + 1) + '. ' + d.getDate() + '.</p></div></div>' +
      r.secs.map(function (s) { return '<h2>' + E(s.title) + '</h2><p>' + E(s.body).replace(/\n/g, '<br>') + '</p>'; }).join('') +
      '<p class="ft">이 풀이는 AI가 만든 참고용 콘텐츠이며, 캐릭터 ' + E(m[0]) + eun(m[0]) + ' AI 가상 인물입니다(인공지능 기본법에 따른 AI 생성물 표시). 건강·투자·법률 판단은 반드시 전문가와 상의하세요.<br>삶의 신호 · www.gipax.kr/lifesignal · 국회일보사 02-783-3114</p>';
    var fr = document.createElement('iframe'); fr.setAttribute('aria-hidden', 'true'); fr.style.cssText = 'position:fixed;width:0;height:0;border:0;right:0;bottom:0';
    document.body.appendChild(fr);
    var doc = fr.contentWindow.document;
    doc.open();
    doc.write('<!doctype html><html lang="ko"><head><meta charset="utf-8"><title>' + E((f.name || '손님') + '_사주풀이_' + m[0]) + '</title><style>@page{size:A4;margin:16mm}body{font-family:"Noto Sans KR","Malgun Gothic","Apple SD Gothic Neo",sans-serif;color:#231;line-height:1.75;font-size:11pt}' +
      '.cv{display:flex;gap:18px;align-items:center;border-bottom:3px solid #8e1b24;padding-bottom:12px;margin-bottom:8px}.av{width:120px;height:120px;border-radius:16px;overflow:hidden;background:#3d0b12;flex:none}.av svg{width:120px;height:120px}' +
      '.k{margin:0;color:#8e1b24;font-weight:800;font-size:10pt;letter-spacing:.06em}h1{margin:2px 0 6px;font-size:20pt}h2{font-size:13pt;color:#8e1b24;margin:16px 0 4px;border-left:4px solid #e9b949;padding-left:8px;break-after:avoid}p{margin:0 0 6px}.meta{font-size:10pt;color:#555}.ft{margin-top:18px;border-top:1px solid #ccc;padding-top:8px;font-size:9pt;color:#666}</style></head><body>' + html + '</body></html>');
    doc.close();
    setTimeout(function () { try { fr.contentWindow.focus(); fr.contentWindow.print(); } catch (e) { window.print(); } setTimeout(function () { fr.remove(); }, 60000); }, 350);
  }

  /* ---------- 지난 풀이 기억(이 기기) ---------- */
  var NK = 'ls_dosa_notes';
  function notes() { try { return JSON.parse(localStorage.getItem(NK) || '[]'); } catch (e) { return []; } }
  function saveNote(o) { try { var a = notes().filter(function (x) { return !(x.i === o.i && x.f.name === o.f.name && x.f.y === o.f.y && x.f.mo === o.f.mo && x.f.d === o.f.d); }); a.unshift(o); localStorage.setItem(NK, JSON.stringify(a.slice(0, 6))); } catch (e) {} }

  function css() {
    var s = document.createElement('style'); s.id = 'dr-css';
    s.textContent =
      '#dosaRoom .dr-g{display:grid;grid-template-columns:minmax(0,1.35fr) minmax(0,1fr);gap:18px;align-items:start}' +
      '#dosaRoom .dr-scr{position:relative;border-radius:18px;overflow:hidden;background:#140608;box-shadow:0 18px 40px rgba(0,0,0,.35);aspect-ratio:16/9}' +
      '#dosaRoom .dr-scr svg{display:block;width:100%;height:100%}' +
      '#dosaRoom .dr-badge{position:absolute;left:12px;top:12px;background:#0009;color:#fff;font-size:12px;border-radius:999px;padding:4px 10px}' +
      '#dosaRoom .dr-live{position:absolute;right:12px;top:12px;background:#c0392b;color:#fff;font-size:12px;font-weight:800;border-radius:6px;padding:3px 8px;opacity:0;transition:opacity .2s}#dosaRoom .talking .dr-live{opacity:1}' +
      '#dosaRoom .dr-lt{position:absolute;left:0;bottom:46px;background:linear-gradient(90deg,#8e1b24ee,#8e1b2400);color:#fff;padding:6px 40px 6px 14px}#dosaRoom .dr-lt b{font-size:17px;display:block}#dosaRoom .dr-lt small{font-size:12px;opacity:.9}' +
      '#dosaRoom .dr-sub{position:absolute;left:50%;transform:translateX(-50%);bottom:10px;width:92%;text-align:center;color:#fff;font-size:clamp(13px,1.6vw,17px);line-height:1.45;text-shadow:0 1px 3px #000,0 0 8px #000;min-height:1.5em;margin:0}' +
      '#dosaRoom .dr-pb{height:4px;background:#ffffff22;position:absolute;left:0;right:0;bottom:0}#dosaRoom .dr-pb i{display:block;height:100%;width:0;background:#e9b949;transition:width .3s}' +
      '#dosaRoom .dr-ctl{display:flex;flex-wrap:wrap;gap:8px;margin-top:10px}#dosaRoom .dr-ctl button,#dosaRoom .dr-f button{min-height:44px;padding:8px 16px;border-radius:999px;border:0;font:inherit;font-weight:800;cursor:pointer;background:var(--gold);color:#2b1205}#dosaRoom .dr-ctl .g{background:transparent;color:var(--ink);border:1px solid var(--line)}' +
      '#dosaRoom .dr-v{font-size:13px;color:var(--mute);margin:8px 0 0}' +
      '#dosaRoom .dr-f{background:var(--card);border:1px solid var(--line);border-radius:18px;padding:16px}#dosaRoom .dr-f h3{margin:0 0 8px;font-size:17px}' +
      '#dosaRoom .dr-f label{display:block;font-size:13px;font-weight:700;margin:8px 0 3px}#dosaRoom .dr-f input,#dosaRoom .dr-f select{width:100%;box-sizing:border-box;min-height:42px;border:1px solid var(--line);border-radius:10px;padding:6px 10px;font:inherit;background:var(--bg);color:var(--ink)}' +
      '#dosaRoom .dr-row{display:grid;grid-template-columns:1fr 1fr;gap:8px}#dosaRoom .dr-btns{display:flex;flex-wrap:wrap;gap:8px;margin-top:12px}#dosaRoom .dr-btns .g{background:var(--deep);color:var(--gold)}' +
      '#dosaRoom .dr-rec{display:flex;flex-wrap:wrap;gap:6px;margin-top:8px}#dosaRoom .dr-rec button{min-height:36px;padding:4px 12px;font-size:13px;background:light-dark(#f3e6e0,#3a1e24);color:var(--ink)}' +
      '#dosaRoom .dr-who{margin:8px 0 0;padding-left:18px;font-size:13px;color:var(--mute)}#dosaRoom .dr-note{font-size:12.5px;color:var(--mute);margin:10px 0 0;line-height:1.55}' +
      '#dosaRoom .dr-notes{margin-top:12px}#dosaRoom .dr-notes button{display:block;width:100%;text-align:left;margin-top:6px;min-height:40px;border-radius:10px;background:light-dark(#faf5ef,#2a181d);color:var(--ink);border:1px solid var(--line);font-weight:600;font-size:13.5px}' +
      '#dosaRoom .dr-strip{display:flex;gap:8px;overflow-x:auto;padding:4px 2px 10px;margin-top:14px;scroll-snap-type:x proximity;-webkit-overflow-scrolling:touch}' +
      '#dosaRoom .dr-strip button{flex:0 0 86px;scroll-snap-align:start;border:2px solid transparent;border-radius:14px;background:var(--card);padding:4px;cursor:pointer;color:var(--ink);font:700 11.5px/1.3 inherit}#dosaRoom .dr-strip button[aria-pressed=true]{border-color:var(--gold)}#dosaRoom .dr-strip svg{width:76px;height:76px;display:block;border-radius:10px}' +
      '#dsStage .eye{animation:blink 4.2s infinite}#dsStage .dr-head{transform-box:fill-box;transform-origin:50% 80%;animation:drBreath 4s ease-in-out infinite}#dsStage.talking .dr-head{animation:drNod 1.6s ease-in-out infinite}' +
      '#dsStage .dr-tw{animation:tw 3s ease-in-out infinite}@keyframes drBreath{50%{transform:translateY(-3px) scale(1.006)}}@keyframes drNod{0%,100%{transform:rotate(0)}25%{transform:rotate(-1.6deg) translateY(-2px)}60%{transform:rotate(1.2deg)}}' +
      '#dsStage .mouth{animation:none!important}#dsStage.talking .dr-mouth .mouth{opacity:.0}' +
      '@media (prefers-reduced-motion:reduce){#dsStage .dr-head,#dsStage .dr-tw,#dsStage .eye{animation:none!important}}' +
      '@media(max-width:860px){#dosaRoom .dr-g{grid-template-columns:1fr}}' +
      '@media(max-width:560px){#dosaRoom .dr-lt{bottom:auto;top:44px;padding:3px 26px 3px 10px}#dosaRoom .dr-lt b{font-size:14px}#dosaRoom .dr-lt small{display:none}#dosaRoom .dr-badge{font-size:11px;padding:3px 8px}}' +
      '#mGrid .dr-watch{margin-top:8px;min-height:38px;padding:4px 14px;border-radius:999px;border:0;background:var(--deep);color:var(--gold);font:inherit;font-weight:800;cursor:pointer}';
    document.head.appendChild(s);
  }

  ready(function () {
    if (document.getElementById('dosaRoom')) return;
    css();
    var sec = document.createElement('section');
    sec.id = 'dosaRoom'; sec.className = 'band'; sec.setAttribute('data-view', 'home'); sec.setAttribute('aria-labelledby', 'dsH');
    var opts = M.map(function (m, i) { return '<option value="' + i + '">' + E(m[0]) + ' · ' + E(m[1]) + '</option>'; }).join('');
    var hrs = '<option value="">모름</option>'; for (var h = 0; h < 24; h++) hrs += '<option value="' + h + '">' + h + '시</option>';
    sec.innerHTML = '<div class="wrap"><p class="pill">AI 도사 30인 · 말하는 영상 상담실</p><h2 id="dsH">도사가 직접 말로 풀어 주는 내 사주 — 풀이는 PDF로도</h2>' +
      '<p class="lead">도사를 고르고 이름·생년월일·태어난 시를 넣으면, 그 도사가 자기 목소리와 말투로 풀이를 읽어 줍니다. 30명 모두 목소리 높낮이·빠르기가 다르고, 같은 내용을 PDF 풀이 노트로 저장할 수 있습니다.</p>' +
      '<div class="dr-g"><div><div class="dr-scr" id="dsStage"><div id="dsSvg"></div><span class="dr-badge">AI 생성 캐릭터 영상</span><span class="dr-live">● 말하는 중</span><div class="dr-lt"><b id="dsName"></b><small id="dsRole"></small></div><p class="dr-sub" id="dsSub" aria-live="polite"></p><div class="dr-pb"><i id="dsBar"></i></div></div>' +
      '<div class="dr-ctl"><button type="button" id="dsPlay" aria-pressed="false">▶ 인사 영상 보기</button><button type="button" class="g" id="dsStop">■ 정지</button></div><p class="dr-v" id="dsVoice"></p><ul class="dr-who" id="dsWho"></ul>' +
      '<div class="dr-strip" id="dsStrip" role="group" aria-label="도사 30인 고르기"></div></div>' +
      '<form class="dr-f" id="dsForm" autocomplete="off"><h3>내 풀이 영상 만들기</h3>' +
      '<label for="dsQ">고민 한 줄 (맞는 도사를 추천해 드려요)</label><input id="dsQ" placeholder="예: 내년에 이직해도 될까요?"><div class="dr-rec" id="dsRec"></div>' +
      '<label for="dsSel">풀이할 도사</label><select id="dsSel">' + opts + '</select>' +
      '<label for="dsName2">이름(호칭)</label><input id="dsName2" maxlength="20" placeholder="예: 김하늘">' +
      '<label for="dsBirth">생년월일(양력)</label><input id="dsBirth" type="date" min="1930-01-01" max="2026-12-31" required>' +
      '<div class="dr-row"><div><label for="dsHour">태어난 시</label><select id="dsHour">' + hrs + '</select></div><div><label for="dsMin">분</label><select id="dsMin"><option>0</option><option>15</option><option>30</option><option>45</option></select></div></div>' +
      '<label for="dsG">성별</label><select id="dsG"><option value="F">여성</option><option value="M">남성</option></select>' +
      '<div class="dr-btns"><button type="submit">▶ 도사가 읽어 주는 풀이 시작</button><button type="button" class="g" id="dsPdf">PDF 풀이 노트 저장</button></div>' +
      '<p class="dr-note">PDF 저장: 인쇄 창이 열리면 대상(프린터)에서 ‘PDF로 저장’을 고르세요. 입력한 정보는 서버로 보내지 않고 이 기기에서만 계산합니다. 음력 생일은 위쪽 ‘사주팔자 앱’에서 양력으로 바꿔 넣어 주세요. 목소리는 기기에 설치된 한국어 음성으로 나오며, 기기마다 음색이 다를 수 있습니다.</p>' +
      '<div class="dr-notes" id="dsNotes"></div></form></div></div>';
    var mastersSec = document.getElementById('masters');
    mastersSec.parentNode.insertBefore(sec, mastersSec.nextSibling);

    var sel = 0, last = null;
    function strip() {
      document.getElementById('dsStrip').innerHTML = M.map(function (m, i) {
        return '<button type="button" data-i="' + i + '" aria-pressed="' + (i === sel) + '" aria-label="' + E(m[0]) + ' 고르기">' + avatar(m, i) + E(m[0]) + '</button>';
      }).join('');
    }
    function choose(i, auto) {
      stop(); sel = i; last = null;
      var m = M[i], p = profile(m, i);
      document.getElementById('dsSvg').innerHTML = stageSVG(m, i);
      document.getElementById('dsName').textContent = m[0];
      document.getElementById('dsRole').textContent = m[1] + ' · ' + m[3] + ' · ' + m[5];
      document.getElementById('dsVoice').textContent = '🔊 목소리: ' + p.tag + ' (높이 ' + p.pitch + ' · 빠르기 ' + p.rate + ')';
      document.getElementById('dsWho').innerHTML = forWhom(m).map(function (t) { return '<li>' + E(t) + '</li>'; }).join('');
      document.getElementById('dsSel').value = i;
      document.getElementById('dsPlay').textContent = '▶ 인사 영상 보기';
      document.getElementById('dsSub').textContent = '';
      document.getElementById('dsBar').style.width = '0';
      document.querySelectorAll('#dsStrip button').forEach(function (b) { b.setAttribute('aria-pressed', String(+b.dataset.i === i)); });
      if (auto) play(greeting(m), i);
    }
    function form() {
      var b = document.getElementById('dsBirth').value.split('-');
      return { name: document.getElementById('dsName2').value.trim(), y: +b[0], mo: +b[1], d: +b[2], h: document.getElementById('dsHour').value, mi: +document.getElementById('dsMin').value, g: document.getElementById('dsG').value };
    }
    function renderNotes() {
      var a = notes(); var el = document.getElementById('dsNotes');
      el.innerHTML = a.length ? '<b style="font-size:13px">지난 풀이 다시 듣기 (이 기기에만 저장)</b>' + a.map(function (o, k) { return '<button type="button" data-k="' + k + '">' + E(M[o.i] ? M[o.i][0] : '') + ' · ' + E(o.f.name || '손님') + ' · ' + o.f.y + '.' + o.f.mo + '.' + o.f.d + '</button>'; }).join('') : '';
    }
    strip(); choose(0, false); renderNotes();

    document.getElementById('dsStrip').addEventListener('click', function (e) { var b = e.target.closest('button'); if (b) choose(+b.dataset.i, true); });
    document.getElementById('dsSel').addEventListener('change', function () { choose(+this.value, false); });
    document.getElementById('dsPlay').addEventListener('click', function () {
      if (cur) { stop(); return; }
      if (last) play(last.spoken, sel); else play(greeting(M[sel]), sel);
    });
    document.getElementById('dsStop').addEventListener('click', stop);
    document.getElementById('dsQ').addEventListener('input', function () {
      var q = this.value.trim(), box = document.getElementById('dsRec');
      box.innerHTML = q.length < 2 ? '' : '<span style="font-size:13px;align-self:center">추천:</span>' + recommend(q).map(function (i) { return '<button type="button" data-i="' + i + '">' + E(M[i][0]) + ' · ' + E(M[i][1]) + '</button>'; }).join('');
    });
    document.getElementById('dsRec').addEventListener('click', function (e) { var b = e.target.closest('button'); if (b) choose(+b.dataset.i, true); });
    function need(f) {
      if (!f.y || !f.mo || !f.d) { var bi = document.getElementById('dsBirth'); bi.focus(); try { bi.reportValidity(); } catch (e) {} return false; }
      return true;
    }
    document.getElementById('dsForm').addEventListener('submit', function (e) {
      e.preventDefault(); var f = form(); if (!need(f)) return;
      try { last = build(M[sel], sel, f); last.f = f; } catch (er) { stop(); try { console.error('dosa-room', er); } catch (x) {} document.getElementById('dsSub').textContent = '계산 중 문제가 생겼어요. 날짜를 다시 확인해 주세요.'; return; }
      saveNote({ i: sel, f: f, at: Date.now() }); renderNotes();
      document.getElementById('dsStage').scrollIntoView({ behavior: 'smooth', block: 'center' });
      play(last.spoken, sel);
    });
    document.getElementById('dsPdf').addEventListener('click', function () {
      var f = form(); if (!need(f)) return;
      var r; try { r = build(M[sel], sel, f); } catch (er) { return; }
      pdf(M[sel], sel, f, r);
    });
    document.getElementById('dsNotes').addEventListener('click', function (e) {
      var b = e.target.closest('button'); if (!b) return; var o = notes()[+b.dataset.k]; if (!o) return;
      choose(o.i, false);
      document.getElementById('dsName2').value = o.f.name || '';
      document.getElementById('dsBirth').value = o.f.y + '-' + String(o.f.mo).padStart(2, '0') + '-' + String(o.f.d).padStart(2, '0');
      document.getElementById('dsHour').value = o.f.h; document.getElementById('dsMin').value = o.f.mi; document.getElementById('dsG').value = o.f.g;
      try { last = build(M[o.i], o.i, o.f); last.f = o.f; play(last.spoken, o.i); } catch (er) {}
    });

    /* 도사 카드마다 '말하는 영상 보기' */
    function deco() {
      document.querySelectorAll('#mGrid .md-card').forEach(function (card) {
        if (card.querySelector('.dr-watch')) return;
        var b = document.createElement('button'); b.type = 'button'; b.className = 'dr-watch'; b.textContent = '🎬 말하는 영상 보기';
        b.addEventListener('click', function (e) { e.stopPropagation(); e.preventDefault(); choose(+card.dataset.mi, true); document.getElementById('dosaRoom').scrollIntoView({ behavior: 'smooth', block: 'start' }); });
        b.addEventListener('keydown', function (e) { e.stopPropagation(); });
        card.appendChild(b);
      });
    }
    var g = document.getElementById('mGrid'); if (g) { deco(); new MutationObserver(deco).observe(g, { childList: true }); }
    try { speechSynthesis.getVoices(); speechSynthesis.addEventListener('voiceschanged', function () {}); } catch (e) {}
    window.addEventListener('pagehide', stop);
  });
})();
