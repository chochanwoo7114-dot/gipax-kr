#!/usr/bin/env python3
"""5단 원형 로드맵: 대표 홈 50곳(road.html·link.html·growth) + GIPAX ORBIT 200 HOME(50곳씩 4장, home200.html) 만들기.
명단과 묶음은 200/index.html(H, X), 상품은 200/find.json, 40곳의 단계별 상품은 base40.json. 다시 돌려도 같은 결과가 나온다."""
import json, math, os, random, re, html
G = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))); O = os.path.dirname(os.path.abspath(__file__))
rd = lambda p: open(os.path.join(G, p), encoding='utf-8').read()
def wr(p, t): open(os.path.join(G, p), 'w', encoding='utf-8').write(t)
dec = json.JSONDecoder(); E = html.escape; J = lambda o: json.dumps(o, ensure_ascii=False, separators=(',', ':')).replace('</', '<\\/')
t200 = rd('200/index.html'); H = dec.raw_decode(t200[t200.index('H=[[') + 2:])[0]; X = dec.raw_decode(t200[t200.index('X=[[') + 2:])[0]; FP = json.loads(rd('200/find.json'))['p']
assert len(H) == 200 and len(X) == 40 and sorted(h for x in X for h in x[1:]) == list(range(1, 201))
B = os.path.join(O, 'base40.json')
if not os.path.exists(B):
    r, l = rd('growth/road.html'), rd('growth/link.html')
    json.dump({'road': dec.raw_decode(r[r.index('var D=') + 6:])[0], 'link': dec.raw_decode(l[re.search(r'\bD ?= ?(?=\{")', l).end():])[0]}, open(B, 'w', encoding='utf-8'), ensure_ascii=False)
base = json.load(open(B, encoding='utf-8')); R = base['road']; L = base['link']
IDX = {h[0]: i + 1 for i, h in enumerate(H)}; NM = lambda s: re.sub(r'\W', '', s)
LEAP = re.compile(r'IR|투자|수출|해외|다국어|유니콘|M&A|승계|글로벌|더빙|보도자료'); REP = re.compile(r'구독|이용권|월 |멤버십|PASS|패스|회원|12개월|1년')
def stage(n, p): return 4 if LEAP.search(n) else 2 if REP.search(n) else 3 if p >= 50000 else 1
full = lambda u: 'https://www.gipax.kr' + u if u.startswith('/') else u
def cells(i):
    h = H[i - 1]; c = [[], [], [], [], []]; k = next((k for k, f in enumerate(R['fam']) if f[0] == h[0]), None); seen = set()
    if k is not None:
        for s in range(5):
            for x in R['cells'][str(k)][s]: c[s].append([x[0], x[1].replace(' 결제', ''), x[2]]); seen.add(NM(x[0]))
    if not c[0]: c[0] = [[h[2], '무료로 열기', h[3]]]
    for p in FP:
        if p[4] == i and NM(p[1]) not in seen: seen.add(NM(p[1])); c[stage(p[1], p[3])].append([p[1], f'{p[3]:,}원', full(p[5])])
    return c
