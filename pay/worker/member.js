/* 지팍스 회원·무료 쿠폰 — confirm.js(결제 승인 서버)와 같은 Cloudflare Workers(무료 요금제)에서 돕니다.
   규칙: 홈마다 무료 상품 1개(회원만) · 유료 결제가 끝나면 상품 가격에 따라 무료 서식 쿠폰을 줌
   비밀 값(파일에 적지 않음): MEMBER_SECRET, KAKAO_ID/KAKAO_KEY, NAVER_ID/NAVER_KEY, GOOGLE_ID/GOOGLE_KEY — 넣은 로그인만 열립니다.
   저장하는 것: 로그인 회사가 준 회원 번호를 되돌릴 수 없게 바꾼 값, 받은 서식, 쿠폰, 주문번호. 이름·전화·이메일은 받지 않습니다. */
export const TIERS = [[999000, 100], [499000, 50], [399000, 40], [299000, 30], [199000, 20], [99000, 10], [49900, 5], [39900, 4], [29900, 3], [19900, 2], [10000, 1]];
export const couponsFor = (price) => (TIERS.find((t) => price >= t[0]) || [0, 0])[1];
const SITE = 'https://www.gipax.kr/member/', DAY = 864e5;
const P = {
  kakao: { a: 'https://kauth.kakao.com/oauth/authorize', t: 'https://kauth.kakao.com/oauth/token', u: 'https://kapi.kakao.com/v2/user/me', id: (j) => j.id },
  naver: { a: 'https://nid.naver.com/oauth2.0/authorize', t: 'https://nid.naver.com/oauth2.0/token', u: 'https://openapi.naver.com/v1/nid/me', id: (j) => j.response && j.response.id },
  google: { a: 'https://accounts.google.com/o/oauth2/v2/auth', t: 'https://oauth2.googleapis.com/token', u: 'https://openidconnect.googleapis.com/v1/userinfo', id: (j) => j.sub, scope: 'openid' }
};
const cred = (env, p) => [env[p.toUpperCase() + '_ID'], env[p.toUpperCase() + '_KEY']];
export const providers = (env) => Object.keys(P).filter((p) => cred(env, p).every(Boolean));
const hex = (b) => [...new Uint8Array(b)].map((x) => x.toString(16).padStart(2, '0')).join('');
const enc = (s) => new TextEncoder().encode(s);
const sha = async (s) => hex(await crypto.subtle.digest('SHA-256', enc(s)));
const rnd = () => hex(crypto.getRandomValues(new Uint8Array(32)));
async function hmac(env, s) {
  const k = await crypto.subtle.importKey('raw', enc(env.MEMBER_SECRET), { name: 'HMAC', hash: 'SHA-256' }, false, ['sign']);
  return hex(await crypto.subtle.sign('HMAC', k, enc(s)));
}
const back = (q) => Response.redirect(SITE + '#' + new URLSearchParams(q), 302);

