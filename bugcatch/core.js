/* 버그 퇴치 프로그램 점검 엔진 (2026-12-22)
   한 엔진을 세 곳에서 씁니다: ① 고객 무료 점검기(파일·붙여넣기) ② 즐겨찾기 버튼(열린 화면) ③ GIP 전체 홈 매일 점검(ops/bugcatch/scan.py)
   점검한 내용은 어디로도 보내지 않습니다. */
(function (W) {
  'use strict';
  var G = { 1: '급함', 2: '고침', 3: '다듬기' };
  function T(e) { return (e.textContent || '').replace(/\s+/g, ' ').trim(); }
  function at(e) { // 어디에 있는지 사람이 찾을 수 있게
    var s = '<' + e.tagName.toLowerCase() + (e.id ? ' id="' + e.id + '"' : '') + '>', t = (T(e) || e.getAttribute('src') || e.getAttribute('href') || e.getAttribute('name') || '').slice(0, 60);
    return s + (t ? ' ' + t : '');
  }
  function name(e) {
    var n = (e.getAttribute('aria-label') || e.getAttribute('title') || T(e) || e.value || '').trim();
    if (!n && e.getAttribute('aria-labelledby')) n = 'ref';
    if (!n) { var i = e.querySelector('img[alt],svg title,svg[aria-label],[aria-label]'); if (i) n = (i.getAttribute('alt') || i.getAttribute('aria-label') || T(i) || '').trim(); }
    return n;
  }
  function vis(D) { // 화면에 보이는 글만
    var out = [], w = D.createTreeWalker(D.body || D.documentElement, 4), n;
    while ((n = w.nextNode())) { var p = n.parentElement; if (p && !p.closest('script,style,noscript,template,code,pre,textarea,[data-bugskip]') && n.nodeValue.trim()) out.push([n.nodeValue, p]); }
    return out;
  }
  function $$(D, s) { return [].slice.call(D.querySelectorAll(s)); }
  function meta(D, s) { var m = D.querySelector(s); return m ? (m.getAttribute('content') || m.getAttribute('href') || '').trim() : ''; }
  var words = /\[object Object\]|\bundefined\b|\bNaN\b|\{\{[^}]*\}\}|\$\{[^}]*\}|<%[^%]*%>/;

  /* [번호, 등급, 묶음, 이름, 고치는 법, 검사 함수(D) → 찾은 자리 배열] */
  var C = [
    ['title', 1, '검색', '제목(title)이 없음', '<title>가게 이름 — 하는 일</title> 한 줄을 <head> 안에 넣으세요.', function (D) { var t = D.querySelector('head title, title'); return t && T(t) ? [] : ['<head>']; }],
    ['desc', 2, '검색', '검색 설명(description)이 없음', '<meta name="description" content="무엇을 하는 곳인지 80~120자"> 를 넣으세요.', function (D) { return meta(D, 'meta[name="description" i]') ? [] : ['<head>']; }],
    ['canon', 3, '검색', '대표 주소(canonical)가 없음', '<link rel="canonical" href="이 페이지 주소"> 를 넣으면 같은 내용이 여러 주소로 나뉘지 않습니다.', function (D) { return meta(D, 'link[rel="canonical"]') ? [] : ['<head>']; }],
    ['noindex', 2, '검색', '검색에 안 나오게 막혀 있음(noindex)', '검색에 나와야 하는 페이지라면 noindex 가 든 robots 줄을 지우세요.', function (D) { return /noindex/i.test(meta(D, 'meta[name="robots" i]')) ? ['<meta name="robots">'] : []; }],
    ['ld', 2, '검색', '구조화 자료(ld+json)가 깨짐', '쉼표·따옴표가 빠졌는지 보세요. 검색 엔진이 이 부분을 통째로 버립니다.', function (D) { return $$(D, 'script[type="application/ld+json"]').filter(function (s) { try { JSON.parse(s.textContent); return false; } catch (e) { return true; } }).map(function (s) { return s.textContent.trim().slice(0, 60); }); }],
    ['og', 3, '공유', '카톡·문자 공유 그림(og:image)이 없음', '<meta property="og:image" content="https://…/그림.png"> 를 넣으세요. 공유할 때 그림이 나옵니다.', function (D) { return meta(D, 'meta[property="og:image"]') ? [] : ['<head>']; }],
    ['icon', 3, '공유', '탭 아이콘(favicon)이 없음', '<link rel="icon" href="아이콘.png"> 를 넣으세요.', function (D) { return D.querySelector('link[rel~="icon"]') ? [] : ['<head>']; }],
    ['lang', 3, '기본', '언어 표시(lang)가 없음', '<html lang="ko"> 로 바꾸세요. 화면 읽기 프로그램과 번역이 제대로 됩니다.', function (D) { return D.documentElement.getAttribute('lang') ? [] : ['<html>']; }],
    ['charset', 1, '기본', '글자 방식(charset)이 없음', '<head> 맨 위에 <meta charset="utf-8"> 을 넣으세요. 없으면 한글이 깨질 수 있습니다.', function (D) { return D.querySelector('meta[charset],meta[http-equiv="Content-Type" i]') ? [] : ['<head>']; }],
    ['viewport', 1, '휴대폰', '휴대폰 화면 맞춤(viewport)이 없음', '<meta name="viewport" content="width=device-width,initial-scale=1"> 을 넣으세요. 없으면 휴대폰에서 글씨가 아주 작게 보입니다.', function (D) { return meta(D, 'meta[name="viewport" i]') ? [] : ['<head>']; }],
    ['h1', 2, '기본', '큰 제목(h1)이 없음', '페이지에서 가장 중요한 제목 하나를 <h1>으로 감싸세요.', function (D) { return D.querySelector('h1') ? [] : ['<body>']; }],
    ['h1n', 3, '기본', '큰 제목(h1)이 두 개 이상', '하나만 h1으로 두고 나머지는 h2로 바꾸세요.', function (D) { var h = $$(D, 'h1'); return h.length > 1 ? h.slice(1).map(at) : []; }],
    ['dupid', 2, '기능', '같은 이름표(id)가 두 번 쓰임', '두 번째 것의 id 를 다른 이름으로 바꾸세요. 버튼이 엉뚱한 곳을 움직이는 원인입니다.', function (D) { var m = {}, r = []; $$(D, '[id]').forEach(function (e) { if (e.closest('svg')) return; if (e.id && m[e.id]) r.push(at(e)); m[e.id] = 1; }); return r; }],
    ['alink', 2, '링크', '페이지 안 바로가기가 갈 곳이 없음', '# 뒤 이름과 같은 id 를 가진 구역이 있는지 보고 이름을 맞추세요.', function (D) { return $$(D, 'a[href^="#"]').filter(function (a) { var h = a.getAttribute('href').slice(1); if (!h || h === 'top' || /[=\/&]/.test(h)) return false; try { h = decodeURIComponent(h); } catch (e) {} return !D.getElementById(h) && !D.getElementsByName(h).length && !a.hasAttribute('onclick') && !Object.keys(a.dataset).length; }).map(at); }],
    ['elink', 2, '링크', '주소가 비어 있는 링크', '갈 주소를 넣거나, 누르면 일을 하는 버튼이면 <a> 대신 <button>을 쓰세요.', function (D) { return $$(D, 'a').filter(function (a) { var h = a.getAttribute('href'); return h !== null && !h.trim() && !a.hasAttribute('onclick'); }).map(at); }],
    ['local', 1, '링크', '내 컴퓨터 주소가 들어 있음', 'file:///, C:\\, localhost 로 시작하는 주소는 손님 화면에서 열리지 않습니다. 홈페이지에 올린 주소로 바꾸세요.', function (D) { return $$(D, '[src],[href]').filter(function (e) { return /^(file:|[a-z]:[\\\/]|https?:\/\/(localhost|127\.0\.0\.1))/i.test(e.getAttribute('src') || e.getAttribute('href') || ''); }).map(at); }],
    ['mixed', 1, '보안', '자물쇠를 깨는 http 자료', '그림·스크립트 주소를 http:// 에서 https:// 로 바꾸세요. 브라우저가 막아 화면이 비어 보입니다.', function (D) { return $$(D, 'img[src^="http:"],script[src^="http:"],iframe[src^="http:"],link[rel="stylesheet"][href^="http:"],video[src^="http:"],audio[src^="http:"],source[src^="http:"]').map(at); }],
    ['httplink', 3, '보안', 'http:// 로 거는 링크', '그 사이트가 https 를 지원하면 https:// 로 바꾸세요.', function (D) { return $$(D, 'a[href^="http:"]').map(at); }],
    ['blank', 3, '보안', '새 창 링크에 안전 표시(noopener)가 없음', 'target="_blank" 옆에 rel="noopener" 를 넣으세요.', function (D) { return $$(D, 'a[target="_blank"]').filter(function (a) { return !/noopener|noreferrer/.test(a.getAttribute('rel') || '') && /^(https?:)?\/\//.test(a.getAttribute('href') || ''); }).map(at); }],
    ['secret', 1, '보안', '비밀 열쇠로 보이는 글자가 노출됨', '소스에 적힌 열쇠는 누구나 볼 수 있습니다. 바로 지우고 발급한 곳에서 새 열쇠로 바꾸세요.', function (D) { var h = $$(D, 'script:not([src])').map(function (s) { return s.textContent; }).join('\n'), m = h.match(/\b(sk_live_[A-Za-z0-9]{8,}|live_sk_[A-Za-z0-9]{8,}|sk-(?:ant|proj)-[A-Za-z0-9_-]{16,}|AKIA[0-9A-Z]{16}|gh[pousr]_[A-Za-z0-9]{30,}|-----BEGIN [A-Z ]*PRIVATE KEY)/); return m ? [m[1].slice(0, 8) + '… (뒷부분은 가렸습니다)'] : []; }],
    ['alt', 3, '접근성', '그림 설명(alt)이 없음', '<img alt="무엇을 보여 주는 그림인지"> 를 넣고, 꾸밈용이면 alt="" 로 두세요.', function (D) { return $$(D, 'img:not([alt])').map(at); }],
    ['noname', 2, '접근성', '이름 없는 버튼·링크', '아이콘만 있는 버튼에는 aria-label="닫기" 처럼 하는 일을 적으세요.', function (D) { return $$(D, 'button,a[href]').filter(function (e) { return !name(e) && !e.closest('[aria-hidden="true"],[hidden]') && e.getAttribute('tabindex') !== '-1'; }).map(at); }],
    ['label', 2, '접근성', '무엇을 넣는 칸인지 이름이 없는 입력칸', '<label for="칸 id"> 를 붙이거나 aria-label 을 넣으세요.', function (D) { return $$(D, 'input,select,textarea').filter(function (e) { if (/^(hidden|submit|button|reset|image)$/i.test(e.type) || e.closest('[hidden],[aria-hidden="true"]')) return false; if (e.getAttribute('aria-label') || e.getAttribute('aria-labelledby') || e.title || e.placeholder || e.closest('label')) return false; return !(e.id && $$(D, 'label[for]').some(function (l) { return l.htmlFor === e.id; })); }).map(at); }],
    ['code', 1, '글자', '손님에게 코드가 그대로 보임', '값이 비었을 때 보이는 글자입니다. 해당 자리의 자료 이름과 빈 값 처리를 확인하세요.', function (D) { return vis(D).filter(function (x) { return words.test(x[0]); }).map(function (x) { return x[0].trim().slice(0, 70); }); }],
    ['moji', 1, '글자', '깨진 글자가 있음', '파일을 UTF-8 로 다시 저장하고 깨진 글자를 고쳐 쓰세요.', function (D) { return vis(D).filter(function (x) { return x[0].indexOf('\ufffd') >= 0; }).map(function (x) { return x[0].trim().slice(0, 70); }); }],
    ['lorem', 2, '글자', '견본 글이 남아 있음', '홈페이지 틀에 딸려 온 견본 문구입니다. 실제 내용으로 바꾸거나 지우세요.', function (D) { return vis(D).filter(function (x) { return /lorem ipsum|여기에 (텍스트|내용|글)을? ?(입력|넣)|샘플 ?텍스트|your text here/i.test(x[0]); }).map(function (x) { return x[0].trim().slice(0, 70); }); }],
    ['tel', 2, '연락', '전화 링크 번호가 잘못됨', 'href="tel:0212345678" 처럼 숫자만(8~12자리) 넣으세요.', function (D) { return $$(D, 'a[href^="tel:" i]').filter(function (a) { var n = a.getAttribute('href').slice(4).replace(/[-+.\s()]/g, ''); return !/^\d{3,13}$/.test(n); }).map(at); }],
    ['mail', 2, '연락', '이메일 링크 주소가 잘못됨', 'href="mailto:이름@회사주소" 모양인지 보세요.', function (D) { return $$(D, 'a[href^="mailto:" i]').filter(function (a) { var n = a.getAttribute('href').slice(7).split('?')[0]; try { n = decodeURIComponent(n); } catch (e) {} return n && !/^[^@\s]+@[^@\s]+\.[^@\s]{2,}$/.test(n) || (!n && !/[?&](body|subject)=/i.test(a.getAttribute('href'))); }).map(at); }],
    ['js', 1, '기능', '스크립트 문법 오류', '이 스크립트는 통째로 멈춥니다. 괄호와 따옴표 짝을 확인하세요.', function (D) { return $$(D, 'script:not([src])').map(function (s) { var t = (s.getAttribute('type') || '').toLowerCase(); if (t && !/javascript|ecmascript/.test(t)) return ''; try { new Function(s.textContent); } catch (e) { if (e instanceof SyntaxError && !/Illegal return/.test(e.message)) return e.message + ' — ' + s.textContent.trim().slice(0, 50); } return ''; }).filter(Boolean); }],
    ['form', 2, '기능', '보내기 단추가 없는 신청 양식', '<button type="submit">신청하기</button> 가 있는지 보세요.', function (D) { return $$(D, 'form').filter(function (f) { return (f.getAttribute('action') || '').trim() && f.querySelector('input:not([type="hidden"]),textarea,select') && !f.querySelector('button,input[type="submit"],input[type="image"],input[type="button"]'); }).map(at); }]
  ];
  /* 화면이 열려 있을 때만 볼 수 있는 것 */
  function shown(e) { var r = e.getBoundingClientRect(); return r.width > 0 && r.height > 0 && getComputedStyle(e).visibility !== 'hidden'; }
  var L = [
    ['img', 1, '화면', '안 나오는 그림', '그림 주소와 파일 이름(대문자·소문자)을 확인하고 다시 올리세요.', function (D) { return $$(D, 'img').filter(function (i) { return i.getAttribute('src') && i.complete && !i.naturalWidth && !/^data:/.test(i.src); }).map(at); }],
    ['over', 2, '휴대폰', '화면이 옆으로 밀림', '이 요소의 너비를 max-width:100% 로 묶거나 표를 스크롤 상자에 넣으세요.', function (D) { var E = D.documentElement, w = E.clientWidth; if (Math.max(E.scrollWidth, 0) <= w + 2) return []; var r = $$(D, 'body *').filter(function (e) { if (!shown(e)) return false; var b = e.getBoundingClientRect(); if (b.right <= w + 2) return false; for (var p = e.parentElement; p && p !== D.body; p = p.parentElement) if (/(auto|scroll|hidden|clip)/.test(getComputedStyle(p).overflowX)) return false; return getComputedStyle(e).position !== 'fixed'; }).slice(0, 5).map(at); return r.length ? r : ['화면 너비 ' + w + ' → 내용 너비 ' + E.scrollWidth]; }],
    ['tiny', 3, '휴대폰', '읽기 어려운 작은 글씨(11픽셀 미만)', '본문은 16픽셀, 작은 안내도 12픽셀 이상으로 키우세요.', function (D) { var s = [], seen = []; vis(D).forEach(function (x) { if (seen.indexOf(x[1]) < 0 && !x[1].closest('svg') && x[0].trim().length > 3 && shown(x[1]) && parseFloat(getComputedStyle(x[1]).fontSize) < 11) { seen.push(x[1]); s.push(at(x[1])); } }); return s; }]
  ];
  function run(list, D) {
    var out = [];
    list.forEach(function (c) { var r; try { r = c[5](D); } catch (e) { return; } if (r && r.length) out.push({ id: c[0], g: c[1], gn: G[c[1]], k: c[2], n: c[3], fix: c[4], c: r.length, w: r.slice(0, 8) }); });
    return out;
  }
  function scan(D, live) { return run(C, D).concat(live ? run(L, D) : []).sort(function (a, b) { return a.g - b.g || b.c - a.c; }); }
  function text(R, title) {
    var s = '버그 퇴치 프로그램 점검표\n대상: ' + (title || '-') + '\n점검일: ' + new Date().toLocaleString('ko-KR') + '\n찾은 문제: ' + R.length + '가지\n';
    R.forEach(function (r, i) { s += '\n' + (i + 1) + '. [' + r.gn + '] ' + r.n + ' (' + r.c + '곳)\n   고치는 법: ' + r.fix + '\n' + r.w.map(function (w) { return '   - ' + w; }).join('\n') + '\n'; });
    return s + '\n자동 점검은 코드와 화면에서 드러나는 문제를 찾습니다. 결제·로그인·접수 같은 실제 동작은 직접 눌러 확인하세요.\nGIP 버그 퇴치 프로그램 · https://www.gipax.kr/bugcatch/\n';
  }
  W.GIPBug = { scan: scan, text: text, n: C.length, live: L.length, list: C.concat(L).map(function (c) { return { id: c[0], g: c[1], k: c[2], n: c[3], fix: c[4] }; }) };
})(typeof window !== 'undefined' ? window : this);
