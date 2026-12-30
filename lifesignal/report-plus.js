/* 삶의 신호 · 리포트 플러스 v1 (2026-12-15)
   - 가격대별 리포트 차별화(6단계) + 다시 오고 싶게 만드는 12가지 장치
   - 조사: 이용자 평점 상위 서비스의 '구성 방식'만 참고(연간 전략·12개월 액션 캘린더·개운 루틴, 월별 상세·인연 시기, 매일 갱신·운세 캘린더)
     문장·데이터는 베끼지 않고, 고객 생년월일로 만세력 일진을 직접 계산해 삶의 신호 규칙 엔진 문장으로 새로 씁니다.
   - 모든 점수는 전통 명리 규칙(일간 오행 관계·육합·육충)에 따른 참고용이며 의료·투자·법률 판단을 대신하지 않습니다. */
(function () {
  'use strict';
  var D = document, LS =(function(){try{return window.localStorage}catch(e){return{getItem:function(){return null},setItem:function(){},removeItem:function(){}}}})();
  function get(k, d) { try { var v = LS.getItem(k); return v ? JSON.parse(v) : d; } catch (e) { return d; } }
  function set(k, v) { try { LS.setItem(k, JSON.stringify(v)); } catch (e) {} }
  function esc(x) { return String(x).replace(/[&<>"]/g, function (c) { return { '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;' }[c]; }); }
  function pad(n) { return (n < 10 ? '0' : '') + n; }
  function kst() { return new Date(Date.now() + 9 * 3600e3); }
  function ymd(d) { return d.getUTCFullYear() + '-' + pad(d.getUTCMonth() + 1) + '-' + pad(d.getUTCDate()); }

  /* ---------- 만세력 라이브러리 ---------- */
  var libP = null;
  function lib() {
    if (window.Solar) return Promise.resolve();
    return libP || (libP = new Promise(function (ok, no) { var s = D.createElement('script'); s.src = 'lunar.min.js'; s.onload = ok; s.onerror = no; D.head.appendChild(s); }));
  }
  var STEM_EL = { '甲': '목', '乙': '목', '丙': '화', '丁': '화', '戊': '토', '己': '토', '庚': '금', '辛': '금', '壬': '수', '癸': '수' };
  var GEN = { '목': '화', '화': '토', '토': '금', '금': '수', '수': '목' }, CTL = { '목': '토', '토': '수', '수': '화', '화': '금', '금': '목' };
  var CHONG = ['子午', '丑未', '寅申', '卯酉', '辰戌', '巳亥'], HAP = ['子丑', '寅亥', '卯戌', '辰酉', '巳申', '午未'];
  var HANGUL = { '甲': '갑', '乙': '을', '丙': '병', '丁': '정', '戊': '무', '己': '기', '庚': '경', '辛': '신', '壬': '임', '癸': '계', '子': '자', '丑': '축', '寅': '인', '卯': '묘', '辰': '진', '巳': '사', '午': '오', '未': '미', '申': '신', '酉': '유', '戌': '술', '亥': '해' };
  function hg(gz) { return gz.split('').map(function (c) { return HANGUL[c] || c; }).join(''); }
  function pair(a, b, L) { return L.indexOf(a + b) >= 0 || L.indexOf(b + a) >= 0; }
  function rel(dmEl, el) { if (dmEl === el) return '비겁'; if (GEN[dmEl] === el) return '식상'; if (CTL[dmEl] === el) return '재성'; if (CTL[el] === dmEl) return '관성'; return '인성'; }
  var BASE = { '인성': 80, '재성': 79, '식상': 75, '비겁': 71, '관성': 69 };
  var LUCK_EL = { '목': ['초록', '동쪽', 3], '화': ['빨강', '남쪽', 7], '토': ['황토색', '가운데', 5], '금': ['흰색', '서쪽', 9], '수': ['검정·남색', '북쪽', 1] };

  /* ---------- 삶의 신호 문장 DB(자체 집필) — 관계 5 × 분야 4 ---------- */
  var TXT = {
    '인성': { k: '배움·도움의 신호', 일: '자료를 모으고 배우는 일에 힘이 실립니다. 결정은 조언을 한 번 더 듣고 내리세요.', 돈: '큰 지출보다 공부·자격·건강에 쓰는 돈이 오래 남습니다.', 관계: '윗사람·선배의 도움이 들어옵니다. 먼저 안부를 전해 보세요.', 몸: '잠을 충분히 자면 회복이 빠릅니다. 늦은 밤 화면을 줄이세요.' },
    '재성': { k: '수확·성과의 신호', 일: '미뤄 둔 정산·계약·영업을 마무리하기 좋습니다. 숫자를 먼저 확인하세요.', 돈: '들어올 돈을 챙기기 좋은 흐름입니다. 다만 충동 지출은 하루 미루세요.', 관계: '실속 있는 만남이 많습니다. 약속은 구체적으로 잡으세요.', 몸: '바쁘게 움직이는 만큼 끼니를 거르지 마세요.' },
    '식상': { k: '표현·창작의 신호', 일: '아이디어를 말하고 쓰는 일이 잘 풀립니다. 기획서·글·발표에 쓰세요.', 돈: '재능을 돈으로 바꾸는 시도(부업·판매)를 작게 시험해 보기 좋습니다.', 관계: '말이 술술 나오는 날이라 실수도 말에서 납니다. 한 박자 쉬고 답하세요.', 몸: '에너지가 밖으로 많이 나갑니다. 물을 자주 마시세요.' },
    '비겁': { k: '자립·추진의 신호', 일: '혼자 밀고 나가는 힘이 큽니다. 팀 일은 역할을 먼저 나누세요.', 돈: '돈이 나가기 쉬운 흐름입니다. 보증·빌려주기는 피하세요.', 관계: '친구·동료와 경쟁이 생길 수 있습니다. 비교 대신 협력을 고르세요.', 몸: '운동하기 좋은 날입니다. 땀을 내면 머리가 맑아집니다.' },
    '관성': { k: '책임·평가의 신호', 일: '규칙과 마감을 지키면 인정받습니다. 서류·약속 시간을 다시 확인하세요.', 돈: '세금·공과금·벌금처럼 꼭 내야 할 돈을 먼저 정리하세요.', 관계: '말 한마디가 평가로 이어집니다. 감정보다 사실로 대화하세요.', 몸: '긴장이 쌓이기 쉽습니다. 어깨·목을 자주 풀어 주세요.' }
  };
  var RISK = { '비겁': '돈을 빌려주거나 함께 투자하자는 제안', '관성': '마감·서류·법규 실수', '식상': '말실수와 SNS 글', '재성': '충동 구매와 무리한 확장', '인성': '생각만 하고 실행을 미루는 버릇' };
  var ROUTINE = { '목': '아침 10분 걷기·초록 식물 돌보기', '화': '햇볕 쬐기·하루 한 번 크게 웃기', '토': '정리 정돈·제때 식사', '금': '물건 버리기·호흡 3분', '수': '물 2리터·잠자리 30분 일찍' };

  /* ---------- 고객 프로필 ---------- */
  function profile() {
    var p = get('salmui_profile', null), c = get('chilsung_input', null);
    var date = (p && p.date) || (c && c.d) || ''; if (!/^\d{4}-\d{2}-\d{2}$/.test(date)) return null;
    return { name: (p && p.name) || (c && c.n) || '', date: date, cal: (p && p.cal) || 'S', g: (p && p.g) || (c && c.g) || 'F' };
  }
  function natal(p) {
    var a = p.date.split('-').map(Number), so;
    try { so = p.cal === 'S' ? window.Solar.fromYmdHms(a[0], a[1], a[2], 12, 0, 0) : window.Lunar.fromYmd(a[0], p.cal === 'LL' ? -a[1] : a[1], a[2]).getSolar(); } catch (e) { so = window.Solar.fromYmdHms(a[0], a[1], a[2], 12, 0, 0); }
    var ec = window.Solar.fromYmdHms(so.getYear(), so.getMonth(), so.getDay(), 12, 0, 0).getLunar().getEightChar();
    return { ec: ec, dm: ec.getDayGan(), dmEl: STEM_EL[ec.getDayGan()], dz: ec.getDayZhi(), y: so.getYear() };
  }
  function day(n, d) {
    var L = window.Solar.fromYmd(d.getUTCFullYear(), d.getUTCMonth() + 1, d.getUTCDate()).getLunar();
    var gz = L.getDayInGanZhi(), r = rel(n.dmEl, STEM_EL[gz[0]]), s = BASE[r], tag = '';
    if (pair(gz[1], n.dz, HAP)) { s += 10; tag = '합'; } if (pair(gz[1], n.dz, CHONG)) { s -= 16; tag = '충'; }
    s = Math.max(42, Math.min(97, s));
    return { d: new Date(d.getTime()), gz: gz, r: r, s: s, tag: tag };
  }
  function month(n, y, m) {
    var gz = window.Solar.fromYmd(y, m, 15).getLunar().getMonthInGanZhiExact(), r = rel(n.dmEl, STEM_EL[gz[0]]), s = BASE[r];
    if (pair(gz[1], n.dz, HAP)) s += 8; if (pair(gz[1], n.dz, CHONG)) s -= 12;
    return { y: y, m: m, gz: gz, r: r, s: Math.max(45, Math.min(95, s)) };
  }

  /* ---------- 가격대 10단계 (2026-12-20 7→10) ---------- */
  var TIERS = [
    { id: 't0', n: '무료 체험', p: '0원', pg: '화면 1장', inc: ['오늘의 신호 점수', '3일 미리보기 달력', '오늘의 행운 미션'], next: 't1' },
    { id: 't1', n: '영역별 정밀 리포트', p: '1,000원', pg: 'A4 3쪽', inc: ['2027 영역 1개 정밀 풀이', '7일 신호 달력', '행운 미션 7일', '질문 노트'], next: 't3' },
    { id: 't2', n: '꿈 해몽 정밀 풀이', p: '3,000원', pg: 'A4 3쪽', inc: ['상징별 풀이·감정 해석', '7일 신호 달력', '꿈 기록장(재방문 비교)', '질문 노트'], next: 't3' },
    { id: 't3', n: '2027 토정비결', p: '5,000원', pg: 'A4 8쪽', inc: ['괘 풀이·월별 시', '30일 신호 달력', '30일 개운 실천표', '이번 주 핵심 3일'], next: 't4' },
    { id: 't4', n: '이달의 띠 종합', p: '10,000원', pg: 'A4 12쪽', inc: ['30일 신호 달력', '30일 개운 실천표', '이번 주 핵심 3일', '다음 달 미리보기', '매월 1일 새 달 갱신'], next: 't5' },
    { id: 't7', n: '시험·합격운 리포트', p: '30,000원(정가 60,000원)', pg: '맞춤 리포트', inc: ['합격에 유리한 시기', '나에게 맞는 공부 리듬', '면접·시험 길일', '30일 신호 달력'], next: 't5' },
    { id: 't8', n: 'AI 도사 음성 상담 30분권', p: '30,000원(정가 60,000원)', pg: '상담 30분', inc: ['원하는 도사 선택', '음성·채팅 상담 30분', '상담 요약 리포트', '질문 노트 연결'], next: 't5' },
    { id: 't5', n: '평생 종합 사주 마스터', p: '39,900원(정가 79,600원)', pg: 'A4 40쪽', inc: ['원국·격국·용신·대운 전체', '12개월 액션 캘린더', '반복 실수·개운 루틴', '30일 실천표', '가족·친구 궁합 초대'], next: 't6' },
    { id: 't9', n: '궁합 정밀 리포트(2인)', p: '49,900원(정가 99,800원)', pg: '2인 리포트', inc: ['일주·오행·합충 궁합 점수', '갈등 포인트와 푸는 법', '관계 처방', '두 사람 길일 맞추기'], next: 't6' },
    { id: 't6', n: '종합사주 100쪽 리포트', p: '99,000원', pg: 'A5 100쪽', inc: ['20장 전체 집필', '12개월 액션 캘린더', '10년 대운 행동 계획', '반복 실수·개운 루틴', '도사 질문권 3회', '분기마다 갱신본'], next: null }
  ];
  function tierOf(text) {
    if (/99,000|100쪽/.test(text)) return 't6';
    if (/49,900|궁합 정밀/.test(text)) return 't9';
    if (/음성 상담|30분권/.test(text)) return 't8';
    if (/합격운|시험·합격/.test(text)) return 't7';
    if (/39,900|평생 종합|79,600|종합 사주 리포트|사주 마스터/.test(text)) return 't5';
    if (/10,000원|이달의 띠|이달의 운세/.test(text)) return 't4';
    if (/5,000원|토정비결/.test(text)) return 't3';
    if (/3,000원|꿈 해몽|꿈 종합/.test(text)) return 't2';
    if (/1,000원|정밀 리포트|정밀 운세/.test(text)) return 't1';
    return 't0';
  }
  function T(id) { for (var i = 0; i < TIERS.length; i++) if (TIERS[i].id === id) return TIERS[i]; return TIERS[0]; }

  /* ---------- 블록 만들기 ---------- */
  var WD = ['일', '월', '화', '수', '목', '금', '토'];
  function calHTML(n, days) {
    var t = kst(), h = '<div class="rp-cal">';
    for (var i = 0; i < days; i++) { var x = day(n, new Date(Date.UTC(t.getUTCFullYear(), t.getUTCMonth(), t.getUTCDate() + i))), cls = x.s >= 85 ? 'g' : x.s < 60 ? 'w' : '';
      h += '<div class="' + cls + '" title="' + esc(TXT[x.r].k) + '"><small>' + (x.d.getUTCMonth() + 1) + '/' + x.d.getUTCDate() + ' ' + WD[x.d.getUTCDay()] + '</small><b>' + x.s + '</b><i>' + hg(x.gz) + (x.tag ? '·' + x.tag : '') + '</i></div>'; }
    return h + '</div><p class="rp-n">초록=길일(85점 이상) · 분홍=주의일(60점 미만). 일진과 내 일간의 오행 관계, 육합·육충으로 매긴 참고 점수입니다.</p>';
  }
  function top3(n) {
    var t = kst(), L = [];
    for (var i = 0; i < 7; i++) L.push(day(n, new Date(Date.UTC(t.getUTCFullYear(), t.getUTCMonth(), t.getUTCDate() + i))));
    L.sort(function (a, b) { return b.s - a.s; });
    return '<ol class="rp-l">' + L.slice(0, 3).map(function (x) { return '<li><b>' + (x.d.getUTCMonth() + 1) + '월 ' + x.d.getUTCDate() + '일(' + WD[x.d.getUTCDay()] + ') ' + x.s + '점</b> — ' + esc(TXT[x.r].k) + ': ' + esc(TXT[x.r].일) + '</li>'; }).join('') + '</ol>';
  }
  function mission(n) {
    var x = day(n, kst()), e = STEM_EL[x.gz[0]], lk = LUCK_EL[n.dmEl];
    return '<p><b>오늘(' + hg(x.gz) + '일) ' + esc(TXT[x.r].k) + '</b> · ' + esc(TXT[x.r].일) + '</p><p>행운 색 <b>' + lk[0] + '</b> · 방향 <b>' + lk[1] + '</b> · 숫자 <b>' + lk[2] + '</b> · 오늘의 한 가지: ' + esc(TXT[x.r].관계) + '</p>';
  }
  function checklist(n, key) {
    var mk = 'rp_chk_' + key + '_' + ymd(kst()).slice(0, 7), done = get(mk, {}), r = ROUTINE[n.dmEl];
    var items = [r.split('·')[0], r.split('·')[1] || '감사 일기 한 줄', '오늘의 신호 확인하기', '미뤄 둔 연락 1건', '지출 기록 1줄', '스트레칭 5분'];
    var c = 0; items.forEach(function (_, i) { if (done[i]) c++; });
    return '<div class="rp-chk" data-k="' + mk + '">' + items.map(function (t, i) { return '<label><input type="checkbox" data-i="' + i + '"' + (done[i] ? ' checked' : '') + '> ' + esc(t) + '</label>'; }).join('') + '</div><p class="rp-n">이번 달 실천 ' + c + '/' + items.length + ' — 이 기기에 저장되며 매달 1일 새 실천표가 열립니다.</p>';
  }
  function months12(n) {
    var t = kst(), y = t.getUTCFullYear(), m = t.getUTCMonth() + 1, h = '<div class="rp-12">';
    for (var i = 0; i < 12; i++) { var mm = (m - 1 + i) % 12 + 1, yy = y + Math.floor((m - 1 + i) / 12), x = month(n, yy, mm), tx = TXT[x.r];
      h += '<div class="' + (x.s >= 84 ? 'g' : x.s < 62 ? 'w' : '') + '"><b>' + yy + '.' + mm + ' · ' + x.s + '점</b><small>' + hg(x.gz) + '월 · ' + esc(tx.k) + '</small><p>일: ' + esc(tx.일) + '<br>돈: ' + esc(tx.돈) + '<br>관계: ' + esc(tx.관계) + '</p></div>'; }
    return h + '</div>';
  }
  function daeun(n, g) {
    try {
      var yun = n.ec.getYun(g === 'M' ? 1 : 0), L = yun.getDaYun(), h = '<ol class="rp-l">';
      for (var i = 1; i < Math.min(L.length, 9); i++) { var d = L[i], gz = d.getGanZhi(), r = rel(n.dmEl, STEM_EL[gz[0]]);
        h += '<li><b>' + d.getStartAge() + '~' + d.getEndAge() + '세 ' + hg(gz) + ' 대운 · ' + esc(TXT[r].k) + '</b> — ' + esc(TXT[r].일) + ' 조심할 것: ' + esc(RISK[r]) + '.</li>'; }
      return h + '</ol>';
    } catch (e) { return '<p>대운 계산은 태어난 시간을 넣으면 더 정확해집니다.</p>'; }
  }
  function riskRoutine(n) {
    var cnt = {}; for (var i = 0; i < 30; i++) { var t = kst(), x = day(n, new Date(Date.UTC(t.getUTCFullYear(), t.getUTCMonth(), t.getUTCDate() + i))); cnt[x.r] = (cnt[x.r] || 0) + 1; }
    var top = Object.keys(cnt).sort(function (a, b) { return cnt[b] - cnt[a]; })[0];
    return '<p><b>앞으로 30일 가장 자주 오는 신호: ' + esc(TXT[top].k) + '</b>(' + cnt[top] + '일). 반복되기 쉬운 실수는 <b>' + esc(RISK[top]) + '</b>입니다.</p><p>내 일간(' + hg(n.dm) + ', ' + n.dmEl + ')에 맞는 개운 루틴: <b>' + esc(ROUTINE[n.dmEl]) + '</b>. 몸 관리: ' + esc(TXT[top].몸) + '</p>';
  }
  function notes() {
    var L = get('rp_notes', []);
    return '<div class="rp-note"><textarea rows="2" placeholder="리포트를 읽고 궁금한 점을 적어 두세요. 다음 방문 때 AI 도사 상담으로 이어 물어볼 수 있습니다." aria-label="질문 노트"></textarea><button type="button" class="btn ghost rp-ns">질문 저장</button><ul>' + L.slice(0, 5).map(function (x) { return '<li>' + esc(x.t) + ' <small>(' + x.d + ')</small></li>'; }).join('') + '</ul></div>';
  }
  function nextMonth(n) {
    var t = kst(), y = t.getUTCFullYear(), m = t.getUTCMonth() + 2; if (m > 12) { m = 1; y++; }
    var x = month(n, y, m), left = Math.ceil((Date.UTC(y, m - 1, 1) - Date.UTC(t.getUTCFullYear(), t.getUTCMonth(), t.getUTCDate())) / 864e5);
    return '<p><b>' + y + '년 ' + m + '월 미리보기 · ' + x.s + '점 · ' + esc(TXT[x.r].k) + '</b> — ' + esc(TXT[x.r].돈) + '</p><p class="rp-n">D-' + left + ' · 새 달 1일에 이 자리에서 다음 달 전체 풀이가 열립니다.</p>';
  }
  function invite() {
    var u = location.origin + location.pathname + '#home';
    return '<p>가족·친구의 생년월일로 궁합을 함께 보면 서로의 길일을 맞출 수 있습니다.</p><button type="button" class="btn ghost rp-inv" data-u="' + esc(u) + '">궁합 초대 링크 복사</button>';
  }
  function upgrade(tid) {
    var t = T(tid), nx = t.next && T(t.next); if (!nx) return '<p class="rp-n">최상위 리포트입니다. 분기마다 갱신본을 보내 드립니다(결제 연결 후).</p>';
    return '<p class="rp-n">다음 단계 <b>' + esc(nx.n) + ' · ' + esc(nx.p) + '</b>: ' + esc(nx.inc.slice(0, 3).join(' · ')) + ' — <a href="#shop">비교해 보기</a></p>';
  }
  function box(title, body) { return '<section class="rp-b"><h4>' + title + '</h4>' + body + '</section>'; }

  function build(tid, n, p) {
    var h = '<div class="rp-plus" data-tier="' + tid + '"><p class="rp-k">리포트 플러스 · ' + esc(T(tid).n) + ' 전용 구성 · ' + hg(n.dm) + '(' + n.dmEl + ') 일간 기준</p>';
    h += box('① 오늘의 행운 미션', mission(n));
    if (tid === 't0') h += box('② 3일 미리보기 달력', calHTML(n, 3));
    if (tid === 't1' || tid === 't2') h += box('② 7일 신호 달력', calHTML(n, 7));
    if (tid >= 't3') h += box('② 30일 신호 달력', calHTML(n, 30)) + box('③ 이번 주 핵심 3일', top3(n)) + box('④ 이번 달 개운 실천표', checklist(n, tid));
    if (tid >= 't4') h += box('⑤ 다음 달 미리보기', nextMonth(n));
    if (tid >= 't5') h += box('⑥ 12개월 액션 캘린더', months12(n)) + box('⑦ 반복 실수와 개운 루틴', riskRoutine(n)) + box('⑧ 가족·친구 궁합 초대', invite());
    if (tid === 't6') h += box('⑨ 10년 대운 행동 계획', daeun(n, p.g)) + box('⑩ 도사 질문권 3회', '<p>리포트를 읽고 생긴 질문 3개를 AI 도사 상담에서 이어서 물어볼 수 있습니다. <a href="#consult">상담 열기</a></p>');
    if (tid !== 't5' && tid !== 't6') h += box('질문 노트', notes());
    h += upgrade(tid) + '<p class="rp-n">AI가 생성한 참고용 콘텐츠입니다. 의료·투자·법률 판단은 전문가와 상의하세요.</p></div>';
    return h;
  }

  /* ---------- 리포트 화면에 붙이기 ---------- */
  function attach(rep) {
    if (!rep || rep.dataset.rp) return; var host = rep.closest('#sheet') || rep.parentNode; if (!host) return;
    var p = profile(); rep.dataset.rp = '1';
    var label = ((host.innerText || '') + ' ' + (rep.innerText || '')).slice(0, 600), tid = tierOf(label);
    var holder = D.createElement('div'); holder.className = 'rp-wrap'; rep.parentNode.insertBefore(holder, rep.nextSibling);
    if (!p) { holder.innerHTML = '<div class="rp-plus"><p class="rp-k">리포트 플러스</p><p>생년월일을 한 번 입력하면 이 리포트에 30일 길일 달력·실천표·12개월 캘린더가 함께 붙습니다. <a href="#home">무료 사주 입력</a></p></div>'; return; }
    lib().then(function () { try { var n = natal(p); holder.innerHTML = build(tid, n, p); set('rp_last_tier', tid); } catch (e) { holder.innerHTML = ''; } }).catch(function () {});
  }
  function scan(root) { [].forEach.call((root || D).querySelectorAll ? (root || D).querySelectorAll('#sheet .report, #drDone .report, #p1Done .report, #tjDone .report, #dmDone .report, #f100Done .report') : [], attach); }

  /* ---------- 첫 화면: 가격대 비교 + 12가지 장치 + 출석 도장 ---------- */
  var TWELVE = [
    ['오늘의 신호 출석 도장', '하루 한 번 누르면 연속 출석 일수가 쌓입니다'], ['30일 신호 달력', '내 일간과 일진으로 계산한 길일·주의일'], ['오늘의 행운 미션', '색·방향·숫자와 오늘 할 한 가지'],
    ['이번 주 핵심 3일', '중요한 약속을 잡기 좋은 날 3개'], ['개운 실천표', '내 오행에 맞춘 실천 6가지, 매달 새로'], ['다음 달 미리보기', 'D-날짜와 함께 새 달 1일에 자동 갱신'],
    ['12개월 액션 캘린더', '달마다 일·돈·관계 행동 제안'], ['내 리포트 보관함', '받은 리포트를 기간 제한 없이 다시 보기'], ['질문 노트', '궁금한 점을 적어 두면 다음 상담으로 연결'],
    ['가족·친구 궁합 초대', '함께 보는 길일 맞추기'], ['다음 단계 리포트 안내', '내가 본 리포트 다음에 볼 것을 차액 없이 비교'], ['이번 주 도사', '매주 바뀌는 도사 캐릭터와 영상 풀이']
  ];
  function homeSection() {
    if (D.getElementById('rpTiers')) return; var shop = D.getElementById('shop'); if (!shop) return;
    var s = D.createElement('section'); s.id = 'rpTiers'; s.className = 'band'; s.setAttribute('data-view', 'home'); s.setAttribute('aria-labelledby', 'rpTiersH');
    var t = TIERS.map(function (x) { return '<div class="rp-t"><small>' + esc(x.p) + ' · ' + esc(x.pg) + '</small><b>' + esc(x.n) + '</b><ul>' + x.inc.map(function (i) { return '<li>' + esc(i) + '</li>'; }).join('') + '</ul></div>'; }).join('');
    var w = TWELVE.map(function (x, i) { return '<li><b>' + (i + 1) + '. ' + esc(x[0]) + '</b><span>' + esc(x[1]) + '</span></li>'; }).join('');
    s.innerHTML = '<div class="wrap"><h2 id="rpTiersH">가격대별 리포트 — 값마다 담기는 것이 다릅니다</h2><p class="lead">국내외 최고의 콘텐츠와 시스템을 조사하여, 그 기반 위에 삶의 신호 만세력 엔진으로 더 강력하게 새로 설계했습니다. <b>결제창 연결 전까지 모두 무료 공개 중</b>입니다.</p><div class="rp-ts">' + t + '</div>' +
      '<div class="rp-stamp" id="rpStamp"></div><h3 style="margin-top:22px">다시 찾고 싶은 삶의 신호 — 12가지 장치</h3><ol class="rp-12w">' + w + '</ol></div>';
    shop.parentNode.insertBefore(s, shop); stamp(); weekDosa();
  }
  /* 이번 주 도사 — 매주 월요일(한국 시간) 자동 교체, 30인 중 3명 */
  function weekDosa() {
    var host = D.getElementById('rpTiers'); if (!host || D.getElementById('rpWeek')) return;
    var M = window.LS_M; if (!M || !M.length) { setTimeout(weekDosa, 800); return; }
    var t = kst(), mon = Date.UTC(t.getUTCFullYear(), t.getUTCMonth(), t.getUTCDate() - ((t.getUTCDay() + 6) % 7));
    var wk = Math.floor(mon / (7 * 864e5)), pick = [], n = M.length;
    for (var i = 0; i < 3; i++) pick.push(M[(wk * 3 + i * 7) % n]);
    var mo = new Date(mon), su = new Date(mon + 6 * 864e5);
    var box = D.createElement('div'); box.id = 'rpWeek'; box.className = 'rp-week';
    box.innerHTML = '<h3>이번 주 도사 <small>' + (mo.getUTCMonth() + 1) + '/' + mo.getUTCDate() + '~' + (su.getUTCMonth() + 1) + '/' + su.getUTCDate() + ' · 매주 월요일 새 도사로 바뀝니다</small></h3><div class="rp-wk">' +
      pick.map(function (m) { return '<a href="#masters"><b>' + esc(m[0]) + '</b><small>' + esc(m[1]) + ' · ' + esc(m[2]) + '</small><span>' + esc(m[4]) + '</span></a>'; }).join('') + '</div>';
    var w = host.querySelector('.wrap'); (w || host).appendChild(box);
  }
  function stamp() {
    var el = D.getElementById('rpStamp'); if (!el) return;
    var L = get('rp_checkin', []), today = ymd(kst()), streak = 0, d = kst();
    while (L.indexOf(ymd(d)) >= 0) { streak++; d = new Date(d.getTime() - 864e5); }
    var done = L.indexOf(today) >= 0, p = profile();
    el.innerHTML = '<div><b>오늘의 신호 출석 도장</b><span>' + (done ? '오늘 도장 완료 · ' : '') + '연속 ' + streak + '일 · 누적 ' + L.length + '일</span></div>' +
      '<button type="button" class="btn rp-in"' + (done ? ' disabled' : '') + '>' + (done ? '내일 또 만나요' : '오늘 도장 찍기') + '</button><div class="rp-today" id="rpToday"></div>';
    if (p) lib().then(function () { try { var n = natal(p), x = day(n, kst()); D.getElementById('rpToday').innerHTML = '<p>' + esc(p.name || '나') + '님 오늘 ' + hg(x.gz) + '일 · <b>' + x.s + '점 · ' + esc(TXT[x.r].k) + '</b> — ' + esc(TXT[x.r].일) + '</p>' + calHTML(n, 7); } catch (e) {} });
    else D.getElementById('rpToday').innerHTML = '<p class="rp-n">생년월일을 입력하면 매일 바뀌는 내 신호 점수와 7일 달력이 여기에 나옵니다. <a href="#home">무료 사주 입력</a></p>';
  }

  /* ---------- 클릭 처리 ---------- */
  D.addEventListener('change', function (e) {
    var c = e.target; if (!c.closest || !c.closest('.rp-chk')) return;
    var k = c.closest('.rp-chk').getAttribute('data-k'), m = get(k, {}); m[c.getAttribute('data-i')] = c.checked; set(k, m);
    var n = 0, all = c.closest('.rp-chk').querySelectorAll('input'); [].forEach.call(all, function (x) { if (x.checked) n++; });
    var note = c.closest('.rp-chk').nextElementSibling; if (note) note.textContent = '이번 달 실천 ' + n + '/' + all.length + ' — 이 기기에 저장되며 매달 1일 새 실천표가 열립니다.';
  });
  D.addEventListener('click', function (e) {
    var b = e.target.closest && e.target.closest('.rp-in, .rp-ns, .rp-inv'); if (!b) return;
    if (b.classList.contains('rp-in')) { var L = get('rp_checkin', []), t = ymd(kst()); if (L.indexOf(t) < 0) { L.unshift(t); set('rp_checkin', L.slice(0, 400)); } stamp(); }
    if (b.classList.contains('rp-ns')) { var ta = b.parentNode.querySelector('textarea'), v = (ta.value || '').trim(); if (!v) return; var N = get('rp_notes', []); N.unshift({ t: v.slice(0, 300), d: ymd(kst()) }); set('rp_notes', N.slice(0, 30)); ta.value = ''; b.parentNode.querySelector('ul').innerHTML = N.slice(0, 5).map(function (x) { return '<li>' + esc(x.t) + ' <small>(' + x.d + ')</small></li>'; }).join(''); }
    if (b.classList.contains('rp-inv')) { var u = b.getAttribute('data-u'); try { navigator.clipboard.writeText('삶의 신호에서 우리 궁합 같이 봐요 → ' + u).catch(function () {}); } catch (x) {} b.textContent = '링크를 복사했습니다'; }
  });

  /* ---------- 스타일 ---------- */
  var css = D.createElement('style'); css.id = 'rp-css';
  css.textContent = '.rp-plus{margin:14px 0;padding:14px;border:1px solid #e9b94988;border-radius:14px;background:light-dark(#fffaf0,#22161a);color:inherit;font-size:15px;line-height:1.6}' +
    '.rp-k{margin:0 0 8px;font-weight:800;color:#7a1621;font-size:13.5px;letter-spacing:.02em}:root[data-theme=dark] .rp-k{color:#e9b949}' +
    '.rp-b{border-top:1px dashed #e2d3c0;padding:10px 0}.rp-b h4{margin:0 0 6px;font-size:16px}.rp-b p{margin:4px 0}.rp-n{font-size:13px;opacity:.8;margin:6px 0}' +
    '.rp-cal{display:grid;grid-template-columns:repeat(7,minmax(0,1fr));gap:5px}.rp-cal div{border:1px solid #e2d3c0;border-radius:9px;padding:5px 3px;text-align:center;background:light-dark(#fff,#1a1114)}' +
    '.rp-cal small{display:block;font-size:11px;opacity:.75}.rp-cal b{display:block;font-size:17px}.rp-cal i{display:block;font-style:normal;font-size:11px;opacity:.75}.rp-cal .g{background:#e6f4ea;border-color:#2e8b57}.rp-cal .w{background:#fdecee;border-color:#d0392b}' +
    ':root[data-theme=dark] .rp-cal .g{background:#16351f}:root[data-theme=dark] .rp-cal .w{background:#3a1519}' +
    '.rp-12{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:8px}.rp-12 div{border:1px solid #e2d3c0;border-radius:10px;padding:8px}.rp-12 small{display:block;opacity:.75;font-size:12px}.rp-12 p{font-size:13.5px;margin:4px 0 0}.rp-12 .g{border-color:#2e8b57}.rp-12 .w{border-color:#d0392b}' +
    '.rp-l{margin:4px 0;padding-left:20px}.rp-l li{margin:4px 0}.rp-chk{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:6px}.rp-chk label{display:flex;gap:6px;align-items:center;min-height:36px}' +
    '.rp-note textarea{width:100%;box-sizing:border-box;border-radius:10px;border:1px solid #e2d3c0;padding:8px;font:inherit}.rp-note ul{margin:6px 0 0;padding-left:18px;font-size:14px}' +
    '#rpTiers .rp-ts{display:grid;grid-template-columns:repeat(auto-fit,minmax(200px,1fr));gap:10px}@media(min-width:1100px){.rp-ts{grid-template-columns:repeat(5,minmax(0,1fr))}}.rp-t{border:1px solid var(--line,#e2d3c0);border-radius:14px;padding:12px;background:var(--card,#fff)}.rp-t small{display:block;color:#7a1621;font-weight:700}.rp-t b{display:block;font-size:17px;margin:2px 0}.rp-t ul{margin:6px 0 0;padding-left:18px;font-size:14px}' +
    '.rp-12w{display:grid;grid-template-columns:repeat(auto-fit,minmax(240px,1fr));gap:8px;padding:0;list-style:none}.rp-12w li{border:1px solid var(--line,#e2d3c0);border-radius:12px;padding:10px;background:var(--card,#fff)}.rp-12w span{display:block;font-size:14px;opacity:.8}' +
    '.rp-stamp{margin-top:18px;display:flex;flex-wrap:wrap;gap:10px;align-items:center;justify-content:space-between;border:2px solid #e9b949;border-radius:16px;padding:12px 14px;background:light-dark(#fff8e6,#2a1d10)}.rp-stamp span{display:block;font-size:14px}.rp-today{flex-basis:100%}' +
    '.rp-week{margin-top:22px}.rp-week small{font-size:13px;font-weight:400;opacity:.8}.rp-wk{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:10px}.rp-wk a{display:block;border:2px solid #e9b949;border-radius:14px;padding:12px;text-decoration:none;color:inherit;background:light-dark(#fff8e6,#2a1d10)}.rp-wk b{display:block;font-size:18px}.rp-wk small{display:block;color:#7a1621}.rp-wk span{display:block;font-size:14px;margin-top:4px}' +
    '@media(max-width:640px){.rp-wk{grid-template-columns:minmax(0,1fr)}.rp-12{grid-template-columns:minmax(0,1fr)}.rp-cal{gap:3px}.rp-cal b{font-size:15px}.rp-chk{grid-template-columns:minmax(0,1fr)}}';
  D.head.appendChild(css);

  function go() { homeSection(); scan(D); try { new MutationObserver(function (ms) { ms.forEach(function (m) { [].forEach.call(m.addedNodes, function (x) { if (x.nodeType === 1) { if (x.matches && x.matches('.report')) attach(x); scan(x); } }); }); }).observe(D.body, { childList: true, subtree: true }); } catch (e) {} }
  if (D.readyState === 'loading') D.addEventListener('DOMContentLoaded', go); else go();
  window.SALMUI_RP = { TIERS: TIERS, TWELVE: TWELVE, version: '1.0 (2026-12-15)' };
})();
