"""결제 시험이 두 번 연달아 틀리면 판매 사인을 모두 거둔다. 다시 여는 것은 고친 뒤 ops/release100/sign.py ok 로만 한다."""
import json,os
os.chdir(os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))));r=json.load(open('pay/release.json'))
if r.get('ok') or r.get('trial') or r.get('pass'):
    r['ok']=[];r['trial']=[];r['pass']=False;t=json.dumps(r,ensure_ascii=False);open('pay/release.json','w').write(t+'\n');open('pay/release.js','w').write('window.GIPAX_OK='+t+';\n');print('판매를 멈춤')
else:print('판매 중인 상품이 없어 멈출 것이 없음')
