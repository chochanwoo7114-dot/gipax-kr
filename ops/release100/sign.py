"""출고 OK 사인: 검사 결과를 보고 팔아도 되는 상품 목록(pay/release.json, pay/release.js)을 씁니다.
  python3 ops/release100/sign.py hold  결과폴더   사인받은 상품 가운데 오늘 걸린 것만 뺀다(자동 점검이 씀. 새로 넣지 않음)
  python3 ops/release100/sign.py ok    결과폴더   100가지를 모두 통과한 상품에 사인한다(Claude 가 결과를 읽고 확인한 뒤에만 씀)
  python3 ops/release100/sign.py trial 상품코드   실제 카드 시험에 쓸 상품 하나를 연다. 코드 대신 off 를 주면 닫는다
100가지 가운데 하나라도 실패하거나 확인하지 못한 상품은 사인하지 않습니다. 검사가 20시간보다 오래됐으면 새로 사인하지 않습니다."""
import datetime, json, os, sys
KST = datetime.timezone(datetime.timedelta(hours=9)); now = datetime.datetime.now(KST); J = 'pay/release.json'
r = json.load(open(J)) if os.path.isfile(J) else {'at': '', 'ok': [], 'trial': []}; m, a = sys.argv[1], sys.argv[2]
if m == 'trial': r['trial'] = [] if a == 'off' else [a]
else:
    d = json.load(open(os.path.join(a, 'result.json'))); good = {o['id'] for o in d['items'] if not o['fail'] and not o['wait']}; old = set(r['ok'])
    if m == 'hold': r['ok'] = sorted(old & good)
    elif m == 'ok':
        if now - datetime.datetime.strptime(d['at'], '%Y-%m-%d %H:%M').replace(tzinfo=KST) > datetime.timedelta(hours=20): raise SystemExit('검사 결과가 오래되어 사인하지 않음')
        r['ok'] = sorted(good)
    print(f"상품 {len(d['items'])}개, 100가지 통과 {len(good)}개, 판매 OK {len(r['ok'])}개, 새로 연 것 {len(set(r['ok']) - old)}개, 멈춘 것 {sorted(old - set(r['ok']))[:20]}")
# 작은 앱 이용권(학생, 중소기업, 생활 안내, 국민 불편, AI 키트): 상품이 수천 개라 하나씩 사인하지 않고, 결제 전 과정 시험(ops/paycheck/homes.py)이 하나도 틀리지 않았을 때 한꺼번에 연다
if m in ('ok', 'hold'):
    try: h = json.load(open('ops/paycheck/today/homes.json')); fresh = now - datetime.datetime.strptime(h['at'], '%Y-%m-%d %H:%M').replace(tzinfo=KST) < datetime.timedelta(hours=36); fine = fresh and not h['bad']
    except Exception: fine = False
    r['pass'] = bool(fine and (r.get('pass') or m == 'ok' and r['ok'])); print('작은 앱 이용권:', '팔 수 있음' if r['pass'] else '닫힘')
r['at'] = now.strftime('%Y-%m-%d %H:%M'); t = json.dumps(r, ensure_ascii=False)
open(J, 'w').write(t + '\n'); open('pay/release.js', 'w').write('window.GIPAX_OK=' + t + ';\n')
