/* 한류지금 상단: 13개국 국기 + 번역 + 12개 언어 환영 영상 무대 + 마스코트 '나래' */
(function () {
  "use strict";
  var $ = function (id) { return document.getElementById(id); };
  var P = new URLSearchParams(location.search);

  // [코드, 원어 이름, 국기, 영상 번호(0=없음), 인사]
  var LANGS = [
    ["ko", "한국어", "kr", 0, "Hello! Welcome to Korea!"],
    ["en", "English", "us", 1, "Welcome to Korea!"],
    ["ja", "日本語", "jp", 2, "韓国へようこそ！"],
    ["zh-CN", "中文", "cn", 3, "欢迎来到韩国！"],
    ["es", "Español", "es", 4, "¡Bienvenidos a Corea!"],
    ["fr", "Français", "fr", 5, "Bienvenue en Corée !"],
    ["de", "Deutsch", "de", 6, "Willkommen in Korea!"],
    ["vi", "Tiếng Việt", "vn", 7, "Chào mừng bạn đến Hàn Quốc!"],
    ["id", "Indonesia", "id", 8, "Selamat datang di Korea!"],
    ["pt", "Português", "br", 9, "Bem-vindos à Coreia!"],
    ["th", "ไทย", "th", 10, "ยินดีต้อนรับสู่เกาหลี!"],
    ["ru", "Русский", "ru", 11, "Добро пожаловать в Корею!"],
    ["ar", "العربية", "sa", 12, "أهلاً بكم في كوريا!"]
  ];
  var CLIP = [ // 영상별 K-culture (한국어 / 영어)
    ["Hanbok", "Hanbok"], ["K-drama", "K-drama"], ["K-beauty", "K-beauty"], ["K-travel", "K-travel"],
    ["Hangul", "Hangul"], ["K-film", "K-film"], ["K-webtoon", "K-webtoon"], ["K-pop", "K-pop"],
    ["K-art & craft", "K-art & craft"], ["K-food", "K-food"], ["K-variety", "K-variety"], ["K-games & esports", "K-games & esports"]
  ];

  /* ---------- 국기 (단순화한 SVG, 3:2) ---------- */
  function star(cx, cy, r, rot, fill) {
    var p = [];
    for (var i = 0; i < 10; i++) {
      var a = (rot || -90) * Math.PI / 180 + i * Math.PI / 5, rr = i % 2 ? r * .382 : r;
      p.push((cx + rr * Math.cos(a)).toFixed(2) + "," + (cy + rr * Math.sin(a)).toFixed(2));
    }
    return '<polygon fill="' + fill + '" points="' + p.join(" ") + '"/>';
  }
  function hs(cs) { var s = "", h = 20 / cs.length; cs.forEach(function (c, i) { s += '<rect y="' + (i * h) + '" width="30" height="' + (h + .1) + '" fill="' + c + '"/>'; }); return s; }
  function vs(cs) { var s = "", w = 30 / cs.length; cs.forEach(function (c, i) { s += '<rect x="' + (i * w) + '" width="' + (w + .1) + '" height="20" fill="' + c + '"/>'; }); return s; }
  function trig(x, y, rot, bars) {
    var s = '<g transform="translate(' + x + ' ' + y + ') rotate(' + rot + ')">';
    bars.forEach(function (b, i) {
      var yy = (i - 1) * 1.15 - .4;
      s += b ? '<rect x="-2" y="' + yy + '" width="4" height=".8"/>' : '<rect x="-2" y="' + yy + '" width="1.7" height=".8"/><rect x=".3" y="' + yy + '" width="1.7" height=".8"/>';
    });
    return s + "</g>";
  }
  var FLAG = {
    kr: '<rect width="30" height="20" fill="#fff"/><g fill="#111">' + trig(7.2, 4.8, -56, [1, 1, 1]) + trig(22.8, 15.2, -56, [0, 0, 0]) + trig(22.8, 4.8, 56, [1, 0, 1]) + trig(7.2, 15.2, 56, [0, 1, 0]) + '</g><g transform="rotate(33.7 15 10)"><circle cx="15" cy="10" r="5" fill="#003478"/><path d="M10 10a5 5 0 0 1 10 0a2.5 2.5 0 0 1-5 0a2.5 2.5 0 0 0-5 0" fill="#CD2E3A"/></g>',
    us: (function () { var s = ""; for (var i = 0; i < 13; i++) s += '<rect y="' + (i * 20 / 13) + '" width="30" height="' + (20 / 13 + .05) + '" fill="' + (i % 2 ? "#fff" : "#B22234") + '"/>'; s += '<rect width="12" height="10.77" fill="#3C3B6E"/>'; for (var r = 0; r < 4; r++) for (var c = 0; c < 5; c++) s += '<circle cx="' + (1.4 + c * 2.3) + '" cy="' + (1.5 + r * 2.6) + '" r=".45" fill="#fff"/>'; return s; })(),
    jp: '<rect width="30" height="20" fill="#fff"/><circle cx="15" cy="10" r="6" fill="#BC002D"/>',
    cn: '<rect width="30" height="20" fill="#DE2910"/>' + star(5, 5, 3, -90, "#FFDE00") + star(10, 2, 1, -60, "#FFDE00") + star(12, 4, 1, -80, "#FFDE00") + star(12, 7, 1, -100, "#FFDE00") + star(10, 9, 1, -120, "#FFDE00"),
    es: '<rect width="30" height="20" fill="#AA151B"/><rect y="5" width="30" height="10" fill="#F1BF00"/>',
    fr: vs(["#0055A4", "#fff", "#EF4135"]),
    de: hs(["#000", "#DD0000", "#FFCE00"]),
    vn: '<rect width="30" height="20" fill="#DA251D"/>' + star(15, 10.6, 6, -90, "#FFFF00"),
    id: hs(["#CE1126", "#fff"]),
    br: '<rect width="30" height="20" fill="#009739"/><polygon points="15,2.2 27.4,10 15,17.8 2.6,10" fill="#FEDD00"/><circle cx="15" cy="10" r="4.6" fill="#012169"/><path d="M10.6 9.1q4.6-1.2 8.8 1.4" stroke="#fff" stroke-width=".7" fill="none"/>',
    th: '<rect width="30" height="20" fill="#A51931"/><rect y="3.33" width="30" height="13.34" fill="#F4F5F8"/><rect y="6.67" width="30" height="6.66" fill="#2D2A4A"/>',
    ru: hs(["#fff", "#0039A6", "#D52B1E"]),
    sa: '<rect width="30" height="20" fill="#006C35"/><path d="M8 7.2h14M9 8.6h12M10.5 10h9" stroke="#fff" stroke-width=".8" stroke-linecap="round"/><path d="M8.5 13.2h12.5l1.2-.7" stroke="#fff" stroke-width=".7" fill="none" stroke-linecap="round"/>'
  };
  function flag(k) { return '<svg viewBox="0 0 30 20" aria-hidden="true" focusable="false">' + FLAG[k] + "</svg>"; }

  /* ---------- 현재 언어 ---------- */
  var base = P.get("lang") === "en" ? "en" : "ko";
  var tl = P.get("tl");
  var cur = LANGS.filter(function (l) { return l[0] === tl; })[0] || (base === "en" ? LANGS[1] : LANGS[0]);
  var isMT = cur[0] !== "ko" && cur[0] !== "en";

  function clearCookie() {
    var h = location.hostname, ds = ["", h, "." + h, "." + h.replace(/^www\./, "")];
    ds.forEach(function (d) { document.cookie = "googtrans=; expires=Thu, 01 Jan 1970 00:00:00 GMT; path=/" + (d ? "; domain=" + d : ""); });
  }
  function go(code) {
    try { localStorage.setItem("kw_lang", code); } catch (e) {}
    var u = new URL(location.href);
    u.searchParams.delete("tl"); u.searchParams.delete("lang");
    clearCookie();
    if (code === "en") u.searchParams.set("lang", "en");
    else if (code !== "ko") { u.searchParams.set("lang", "en"); u.searchParams.set("tl", code); }
    location.href = u.href;
  }

  /* 2026-12-14: 공통 상단 국기 띠(GIPTR)와 연결 — 한국어·영어는 한류지금 자체 원문, 나머지 언어는 한국어 원문을 페이지 안에서 바로 번역 */
  window.__kwCur = cur[0];
  window.__kwGo = function (c) { if (c === 'ko' || c === 'en') { if (c !== cur[0]) go(c); return true; } if (isMT) { go('ko'); try { sessionStorage.setItem('kw_next', c); } catch (e) {} return true; } return false; };
  try { var nx = sessionStorage.getItem('kw_next'); if (nx && !isMT) { sessionStorage.removeItem('kw_next'); setTimeout(function () { if (window.GIPTR) window.GIPTR.go(nx); }, 1500); } } catch (e) {}

  /* ---------- 국기 줄 ---------- */
  var bar = $("kwFlags");
  if (bar) {
    bar.innerHTML = '<span class="fl-h notranslate" translate="no"><b aria-hidden="true">🌐</b> ' + (base === "ko" && !isMT ? "언어 선택" : "Language") + '</span><div class="fl-row" role="group" aria-label="Language / 언어">' +
      LANGS.map(function (l) {
        return '<button type="button" class="notranslate" translate="no" lang="' + l[0] + '" data-l="' + l[0] + '" aria-pressed="' + (l === cur) + '" title="' + l[1] + '">' + flag(l[2]) + "<span>" + l[1] + "</span></button>";
      }).join("") + "</div>" +
      (isMT ? '<p class="fl-note">Google ' + (cur[1]) + ' · auto translation — <button type="button" data-l="ko" class="notranslate" translate="no">원문(한국어)</button> <button type="button" data-l="en" class="notranslate" translate="no">English</button></p>' : "");
    bar.addEventListener("click", function (e) {
      var b = e.target.closest("button[data-l]");
      if (b && b.getAttribute("data-l") !== cur[0]) go(b.getAttribute("data-l"));
    });
  }

  /* ---------- 자동 번역(구글 웹사이트 번역기, 무료) ---------- */
  if (!isMT && /googtrans=/.test(document.cookie)) clearCookie();
  if (isMT) {
    document.cookie = "googtrans=/en/" + cur[0] + "; path=/";
    var g = document.createElement("div"); g.id = "gt_el"; g.hidden = true; document.body.appendChild(g);
    window.__kwGT = function () {
      try {
        new google.translate.TranslateElement({ pageLanguage: "en", includedLanguages: LANGS.slice(2).map(function (l) { return l[0]; }).join(","), autoDisplay: false }, "gt_el");
      } catch (e) {}
    };
    var s = document.createElement("script");
    s.src = "https://translate.google.com/translate_a/element.js?cb=__kwGT";
    s.async = true; document.head.appendChild(s);
    document.documentElement.setAttribute("data-mt", cur[0]);
    if (cur[0] === "ar") document.documentElement.setAttribute("dir", "rtl");
  }

  /* ---------- 환영 영상 무대 ---------- */
  var v = $("kwVid"), rail = $("kwRail"), cap = $("kwCap"), pp = $("kwPP");
  var idx = cur[3] ? cur[3] - 1 : 0, playing = true;
  function src(i) { return "v/kw" + ("0" + (i + 1)).slice(-2); }
  function langOf(i) { return LANGS.filter(function (l) { return l[3] === i + 1; })[0]; }
  function setClip(i, user) {
    idx = (i + 12) % 12;
    v.poster = src(idx) + ".jpg";
    v.src = src(idx) + ".mp4?v=sync3";
    if (playing) tryPlay();
    var l = langOf(idx);
    cap.innerHTML = '<span class="notranslate" translate="no" lang="' + l[0] + '">' + flag(l[2]) + " " + l[1] + "</span> · " + (base === "ko" && !isMT ? CLIP[idx][0] : CLIP[idx][1]) + ' <small>' + (idx + 1) + " / 12</small>";
    rail.querySelectorAll("button").forEach(function (b, j) { b.setAttribute("aria-current", j === idx ? "true" : "false"); });
    if (user) { var bt = rail.children[idx]; if (bt && bt.scrollIntoView) bt.scrollIntoView({ block: "nearest", inline: "center", behavior: "smooth" }); }
  }
  // 소리: 첫 화면은 영어 인사 영상을 소리와 함께 재생 시도 → 브라우저가 막으면 소리 없이 재생 + 「소리 켜기」
  var HAS_VOICE = true; // 음성 입힌 영상으로 바꾸면 true
  var snd = $("kwSnd"), mute = $("kwMute"), wantSound = HAS_VOICE;
  if (!HAS_VOICE) { if (snd) snd.remove(); if (mute) mute.remove(); snd = mute = null; }
  try { if (localStorage.getItem("kw_mute") === "1") wantSound = false; } catch (e) {}
  function showMute() { if (!HAS_VOICE) return; if (mute) { mute.textContent = v.muted ? "🔇" : "🔊"; mute.setAttribute("aria-pressed", String(!v.muted)); mute.setAttribute("aria-label", v.muted ? "Sound on" : "Sound off"); } if (snd) snd.hidden = !(v.muted && wantSound); }
  function tryPlay() {
    v.muted = !wantSound;
    if (!HAS_VOICE) { v.muted = true; }
    var p = v.play();
    if (p && p.catch) p.catch(function () { v.muted = true; showMute(); var q = v.play(); if (q && q.catch) q.catch(function () {}); });
    showMute();
  }
  function unmute() { wantSound = true; try { localStorage.removeItem("kw_mute"); } catch (e) {} v.muted = false; if (playing) v.play(); showMute(); }
  if (v) {
    if (snd) snd.addEventListener("click", unmute);
    if (mute) mute.addEventListener("click", function () {
      if (v.muted) unmute(); else { wantSound = false; v.muted = true; try { localStorage.setItem("kw_mute", "1"); } catch (e) {} showMute(); }
    });
    var first = function (e) { if (e.target.closest && e.target.closest("#kwMute,#kwSnd")) return; document.removeEventListener("pointerdown", first, true); document.removeEventListener("keydown", first, true); if (wantSound && v.muted) unmute(); };
    document.addEventListener("pointerdown", first, true); document.addEventListener("keydown", first, true);
    v.addEventListener("volumechange", showMute);
  }
  if (v && rail) {
    rail.innerHTML = LANGS.slice(1).map(function (l, i) {
      return '<button type="button" class="notranslate" translate="no" aria-label="' + l[1] + " · " + CLIP[i][1] + '"><img src="v/t' + ("0" + (i + 1)).slice(-2) + '.jpg" alt="" width="60" height="60" loading="lazy">' + flag(l[2]) + "</button>";
    }).join("");
    rail.addEventListener("click", function (e) {
      var b = e.target.closest("button"); if (!b) return;
      setClip([].indexOf.call(rail.children, b), true);
    });
    v.addEventListener("ended", function () { setClip(idx + 1); });
    pp.addEventListener("click", function () {
      playing = !playing;
      if (playing) v.play(); else v.pause();
      pp.setAttribute("aria-pressed", String(!playing));
      pp.textContent = playing ? "❚❚" : "▶";
      pp.setAttribute("aria-label", playing ? "Pause" : "Play");
    });
    setClip(idx);
  }

  /* ---------- 마스코트 '나래' 말풍선 ---------- */
  var say = $("kwSay");
  if (say) {
    say.setAttribute("lang", cur[0] === "ko" ? "en" : cur[0]);
    say.classList.add("notranslate"); say.setAttribute("translate", "no");
    say.textContent = cur[4];
  }

  /* ---------- 찾기 창 밑: 12개국 번역 + 목소리 안내 ---------- */
  var vg = $("kwVoice");
  if (vg) {
    var KO = base === "ko" && !isMT;
    var aud = null, onBtn = null;
    vg.innerHTML = "<h3>" + (KO ? "🌐 국기를 눌러 번역 · 🔊 그 나라 말로 안내" : "🌐 Tap a flag to translate · 🔊 listen in that language") +
      (base !== "ko" || isMT ? ' <button type="button" class="kback" data-tr="ko">한국어</button>' : "") + "</h3><div class=\"kw-vg\">" +
      LANGS.slice(1).map(function (l, i) {
        return '<div class="kw-vc" lang="' + l[0] + '"><span class="t" title="' + l[1] + '">' + flag(l[2]) + l[1] + '</span><span class="b">' +
          '<button type="button" data-say="' + i + '" aria-pressed="false" aria-label="' + l[1] + ' — ' + (KO ? "목소리 안내 듣기" : "listen") + '">🔊</button>' +
          '<button type="button" data-tr="' + l[0] + '" aria-label="' + l[1] + ' — ' + (KO ? "이 언어로 번역" : "translate") + '">🌐</button></span></div>';
      }).join("") + "</div>";
    vg.addEventListener("click", function (e) {
      var fl = e.target.closest(".kw-vc .t"); if (fl) { go(fl.parentNode.getAttribute("lang")); return; }
      var t = e.target.closest("button"); if (!t) return;
      if (t.hasAttribute("data-tr")) { go(t.getAttribute("data-tr")); return; }
      var i = +t.getAttribute("data-say");
      if (aud) { aud.pause(); if (onBtn) { onBtn.classList.remove("on"); onBtn.setAttribute("aria-pressed", "false"); } }
      if (onBtn === t) { onBtn = null; aud = null; return; }
      aud = new Audio("voice/kw" + ("0" + (i + 1)).slice(-2) + ".mp3"); onBtn = t;
      t.classList.add("on"); t.setAttribute("aria-pressed", "true");
      if (v) { wantSound = false; v.muted = true; showMute(); }
      aud.addEventListener("ended", function () { t.classList.remove("on"); t.setAttribute("aria-pressed", "false"); if (onBtn === t) { onBtn = null; aud = null; } });
      var p = aud.play(); if (p && p.catch) p.catch(function () {});
      if (v && rail) setClip(i, true);
    });
  }
  /* ---------- 마크 이야기 ---------- */
  var bb = $("kwBrandBtn"), bd = $("kwBrand");
  if (bb && bd && bd.showModal) {
    bb.addEventListener("click", function () { bd.showModal(); });
    $("kwBrandX").addEventListener("click", function () { bd.close(); });
    bd.addEventListener("click", function (e) { if (e.target === bd) bd.close(); });
  }
})();
