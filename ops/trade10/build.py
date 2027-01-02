#!/usr/bin/env python3
"""현장과 공장 도구: 업종 홈 열 곳, 앱 100개, 모음(/trade/). 2026-12-30 대표 지시.
쓰는 법: node ops/trade10/fuzz.js (틀림 0) → python3 ops/trade10/build.py [--og] → git add → ops/top100/apply.py --only 주소
셈은 업종별 js(rcon.js ...)의 T(...) 하나가 앱 하나다. 이름, 칸, 셈, 셈하는 법, 조심할 점이 모두 그 안에 있다. 기준 숫자를 바꾸면 ops/trade10/verify.py 로 따로 셈한 답과 맞춰 본다."""
import sys,os,subprocess,json
d=os.path.dirname(os.path.abspath(__file__));src=open(d+'/../trend6/build.py',encoding='utf8').read()
__file__=d+'/../trend6/build.py';exec(src[:src.index("os.makedirs(R+'/trend'")]);d=R+'/ops/trade10';V='1'
S=lambda b:M(b)
H=dict(
rcon=dict(g=0,n='철콘반장',e='CONCRETE CREW',s='철근콘크리트 현장의 셈',c=('#2b2f36','#4a5a6a','#eef0f2','#ff8c1a'),m='<path d="M6 44h52v14H6z" fill="#2b2f36"/><path d="M14 6v44M32 6v44M50 6v44M8 18h48M8 32h48" stroke="#ff8c1a" stroke-width="5"/>',h='레미콘은<br>기다려 주지 않습니다',q='철근을 어떻게 자를지, 몇 시까지 부을지, 며칠 뒤 뗄지. 현장에서 바로 답이 나옵니다.',w='이어 치는 시각을 넘기거나 거푸집을 하루 일찍 떼면 되돌릴 수 없습니다.',r=['duedate','proofbox','cutplan']),
coatday=dict(g=0,n='마를날',e='COATING DAY',s='방수와 도장 현장의 셈',c=('#103b3f','#0d6e6e','#e8f3f2','#f4b942'),m='<path d="M8 8h40v18H8z" fill="#103b3f"/><path d="M48 16h8v18H32v8" stroke="#103b3f" stroke-width="5" fill="none"/><path d="M26 42h12v16H26z" fill="#f4b942"/>',h='오늘 칠해도<br>붙어 있을까요',q='이슬점, 젖은 두께, 다시 칠하는 시각을 셈해 석 달 뒤 들뜨는 일을 막습니다.',w='방수와 도장 하자는 대개 바른 날의 날씨와 두께에서 시작합니다.',r=['proofbox','redline','duedate']),
tilejoint=dict(g=0,n='줄눈',e='TILE JOINT',s='타일과 돌 붙이는 셈',c=('#4a2430','#96405a','#f8eef1','#6fc2b4'),m='<path d="M6 6h24v24H6zM34 34h24v24H34z" fill="#4a2430"/><path d="M34 6h24v24H34zM6 34h24v24H6z" fill="#6fc2b4"/>',h='끝에 남는<br>2cm 조각이 없게',q='어디서 붙이기 시작할지 그림으로 보여 주고, 박스와 접착제, 물매까지 셈합니다.',w='시작점 하나가 벽 전체의 모양을 정합니다. 붙이고 나면 고칠 수 없습니다.',r=['cutplan','proofbox','waitline']),
elecwork=dict(g=0,n='전기반장',e='ELECTRIC CREW',s='전기 공사의 셈',c=('#1d2a57','#3550a8','#edf0f9','#ffd23f'),m='<path d="M36 4L12 36h16l-6 24 28-36H34z" fill="#ffd23f" stroke="#1d2a57" stroke-width="4" stroke-linejoin="round"/>',h='한 상만<br>뜨겁지 않게',q='부하를 세 상에 고르게 나누고, 전압 떨어짐과 관 굵기, 당기는 힘까지 봅니다.',w='도면대로 했는데 불이 깜빡이거나 차단기가 떨어지는 까닭은 대개 이 열 가지 안에 있습니다.',r=['proofbox','duedate','spare']),
pipeway=dict(g=0,n='물길반장',e='PIPE CREW',s='배관과 설비 공사의 셈',c=('#0c3350','#0f6ba8','#eaf3f9','#ff7f50'),m='<path d="M4 14h30v14h12v32" stroke="#0c3350" stroke-width="12" fill="none"/><path d="M4 14h12M46 48v12" stroke="#ff7f50" stroke-width="12"/>',h='몇 시간 만에<br>어는지 아십니까',q='얼 때까지 걸리는 시간, 이슬이 안 맺히는 두께, 압력이 떨어진 까닭을 셈으로 가립니다.',w='배관 사고는 밤과 연휴에 납니다. 미리 셈해 두면 막을 수 있습니다.',r=['spare','machsound','proofbox']),
machcut=dict(g=1,n='깎는집',e='MACHINE SHOP',s='정밀 가공 공장의 셈',c=('#20303a','#3d6478','#edf2f4','#e4572e'),m='<circle cx="32" cy="32" r="26" fill="#20303a"/><path d="M32 6v26L56 44" stroke="#e4572e" stroke-width="6" fill="none"/><circle cx="32" cy="32" r="7" fill="#fff"/>',h='빨리 깎으면<br>싸질까요',q='시험 두 번으로 가장 싼 절삭 속도를 찾고, 따뜻할 때 잰 치수를 20℃로 바꿔 줍니다.',w='공구값과 시간값 사이에 가장 싼 자리가 하나 있습니다. 대부분 모르고 지나갑니다.',r=['driftwatch','spare','duedate']),
weldfab=dict(g=1,n='불꽃반장',e='WELD SHOP',s='용접과 제관 공장의 셈',c=('#3f1a12','#a13d1f','#faeee9','#ffb627'),m='<path d="M6 50h52v8H6z" fill="#3f1a12"/><path d="M32 6l6 16 16-4-10 13 10 13H10l10-13L10 18l16 4z" fill="#ffb627"/>',h='금이 가기 전에<br>데우세요',q='강재 성분으로 예열 온도를 내고, 덜 휘는 순서를 그려 줍니다. 입열과 절차서도 확인합니다.',w='겨울에 두꺼운 판을 그냥 용접하면 다음 날 금이 갑니다.',r=['driftwatch','craftsman','duedate']),
moldshot=dict(g=1,n='찍는집',e='MOLDING SHOP',s='금형과 사출 공장의 셈',c=('#2c2145','#6545a4','#f2eff8','#4ecdc4'),m='<path d="M6 10h22v44H6zM36 10h22v44H36z" fill="#2c2145"/><path d="M22 24h20v16H22z" fill="#4ecdc4"/>',h='두께 0.3mm가<br>한 시간을 바꿉니다',q='살 두께와 식는 시간, 금형 개수, 건조기 켤 시각까지 사출 공장의 돈이 새는 곳을 봅니다.',w='한 바퀴의 절반은 식기를 기다리는 시간입니다.',r=['driftwatch','craftsman','supplyrisk']),
platecoat=dict(g=1,n='입히는집',e='FINISHING SHOP',s='도금과 도장 공장의 셈',c=('#123524','#1e7a4c','#eaf5ef','#f28482'),m='<path d="M6 24h52v34H6z" fill="#123524"/><path d="M20 6v34M44 6v34" stroke="#1e7a4c" stroke-width="5"/><path d="M12 34h16v16H12zM36 34h16v16H36z" fill="#f28482"/>',h='헹굼물에<br>약품이 떠내려갑니다',q='도금 시간과 약품 보충은 물론, 헹굼통 하나로 물을 얼마나 줄이는지 보여 줍니다.',w='표면처리 공장의 이익은 물과 약품에서 새어 나갑니다.',r=['driftwatch','spare','supplyrisk']),
bendpress=dict(g=1,n='접는집',e='PRESS SHOP',s='판금과 프레스 공장의 셈',c=('#3a2c10','#8a6410','#f8f3e6','#5fa8d3'),m='<path d="M6 40h22l26-26" stroke="#3a2c10" stroke-width="10" fill="none"/><path d="M28 60l-12-14h24z" fill="#5fa8d3"/>',h='접으면<br>길어집니다',q='펼친 길이와 접는 힘, 튀어 돌아오는 각을 셈해 첫 장부터 맞게 만듭니다.',w='첫 장을 버리지 않으면 그 주문의 이익이 남습니다.',r=['cutplan','duedate','driftwatch']))
js='''require('./e.js');const fs=require('fs');const o={};for(const f of %s){TL.length=0;eval(fs.readFileSync('./'+f+'.js','utf8'));o[f]=TL.map(t=>({id:t.id,n:t.n,q:t.q,how:t.how,no:t.no,form:TU.form(t,'2026-12-30'),out:TU.out(TU.run(t,TU.def(t,'2026-12-30')))}))}console.log(JSON.stringify(o))'''%json.dumps(list(H))
A=json.loads(subprocess.run(['node','-e',js],capture_output=True,text=True,cwd=d,check=True).stdout)
ids=[(k,t['id']) for k in H for t in A[k]];assert len(ids)==100 and len(set(ids))==100 and len({t['n'] for k in H for t in A[k]})==100
PRO={k:(n,s) for k,n,s in [('machsound','소리점검','기계 소리를 평소와 견주기'),('proofbox','현장증거함','추가 공사 증거를 이어 묶기'),('redline','바뀐곳','계약서에서 몰래 바뀐 곳 찾기'),('cutplan','재단표','원판을 가장 적게 쓰는 그림'),('waitline','줄셈','몇 명이 있어야 줄이 짧아질까'),('spare','예비셈','예비 부품을 몇 개 둘지'),('driftwatch','불량조짐','불량이 나오기 전에 조짐 읽기'),('duedate','납기판','이 주문을 받아도 될지'),('craftsman','솜씨이음','30년 손맛을 질문으로 남기기'),('supplyrisk','끊김셈','거래처가 끊기면 얼마를 잃을까')]}
os.makedirs(R+'/trade',exist_ok=True)
for f in('e.js','x.css'):open(R+'/trade/'+f,'w',encoding='utf8').write(rd(d+'/'+f))
def post(k,app=''):
    p=f'{R}/{k}{app}/index.html';s=rd(p).replace(f'<link rel="stylesheet" href="/trend/t.css?v={V}">',f'<link rel="stylesheet" href="/trend/t.css?v={V}"><link rel="stylesheet" href="/pro/hi.css?v=2"><link rel="stylesheet" href="/trade/x.css?v={V}">')
    if app:
        for a in('mark.svg','icon-192.png','og.png'):s=s.replace(f'/{k}{app}/{a}',f'/{k}/{a}')
        s=s.replace(f'<a class="lg" href="/{k}{app}/">',f'<a class="lg" href="/{k}/">').replace('<body style="','<body class="app" style="',1)
        w=f'{R}/{k}{app}/app.webmanifest';m=rd(w);open(w,'w',encoding='utf8').write(m.replace(f'/{k}{app}/icon-',f'/{k}/icon-'))
    open(p,'w',encoding='utf8').write(s)
