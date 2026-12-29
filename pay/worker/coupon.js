/* 쿠폰 확인과 사용 처리 — confirm.js 가 부릅니다. 규칙과 금액은 ../coupon-rule.js 한 곳.
   쿠폰은 결제를 승인하기 '전에' 잡아 두고(D1 의 기본 키라 동시에 두 번 쓸 수 없음), 승인이 실패하면 풀어 줍니다. */
import '../coupon-rule.js';
import { who } from './member.js';
const C = globalThis.CPRULE, DAY = 864e5, kst = (t) => new Date(t + 9 * 36e5).toISOString().slice(0, 10);
export const ORG_CODE = /^[A-Z0-9]{2,12}-[A-Z0-9]{8}$/;
const no = (message) => ({ message });

// 낸 값 빼주기 쿠폰 내용. 승인 시각으로 기한을 정하므로 같은 주문이면 언제 만들어도 같은 코드(= 한 번만 씀)
export function upBody(product, price, file, d) {
  if (!C.gives(product, price, file) || d.status !== 'DONE') return null;
  return { k: 'up', w: d.totalAmount, p: product, e: kst(Date.parse(d.approvedAt) + C.UP.days * DAY), o: d.orderId.slice(-12), y: d.paymentKey };
}
// 쿠폰을 읽어 { cut, use } 또는 { message }. re=true 는 이미 승인한 주문을 다시 볼 때(기한·사용 여부를 다시 따지지 않음)
export async function readCut({ env, request, code, id, price, file, orderId, read, ask, re }) {
  if (code === 'FIRST') {
    const cut = C.off({ k: 'first' }, id, price, file);
    if (!cut) return no('첫 구매 쿠폰은 10,000원 이상 상품에 씁니다. 사람이 직접 하는 일과 일부 상품은 빠집니다.');
    if (re) return { cut };
    const uh = env.DB && env.MEMBER_SECRET ? await who(request, env) : null;
    if (!uh) return no('첫 구매 쿠폰은 회원으로 로그인하면 쓸 수 있습니다.');
    const m = await env.DB.prepare('SELECT at,(SELECT count(*) FROM ord WHERE uh=?1 AND id<>?2) n FROM member WHERE uh=?1').bind(uh, orderId || '').first();
    if (!m || m.n) return no('첫 구매 쿠폰은 처음 사실 때 한 번만 씁니다.');
    if (Date.now() - m.at > C.FIRST.days * DAY) return no('첫 구매 쿠폰은 가입하고 14일 안에 씁니다.');
    return { cut, use: { id: 'first:' + uh, kind: 'first', name: '' } };
  }
  if (ORG_CODE.test(code)) {
    const o = env.DB ? await env.DB.prepare('SELECT * FROM org_code WHERE code=?').bind(code).first() : null;
    if (!o || (!re && (!o.live || o.until < kst(Date.now())))) return no('단체 코드를 확인해 주세요. 기한이 지났거나 없는 코드입니다.');
    const cut = C.off({ k: 'org', r: o.rate }, id, price, file);
    return cut ? { cut, name: o.name, exp: o.until, use: { id: 'org:' + code + ':' + orderId, kind: 'org', name: code } } : no('이 상품에는 단체 쿠폰을 쓸 수 없습니다.');
  }
  const c = await read(env, code);
  if (!c || c.k !== 'up') return null; // 40%·50% 쿠폰이거나 잘못된 코드
  const cut = C.off(c, id, price, file);
  if (!cut) return no('낸 값 빼주기 쿠폰은 30,000원 이상인 다른 상품에 씁니다.');
  if (re) return { cut };
  if (c.e < kst(Date.now())) return no('쿠폰 기한이 지났습니다.');
  if (!env.DB) return no('쿠폰 확인을 준비하고 있습니다.');
  const src = await ask(env, c.y); // 먼저 산 상품을 환불했으면 쓰지 못함
  if (!src || src.status !== 'DONE') return no('먼저 산 상품의 결제가 취소되어 이 쿠폰은 쓸 수 없습니다.');
  return { cut, use: { id: 'up:' + code.split('.')[1], kind: 'up', name: '' } };
}
// 이미 다른 주문에 쓴 쿠폰인지
export async function spent(env, use, orderId) {
  const r = await env.DB.prepare('SELECT ord FROM cp_use WHERE id=?').bind(use.id).first(); return !!r && r.ord !== orderId;
}
// 잡아 두기: 새로 잡으면 'new', 같은 주문이 다시 온 것이면 'same', 다른 주문에 쓴 쿠폰이면 ''
export async function hold(env, use, o) {
  const r = await env.DB.prepare('INSERT OR IGNORE INTO cp_use(id,kind,name,ord,product,amount,cut,at) VALUES(?,?,?,?,?,?,?,?)').bind(use.id, use.kind, use.name, o.orderId, o.product, o.amount, o.cut, Date.now()).run();
  return r.meta.changes ? 'new' : (await spent(env, use, o.orderId)) ? '' : 'same';
}
export const release = (env, orderId) => env.DB.prepare('DELETE FROM cp_use WHERE ord=?').bind(orderId).run();
