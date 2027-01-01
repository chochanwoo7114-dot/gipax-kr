#!/usr/bin/env python3
"""상품 출고 전 체크리스트 100: 파는 상품 하나하나를 100가지로 검사하고, 다 통과한 상품에만 OK 를 줍니다.
쓰는 법: python3 ops/release100/check.py               전 상품 검사
         python3 ops/release100/check.py --no-web      화면 검사 빼고 빠르게
         python3 ops/release100/check.py --out 폴더     결과 파일(result.json, result.md)을 둘 곳
환경 변수 DL_MASTER 가 있으면 잠긴 상품 파일을 풀어 안의 문서까지 봅니다. 없으면 그 항목은 '확인 못 함'으로 남고 OK 를 주지 않습니다.
다른 저장소의 홈은 GIP_ROOT(기본: 이 저장소의 윗폴더) 와 그 아래 ext/ 에서 찾습니다.
결과는 세 가지입니다: 통과 / 실패 / 확인 못 함(이 컴퓨터에서 볼 수 없거나 아직 준비되지 않은 것). 확인 못 함을 통과로 세지 않습니다."""
import argparse, collections, datetime, hashlib, hmac, html, io, json, os, re, subprocess, sys, zipfile
from html.parser import HTMLParser
from urllib.parse import unquote, urlparse
R = os.path.abspath(os.path.join(os.path.dirname(__file__), '../..')); os.chdir(R)
ROOT = os.environ.get('GIP_ROOT', os.path.dirname(R)); KST = datetime.timezone(datetime.timedelta(hours=9))
HOSTS = {'www.gipax.kr': 'gipax-kr', 'gipax.kr': 'gipax-kr', 'baroapp.kr': 'baroapp-kr', 'bizauto.co.kr': 'bizauto-co-kr', 'bojo24.co.kr': 'bojo24', 'gipguard.kr': 'gipguard-kr', 'globalinvestpartner.com': 'globalinvestpartner-com',
         'intelcore.kr': 'intelcore-kr', 'kidsmoneyai.com': 'kidsmoneyai-kr', 'matgimai.com': 'matgimai-com', 'newsengineai.com': 'newsengineai-com', 'policyfund.co.kr': 'policyfund-co-kr', 'ceo100portal.kr': 'ceo100portal-com'}
TYPES = dict(html='text/html; charset=utf-8', js='text/javascript; charset=utf-8', css='text/css; charset=utf-8', json='application/json', svg='image/svg+xml', png='image/png', jpg='image/jpeg', webp='image/webp', woff2='font/woff2', txt='text/plain', webmanifest='application/manifest+json', ico='image/x-icon')
SELLER = dict(name='국회일보사', ceo='조찬우', biz='868-15-02223', tel='02-783-3114')
LIST = json.load(open(os.path.join(os.path.dirname(__file__), 'list.json'), encoding='utf-8'))   # [번호, 갈래, 이름, 보는 법]
NAME = {x[0]: x[2] for x in LIST}
rd = lambda p: open(p, encoding='utf-8', errors='replace').read()

def repo(name):
    for b in (R if name == os.path.basename(R) or name == 'gipax-kr' else '', os.path.join(ROOT, name), os.path.join(ROOT, 'ext', name)):
        if b and os.path.isdir(b): return os.path.realpath(b)
def find(url):
    u = urlparse(url); p = unquote(u.path)
    if u.netloc == 'chochanwoo7114-dot.github.io':
        r = repo(p.strip('/').split('/')[0]); p = '/' + '/'.join(p.strip('/').split('/')[1:])
    else: r = repo(HOSTS.get(u.netloc, '?'))
    if not r: return None, None
    return r, local(r, p)
def local(r, p):
    b = os.path.join(r, p.lstrip('/'))
    for x in (b, b.rstrip('/') + '.html', os.path.join(b, 'index.html')):
        if os.path.isfile(x): return x

class Page(HTMLParser):
    def __init__(s): super().__init__(); s.t = []
    def handle_starttag(s, t, a): s.t.append((t, dict(a)))
