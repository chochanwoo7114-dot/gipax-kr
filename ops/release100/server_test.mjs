// 결제 승인 서버(pay/worker/confirm.js)를 가짜 결제사로 실제 돌려 봅니다. 진짜 결제사에는 아무것도 보내지 않습니다.
import fs from 'node:fs'; import os from 'node:os'; import path from 'node:path'; import { fileURLToPath, pathToFileURL } from 'node:url';
const R = path.join(path.dirname(fileURLToPath(import.meta.url)), '../..'), T = fs.mkdtempSync(path.join(os.tmpdir(), 'gpxsrv-'));
fs.mkdirSync(T + '/pay/worker', { recursive: true }); fs.writeFileSync(T + '/package.json', '{"type":"module"}');
for (const f of fs.readdirSync(R + '/pay/worker')) if (f.endsWith('.js')) fs.writeFileSync(T + '/pay/worker/' + f, fs.readFileSync(R + '/pay/worker/' + f, 'utf8').replace(/import FORMS from ['"][^'"]+['"][^;]*;/, 'const FORMS = {};'));
for (const f of ['gpx-home.js', 'gpx-global.js', 'coupon-rule.js']) fs.copyFileSync(R + '/pay/' + f, T + '/pay/' + f);
const { BUNDLE } = await import(pathToFileURL(T + '/pay/worker/bundle.js'));
const S = (await import(pathToFileURL(T + '/pay/worker/confirm.js'))).default, { DL } = await import(pathToFileURL(T + '/pay/worker/dl-list.js'));
let bank = {}, calls = 0;   // 가짜 결제사
let gate = null;   // OK 사인 목록. null 이면 읽지 못한 상태
globalThis.fetch = async (u, o = {}) => { u = String(u); if (u.endsWith('/pay/release.json')) return gate ? new Response(JSON.stringify(gate)) : new Response('', { status: 503 }); calls++;
  if (u.endsWith('/confirm')) { const b = JSON.parse(o.body); if (bank[b.orderId]) return new Response(JSON.stringify({ code: 'ALREADY_PROCESSED_PAYMENT', message: '이미 처리된 결제입니다.' }), { status: 400 });
    bank[b.orderId] = { paymentKey: b.paymentKey, orderId: b.orderId, totalAmount: b.amount, status: 'DONE', method: '카드', approvedAt: new Date().toISOString() }; return new Response(JSON.stringify(bank[b.orderId])); }
  const k = decodeURIComponent(u.split('/').pop()), d = Object.values(bank).find(x => x.paymentKey === k); return d ? new Response(JSON.stringify(d)) : new Response('{}', { status: 404 }); };
const env = { TOSS_SECRET_KEY: 'mock', DL_MASTER: 'mock-master', COUPON_SECRET: 'mock-coupon' }, O = 'https://www.gipax.kr';
const go = async (p, b, or = O, e = env) => { const r = await S.fetch(new Request('https://x.test' + p, { method: 'POST', headers: { Origin: or, 'Content-Type': 'application/json' }, body: JSON.stringify(b) }), e); return [r.status, await r.json()]; };
const src = fs.readFileSync(R + '/pay/worker/confirm.js', 'utf8'), s1 = src.slice(src.indexOf('PRICES = {')), P = Object.fromEntries([...s1.slice(0, s1.indexOf('\n};')).matchAll(/'([A-Z0-9-]+)':\s*(\d+)/g)].map(m => [m[1], +m[2]]));
gate = { ok: Object.keys(P) };
const id = (c, n) => `GPX-${c}-m0test${String(n).padStart(8, '0')}`; let n = 0, good = 0, tam = 0, dl = 0, miss = [], codes = Object.keys(P);
for (const c of codes) { const o = id(c, ++n), k0 = calls;
  const lo = await go('/', { paymentKey: 'k' + n, orderId: o, amount: P[c] - 10 }); if (lo[0] === 400 && calls === k0) tam++; else miss.push(c + ' 값을 낮춘 주문이 막히지 않음');
  const ok = await go('/', { paymentKey: 'k' + n, orderId: o, amount: P[c] }); if (ok[0] === 200 && ok[1].status === 'DONE') good++; else miss.push(c + ' 정상 결제가 안 됨');
  if (BUNDLE[c]) { const w = BUNDLE[c].filter((x) => DL.has(x)), g = (ok[1].dls || []).filter((x) => x.key).map((x) => x.code), q = await go('/dl', { paymentKey: 'k' + n, orderId: o, amount: P[c] }); if (w.length && w.every((x) => g.includes(x)) && (q[1].dls || []).length === g.length) dl++; else miss.push(c + ' 묶음 안 파일의 열쇠를 다 받지 못함'); }
  if (DL.has(c)) { if (ok[1].dl && ok[1].dl.key && ok[1].dl.code === c) dl++; else miss.push(c + ' 열쇠를 받지 못함'); } }