// 로그인 화면으로 보내고 돌아오기
export async function auth(request, env) {
  const u = new URL(request.url), now = Date.now(), db = env.DB;
  if (u.pathname === '/auth/start') {
    const p = u.searchParams.get('p'), c = u.searchParams.get('c') || '';
    if (!providers(env).includes(p) || !/^[0-9a-f]{64}$/.test(c)) return back({ e: 'login' });
    const s = rnd();
    await db.batch([db.prepare('DELETE FROM login WHERE exp<?').bind(now), db.prepare('INSERT INTO login(id,kind,c,agree,exp) VALUES(?,?,?,?,?)').bind(await sha(s), p, c, u.searchParams.get('a') === '1' ? 1 : 0, now + 6e5)]);
    const q = new URLSearchParams({ response_type: 'code', client_id: cred(env, p)[0], redirect_uri: u.origin + '/auth/cb/' + p, state: s });
    if (P[p].scope) q.set('scope', P[p].scope);
    return Response.redirect(P[p].a + '?' + q, 302);
  }
  const p = u.pathname.slice(9), s = u.searchParams.get('state') || '', code = u.searchParams.get('code');
  const L = P[p] && await db.prepare('DELETE FROM login WHERE id=? AND kind=? AND exp>=? RETURNING c,agree').bind(await sha(s), p, now).first();
  if (!L || !code) return back({ e: 'login' });
  try {
    const [id, key] = cred(env, p);
    const t = await (await fetch(P[p].t, { method: 'POST', headers: { 'Content-Type': 'application/x-www-form-urlencoded' }, body: new URLSearchParams({ grant_type: 'authorization_code', client_id: id, client_secret: key, redirect_uri: u.origin + '/auth/cb/' + p, code, state: s }) })).json();
    const j = await (await fetch(P[p].u, { headers: { Authorization: 'Bearer ' + t.access_token } })).json(), sub = P[p].id(j);
    if (!sub) return back({ e: 'login' });
    const uh = await hmac(env, p + ':' + sub);
    const has = await db.prepare('SELECT 1 FROM member WHERE uh=?').bind(uh).first();
    if (!has) {
      if (!L.agree) return back({ e: 'agree' });
      await db.prepare('INSERT INTO member(uh,at) VALUES(?,?) ON CONFLICT DO NOTHING').bind(uh, now).run();
    }
    const k = rnd();
    await db.prepare("INSERT INTO login(id,kind,c,uh,exp) VALUES(?,'code',?,?,?)").bind(await sha(k), L.c, uh, now + 12e4).run();
    return back({ k });
  } catch (e) { return back({ e: 'login' }); }
}

export async function who(request, env) {
  const m = /^Bearer ([0-9a-f]{64})$/.exec(request.headers.get('Authorization') || '');
  if (!m || !env.DB) return null;
  const r = await env.DB.prepare('SELECT s.uh FROM session s JOIN member m ON m.uh=s.uh WHERE s.id=? AND s.exp>=?').bind(await sha(m[1]), Date.now()).first();
  return r ? r.uh : null;
}

// 결제가 끝난 주문에 쿠폰 주기: 주문 하나에 한 번만
export async function grant(env, uh, orderId, product, price) {
  const n = couponsFor(price), now = Date.now(), db = env.DB;
  if (!n) return 0;
  const q = [db.prepare('INSERT INTO ord(id,uh,product,n,at) VALUES(?,?,?,?,?)').bind(orderId, uh, product, n, now)];
  for (let i = 0; i < n; i++) q.push(db.prepare('INSERT INTO coupon(id,uh,ord,exp) VALUES(?,?,?,?)').bind(orderId + '#' + i, uh, orderId, now + 365 * DAY));
  try { await db.batch(q); return n; } catch (e) {
    if (/UNIQUE|constraint/i.test(String(e && e.message) + String(e && e.cause))) return -1;
    throw e;
  }
}
// 취소된 주문: 아직 쓰지 않은 쿠폰만 거둠
export const revoke = (env, orderId) => env.DB.prepare('DELETE FROM coupon WHERE ord=? AND item IS NULL').bind(orderId).run();

const own = (env, uh, item) => env.DB.prepare('SELECT 1 FROM free WHERE uh=?1 AND item=?2 UNION SELECT 1 FROM coupon WHERE uh=?1 AND item=?2').bind(uh, item).first();
const state = async (env, uh) => {
  const [a, b, c] = await env.DB.batch([
    env.DB.prepare('SELECT count(*) n, min(exp) exp FROM coupon WHERE uh=? AND item IS NULL AND exp>=?').bind(uh, Date.now()),
    env.DB.prepare('SELECT scope,item FROM free WHERE uh=?').bind(uh),
    env.DB.prepare('SELECT item FROM coupon WHERE uh=? AND item IS NOT NULL').bind(uh)]);
  return { left: a.results[0].n, exp: a.results[0].exp, free: b.results, items: [...new Set([...b.results.map((x) => x.item).filter(Boolean), ...c.results.map((x) => x.item)])] };
};

