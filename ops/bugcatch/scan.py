#!/usr/bin/env python3
"""버그 퇴치 프로그램 — GIP 전체 홈 매일 점검기 (무료: GitHub Actions)
  1) 자료: 슈퍼앱의 운영 홈 + 준비 중 홈 전 항목(이름·분류·가격 표기·링크·결제 상품 연결), 결제표 두 곳의 가격 일치
  2) 화면: 운영 홈 전부를 PC 1280px·휴대폰 390px 로 열어 bugcatch/core.js 엔진 + 스크립트 오류 + 상품 목록의 버그 퇴치 프로그램 칸 확인
사용: python3 ops/bugcatch/scan.py [--local 저장소들이_있는_폴더] [--only 글자]
급함(1등급)·자료 오류가 있으면 종료 코드 1"""
import argparse, collections, hashlib, json, mimetypes, os, re, sys, time
from urllib.parse import urlsplit, unquote
R = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
REPO = {'globalinvestpartner.com': 'globalinvestpartner-com', 'gipax.kr': 'gipax-kr', 'intelcore.kr': 'intelcore-kr', 'newsengineai.com': 'newsengineai-com', 'baroapp.kr': 'baroapp-kr', 'kidsmoneyai.com': 'kidsmoneyai-kr', 'bojo24.co.kr': 'bojo24', 'policyfund.co.kr': 'policyfund-co-kr', 'bizauto.co.kr': 'bizauto-co-kr', 'matgimai.com': 'matgimai-com', 'gipguard.kr': 'gipguard-kr', 'chochanwoo7114-dot.github.io': ''}
BAN = re.compile(r'수익 ?보장|원금 ?보장|무조건|국내 ?최초|100% ?(합격|승인|보장)')

def data_check():
    E = []; J = lambda f: json.load(open(os.path.join(R, 'app', f), encoding='utf-8'))
    H, P = J('homes.json'), J('plans.json')
    pay = open(os.path.join(R, 'pay/products.js'), encoding='utf-8').read(); srv = open(os.path.join(R, 'pay/worker/confirm.js'), encoding='utf-8').read()
    price = {i: int(v) for i, v in re.findall(r"id: '([A-Z0-9-]+)',[^\n]*?price: (\d+)", pay)}; sp = {i: int(v) for i, v in re.findall(r"'([A-Z0-9-]+)': ?(\d+)", srv)}
    # 상담 묶음(products.js 의 online 에 없는 묶음)은 결제창이 열리지 않으므로 승인 서버에 없어도 정상
    on = set(re.findall(r"'(\w+)'", re.search(r'online: \[(.*?)\]', pay, re.S)[1])); grp = {}; cur = ''
    for m in re.finditer(r"\{ id: '([a-z]\w*)', brand:|\{ id: '([A-Z0-9-]+)',", pay): cur = m[1] or cur; m[2] and grp.setdefault(m[2], cur)
    for i, v in price.items():
        if grp.get(i) not in on and i not in sp: continue
        if i not in sp: E.append(f'결제: {i} 가 승인 서버 가격표에 없음 — 결제가 거절됩니다')
        elif sp[i] != v: E.append(f'결제: {i} 가격이 다름 (상품표 {v:,}원, 승인 서버 {sp[i]:,}원)')
    n = collections.Counter(x['n'] for x in H['homes']) + collections.Counter(x['n'] for x in P['plans'])
    E += [f'이름 중복: {k} {c}번' for k, c in n.items() if c > 1]
    for h in H['homes']:
        for k in ('n', 'd', 'u', 'c', 'ps'):
            if not h.get(k): E.append(f"운영 홈 {h.get('n')}: '{k}' 값이 비어 있음")
        if h['c'] not in H['cats']: E.append(f"운영 홈 {h['n']}: 없는 분류 {h['c']}")
        for p in h['ps']:
            w = f"{h['n']} › {p.get('n')}"
            if not re.search(r'무료|\d[\d,.]*\s?(원|만\s?원|만~|만·|천\s?원)|\d+%|상담|견적', str(p.get('p', ''))): E.append(f"가격 표기 이상: {w} = {p.get('p')}")
            m = re.search(r'/pay/#([A-Z0-9-]+)', p.get('u', ''))
            if m and m[1] not in price: E.append(f'없는 결제 상품으로 연결: {w} → {m[1]}')
            elif m:
                q = re.sub(r'\D', '', p['p'])
                if q and int(q) != price[m[1]] and '부터' not in p['p']: E.append(f"가격이 결제표와 다름: {w} = {p['p']} (결제표 {price[m[1]]:,}원)")
            u = urlsplit(p.get('u', ''))
            if u.netloc == 'www.gipax.kr' and not find(R, u.path): E.append(f"없는 페이지로 연결: {w} → {p['u']}")
        if BAN.search(json.dumps(h, ensure_ascii=False)): E.append(f"쓰지 않기로 한 표현: {h['n']}")
    for p in P['plans']:
        for k in ('n', 'd', 'r', 'c', 'w', 's'):
            if p.get(k) in (None, ''): E.append(f"준비 중 {p.get('n')}: '{k}' 값이 비어 있음")
        if p['c'] not in P['cats']: E.append(f"준비 중 {p['n']}: 없는 분류 {p['c']}")
        if BAN.search(json.dumps(p, ensure_ascii=False)): E.append(f"쓰지 않기로 한 표현: {p['n']}")
        if re.search(r'undefined|NaN|\{\{|\ufffd', json.dumps(p, ensure_ascii=False)): E.append(f"깨진 값: {p['n']}")
    # 손님이 내려받는 파일: 목록의 크기·지문과 한 글자라도 다르면 알림
    M = json.load(open(os.path.join(R, 'pay/dl/manifest.json'), encoding='utf-8'))['items']; have = {f[:-4] for f in os.listdir(os.path.join(R, 'pay/dl')) if f.endswith('.gpk')}
    for i, v in M.items():
        f = os.path.join(R, 'pay/dl', i + '.gpk')
        if not os.path.isfile(f): E.append(f'내려받기 파일이 없음: {i}'); continue
        b = open(f, 'rb').read()
        if len(b) != v['bytes'] or hashlib.sha256(b).hexdigest() != v['sha256']: E.append(f'내려받기 파일이 바뀌었거나 손상됨: {i}')
    E += [f'목록에 없는 내려받기 파일: {i}' for i in sorted(have - set(M))]
    E += [f'상품표에 없는 내려받기 파일: {i}' for i in sorted(set(M) - set(price))]
    for f, v in json.load(open(os.path.join(R, 'ops/bugzero/free.json'))).items():   # 무료 내려받기 묶음
        p = os.path.join(R, f)
        if not os.path.isfile(p) or hashlib.sha256(open(p, 'rb').read()).hexdigest() != v['sha256']: E.append(f'무료 내려받기 파일이 없거나 바뀜: {f} — python3 ops/bugzero/build.py 실행')
    off = os.path.join(R, 'pay/bugcatch-offline.html')
    if not os.path.isfile(off) or core_id() not in open(off, encoding='utf-8').read(): E.append('동봉 점검기가 최신 엔진과 다름 — python3 ops/bugcatch/build_offline.py 실행')
    if not any('bugcatch' in c['u'] for c in H.get('common', [])): E.append('공통 상품(버그 퇴치 프로그램)이 슈퍼앱 목록에서 빠짐')
    return E, H['homes'], len(P['plans'])

