/**
 * 계좌이체 주문: 주문 안내 메일 → 입금 확인 → 내려받기 메일 (2027-01-01 대표 지시)
 * 값은 이 안의 표로만 셈한다. 상품 열쇠 원본은 스크립트 속성 DL_MASTER 에만 두고 여기에 적지 않는다.
 * 입금 확인 길은 둘: 대표 메일의 [입금 확인] 단추, 휴대폰 입금 알림을 보내는 _act:'bank'(스크립트 속성 BANK_KEY).
 */
var EXEC = 'https://script.google.com/macros/s/AKfycbxnUP6X57M3JTer8jl56So7u6NucBsU-rota2gJB8LC4-Cr-9x_79cWO_TGRRC6S2Kstg/exec';
var OWNER = 'chochanwoo7114@gmail.com', SITE = 'https://www.gipax.kr', FREE = 10000, LIMIT = 5000000, DAYS = 3;
var OH = ['받은 때', '주문번호', '상태', '이름', '입금자명', '이메일', '연락처', '현금영수증', '상품', '금액', '열쇠', '입금 때', '메일'];
var ACCOUNT = { bank: '농협', no: '302-1934-6681-91', owner: '국회일보사' };
var RIGHTS = '이 상품의 저작권은 국회일보사 소유입니다. 무단 복제 시 처벌을 받을 수 있습니다.';
var SELLER = '판매자 국회일보사, 대표 조찬우, 사업자등록번호 868-15-02223\n서울 강남구 강남대로92길 31, 6층 6107호 / 고객센터 02-783-3114 / ' + OWNER;