def tool(t):return f'<div class="pan tool" data-tool="{t["id"]}"><div><h2>{E(t["n"])}</h2><form>{t["form"]}</form><p class="ac"><button type="button" class="b o s rs">처음 값으로</button></p></div><div class="ot"><div class="res">{t["out"]}</div><p class="ac"><button type="button" class="b cp">결과 복사하기</button><button type="button" class="b o pr">인쇄하기</button></p><p class="ms sm" role="status">적은 값은 이 기기에만 남습니다.</p></div></div>'
SC=lambda k:f'<script src="/trend/base.js?v={V}" defer></script><script src="/trade/e.js?v={V}" defer></script><script src="/{k}/t.js?v={V}" defer></script>'
li=lambda k,L:'<div class="tl2">'+''.join(f'<a href="/{k}/{t["id"]}/"><b>{E(t["n"])}</b><span>{E(t["q"])}</span></a>' for t in L)+'</div>'
ASK='<section class="fq"><div class="w"><h2>우리 회사에 맞게 바꾸고 싶으면</h2><p>쓰는 자재 규격과 회사 기준을 넣은 판이 필요하면 말씀해 주세요. 틀린 셈을 찾으셨어도 알려 주세요. 바로 고치겠습니다.</p><p class="ac"><a class="b" href="tel:027833114">전화 02-783-3114</a><a class="b o" href="mailto:news@dailypress.co.kr">메일 보내기</a><a class="b o" href="/trade/">도구 100개 모두 보기</a></p></div></section>'
for k,x in H.items():
    x['m']=M(x['m']);L=A[k];nr=''.join(f'<a href="/{q}/"><b>{PRO[q][0]}</b><span>{PRO[q][1]}</span></a>' for q in x['r'])
    same=''.join(f'<a href="/{q}/"><b>{y["n"]}</b><span>{y["s"]}</span></a>' for q,y in H.items() if q!=k and y['g']==x['g'])
    main=f'<div class="w tl">{tool(L[0])}</div><section class="tlx" id="all"><div class="w"><h2>나머지 아홉 가지</h2><p>{x["w"]}</p>{li(k,L[1:])}</div></section><section class="nrs"><div class="w"><h2>공장과 현장의 큰 문제</h2><div class="nr" style="grid-template-columns:repeat(auto-fit,minmax(230px,1fr))">{nr}</div></div></section><section class="nrs"><div class="w"><h2>옆 업종 도구</h2><div class="nr" style="grid-template-columns:repeat(auto-fit,minmax(200px,1fr))">{same}</div></div></section>{ASK}'
    page(k,x['n'],x['e'],x['s'],x['c'],x['h'],x['q'],f"{x['s']}을 돕는 무료 도구 열 가지: {', '.join(t['n'] for t in L[:6])} 등. 설치와 가입 없이 휴대폰에서 바로 씁니다.",main,SC(k),[],[('#all','도구'),('/trade/','도구 100개'),('/pro/','회사용')]);post(k)
    open(f'{R}/{k}/t.js','w',encoding='utf8').write(rd(f'{d}/{k}.js'));open(f'{R}/{k}/mark.svg','w',encoding='utf8').write(x['m'])
    for t in L:
        a='/'+t['id'];o=[y for y in L if y is not t]
        main=f'<div class="w tl">{tool(t)}</div><section class="how"><div class="w two"><div><h2>셈하는 법</h2><p>{E(t["how"])}</p></div><div><h2>조심할 점</h2><p>{E(t["no"])}</p></div></div></section><section class="tlx"><div class="w"><h2>{x["n"]}의 다른 도구</h2>{li(k,o)}</div></section>{ASK}'
        page(k+a,t['n'],x['e'],x['n'],x['c'],E(t['n']),E(t['q'])+'.',t['q']+f". {x['s']}에 쓰는 무료 도구이며 설치와 가입이 없습니다.",main,SC(k),[],[(f'/{k}/',x['n']),('/trade/','도구 100개')]);post(k,a)
