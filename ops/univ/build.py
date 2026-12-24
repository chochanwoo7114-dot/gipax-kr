"""대학 앱 300 + 대학 화면. python3 ops/univ/build.py"""
import os,re,json,html,subprocess
from content import *
E=html.escape;H=os.path.dirname(os.path.abspath(__file__));R=os.path.abspath(H+'/../..')+'/';O=R+'univ/';CT=R+'ops/city/';V='?v=1';CV='?v=3';SITE='https://www.gipax.kr';F=lambda n:f'{n:,}'
JS="global.window={};const fs=require('fs');const [c,h,f]=process.argv.slice(1);new Function(fs.readFileSync(c+'lib.js','utf8')+fs.readFileSync(h+'/head.js','utf8')+fs.readFileSync(h+'/'+f+'.js','utf8')+';window.DB=DB')();console.log(JSON.stringify(Object.keys(window.DB).map(k=>{const a=window.DB[k];return{id:k,g:a.g,n:a.n,h:a.h,no:a.o.no||[],ct:a.o.ct||[]}})))"
G=dict(a=('대학 행정 앱','행정',"대학에서 일하는 교직원",'학교 규정과 시스템 숫자가 먼저입니다.'),f=('학생 무료 앱','무료','대학생','내 숫자로 바꾸면 결과가 바로 바뀝니다.'),p=('학생 심화 앱','심화','취업, 연구, 창업을 준비하는 대학생','내 숫자로 바꾸면 결과가 바로 바뀝니다.'))
A={};SRC={}
for k in 'afp':
    A[k]=json.loads(subprocess.check_output(['node','-e',JS,CT,H,k]));assert len(A[k])==100
    for n,a in enumerate(A[k]): a['k']=k;a['c']=n//10
    for x in re.split(r"^(?=(?:A|CK|SC|WR)\(')|^/\* =+.*$",open(f'{H}/{k}.js').read(),flags=re.M):
        m=re.match(r"(?:A|CK|SC|WR)\('([^']+)'",x or '')
        if m: SRC[m[1]]=x.strip()
