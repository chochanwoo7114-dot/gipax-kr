#!/usr/bin/env python3
"""돈 걱정 창구: 금융 소비자가 가장 많이 불편해하는 열 가지를 다룬 홈 열 곳, 도구 100개, 모음(/money100/). 2026-12-30 대표 지시.
쓰는 법: node ops/fin10/fuzz.js (틀림 0) → python3 ops/fin10/verify.py → python3 ops/fin10/build.py [--og] → git add → ops/top100/apply.py --only 주소
틀은 ops/trade10/build.py 와 e.js 를 그대로 쓰고 다른 것만 바꾼다. 기한과 기준이 바뀌면 그 도구의 T(...) 하나만 고친다. 금리 숫자를 저장하지 않고, 금융상품을 권하거나 이어 주지 않는다."""
import os,re,sys,json
D=os.path.dirname(os.path.abspath(__file__));t10=D+'/../trade10/build.py';s=open(t10,encoding='utf8').read()
def rp(a,b,n=1):
    global s
    assert s.count(a)>=1,a[:60];s=s.replace(a,b)
i=s.index('H=dict(\n');j=s.index("js='''");s=s[:i]+'H=FH\n'+s[j:]
rp("d=R+'/ops/trade10'","d=R+'/ops/fin10'")
rp("require('./e.js')","require('./e.js');require('./k.js')")
i=s.index('PRO={k:');j=s.index("os.makedirs(R+'/trade'");s=s[:i]+'PRO=FPRO\n'+s[j:]
rp("os.makedirs(R+'/trade',exist_ok=True)","os.makedirs(R+'/money100',exist_ok=True)")
rp("for f in('e.js','x.css'):open(R+'/trade/'+f,'w',encoding='utf8').write(rd(d+'/'+f))","open(R+'/money100/e.js','w',encoding='utf8').write(rd(d+'/e.js')+'\\n'+rd(d+'/k.js'));open(R+'/money100/x.css','w',encoding='utf8').write(rd(R+'/ops/trade10/x.css')+rd(d+'/y.css'))")
rp('/trade/x.css','/money100/x.css');rp('/trade/e.js','/money100/e.js')
i=s.index("ASK='<section");j=s.index('\nfor k,x in H.items():\n    x[');s=s[:i]+'ASK=FASK'+s[j:]
rp("""href="/{q}/"><b>{PRO[q][0]}</b><span>{PRO[q][1]}</span></a>' for q in x['r']""","""href="{PRO[q][2]}"><b>{PRO[q][0]}</b><span>{PRO[q][1]}</span></a>' for q in x['r']""")
rp("if q!=k and y['g']==x['g'])","if q!=k)")
rp('<h2>공장과 현장의 큰 문제</h2>','<h2>이어서 쓰면 좋은 홈</h2>');rp('<h2>옆 업종 도구</h2>','<h2>다른 돈 걱정</h2>')
rp("{ASK}'\n    page(k,","{GOODS(k)}{ASK}'\n    page(k,")
rp("{x['s']}을 돕는 무료 도구 열 가지: ","{x['s']}. 무료 도구 열 가지: ")
rp("('/trade/','도구 100개'),('/pro/','회사용')","('/money100/','돈 걱정 100'),('#goods','상품')");rp("('/trade/','도구 100개')","('/money100/','돈 걱정 100')")
rp("{x['s']}에 쓰는 무료 도구이며","{x['s']}에 쓰는 무료 도구이며")
i=s.index("c=('#1b2733'");j=s.index("json.dump([[H[k]['n']");s=s[:i]+'FALL(globals())\n'+s[j:]
rp("[('trade','현장과 공장 도구 100','계산기 말고<br>결정을 도와 드립니다',c,mk)]","[('money100',FT[0],FT[1],FT[2],M(FT[3]))]")
rp("main,SC(k),[],[('#all'","main,SC(k)+f'<script src=\"https://baroapp.kr/shared/gip-art.js?v=1\" defer></script><script src=\"/trend/art.js?v={V}\" defer></script>',[],[('#all'")
c=lambda *a:a
FH=dict(
bohumwhy=dict(g=0,n='보험금 받아내기',e='CLAIM BACK',s='보험금을 못 받았을 때',c=c('#12324a','#1c6a94','#e9f2f7','#f2a65a'),m='<path d="M32 6L8 14v18c0 14 10 22 24 27 14-5 24-13 24-27V14z" fill="#12324a"/><path d="M20 32l9 9 16-18" stroke="#f2a65a" stroke-width="6" fill="none"/>',h='보험료는 또박또박 걷어 가고<br>의사 소견서가 있어도<br>보험금은 안 주는 보험사',q='2025년 한국소비자원 보험 피해구제의 85.8%가 보험금 지급 거절이었습니다. 가장 많은 까닭은 주치의 진단을 인정하지 않은 것이었습니다.',w='줘야 하는 날을 세고, 거절한 까닭을 글로 받고, 다시 심사를 부탁하는 데까지 차례로 돕습니다.',r=['claimask','eldermoney','lawdesk'],p=['PAY','LAW','DOC']),
phish60=dict(g=0,n='첫한시간',e='FIRST HOUR',s='사기를 당했을 때',c=c('#4a1016','#b3202e','#fbedee','#ffd166'),m='<circle cx="32" cy="34" r="24" fill="#4a1016"/><path d="M32 18v17l11 7" stroke="#ffd166" stroke-width="6" fill="none"/><path d="M24 4h16" stroke="#4a1016" stroke-width="6"/>',h='먼저 112입니다.<br>그다음을 돕습니다',q='전화로 읽을 말, 서류 낼 날, 갑자기 묶인 내 통장까지. 당황했을 때 차례대로 보세요.',w='2026년 상반기 은행 민원 가운데 보이스피싱이 3,102건으로 한 해 전보다 77.8% 늘었습니다. 피해 신고와 지급정지 해제 부탁이 많았습니다.',r=['tongjang','eldermoney','digital']),
tongjang=dict(g=0,n='막힌통장',e='ACCOUNT KEY',s='통장이 막히고 꼬였을 때',c=c('#0f3d3a','#14756d','#e8f4f2','#f4b942'),m='<path d="M8 28h48v30H8z" fill="#0f3d3a"/><path d="M18 28v-8a14 14 0 0 1 28 0v8" stroke="#0f3d3a" stroke-width="6" fill="none"/><circle cx="32" cy="42" r="6" fill="#f4b942"/>',h='내 돈인데<br>왜 못 보내죠',q='하루 한도를 풀 서류, 잘못 보낸 돈을 되찾는 창구, 주거래 통장을 바꾸는 날짜표가 있습니다.',w='한도제한계좌와 착오송금은 예금 민원이 한 해 만에 59.3% 늘어난 까닭으로 꼽힙니다.',r=['phish60','hidmoney','autopay']),
creditup=dict(g=0,n='점수길',e='CREDIT ROUTE',s='대출이 막히고 점수가 낮을 때',c=c('#23264f','#4650a8','#eeeffa','#5ec4a1'),m='<path d="M6 52a26 26 0 0 1 52 0" stroke="#23264f" stroke-width="9" fill="none"/><path d="M32 52l14-20" stroke="#5ec4a1" stroke-width="7"/><circle cx="32" cy="52" r="6" fill="#23264f"/>',h='왜 안 되는지<br>먼저 물어보세요',q='거절한 까닭 묻기, 며칠까지 갚으면 기록이 안 남는지, 금리 낮춰 달라는 글까지 있습니다.',w='점수를 올려 준다며 돈을 달라는 곳은 불법입니다. 여기 있는 일은 모두 혼자 무료로 할 수 있습니다.',r=['refi','debtstop','rate']),
debtstop=dict(g=0,n='빚숨통',e='DEBT RELIEF',s='갚기 어렵고 독촉이 올 때',c=c('#2d3a22','#587a35','#f0f5ea','#f28f3b'),m='<path d="M8 32h34" stroke="#2d3a22" stroke-width="9"/><path d="M34 14l20 18-20 18" fill="#f28f3b"/><path d="M8 14v36" stroke="#2d3a22" stroke-width="9"/>',h='밀리기 전에도<br>길이 있습니다',q='며칠 밀렸는지에 맞는 창구를 찾고, 독촉 횟수를 세고, 채무조정을 부탁하는 글을 씁니다.',w='7일에 7번까지만 독촉할 수 있고, 채무조정을 부탁하면 10영업일 안에 답해야 합니다. 모르면 못 씁니다.',r=['debt','creditup','bojo']),
hidmoney=dict(g=0,n='숨은돈',e='LOST MONEY',s='잊고 있던 내 돈 찾기',c=c('#3b2a10','#8f6418','#faf4e6','#3aa17e'),m='<path d="M10 24h44v32H10z" fill="#3b2a10"/><path d="M6 14h52v12H6z" fill="#8f6418"/><circle cx="32" cy="40" r="9" fill="#3aa17e"/>',h='찾아 달라고<br>기다리는 돈',q='살아온 일을 고르면 돈이 있을 만한 곳부터 알려 줍니다. 돌아가신 분의 돈 찾는 날짜표도 있습니다.',w='찾아가지 않은 금융자산은 모두 15조 원이 넘습니다. 조회와 환급은 모두 무료입니다.',r=['ending','taxback','tongjang']),
cardfight=dict(g=0,n='카드편',e='CARD SIDE',s='카드 때문에 억울할 때',c=c('#3a1638','#8a2f7f','#f9eef7','#f7c548'),m='<path d="M4 16h56v36H4z" fill="#3a1638"/><path d="M4 24h56v8H4z" fill="#f7c548"/><path d="M12 42h18" stroke="#fff" stroke-width="5"/>',h='헬스장이 닫았다면<br>그만 내도 됩니다',q='남은 할부금을 거절하는 글, 연회비 돌려받는 셈, 모르는 결제를 가리는 차례가 있습니다.',w='할부 항변권은 20만 원 이상을 세 달 넘게 나눠 냈을 때만 쓸 수 있습니다. 결제하기 전에 알아야 합니다.',r=['autopay','lawdesk','phish60']),
investlog=dict(g=0,n='투자기록관',e='TRADE RECORD',s='투자 비용과 다툼의 기록',c=c('#14263d','#2f5f9e','#ecf2f9','#ff7f6b'),m='<path d="M8 6h36l12 12v40H8z" fill="#14263d"/><path d="M16 44l10-12 9 7 13-17" stroke="#ff7f6b" stroke-width="6" fill="none"/>',h='먹통이 된 시각을<br>적어 두셨나요',q='전산장애 때 남길 기록, 한 해에 새는 비용, 남의 수익률 고쳐 읽기. 종목은 권하지 않습니다.',w='2026년 상반기 증권사 민원은 한 해 만에 두 배가 됐습니다. 보상은 기록이 있는 사람이 받습니다.',r=['rate','phish60','jikseol']),
eldermoney=dict(g=0,n='부모님돈',e='PARENTS MONEY',s='부모님 돈을 지키고 의논하기',c=c('#4b2a1a','#a8572c','#fbf1ea','#6aa9a5'),m='<circle cx="22" cy="18" r="10" fill="#4b2a1a"/><circle cx="44" cy="22" r="8" fill="#6aa9a5"/><path d="M6 56c0-14 7-22 16-22s16 8 16 22z" fill="#4b2a1a"/><path d="M40 56c0-10 2-18 6-20 8 0 12 8 12 20z" fill="#6aa9a5"/>',h='묻기 어려운 말을<br>대신 골라 드립니다',q='돈 이야기 꺼내는 말, 사기를 막는 은행 설정, 형제끼리 나눠 내는 셈이 있습니다.',w='통장 금액을 묻기 전에 어디에 있는지부터 아는 것이 먼저입니다.',r=['phish60','ansim','hidmoney']),
autopay=dict(g=0,n='새는돈',e='LEAK STOP',s='구독과 자동이체 정리',c=c('#0e3a52','#13709b','#e9f4f9','#ef6f6c'),m='<path d="M32 4C20 20 12 30 12 42a20 20 0 0 0 40 0C52 30 44 20 32 4z" fill="#0e3a52"/><path d="M22 44a10 10 0 0 0 10 10" stroke="#ef6f6c" stroke-width="6" fill="none"/>',h='한 번에<br>오만 오천 원짜리 헬스장',q='쓴 번수로 나눠 진짜 값을 보고 끊을 것을 고릅니다. 끊어 달라는 글도 만들어 드립니다.',w='끊는 단추를 못 찾는 것은 손님 탓이 아닙니다. 글로 남기면 됩니다.',r=['cardfight','tongjang','fixcost']))
FPRO={k:(a,b,u) for k,a,b,u in [('claimask','보험금 다시 묻기','거절 이유별로 보낼 글','/claimask/'),('eldermoney','부모님돈','부모님 돈 지키고 의논하기','/eldermoney/'),('lawdesk','헬로법','내용증명과 법률 서식','/hellawyer/'),('tongjang','막힌통장','한도와 착오송금','/tongjang/'),('digital','시니어 배움터','또래에게 배우는 스마트폰','/baeum/'),('phish60','첫한시간','사기를 당했을 때','/phish60/'),('hidmoney','숨은돈','잊고 있던 내 돈','/hidmoney/'),('autopay','새는돈','구독과 자동이체 정리','/autopay/'),('refi','금리 갈아타기','옮기면 얼마 아끼나','/refi/'),('debtstop','빚숨통','채무조정과 독촉','/debtstop/'),('rate','이자체크','예금과 대출 금리 보기','/rate/'),('debt','빚 길잡이','채무조정 제도 고르기','https://bojo24.co.kr/debt/'),('creditup','점수길','대출 거절과 신용점수','/creditup/'),('bojo','보조24','받을 수 있는 지원금','https://bojo24.co.kr/'),('ending','마무리 준비 창구','사망 뒤 할 일','/ending/'),('taxback','세무도움','빠뜨린 세금 챙기기','/tax/'),('jikseol','핀게임','돈 공부를 게임으로','https://fingame.kr/'),('ansim','부모님 안심','멀리 사는 부모님 안부','/ansim/'),('cardfight','카드편','카드 때문에 억울할 때','/cardfight/'),('fixcost','고정비 점검','달마다 나가는 돈 줄이기','/subcut/')]}
FASK='<section class="fq"><div class="w"><h2>막히면 물어보세요</h2><p>이 도구는 무료이고 가입이 없습니다. 지팍스는 금융회사가 아니며 금융상품을 팔거나 이어 주지 않고, 받은 돈에서 몫을 떼지도 않습니다. 기한과 기준은 2026년 12월 30일에 확인했습니다. 틀린 것을 찾으시면 알려 주세요.</p><p class="ac"><a class="b" href="tel:027833114">전화 02-783-3114</a><a class="b o" href="mailto:news@dailypress.co.kr">메일 보내기</a><a class="b o" href="/money100/">도구 100개 모두 보기</a></p><p class="sm">급할 때: 경찰 112, 금융감독원 1332, 신용회복위원회 1600-5500, 법률구조공단 132</p></div></section>'
PJ={p[0]:p for p in json.load(open(D+'/../../200/find.json',encoding='utf8'))['p']}
GD=json.load(open(D+'/goods.json',encoding='utf8'))
def GOODS(k):
    from html import escape as e
    L=sorted((PJ[c] for c in GD[k]),key=lambda p:p[3]);return '<section class="tlx" id="goods"><div class="w"><h2>더 깊이 챙길 때 쓰는 상품</h2><p>위의 도구 열 가지는 무료입니다. 아래는 지팍스에서 파는 자료와 서비스이며 부가세를 더한 값입니다.</p><div class="gds" data-no-art>'+''.join(f'<a href="{e(p[5])}"><i data-pimg="{e(p[0])}"></i><span><b>{e(p[1])}</b><span>{e(p[2])}</span><strong>{p[3]:,}원</strong></span></a>' for p in L)+'</div></div></section>'
