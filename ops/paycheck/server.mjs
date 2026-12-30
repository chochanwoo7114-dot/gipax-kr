// 결제 시험용 가짜 결제사와 진짜 승인 서버 코드(pay/worker/confirm.js)를 이 컴퓨터 안에서만 연다. 진짜 결제사에는 아무것도 보내지 않는다.
import fs from 'node:fs'; import os from 'node:os'; import path from 'node:path'; import http from 'node:http'; import { fileURLToPath, pathToFileURL } from 'node:url';
const R = path.join(path.dirname(fileURLToPath(import.meta.url)), '../..'), T = fs.mkdtempSync(path.join(os.tmpdir(), 'paychk-'));
fs.mkdirSync(T + '/pay/worker', { recursive: true }); fs.writeFileSync(T + '/package.json', '{"type":"module"}');
for (const f of fs.readdirSync(R + '/pay/worker')) if (f.endsWith('.js')) fs.writeFileSync(T + '/pay/worker/' + f, fs.readFileSync(R + '/pay/worker/' + f, 'utf8').replace(/import FORMS from ['"][^'"]+['"][^;]*;/, 'const FORMS = {};'));
for (const f of ['gpx-home.js', 'gpx-global.js', 'coupon-rule.js']) fs.copyFileSync(R + '/pay/' + f, T + '/pay/' + f);
const S = (await import(pathToFileURL(T + '/pay/worker/confirm.js'))).default;
let bank = {}, mode = 'ok', gate = { ok: [] }, calls = 0;
globalThis.fetch = async (u, o = {}) => { u = String(u);
  if (u.endsWith('/pay/release.json')) return new Response(JSON.stringify(gate));
  calls++;
  if (mode === 'down') throw new Error('network');
  if (u.endsWith('/confirm')) { const b = JSON.parse(o.body);
    if (mode === 'reject') return new Response(JSON.stringify({ code: 'REJECT_CARD_PAYMENT', message: '한도초과 혹은 잔액부족으로 결제에 실패했습니다.' }), { status: 403 });
    if (bank[b.orderId]) return new Response(JSON.stringify({ code: 'ALREADY_PROCESSED_PAYMENT', message: '이미 처리된 결제 입니다.' }), { status: 400 });
    const va = mode === 'va'; bank[b.orderId] = { paymentKey: b.paymentKey, orderId: b.orderId, totalAmount: b.amount, status: va ? 'WAITING_FOR_DEPOSIT' : 'DONE', method: va ? '가상계좌' : '카드', approvedAt: va ? null : new Date().toISOString() };
    return new Response(JSON.stringify(bank[b.orderId])); }
  const k = decodeURIComponent(u.split('/').pop()), d = Object.values(bank).find((x) => x.paymentKey === k); return d ? new Response(JSON.stringify(d)) : new Response('{}', { status: 404 }); };
const env = { TOSS_SECRET_KEY: 'mock', DL_MASTER: 'mock-master', COUPON_SECRET: 'mock-coupon' };
http.createServer(async (q, a) => { let b = []; for await (const c of q) b.push(c); b = Buffer.concat(b);
  if (q.url.startsWith('/__set')) { const j = JSON.parse(b.toString() || '{}'); if (j.mode) mode = j.mode; if (j.gate) gate = { ok: j.gate, pass: j.pass === true }; if (j.paid) for (const x of Object.values(bank)) if (x.orderId === j.paid) { x.status = 'DONE'; x.approvedAt = new Date().toISOString(); } if (j.cancel && bank[j.cancel]) bank[j.cancel].status = 'CANCELED'; a.end(JSON.stringify({ calls, n: Object.keys(bank).length })); return; }
  let r; try { r = await S.fetch(new Request('http://pay.test' + q.url, { method: q.method, headers: Object.fromEntries(Object.entries(q.headers).filter(([k]) => !/^(host|content-length|connection)$/.test(k))), body: /GET|HEAD|OPTIONS/.test(q.method) ? undefined : b }), env); } catch (e) { r = new Response(JSON.stringify({ message: '서버 오류' }), { status: 500 }); }
  a.writeHead(r.status, Object.fromEntries(r.headers)); a.end(Buffer.from(await r.arrayBuffer())); }).listen(+process.argv[2] || 8911, '127.0.0.1', () => console.log('열림'));