C200 = [cells(i) for i in range(1, 201)]
ST = [['1단 무료로 시작', '#0E7C66'], ['2단 첫 구매', '#1F4FD1'], ['3단 반복 이용', '#6D28D9'], ['4단 성장 구축', '#B4400A'], ['5단 도약', '#C9A227']]
S4 = ['돈과 경영', '일과 손님', '직원과 기관', '가족과 집']
out = [[h[0], h[3], h[2], [s[:6] for s in c], [len(s) for s in c]] for h, c in zip(H, C200)]
t = open(os.path.join(O, 'home200.html.tpl'), encoding='utf-8').read()
for k, v in (('__H__', out), ('__X__', X), ('__ST__', ST), ('__S__', S4)): t = t.replace(k, J(v))
wr('growth/home200.html', t)
# ── 대표 홈 50곳
NEW = ['지팍스 오르빗 200홈', 'GIP 슈퍼앱', '창업 도전실', '100년 브랜드 공방', '잠든 땅 연금', '부실채권 바로 알기', '경공매 최저가 내비', '땅 개발 소식 확인소', '13주 자금표', '기준지킴']
fam = R['fam'] + [[n, H[IDX[n] - 1][3]] for n in NEW]; cl = {k: v for k, v in R['cells'].items()}
for k, n in enumerate(NEW): cl[str(40 + k)] = [[[a, b + (' 결제' if b.endswith('원') else ''), u] for a, b, u in s] for s in C200[IDX[n] - 1]]
assert len(fam) == len(cl) == 50
c0, R0, RW = 450, 78, 62
def arc(r1, r2, a1, a2):
    p = lambda r, a: f'{c0 + r * math.cos(a):.1f},{c0 + r * math.sin(a):.1f}'
    return f'M{p(r2, a1)}A{r2},{r2} 0 0 1 {p(r2, a2)}L{p(r1, a2)}A{r1},{r1} 0 0 0 {p(r1, a1)}Z'
v = []
for k, m in enumerate(fam):
    a1 = -math.pi / 2 + 2 * math.pi * k / 50 + .006; a2 = -math.pi / 2 + 2 * math.pi * (k + 1) / 50 - .006
    for s in range(5):
        n = len(cl[str(k)][s]); v.append(f'<path d="{arc(R0 + s * RW + 2, R0 + (s + 1) * RW, a1, a2)}" fill="{ST[s][1]}" fill-opacity="{.18 if not n else min(1, .45 + n * .14):.2f}" class="cell" data-k="{k}" data-s="{s}"><title>{E(m[0])} · {ST[s][0]} {n}개</title></path>')
    am = (a1 + a2) / 2; rl = R0 + 5 * RW + 10; x, y = c0 + rl * math.cos(am), c0 + rl * math.sin(am); d = math.degrees(am); f = 90 < d % 360 < 270
    v.append(f'<text x="{x:.1f}" y="{y:.1f}" class="lb" transform="rotate({d + (180 if f else 0):.1f} {x:.1f} {y:.1f})" text-anchor="{"end" if f else "start"}" dominant-baseline="middle" data-k="{k}">{E(m[0])}</text>')
for s in range(5): v.append(f'<text x="450" y="{454 - R0 - s * RW - RW / 2:.0f}" class="sl">{s + 1}단</text>')
v.append(f'<circle cx="450" cy="450" r="{R0 - 4}" fill="#0B192C"/><text x="450" y="444" class="ct">GIP</text><text x="450" y="466" class="ct2">50개 홈</text>')
SVG = '<svg viewBox="-185 -185 1270 1270" role="img" aria-label="50개 홈 상품 5단 원형 시너지 로드맵" id="rmap">' + ''.join(v) + '</svg>'
free = sum(len(x[0]) for x in cl.values()); paid = sum(len(s) for x in cl.values() for s in x[1:])
def road(p):
    t = rd(p); i = t.index('<section class="s" id="road">'); j = t.index('</section>', i); s = t[i:j]
    s = s.replace('<h2>40개 홈', '<h2>50개 홈'); s = re.sub(r'무료 상품 \d+개, 유료 상품 \d+개', f'무료 상품 {free}개, 유료 상품 {paid}개', s); s = re.sub(r'<svg.*?</svg>', lambda _: SVG, s, flags=re.S); t = t[:i] + s + t[j:]
    q = re.search(r'var D ?= ?(?=\{"fam")', t).end(); e = dec.raw_decode(t[q:])[1]
    t = t[:q] + J({'fam': fam, 'st': [x[0] for x in ST], 'cells': cl}) + t[q + e:]
    t = re.sub(r'#rmap \.lb\{font-size:\d+px!important', '#rmap .lb{font-size:26px!important', t)
    return re.sub(r"'viewBox','-?\d+ -?\d+ \d+ \d+'", "'viewBox','-185 -185 1270 1270'", t)