ALL={a['id']:a for k in 'afp' for a in A[k]};assert len(ALL)==300 and set(SRC)==set(ALL)
UL=json.load(open(H+'/list.json'));T=[u for u in UL if u['t'] not in('폴리텍','사이버')];assert len(T)==325
FULL=dict(서울='서울특별시',부산='부산광역시',대구='대구광역시',인천='인천광역시',광주='광주광역시',대전='대전광역시',울산='울산광역시',세종='세종특별자치시',경기='경기도',강원='강원특별자치도',충북='충청북도',충남='충청남도',전북='전북특별자치도',전남='전라남도',경북='경상북도',경남='경상남도',제주='제주특별자치도')
SD=list(FULL);T.sort(key=lambda u:(SD.index(u['s']),u['n']))
for i,u in enumerate(T): u['i']=i+1
json.dump(T,open(H+'/target.json','w'),ensure_ascii=False)
LIB=open(CT+'lib.js').read()+open(H+'/head.js').read();U=[]
def put(p,t): os.makedirs(os.path.dirname(O+p),exist_ok=True);open(O+p,'w').write(t)
FONT='<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin><link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=IBM+Plex+Sans+KR:wght@400;500;600;700&display=swap">'
def head(t,d,u,icon='/univ/icon.svg',x=''): return f'<!DOCTYPE html><html lang="ko"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>{E(t)}</title><meta name="description" content="{E(d)}"><link rel="canonical" href="{SITE}{u}"><meta property="og:title" content="{E(t)}"><meta property="og:description" content="{E(d)}"><meta property="og:url" content="{SITE}{u}"><meta property="og:image" content="{SITE}/univ/og.png"><meta name="twitter:card" content="summary_large_image"><meta name="theme-color" content="#6d1b34"><link rel="icon" href="{icon}" type="image/svg+xml">{FONT}<link rel="stylesheet" href="/city/style.css{CV}"><link rel="stylesheet" href="/univ/style.css{V}">{x}</head>'
NAV='<header class="np"><div class="w"><a class="br" href="/univ/"><img src="/univ/icon.svg" alt="">대학 앱</a><nav><a href="/univ/f/">학생 무료 100</a><a href="/univ/p/">학생 심화 100</a><a href="/univ/a/">대학 행정 100</a><a href="/univ/ai/">AI 시대 대학</a><a href="/univ/price/">대학 상품</a><a href="/univ/u/">대학 찾기</a></nav></div></header>'
FOOT='<footer class="np"><div class="w"><p>국회일보사와 지팍스(GIPAX)가 만든 민간 앱입니다. 어느 대학의 공식 누리집도 아닙니다. 성적, 등록, 휴학 신청은 각 대학에서 하셔야 합니다.</p><p>적은 내용은 이 기기에만 남고 밖으로 보내지 않습니다. 안내는 참고용입니다. 2026년 12월 25일 확인.</p><p>판매 지팍스(GIPAX), 대표 조광진, 사업자등록번호 882-01-04477. 운영 국회일보사, 사업자등록번호 868-15-02223. <a href="tel:027833114">02-783-3114</a> <a href="mailto:news@dailypress.co.kr">news@dailypress.co.kr</a> <a href="/#privacy">개인정보처리방침</a> <a href="/#terms">이용약관</a> <a href="/homes/">GIP 슈퍼 홈</a></p></div></footer>'
KC=['#f4c84b','#9ad0b1','#f2a08c','#a3c9ea','#d9c08f','#c5b5e3','#b9d36f','#f0b5cb','#8fcfd0','#d3d6db']
def mark(g,k): return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><rect width="512" height="512" fill="#fff"/><path d="M0 120h512M0 392h512M96 0v512M416 0v512" stroke="#c3c6bd" stroke-width="8"/><rect x="100" y="64" width="312" height="384" rx="20" fill="{KC[k]}"/><text x="256" y="330" text-anchor="middle" font-family="Noto Sans CJK KR,sans-serif" font-weight="700" font-size="210" fill="#22252d">{E(g)}</text></svg>'
li=lambda a:f'<li><a class="k{a["c"]}" href="/univ/{a["id"]}/"><i aria-hidden="true">{E(a["g"])}</i><span><b>{E(a["n"])}</b>{E(a["h"])}</span></a></li>'
APPJS=open(CT+'app.js').read()
for x,y in [("'gip-city'","'gip-univ'"),("'/city/'+n+'/'","'/univ/u/'+n+'/'"),("h.href=c?","h.href=c?"),(":'/city/'",":'/univ/u/'"),('243곳에서 고르기','대학 325곳에서 고르기'),('우리 동네 고르기','아직 고르지 않았습니다'),("foot:'gipax.kr/city'","foot:'gipax.kr/univ'"),("city(this.value);set('gip-univ',this.value);run()","city(this.value);set('gip-univ',this.value);if('u' in v&&CT.n)v.u=CT.n;form();run()"),("form();run();rl();","if('u' in v&&CT.n&&v.u=='우리 대학')v.u=CT.n;form();run();rl();")]:
    assert x in APPJS,x;APPJS=APPJS.replace(x,y)