def text(src): return re.sub(r'\s+', ' ', html.unescape(re.sub(r'(?is)<(script|style|noscript)\b.*?</\1>|<!--.*?-->|<[^>]+>', ' ', src)))
NEG = re.compile(r'\?|아닙|아니|않|없|금지|불가|안 됩|안됩|드리지|못|말|주의|조심|사기|의심|거르|피하')
def claims(t, pats):
    """부정하거나 조심하라는 문장이 아닌데 약속처럼 쓴 표현"""
    out = []
    for m in re.finditer(pats, t):
        if NEG.search(t[m.end():m.end() + 40]) or re.search(r'사기|의심|조심|주의|광고|‘|“|"|「', t[max(0, m.start() - 30):m.start()]): continue
        out.append(t[max(0, m.start() - 12):m.end() + 14].strip())
    return out
BAN = r'수익(을|이|률을)? ?보장|원금 ?(을 )?보장|선정(을)? ?보장|합격(을)? ?보장|승인(을)? ?보장|100 ?% ?(보장|환급|선정|합격|승인|해결)|무조건 (수익|선정|합격|환급|승인)|업계 ?1위|국내 ?1위|(세계|국내|업계) ?최초|최저가 ?보장'
SECRET = r'(live|test)_g?sk_[A-Za-z0-9]{6,}|AKIA[0-9A-Z]{16}|AIza[0-9A-Za-z_\-]{30,}|ghp_[A-Za-z0-9]{30,}|sk-[A-Za-z0-9]{24,}|-----BEGIN [A-Z ]*PRIVATE KEY'

MADEJ = json.load(open('ops/made/made.json', encoding='utf-8')); BUN = json.loads(re.search(r'BUNDLE = (\{.*?\});', rd('pay/worker/bundle.js'), re.S)[1])
def load():
    o = subprocess.run(['node', '-e', "global.window={};require('./pay/products.js');require('./pay/gpx-home.js');const H=window.GPXHOME||globalThis.GPXHOME,G=window.GIPAX_PAY;G._h=Object.fromEntries(G.groups.flatMap(g=>g.items).map(i=>[i.id,H.price(i.id)]));console.log(JSON.stringify(G))"], capture_output=True, text=True)
    if o.returncode: sys.exit('상품표를 읽지 못했습니다: ' + o.stderr[-300:])
    return json.loads(o.stdout)

# ───────── 공통(결제 센터와 승인 서버) ─────────
def common(G):
    C = {}; S = G['seller']; pay = rd('pay/index.html'); shop = rd('pay/shop/index.html'); ok = rd('pay/success.html'); bad = rd('pay/fail.html'); w = rd('pay/worker/confirm.js'); pt = text(pay)
    C[41] = S['name'].startswith(SELLER['name']) and S['ceo'] == SELLER['ceo'] and S['bizNo'] == SELLER['biz']
    C[42] = bool(S.get('address')) and S.get('tel') == SELLER['tel'] and '@' in S.get('email', '')
    C[43] = True if S.get('mailOrderNo') else None
    C[44] = '환불 규정' in pt and '7일' in pt and '교체' in pt
    C[45] = bool(re.search(r'청약철회가 제한', pt)) and 'id="oAgree"' in pay and 'oAgree' in pay.split('oPay')[-1]
    C[46] = '이용약관' in pt and '소비자원' in pt
    C[47] = '수집 항목' in pt and '보관 기간' in pt and '거부' in pt
    C[48] = not re.search(r'type="checkbox"[^>]*\bchecked', pay) and not re.search(r'type="checkbox"[^>]*\bchecked', shop)
    C[49] = not re.search(r'(주민등록번호|카드번호|비밀번호)[^<]{0,12}</label>|name="(card|jumin|ssn)', pay + shop)
    r15 = [d for d in ('pay/index.html', 'pay/shop/index.html') if '15일' in text(rd(d))]
    C[50] = not (len(r15) == 1)   # 두 결제 화면의 환불 기간이 서로 다르면 안 됨
    C[23] = 'amount' in w and bool(re.search(r'PRICES\[|priceOf|금액', w))
    C[24] = all(re.search(p, s) for p, s in ((r'결제가 완료', ok), (r'승인되지 않았', ok), (r'연결이 끊', ok), (r'다시', bad)))
    C[25] = bool(re.search(r'가상계좌', ok)) and 'gpx_wait_v1' in ok and 'gpx_wait_v1' in pay
    C[26] = '다시 내려받기' in pay
    C[88] = not re.search(SECRET, pay + shop + ok + bad + w + rd('pay/products.js') + rd('pay/worker/wrangler.toml'))
    C[89] = 'env.TOSS_SECRET_KEY' in w and 'env.DL_MASTER' in w
    C[90] = all('noindex' in x for x in (ok, bad))
    C[91] = not any(f.endswith(('.zip', '.docx', '.xlsx', '.pptx', '.hwp', '.hwpx')) for _, _, fs in os.walk('pay') for f in fs)
    C[92] = (None if G.get('testKey') else True) if not G.get('clientKey') else not (G['clientKey'].startswith('test_') or G.get('testKey'))   # 토스 심사 동안 시험 열쇠가 있는 것은 '기다림'. 진짜 열쇠와 섞이면 실패. 어느 쪽이든 사인은 하지 않는다
    C[98] = os.path.isfile('.github/workflows/kitcheck.yml')
    C[99] = True if (G.get('clientKey') and G.get('confirmUrl')) else None
    C[100] = True if os.path.isfile('ops/release100/paytest.json') and json.load(open('ops/release100/paytest.json')).get('ok') else None
    return C

