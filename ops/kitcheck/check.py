#!/usr/bin/env python3
"""상품 파일 매일 점검·자동 복구 — 매일 아침 7시(KST) 상품점검 워크플로가 실행합니다.
쓰는 법: python3 ops/kitcheck/check.py            점검만
         python3 ops/kitcheck/check.py --fix      고칠 수 있는 것은 고치고 다시 점검
         python3 ops/kitcheck/check.py --live     실제 사이트의 파일까지 비교
환경 변수 DL_MASTER 가 있으면 잠긴 파일을 풀어 안의 문서까지 엽니다(없어도 지문 비교로 손상을 찾습니다)."""
import argparse, base64, datetime, hashlib, hmac, io, json, os, re, subprocess, sys, time, urllib.request, zipfile
from concurrent.futures import ThreadPoolExecutor
R = os.path.abspath(os.path.join(os.path.dirname(__file__), '../..')); D = 'pay/dl/'; MF = D + 'manifest.json'; WL = 'pay/worker/dl-list.js'
KST = datetime.timezone(datetime.timedelta(hours=9)); os.chdir(R)
sha = lambda b: hashlib.sha256(b).hexdigest()
def rd(p):
    try: return open(p, 'rb').read()
    except OSError: return None
def git(*a): return subprocess.run(['git', *a], capture_output=True)
def products():
    o = subprocess.run(['node', '-e', "global.window={};require('./pay/products.js');require('./pay/gpx-home.js');const G=window.GIPAX_PAY,H=window.GPXHOME||globalThis.GPXHOME,on=new Set([...(G.online||[]),...(G.afterOpen||[])]);console.log(JSON.stringify(G.groups.map(g=>({...g,on:on.has(g.id),items:g.items.map(i=>({...i,sp:H.price(i.id)}))}))))"], capture_output=True, text=True)
    if o.returncode: raise SystemExit('상품표(pay/products.js)를 읽지 못했습니다: ' + o.stderr[-300:])
    return {i['id']: dict(i, group=g['id'], home=g['home'], on=g['on']) for g in json.loads(o.stdout) for i in g['items']}
def prices():
    s = open('pay/worker/confirm.js', encoding='utf-8').read(); s = s[s.index('PRICES = {'):]; s = s[:s.index('\n};')]
    return {a: int(b) for a, b in re.findall(r"'([A-Z0-9-]+)':\s*(\d+)", s)}
MADEJ = json.load(open('ops/made/made.json', encoding='utf-8')); BUN = json.loads(re.search(r'BUNDLE = (\{.*?\});', open('pay/worker/bundle.js', encoding='utf-8').read(), re.S)[1])
ONLINE = lambda c: c.startswith('TEUM-')   # 결제하면 화면에서 바로 열리는 이용권(파일 없음)
def page(u):
    m = re.match(r'https?://(?:www\.)?gipax\.kr(/[^?#]*)', u)
    if not m: return True
    b = m[1].lstrip('/'); return any(os.path.isfile(x) for x in (b, b.rstrip('/') + '.html', os.path.join(b, 'index.html')))
def scan(P):
    E = []; add = lambda c, k, t: E.append(dict(code=c, kind=k, text=t))
    try: M = json.loads(rd(MF))['items']
    except Exception: return [dict(code='', kind='manifest', text='파일 목록(manifest.json)이 없거나 깨짐')], {}
    pr = prices(); mk = os.environ.get('DL_MASTER', '').strip()
    for c, i in P.items():
        sp = pr.get(c) or i['sp']   # 결제 서버 값. 결제 센터에 보이지 않는 상품은 값이 없어도 됨
        if (sp or i['on']) and sp != i['price']: add(c, 'price', f"보이는 값 {i['price']:,}원과 결제 서버 값 {sp:,}원이 다름")
        if not i.get('name') or not i.get('desc'): add(c, 'text', '이름이나 설명이 비어 있음')
        if not page(i['home']): add(c, 'home', f"담당 홈 페이지가 없음: {i['home']}")
        if ONLINE(c) or c in MADEJ: continue   # 손님 자료를 받아 만드는 상품은 ops/made/made.json
        if c in BUN:   # 묶음은 안에 든 상품의 파일로 본다
            for z in BUN[c]:
                if z not in M and z not in MADEJ: add(c, 'nofile', f'묶음 안 상품 {z}의 파일이 없음')
            continue
        v = M.get(c)
        if not v: add(c, 'nofile', f"상품은 파는데 파일이 없음: {i['name']}"); continue
        b = rd(D + c + '.gpk')
        if b is None or len(b) != v['bytes'] or sha(b) != v['sha256']: add(c, 'broken', '파일이 없음' if b is None else '파일이 바뀌었거나 손상됨'); continue
        if v['name'] != i['name']: add(c, 'name', f"파일 목록의 이름이 다름: {v['name']} → {i['name']}")
        if mk:
            try:
                from cryptography.hazmat.primitives.ciphers.aead import AESGCM
                z = zipfile.ZipFile(io.BytesIO(AESGCM(hmac.new(mk.encode(), c.encode(), hashlib.sha256).digest()).decrypt(b[:12], b[12:], None)))
                assert not z.testzip(); n = z.namelist(); j = json.loads(z.read(c + '/상품정보.json')); h = z.read(f'{c}/{c}_프로그램.html').decode()
                assert all(c + '/' + x in n for x in j['files']), '안의 문서가 빠짐'
                assert 'var K={' in h and len(h) > 9000, '프로그램이 짧음'
            except Exception as e: add(c, 'open', f'파일이 열리지 않음: {type(e).__name__} {e}')
    for c in sorted({f[:-4] for f in os.listdir(D) if f.endswith('.gpk')} - set(M)): add(c, 'orphan', '목록에 없는 파일')
    for c in sorted(set(M) - set(P)): add(c, 'gone', '상품표에서 사라진 상품의 파일')
    w = re.search(r'new Set\((\[.*?\])\)', (rd(WL) or b'').decode('utf-8', 'replace'), re.S)
    if not w or set(json.loads(w[1])) != set(M): add('', 'list', '결제 서버의 파일 목록(dl-list.js)이 다름')
    for f in ('pay/index.html', 'pay/success.html', 'pay/gpx-dl.js'):
        if len(rd(f) or b'') < 1500: add('', 'page', f'결제·내려받기 화면이 비어 있음: {f}')
    return E, M
