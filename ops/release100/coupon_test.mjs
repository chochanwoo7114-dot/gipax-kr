// 쿠폰(낸 값 빼주기·첫 구매·단체)을 가짜 결제사와 임시 데이터베이스로 실제 돌려 봅니다: node ops/release100/coupon_test.mjs
import fs from 'node:fs'; import os from 'node:os'; import path from 'node:path'; import { fileURLToPath, pathToFileURL } from 'node:url'; import { createHash } from 'node:crypto';
const R = path.join(path.dirname(fileURLToPath(import.meta.url)), '../..'), T = fs.mkdtempSync(path.join(os.tmpdir(), 'gpxcp-'));
fs.mkdirSync(T + '/pay/worker', { recursive: true }); fs.writeFileSync(T + '/package.json', '{"type":"module"}');
for (const f of fs.readdirSync(R + '/pay/worker')) if (f.endsWith('.js')) fs.writeFileSync(T + '/pay/worker/' + f, fs.readFileSync(R + '/pay/worker/' + f, 'utf8').replace(/import FORMS from ['"][^'"]+['"][^;]*;/, 'const FORMS = {};'));
for (const f of ['gpx-home.js', 'gpx-global.js', 'coupon-rule.js']) fs.copyFileSync(R + '/pay/' + f, T + '/pay/' + f);
let sq; try { sq = await import('node:sqlite'); } catch (e) { console.log(JSON.stringify({ skip: 'node 22 이상에서만 돕니다' })); process.exit(0); }
const db = new sq.DatabaseSync(':memory:'); db.exec(fs.readFileSync(R + '/pay/worker/schema.sql', 'utf8'));
const st = (q, a = []) => { const nums = /\?\d/.test(q), go = (m) => { const s = db.prepare(q); return nums ? s[m](Object.fromEntries(a.map((v, i) => ['?' + (i + 1), v]))) : s[m](...a); };
  return { bind: (...b) => st(q, b), first: async () => go('get') || null, run: async () => ({ meta: { changes: Number(go('run').changes) } }), all: async () => ({ results: go('all') }), _r: () => go(/^\s*SELECT/i.test(q) ? 'all' : 'run') }; };
const DB = { prepare: (q) => st(q), batch: async (L) => { db.exec('BEGIN'); try { const o = L.map((x) => ({ results: x._r() })); db.exec('COMMIT'); return o; } catch (e) { db.exec('ROLLBACK'); throw e; } } };
const S = (await import(pathToFileURL(T + '/pay/worker/confirm.js'))).default, C = globalThis.CPRULE;
let bank = {}, fail = false; const gate = { ok: ['JODAL-TENK', 'SK-MONTH', 'INSA-KIT', 'SK-AUDIT', 'BZ-Y1', 'JODAL-SUB', 'TAX-TENK', 'CEO-CHECK', 'AUCTION-TENK'] };
globalThis.fetch = async (u, o = {}) => { u = String(u); if (u.endsWith('release.json')) return new Response(JSON.stringify(gate));
  if (u.endsWith('/confirm')) { const b = JSON.parse(o.body); if (fail) return new Response('{"code":"REJECT_CARD_PAYMENT","message":"거절"}', { status: 403 }); if (bank[b.orderId]) return new Response('{"code":"ALREADY_PROCESSED_PAYMENT","message":"이미 처리"}', { status: 400 });
    bank[b.orderId] = { paymentKey: b.paymentKey, orderId: b.orderId, totalAmount: b.amount, status: 'DONE', method: '카드', approvedAt: new Date().toISOString() }; return new Response(JSON.stringify(bank[b.orderId])); }
  const k = decodeURIComponent(u.split('/').pop()), d = Object.values(bank).find((x) => x.paymentKey === k); return d ? new Response(JSON.stringify(d)) : new Response('{}', { status: 404 }); };