def core_id(): return 'core:' + hashlib.sha256(open(os.path.join(R, 'bugcatch/core.js'), 'rb').read()).hexdigest()[:16]

def find(root, path):
    b = os.path.join(root, unquote(path).lstrip('/'))
    return next((x for x in (b, b.rstrip('/') + '.html', os.path.join(b, 'index.html')) if os.path.isfile(x)), None)

def main():
    a = argparse.ArgumentParser(); a.add_argument('--local'); a.add_argument('--only'); a.add_argument('--jobs', type=int, default=4); a.add_argument('--out', default=os.path.join(R, 'ops/bugcatch/report')); a = a.parse_args()
    E, homes, np = data_check(); core = open(os.path.join(R, 'bugcatch/core.js'), encoding='utf-8').read()
    print(f'자료: 운영 {len(homes)} + 준비 중 {np} = {len(homes)+np}개 항목, 오류 {len(E)}건'); [print(' -', e) for e in E]
    homes_ = [h for h in homes if not a.only or a.only in h['n']]
    from multiprocessing import Pool
    with Pool(min(a.jobs, len(homes_))) as pool: res = pool.map(shard, [(homes_[i::a.jobs], a.local, core) for i in range(a.jobs)], 1)
    by = {r['n']: r for q in res for r in q}; out = [by[h['n']] for h in homes_]
    report(a, E, homes, np, out)