FT=('돈 걱정 창구 100','억울한 돈,<br>막힌 돈, 새는 돈',c('#1a2a3a','#2a6f7f','#ecf3f5','#f4a259'),'<path d="M6 26L32 8l26 18v6H6z" fill="#1a2a3a"/><path d="M12 34h8v18h-8zM28 34h8v18h-8zM44 34h8v18h-8z" fill="#f4a259"/><path d="M6 54h52v6H6z" fill="#1a2a3a"/>')
def FALL(g):
    H,A,E,li,page,post,R,M=(g[k] for k in('H','A','E','li','page','post','R','M'));mk=M(FT[3])
    gd=''.join(f'<a href="/{k}/"><i style="background:{x["c"][2]};padding:12px">{x["m"]}</i><span style="color:inherit"><b>{x["n"]}</b><span>{x["s"]}</span></span></a>' for k,x in H.items())
    sec=''.join(f'<section class="tlx" id="{k}"><div class="w"><h2><a href="/{k}/" style="text-decoration:none">{x["n"]}</a></h2><p>{x["w"]}</p>{li(k,A[k])}</div></section>' for k,x in H.items())
    main=f'<div class="w tl"><div class="pan one"><div><div class="grp"><h2>무슨 일이 있으셨나요</h2><div class="gd" data-no-art>{gd}</div></div></div></div></div>{sec}{FASK}'
    page('money100',FT[0],'MONEY TROUBLE 100','금융 소비자를 돕는 열 창구',FT[2],FT[1],'보험금 거절, 사기, 막힌 통장, 빚 독촉까지. 금융 민원에 가장 많이 나온 일부터 풀었습니다.','보험금, 보이스피싱, 한도제한계좌, 신용점수, 채무조정, 휴면예금, 할부 항변권, 전산장애, 부모님 돈, 구독 정리까지 금융 소비자를 돕는 무료 도구 100개입니다.',main,'',[],[('/500/','500홈')]);post('money100');open(R+'/money100/mark.svg','w',encoding='utf8').write(mk)
