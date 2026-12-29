"""컨트롤 타워 '상품 코드'와 '종합 관제' 메뉴가 읽는 문서(cdb/sku)를 만든다: python3 ops/pricing/tower.py sku.json"""
import json,sys,os
d=json.load(open(os.path.dirname(os.path.abspath(__file__))+'/result.json'));W=['카드','접수','예정','문의'];K=['파일','자동','맞춤','사람']
o=dict(k='sku',at=d['at'],n=d['n'],rule=d['rule'],bad=d['bad'][:60],ex=d['ex'],home=d['home'],p=[[a,b,c,h,u if not u.startswith('/pay/#') else '',K.index(k),W.index(s)] for a,b,c,h,u,k,s,_ in d['p']])
t=json.dumps(o,ensure_ascii=False,separators=(',',':'));open(sys.argv[1],'w').write(t);print(len(t.encode()),'바이트')