# ───────── 승인 서버를 실제로 돌려 보기(가짜 결제사) ─────────
def server(G):
    f = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'server_test.mjs')
    o = subprocess.run(['node', f], capture_output=True, text=True)
    try:
        c = subprocess.run(['node', '--no-warnings', os.path.join(os.path.dirname(f), 'coupon_test.mjs')], capture_output=True, text=True)
        k = json.loads(c.stdout.strip().splitlines()[-1])
        if not (k.get('ok') or k.get('skip')): return {'error': '쿠폰 시험 실패: ' + ', '.join(k.get('bad', []))}
        return json.loads(o.stdout.strip().splitlines()[-1])
    except Exception: return {'error': (o.stderr or o.stdout)[-300:]}

# ───────── 홈 ─────────
def home_static(url):
    r, f = find(url); H = {}; W = {}
    if not f: return {51: False}, {51: '홈 파일을 찾지 못함'}, None, ''
    src = rd(f); p = Page(); p.feed(src); T = p.t; tags = lambda n: [a for t, a in T if t == n]; t = text(src)
    meta = lambda k, v: next((a.get('content', '') for a in tags('meta') if a.get(k) == v), '')
    H[51] = True; ti = re.search(r'(?is)<title>(.*?)</title>', src); ti = html.unescape(ti[1]).strip() if ti else ''
    H[52] = 5 <= len(ti) <= 80; d = meta('name', 'description'); H[53] = 30 <= len(d) <= 200
    H[54] = len(tags('h1')) == 1; H[55] = 'width=device-width' in meta('name', 'viewport') and 'user-scalable=no' not in meta('name', 'viewport')
    can = next((a.get('href', '') for a in tags('link') if a.get('rel') == 'canonical'), ''); H[56] = bool(can) and urlparse(can).path.rstrip('/').replace('.html', '') == urlparse(url).path.rstrip('/').replace('.html', '')
    bad = []; body = re.sub(r'(?is)<script\b.*?</script>', '', src); q = Page(); q.feed(body)
    for tg, a in q.t:
        for k in ('href', 'src'):
            v = (a.get(k) or '').strip()
            if not v or re.match(r'(#|mailto:|tel:|sms:|data:|blob:|javascript:)', v) or '{' in v or '$' in v: continue
            u = urlparse(v)
            if u.netloc and u.netloc not in HOSTS: continue
            rr = repo(HOSTS[u.netloc]) if u.netloc else r
            if not rr: continue
            pp = unquote(u.path)
            if not pp: continue
            x = local(rr, pp) if pp.startswith('/') else local(rr, os.path.relpath(os.path.normpath(os.path.join(os.path.dirname(f), pp)), rr))
            if not x and not (u.netloc == '' and url.startswith('https://chochanwoo')): bad.append(v)
    H[57] = not bad; W[57] = sorted(set(bad))[:5]
    H[67] = 'http://' not in re.sub(r'http://(www\.w3\.org|localhost|127\.0\.0\.1)', '', ' '.join(a.get(k) or '' for tg, a in T for k in ('src', 'action')) + ' '.join(a.get('href') or '' for a in tags('link')))
    H[83] = not re.search(SECRET, src); fm = [a.get('action') or '' for a in tags('form')]; H[84] = not any(x.startswith('http') and urlparse(x).netloc not in HOSTS for x in fm)
    H[85] = not any(a.get('target') == '_blank' and 'noopener' not in (a.get('rel') or '') and urlparse(a.get('href') or '').netloc not in ('', *HOSTS) for a in tags('a'))
    H[86] = not any(re.search(r'jumin|ssn|card_?no|cvc', (a.get('name') or '') + (a.get('id') or ''), re.I) for a in tags('input'))
    pii = any(a.get('type') in ('tel', 'email') or re.search(r'phone|email|tel\b|연락처', (a.get('name') or '') + (a.get('id') or '') + (a.get('placeholder') or '')) for a in tags('input'))
    H[87] = (not pii) or bool(re.search(r'동의|이 기기에만|보내지 않|받습니다|저장하지 않', t))
    H[71] = SELLER['tel'] in t; H[72] = any((a.get('href') or '').startswith('tel:') for a in tags('a'))
    H[73] = SELLER['biz'] in src and SELLER['ceo'] in src; H[74] = bool(re.search(r'개인정보 ?처리방침', src)); H[75] = bool(re.search(r'이용 ?약관', src)); H[76] = bool(re.search(r'환불', src))
    H[77] = '/pay/' in src or bool(fm) or H[72] or 'gform' in src
    H[81] = bool(re.search(r'gip-bug\.js|gip-shared\.js|guard-core\.js|gip-lead', src)); rf = re.findall(r'(?:14|15|30)일 ?(?:이내|안에|안)[^.]{0,20}환불|환불[^.]{0,14}(?:14|15|30)일', t); H[82] = not rf; W[82] = rf[:2]
    b = claims(t, BAN); H[78] = not b; W[78] = b[:3]
    ph = re.findall(r'(?i:lorem ipsum)|\bTODO:|\bFIXME\b|\{\{[^}]*\}\}|여기에 입력하세요\.\.\.|&amp;amp;|&amp;[a-z]+;', re.sub(r'(?is)<(script|style|template|x-dc)\b.*?</\1>|<[^>]*>', '', src)); H[79] = not ph; W[79] = sorted(set(ph))[:3]
    inw = re.findall(r'무엇이 바뀌었나|점검 결과:|무료 미끼|시험 실행 결과', t); H[80] = not inw; W[80] = inw
    return H, W, (r, f), src