e10=open(D+'/../trade10/e.js',encoding='utf8').read()
for a,b in [("현장과 공장 도구 100개가 함께 쓰는 틀","돈 걱정 도구 100개가 함께 쓰는 틀(ops/trade10/e.js 에서 만듦)"),("'gip-trade-'","'gip-money-'"),("Math.abs(x)>1e9","Math.abs(x)>1e11"),
 ("return '<label>'+l+'<input data-k=\"'+k+'\" value","if(t=='l')return '<label class=\"wide\">'+l+'<input type=\"text\" maxlength=\"80\" data-k=\"'+k+'\" value=\"'+H(v)+'\"></label>';return '<label>'+l+'<input data-k=\"'+k+'\" value"),
 ("+(r.r&&r.r.length?","+(r.x?'<pre class=\"ltr\" tabindex=\"0\">'+H(r.x)+'</pre>':'')+(r.r&&r.r.length?"),
 ("CP(t.n+'\\n'+last.h","CP(last.x?last.x:t.n+'\\n'+last.h")]:
    assert e10.count(a)==1,a;e10=e10.replace(a,b)
open(D+'/e.js','w',encoding='utf8').write(e10)
exec(compile(s,t10,'exec'),dict(globals(),__file__=t10))
# 모음 화면 로고 옆: 보험 도구 열 가지를 한 줄씩 돌려 보여 준다(2026-12-30 대표 지시). 올려놓거나 멈춤을 누르면 선다
def roll(page,L,name,url,label):
    f=R+page;z=open(f,encoding='utf8').read();assert len(L)==10
    li=''.join(f'<li{" hidden" if i else ""}><a href="{u}">{html.escape(t)}</a></li>' for i,(u,t) in enumerate(L))
    js="(function(){var r=document.getElementById('roll'),l=r.querySelectorAll('li'),b=r.querySelector('button'),i=0,s=matchMedia('(prefers-reduced-motion:reduce)').matches,h=0;function lb(){b.textContent=s?'재생':'멈춤';b.setAttribute('aria-pressed',s)}lb();b.onclick=function(){s=!s;lb()};r.onmouseenter=function(){h=1};r.onmouseleave=function(){h=0};r.addEventListener('focusin',function(e){if(e.target!==b)h=1});r.addEventListener('focusout',function(){h=0});setInterval(function(){if(s||h||document.hidden)return;l[i].hidden=true;i=(i+1)%l.length;l[i].hidden=false},2800)})()"
    k=z.index('</a><nav',z.index('<header'))+4
    z=z[:k]+f'<div class="roll" id="roll" role="group" aria-label="{label}"><a class="rt" href="{url}">{name}</a><ul>{li}</ul><button type="button">멈춤</button></div>'+z[k:]
    z=z.replace('</body>',f'<script>{js}</script></body>',1);open(f,'w',encoding='utf8').write(z)
