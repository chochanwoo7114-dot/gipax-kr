#!/usr/bin/env python3
"""연속 학습 (2027-01-02 대표 지시: 명령한 내용과 결과를 저장하고 배우는 프로그램).
지시와 결과는 비공개 장부(아티팩트 '배움 장부')에만 둔다. 이 저장소에는 배운 규칙만 둔다. 사람 이름, 연락처, 돈, 계정, 전략은 적지 않는다.
쓰는 법
  python3 ops/learn/learn.py                         LESSONS.md 를 다시 쓰고 점검한다
  python3 ops/learn/learn.py add 번호이름 "규칙" "까닭"   새로 배운 것을 더한다. 같은 이름이면 되풀이 횟수를 1 올린다
  python3 ops/learn/learn.py like "낱말"               비슷한 것이 이미 있는지 본다
기계로 볼 수 있는 규칙은 check [파일, 정규식, 있어야/없어야] 를 적으면 올릴 때마다 저절로 본다(ops/gate/hooks)."""
import json,os,re,sys,datetime
O=os.path.dirname(os.path.abspath(__file__));R=os.path.dirname(os.path.dirname(O));P=O+'/lessons.json'
L=json.load(open(P,encoding='utf8'));a=sys.argv[1:];KST=datetime.timezone(datetime.timedelta(hours=9));T=datetime.datetime.now(KST).date().isoformat()
PRIV=re.compile(r'01\d-?\d{3,4}-?\d{4}|[\w.]+@[\w.]+|\d{6}-\d{7}|\d{2,6}-\d{2,6}-\d{4,}|비밀번호\s*[:=]')
if a[:1]==['like']:
    for x in L:
        if any(w in x['t']+x['why'] for w in a[1].split()):print(x['id'],x['n'],x['t'])
    sys.exit()
if a[:1]==['add']:
    i,t,w=a[1:4];assert re.fullmatch(r'[a-z0-9-]{3,30}',i),'번호이름은 영문 소문자'
    if PRIV.search(t+w):sys.exit('연락처나 번호가 들어 있어 더하지 않았습니다. 비공개 장부에만 적으세요.')
    o=next((x for x in L if x['id']==i),None)
    if o:o.update(t=t,why=w,n=o['n']+1,d=T)
    else:L.append(dict(id=i,t=t,why=w,n=1,d=T))
    json.dump(L,open(P,'w',encoding='utf8'),ensure_ascii=False,indent=0)
L.sort(key=lambda x:(-x['n'],x['d']),reverse=False)
S='# 지금까지 배운 것\n\n일을 시작하기 전에 읽는다. 되풀이된 것이 위에 있다. 만드는 곳은 `ops/learn/learn.py` 이고 직접 고치지 않는다.\n\n'+'\n'.join(f"{i+1}. **{x['t']}** ({x['n']}번 겪음) {x['why']}" for i,x in enumerate(L))+'\n'
q=O+'/LESSONS.md'
if not os.path.exists(q) or open(q,encoding='utf8').read()!=S:open(q,'w',encoding='utf8').write(S)
bad=0
for x in L:
    if PRIV.search(x['t']+x['why']):bad+=1;print('틀림 개인 정보',x['id'])
    if 'check' in x:
        f,r,m=x['check'];s=open(R+'/'+f,encoding='utf8').read();h=bool(re.search(r,s))
        if h!=(m=='있어야'):bad+=1;print('틀림 배운 것을 어김:',x['t'],f)
print('배운 것',len(L),'틀림',bad);sys.exit(bad>0)
