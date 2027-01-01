/**
 * 계좌이체 주문: 주문 안내 메일 → 입금 확인 → 내려받기 메일 (2027-01-01 대표 지시)
 * 값은 이 안의 표로만 셈한다. 상품 열쇠 원본은 스크립트 속성 DL_MASTER 에만 두고 여기에 적지 않는다.
 * 입금 확인 길은 셋: 대표 메일의 [입금 확인] 단추, 휴대폰 입금 알림(주소 뒤 ?k=BANK_KEY, 열쇠는 phone_ 이 스스로 만든다), 카드 결제 통보(card_, 페이앱).
 * 해외는 페이팔: 스크립트 속성 PAYPAL_CLIENT(공개용 Client ID) 하나가 들어가면 켜진다. 통보는 주소 뒤 ?pp=서명 으로 온다(paypalHook_). 비밀 키(Secret)는 쓰지도 받지도 않는다.
 * 카드는 스크립트 속성 PAYAPP_ID, PAYAPP_KEY, PAYAPP_VALUE 셋이 모두 들어가면 켜진다.
 */
var OWNER = 'chochanwoo7114@gmail.com', SITE = 'https://www.gipax.kr', FREE = 10000, LIMIT = 5000000, DAYS = 3;
var OH = ['받은 때', '주문번호', '상태', '이름', '입금자명', '이메일', '연락처', '현금영수증', '상품', '금액', '열쇠', '입금 때', '메일', '카드 결제번호'];
var CARDMAX = 500000; // 이 값부터는 보증보험이 필요해 카드로 받지 않는다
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
/* 열쇠 원본은 영문, 숫자, -, _ 로 된 40자 이상이다. 이름표 글자처럼 잘못 넣은 값이면 없는 것으로 보고 내려받는 상품을 닫는다 */
function master_() { var m = prop_('DL_MASTER').trim(); return /^[A-Za-z0-9_-]{40,120}$/.test(m) ? m : ''; }
/* 페이팔: 한국 계정은 해외 구매자에게만 받을 수 있다. 달러 값은 서버가 정하고 통보가 오면 다시 맞춰 본다 */
var USD_RATE = 1300;
function paypal_() { var c = prop_('PAYPAL_CLIENT').trim(); return /^[A-Za-z0-9_-]{40,120}$/.test(c) ? c : ''; }
function usd_(w) { return (Math.ceil(w * 100 / (+prop_('USD_RATE') || USD_RATE)) / 100).toFixed(2); }
function payapp_() { var a = prop_('PAYAPP_ID'), b = prop_('PAYAPP_KEY'), c = prop_('PAYAPP_VALUE'); return a && b && c ? { id: a, key: b, val: c } : null; }
function paypalOf_(o) { return paypal_() && cardable_(o) ? { id: paypal_(), usd: usd_(o.total) } : null; }
function cardOk_(o) { return !!payapp_() && cardable_(o); }
function cardable_(o) { return o.total >= 1000 && o.total < CARDMAX && o.items.every(function (g) { return g.price < FREE || CARD.indexOf(' ' + g.id + ' ') >= 0; }); }
function keys_(ids) {
  var m = master_(), seen = {}, r = [];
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
function ownUrl_(no) { return SITE + '/pay/owner/#' + no + '.' + mac_('owner ' + no, secret_()).slice(0, 32); }
function phoneUrl_() { return SITE + '/pay/owner/phone/#' + mac_('phone', secret_()).slice(0, 32); }
function jo_(w) { return w + ((w.charCodeAt(w.length - 1) - 44032) % 28 ? '을' : '를'); }
function getUrl_(no, key) { return SITE + '/pay/get/#' + no + '.' + key; }

/* 손님 메일 두 가지: 주문 안내(입금 전), 내려받기 안내(입금 뒤나 무료) */
function guide_(o) {
  var L = o.items.map(function (g) { return g.name + ' ' + (g.price < FREE ? won_(g.price) + ' → 런칭 기념 무료' : won_(g.price)); }), t = '[국회일보사] 주문을 받았습니다. 입금하실 금액 ' + won_(o.total);
  var A = [['보낼 금액', won_(o.total) + ' (부가세 포함)'], ['받는 계좌', ACCOUNT.bank + ' ' + ACCOUNT.no], ['예금주', ACCOUNT.owner], ['입금자명', o.dep], ['입금 기한', o.due + '까지'], ['주문번호', o.no]];
  var s = '입금자명을 위에 적힌 그대로 넣어 주시면 확인이 가장 빠릅니다.', e = '입금을 확인하면 ' + (o.files ? '내려받는 길을' : '이용 안내를') + ' 이 주소로 바로 보내 드립니다. 아래 단추로 지금 상태를 볼 수도 있습니다.' + (cardOk_(o) ? ' 그 화면에서 카드로도 결제하실 수 있습니다.' : ''), r = '기한이 지나면 주문은 저절로 취소되고 돈은 청구되지 않습니다. 파일을 내려받거나 이용권을 쓰기 전에는 7일 안에 전액 환불합니다.';
  return [t, o.name + ' 님, 주문해 주셔서 고맙습니다.\n\n' + L.join('\n') + '\n\n' + A.map(function (x) { return x[0] + ': ' + x[1]; }).join('\n') + '\n\n' + s + '\n' + e + '\n' + getUrl_(o.no, o.key) + '\n\n' + r + '\n\n' + RIGHTS + '\n' + SELLER,
    page_('주문을 받았습니다', '<p>' + h_(o.name) + ' 님, 주문해 주셔서 고맙습니다.</p><ul>' + L.map(function (x) { return '<li>' + h_(x) + '</li>'; }).join('') + '</ul><table style="border-collapse:collapse;width:100%;margin:12px 0">' + A.map(function (x, i) { return '<tr><td style="padding:9px 10px;border:1px solid #ccd3dd;background:#f3f6fa;white-space:nowrap">' + x[0] + '</td><td style="padding:9px 10px;border:1px solid #ccd3dd;font-weight:bold">' + h_(x[1]) + '</td></tr>'; }).join('') + '</table><p>' + h_(s) + '</p><p>' + h_(e) + '</p>' + btn_(getUrl_(o.no, o.key), '주문 상태 보기') + '<p style="font-size:14px">' + h_(r) + '</p>')];
}
function ready_(o) {
  var pay = o.card ? '결제' : '입금', free = !o.total, t = '[국회일보사] ' + (free ? '런칭 기념 무료 상품을 보내 드립니다' : jo_(pay) + ' 확인했습니다. 지금 받으세요'), hand = o.items.some(function (g) { return !g.files && !g.pass; });
  var hi = free ? '런칭을 기념해 1만 원 미만 상품을 무료로 드립니다. 결제하실 금액은 없습니다.' : won_(o.total) + ' ' + jo_(pay) + ' 확인했습니다. 고맙습니다.', L = o.items.map(function (g) { return g.name; });
  var w = [o.files ? '단추를 누르면 열리는 화면에서 파일을 내려받습니다. 압축(ZIP)을 푼 뒤 쓰세요.' : '', o.items.some(function (g) { return g.pass; }) ? '이용권은 단추를 누른 기기에서 바로 열립니다. 다른 기기에서도 이 메일의 단추를 누르면 됩니다.' : '', hand ? '맞춰 드리는 상품은 담당자가 2영업일 안에 필요한 자료를 메일로 여쭙니다.' : ''].filter(String), e = '이 메일의 주소는 본인만 쓰세요. 열리지 않으면 이 메일에 답장하시거나 02-783-3114로 전화해 주세요.';
  return [t, o.name + ' 님, ' + hi + '\n\n' + L.join('\n') + '\n\n' + w.join('\n') + '\n' + getUrl_(o.no, o.key) + (/[A-Z]/.test(o.card) ? '\n\nYour PayPal payment is complete. Open the link above to download your files.' : '') + '\n\n주문번호: ' + o.no + '\n' + e + '\n\n' + RIGHTS + '\n' + SELLER,
    page_(free ? '런칭 기념 무료 상품입니다' : jo_(pay) + ' 확인했습니다', '<p>' + h_(o.name) + ' 님, ' + h_(hi) + '</p><ul>' + L.map(function (x) { return '<li>' + h_(x) + '</li>'; }).join('') + '</ul>' + w.map(function (x) { return '<p>' + h_(x) + '</p>'; }).join('') + btn_(getUrl_(o.no, o.key), o.files ? '상품 내려받기' : '상품 열기') + '<p style="font-size:14px">주문번호 ' + h_(o.no) + '<br>' + h_(e) + '</p>')];
}
function load_(v) { var items = v[8].split(',').map(good_).filter(Boolean); return { no: v[1], name: v[3], dep: v[4], email: v[5], items: items, total: +v[9], key: v[10], card: v[13] || '', files: items.reduce(function (a, g) { return a + g.files; }, 0) }; }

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
  if (files && !master_()) return no('내려받는 상품은 마지막 점검 중입니다. 급하시면 02-783-3114로 연락해 주세요.');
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
    var u = ownUrl_(o.no), b = '입금자명 ' + o.dep + ', ' + won_(total);
    mail_(OWNER, '[입금 대기] ' + b + ' / ' + o.no, b + '\n' + items.map(function (g) { return g.name; }).join('\n') + '\n손님: ' + name + ' ' + email + '\n현금영수증: ' + (txt_(d.receipt, 30) || '요청 없음') + '\n\n통장에 들어온 것을 보신 뒤 누르세요: ' + u,
      page_('입금을 기다리는 주문', '<p style="font-size:20px"><b>' + h_(b) + '</b></p><ul>' + items.map(function (g) { return '<li>' + h_(g.name) + ' ' + won_(g.price) + '</li>'; }).join('') + '</ul><p>손님: ' + h_(name) + ', ' + h_(email) + '<br>현금영수증: ' + h_(txt_(d.receipt, 30) || '요청 없음') + '</p><p>통장에 위 이름과 금액이 들어온 것을 보신 뒤 누르세요. 누르면 손님께 내려받기 메일이 바로 나갑니다.</p>' + btn_(u, '입금 확인하고 상품 보내기') + (prop_('BANK_SEEN') ? '' : '<p style="font-size:14px">휴대폰 입금 알림을 이으면 이 확인이 저절로 됩니다. <a href="' + h_(phoneUrl_()) + '">휴대폰으로 열어 잇기</a></p>')));
  }
  return out_({ success: true, no: o.no, key: o.key, total: total, dep: o.dep, due: o.due, mail: sent, account: total ? ACCOUNT : null, card: total && cardOk_(o) ? 1 : 0, paypal: total && paypalOf_(o) ? 1 : 0 });
}
/* 입금 처리. 두 번 눌러도 메일은 한 번만 나간다 */
function paid_(no, mul) {
  var lock = LockService.getScriptLock(); lock.waitLock(8000); var f;
  try { f = find_(no); if (!f) return null; if (f.v[2] !== '입금 대기' && f.v[2] !== '기한 지남') return f; f.s.getRange(f.row, 3).setValue('입금 확인'); f.s.getRange(f.row, 12).setValue(now_()); if (mul) { f.s.getRange(f.row, 14).setValue("'" + mul); f.v[13] = mul; } SpreadsheetApp.flush(); } finally { lock.releaseLock(); }
  var o = load_(f.v), m = ready_(o), ok = mail_(o.email, m[0], m[1], m[2]); f.s.getRange(f.row, 13).setValue(ok ? '보냄' : '못 보냄'); f.done = 1; f.sent = ok; return f;
}
function status_(d) {
  var f = typeof d.no === 'string' && /^B\d{6}-[0-9A-F]{8}$/.test(d.no) ? find_(d.no) : null;
  if (!f || f.v[10] !== String(d.key)) return out_({ success: false, message: '주문을 찾지 못했습니다.' });
  var o = load_(f.v), st = f.v[2], ok = st === '입금 확인' || st === '무료', r = { success: true, no: o.no, status: st, open: ok, total: o.total, dep: o.dep, items: o.items.map(function (g) { return [g.id, g.name, g.price, g.files, g.pass ? 1 : 0]; }), rights: RIGHTS };
  if (st === '입금 대기') { r.account = ACCOUNT; if (cardOk_(o)) r.card = payapp_().id; var pp = paypalOf_(o); if (pp) r.paypal = pp; }
  if (o.card) r.by = 'card';
  if (ok) { var at = new Date((f.v[11] || f.v[0]).replace(' ', 'T') + '+09:00'); if (isNaN(at)) at = new Date(f.v[11] || f.v[0]); r.dls = keys_(o.items.map(function (g) { return g.id; })); r.passes = o.items.filter(function (g) { return g.pass; }).map(function (g) { return { id: g.id, until: GPXHOME.until(g.id, at) }; }); }
  return out_(r);
}
/* 휴대폰 입금 알림 글: 입금자명과 금액이 모두 맞는 주문이 꼭 하나일 때만 확인한다 */
function bank_(d) {
  var k = prop_('BANK_KEY'); if (!k || k.length < 12 || String(d.key) !== k) return out_({ success: false });
  PropertiesService.getScriptProperties().setProperty('BANK_SEEN', now_());
  var t = txt_(d.text, 500), q = t.replace(/\s/g, ''); if (!/입금/.test(q) || /출금|취소/.test(q)) return out_({ success: true, hit: 0 });
  var won = (t.match(/\d[\d,]*(?=\s*원)/g) || []).concat((t.match(/입금\s*[:\]]?\s*\d[\d,]*/g) || []).map(function (x) { return x.replace(/[^\d,]/g, ''); })).map(function (x) { return +x.replace(/,/g, ''); }), s = orders_(), n = s.getLastRow();
  var near = n < 2 ? [] : s.getRange(2, 1, n - 1, OH.length).getValues().filter(function (v) { return v[2] === '입금 대기' && won.indexOf(+v[9]) >= 0; }), hit = near.filter(function (v) { return v[4] && new RegExp(String(v[4]) + '(?!\\d)').test(q); });
  if (hit.length === 1) { var w = hit[0], r = paid_(String(w[1])); if (r && r.done) mail_(OWNER, '[자동 처리] ' + w[4] + ' ' + won_(+w[9]) + ' 상품을 보냈습니다', '휴대폰 입금 알림으로 확인했습니다.\n주문번호 ' + w[1] + '\n손님 메일: ' + (r.sent ? '보냄' : '못 보냄'), page_('상품을 보냈습니다', '<p>휴대폰 입금 알림으로 확인했습니다. 하실 일은 없습니다.</p><p>입금자명 ' + h_(w[4]) + ', ' + won_(+w[9]) + '<br>주문번호 ' + h_(w[1]) + '<br>손님 메일: ' + (r.sent ? '보냄' : '못 보냄') + '</p>')); return out_({ success: true, hit: 1 }); }
  near.reverse();
  if (near.length) { // 금액은 같은데 이름이 다르거나 겹친다: 저절로 보내지 않고 대표께 묻는다
    var c = CacheService.getScriptCache(), ck = 'n' + mac_(q, 'near').slice(0, 20);
    if (!c.get(ck)) { c.put(ck, '1', 21600); mail_(OWNER, '[확인 필요] 금액은 같은데 입금자명이 다릅니다', '통장을 보시고 맞는 주문을 눌러 주세요.\n' + near.slice(0, 5).map(function (v) { return v[4] + ' ' + won_(+v[9]) + ' ' + ownUrl_(String(v[1])); }).join('\n'), page_('어느 주문의 돈인지 골라 주세요', '<p>금액이 같은 입금이 들어왔지만 입금자명이 주문과 다릅니다. 통장을 보시고 맞는 주문만 눌러 주세요.</p>' + near.slice(0, 5).map(function (v) { return btn_(ownUrl_(String(v[1])), v[3] + ' (' + v[4] + ') ' + won_(+v[9])); }).join(''))); }
  }
  return out_({ success: true, hit: hit.length });
}
/* 대표 메일의 단추: 우리 홈의 확인 화면(/pay/owner/)이 부른다. 구글 화면은 계정이 여럿 로그인돼 있으면 열리지 않아 쓰지 않는다 */
function owner_(d) {
  var p = String(d.c || '').split('.'), f = p.length === 2 && p[1] === mac_('owner ' + p[0], secret_()).slice(0, 32) ? find_(p[0]) : null, r;
  if (!f) return out_({ success: false, message: '주문을 찾지 못했습니다. 메일의 단추를 다시 눌러 주세요.' });
  if (d.act === 'pay') { r = paid_(p[0]); f = find_(p[0]); }
  if (d.act === 'cancel' && f.v[2] !== '취소') { f.s.getRange(f.row, 3).setValue('취소'); SpreadsheetApp.flush(); f = find_(p[0]); }
  var o = load_(f.v);
  return out_({ success: true, no: o.no, status: f.v[2], name: o.name, email: o.email, dep: o.dep, total: o.total, receipt: f.v[7], items: o.items.map(function (g) { return [g.name, g.price]; }), done: !!(r && r.done), sent: !!(r && r.sent) });
}
/* 휴대폰 잇기. 서명 없이 부르면 대표 메일로 길만 보낸다. 서명이 맞으면 알림 받을 주소의 열쇠를 준다(없으면 스스로 만든다) */
function phone_(d) {
  var P = PropertiesService.getScriptProperties();
  if (!d.c) {
    var c = CacheService.getScriptCache(); if (c.get('phone')) return out_({ success: true }); c.put('phone', '1', 600);
    mail_(OWNER, '[휴대폰 잇기] 입금 확인을 자동으로', '입금 알림이 오는 안드로이드 휴대폰에서 여세요. 이 주소는 다른 사람에게 보내지 마세요.\n' + phoneUrl_(), page_('입금 확인을 자동으로', '<p>입금 알림이 오는 <b>안드로이드 휴대폰</b>에서 이 메일을 열고 단추를 누르세요. 화면에 나오는 차례대로 하시면 5분쯤 걸립니다.</p>' + btn_(phoneUrl_(), '휴대폰 잇기 시작') + '<p style="font-size:14px">이 주소는 다른 사람에게 보내지 마세요.</p>'));
    return out_({ success: true });
  }
  if (String(d.c) !== mac_('phone', secret_()).slice(0, 32)) return out_({ success: false, message: '주소가 맞지 않습니다. 메일의 단추를 다시 눌러 주세요.' });
  var k = P.getProperty('BANK_KEY'); if (d.act === 'new' || !k || !/^[A-Za-z0-9-]{12,80}$/.test(k)) { k = Utilities.getUuid().replace(/-/g, ''); P.setProperty('BANK_KEY', k); P.deleteProperty('BANK_SEEN'); }
  return out_({ success: true, key: k, seen: P.getProperty('BANK_SEEN') || '' });
}
/* 페이앱 결제 통보. 중계 서버(ops/rate/fn.ts 의 /payapp)가 그대로 넘긴다. success:true 일 때만 결제가 나아간다 */
function card_(d) {
  var a = payapp_(), no = function (m) { return out_({ success: false, message: m }); };
  if (!a || String(d.userid) !== a.id || String(d.linkkey) !== a.key || String(d.linkval) !== a.val) return no('key');
  var n = String(d.var1 || ''), f = /^B\d{6}-[0-9A-F]{8}$/.test(n) ? find_(n) : null, st = +d.pay_state, mul = txt_(d.mul_no, 30).replace(/\D/g, ''); if (!f) return no('order');
  var o = load_(f.v), wait = f.v[2] === '입금 대기' || f.v[2] === '기한 지남';
  if (st === 1) return wait && cardOk_(o) && +d.price === o.total ? out_({ success: true }) : no('closed');
  if (st === 4) {
    if (o.card === mul) return out_({ success: true });
    if (+d.price !== o.total || !wait || !mul) { mail_(OWNER, '[확인 필요] 카드 결제가 주문과 맞지 않습니다', '주문번호 ' + n + '\n주문 금액 ' + won_(o.total) + ', 결제 금액 ' + won_(+d.price || 0) + ', 주문 상태 ' + f.v[2] + '\n페이앱 결제번호 ' + mul + '\n페이앱 판매자 화면에서 확인하고 잘못된 결제는 취소해 주세요.'); return out_({ success: true }); }
    paid_(n, mul); return out_({ success: true });
  }
  if ((st === 9 || st === 64) && o.card === mul && f.v[2] !== '취소') { f.s.getRange(f.row, 3).setValue('취소'); SpreadsheetApp.flush(); mail_(OWNER, '[카드 취소] ' + n + ' ' + won_(o.total), '카드 결제가 취소되어 상품 받기를 닫았습니다.\n주문번호 ' + n); }
  if (st === 70 || st === 71) mail_(OWNER, '[카드 일부 취소] ' + n, '일부 취소가 들어왔습니다. 페이앱 판매자 화면을 확인해 주세요.\n주문번호 ' + n);
  return out_({ success: true });
}
/* 페이팔 결제 통보(Webhook). 주소의 서명을 아는 것은 페이팔과 대표뿐이고, 금액과 통화와 주문번호가 모두 맞아야 연다 */
function paypalKey_() { return mac_('paypal', secret_()).slice(0, 32); }
function paypalUrl_() {
  var c = CacheService.getScriptCache(); if (c.get('paypal')) return out_({ success: true }); c.put('paypal', '1', 600);
  var u = ScriptApp_() + '?pp=' + paypalKey_();
  mail_(OWNER, '[페이팔 잇기] 결제 통보 받을 주소', '페이팔 개발자 화면의 Webhook URL 칸에 넣는 주소입니다. 다른 사람에게 보내지 마세요.\n' + u + '\n\n고를 알림: Payment capture completed, refunded, reversed', page_('페이팔 결제 통보 받을 주소', '<p>페이팔 개발자 화면의 <b>Webhook URL</b> 칸에 그대로 넣으세요. 다른 사람에게 보내지 마세요.</p><p style="word-break:break-all;padding:12px;border:1px solid #ccd3dd">' + h_(u) + '</p><p>고를 알림: Payment capture completed, refunded, reversed</p>'));
  return out_({ success: true });
}
function ScriptApp_() { return 'https://script.google.com/macros/s/AKfycbxnUP6X57M3JTer8jl56So7u6NucBsU-rota2gJB8LC4-Cr-9x_79cWO_TGRRC6S2Kstg/exec'; }
function paypalHook_(k, raw) {
  var no = function (m) { return out_({ success: false, message: m }); }; if (String(k) !== paypalKey_()) return no('key');
  var d = JSON.parse(raw), r = d && d.resource || {}, t = String(d && d.event_type || ''), n = String(r.custom_id || ''), f = /^B\d{6}-[0-9A-F]{8}$/.test(n) ? find_(n) : null, a = r.amount || {}, id = txt_(r.id, 30).replace(/[^A-Z0-9]/g, '');
  if (!f) return out_({ success: true, skip: 1 });
  var o = load_(f.v), wait = f.v[2] === '입금 대기' || f.v[2] === '기한 지남';
  if (t === 'PAYMENT.CAPTURE.COMPLETED') {
    if (o.card === 'PP' + id) return out_({ success: true });
    if (!wait || !id || r.status !== 'COMPLETED' || a.currency_code !== 'USD' || a.value !== usd_(o.total)) { mail_(OWNER, '[확인 필요] 페이팔 결제가 주문과 맞지 않습니다', '주문번호 ' + n + '\n주문 금액 USD ' + usd_(o.total) + ', 결제 ' + txt_(a.currency_code, 5) + ' ' + txt_(a.value, 20) + ', 주문 상태 ' + f.v[2] + '\n페이팔 거래번호 ' + id + '\n페이팔에서 확인하고 잘못된 결제는 환불해 주세요.'); return out_({ success: true }); }
    paid_(n, 'PP' + id); mail_(OWNER, '[페이팔 결제] USD ' + a.value + ' ' + n, '해외 결제가 들어와 상품을 보냈습니다.\n주문번호 ' + n + '\n손님: ' + o.name + ' ' + o.email + '\n페이팔 거래번호 ' + id); return out_({ success: true, done: 1 });
  }
  if (t === 'PAYMENT.CAPTURE.REFUNDED' || t === 'PAYMENT.CAPTURE.REVERSED') {
    var all = a.value === usd_(o.total) && a.currency_code === 'USD';
    if (all && f.v[2] !== '취소') { f.s.getRange(f.row, 3).setValue('취소'); SpreadsheetApp.flush(); }
    mail_(OWNER, '[페이팔 ' + (all ? '취소' : '일부 환불') + '] ' + n, '페이팔에서 돈이 되돌아갔습니다: ' + txt_(a.currency_code, 5) + ' ' + txt_(a.value, 20) + (all ? '\n상품 받기를 닫았습니다.' : '\n상품 받기는 그대로 두었습니다. 페이팔 화면을 확인해 주세요.') + '\n주문번호 ' + n);
  }
  return out_({ success: true });
}
/* 접수기 doPost 가 먼저 부른다. 주문 일이 아니면 null */
function orderPost_(d) {
  return d._act === 'order' ? order_(d) : d._act === 'status' ? status_(d) : d._act === 'bank' ? bank_(d) : d._act === 'owner' ? owner_(d) : d._act === 'phone' ? phone_(d) : d._act === 'card' ? card_(d) : d._act === 'paypal' ? paypalUrl_() : d._act === 'ready' ? out_({ success: true, ready: true, file: !!master_(), auto: !!prop_('BANK_SEEN'), card: !!payapp_(), paypal: !!paypal_() }) : null;
}