put('app.js',APPJS);put('c.js','var CITIES='+json.dumps({u['i']:[FULL[u['s']],u['n'],u['n']+' 총장'] for u in T},ensure_ascii=False,separators=(',',':'))+';')
put('style.css',open(H+'/style.css').read());put('icon.svg',mark('학',0))
put('find.js','(function(){var Q=document.getElementById("fq"),O=document.getElementById("fo"),L='+json.dumps([[a['id'],a['n'],a['h'],G[a['k']][1]] for a in ALL.values()],ensure_ascii=False,separators=(',',':'))+';function z(s){return s.toLowerCase().replace(/[^가-힣a-z0-9]/g,"")}Q.addEventListener("input",function(){O.textContent="";var q=Q.value.trim();if(q.length<1)return;var w=q.split(/\\s+/).map(z).filter(Boolean),r=L.map(function(a){var n=z(a[1]),h=z(a[2]),s=0;w.forEach(function(x){if(n.indexOf(x)>=0)s+=3;else if(h.indexOf(x)>=0)s+=1;else if(x.length>2&&(n+h).indexOf(x.slice(0,2))>=0)s+=.5});return[s,a]}).filter(function(x){return x[0]>0}).sort(function(a,b){return b[0]-a[0]}).slice(0,12);if(!r.length){var e=document.createElement("li");e.textContent="맞는 앱이 없습니다. 짧은 낱말로 다시 찾아보세요. 예: 장학금, 면접, 휴학";O.append(e)}r.forEach(function(x){var l=document.createElement("li"),a=document.createElement("a"),b=document.createElement("b"),s=document.createElement("span");a.href="/univ/"+x[1][0]+"/";b.textContent=x[1][1];s.textContent=x[1][2]+" ("+x[1][3]+")";a.append(b,s);l.append(a);O.append(l)})})})();')
# 결제가 켜진 뒤에만 잠기는 심화 앱
put('pass.js','(function(){var X=window.GPXHOME,n=+document.body.dataset.p;if(!X||!n)return;var b=document.getElementById("pb"),f=X.find("u",n),id="UNIV-P"+X.p3(n);if(b)b.innerHTML=X.box(id,f,location.pathname);if(X.on&&!(f&&f.until)){document.querySelector(".mp").inert=true;document.querySelector(".mp").style.opacity=.35;var d=document.getElementById("doc");if(d)d.closest("section").hidden=true}})();')
for a in ALL.values():
    i,k,c=a['id'],a['k'],a['c'];u=f'/univ/{i}/';U.append(u);g=G[k];no=A[k].index(a)+1
    put(f'{i}/icon.svg',mark(a['g'],c));put(f'{i}/a.js',LIB+SRC[i])
    put(f'{i}/app.webmanifest',json.dumps(dict(name=a['n'],short_name=a['n'][:12],start_url=u,scope=u,display='standalone',background_color='#ffffff',theme_color='#6d1b34',lang='ko',icons=[dict(src='icon.svg',sizes='any',type='image/svg+xml',purpose='any')]),ensure_ascii=False))
    ld=json.dumps({"@context":"https://schema.org","@type":"WebApplication","name":a['n'],"url":SITE+u,"description":a['h'],"inLanguage":"ko","applicationCategory":"EducationalApplication","operatingSystem":"Web"},ensure_ascii=False)
    ct=''.join(f'<li><span>{E(q[0])}</span><a href="{E(q[2])}" target="_blank" rel="noopener">{E(q[1])}</a></li>' for q in a['ct']) or '<li><span>우리 대학 정보</span><a href="https://www.academyinfo.go.kr" target="_blank" rel="noopener">대학알리미</a></li>'
    nt=''.join(f'<li>{E(q)}</li>' for q in a['no']+['처음 값은 예시입니다. '+g[3]])
    buy=f'<section class="np"><div class="w"><h2>이용권</h2><div id="pb"></div><p>하나 1,900원(1년), 한 갈래 10개 4,900원(1년), 심화 앱 100개 모두 9,900원(6개월)입니다. 부가세가 들어 있습니다. 대학이 전교생 묶음을 쓰면 학생은 내지 않습니다.</p></div></section>' if k=='p' else ''
    put(f'{i}/index.html',head(f'{a["n"]} | 대학 앱',a['h'],u,'icon.svg',f'<link rel="manifest" href="app.webmanifest"><script type="application/ld+json">{ld}</script>')+f'''<body class="uv ap1 k{c}" data-id="{i}"{f' data-p="{no}"' if k=='p' else ''}>{NAV}
<main><div class="w"><div class="sign"><h1>{E(a['h'])}</h1><p>{E(a['n'])}. {g[2]}{'을' if (ord(g[2][-1])-0xac00)%28 else '를'} 위한 앱입니다.</p></div>
<div class="mp"><div><form id="fm" autocomplete="off"></form><div class="bs np"><button type="button" class="ln" id="cl">비우고 쓰기</button><button type="button" class="ln" id="rs">예시로 되돌리기</button></div></div><div><div id="res" aria-live="polite"><p id="oh"></p><p id="os"></p><dl id="or"></dl></div><div class="bs np"><button type="button" class="ln" id="bg" aria-pressed="false">큰 글씨</button><button type="button" class="ln" id="rd" hidden>소리로 듣기</button><button type="button" class="ln" id="in" hidden>앱으로 설치</button></div><div id="tw"><h2>날짜</h2><ul id="tl"></ul><div class="bs"><button type="button" class="ln" id="ic">달력에 넣기</button></div></div></div></div></div>
<section class="tint" style="margin-top:40px"><div class="w tw2"><div><h2>저장하거나 보낼 글</h2><pre id="doc" tabindex="0"></pre><div class="bs np"><button type="button" class="bt" id="cp">복사</button><button type="button" class="ln" id="wd">워드로 받기</button><button type="button" class="ln" id="pr">인쇄·PDF</button><button type="button" class="ln" id="sh" hidden>보내기</button></div><p id="msg" role="status"></p></div><div class="np"><h2>우리 대학</h2><p><strong id="cn"></strong></p><label for="cs">대학 고르기</label><select id="cs"><option value="">고르지 않음</option></select><p style="margin-top:12px"><a id="ch" href="/univ/u/"></a></p><h2 style="margin-top:28px">찾아볼 곳</h2><ul class="ct">{ct}</ul></div></div></section>
{buy}<section class="np"><div class="w tw2"><div><h2>기록장</h2><form id="rf"><div><label for="r1">남길 말</label><input id="r1" maxlength="160"></div><button class="bt" type="submit">적기</button></form><ul id="rl"></ul><p id="rn">날짜와 함께 한 줄씩 적어 두세요.</p></div><div><h2>알아 두세요</h2><ul>{nt}</ul></div></div></section>
<section class="tint np"><div class="w"><h2>{CAT[k][c]} 앱 더 보기</h2><ul class="chips">{''.join(f'<li><a href="/univ/{x["id"]}/">{E(x["n"])}</a></li>' for x in A[k][c*10:c*10+10] if x is not a)}<li><a href="/univ/{k}/">{g[0]} 100개 모두</a></li></ul></div></section></main>{FOOT}
<script src="/univ/c.js{V}"></script><script src="/city/docx.js{CV}"></script><script src="a.js{V}"></script><script src="/univ/app.js{V}"></script>{'<script src="/pay/gpx-home.js?v=1225a"></script><script src="/univ/pass.js'+V+'"></script>' if k=='p' else ''}<script src="https://baroapp.kr/shared/gip-bug.js?v=6" data-gip-bug="lite" data-gip-set="guard frame" defer></script></body></html>''')
TT={'a':['학사와 모집','돈과 돌봄'],'f':['공부와 살림','몸, 마음, 일']}
row=[('f','학생 <br>무료','1, 2교시'),('p','학생 <br>심화','3, 4교시'),('a','대학 <br>행정','5, 6교시')]
tt='<div class="tt"><b></b>'+''.join(f'<b>{d}</b>' for d in '월화수목금')
for k,l,_ in row:
    for h in range(2):
        tt+=f'<span>{l}</span>'+''.join(f'<a class="k{c}" href="/univ/{k}/#c{c}"><i>{CAT[k][c]}<small>앱 10개</small></i></a>' for c in range(h*5,h*5+5))