wr('growth/road.html', road('growth/road.html')); g = re.sub(r'#rmap \.lb\{font-size:1\dpx', '#rmap .lb{font-size:26px', road('growth/index.html'))
# ── 연결 지도 50곳
ADD = {'지팍스 오르빗 200홈': ('관문', [('GIP 슈퍼앱', '휴대폰에서 이어서 쓰기'), ('사장님 공부방', '회사 일 배우기'), ('보조24', '받을 지원금 찾기')]), 'GIP 슈퍼앱': ('관문', [('바로앱', '설치 없는 앱 더 보기'), ('지팍스 오르빗 200홈', '필요한 홈 찾기'), ('통합 구독', '칼럼과 브리핑 받기')]),
 '창업 도전실': ('무료 상품', [('AI 창업스쿨', '창업 과정으로'), ('정책자금', '창업 자금 확인'), ('100년 브랜드 공방', '상표와 브랜드 만들기')]), '100년 브랜드 공방': ('확장', [('AI 웹스튜디오', '브랜드 홈페이지 만들기'), ('콘텐츠방앗간', '브랜드 알리는 글과 영상'), ('뷰티수출관', '해외에서 팔기')]),
 '잠든 땅 연금': ('무료 상품', [('땅 개발 소식 확인소', '우리 땅 주변 소식'), ('세무도움', '땅과 세금 일정')]), '부실채권 바로 알기': ('무료 상품', [('경공매 최저가 내비', '경매 일정과 값 확인'), ('헬로법', '계약과 서류 확인')]),
 '경공매 최저가 내비': ('확장', [('부실채권 바로 알기', '채권 구조 이해하기'), ('땅 개발 소식 확인소', '개발 발표 단계 확인')]), '땅 개발 소식 확인소': ('무료 상품', [('잠든 땅 연금', '놀리는 땅 쓰기'), ('경공매 최저가 내비', '주변 경매 확인')]),
 '13주 자금표': ('전환', [('받을돈 지킴이', '못 받은 돈부터 챙기기'), ('정책자금', '모자란 자금 확인'), ('남는장사', '새는 원가 찾기')]), '기준지킴': ('확장', [('인사도움', '직원 서류 맞추기'), ('안전도움', '안전 기준 맞추기'), ('GIP 보안관', '개인정보 지키기')])}
INC = {'GIP 지주': ('지팍스 오르빗 200홈', '필요한 홈 직접 찾기'), 'AI 창업스쿨': ('창업 도전실', '정부 창업 사업 준비'), '반나절임원': ('13주 자금표', '자금 흐름부터 보기'), '정책자금': ('기준지킴', '지원 뒤 지킬 기준'), '나홀로사장': ('100년 브랜드 공방', '내 상표 만들기')}
D = json.loads(json.dumps(L)); key = {d['n']: k for k, d in D.items()}
for i, n in enumerate(NEW):
    key[n] = f'n{i}'; c = C200[IDX[n] - 1]; pd = [x for s in c[1:] for x in s]
    D[key[n]] = {'n': n, 'role': ADD[n][0], 'url': re.sub(r'^https?://(www\.)?|/$', '', H[IDX[n] - 1][3]), 'free': H[IDX[n] - 1][2], 'prod': f'{pd[0][0]} {pd[0][1]}' if pd else '무료로 쓰는 홈입니다', 'nx': [list(x) for x in ADD[n][1]], 'fr': []}
for a, b in INC.items(): D[key[a]]['nx'].append(list(b))
miss = [(d['n'], x[0]) for d in D.values() for x in d['nx'] if x[0] not in key]; assert not miss, miss
for d in D.values(): d['fr'] = []; d.pop('score', None)
ed = []
for k, d in D.items():
    for n, w in d['nx']: D[key[n]]['fr'].append([d['n'], w]); ed.append((k, key[n]))