function orders_() {
  var b = SpreadsheetApp.getActive(), s = b.getSheetByName('주문');
  if (!s) { s = b.insertSheet('주문', b.getSheets().length); s.appendRow(OH); s.setFrozenRows(1); }
  return s;
}
function prop_(k) { return PropertiesService.getScriptProperties().getProperty(k) || ''; }
function secret_() { var p = PropertiesService.getScriptProperties(), v = p.getProperty('ORDER_KEY'); if (!v) { v = Utilities.getUuid() + Utilities.getUuid(); p.setProperty('ORDER_KEY', v); } return v; }
function mac_(t, k) { return Utilities.base64EncodeWebSafe(Utilities.computeHmacSha256Signature(t, k, Utilities.Charset.UTF_8)).replace(/=+$/, ''); }
function won_(n) { return String(n).replace(/\B(?=(\d{3})+$)/g, ',') + '원'; }
function h_(s) { return String(s).replace(/[&<>"']/g, function (c) { return '&#' + c.charCodeAt(0) + ';'; }); }
function now_() { return Utilities.formatDate(new Date(), 'Asia/Seoul', 'yyyy-MM-dd HH:mm:ss'); }
/* 상품 하나: {id, name, price, file(내려받는 파일 수), pass(이용권)} */
function good_(id) {
  if (typeof id !== 'string' || !/^[A-Z0-9-]{3,40}$/.test(id)) return null;
  var g = Object.prototype.hasOwnProperty.call(GOODS, id) ? GOODS[id] : null, x = GPXHOME.item(id);
  if (!g && !x) return null;
  return { id: id, name: g ? g[0] : x.name, price: g ? g[1] : x.price, pass: !!x, files: inside_(id).length };
}
function inside_(id) { var b = Object.prototype.hasOwnProperty.call(BUNDLE, id) ? BUNDLE[id] : [id]; return b.filter(function (c) { return FILES.indexOf(' ' + c + ' ') >= 0; }); }
function keys_(ids) {
  var m = prop_('DL_MASTER'), seen = {}, r = [];
  ids.forEach(function (id) { inside_(id).forEach(function (c) { if (seen[c]) return; seen[c] = 1; if (m) r.push({ code: c, name: (GOODS[c] || [c])[0], key: Utilities.base64Encode(Utilities.computeHmacSha256Signature(c, m, Utilities.Charset.UTF_8)), file: SITE + '/pay/dl/' + c + '.gpk' }); }); });
  return r;
}
function find_(no) {
  var s = orders_(), n = s.getLastRow(); if (n < 2) return null;
  var v = s.getRange(2, 1, n - 1, OH.length).getValues();
  for (var i = v.length - 1; i >= 0; i--) if (String(v[i][1]) === no) return { s: s, row: i + 2, v: v[i].map(function (x) { return String(x).replace(/^'/, ''); }) };
  return null;
}
function mail_(to, title, text, html) {
  try { if (MailApp.getRemainingDailyQuota() < 1) return false; MailApp.sendEmail(to, title, text, { name: '국회일보사', replyTo: OWNER, htmlBody: html }); return true; } catch (x) { console.error('메일 실패'); return false; }
}
function page_(t, inner) { return '<div style="font:16px/1.7 sans-serif;color:#14233b;max-width:600px;margin:0 auto;padding:20px"><h2 style="font-size:22px;margin:0 0 14px">' + h_(t) + '</h2>' + inner + '<p style="margin-top:26px;padding-top:14px;border-top:1px solid #ccd3dd;font-size:13px;color:#4a5668">' + h_(RIGHTS) + '<br>' + h_(SELLER).replace(/\n/g, '<br>') + '</p></div>'; }
function btn_(u, t) { return '<p><a href="' + h_(u) + '" style="display:inline-block;background:#14233b;color:#ffffff;font-weight:bold;text-decoration:none;padding:13px 24px;border-radius:6px">' + h_(t) + '</a></p>'; }
function getUrl_(no, key) { return SITE + '/pay/get/#' + no + '.' + key; }

/* 손님 메일 두 가지: 주문 안내(입금 전), 내려받기 안내(입금 뒤나 무료) */
function guide_(o) {
  var L = o.items.map(function (g) { return g.name + ' ' + (g.price < FREE ? won_(g.price) + ' → 런칭 기념 무료' : won_(g.price)); }), t = '[국회일보사] 주문을 받았습니다. 입금하실 금액 ' + won_(o.total);
  var A = [['보낼 금액', won_(o.total) + ' (부가세 포함)'], ['받는 계좌', ACCOUNT.bank + ' ' + ACCOUNT.no], ['예금주', ACCOUNT.owner], ['입금자명', o.dep], ['입금 기한', o.due + '까지'], ['주문번호', o.no]];
  var s = '입금자명을 위에 적힌 그대로 넣어 주시면 확인이 가장 빠릅니다.', e = '입금을 확인하면 ' + (o.files ? '내려받는 길을' : '이용 안내를') + ' 이 주소로 바로 보내 드립니다. 아래 단추로 지금 상태를 볼 수도 있습니다.', r = '기한이 지나면 주문은 저절로 취소되고 돈은 청구되지 않습니다. 파일을 내려받거나 이용권을 쓰기 전에는 7일 안에 전액 환불합니다.';
  return [t, o.name + ' 님, 주문해 주셔서 고맙습니다.\n\n' + L.join('\n') + '\n\n' + A.map(function (x) { return x[0] + ': ' + x[1]; }).join('\n') + '\n\n' + s + '\n' + e + '\n' + getUrl_(o.no, o.key) + '\n\n' + r + '\n\n' + RIGHTS + '\n' + SELLER,
    page_('주문을 받았습니다', '<p>' + h_(o.name) + ' 님, 주문해 주셔서 고맙습니다.</p><ul>' + L.map(function (x) { return '<li>' + h_(x) + '</li>'; }).join('') + '</ul><table style="border-collapse:collapse;width:100%;margin:12px 0">' + A.map(function (x, i) { return '<tr><td style="padding:9px 10px;border:1px solid #ccd3dd;background:#f3f6fa;white-space:nowrap">' + x[0] + '</td><td style="padding:9px 10px;border:1px solid #ccd3dd;font-weight:bold">' + h_(x[1]) + '</td></tr>'; }).join('') + '</table><p>' + h_(s) + '</p><p>' + h_(e) + '</p>' + btn_(getUrl_(o.no, o.key), '주문 상태 보기') + '<p style="font-size:14px">' + h_(r) + '</p>')];
}
function ready_(o) {
  var free = !o.total, t = '[국회일보사] ' + (free ? '런칭 기념 무료 상품을 보내 드립니다' : '입금을 확인했습니다. 지금 받으세요'), hand = o.items.some(function (g) { return !g.files && !g.pass; });
  var hi = free ? '런칭을 기념해 1만 원 미만 상품을 무료로 드립니다. 결제하실 금액은 없습니다.' : won_(o.total) + ' 입금을 확인했습니다. 고맙습니다.', L = o.items.map(function (g) { return g.name; });
  var w = [o.files ? '단추를 누르면 열리는 화면에서 파일을 내려받습니다. 압축(ZIP)을 푼 뒤 쓰세요.' : '', o.items.some(function (g) { return g.pass; }) ? '이용권은 단추를 누른 기기에서 바로 열립니다. 다른 기기에서도 이 메일의 단추를 누르면 됩니다.' : '', hand ? '맞춰 드리는 상품은 담당자가 2영업일 안에 필요한 자료를 메일로 여쭙니다.' : ''].filter(String), e = '이 메일의 주소는 본인만 쓰세요. 열리지 않으면 이 메일에 답장하시거나 02-783-3114로 전화해 주세요.';
  return [t, o.name + ' 님, ' + hi + '\n\n' + L.join('\n') + '\n\n' + w.join('\n') + '\n' + getUrl_(o.no, o.key) + '\n\n주문번호: ' + o.no + '\n' + e + '\n\n' + RIGHTS + '\n' + SELLER,
    page_(free ? '런칭 기념 무료 상품입니다' : '입금을 확인했습니다', '<p>' + h_(o.name) + ' 님, ' + h_(hi) + '</p><ul>' + L.map(function (x) { return '<li>' + h_(x) + '</li>'; }).join('') + '</ul>' + w.map(function (x) { return '<p>' + h_(x) + '</p>'; }).join('') + btn_(getUrl_(o.no, o.key), o.files ? '상품 내려받기' : '상품 열기') + '<p style="font-size:14px">주문번호 ' + h_(o.no) + '<br>' + h_(e) + '</p>')];
}
function load_(v) { var items = v[8].split(',').map(good_).filter(Boolean); return { no: v[1], name: v[3], dep: v[4], email: v[5], items: items, total: +v[9], key: v[10], files: items.reduce(function (a, g) { return a + g.files; }, 0) }; }

function order_(d) {
  var no = function (m) { return out_({ success: false, message: m }); }, name = txt_(d.name, 30).trim(), email = txt_(d.email, 80).trim(), ids = Array.isArray(d.items) ? d.items : [];
  if (d._honey) return out_({ success: true });
  if (!name) return no('이름을 적어 주세요.');
  if (!/^[^\s@<>,;:"]+@[^\s@<>,;:"]+\.[^\s@<>,;:"]+$/.test(email)) return no('이메일 주소를 확인해 주세요.');
  if (d.agree !== true) return no('환불 규정과 개인정보 안내에 동의해 주세요.');
  if (!ids.length || ids.length > 20) return no('상품을 다시 골라 주세요.');
  var items = ids.filter(function (x, i) { return ids.indexOf(x) === i; }).map(good_);
  if (items.some(function (g) { return !g; })) return no('팔지 않는 상품이 들어 있습니다.');
  var total = items.reduce(function (a, g) { return a + (g.price < FREE ? 0 : g.price); }, 0), files = items.reduce(function (a, g) { return a + g.files; }, 0);
  if (total >= LIMIT) return no('500만 원 이상은 계약서를 쓰고 나눠 받습니다. 02-783-3114로 연락해 주세요.');
  if (files && !prop_('DL_MASTER')) return no('내려받는 상품은 마지막 점검 중입니다. 급하시면 02-783-3114로 연락해 주세요.');
  var c = CacheService.getScriptCache(), k1 = 'o' + Math.floor(Date.now() / 60000), k2 = 'e' + mac_(email.toLowerCase(), 'day').slice(0, 20), n1 = +c.get(k1) || 0, n2 = +c.get(k2) || 0;
  if (n1 >= 10 || n2 >= 5) return no('잠시 뒤 다시 주문해 주세요.');
  c.put(k1, String(n1 + 1), 120); c.put(k2, String(n2 + 1), 21600);
  var o = { no: 'B' + Utilities.formatDate(new Date(), 'Asia/Seoul', 'yyMMdd') + '-' + Utilities.getUuid().replace(/-/g, '').slice(0, 8).toUpperCase(), key: Utilities.getUuid().replace(/-/g, ''), name: name, email: email, items: items, total: total, files: files };
  var lock = LockService.getScriptLock(); lock.waitLock(8000);
  try {
    var s = orders_(), n = s.getLastRow(), used = {}, base = name.replace(/[^가-힣A-Za-z]/g, '').slice(0, 5) || '주문';
    if (n > 1) s.getRange(2, 1, n - 1, OH.length).getValues().forEach(function (v) { if (v[2] === '입금 대기') used[v[4]] = 1; });
    var q = 10 + Math.floor(Math.random() * 90), t = 0; while (used[base + q] && t++ < 90) q = q >= 99 ? 10 : q + 1;
    o.dep = total ? base + q : '';
    s.appendRow([now_(), o.no, total ? '입금 대기' : '무료', name, o.dep, email, txt_(d.tel, 30), txt_(d.receipt, 30), items.map(function (g) { return g.id; }).join(','), total, o.key, '', ''].map(function (v) { return typeof v === 'number' ? v : cell_(String(v)); }));
  } finally { lock.releaseLock(); }
  o.due = Utilities.formatDate(new Date(Date.now() + DAYS * 864e5), 'Asia/Seoul', 'M월 d일');
  var m = total ? guide_(o) : ready_(o), sent = mail_(email, m[0], m[1], m[2]);
  if (total) {
    var u = EXEC + '?c=' + o.no + '.' + mac_('owner ' + o.no, secret_()).slice(0, 32), b = '입금자명 ' + o.dep + ', ' + won_(total);
    mail_(OWNER, '[입금 대기] ' + b + ' / ' + o.no, b + '\n' + items.map(function (g) { return g.name; }).join('\n') + '\n손님: ' + name + ' ' + email + '\n현금영수증: ' + (txt_(d.receipt, 30) || '요청 없음') + '\n\n통장에 들어온 것을 보신 뒤 누르세요: ' + u,
      page_('입금을 기다리는 주문', '<p style="font-size:20px"><b>' + h_(b) + '</b></p><ul>' + items.map(function (g) { return '<li>' + h_(g.name) + ' ' + won_(g.price) + '</li>'; }).join('') + '</ul><p>손님: ' + h_(name) + ', ' + h_(email) + '<br>현금영수증: ' + h_(txt_(d.receipt, 30) || '요청 없음') + '</p><p>통장에 위 이름과 금액이 들어온 것을 보신 뒤 누르세요. 누르면 손님께 내려받기 메일이 바로 나갑니다.</p>' + btn_(u, '입금 확인하고 상품 보내기')));
  }
  return out_({ success: true, no: o.no, key: o.key, total: total, dep: o.dep, due: o.due, mail: sent, account: total ? ACCOUNT : null });
}
/* 입금 처리. 두 번 눌러도 메일은 한 번만 나간다 */
function paid_(no) {
  var lock = LockService.getScriptLock(); lock.waitLock(8000); var f;
  try { f = find_(no); if (!f) return null; if (f.v[2] !== '입금 대기' && f.v[2] !== '기한 지남') return f; f.s.getRange(f.row, 3).setValue('입금 확인'); f.s.getRange(f.row, 12).setValue(now_()); SpreadsheetApp.flush(); } finally { lock.releaseLock(); }
  var o = load_(f.v), m = ready_(o), ok = mail_(o.email, m[0], m[1], m[2]); f.s.getRange(f.row, 13).setValue(ok ? '보냄' : '못 보냄'); f.done = 1; f.sent = ok; return f;
}
function status_(d) {
  var f = typeof d.no === 'string' && /^B\d{6}-[0-9A-F]{8}$/.test(d.no) ? find_(d.no) : null;
  if (!f || f.v[10] !== String(d.key)) return out_({ success: false, message: '주문을 찾지 못했습니다.' });
  var o = load_(f.v), st = f.v[2], ok = st === '입금 확인' || st === '무료', r = { success: true, no: o.no, status: st, open: ok, total: o.total, dep: o.dep, items: o.items.map(function (g) { return [g.id, g.name, g.price, g.files, g.pass ? 1 : 0]; }), rights: RIGHTS };
  if (st === '입금 대기') r.account = ACCOUNT;
  if (ok) { var at = new Date((f.v[11] || f.v[0]).replace(' ', 'T') + '+09:00'); if (isNaN(at)) at = new Date(f.v[11] || f.v[0]); r.dls = keys_(o.items.map(function (g) { return g.id; })); r.passes = o.items.filter(function (g) { return g.pass; }).map(function (g) { return { id: g.id, until: GPXHOME.until(g.id, at) }; }); }
  return out_(r);
}
/* 휴대폰 입금 알림 글: 입금자명과 금액이 모두 맞는 주문이 꼭 하나일 때만 확인한다 */
function bank_(d) {
  var k = prop_('BANK_KEY'); if (!k || k.length < 12 || String(d.key) !== k) return out_({ success: false });
  var t = txt_(d.text, 500), q = t.replace(/\s/g, ''); if (!/입금/.test(q) || /출금|취소/.test(q)) return out_({ success: true, hit: 0 });
  var won = (t.match(/\d[\d,]*(?=\s*원)/g) || []).map(function (x) { return +x.replace(/,/g, ''); }), s = orders_(), n = s.getLastRow();
  var hit = n < 2 ? [] : s.getRange(2, 1, n - 1, OH.length).getValues().filter(function (v) { return v[2] === '입금 대기' && won.indexOf(+v[9]) >= 0 && v[4] && new RegExp(String(v[4]) + '(?!\\d)').test(q); });
  if (hit.length === 1) { paid_(String(hit[0][1])); return out_({ success: true, hit: 1 }); }
  return out_({ success: true, hit: hit.length });
}
/* 대표 메일의 단추: 먼저 주문을 보여 주고, 한 번 더 눌러야 처리한다 */
function owner_(t, act) {
  var p = String(t || '').split('.'), f = p.length === 2 && p[1] === mac_('owner ' + p[0], secret_()).slice(0, 32) ? find_(p[0]) : null, H = function (a, b) { return HtmlService.createHtmlOutput(page_(a, b)).setTitle('주문 확인').addMetaTag('viewport', 'width=device-width,initial-scale=1'); };
  if (!f) return H('주문을 찾지 못했습니다', '<p>메일의 단추를 다시 눌러 주세요.</p>');
  if (act === 'pay') { var r = paid_(p[0]); return H(r.done ? '처리했습니다' : '이미 처리한 주문입니다', '<p>' + (r.done ? r.sent ? '손님께 내려받기 메일을 보냈습니다.' : '입금은 확인했지만 메일을 보내지 못했습니다. 손님은 주문 화면에서 바로 받을 수 있습니다.' : '지금 상태: ' + h_(f.v[2])) + '</p>'); }
  if (act === 'cancel') { f.s.getRange(f.row, 3).setValue('취소'); return H('취소했습니다', '<p>손님은 더 이상 내려받을 수 없습니다. 돈을 받으셨다면 통장에서 직접 돌려 드리세요.</p>'); }
  var o = load_(f.v), B = function (a, x, c) { return '<form method="post" action="' + EXEC + '" target="_top" style="margin:10px 0"><input type="hidden" name="c" value="' + h_(t) + '"><input type="hidden" name="act" value="' + a + '"><button style="font:bold 18px sans-serif;width:100%;min-height:56px;border:0;border-radius:8px;color:#fff;background:' + c + '">' + x + '</button></form>'; };
  return H('입금자명 ' + o.dep + ', ' + won_(o.total), '<p>상태: <b>' + h_(f.v[2]) + '</b><br>주문번호 ' + h_(o.no) + '</p><ul>' + o.items.map(function (g) { return '<li>' + h_(g.name) + '</li>'; }).join('') + '</ul>' + (f.v[2] === '입금 대기' || f.v[2] === '기한 지남' ? '<p>통장에 이름과 금액이 똑같이 들어왔나요?</p>' + B('pay', '네, 들어왔습니다. 상품 보내기', '#14233b') : '') + (f.v[2] !== '취소' ? B('cancel', '주문 취소하기', '#8a2c22') : ''));
}
/* 접수기 doPost 가 먼저 부른다. 주문 일이 아니면 null */
function orderPost_(e, d) {
  if (!d) return e && e.parameter && e.parameter.act ? owner_(e.parameter.c, e.parameter.act) : null;
  return d._act === 'order' ? order_(d) : d._act === 'status' ? status_(d) : d._act === 'bank' ? bank_(d) : d._act === 'ready' ? out_({ success: true, ready: true, file: !!prop_('DL_MASTER'), auto: !!prop_('BANK_KEY') }) : null;
}