tt+='</div>'
EX=['uf-gpa','uf-wage','uf-kosaf','uf-room-sign','up-essay-check','up-t-test','ua-refund','ua-ai-policy']
U.append('/univ/')
put('index.html',head('대학 앱 300 | 학생 200, 대학 행정 100','평점 계산, 장학금 날짜, 첫 방 계약, 면접 준비, 등록금 반환 계산까지 대학에서 쓰는 앱 300개입니다.','/univ/')+f'''<body class="uv">{NAV}<main><div class="w"><div class="sign"><h1>한 주 시간표처럼 펼쳐 쓰는<br>대학 앱 300개</h1><p>학생 무료 100개, 학생 심화 100개, 대학 행정 100개. 설치하지 않고 바로 열립니다.</p></div>
<div class="find"><div><label for="fq">무엇을 하려고 하세요?</label><input id="fq" type="search" placeholder="예: 장학금, 면접, 휴학, 등록금 반환" autocomplete="off"></div></div><ul id="fo" aria-live="polite"></ul>{tt}</div>
<section><div class="w"><h2>많이 필요한 앱부터</h2><ul class="ap">{''.join(li(ALL[i]) for i in EX)}</ul></div></section>
<section class="tint"><div class="w tw2"><div><h2>대학이 학생에게 무료로 열어 주세요</h2><p>학생 무료 앱 100개는 누구나 씁니다. 대학이 묶음을 쓰면 재학생은 심화 앱 100개도 돈을 내지 않고, 대학 이름과 학칙 숫자가 처음부터 들어갑니다.</p><div class="bs"><a class="bt" href="/univ/price/">대학 상품 다섯 가지</a><a class="ln" href="/univ/u/">우리 대학 화면 보기</a></div></div><div><h2>AI를 막을까, 가르칠까</h2><p>과목마다 쓰는 단계를 정하고, 먼저 생각한 뒤 묻게 하는 8주 수업을 준비했습니다.</p><div class="bs"><a class="ln" href="/univ/ai/">변해야 하는 이유 100가지</a></div></div></div></section>
<section><div class="w"><h2>과제와 논문 서식이 필요하면</h2><p>논문 심사표, 설문지, 강의계획서처럼 채워 내는 서식은 캠퍼스 서식방에 있습니다. 도서관에서 쓰는 앱은 따로 모았습니다.</p><div class="bs"><a class="ln" href="/campus/">캠퍼스 서식방</a><a class="ln" href="/libapp/">도서관 앱 100개</a></div></div></section></main>{FOOT}<script src="/univ/find.js{V}"></script><script src="https://baroapp.kr/shared/gip-bug.js?v=6" data-gip-bug="lite" data-gip-set="guard frame" defer></script></body></html>''')
IN=dict(a='등록금 반환, 분반 수, 유학생 도착 준비, 평가 자료 진도까지 손으로 하던 계산과 안내문을 대신 만듭니다.',f='돈을 내지 않고 누구나 씁니다. 공부와 살림, 마음과 권리까지 대학 생활에 꼭 필요한 것만 골랐습니다.',p='취업 서류와 면접, 통계와 논문, 창업과 해외 생활을 깊이 돕습니다. 지금은 모두 열려 있고, 결제가 열리면 이용권으로 씁니다.')
for k in 'afp':
    U.append(f'/univ/{k}/')
    put(f'{k}/index.html',head(f'{G[k][0]} 100 | 대학 앱',IN[k],f'/univ/{k}/')+f'''<body class="uv">{NAV}<main><div class="w"><div class="sign"><h1>{G[k][0]} 100개</h1><p>{IN[k]}</p></div>{'<p class="nt">하나 1,900원(1년), 한 갈래 10개 4,900원(1년), 100개 모두 9,900원(6개월). 부가세가 들어 있습니다. 결제 준비 중이라 지금은 그냥 쓰시면 됩니다.</p>' if k=='p' else ''}{''.join(f'<h2 class="hd k{c}" id="c{c}">{CAT[k][c]}</h2><ul class="ap">{"".join(li(x) for x in A[k][c*10:c*10+10])}</ul>' for c in range(10))}</div><section></section></main>{FOOT}<script src="https://baroapp.kr/shared/gip-bug.js?v=6" data-gip-bug="lite" data-gip-set="guard frame" defer></script></body></html>''')
