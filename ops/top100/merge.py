"""나눠서 잰 결과(today/part*.json)를 하나로 합친다. 쓰는 법: python3 ops/top100/merge.py 폴더"""
import json,sys,glob,os
D=sys.argv[1] if len(sys.argv)>1 else os.path.dirname(os.path.abspath(__file__))+'/today'
P=[json.load(open(f,encoding='utf8')) for f in sorted(glob.glob(D+'/part*.json'))]
IT={x[0]:x for x in json.load(open(os.path.dirname(os.path.abspath(__file__))+'/items.json',encoding='utf8'))}
if not P:sys.exit('합칠 것이 없음')
n=int(P[0]['part'].split('/')[1]);o=P[0];out=[]
for i,x in enumerate(o['items']):
    if IT[x['n']][4]=='w':
        for p in P[1:]:
            y=p['items'][i];x['seen']+=y['seen'];x['ok']+=y['ok'];x['bad']+=y['bad']
        x['bad']=x['bad'][:3000]
    out.append(x)
o.update(items=out,part=f'{len(P)}/{n}',seen=sum(x['seen'] for x in out),ok=sum(x['ok'] for x in out),pass_items=sum(1 for x in out if x['seen'] and x['seen']==x['ok']))
H=os.path.dirname(os.path.abspath(__file__))+'/today';json.dump(o,open(H+'/result.json','w',encoding='utf8'),ensure_ascii=False,indent=0)
L=[f"# 세계 수준 품질 100 결과\n\n{o['at']} · 화면 {o['pages']:,}장 · 잰 것 {o['seen']:,}번 가운데 통과 {o['ok']:,}번({100*o['ok']/o['seen']:.2f}%) · 모든 화면이 통과한 항목 {o['pass_items']}/100"+('' if len(P)==n else f'\n\n나눈 {n}몫 가운데 {len(P)}몫만 왔다. 다시 돌릴 것'),'\n| 번호 | 항목 | 통과 | 보기 |\n|---|---|---|---|']
for x in out:L.append(f"| {x['n']} | {x['name']} | {x['ok']:,}/{x['seen']:,} | {(x['bad'][0][:90] if x['bad'] else '').replace('|','/')} |")
open(H+'/result.md','w',encoding='utf8').write('\n'.join(L)+'\n');print(L[0])