def old(path, ok):
    """지난 기록에서 조건에 맞는 마지막 정상판을 찾음"""
    for h in git('log', '--format=%H', '-n', '60', '--', path).stdout.decode().split():
        b = git('show', f'{h}:{path}').stdout
        if b and ok(b): return b
def repair(P, E):
    done = []; kinds = {e['kind'] for e in E}
    if 'manifest' in kinds:
        def ok(b):
            try: return len(json.loads(b)['items']) > 100
            except Exception: return False
        b = old(MF, ok)
        if b: open(MF, 'wb').write(b); done.append('파일 목록을 마지막 정상판으로 되돌림')
        E, _ = scan(P); kinds = {e['kind'] for e in E}
    try: J = json.loads(rd(MF)); M = J['items']
    except Exception: return done
    for e in E:
        c = e['code']
        if e['kind'] == 'broken':
            b = old(D + c + '.gpk', lambda b: sha(b) == M[c]['sha256'])
            if b: open(D + c + '.gpk', 'wb').write(b); done.append(f'{c} 파일을 마지막 정상판으로 되돌림')
        elif e['kind'] == 'name': M[c]['name'] = P[c]['name']; done.append(f'{c} 목록 이름을 맞춤')
        elif e['kind'] == 'page':
            f = e['text'].split(': ')[1]; b = old(f, lambda b: len(b) >= 1500)
            if b: open(f, 'wb').write(b); done.append(f'{f} 화면을 마지막 정상판으로 되돌림')
    if 'name' in kinds: open(MF, 'w', encoding='utf-8').write(json.dumps(J, ensure_ascii=False, indent=1))
    if 'list' in kinds:
        open(WL, 'w', encoding='utf-8').write('// 내려받기 파일(pay/dl)이 있는 상품 코드. 파일을 다시 만들 때 함께 바뀝니다\nexport const DL = new Set(' + json.dumps(list(M)) + ');\n'); done.append('결제 서버의 파일 목록을 맞춤')
    return done
def live(M):
    def one(c):
        v = M[c]; t = ''
        for k in range(3):
            try:
                b = urllib.request.urlopen(urllib.request.Request(f'https://www.gipax.kr/pay/dl/{c}.gpk?t={int(time.time())}', headers={'User-Agent': 'gip-kitcheck'}), timeout=60).read()
                return None if sha(b) == v['sha256'] else dict(code=c, kind='live', text='실제 사이트의 파일이 저장소와 다름')
            except Exception as e: t = str(e); time.sleep(2 + 4 * k)
        return dict(code=c, kind='live', text='실제 사이트에서 내려받지 못함: ' + t)
    with ThreadPoolExecutor(6) as p: return [x for x in p.map(one, M) if x]
def main():
    a = argparse.ArgumentParser(); a.add_argument('--fix', action='store_true'); a.add_argument('--live', action='store_true'); a.add_argument('--no-report', action='store_true'); a = a.parse_args()
    P = products(); E, M = scan(P); first = len(E); done = []
    if a.fix and E: done = repair(P, E); E, M = scan(P)
    if a.live and M: E += live(M) if not done else []   # 방금 고친 날은 배포가 끝난 다음 날 비교
    files = len([c for c in P if not ONLINE(c) and c not in MADEJ and c not in BUN]); bad = len({e['code'] for e in E if e['code'] in P})
    r = dict(at=datetime.datetime.now(KST).strftime('%Y-%m-%d %H:%M'), products=len(P), files=files, online=len(P) - files, ok=len(P) - bad, found=first, fixed=done, left=E, live=bool(a.live and not done))
    old_ = json.loads(rd('ops/kitcheck/report.json') or b'{}'); r['days'] = ([dict(at=r['at'], ok=r['ok'], products=r['products'], found=first, fixed=len(done), left=len(E))] + old_.get('days', []))[:60]
    md = [f"# 상품 점검 결과 {r['at']}", '', f"- 상품 {r['products']}개 가운데 정상 {r['ok']}개 ({r['ok'] / max(1, r['products']) * 100:.1f}%)", f"- 내려받는 상품 {files}개, 화면에서 바로 여는 이용권 {r['online']}개", f"- 처음 찾은 문제 {first}건, 스스로 고친 것 {len(done)}건, 남은 것 {len(E)}건", f"- 실제 사이트 비교: {'함' if r['live'] else '이번에는 하지 않음'}"]
    if done: md += ['', '## 고친 것'] + ['- ' + x for x in done]
    if E: md += ['', '## 사람이 볼 것'] + [f"- {e['code']} {e['text']}" for e in E[:200]]
    if not a.no_report: json.dump(r, open('ops/kitcheck/report.json', 'w'), ensure_ascii=False, indent=1); open('ops/kitcheck/report.md', 'w').write('\n'.join(md) + '\n')
    print('\n'.join(md)); sys.exit(1 if E else 0)
if __name__ == '__main__': main()