const env = { TOSS_SECRET_KEY: 'm', DL_MASTER: 'm', COUPON_SECRET: 'm', MEMBER_SECRET: 'm', DB }; let n = 0;
const go = async (p, b, tok) => { const r = await S.fetch(new Request('https://x.test' + p, { method: 'POST', headers: { Origin: 'https://www.gipax.kr', 'Content-Type': 'application/json', ...(tok ? { Authorization: 'Bearer ' + tok } : {}) }, body: JSON.stringify(b) }), env); return [r.status, await r.json()]; };
const buy = (id, amount, coupon, tok, oid) => { const orderId = oid || `GPX-${id}-m0cp${String(++n).padStart(8, '0')}`; return go('/', { paymentKey: 'pk' + orderId, orderId, amount, coupon }, tok).then((r) => (r.oid = orderId, r)); };
const join = (h, days) => { const t = createHash('sha256').update('tok' + h).digest('hex'); db.prepare('INSERT INTO member VALUES(?,?)').run(h, Date.now() - days * 864e5); db.prepare('INSERT INTO session VALUES(?,?,?)').run(createHash('sha256').update(t).digest('hex'), h, Date.now() + 1e9); return t; };
const x = {}, src = fs.readFileSync(R + '/pay/worker/confirm.js', 'utf8'), P = (c) => +new RegExp(`'${c}':\\s*(\\d+)`).exec(src)[1];
// 낸 값 빼주기
const a = await buy('JODAL-TENK', P('JODAL-TENK')), u = a[1].up; x.up_given = a[0] === 200 && u && u.won === 10000;
x.up_file_none = !(await buy('INSA-KIT', P('INSA-KIT')))[1].up;
const y1 = P('BZ-Y1'), cut = Math.floor(Math.min(10000, y1 * .3) / 10) * 10; const q = await go('/cp', { code: u.code, id: 'BZ-Y1' }); x.up_quote = q[0] === 200 && q[1].cut === cut;
x.up_same = (await go('/cp', { code: u.code, id: 'JODAL-TENK' }))[0] === 400; x.up_low = (await buy('AUCTION-TENK', 0 + P('AUCTION-TENK') - 3000, u.code))[0] === 400;
x.up_wrong = (await buy('BZ-Y1', y1 - cut - 10, u.code))[0] === 400; x.up_forge = (await buy('BZ-Y1', y1 - cut, u.code.slice(0, -1) + (u.code.endsWith('A') ? 'B' : 'A')))[0] === 400;
fail = true; x.up_reject = (await buy('BZ-Y1', y1 - cut, u.code))[0] === 403; fail = false; x.up_freed = !db.prepare("SELECT count(*) n FROM cp_use WHERE kind='up'").get().n;
const two = await Promise.all([buy('BZ-Y1', y1 - cut, u.code), buy('SK-AUDIT', P('SK-AUDIT') - 10000, u.code)]); x.up_once = two.filter((r) => r[0] === 200).length === 1;
x.up_again = (await buy('CEO-CHECK', P('CEO-CHECK') - 10000, u.code))[0] === 400;
const won = two.find((r) => r[0] === 200), wid = won.oid; x.up_redl = (await go('/dl', { paymentKey: 'pk' + wid, orderId: wid, amount: bank[wid].totalAmount, coupon: u.code }))[0] === 200;
x.up_refresh = /이미 처리/.test((await go('/', { paymentKey: 'pk' + wid, orderId: wid, amount: bank[wid].totalAmount, coupon: u.code }))[1].message || '');
bank[wid].status = 'CANCELED'; await S.fetch(new Request('https://x.test/hook', { method: 'POST', body: JSON.stringify({ data: { paymentKey: 'pk' + wid } }) }), env); x.up_back = (await go('/cp', { code: u.code, id: 'BZ-Y1' }))[0] === 200;
bank[a.oid].status = 'CANCELED'; x.up_refund = (await go('/cp', { code: u.code, id: 'BZ-Y1' }))[0] === 400;
const b1 = await buy('AUCTION-TENK', P('AUCTION-TENK')), b2 = await go('/dl', { paymentKey: 'pk' + b1.oid, orderId: b1.oid, amount: P('AUCTION-TENK') }); x.up_stable = b2[1].up?.code === b1[1].up.code;
// 첫 구매
const t1 = join('h1', 1), t2 = join('h2', 20), f = P('INSA-KIT') - 3000; x.first_login = (await buy('INSA-KIT', f, 'FIRST'))[0] === 400; x.first_late = (await buy('INSA-KIT', f, 'FIRST', t2))[0] === 400;
x.first_ok = (await buy('INSA-KIT', f, 'FIRST', t1))[0] === 200; x.first_once = (await buy('BZ-Y1', y1 - 3000, 'FIRST', t1))[0] === 400; const t3 = join('h3', 1); x.first_work = (await buy('SK-AUDIT', P('SK-AUDIT') - 3000, 'FIRST', t3))[0] === 400;
await buy('INSA-KIT', P('INSA-KIT'), undefined, t3); x.first_second = (await buy('BZ-Y1', y1 - 3000, 'FIRST', t3))[0] === 400;
const t4 = join('h4', 1), ff = await Promise.all([buy('INSA-KIT', f, 'FIRST', t4), buy('BZ-Y1', y1 - 3000, 'FIRST', t4)]); x.first_race = ff.filter((r) => r[0] === 200).length === 1;
// 단체
db.prepare('INSERT INTO org_code VALUES(?,?,?,?,1)').run('TEST-ABCD2345', '시험 조합', 10, '2999-12-31'); db.prepare('INSERT INTO org_code VALUES(?,?,?,?,1)').run('OLD-ABCD2345', '지난 조합', 10, '2020-01-01');
const og = (c, p = P(c)) => p - Math.floor(p / 100) * 10; const ten = (p) => p - Math.floor(p * .1 / 10) * 10;
x.org_file = (await buy('INSA-KIT', ten(P('INSA-KIT')), 'TEST-ABCD2345'))[0] === 200; x.org_many = (await buy('INSA-KIT', ten(P('INSA-KIT')), 'TEST-ABCD2345'))[0] === 200; x.org_pass = (await buy('JODAL-SUB', ten(P('JODAL-SUB')), 'TEST-ABCD2345'))[0] === 200;
x.org_work = (await buy('SK-AUDIT', ten(P('SK-AUDIT')), 'TEST-ABCD2345'))[0] === 400; x.org_old = (await buy('INSA-KIT', ten(P('INSA-KIT')), 'OLD-ABCD2345'))[0] === 400; x.org_none = (await buy('INSA-KIT', ten(P('INSA-KIT')), 'NONE-ABCD2345'))[0] === 400;
x.org_count = db.prepare("SELECT count(*) n FROM cp_use WHERE kind='org' AND name='TEST-ABCD2345'").get().n === 3; x.none = ['up', 'first', 'org'].every((k) => !C.off({ k, w: 1e4, p: 'A' }, 'TAX-TENK', 1e5, true));
// 예전 40%·50% 쿠폰도 그대로
const old = (await buy('INSA-KIT', P('INSA-KIT')))[1].coupon; const op = Math.round(y1 * (100 - old.rate) / 100 / 10) * 10; x.old = (await buy('BZ-Y1', op, old.code))[0] === 200; x.old_once = (await buy('BZ-Y1', op, old.code))[0] === 400;
fs.rmSync(T, { recursive: true }); const bad = Object.keys(x).filter((k) => !x[k]); console.log(JSON.stringify({ ok: !bad.length, n: Object.keys(x).length, bad })); process.exit(bad.length ? 1 : 0);
