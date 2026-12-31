"""토스에 내기 전 자동 검사. python3 ops/toss/check.py [--live 주소] 가 틀림 0건이어야 신청하고, 승인 뒤에도 날마다 돈다(top100.yml).
1 카드 결제 묶음에 입점 불가 홈이 섞였는지 2 FORM MALL 상품과 글에 막힌 말이 있는지 3 다른 홈으로 가는 길이 있는지 4 토스가 보는 항목이 다 있는지"""
import os,re,sys,json,subprocess,glob
A=os.path.dirname(os.path.abspath(__file__));R=os.path.dirname(os.path.dirname(A));S=R+'/ops/formmall/site';bad=[];n=0
def ok(name,v,why=''):
    global n;n+=1
    if not v:bad.append(name+(': '+str(why)[:160] if why else ''))
B=[l.rstrip('\n').split('|') for l in open(A+'/blocked.txt',encoding='utf8') if l.strip() and l[0]!='#'];G={g for b in B for g in b[4].split()}
D=json.loads(subprocess.run(['node','-e',"global.window={};require('./pay/products.js');const P=window.GIPAX_PAY,o={};for(const g of P.groups)for(const i of g.items)o[i.id]=[i.name,i.price,g.id];console.log(JSON.stringify({on:P.online,s:P.seller,k:P.clientKey,o,g:P.groups.map(g=>g.id)}))"],cwd=R,capture_output=True,text=True).stdout)
x=sorted(G&set(D['on']));ok('카드 결제 묶음에 입점 불가 홈이 없음',not x,x);ok('막는 목록의 묶음 이름이 상품표에 있음',G<=set(D['g']),G-set(D['g']))
ok('gipax.kr 결제 센터에 실제 결제 키가 없음(토스가 이 주소를 승인한 뒤에만 넣는다)',not D['k'] or os.path.exists(A+'/gipax-approved.txt'))
rd=lambda p:open(p,encoding='utf8').read();tx=lambda h:re.sub(r'\s+',' ',re.sub(r'<[^>]+>',' ',re.sub(r'<(script|style).*?</\1>','',h,flags=re.S)))
H={os.path.relpath(p,S):rd(p) for p in glob.glob(S+'/**/*.html',recursive=True)};ok('FORM MALL 화면이 있음',len(H)>10,len(H))
W=re.compile(r'장례|상조|추모|임종|경매|공매|부실채권|대출|예금|적금|대부|펀딩|충전|선결제|상품권|랜덤|추첨|당첨|복권|광고(?! 메일)|마케팅|챗봇|채팅|상담원|녹음|CCTV|투자|주식(?!회사)|코인|가상화폐|NFT|사주|운세|타로|컨설팅|임대료|물풍선|보장|1위|최고|무조건')
for f,h in H.items():
    m=sorted(set(W.findall(tx(h))));ok(f'{f} 막힌 말 없음',not m,m)
    L=[u for u in re.findall(r'(?:href|src)="(https?://[^"]+)"',h) if not re.match(r'https://(formmall\.kr|js\.tosspayments\.com)/',u)];ok(f'{f} 다른 사이트로 가는 길 없음',not L,L)
    for u in re.findall(r'(?:href|src)="(/[^"#?]*)',h):ok(f'{f} {u} 열림',os.path.exists(S+(u if u!='/' else '/index.html')),u)
    s=D['s'];ok(f'{f} 하단 사업자 정보 7가지',all(v in h for v in(s['name'],s['ceo'],s['bizNo'],s['address'],s['tel'],s['email'],s['mailOrderNo'])))
P=json.loads(re.search(r',p:(\{.*?\})\};',rd(S+'/p.js'))[1]);conf=rd(R+'/pay/worker/confirm.js')
for c,(nm,p) in P.items():
    h=H.get(f'p/{c}.html','');ok(f'{c} 화면 값과 결제 값이 같음',f'{p:,}원' in h and D['o'][c][1]==p and re.search(rf"'{c}': {p}\b",conf),p);ok(f'{c} 받을 파일이 있음',os.path.getsize(S+f'/dl/{c}.gpk')>1000);ok(f'{c} 카드로 팔아도 되는 묶음',D['o'][c][2] not in G)
    ok(f'{c} 제공 시기, 기간, 환불이 적혀 있음',all(k in h for k in('받는 때','쓰는 기간','환불')));ok(f'{c} 50만 원 아래',p<500000)
import hashlib;I=[hashlib.md5(open(p,'rb').read()).hexdigest() for p in glob.glob(S+'/img/*.jpg')];ok('상품 그림이 상품마다 있고 겹치지 않음',len(I)==len(set(I))==len(P),(len(I),len(P)))
ok('비회원으로 살 수 있음','회원가입 없이' in H['cart.html']);ok('시크릿 키가 파일에 없음',not re.search(r'(live|test)_g?sk_\w{8}',''.join(rd(p) for p in glob.glob(S+'/*.js'))+''.join(H.values())))
if '--live' in sys.argv:
    import urllib.request as U;u=sys.argv[sys.argv.index('--live')+1].rstrip('/')
    for f in H:
        try:t=U.urlopen(u+'/'+f,timeout=20).read().decode('utf8');ok(f'{f} 실제 사이트와 같음',tx(t)==tx(H[f]))
        except Exception as e:ok(f'{f} 실제로 열림',0,e)
print(f'토스 검사 {n}가지, 틀림 {len(bad)}');[print('-',b) for b in bad[:40]];sys.exit(1 if bad else 0)