TX = {}   # 화면이 다 뜬 뒤의 글
def home_web(todo):
    from playwright.sync_api import sync_playwright
    out = {}
    JS = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'page.js'), encoding='utf-8').read()
    with sync_playwright() as pw:
        b = pw.chromium.launch()
        for url, (r, f) in todo.items():
            H = {}; W = {}; P = {}
            for w in (1280, 390, 320):
                pg = b.new_page(viewport={'width': w, 'height': 900}); er = []; br = []
                pg.on('pageerror', lambda e: er.append(str(e)[:160])); 
                def route(x):   # 실제 주소로 열되, GIP 홈의 파일은 저장소 것을 주고 나머지 바깥 주소는 막는다. 공용 파일이 주소를 보고 가격표를 그리기 때문
                    v = x.request.url; q, l = find(v) if urlparse(v).netloc in HOSTS or 'chochanwoo7114-dot.github.io' in v else (None, None)
                    if l: return x.fulfill(path=l, headers={'Access-Control-Allow-Origin': '*', 'Content-Type': TYPES.get(l.rsplit('.', 1)[-1].lower(), 'application/octet-stream')})
                    if q: br.append(v.split('?')[0]); return x.fulfill(status=404, body='')
                    x.abort()
                pg.route('**/*', route)
                try:
                    pg.goto(url, wait_until='load', timeout=40000); pg.wait_for_timeout(1500 if w != 320 else 900); d = pg.evaluate(JS, w)
                except Exception as e: d = {'fail': str(e)[:120]}
                d['er'] = er[:]; d['br'] = sorted(set(br)); P[w] = d; pg.close()
            if any('fail' in d for d in P.values()): H[51] = False; W[51] = next(d['fail'] for d in P.values() if 'fail' in d); out[url] = (H, W); continue
            A, m, n = P[1280], P[390], P[320]
            tx, lk = m['text'], m['links']; H[71] = SELLER['tel'] in tx; H[72] = any(x.startswith('tel:') for x in lk); H[73] = SELLER['biz'] in tx and SELLER['ceo'] in tx
            H[74] = bool(re.search(r'개인정보 ?처리방침', tx)); H[75] = bool(re.search(r'이용 ?약관', tx)); H[76] = '환불' in tx; H[77] = any('/pay/' in x or x.startswith('tel:') for x in lk)
            H[58] = m['anchor'] == []; W[58] = m['anchor'][:4]; H[59] = A['sw'] <= 1281; H[60] = m['sw'] <= 391; W[60] = m['who']; H[61] = n['sw'] <= 321; W[61] = n['who']
            H[62] = not (A['er'] + m['er'] + n['er']); W[62] = (A['er'] + m['er'] + n['er'])[:2]; H[63] = not (A['br'] + m['br']); W[63] = (A['br'] + m['br'])[:3]
            H[64] = m['alt'] == []; W[64] = m['alt'][:3]; H[65] = m['btn'] == []; W[65] = m['btn'][:3]; H[66] = m['lab'] == []; W[66] = m['lab'][:4]
            H[68] = m['nan'] == [] and m['nan2'] == []; W[68] = (m['nan'] + m['nan2'])[:3]; H[69] = m['small'] == []; W[69] = m['small'][:4]; H[70] = m['low'] == []; W[70] = m['low'][:4]
            out[url] = (H, W); TX[url] = A['text']
        b.close()
    return out