import html,json,os;R=os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
roll('/money100/index.html',[(f'/{a[1]}/{a[2]}/',a[3]) for a in json.load(open(R+'/ops/fin10/apps.json',encoding='utf8')) if a[1]=='bohumwhy'],'보험','/bohumwhy/','보험 도구 열 가지')

# 보험금 받아내기: 안 줄 때 대응 열 가지(fight.txt)와 건강보험 열두 가지(nhis.txt). 2026-12-30 대표 지시. 암보험이 필요 없다거나 나라가 병원비를 다 낸다고 쓰지 않는다
def fight():
    E=html.escape;D=R+'/ops/fin10/';rd=lambda n,k:[l.rstrip('\n').split('|') for l in open(D+n,encoding='utf8') if l.strip() and l[0]!='#'];F=rd('fight.txt',5);N=rd('nhis.txt',4);assert len(F)==10 and all(len(x)==5 for x in F) and len(N)==12 and all(len(x)==4 for x in N)
    f1=''.join(f'<li id="f{n}"><h3>{E(t)}</h3><p>{E(p)}</p><p class="fk">{E(k)}</p>'+(f'<a href="{E(u)}">{E(b)}</a>' if b else '')+'</li>' for n,(t,p,k,b,u) in enumerate(F,1))
    f2=''.join(f'<li><h3>{E(t)}</h3><strong>{E(b)}</strong><p>{E(p)}</p><p class="fk">{E(k)}</p></li>' for t,b,p,k in N)
    sec=f'''<section class="tlx" id="fight"><div class="w"><h2>보험금 안 준다고 하면, 이렇게 맞서세요</h2><p>거절 통보가 끝이 아닙니다. 위에서부터 차례로 하시면 됩니다. 금융감독원과 한국소비자원 신청은 무료입니다.</p><ol class="fgt">{f1}</ol><div class="fnt"><h3>끝까지 가되, 이 두 가지는 놓치지 마세요</h3><p><b>3년.</b> 보험금은 보통 3년이 지나면 받을 권리가 사라집니다. 보험사와 말을 주고받는 동안에도 날짜는 흐릅니다. <a href="/bohumwhy/threeyr/">내 청구 끝나는 날 세기</a></p><p><b>합의서의 한 줄.</b> 일부만 주겠다는 합의서에 "앞으로 더 청구하지 않는다"는 말이 있으면 나머지를 받기 어려워집니다. 서명하기 전에 상담을 받으세요.</p></div></div></section><section class="tlx" id="nhis"><div class="w"><h2>암보험을 더 들기 전에, 건강보험부터 챙기세요</h2><p>이미 내고 있는 건강보험에서 받을 수 있는 열두 가지입니다. 모르고 지나가면 받지 못하는 것이 많습니다.</p><ul class="nhs">{f2}</ul><div class="fnt"><h3>그래도 빠지는 돈이 있습니다</h3><p>2024년 암 환자의 전체 병원비 가운데 건강보험이 낸 몫은 75.0%였습니다. 비급여 치료비, 간병비, 쉬는 동안의 생활비는 따로 준비해야 합니다. 암보험이 필요한지는 이 빈자리가 얼마인지 보고 정하세요. 지금 든 보험을 먼저 해지하지는 마세요.</p><p>내가 받을 수 있는지는 국민건강보험공단 1577-1000에서 알려 줍니다.</p></div><p class="sm">2026년 12월 30일 확인. 보건복지부, 국민건강보험공단, 금융감독원, 한국소비자원 안내와 보험사 약관 안내를 바탕으로 썼습니다. 개인 사정에 따라 다를 수 있습니다.</p></div></section>'''
    f=R+'/bohumwhy/index.html';z=open(f,encoding='utf8').read();a='<section class="tlx" id="all">';assert z.count(a)==1;z=z.replace(a,sec+a)
    a='<nav aria-label="주요 메뉴">';assert z.count(a)==1;z=z.replace(a,a+'<a href="#fight">안 줄 때</a><a href="#tip">제보하기</a><a href="#nhis">건강보험</a>')
    # 제보하기: tip.html(화면)과 tip.js(글 만들기). 적은 내용은 저장하지도 보내지도 않고 손님 메일로만 나간다
    a='<section class="tlx" id="nhis">';assert z.count(a)==1;z=z.replace(a,open(D+'tip.html',encoding='utf8').read().strip()+a);z=z.replace('</body>','<script>'+open(D+'tip.js',encoding='utf8').read()+'</script></body>',1);open(f,'w',encoding='utf8').write(z)
import urllib.parse,hashlib,glob;fight()
# 로고 옆에 대응 열 가지를 돌려 보여 주고, 200개 홈 십자 연동표가 든 안내 데스크를 넣는다(2026-12-30 대표 지시)
roll('/bohumwhy/index.html',[(f'#f{n}',f'{n}. '+l.split('|')[0]) for n,l in enumerate((l for l in open(R+'/ops/fin10/fight.txt',encoding='utf8') if l.strip() and l[0]!='#'),1)],'대응','#fight','안 줄 때 대응 열 가지')
DK='<script src="https://baroapp.kr/shared/gip-desk200.js?v=1" defer></script>';f=R+'/bohumwhy/index.html';z=open(f,encoding='utf8').read();z=z if DK in z else z.replace('</body>',DK+'</body>',1);open(f,'w',encoding='utf8').write(z)
v=hashlib.md5(open(R+'/money100/x.css','rb').read()).hexdigest()[:6]
for k in list(FH)+['money100']:
    for f in glob.glob(R+f'/{k}/**/index.html',recursive=True):
        z=open(f,encoding='utf8').read();z=z.replace('/money100/x.css?v=1"',f'/money100/x.css?v={v}"');open(f,'w',encoding='utf8').write(z)
