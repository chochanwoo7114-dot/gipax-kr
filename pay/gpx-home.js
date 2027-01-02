/* 생활 안내(teum)·국민 불편(relief) 작은 홈의 상품 코드·가격·이용권. 결제 센터, 작은 홈, 승인 서버가 이 파일 하나를 같이 씁니다.
   ON 을 true 로 바꾸면 작은 홈에 사기 단추가 나오고 유료 도구가 이용권으로 열립니다. products.js 의 clientKey·confirmUrl 을 넣은 뒤에만 켭니다(ops/next/check.js 가 확인).
   학생 심화 앱(univ): UNIV-P001 낱개 · UNIV-C01 갈래 10개 · UNIV-ALL 100개 6개월
   중소기업 앱(sme): SME-P001 낱개 1년 · SME-ALL 공통 실무 앱 200개 1년
   코드: TEUM-H0123-P03 낱개 · TEUM-H0123-A 이 홈 · TEUM-T013-K147 세 홈(주제 안의 1·4·7번째, 0은 10번째) · TEUM-T013-P 주제 · TEUM-S02-Y 분야 1년 · TEUM-S02-M 분야 한 달
         RLF-H101-P02 낱개 · RLF-H101-P12 한 묶음. 가격은 모두 부가세 포함, 이용 기간은 1년(분야 구독만 한 달) */