# ───────── 상품 ─────────
def kits(G):
    try: M = json.load(open('pay/dl/manifest.json'))['items']
    except Exception: M = {}
    w = re.search(r'new Set\((\[.*?\])\)', rd('pay/worker/dl-list.js'), re.S); return M, set(json.loads(w[1])) if w else set()
def prices():
    s = rd('pay/worker/confirm.js'); s = s[s.index('PRICES = {'):]; s = s[:s.index('\n};')]; return {a: int(b) for a, b in re.findall(r"'([A-Z0-9-]+)':\s*(\d+)", s)}
def openkit(c, b, mk):
    from cryptography.hazmat.primitives.ciphers.aead import AESGCM
    K = {}; W = {}
    try: z = zipfile.ZipFile(io.BytesIO(AESGCM(hmac.new(mk.encode(), c.encode(), hashlib.sha256).digest()).decrypt(b[:12], b[12:], None))); K[33] = True
    except Exception as e: return {n: False for n in range(33, 40)}, {33: f'열리지 않음: {type(e).__name__}'}
    K[34] = z.testzip() is None; n = [x for x in z.namelist() if not x.endswith('/')]; bad = []; form = []; empty = []
    for x in n:
        d = z.read(x); e = x.rsplit('.', 1)[-1].lower()
        if not d: empty.append(x)
        try:
            if e in ('docx', 'xlsx', 'pptx'):
                q = zipfile.ZipFile(io.BytesIO(d)); assert q.testzip() is None
                main = {'docx': 'word/document.xml', 'xlsx': 'xl/workbook.xml', 'pptx': 'ppt/presentation.xml'}[e]; assert main in q.namelist()
                raw = ' '.join(q.read(y).decode('utf-8', 'replace') for y in q.namelist() if y.endswith('.xml'))
                if e == 'xlsx' and re.search(r'#REF!|#NAME\?|#DIV/0!|#VALUE!', raw): form.append(x)
                if re.search(r'(?i)lorem ipsum|TODO|FIXME|\{\{', raw): bad.append(x + ' 자리표시')
            elif e == 'pdf': assert d[:4] == b'%PDF' and b'%%EOF' in d[-2048:]
            elif e == 'html': assert b'</html>' in d[-4000:].lower()
        except Exception as ex: bad.append(f'{x} {type(ex).__name__}')
    K[35] = not bad; W[35] = bad[:4]; K[36] = not form; W[36] = form[:4]; K[37] = not empty; W[37] = empty[:4]
    try:
        j = json.loads(z.read(c + '/상품정보.json')); K[38] = all(c + '/' + x in z.namelist() for x in j['files']); h = z.read(f'{c}/{c}_프로그램.html').decode(); K[39] = len(h) > 9000
    except Exception as e: K[38] = K[39] = False; W[38] = type(e).__name__
    return K, W
