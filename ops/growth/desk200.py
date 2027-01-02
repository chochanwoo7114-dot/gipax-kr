#!/usr/bin/env python3
"""안내 데스크 배너(200곳 + more90.txt) (baroapp-kr/shared/gip-desk200.js) 만들기 + 공용 부품이 없는 홈에 스크립트 한 줄 넣기. 명단: 200/index.html. 다시 돌려도 결과가 같다."""
import json, os, re
O = os.path.dirname(os.path.abspath(__file__)); G = os.path.dirname(os.path.dirname(O)); B = os.path.join(os.path.dirname(G), 'baroapp-kr/shared')
t = open(G + '/200/index.html', encoding='utf-8').read(); dec = json.JSONDecoder(); H = dec.raw_decode(t[t.index('H=[[') + 2:])[0]; X = dec.raw_decode(t[t.index('X=[[') + 2:])[0]
DS = {int(a): b for a, b in (l.split('|') for l in open(O + '/desc200.txt', encoding='utf-8').read().split('\n') if l)}; assert sorted(DS) == list(range(1, 201)) and max(len(b.replace(' ', '')) for b in DS.values()) <= 8  # 2026-12-29 대표 지시: 배너마다 브랜드 밑 한 줄 설명(여덟 자까지)
order = {h: i for i, h in enumerate(a for x in X for a in x[1:])}; ids = sorted(range(1, 201), key=lambda i: (H[i - 1][4], order[i])); assert len(set(ids)) == 200
# 2026-12-27 대표 지시: 흰 바탕 위에 하늘, 연한 오렌지, 연한 하늘, 연한 붉은, 연한 군청, 오렌지 여섯 색을 분야 순서대로 두 번 돌린다
C = ['#8FD3F8', '#FFE3C2', '#DCF1FD', '#FFCFCB', '#C3CFF2', '#FFB866'] * 2
J = lambda o: json.dumps(o, ensure_ascii=False, separators=(',', ':')); L = [[H[i - 1][0], H[i - 1][3].replace('https://www.gipax.kr/', '/'), H[i - 1][4], i, H[i - 1][1], DS[i]] for i in ids]; M = [l.split('|') for l in open(O + '/more90.txt', encoding='utf-8').read().split('\n') if l]; K = [[m[1], m[0] if m[0][:4] == 'http' else '/' + m[0] + '/', int(m[4]), 201 + n, m[2], m[3]] for n, m in enumerate(M)]; L = sorted(L + K, key=lambda x: x[2]); assert max(len(m[3].replace(' ', '')) for m in M) <= 8  # 2027-01-03 대표 지시: 200곳 뒤에 만든 홈도 같은 크기, 같은 모양의 배너로 넣는다(more90.txt, 마크 200/marks2.webp); assert all(x[4] and x[4].isascii() for x in L) and len({x[4] for x in L}) == len(L)  # 2026-12-27 대표 지시: 배너 이름은 모두 영어 브랜드 이름
open(B + '/gip-desk200.js', 'w', encoding='utf-8').write(open(O + '/desk200.js.tpl', encoding='utf-8').read().replace('__L__', J(L)).replace('__NN__', str(len(L))).replace('__MV__', __import__('hashlib').sha256(open(G + '/200/marks2.webp', 'rb').read()).hexdigest()[:8]).replace('__C__', J(C)).replace('__XV__', __import__('hashlib').sha256(open(G + '/200/cross/index.html', 'rb').read()).hexdigest()[:8]).replace('__AV__', __import__('hashlib').sha256(open(B + '/gip-art.js', 'rb').read()).hexdigest()[:8]).replace('__FV__', __import__('hashlib').sha256(open(B + '/gip-find.js', 'rb').read()).hexdigest()[:8]))
TAG = '<script src="https://baroapp.kr/shared/gip-desk200.js?v=1" defer></script>'; put = []
for h in H + [[0, 0, 0, 'https://www.gipax.kr' + k[1]] for k in K if k[1][0] == '/' and k[1] not in ('/dub-en/', '/dubai/', '/govkit/', '/govkit/field/')]:
    if 'www.gipax.kr/' not in h[3]: continue
    p = h[3].split('www.gipax.kr')[1].split('#')[0]; f = next(x for x in (G + p + 'index.html', G + p + '/index.html', G + p + '.html', G + p) if os.path.isfile(x)); s = open(f, encoding='utf-8', newline='').read()
    if 'gip-shared.js' in s: continue
    put.append(os.path.relpath(f, G))
    if 'gip-desk200.js' not in s: i = s.lower().rindex('</body>'); open(f, 'w', encoding='utf-8', newline='').write(s[:i] + TAG + s[i:])
R = G + '/ops/autoup/rules.json'; r = [x for x in json.load(open(R, encoding='utf-8')) if x['id'] != 'R003']
r.append({'id': 'R003', 'name': '안내 데스크 200칸이 빠진 홈에 부품', 're': r'\A(?![\s\S]*(?:gip-shared\.js|gip-desk200\.js))([\s\S]*)</body>', 'to': '\\1' + TAG + '</body>', 'web': put, 'src': [], 'by': '대표 지시 2026-12-27 08:44 모든 홈 200 하단에 삽입', 'on': '2026-12-27'})
open(R, 'w', encoding='utf-8').write(json.dumps(r, ensure_ascii=False, indent=1)); print(len(put), '곳에 부품')