def shard(t):
    homes, local, core = t; out = []
    if not homes: return out
    from playwright.sync_api import sync_playwright
    def serve(route):
        u = urlsplit(route.request.url); h = u.netloc.replace('www.', '')
        if h not in REPO: return route.abort()
        f = find(os.path.join(local, REPO[h]), u.path)
        if not f: return route.fulfill(status=404, body='')
        t = mimetypes.guess_type(f)[0] or 'text/html'
        route.fulfill(status=200, body=open(f, 'rb').read(), headers={'content-type': t + ('; charset=utf-8' if t.startswith('text') or 'javascript' in t or 'json' in t else ''), 'access-control-allow-origin': '*'})
    with sync_playwright() as p:
        b = p.chromium.launch()
        for h in homes:
            row = {'n': h['n'], 'u': h['u'], 'js': [], 'bugs': {}, 'card': None}
            for w in (1280, 390):
                c = b.new_context(viewport={'width': w, 'height': 900}, is_mobile=w < 600, bypass_csp=True, service_workers='block'); g = c.new_page()
                g.on('pageerror', lambda e: row['js'].append(str(e).split('\n')[0][:160]))
                if local: c.route('**/*', serve)
                for t in range(2 if not local else 1):
                    try:
                        r = g.goto(h['u'], wait_until='load', timeout=45000)
                        if r and r.status >= 400: raise RuntimeError(f'열리지 않음 (HTTP {r.status})')
                        row.pop('down', None); break
                    except Exception as e: row['down'] = str(e).split('\n')[0][:160]; time.sleep(3)
                if 'down' in row: c.close(); break
                try: g.wait_for_selector('#gip-bug', timeout=12000, state='attached')
                except Exception: pass
                g.evaluate("async()=>{for(const i of document.images)i.loading='eager';for(let y=0;y<document.body.scrollHeight&&y<30000;y+=1500){scrollTo(0,y);await new Promise(r=>setTimeout(r,40))}scrollTo(0,0);await new Promise(r=>setTimeout(r,1500))}")
                row['card'] = bool(g.query_selector('#gip-bug')) and row['card'] is not False
                g.evaluate(core)
                for x in g.evaluate('()=>GIPBug.scan(document,true)'):
                    if local and x['id'] == 'img': # 내 컴퓨터 시험에서는 바깥 그림을 막아 두므로 우리 그림만 봄
                        x['w'] = [v for v in g.evaluate("()=>[...document.images].filter(i=>i.getAttribute('src')&&i.complete&&!i.naturalWidth&&!/^data:/.test(i.src)).map(i=>i.src)") if urlsplit(v).netloc.replace('www.', '') in REPO]; x['c'] = len(x['w'])
                        if not x['w']: continue
                    k = x['id'] + ('' if x['id'] not in ('over', 'tiny') else str(w)); row['bugs'].setdefault(k, x)
                c.close()
            row['js'] = sorted(set(row['js'])); row['bugs'] = list(row['bugs'].values()); out.append(row)
            print(f"{'X' if row.get('down') else ' '} {row['n']}: {row.get('down') or ''} 급함 {sum(x['g']==1 for x in row['bugs'])} 고침 {sum(x['g']==2 for x in row['bugs'])} 다듬기 {sum(x['g']==3 for x in row['bugs'])} 스크립트 {len(row['js'])} 칸 {row['card']}", flush=True)
        b.close()
    return out

def report(a, E, homes, np, out):
    off = [r['n'] for r in out if not r['card'] and not re.search(r'/(bugcatch|bugzero|lifesignal|pay|app)/', r['u'])]
    bad = [r for r in out if r.get('down') or r['js'] or any(x['g'] == 1 for x in r['bugs'])]
    json.dump({'at': time.strftime('%Y-%m-%d %H:%M UTC', time.gmtime()), 'items': len(homes) + np, 'data': E, 'homes': out}, open(a.out + '.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
    L = [f"# 버그 퇴치 프로그램 점검 결과\n\n- 자료 {len(homes)+np}개 항목: 오류 {len(E)}건\n- 화면 {len(out)}곳 × PC·휴대폰: 급한 문제가 있는 홈 {len(bad)}곳\n- 상품 목록에 버그 퇴치 프로그램이 안 보이는 홈: {', '.join(off) or '없음'}\n"] + [f'- {e}' for e in E]
    for r in out:
        if r.get('down') or r['js'] or r['bugs']:
            L.append(f"\n## {r['n']} — {r['u']}\n"); r.get('down') and L.append(f"- [급함] {r['down']}"); L += [f'- [급함] 스크립트 오류: {j}' for j in r['js']]
            L += [f"- [{x['gn']}] {x['n']} {x['c']}곳 — " + ' / '.join(x['w'][:3]) for x in sorted(r['bugs'], key=lambda x: x['g'])]
    open(a.out + '.md', 'w', encoding='utf-8').write('\n'.join(L) + '\n'); print(f'급한 문제가 있는 홈 {len(bad)}곳, 칸 빠진 홈 {off}')
    sys.exit(1 if E or bad or off else 0)
if __name__ == '__main__': main()