def main():
    a = argparse.ArgumentParser(); a.add_argument('--no-web', action='store_true'); a.add_argument('--live', action='store_true'); a.add_argument('--out', default=''); a = a.parse_args()
    G = load(); C = common(G); sv = server(G); C[21] = sv.get('tamper'); C[22] = sv.get('replay'); C[23] = C[23] and bool(sv.get('good')) and bool(sv.get('gate'));
    if a.live: sv['live'] = live(G)
    C[40] = sv.get('dlkey')
    U = {};
    for g in G['groups']: U.setdefault(re.sub(r'[#?].*', '', g['home']) if 'gip-reserve' not in g['home'] else g['home'], []).append(g['id'])
    HM = {}; todo = {}; SRC = {}
    for u in U:
        H, W, loc, src = home_static(u); HM[u] = (H, W); SRC[u] = src
        if loc: todo[u] = loc
    if not a.no_web:
        for u, (H, W) in home_web(todo).items(): HM[u][0].update(H); HM[u][1].update(W)
    sm = {}
    M, DL = kits(G); PR = prices(); HP = G.pop('_h'); mk = os.environ.get('DL_MASTER', '').strip(); con = set(G['consultTiers']['B'] + G['consultTiers']['C'] + G['consultTiers'].get('D', [])); names = collections.Counter(i['name'] for g in G['groups'] for i in g['items']); ids = collections.Counter(i['id'] for g in G['groups'] for i in g['items'])
    cs = json.loads(re.search(r'COUPON_OK = new Set\((\[.*?\])\)', rd('pay/worker/confirm.js'), re.S)[1].replace("'", '"')); OUT = []
    for g in G['groups']:
        u = next(k for k, v in U.items() if g['id'] in v); H, W = HM[u]; r, f = find(u); ht = text(SRC[u]) if SRC[u] else ''
        for i in g['items']:
            c = i['id']; X = dict(C); Y = dict(W); X.update(H); nm, ds, dv, nt, v = i['name'], i['desc'], g['deliver'], g['note'], i['price']; al = ' '.join((nm, ds)); svc = MADE(c, nm, ds, dv)
            X[1] = bool(re.fullmatch(r'[A-Z0-9]+(-[A-Z0-9]+)*', c)) and ids[c] == 1; X[2] = 3 <= len(nm) <= 45; X[3] = names[nm] == 1; X[4] = len(nm + re.sub(r'·? ?공급가.*|\([\d,]+원 \+ 부가세\)', '', ds).strip()) >= 16 and len(ds) >= 5
            X[5] = bool(re.search(r'서식|양식|파일|PDF|DOCX|엑셀|XLSX|리포트|보고서|표|안내|문서|교재|강의|이용권|이용|구독|충전|점검|상담|제작|목록|도구|프로그램|자료|대본|템플릿|키트|봇|영상|책|노트|세트|묶음|계산|지도|설계|운영|대행|연동|작성|정리|비교|신청|카드|워크숍|교육|코칭|매칭|설정|관리|번역|촬영|알림|내려받|기획|초안|순서|규정|계약서|선물|문안|진단|회의|방문|구축|견적|디자인|감사|검토|조사|답변|게시|발행|배포|컷|편|쇼츠|기사|자문|소개서|수료증|회원|페이지|첨삭|실습|분류|연간', al))
            X[6] = bool(re.search(r'결제|이메일|내려받|연락|드립니다|이용합니다', dv)); X[7] = bool(re.search(r'않|아니|아닙|제외|없', nt)); X[8] = not re.search(r'undefined|NaN|TODO|\{\{|�|null', al + dv + nt); X[9] = not claims(al + ' ' + nt, BAN)
            X[10] = bool(f); X[11] = not re.search(r'(?i)hwp', al + dv) and not re.search(r'한글[·,/ ]*워드 파일', al + dv); X[12] = not re.search(r'20(1\d|2[0-5])년', al)
            X[13] = isinstance(v, int) and v >= 500 and v % 10 == 0; X[14] = PR.get(c, HP.get(c)) == v or (c not in PR and not HP.get(c) and g['id'] in con)
            q = re.search(r'([\d,]+)원 \+ 부가세', ds); X[15] = (abs(round(int(q[1].replace(',', '')) * 1.1) - v) <= 1) if q else bool(re.search('부가세 포함|부가세가 포함', dv + nt)); X[16] = '부가세 포함' in dv or bool(q)
            X[17] = True; ht = TX.get(u) or ht
            for k in re.finditer(re.escape(nm), ht):   # 홈에 이름과 값이 나란히 있으면 같은 값이어야 함
                z = re.match(r'[^가-힣\d]{0,6}((\d{1,3}(?:,\d{3})+|\d+)원)', ht[k.end():k.end() + 24])
                if z:
                    n = int(z[2].replace(',', ''))
                    if n not in (v, round(v / 1.1)) : X[17] = False; Y[17] = f'홈 {n:,}원 / 결제 {v:,}원'
            X[18] = g['id'] in G['online'] or g['id'] in con or g['id'] in (G.get('afterOpen') or []); X[19] = cs == G['couponOk']
            X[20] = not (c in cs and svc); mon = bool(re.search(r'월 |매달|구독|1개월|한 달', nm)) or bool(re.search(r'-(MONTH|SUB|M)$', c))
            X[27] = (not mon) or bool(re.search(r'자동(으로)? ?(다시 )?(결제|갱신)|자동 갱신', dv + ds)); X[28] = True if not re.search(r'이용권|구독|연간|1년|월 ', nm) else bool(re.search(r'\d+ ?(개월|년|일|달|회)|한 달|매달|달마다|열두 달|연간|월 ', al + dv))
            X[93] = (not svc) or bool(re.search(r'영업일|\d+일 안|일정', dv + ds)); X[94] = (not svc) or bool(re.search(r'자료|내용|주소|연락|보내 주', dv + ds)); X[95] = (not svc) or bool(re.search(r'취소|환불', dv + nt)) or '환불' in text(rd('pay/index.html'))
            X[96] = REG(g, nt + ' ' + ht);
            if r and r not in sm: sm[r] = ' '.join(rd(os.path.join(r, x)) for x in os.listdir(r) if x.startswith('sitemap') and x.endswith('.xml'))
            X[97] = (u.rstrip('/') in sm.get(r, '')) or (u.replace('www.', '').rstrip('/') in sm.get(r, '')) if r else False
            if c in MADEJ:   # 손님 자료를 받아 만드는 상품: 미리 만든 파일 대신 받을 자료, 만드는 차례, 드리는 것이 적혀 있고 만드는 도구가 있는지 본다
                q = MADEJ[c]; good = all(len(q.get(k, '')) > 3 for k in ('ask', 'do', 'give')) and os.path.isfile(q['by'])
                for k in range(29, 40): X[k] = good
                if not good: Y[29] = '만드는 차례가 없음'
            elif c in BUN:   # 묶음: 안에 든 상품이 모두 파일이 있거나 만드는 차례가 있어야 한다
                for k in range(29, 40): X[k] = True
                for z in BUN[c]:
                    if z in MADEJ: continue
                    e = M.get(z); p = f'pay/dl/{z}.gpk'; b = open(p, 'rb').read() if os.path.isfile(p) else None; ok = bool(e and b and len(b) == e['bytes'] and hashlib.sha256(b).hexdigest() == e['sha256'])
                    if not ok or z not in DL: X[29] = X[30] = X[31] = False; Y[29] = f'묶음 안 {z} 파일이 맞지 않음'
                    if b and mk: K, w = openkit(z, b, mk); [X.__setitem__(k, X[k] and v) for k, v in K.items()]; Y.update(w)
                    elif not mk:
                        for k in range(33, 40): X[k] = None if X[k] else X[k]
            elif c.startswith('TEUM-'):   # 결제하면 화면에서 바로 열리는 이용권: 파일 없음
                for k in (29, 30, 31, 32, 33, 34, 35, 36, 37, 38, 39): X[k] = True
            else:
                e = M.get(c); p = f'pay/dl/{c}.gpk'; b = open(p, 'rb').read() if os.path.isfile(p) else None; X[29] = bool(e) and b is not None
                if not X[29]: Y[29] = '상품 파일이 없음'
                X[30] = bool(e and b and len(b) == e['bytes'] and hashlib.sha256(b).hexdigest() == e['sha256']); X[31] = bool(e and e['name'] == nm) and (c in DL); X[32] = bool(b) and b[:2] != b'PK' and len(b) < 25_000_000
                if b and mk: K, w = openkit(c, b, mk); X.update(K); Y.update(w)
                else:
                    for k in range(33, 40): X[k] = None if b else False
            for k in range(1, 101): X.setdefault(k, None)
            OUT.append(dict(id=c, name=nm, group=g['id'], brand=g['brand'], home=u, price=v, made=svc, online=g['id'] in G['online'], ok=[k for k in range(1, 101) if X[k]], fail=[k for k in range(1, 101) if X[k] is not None and not X[k]], wait=[k for k in range(1, 101) if X[k] is None], why={str(k): Y[k] for k in Y if k in X and X[k] is not None and not X[k] and Y[k]}))
    report(OUT, sv, a.out); sys.exit(1 if any(o['fail'] for o in OUT) else 0)