U.append('/univ/ai/')
wh=lambda a,b:'<ul class="rs">'+''.join(f'<li><h3>{W[g][0]}</h3><ol start="{g*10+1}">'+''.join(f'<li>{x}</li>' for x in W[g][1])+'</ol></li>' for g in range(a,b))+'</ul>'
SRCN='<p class="nt">자료: 한국대학교육협의회 총장 설문 2026(140개교 응답), 한국교육개발원 학생 조사 2026(80개교, 30,722명), 교육부와 한국대학교육협의회 「대학 AI 활용 윤리 가이드라인」 안내(2026년 8월 24일), 교육부 교육기본통계 2026.</p>'
put('ai/index.html',head('AI 시대, 대학과 학생이 변해야 하는 이유 100가지','대학이 변해야 하는 이유 50가지, 학생이 변해야 하는 이유 50가지와 8주 AI 바르게 쓰기 수업.','/univ/ai/')+f'''<body class="uv">{NAV}<main><div class="w"><div class="sign"><h1>AI를 자주 쓰는 학생은 열 명 가운데 여덟,<br>규칙이 분명하다고 느끼는 학생은 셋</h1><p>AI를 자주 쓴다는 대학생은 79.4%였지만, 대학의 지침이 분명하다고 답한 학생은 31.9%였습니다. 대학이 먼저 가르칠 차례입니다.</p></div>
<table class="st" style="margin-top:26px"><tbody><tr><th scope="row">AI를 자주 쓰는 대학생</th><td class="n">79.4%</td></tr><tr><th scope="row">AI 교육이나 지원을 받아 본 학생</th><td class="n">37.7%</td></tr><tr><th scope="row">대학 지침이 분명하다고 느낀 학생</th><td class="n">31.9%</td></tr><tr><th scope="row">생성형 AI 지침을 적용한 대학(응답 140곳)</th><td class="n">56곳, 40.0%</td></tr></tbody></table>{SRCN}</div>
<section><div class="w"><h2>8주 AI 바르게 쓰기 수업</h2><p>전공과 상관없이 한 주 한 시간이면 됩니다. 답을 받는 법보다 확인하고 책임지는 법을 먼저 배웁니다.</p><ol class="wk">{''.join(f'<li><b>{a}</b><b>{b}</b><span>{c}</span><a href="/univ/{d}/">{E(ALL[d]["n"])}</a></li>' for a,b,c,d in AIP)}</ol><div class="bs"><a class="ln" href="/univ/ua-ai-policy/">우리 대학 지침 초안 만들기</a><a class="ln" href="/univ/ua-ai-level/">과제별 허용 단계 정하기</a><a class="ln" href="/univ/ua-faculty-ai/">교수 연수 순서</a></div></div></section>
<section class="tint"><div class="w"><h2>대학이 변해야 하는 이유 50가지</h2>{wh(0,5)}</div></section><section><div class="w"><h2>학생이 변해야 하는 이유 50가지</h2>{wh(5,10)}</div></section>
<section class="tint" id="rep"><div class="w"><h2>학생에게 앱을 무료로 주면 얻는 평판 10가지</h2><p>평판은 말이 아니라 기록에서 나옵니다. 그래서 무엇으로 확인할지 함께 적었습니다.</p><table class="st"><thead><tr><th>얻을 수 있는 평판</th><th>까닭</th><th>확인하는 숫자</th></tr></thead><tbody>{''.join(f'<tr><th scope="row">{a}</th><td>{b}</td><td>{c}</td></tr>' for a,b,c in REP)}</tbody></table></div></section>
<section id="sat"><div class="w"><h2>학생 만족에 도움이 되는 20가지</h2><ol class="sat">{''.join(f'<li>{x}</li>' for x in SAT)}</ol><p style="margin-top:18px">기대하는 효과입니다. 결과를 약속하지 않습니다. 시작할 때와 한 학기 뒤에 같은 물음으로 학생 의견을 물어 견주시기를 권합니다.</p><div class="bs"><a class="bt" href="/univ/price/">대학 상품 보기</a></div></div></section></main>{FOOT}<script src="https://baroapp.kr/shared/gip-bug.js?v=6" data-gip-bug="lite" data-gip-set="guard frame" defer></script></body></html>''')
U.append('/univ/price/')
put('price/index.html',head('대학 상품 다섯 가지와 값 | 대학 앱','대학 이름을 넣은 학생 무료 앱, 행정 앱, 전교생 무료 묶음, AI 배움 묶음, 대학 전용 홈페이지.','/univ/price/')+f'''<body class="uv">{NAV}<main><div class="w"><div class="sign"><h1>대학에 맞춰 고르는 다섯 가지</h1><p>대학 한 곳의 1년 이용료입니다. 부가세는 따로입니다.</p></div></div>
<section><div class="w"><div class="pks">{''.join(f'<article><div><h3>{E(p["n"])}</h3><p>{E(p["w"])}</p></div><ul>{"".join(f"<li>{E(x)}</li>" for x in p["i"])}</ul><div class="n"><strong>{F(p["p"])}원</strong><small>부가세 포함 {F(p["p"]*11//10)}원</small><small>{E(p["y"])}</small></div></article>' for p in PK)}</div></div></section>
<section class="tint"><div class="w"><h2>더할 수 있는 것</h2><table class="st"><thead><tr><th>고르는 것</th><th>들어가는 것</th><th class="n">값(부가세 별도)</th></tr></thead><tbody>{''.join(f'<tr><th scope="row">{a}</th><td>{b}</td><td class="n">{F(c)}원</td></tr>' for a,b,c in OPT)}</tbody></table></div></section>
<section><div class="w tw2"><div><h2>대학 전용 홈페이지에 들어가는 것</h2><ul><li>대학 이름과 마크, 대학이 정한 색</li><li>학생, 교직원, 유학생으로 나눈 첫 화면</li><li>결석 한도, 평점 만점, 등록금, 문의 전화처럼 학칙에 맞춘 처음 값</li><li>학과 첫 화면 5개와 맞춤 앱 10개</li><li>휴대폰, 태블릿, 컴퓨터 화면과 큰 글씨, 소리로 듣기</li><li>한 달 이용 횟수 보고(누가 썼는지는 모으지 않습니다)</li></ul></div><div><h2>들어 있지 않은 것</h2><ul><li>학사 시스템, 성적, 수강 신청과 이어 붙이는 일. 필요하면 시스템 회사와 범위를 정한 뒤 따로 견적을 드립니다.</li><li>서버 이용료, 도메인 등록비, 인증 심사비</li></ul><h2 style="margin-top:26px">붙이는 방법</h2><p>누리집 메뉴에 주소를 연결하거나, 학생증 앱과 강의실 QR에 넣거나, 대학 이름의 주소를 따로 씁니다.</p></div></div></section>
<section class="tint"><div class="w"><h2>진행 순서</h2><ol><li>학생회와 담당 부서가 먼저 써 봅니다.</li><li>묶음을 정하고 견적서를 받습니다.</li><li>학칙 숫자와 문의 전화를 보내 주시면 화면에 넣습니다.</li><li>한 학과에서 두 주 써 보고 고친 뒤 모두에게 엽니다.</li><li>학기마다 안 쓰는 앱을 내리고 학생이 바라는 앱을 넣습니다.</li></ol><div class="bs"><a class="bt" href="/biz/?seg=2#req">대학 제안서 받기</a><a class="ln" href="tel:027833114">02-783-3114</a></div></div></section></main>{FOOT}<script src="https://baroapp.kr/shared/gip-bug.js?v=6" data-gip-bug="lite" data-gip-set="guard frame" defer></script></body></html>''')
# 대학별 견본 화면
def picks(u):
    f=['uf-gpa','uf-credit-left','uf-kosaf','uf-month-budget','uf-wage','uf-mind-help'];p=['up-essay-check','up-interview-q','up-cert-plan'];a=['ua-refund','ua-ai-policy','ua-scholar-notice']
    n=u['n']
    if u['t']=='전문대학': f[1]='uf-need-score';p=['up-cert-plan','up-contract-first','up-star'];a=['ua-intern-pay','ua-job-rate','ua-ai-policy']
    if u['t']=='교육대학' or n=='한국교원대학교': p=['up-lesson','up-grad-worth','up-slide-plan'];a=['ua-ai-exam','ua-rubric','ua-ai-policy']
    if re.search('보건|간호|의과학',n): p[0]='up-drip'
    if re.search('공과|과학기술|공학|공업|이공|폴리텍|에너지',n): p[0]='up-unit' if u['t']=='전문대학' else 'up-ohm';a[1]='ua-lab-safety' if u['t']!='전문대학' else a[1]
    if re.search('예술|영상|문화|미디어',n): p[0]='up-portfolio-case';p[2]='up-price-set'
    if re.search('신학|가톨릭|장신|선학|승가|성서|침례',n): p[2]='up-care-case'
    if u['s'] in('서울','인천','경기'): f[4]='uf-commute'
    else: a[2]='ua-dropout-risk'
    if u['f'] in '국공특' and u['t']!='전문대학': a[0]='ua-info-open'
    return f,p,a