for d in D.values(): d['inb'] = len(d['fr'])
assert len(D) == 50
RO = ['관문', '무료 상품', '전환', '확장', '도약']; COL = ['#0B192C', '#0E7C66', '#1F4FD1', '#B4400A', '#C9A227']; hub = key['GIP 지주']; CC = 760; RR = [150, 285, 410, 525, 630]
rings = [[k for k, d in D.items() if d['role'] == r and k != hub] for r in RO]; tw = lambda s: sum(25 if ord(ch) > 255 else 8 if ch == ' ' else 17 for ch in s)
def place(off, orders):
    P = {}; B = [(0, 0, 330, 215), (CC - 66, CC - 66, CC + 66, CC + 66)]
    for r, ks in enumerate(orders):
        for i, k in enumerate(ks):
            a = off[r] + 2 * math.pi * i / len(ks); x, y = CC + RR[r] * math.cos(a), CC + RR[r] * math.sin(a); s = 15 + min(D[k]['inb'], 6) * 2; w = tw(D[k]['n']); P[k] = (x, y, s); B.append((x - w / 2, y + s + 4, x + w / 2, y + s + 32)); B.append((x - s, y - s, x + s, y + s))
    return P, B
def cost(B): return sum(max(0, min(a[2], b[2]) - max(a[0], b[0]) + 8) * max(0, min(a[3], b[3]) - max(a[1], b[1]) + 4) for i, a in enumerate(B) for b in B[i + 1:] if a[0] < b[2] + 8 and b[0] < a[2] + 8 and a[1] < b[3] + 4 and b[1] < a[3] + 4)
rnd = random.Random(7); st = ([rnd.random() * 6.28 for _ in RR], [r[:] for r in rings]); best = cost(place(*st)[1])
for _ in range(60000):
    if best <= 0: break
    of, od = st[0][:], [r[:] for r in st[1]]; q = rnd.randrange(5)
    if rnd.random() < .5: of[q] += rnd.gauss(0, .25)
    elif len(od[q]) > 1: a, b = rnd.sample(range(len(od[q])), 2); od[q][a], od[q][b] = od[q][b], od[q][a]
    n = cost(place(of, od)[1])
    if n <= best: st, best = (of, od), n
print('글자 겹침', round(best)); P = place(*st)[0]; P[hub] = (CC, CC, 62)
m = '<defs><marker id="ar" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="5" markerHeight="5" orient="auto-start-reverse"><path d="M0,0L10,5L0,10z" fill="#9AA6B8"/></marker></defs>' + ''.join(f'<circle cx="{CC}" cy="{CC}" r="{r}" class="rg"/>' for r in RR)
nm = ['관문', '무료 상품', '전환', '확장', '도약']
m += ''.join(f'<text x="24" y="{40 + i * 30}" class="rl" text-anchor="start">{i + 1}단 {nm[i]} {len(rings[i])}곳</text>' for i in range(5)) + '<text x="24" y="190" class="rl" text-anchor="start">가운데 GIP 지주</text>'
for a, b in ed:
    (x1, y1, s1), (x2, y2, s2) = P[a], P[b]; qx, qy = CC + ((x1 + x2) / 2 - CC) * .72, CC + ((y1 + y2) / 2 - CC) * .72; l = math.hypot(x2 - qx, y2 - qy) or 1
    m += f'<path d="M{x1:.0f},{y1:.0f} Q{qx:.0f},{qy:.0f} {x2 - (x2 - qx) / l * (s2 + 3):.0f},{y2 - (y2 - qy) / l * (s2 + 3):.0f}" class="e" data-a="{a}" data-b="{b}" marker-end="url(#ar)"/>'
for k, (x, y, s) in P.items():
    m += f'<g class="n" data-k="{k}" tabindex="0" role="button" aria-label="{E(D[k]["n"])}"><circle cx="{x:.0f}" cy="{y:.0f}" r="{s}" fill="{COL[RO.index(D[k]["role"])]}"/>' + (f'<text x="{CC}" y="{CC + 8}" class="c">{E(D[k]["n"])}</text></g>' if k == hub else f'<text x="{x:.0f}" y="{y + s + 25:.0f}" text-anchor="middle">{E(D[k]["n"])}</text></g>')
