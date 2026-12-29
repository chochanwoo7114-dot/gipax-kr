/* 금융상품한눈에 실시간 중계. 받은 정보를 저장하지 않고 그때그때 불러와 넘긴다. 인증키는 FINLIFE_KEY 비밀 변수에만 있다. */
const API = 'https://finlife.fss.or.kr/finlifeapi/';
const GRP: Record<string, string> = { B: '020000', C: '030200', S: '030300', I: '050000' };
const SVC: Record<string, string> = { d: 'depositProductsSearch', s: 'savingProductsSearch', h: 'mortgageLoanProductsSearch', j: 'rentHouseLoanProductsSearch', c: 'creditLoanProductsSearch', b: 'busiLoanProductsSearch', co: 'companySearch' };
const SITES = ['https://www.gipax.kr', 'https://gipax.kr'];
/* 붙여 넣을 때 빈칸이나 따옴표가 섞여도 32자리 열쇠만 골라 쓴다 */
const RAW = Bun.env.FINLIFE_KEY || '', KEY = RAW.match(/[0-9a-f]{32}/i)?.[0] || '';
const flight = new Map<string, Promise<any>>(), seen = new Map<string, number[]>();

class Bad extends Error { constructor(public code: string) { super(code); } }

async function page(svc: string, grp: string, no: number, fin: string, key: string) {
  const q = new URLSearchParams({ auth: key, topFinGrpNo: grp, pageNo: String(no) });
  if (fin) q.set('financeCd', fin);
  let r: any;
  try {
    const x = await fetch(API + svc + '.json?' + q, { signal: AbortSignal.timeout(12000), redirect: 'error' });
    r = (await x.json())?.result;
  } catch { throw new Bad('net'); }
  if (!r) throw new Bad('net');
  if (r.err_cd !== '000') throw new Bad(String(r.err_cd));
  return r;
}
async function all(k: string, g: string, fin: string) {
  if (!KEY) throw new Bad('nokey');
  const id = k + g + fin;
  if (!flight.has(id)) {
    const p = (async () => {
      const a = await page(SVC[k], GRP[g], 1, fin, KEY), n = Math.min(Number(a.max_page_no) || 1, 20);
      const rest = await Promise.all(Array.from({ length: n - 1 }, (_, i) => page(SVC[k], GRP[g], i + 2, fin, KEY)));
      const R = [a, ...rest];
      return { base: R.flatMap(r => r.baseList || []), opt: R.flatMap(r => r.optionList || []) };
    })().finally(() => flight.delete(id));
    flight.set(id, p);
  }
  return flight.get(id)!;
}
const num = (v: any) => v === null || v === undefined || v === '' || isNaN(+v) ? '' : +v;
const pickMin = (a: any[]) => { const n = a.map(num).filter(v => v !== '') as number[]; return n.length ? Math.min(...n) : ''; };
const pickMax = (a: any[]) => { const n = a.map(num).filter(v => v !== '') as number[]; return n.length ? Math.max(...n) : ''; };

function shape(k: string, d: { base: any[]; opt: any[] }) {
  if (k === 'co') return d.base.filter(b => !/협회$/.test(String(b.kor_co_nm).trim())).map(b => [b.fin_co_no, b.kor_co_nm, b.homp_url || '', b.cal_tel || '']);
  const O = new Map<string, any[]>();
  for (const o of d.opt) { const i = o.fin_co_no + '|' + o.fin_prdt_cd; O.has(i) ? O.get(i)!.push(o) : O.set(i, [o]); }
  const out: any[] = [];
  for (const b of d.base) {
    const os = O.get(b.fin_co_no + '|' + b.fin_prdt_cd) || [], h = [b.fin_co_no, b.kor_co_nm, b.fin_prdt_nm];
    const lim = ({ '1': '', '2': '서민전용', '3': '일부제한' } as any)[b.join_deny] ?? '';
    if (k === 'd' || k === 's') {
      const y = os.filter(o => String(o.save_trm) === '12'), T = new Map<string, any[]>();
      for (const o of y) { const t = k === 's' ? o.rsrv_type_nm || '' : ''; T.has(t) ? T.get(t)!.push(o) : T.set(t, [o]); }
      for (const [t, r] of T) out.push([...h, pickMax(r.map(o => o.intr_rate)), pickMax(r.map(o => o.intr_rate2)), lim, t]);
    } else if (k === 'h' || k === 'j') {
      const A = k === 'h' ? os.filter(o => o.mrtg_type === 'A') : os; if (!A.length) continue;
      out.push([...h, pickMin(A.map(o => o.lend_rate_min)), pickMax(A.map(o => o.lend_rate_max)), pickMin(A.map(o => o.lend_rate_avg))]);
    } else if (k === 'c') {
      const o = os.find(o => o.crdt_lend_rate_type === 'A'); if (!o) continue;
      out.push([...h, [1, 4, 5, 6, 10].map(i => num(o['crdt_grad_' + i])), num(o.crdt_grad_avg), b.crdt_prdt_type_nm || '']);
    } else {
      /* 사업자대출은 상품 종류에 따라 평균이 두 자리 가운데 한 곳에 있다 */
      const a = os.map(o => num(o.val1_grad_avg) !== '' ? num(o.val1_grad_avg) : num(o.lend_rate_avg)).filter(v => v !== '');
      out.push([...h, a.length ? a[0] : '', b.loan_type || '', lim]);
    }
  }
  return out;
}
const now = () => new Date(Date.now() + 9 * 36e5).toISOString().slice(0, 16).replace('T', ' ');

Bun.serve({
  port: Number(Bun.env.PORT || 3000),
  async fetch(q) {
    const u = new URL(q.url), o = q.headers.get('origin') || '', H: Record<string, string> = { 'content-type': 'application/json; charset=utf-8', 'cache-control': 'no-store', 'x-content-type-options': 'nosniff', vary: 'Origin' };
    const send = (b: any, s = 200) => new Response(JSON.stringify(b), { status: s, headers: H });
    if (SITES.includes(o)) H['access-control-allow-origin'] = o;
    if (q.method !== 'GET') return send({ e: 'method' }, 405);
    const ip = (q.headers.get('x-real-ip') || q.headers.get('x-forwarded-for') || '').split(',')[0].trim(), t = Date.now(), a = (seen.get(ip) || []).filter(x => t - x < 60000);
    if (a.length >= 60) return send({ e: 'slow' }, 429);
    a.push(t); if (seen.size > 5000) seen.clear(); seen.set(ip, a);
    if (u.pathname === '/ok') return send({ key: !!KEY });
    if (u.pathname !== '/r') return send({ e: 'none' }, 404);
    if (!SITES.includes(o)) return send({ e: 'site' }, 403);
    const k = u.searchParams.get('k') || '', g = u.searchParams.get('g') || '', f = u.searchParams.get('f') || '';
    if (!Object.hasOwn(SVC, k) || !Object.hasOwn(GRP, g) || !/^\d{0,10}$/.test(f)) return send({ e: 'ask' }, 400);
    try { return send({ at: now(), k, g, r: shape(k, await all(k, g, f)) }); }
    catch (x) { return send({ e: x instanceof Bad ? x.code : 'net' }, 502); }
  }
});
