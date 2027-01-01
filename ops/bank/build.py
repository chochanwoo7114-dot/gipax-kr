#!/usr/bin/env python3
"""계좌이체 주문 서버(구글 접수기) 묶음을 만든다: python3 ops/bank/build.py → ops/bank/server.txt
접수기 원본(matgimai-com/ops/intake/Code.gs) + Order.gs + 이용권 규칙(pay/gpx-home.js) + 상품표. 상품이나 값을 바꾸면 다시 만들어 구글 접수기에 붙여 넣고 새 버전으로 배포한다."""
import json,re,os
R=os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))));rd=lambda p:open(p,encoding='utf8').read();os.chdir(R)
s=rd('pay/worker/confirm.js');PR={a:int(b) for a,b in re.findall(r"'([A-Z0-9-]+)':\s*(\d+)",s[s.index('PRICES = {'):s.index('\n};')])}
P={x[0]:[x[1],x[3]] for x in json.load(open('200/find.json',encoding='utf8'))['p']};pat=re.compile(r'(TEUM|RLF|UNIV|SME|APP|KIT)-');SKIP=re.compile(r'(BAL|MTG)-')  # 후원과 충전권은 계좌이체로 팔지 않는다
G={k:v for k,v in P.items() if k in PR and not pat.match(k) and not SKIP.match(k)}  # 만들어 둔 파일이나 만드는 차례가 있는 상품만. 나머지는 주문 요청을 먼저 받는다
for k,v in G.items():assert PR.get(k,v[1])==v[1],(k,v,PR[k])
DL=json.loads(re.search(r'new Set\((\[.*?\])\)',rd('pay/worker/dl-list.js'),re.S)[1]);B=json.loads(re.search(r'BUNDLE = (\{.*?\});',rd('pay/worker/bundle.js'),re.S)[1]);j=lambda o:json.dumps(o,ensure_ascii=False,separators=(',',':'))
import subprocess
ON=json.loads(subprocess.run(['node','-e',"global.window={};require('./pay/products.js');const P=window.GIPAX_PAY;console.log(JSON.stringify(P.groups.filter(g=>P.online.includes(g.id)).flatMap(g=>g.items.map(i=>i.id))))"],capture_output=True,text=True,check=True).stdout)
CARD=[k for k in ON if k in G and G[k][1]<500000 and any(x in DL for x in B.get(k,[k]))];assert CARD
AP=re.search(r"var AP = '(\d*)'",rd('pay/gpx-home.js'))[1];L=rd('pay/gpx-applist.js');L=json.loads(L[L.index('=')+1:].rstrip().rstrip(';'));NM={str(i):[L[i][0]] for i,c in enumerate(AP) if c=='9'}  # 1만 원 앱 이름
c=rd('../matgimai-com/ops/intake/Code.gs')
out=c.rstrip()+'\n\n'+rd('ops/bank/Order.gs').rstrip()+'\n\n'+'globalThis.GPXAPPN = '+j(NM)+';\n'+rd('pay/gpx-home.js').rstrip()+'\nvar GPXHOME = globalThis.GPXHOME;\nvar GOODS = '+j(G)+';\nvar BUNDLE = '+j({k:v for k,v in B.items() if k in G})+';\nvar CARD = '+j(' '+' '.join(CARD)+' ')+';\nvar FILES = '+j(' '+' '.join(x for x in DL if not SKIP.match(x))+' ')+';\n'
open('ops/bank/server.txt','w',encoding='utf8').write(out);open('pay/bank/ids.js','w').write('/* 계좌이체로 바로 사는 상품. ops/bank/build.py 가 만든다 */\nwindow.GPXBANKIDS='+j(' '+' '.join(G)+' ')+';\nwindow.GPXBANKFILES='+j(' '+' '.join(k for k in G if any(x in DL for x in B.get(k,[k])))+' ')+';\n');print('상품',len(G),'카드',len(CARD),'파일',len(DL),'크기',len(out.encode()))