(function (W) {
  var ON = false, KEY = 'gpx_pass_v1';
  // 2027-01-01 대표 지시: 1만 원 미만은 런칭 기념 무료(LAUNCH), 1만 원 이상은 계좌이체(BANK). 끄려면 false 로 바꾼다
  var LAUNCH = true, BANK = true, FREEMAX = 10000, FT = '런칭 기념 무료';
  var SC = ['이별과 상속', '법원과 관청 혼자 하기', '몸이 불편할 때', '외국인과 동포', '농촌·어촌·산촌', '현장과 플랫폼에서 일하기', '모임과 단체 꾸리기', '탈것과 길', '집과 건물 다툼', '온라인과 AI 시대'];
  var FREE = [7, 35, 91, 99]; // 누구나 무료인 주제: 팔지 않음
  var TT = { 2: ['AI 질문 10가지', 1000], 3: ['실행 계획표', 3000], 4: ['서류 준비함', 1000], 5: ['상담 질문지', 2000], 6: ['통화·상담 기록장', 2000], 7: ['보내는 글 3가지', 5000], 8: ['비용 비교표', 5000], 9: ['맡은 일 나누기표', 3000], 10: ['기한 달력', 3000], 11: ['한 장 정리본', 10000] };
  var RT = ['', '신청·민원 글 만들기', '서류함', '기한 계산기', '돈·시간 계산기', '질문지', '처리 순서표', '통화·상담 기록장', '정보공개 청구서', '재검토 요청서', '제도 개선 제안서', '한 묶음 이용권'];
  var RP = { w: [0, 10000, 11000, 12000, 13000, 13000, 14000, 15000, 16000, 17000, 19000, 69000], n: [0, 10000, 12000, 15000, 19000, 19000, 19000, 24000, 24000, 29000, 35000, 120000], b: [0, 10000, 19000, 19000, 29000, 29000, 29000, 39000, 39000, 49000, 59000, 190000] };
  var RG = 'cncnncnnnnncncnnncnnnnnnnnnccnnnnnncnncnnccwnnnncncnnnnbccnnbnnbcnnnnnwbncwbcnnnncbcnnnnnbwnbcncnwwnnnbwnbnbbbbwnnbcnbbnbnnnbnnwnnnwnnbnnwwcnnnnbnnbnnnbbbbnnbwcwbnnnncbwnnnbbnnbnwcbbnbwnwnbbwnnbnnnnbnwnnbnbnnnbnnwnnbbnbbnnbnwnnwcbnnnwwccnbnwwnnnbbbwnnnnnnnnncnnbbwnbbnbnnnnwnbncwbnnnnnnnnwnnwbbbwwnbnnnnwnwnnnwnbwnwbwnnnnnnnbnwnnbnwnncwnnwbbcbnnnnnbbwnnnnnwwnwwnwbnnnnbnnnwnnnccbnbcnnnnnbnnnwnnnnnncwnwnnbnnnnwnnnbwwnwnnbnbnnwbnwbwnnwnnbbnwwbbnnnnwnbnnwnwnbnnwbnnnnnnnwnwwbnnnwwbnnbcwnncnnwnbnnbnnnwn'; // 국민 불편 1~500번 홈의 가격 묶음. c 는 위급한 분야라 모두 무료
  var vat = function (n) { return Math.round(n * 1.1); }, p2 = function (n) { return ('0' + n).slice(-2); }, p3 = function (n) { return ('00' + n).slice(-3); }, p4 = function (n) { return ('000' + n).slice(-4); };
  // 1,000원~5,000원 상품 500개(2026-12-26). 부가세 포함 값. 고르는 기준과 화면 고치기는 ops/low500/apply.py
  var LT = [5,10,12,13,16,27,73,101,102,105,110,111,112,115,117,118,121,123,124,125,128,132,138,141,142,148,152,154,155,161,162,171,172,180,184,190,191,194,197,325,504,521,523,524,525,527,537,538,547,560,581,583,585,586,601,602,603,604,606,612,623,632,642,643,646,650,654,751,755,757,763,764,774,781,792,798,801,803,809,812,815,816,820,822,851,855,858,863,887,912,916,921,928,931,935,939,955,991,992,995], LR = [17,34,46,50,59,61,70,72,87,92,95,100,101,102,103,106,123,124,125,126,129,130,131,147,150,154,163,166,178,183,196,198,203,215,216,228,232,233,238,243,251,254,255,260,261,265,281,282,287,288,290,291,302,303,305,318,319,325,326,331,333,345,346,353,356,359,362,364,370,372,376,380,390,392,393,394,395,397,398,404,419,428,444,446,447,452,454,456,457,458,462,463,468,476,481,488,492,493,494,496];
  // 앱 이용권(2026-12-31): APP-0001. 번호 자리의 숫자가 값(1~5 천 원, 9 는 10,000원, 0 은 팔지 않음). 만드는 곳 ops/appprice/build.py. 이름은 pay/gpx-applist.js
  var AP = '11111111112113333333353333333333535533533353533333333533533555533333333335335555335333533355533333535333355333333333353533335335533333535353553533333333335333353335333333335333333333535333335333333353333335339999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999911112111111112111111111111111222111111111111122111121121111121111211111211121119999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999911111111111111111111111111111111111111111133333333333333333333333333333333333333333333331111111111111111111111112111111111111111111111111111111111111111112111111121111111111112211111111211121111111111121121211222111212122111111111211111122121111111111111111211112112211111211331333221111121133133322111112113313332211111211331333221111121133133322111111111111111111111121133133322111112113313332211111211331333221111121133133322111112113313332211111131111111111111111111133131231211121133133322111111111111111111111121133133322111112113313332211111211331333221111121133133322111112113313332211113311333213332111121133133322111112113313332211119999999999999999999999999999999444444444444444444444444444344444444544544544443543544454444534544344453454555544545545445434434454434444545444555544535444534445445435545343455344544445444545444544344554554454344354434543344455544444444444553455454444543544444444455534544443434443454534444444544453443443555444445534444334334354444544444454544445444344444443445444444453444545445435344344554355444445444345445444444434335444354454443454454444121211111213312232213332313133113121111112123211112131122111333331131321111221113211111123131131122233111221333332233221112221111111221211111111112223333223131313123211112111221332122211211121211111122111121112121111121221112211122111111211211112112111121211111331221111111112211112212211111112311113212333111132121111211212212111121212121121231221122213112111121121111121211211111212211133333131231112212121211112211111111212211122111321121211211211121221211112221211121111113212112133111211221131311221121121112112121213211121111111122211211212113212111231111221211212321212111221112121121212211233333122312111121311212132222123122112123213331133112111222211211111121121211112111211212211112122121121121321121111222112111212111221131121212131212111112122122111111222111112211133323133332323213231212221121211231313133111312213212211221111111231111121222211111122231111132111222122121121211111212111121212111121211111111211212111311112111212211111211221112999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999555555555555555555555555555555555555555555555555555555555555555555555211111112111111111111111222222122222211221211122211112122111111111111211111233333112121111122111121211111111112121122112111211111111122121121111111111111111111111111111111122222222222222222222222222222222222222222222222222222222222222222222222222222222222222222222222222255555555555555555555555555555555555555555555555555555555555555555555555555555555555555555555555555555555555555555555555555555555555555555555555555555555555555555555555555555555555555555555555555555555555555555555555555555555555555555555555555555555555555555555555555555555555555555555555555555555555555555555555555555555555555555555555555555555555555555555555555555555555555555555555555555555555555555555555555555555555555555555555555555555555555555555555555555555555555555555555555555555555555555555555555555555555555555555555555555555555555555555555555555555555555555555';
  // 코드 → 상품. 팔지 않는 코드면 null
  function item(id) {
    var m, x = null;
    if ((m = /^TEUM-S(\d\d)-([YM])$/.exec(id))) { if (SC[m[1] - 1]) x = { k: 'S', sc: +m[1], name: '생활 안내 ' + (m[2] === 'Y' ? '분야 패키지 1년' : '분야 구독 1개월') + ' · ' + SC[m[1] - 1], base: m[2] === 'Y' ? 100000 : 10000, mon: m[2] === 'M' }; }
    else if ((m = /^TEUM-T(\d{3})-(P|K(\d)(\d)(\d))$/.exec(id))) {
      var t = +m[1]; if (t < 1 || t > 100 || FREE.indexOf(t) >= 0) return null;
      if (m[2] === 'P') x = { k: 'T', t: t, name: '생활 안내 주제 패키지 · ' + t + '번 주제', base: 50000 };
      else { var a = [m[3], m[4], m[5]].map(function (d) { return +d || 10; }); if (!(a[0] < a[1] && a[1] < a[2])) return null; x = { k: 'K', hs: a.map(function (i) { return (t - 1) * 10 + i; }), name: '생활 안내 세 홈 패키지 · ' + a.map(function (i) { return (t - 1) * 10 + i; }).join('·') + '번 홈', base: 30000 }; }
    } else if ((m = /^TEUM-H(\d{4})-(A|P(\d\d))$/.exec(id))) {
      var h = +m[1]; if (h < 1 || h > 1000 || FREE.indexOf(Math.ceil(h / 10)) >= 0) return null;
      if (m[2] === 'A') x = { k: 'H', h: h, name: '생활 안내 ' + h + '번 홈 패키지', base: 20000 };
      else if (TT[+m[3]]) x = { k: 'P', h: h, p: +m[3], name: '생활 안내 ' + h + '번 홈 · ' + TT[+m[3]][0], base: TT[+m[3]][1] };
      if (x && x.p === 7 && LT.indexOf(h) >= 0) { x.fix = 2000; x.low = 1; }
    } else if ((m = /^RLF-H(\d{3})-P(\d\d)$/.exec(id))) {
      var g = RP[RG[m[1] - 1]], n = g && +m[2] <= 12 ? g[m[2] - 1] : 0; if (!n) return null;
      x = { k: 'R', r: 1, h: +m[1], p: +m[2], name: '국민 불편 ' + +m[1] + '번 홈 · ' + RT[m[2] - 1], base: n };
      if (x.p === 2 && LR.indexOf(x.h) >= 0) { x.fix = 4000; x.low = 1; }
    }
    else if ((m = /^UNIV-(P(\d{3})|C(\d\d)|ALL)$/.exec(id))) {
      var UC = ['자기소개서와 서류', '면접', '자격증과 어학', '리포트, 통계, 발표', '대학원과 연구', '공모전과 포트폴리오', '창업과 부업', '교환학생과 해외', '졸업과 첫 직장', '전공 계산 도구'];
      if (m[1] === 'ALL') x = { k: 'U', all: 1, name: '학생 심화 앱 100개 · 6개월', fix: 9900, half: true };
      else if (m[3]) { if (+m[3] < 1 || +m[3] > 10) return null; x = { k: 'U', c: +m[3], name: '학생 심화 앱 · ' + UC[m[3] - 1] + ' 10개', fix: 4900 }; }
      else { if (+m[2] < 1 || +m[2] > 100) return null; x = { k: 'U', h: +m[2], name: '학생 심화 앱 ' + +m[2] + '번', fix: 1000, low: 1 }; }
      x.base = Math.round(x.fix / 1.1);
    }
    else if (id === 'SME-ALL') { x = { k: 'M', all: 1, name: '중소기업 앱 · 우리 회사 시작 묶음', fix: 108900 }; x.base = 99000; }
    else if ((m = /^SME-P(\d{3})$/.exec(id))) { var q = +m[1]; if (q < 1 || q > 200) return null; x = { k: 'M', h: q, name: '중소기업 실무 앱 ' + q + '번', fix: q <= 80 || q > 140 && q <= 160 ? 5000 : 3000, low: 1 }; }
    else if ((m = /^KIT-(D(\d\d)|HIRE-([YM])|ALL-([YM]))$/.exec(id))) { // 회사 AI 키트(aikit): 부서 12 · 지원서 읽기 13
      var KD = ['회계·경리', '인사·채용', '총무', '영업', '마케팅', '고객 상담', '구매', '생산·품질', '안전', '계약·법무', '경영·기획', '전산·보안'];
      if (m[2]) { if (+m[2] < 1 || +m[2] > 12) return null; x = { k: 'G', h: +m[2], name: '회사 AI 키트 · ' + KD[m[2] - 1], base: 30000 }; }
      else if (m[3]) x = { k: 'G', h: 13, name: '회사 AI 키트 · 지원서 읽기', base: m[3] === 'Y' ? 99000 : 19000, mon: m[3] === 'M' };
      else x = { k: 'G', all: 1, name: '회사 AI 키트 · 12개 부서와 지원서 읽기', base: m[4] === 'Y' ? 290000 : 29000, mon: m[4] === 'M' };
    }
    else if ((m = /^APP-(\d{4})$/.exec(id))) { var av = +AP.charAt(m[1] - 1), an = (W.GPXAPPN || [])[m[1] - 1]; if (!(+m[1] > 0) || !av) return null; x = { k: 'A', h: +m[1], name: an ? an[0] : '지팍스 앱 ' + +m[1] + '번', fix: av === 9 ? 10000 : av * 1000, low: 1 }; }
    if (!x) return null;
    if (x.low) x.base = Math.round(x.fix / 1.1);
    x.id = id; x.price = x.fix || vat(x.base); x.term = x.mon ? '한 달' : x.half ? '6개월' : '1년'; return x;
  }
  function price(id) { var x = item(String(id)); return x ? x.price : 0; }
  // 이용 기한: 승인된 날(한국 시각)부터 1년 또는 한 달. 31일에 사면 다음 달 말일
  function until(id, at) {
    var x = item(id), t = new Date(at); if (!x || isNaN(t)) return '';
    var k = new Date(t.getTime() + 9 * 36e5), y = k.getUTCFullYear() + (x.mon || x.half ? 0 : 1), mo = k.getUTCMonth() + (x.mon ? 1 : x.half ? 6 : 0);
    return new Date(Date.UTC(y, mo, Math.min(k.getUTCDate(), new Date(Date.UTC(y, mo + 1, 0)).getUTCDate()))).toISOString().slice(0, 10);
  }
  // 이 이용권으로 그 홈의 그 도구를 쓸 수 있는가. p 가 없으면 홈 전체
  function covers(id, r, h, p) {
    var x = item(id); if (!x) return false;
    if (x.k === 'A' || r === 'a') return x.k === 'A' && r === 'a' && x.h === h;
    if (x.k === 'G' || r === 'k') return x.k === 'G' && r === 'k' && h >= 1 && h <= 13 && (!!x.all || x.h === h);
    if (x.k === 'M' || r === 'm') return x.k === 'M' && r === 'm' && h >= 1 && h <= 200 && (!!x.all || x.h === h);
    if (x.k === 'U' || r === 'u') return x.k === 'U' && r === 'u' && (!!x.all || x.c === Math.ceil(h / 10) || x.h === h);
    if (!!x.r !== !!r) return false;
    if (r) return x.h === h && (x.p === 12 || x.p === p);
    return x.k === 'S' ? Math.ceil(h / 100) === x.sc : x.k === 'T' ? Math.ceil(h / 10) === x.t : x.k === 'K' ? x.hs.indexOf(h) >= 0 : x.h === h && (x.k === 'H' || x.p === p);
  }
  // ── 이 브라우저의 이용권 ── {o 주문번호, k 결제키, until, at 마지막 확인}
  function list() { try { var L = JSON.parse(localStorage.getItem(KEY) || '[]'); return Array.isArray(L) ? L : []; } catch (e) { return []; } }
  function save(L) { try { localStorage.setItem(KEY, JSON.stringify(L.slice(0, 60))); return true; } catch (e) { return false; } }
  var CART = /^GPX-CART-[0-9a-f]{24}-[a-z0-9]{10,}$/;   // 장바구니 주문: 이용권마다 id 와 함께 산 상품 목록(items)을 같이 둔다
  function pid(x) { if (x && x.id && CART.test(x.o || '')) return item(x.id) ? x.id : ''; var m = /^GPX-([A-Z0-9-]+)-[a-z0-9]{10,}$/.exec(x && x.o || ''); return m ? m[1] : ''; }
  function keep(x) { return save([x].concat(list().filter(function (y) { return y.o !== x.o || (y.id || '') !== (x.id || ''); }))); }
  function drop(o) { save(list().filter(function (y) { return y.o !== o; })); }
  function code(x) { return x.o + '~' + x.k + (x.items ? '~' + x.items.join(',') : ''); }
  function parse(t) { var c = /^(GPX-CART-[0-9a-f]{24}-[a-z0-9]{10,})~([^\s~]{5,200})~([A-Z0-9,-]{3,900})$/.exec(String(t).trim()); if (c) { var I = c[3].split(','), P = I.filter(item); return P.length ? { o: c[1], k: c[2], items: I, id: P[0], until: '' } : null; } var m = /^(GPX-[A-Z0-9-]+-[a-z0-9]{10,})~(\S{5,200})$/.exec(String(t).trim()); return m && item(pid({ o: m[1] })) ? { o: m[1], k: m[2], until: '' } : null; }
  function today() { return new Date(Date.now() + 9 * 36e5).toISOString().slice(0, 10); }
  // 열림 여부: {until} 열림 · {wait} 입금 전이거나 한 달 넘게 확인하지 않아 다시 확인할 것 · null 없음
  function one(r, h, p) { return r === 'a' ? 'APP-' + p4(h) : r === 'm' ? 'SME-P' + p3(h) : r === 'u' ? 'UNIV-P' + p3(h) : r === 'k' ? '' : p ? r ? 'RLF-H' + p3(h) + '-P' + p2(p) : 'TEUM-H' + p4(h) + '-P' + p2(p) : ''; }
  function free(id) { var n = LAUNCH ? price(id) : 0; return n > 0 && n < FREEMAX; }
  function find(r, h, p) {
    if (LAUNCH && free(one(r, h, p))) return { until: '9999-12-31', free: 1 };
    var t = today(), w = null, b = null;
    list().forEach(function (x) { if (!covers(pid(x), r, h, p)) return; if (x.until && x.until < t) return; if (!x.until || !(Date.now() - (x.at || 0) < 30 * 864e5)) w = w || { wait: 1 }; else if (!b || x.until > b.until) b = { until: x.until }; });
    return b || w;
  }
  W.GPXHOME = { on: ON || BANK, bank: BANK && !ON, free: free, freeText: FT, item: item, price: price, until: until, covers: covers, list: list, pid: pid, keep: keep, drop: drop, code: code, parse: parse, find: find, today: today, p2: p2, p3: p3, p4: p4 };
  // 작은 홈에 넣는 구매 상자
  W.GPXHOME.box = function (id, f, back) {
    var x = item(id); if (!x) return ''; var w = x.price.toLocaleString('ko-KR') + '원', q = '/pay/pass/?b=' + encodeURIComponent(back), s = 'style="display:inline-flex;align-items:center;min-height:46px;padding:8px 18px;border-radius:8px;background:#0b5560;color:#fff;font-weight:700;text-decoration:none"';
if (free(id)) return '<p><b><s>' + w + '</s></b> <b style="color:#b3261e">' + FT + '</b></p><p>가입과 결제 없이 지금 바로 씁니다.</p>';
    if (!ON && !BANK) return '<p>결제 준비 중입니다. 결제가 열리면 여기서 살 수 있습니다. 부가세를 더하면 ' + w + '이고 ' + x.term + ' 동안 씁니다.</p>';
    if (f && f.until) return '<p><b>' + f.until + '까지 쓸 수 있습니다.</b></p>';
    return (f ? '<p>산 이용권을 한 번 확인해 주세요. <a href="' + q + '">이용권 확인하기</a></p>' : '') + '<p><a ' + s + ' href="' + (ON ? '/pay/#' : '/pay/bank/#') + id + '">' + w + (ON ? '에 사기' : ' 계좌이체로 사기') + '</a></p><p>부가세를 포함한 값이고 ' + x.term + ' 동안 씁니다. 자동으로 다시 결제되지 않습니다. <a href="' + q + '">이용권 코드가 있어요</a></p>';
  };
})(typeof window === 'undefined' ? globalThis : window);