def live(G):
    """실제 주소의 결제 화면이 열리고 저장소와 같은지, 승인 서버가 대답하는지. 결제는 하지 않음"""
    import time, urllib.request
    def get(u, **k):
        for n in range(3):
            try:
                with urllib.request.urlopen(urllib.request.Request(u, headers={'User-Agent': 'gip-release100', **k}), timeout=30) as x: return x.status, x.read()
            except Exception as e: err = getattr(e, 'code', 0); time.sleep(4)
        return err, b''
    o = {}
    for f in ('pay/index.html', 'pay/shop/index.html', 'pay/success.html', 'pay/fail.html', 'pay/products.js', 'pay/release.json', 'pay/worker/confirm.js'):
        c, b = get('https://www.gipax.kr/' + f + '?t=' + str(int(time.time()))); o[f] = 'ok' if c == 200 and b == open(f, 'rb').read() else ('다름' if c == 200 else f'안 열림 {c}')
    o['승인 서버'] = ('ok' if get(G['confirmUrl'])[0] in (200, 405) else '대답 없음') if G.get('confirmUrl') else '아직 연결 전'
    return o
def MADE(c, n, d, dv):
    """사람이 맞춰 드리는 상품인지"""
    return bool(re.search(r'보내 주(시면|신)|현황을 받아|정보를 받아|적어 주시면|써 드립|만들어 드립|정리해 드|짜서|코칭|워크숍|구축', d))