// 회원 기능. 해당하지 않는 경로면 null
export async function member(path, b, request, env, { forms, scopes, payment }) {
  const db = env.DB, now = Date.now(), R = (body, status = 200) => [body, status];
  if (path === '/auth/token') {
    if (typeof b.k !== 'string' || typeof b.v !== 'string') return R({ message: '로그인을 다시 해 주세요.' }, 400);
    const x = await db.prepare("DELETE FROM login WHERE id=? AND kind='code' AND c=? AND exp>=? RETURNING uh").bind(await sha(b.k), await sha(b.v), now).first();
    if (!x) return R({ message: '로그인을 다시 해 주세요.' }, 400);
    const t = rnd();
    await db.batch([db.prepare('DELETE FROM session WHERE exp<?').bind(now), db.prepare('INSERT INTO session(id,uh,exp) VALUES(?,?,?)').bind(await sha(t), x.uh, now + 30 * DAY)]);
    return R({ token: t, ...(await state(env, x.uh)) });
  }
  if (path === '/providers') return R({ p: providers(env) });
  if (!['/me', '/free', '/coupon', '/form', '/order', '/logout', '/leave'].includes(path)) return null;
  const uh = await who(request, env);
  if (!uh) return R({ message: '로그인이 필요합니다.', code: 'login' }, 401);
  if (path === '/me') return R(await state(env, uh));
  if (path === '/logout') { await db.prepare('DELETE FROM session WHERE uh=?').bind(uh).run(); return R({ ok: true }); }
  if (path === '/leave') {
    // 무료 상품을 받은 기록(free)은 다시 가입해 여러 번 받는 일을 막으려고 1년 남깁니다
    await db.batch([db.prepare('DELETE FROM session WHERE uh=?').bind(uh), db.prepare('DELETE FROM coupon WHERE uh=?').bind(uh), db.prepare('DELETE FROM member WHERE uh=?').bind(uh), db.prepare('DELETE FROM free WHERE at<? AND uh NOT IN (SELECT uh FROM member)').bind(now - 365 * DAY)]);
    return R({ ok: true });
  }
  if (path === '/order') {
    const o = await payment(b);
    if (o.error) return R({ message: o.error, status: o.status }, 409);
    const n = await grant(env, uh, o.orderId, o.product, o.price);
    return R({ ok: true, given: Math.max(n, 0), already: n < 0, ...(await state(env, uh)) });
  }
  const item = b.item == null ? '' : String(b.item);
  if (item && !forms[item]) return R({ message: '없는 서식입니다.' }, 404);
  if (path === '/form') return (await own(env, uh, item)) ? R({ ok: true, ...forms[item] }) : R({ message: '먼저 무료로 받거나 쿠폰을 써 주세요.', code: 'none' }, 403);
  if (path === '/free') {
    const scope = String(b.scope || ''), shop = scope === 'library' || scope === 'forms';
    if (!scopes.includes(scope) || shop !== !!item) return R({ message: '없는 무료 상품입니다.' }, 404);
    if (item && await own(env, uh, item)) return R({ ok: true, ...(await state(env, uh)) });
    const r = await db.prepare('INSERT INTO free(uh,scope,item,at) VALUES(?,?,?,?) ON CONFLICT DO NOTHING RETURNING scope').bind(uh, scope, item, now).first();
    if (!r && item) return R({ message: '이 홈의 무료 상품 1개를 이미 받으셨습니다. 쿠폰이 있으면 더 받을 수 있습니다.', code: 'used' }, 409);
    return R({ ok: true, ...(await state(env, uh)) });
  }
  // 쿠폰 1장으로 서식 1종
  if (!item) return R({ message: '서식을 골라 주세요.' }, 400);
  if (await own(env, uh, item)) return R({ ok: true, had: true, ...(await state(env, uh)) });
  let r;
  try {
    r = await db.prepare('UPDATE coupon SET item=?1,used=?3 WHERE id=(SELECT id FROM coupon WHERE uh=?2 AND item IS NULL AND exp>=?3 ORDER BY exp,id LIMIT 1) RETURNING id').bind(item, uh, now).first();
  } catch (e) { if (await own(env, uh, item)) return R({ ok: true, had: true, ...(await state(env, uh)) }); throw e; }
  if (!r) return R({ message: '쓸 수 있는 쿠폰이 없습니다.', code: 'empty' }, 409);
  return R({ ok: true, ...(await state(env, uh)) });
}