t = rd('growth/link.html'); t = re.sub(r'<svg id="mp".*?</svg>', lambda _: f'<svg id="mp" viewBox="0 0 1520 1520" role="img" aria-label="50개 홈 원형 5단 시너지 연결 로드맵">{m}</svg>', t, flags=re.S).replace('40개 홈', '50개 홈')
t = re.sub(r'<small>연결 \d+개 · 홈 \d+곳', f'<small>연결 {len(ed)}개 · 홈 50곳', t); q = re.search(r'\bD ?= ?(?=\{")', t).end(); t = t[:q] + J(D) + t[q + dec.raw_decode(t[q:])[1]:]
t = t.replace("+' · 받는 연결 '+d.inb+' · 평가 '+d.score+'/40</small>", "+' · 받는 연결 '+d.inb+'</small>").replace('(기준일 2026-12-19)', '(기준일 2026-12-27)')
rows = ''.join('<tr>' + ''.join(f'<td>{E(str(c))}</td>' for c in ('중심' if k == hub else f'{RO.index(d["role"]) + 1}단', d['n'], d['role'], d['inb'], d['free'], d['prod'], ' · '.join(x[0] for x in d['nx']))) + '</tr>' for k, d in sorted(D.items(), key=lambda z: (z[0] != hub, RO.index(z[1]['role']))))
t = re.sub(r'<tbody>.*?</tbody>', lambda _: f'<tbody>{rows}</tbody>', t, flags=re.S)
t = re.sub(r'\.n text\{font-size:\d+px!important', '.n text{font-size:27px!important', t).replace('.rl{font-size:20px!important', '.rl{font-size:25px!important'); wr('growth/link.html', t)
# ── 넣기: GIP 모멘텀, 지팍스 오르빗 200홈
g = g.replace('홈 앤 홈 연결 화살표 지도 — 40개 홈이 서로 이어지는 길', '홈 앤 홈 연결 화살표 지도 — 50개 홈이 서로 이어지는 길')
def box(cls, src, head):
    return f'''<!--H200--><section id="home200" {cls} aria-labelledby="home200-t">
<h2 id="home200-t">GIPAX ORBIT 200 HOME{head}</h2>
<p style="margin:8px 0 14px;font-size:17px;font-weight:600">홈 200곳을 50곳씩 네 장에 담았습니다. 원을 누르면 그 홈의 상품과 함께 쓰는 홈이 바로 이어집니다.</p>
<iframe src="{src}" title="GIPAX ORBIT 200 HOME 5단 원형 시너지 로드맵" loading="lazy" id="home200-f" style="display:block;width:100%;height:2500px;border:1px solid #D5DAE1;border-radius:14px;background:#fff"></iframe>
<script>addEventListener('message',function(e){{if(e.origin===location.origin&&e.data&&e.data.gipH200){{var f=document.getElementById('home200-f');if(f)f.style.height=Math.min(Math.max(+e.data.gipH200,600),6000)+'px'}}}});</script>
</section><!--/H200-->
'''
cut = lambda t: re.sub(r'<!--H200-->.*?<!--/H200-->\n?', '', t, flags=re.S)
g = cut(g); i = g.index('<section class="s" id="model">'); wr('growth/index.html', g[:i] + box('style="max-width:1320px;margin:56px auto;padding:0 16px"', 'home200.html', ' — 5단 원형 시너지 로드맵') + g[i:])
z = cut(t200); i = z.index('</section></div></main>') + 10; z = z[:i] + box('', '/growth/home200.html', ', 원으로 보는 연결 로드맵') + z[i:]
if '#home200' not in z[:z.index('</header>')]: z = z.replace('<a href="#map">연동표</a>', '<a href="#map">연동표</a><a href="#home200">원형 로드맵</a>')
wr('200/index.html', z)
print('50곳 무료', free, '유료', paid, '연결', len(ed), '/ 200곳 상품', sum(sum(len(s) for s in c[1:]) for c in C200), [len(r) for r in rings], os.path.getsize(os.path.join(G, 'growth/home200.html')))