c=('#1b2733','#2e5a88','#edf1f5','#ff9f1c');mk=M('<path d="M6 58V30l16 10V30l16 10V20h20v38z" fill="#1b2733"/><path d="M10 18L30 4l20 14" stroke="#ff9f1c" stroke-width="7" fill="none"/>')
sec=lambda g:''.join(f'<section class="tlx" id="{k}"><div class="w"><h2><a href="/{k}/" style="text-decoration:none">{x["n"]}</a></h2><p>{x["s"]}. {x["w"]}</p>{li(k,A[k])}</div></section>' for k,x in H.items() if x['g']==g)
gd=lambda g:''.join(f'<a href="/{k}/"><i style="background:{x["c"][2]};padding:12px">{x["m"]}</i><span style="color:inherit"><b>{x["n"]}</b><span>{x["s"]}</span></span></a>' for k,x in H.items() if x['g']==g)
main=f'<div class="w tl"><div class="pan one"><div><div class="grp"><h2>건설 현장</h2><div class="gd" data-no-art>{gd(0)}</div></div><div class="grp"><h2>제조 공장</h2><div class="gd" data-no-art>{gd(1)}</div></div></div></div></div>{sec(0)}{sec(1)}<section class="fq"><div class="w"><h2>모두 무료입니다</h2><p>설치도 가입도 없습니다. 적은 값은 쓰는 기기에만 남습니다. 결과는 현장에서 판단을 돕는 셈이며 설계와 검사를 대신하지 않습니다.</p><p class="ac"><a class="b" href="/pro/">회사용 앱 300 보기</a><a class="b o" href="tel:027833114">전화 02-783-3114</a></p></div></section>'
page('trade','현장과 공장 도구 100','TRADE TOOLS 100','건설 다섯, 제조 다섯 업종',c,'계산기 말고<br>결정을 도와 드립니다','얼마나 드는지에서 끝나지 않습니다. 해도 되는지, 언제까지인지, 어느 쪽이 싼지까지 답합니다.','철근콘크리트, 방수, 타일, 전기, 배관, 정밀 가공, 용접, 사출, 도금, 판금까지 열 업종의 현장 판단을 돕는 무료 도구 100개입니다.',main,'',[],[('/pro/','회사용'),('/500/','500홈')]);post('trade');open(R+'/trade/mark.svg','w',encoding='utf8').write(mk)
json.dump([[H[k]['n'],k,t['id'],t['n'],t['q']] for k in H for t in A[k]],open(d+'/apps.json','w'),ensure_ascii=False,indent=0)
if '--og' in sys.argv:
    from playwright.sync_api import sync_playwright
    AL=[(k,x['n'],x['h'],x['c'],x['m']) for k,x in H.items()]+[('trade','현장과 공장 도구 100','계산기 말고<br>결정을 도와 드립니다',c,mk)]
    exec('if 1:\n'+src[src.index("    with sync_playwright()"):src.index("print(len(T)")])
print(len(H),'홈',len(ids),'앱')
# 첫 문장과 묻고 답하기(글은 ops/onto/qa/홈.txt)
import subprocess as _q,sys as _y
_q.run([_y.executable,R+'/ops/onto/qa.py','--only','trade'],check=True)