json.dump({u['i']:picks(u) for u in T},open(H+'/picks.json','w'))
KIND={'대학':'4년제','산업대학':'산업대','교육대학':'교육대','전문대학':'전문대'};FD={'국':'국립','공':'공립','사':'사립','특':'특별법'}
for u in T:
    f,p,a=picks(u);n=u['n'];pth=f'/univ/u/{u["i"]}/'
    put(f'u/{u["i"]}/index.html',head(f'{n} 앱 화면 견본 | 지팍스',f'{n} 학생과 교직원이 쓸 앱을 골라 만든 견본 화면입니다. 공식 누리집이 아닙니다.',pth,x='<meta name="robots" content="noindex">')+f'''<body class="uv"><div class="smp"><div class="w"><p>지팍스가 만든 견본입니다. {E(n)}의 공식 누리집이 아니며, 대학과 계약한 화면도 아닙니다.</p></div></div>{NAV}<main><div class="w"><div class="sign"><h1>{E(n)} 학생이<br>오늘 바로 쓸 앱</h1><p>{E(FULL[u["s"]])} {E(u["g"])}, {FD[u["f"]]} {KIND[u["t"]]}. 아래 앱을 열면 대학 이름이 저절로 들어갑니다.</p></div>
<h2 class="hd k0" id="a">학생이 먼저 쓰는 앱</h2><ul class="ap">{''.join(li(ALL[i]).replace('/"',f'/?c={u["i"]}"',1) for i in f)}</ul><h2 class="hd k5" id="b">졸업 준비를 돕는 앱</h2><ul class="ap">{''.join(li(ALL[i]).replace('/"',f'/?c={u["i"]}"',1) for i in p)}</ul><h2 class="hd k1" id="c">교직원이 먼저 쓰는 앱</h2><ul class="ap">{''.join(li(ALL[i]).replace('/"',f'/?c={u["i"]}"',1) for i in a)}</ul></div>
<section class="tint" style="margin-top:36px"><div class="w"><h2>이 화면을 대학 이름으로 열려면</h2><p>학칙 숫자와 문의 전화를 넣고, 대학 마크와 색을 입혀 단독 주소로 열어 드립니다. 학생 무료 앱 100개는 모든 묶음에 들어갑니다.</p><div class="bs"><a class="bt" href="/univ/price/">상품과 값</a><a class="ln" href="/univ/">앱 300개 모두</a></div></div></section></main>{FOOT}<script src="https://baroapp.kr/shared/gip-bug.js?v=6" data-gip-bug="lite" data-gip-set="guard frame" defer></script></body></html>''')
U.append('/univ/u/')
put('u/index.html',head('대학 325곳 앱 화면 견본 | 대학 앱','전국 대학 325곳마다 학생과 교직원이 먼저 쓸 앱을 골라 만든 견본 화면입니다.','/univ/u/')+f'''<body class="uv">{NAV}<main><div class="w"><div class="sign"><h1>우리 대학을 골라 보세요</h1><p>4년제와 교육대, 산업대 {sum(u['t']!='전문대학' for u in T)}곳(분교 포함), 전문대 {sum(u['t']=='전문대학' for u in T)}곳의 견본 화면입니다. 공식 누리집이 아닙니다.</p></div><div class="find"><div><label for="uq">대학 이름</label><input id="uq" type="search" autocomplete="off" placeholder="예: 한밭, 보건, 교육"></div></div>
{''.join(f'<div class="ug"><h2 class="hd" >{FULL[s]}</h2><ul class="uls">{"".join(f"""<li><a href="/univ/u/{u["i"]}/">{E(u["n"])}</a></li>""" for u in T if u["s"]==s)}</ul></div>' for s in SD)}
<p class="nt" style="margin-top:36px">명단은 공공데이터포털 「전국대학및전문대학정보표준데이터」(한국대학교육협의회, 2026년 3월 18일 기준)에서 문을 닫거나 합쳐진 대학을 뺀 것입니다. 틀린 곳이 있으면 02-783-3114로 알려 주세요.</p></div></main>{FOOT}<script>document.getElementById('uq').addEventListener('input',function(){{var q=this.value.replace(/\\s/g,'');document.querySelectorAll('.ug').forEach(function(g){{var n=0;g.querySelectorAll('li').forEach(function(l){{var s=l.textContent.indexOf(q)>=0;l.hidden=!s;n+=s}});g.hidden=!n}})}})</script><script src="https://baroapp.kr/shared/gip-bug.js?v=6" data-gip-bug="lite" data-gip-set="guard frame" defer></script></body></html>''')
sm=R+'sitemap.xml';t=open(sm).read();new=[u for u in U if f'<loc>{SITE}{u}</loc>' not in t];open(sm,'w').write(t.replace('</urlset>',''.join(f'<url><loc>{SITE}{u}</loc></url>' for u in new)+'</urlset>'))
json.dump([dict(id=a['id'],n=a['n'],h=a['h'],k=a['k'],c=CAT[a['k']][a['c']]) for a in ALL.values()],open(H+'/apps.json','w'),ensure_ascii=False)
print('대학 앱',len(ALL),'견본',len(T),'새 주소',len(new))
