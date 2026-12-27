"""검사 결과를 컨트롤 타워 '판매 상품' 메뉴에 넣을 문서로 만듭니다: python3 ops/release100/tower.py 결과폴더 shop.json"""
import json, sys
d = json.load(open(sys.argv[1] + '/result.json')); L = json.load(open('ops/release100/list.json')); r = json.load(open('pay/release.json'))
o = {'k': 'shop', 'at': d['at'], 'sv': d.get('sv', {}), 'sign': r['at'], 'ok': r['ok'], 'c': [[x[1], x[2]] for x in L],
     'l': [[i['id'], i['name'], i['group'], i['brand'].split(' · ')[0], i['price'], i['home'], int(i['online']), int(i['made']), i['fail'], i['wait']] for i in d['items']]}
w = {}; [w.setdefault(','.join(map(str, x[9])), 0) for x in o['l']]; W = list(w); o['w'] = [[int(n) for n in z.split(',') if n] for z in W]   # 기다리는 번호 묶음은 한 번만 적음
for x in o['l']: x[9] = W.index(','.join(map(str, x[9])))
t = json.dumps(o, ensure_ascii=False, separators=(',', ':')); open(sys.argv[2], 'w').write(t); print(len(t.encode()), '바이트')