const c0 = codes.find(c => DL.has(c)), o0 = id(c0, 1e6); await go('/', { paymentKey: 'rk', orderId: o0, amount: P[c0] });
const again = await go('/', { paymentKey: 'rk', orderId: o0, amount: P[c0] }), other = await go('/', { paymentKey: 'z', orderId: id(c0, 1e6 + 1), amount: P[c0] }, 'https://evil.example'), re = await go('/dl', { paymentKey: 'rk', orderId: o0, amount: P[c0] }), fake = await go('/dl', { paymentKey: 'none', orderId: o0, amount: P[c0] });
bank[o0].status = 'CANCELED'; const can = await go('/dl', { paymentKey: 'rk', orderId: o0, amount: P[c0] }), nokey = await go('/', { paymentKey: 'q', orderId: id(c0, 1e6 + 2), amount: P[c0] }, O, {});
gate = { ok: [codes[1]] }; const k1 = calls, held = await go('/', { paymentKey: 'h1', orderId: id(codes[0], 1e6 + 3), amount: P[codes[0]] }), pass = await go('/', { paymentKey: 'h2', orderId: id(codes[1], 1e6 + 4), amount: P[codes[1]] });
gate = null; const k2 = calls, blind = await go('/', { paymentKey: 'h3', orderId: id(codes[1], 1e6 + 5), amount: P[codes[1]] }), gateOk = held[0] === 409 && pass[0] === 200 && k2 === k1 + 1 && blind[0] === 409 && calls === k2;
// 장바구니: 여러 상품을 한 번에
const { createHash } = await import('node:crypto'), GG = globalThis.GPXGLOBAL, priced = (c) => P[c] || GG.price(c), cid = (L, k) => `GPX-CART-${createHash('sha256').update([...L].sort().join(',')).digest('hex').slice(0, 24)}-m0cart${String(k).padStart(8, '0')}`, sum = (L) => L.reduce((a, c) => a + priced(c), 0);
const A = [codes.find((c) => DL.has(c)), 'GC-01', 'G-JP-03'], cost = sum(A), ct = {}; gate = { ok: A };
const same = codes.find((c) => c !== A[0] && DL.has(c) && P[c] === P[A[0]]), k3 = calls;
ct.low = (await go('/', { paymentKey: 'c0', orderId: cid(A, 1), amount: cost - 10, items: A }))[0] === 400 && calls === k3;
ct.swap = !same || (await go('/', { paymentKey: 'c0', orderId: cid(A, 1), amount: cost, items: [same, A[1], A[2]] }))[0] === 400;
ct.noitems = (await go('/', { paymentKey: 'c0', orderId: cid(A, 1), amount: cost }))[0] === 400;
ct.dup = (await go('/', { paymentKey: 'c0', orderId: cid(['GC-01', 'GC-01'], 2), amount: priced('GC-01') * 2, items: ['GC-01', 'GC-01'] }))[0] === 400;
ct.unknown = (await go('/', { paymentKey: 'c0', orderId: cid(['GC-99'], 3), amount: 1000, items: ['GC-99'] }))[0] === 400;
ct.many = (await go('/', { paymentKey: 'c0', orderId: cid(codes.slice(0, 21), 4), amount: sum(codes.slice(0, 21)), items: codes.slice(0, 21) }))[0] === 400;
ct.coupon = (await go('/', { paymentKey: 'c0', orderId: cid(A, 1), amount: Math.round(cost * .6), items: A, coupon: 'x.y' }))[0] === 400;
const y = await go('/', { paymentKey: 'c1', orderId: cid(A, 5), amount: cost, items: [...A].reverse() }); ct.good = y[0] === 200 && y[1].totalAmount === cost && y[1].status === 'DONE';
ct.keys = !!y[1].dls && y[1].dls.length === 1 && y[1].dls[0].code === A[0] && !!y[1].dls[0].key;
ct.replay = (await go('/', { paymentKey: 'c1', orderId: cid(A, 5), amount: cost, items: A }))[0] === 400;
ct.redl = (await go('/dl', { paymentKey: 'c1', orderId: cid(A, 5), amount: cost, items: A }))[1].dls?.length === 1;
ct.redlswap = !same || (await go('/dl', { paymentKey: 'c1', orderId: cid(A, 5), amount: cost, items: [same, A[1], A[2]] }))[0] === 400;
bank[cid(A, 5)].status = 'CANCELED'; ct.cancel = (await go('/dl', { paymentKey: 'c1', orderId: cid(A, 5), amount: cost, items: A }))[0] === 409;
gate = { ok: A.slice(0, 2) }; const k4 = calls; ct.gate = (await go('/', { paymentKey: 'c2', orderId: cid(A, 6), amount: cost, items: A }))[0] === 409 && calls === k4;
gate = null; ct.blind = (await go('/', { paymentKey: 'c3', orderId: cid(A, 7), amount: cost, items: A }))[0] === 409;
ct.origin = (await go('/', { paymentKey: 'c4', orderId: cid(A, 8), amount: cost, items: A }, 'https://evil.example'))[0] === 403;
fs.rmSync(T, { recursive: true });
console.log(JSON.stringify({ products: codes.length, good: good === codes.length, tamper: tam === codes.length && other[0] === 403, gate: gateOk, replay: again[0] === 400 && !again[1].dl, dlkey: re[0] === 200 && !!re[1].dl.key && fake[0] === 404 && can[0] === 409 && nokey[0] === 503 && !miss.some(x => /열쇠/.test(x)), dl, cart: Object.values(ct).every(Boolean), ct, miss: miss.slice(0, 8) }));