def REG(g, t):
    """업종마다 꼭 있어야 하는 한계 안내"""
    b = g['brand'] + ' ' + g['note']
    for k, need in ((r'법률|헬로법', r'자문|대리|변호사|판단'), (r'세무|세금', r'세무사|대리|신고'), (r'노무|인사도움', r'노무|대리|자문'), (r'투자|큐렌즈|NPL|경매', r'권유|권하|투자|보장|책임|대리|중개'), (r'의료|메디', r'의료|진료|진단|알선'), (r'대출|융자|신용', r'중개|알선|대출'), (r'채용|일자리', r'소개|알선')):
        if re.search(k, b): return bool(re.search(need, t))
    return True
def report(O, sv, d):
    now = datetime.datetime.now(KST).strftime('%Y-%m-%d %H:%M'); n = len(O); F = collections.Counter(k for o in O for k in o['fail']); W = collections.Counter(k for o in O for k in o['wait']); good = [o for o in O if not o['fail']]; done = [o for o in good if not o['wait']]
    L = [f'# 상품 출고 전 검사 100: {now}', '', f'- 상품 {n}개', f'- 실패가 하나도 없는 상품 {len(good)}개', f'- 100가지를 모두 통과해 바로 팔 수 있는 상품 {len(done)}개', '', '## 실패가 남은 항목'] + ([f'- {k}번 {NAME[k]}: 상품 {v}개' for k, v in sorted(F.items())] or ['- 없음']) + ['', '## 아직 확인하지 못한 항목'] + ([f'- {k}번 {NAME[k]}: 상품 {v}개' for k, v in sorted(W.items())] or ['- 없음'])
    print('\n'.join(L)); print('승인 서버 시험', sv)
    if d: os.makedirs(d, exist_ok=True); json.dump(dict(at=now, sv=sv, items=O), open(os.path.join(d, 'result.json'), 'w'), ensure_ascii=False); open(os.path.join(d, 'result.md'), 'w').write('\n'.join(L) + '\n')
if __name__ == '__main__': main()
