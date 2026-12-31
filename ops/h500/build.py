#!/usr/bin/env python3
"""GIPAX ORBIT 500개 홈(/500/). 열린 홈은 200/index.html, 새 홈은 plan.json(명단 엑셀에서 옮김), 가르는 기준은 map.txt 와 who.txt.
새 홈을 열면 open.json 에 이름과 주소를 더하고 다시 돌린다: python3 ops/h500/build.py"""
import os,re,html,json,collections
d=os.path.dirname(os.path.abspath(__file__));R=os.path.abspath(d+'/../..');E=html.escape;V='2';H0='https://www.gipax.kr/500/'
rd=lambda p:open(p,encoding='utf8').read();J=lambda o:json.dumps(o,ensure_ascii=False,separators=(',',':'));rows=lambda f:[l.split('|') for l in rd(d+'/'+f).splitlines() if l.strip() and l[0]!='#']
t=rd(R+'/200/index.html');dec=json.JSONDecoder();H=dec.raw_decode(t[t.index('H=[[')+2:])[0];X=dec.raw_decode(t[t.index('X=[[')+2:])[0];assert len(H)==200 and len(X)==40
PL=json.load(open(d+'/plan.json',encoding='utf8'));OP=json.load(open(d+'/open.json',encoding='utf8'));MP={a:(b.split(','),c.split(',')) for a,b,c in rows('map.txt')};WX={a:b.split(',') for a,b in rows('who.txt')}
WHO=[('정부','정부','부처와 소속 기관'),('자치','자치단체','시도, 시군구, 주민센터'),('기관','기관','공공기관, 복지관, 돌봄 시설'),('단체','단체','모임, 조합, 비영리 단체'),('협회','협회','업종 협회와 중앙회'),('공기업','공기업','공사와 공단'),('유치원','유치원','유치원과 어린이집'),('중고','중고등학교','교사, 학생, 행정실'),('대학','대학교','대학생과 교직원'),('대학원','대학원','연구실과 대학원생'),('중소','중소기업','직원이 있는 회사'),('대기업','대기업','협력사와 임직원이 많은 회사'),('1인','1인 기업','혼자 하는 사장님'),('금융','금융기관','은행, 보험, 카드, 조합'),('개인','개인과 가족','누구나')];WK=[w[0] for w in WHO]
CD={'G':['정부','자치'],'O':['기관','공기업'],'A':['단체','협회'],'U':['대학','대학원'],'M':['중소'],'L':['대기업'],'S':['1인'],'P':['개인'],'C':['기관']}
FN=[('찾기','찾기','찾|어디|고르|지도|확인소|내비|관$|명단|비교|길잡이|안내'),('계산','계산','계산|셈|값|비용|금리|단가|이자|급여|얼마|총액|손익|환율|연차|퇴직'),('글','글과 서류 쓰기','글|서식|계약|명세서|신청서|편지|문자|메일|초안|서류|양식|문안|원고|한 장|소개서'),('점검','점검','점검|확인|안심|막기|위험|안전|보안|버그|진단|지킴|사기|피싱|하자|해부|검사'),('기록','기록과 달력','장부|기록|달력|일지|수첩|표$|날짜|기한|마감|정리|보관|노트|현황'),('배움','배우기','배우|배움|학교|스쿨|교육|공부|책|교실|외국어|시험|강의|안내관|아카데미|생활 안내'),('맡김','맡기기','대행|맡|제작|만들어 드|대신|상담원|전화|스튜디오|편집국|구축|자동|에이전트|광고|영상|쇼츠|소식지'),('이음','사람과 가게 잇기','이음|함께|나눔|나눠|모임|친구|공동|품앗이|연결|이웃|동네|물려주기')]
CM=[('도구','도구 하나로 끝'),('도구상품','도구와 상품'),('묶음','상품 여러 가지'),('앱','앱 모음'),('기관용','기관과 회사용 큰 묶음'),('준비','짓는 중')]
PR=[('무료','모두 무료'),('만','1만 원 안팎부터'),('중간','3만~25만 원부터'),('큰','100만 원 이상부터'),('미정','값 정하기 전')]
SEC='돈과 지원금|장사와 창업|배움과 AI|사무 일|손님과 홍보|해외와 외국인|직원|지킬 것|서식과 단체|기관과 학교|가족과 생활|집과 자동차'.split('|')
def fn(n,s):
    r=[(sum(len(re.findall(p,n))*3+len(re.findall(p,x)) for x in [s]),-i,k) for i,(k,_,p) in enumerate(FN)];m=max(r);return m[2] if m[0] else '찾기'
A=[];NI={}
for i,h in enumerate(H):
    w=[k for c in h[5] for k in CD.get(c,[])];q=h[9];pr='무료' if not q else '만' if h[8]<=11000 else '중간' if h[8]<1000000 else '큰'
    cm='앱' if q>=100 or re.search('앱|바로앱|100$',h[0]) else '기관용' if pr=='큰' else '도구' if not q else '묶음' if q>=9 else '도구상품'
    A.append([h[0],h[2],h[3].replace('https://www.gipax.kr/','/'),w,fn(h[0],h[2]),cm,pr,h[8] if q else 0,i,SEC[h[4]],-1])
F=[]
for f,n,pain,do in PL:
    if f not in F:F.append(f)
    u=OP.get(n);A.append([u.get('name',n) if u else n,(u or {}).get('d',do),u['u'] if u else '',list(MP[f][0]),fn(n,do+' '+pain),'도구' if u else '준비','무료' if u else '미정',0,-1,f,F.index(f)])
assert len(A)==500 and len({a[0] for a in A})==500,(len(A),[k for k,c in collections.Counter(a[0] for a in A).items() if c>1]);NI={a[0]:i for i,a in enumerate(A)}
bad=[n for k,l in WX.items() for n in l if n not in NI];print('명단에 없는 이름',bad)
for k,l in WX.items():
    for n in l:
        if n in NI and k not in A[NI[n]][3]:A[NI[n]][3].append(k)
for f,(w,l) in MP.items():
    for n in l:assert n in NI and A[NI[n]][2],(f,n)
for a in A:a[3]=[WK.index(x) for x in dict.fromkeys(a[3])];assert a[3],a[0]
FL=[[NI[n] for n in MP[f][1]] for f in F];GR=[[x[0],[y-1 for y in x[1:]]] for x in X]
D=[[a[0],a[1],a[2],a[3],[k[0] for k in FN].index(a[4]),[k[0] for k in CM].index(a[5]),[k[0] for k in PR].index(a[6]),a[7],a[8],a[9],a[10]] for a in A]
no=sum(1 for a in A if a[2]);cc=lambda f:sum(1 for a in A if f(a))
g_=rd(R+'/global/index.html');mw=rd(R+'/minwon/index.html');fb=re.search(r'<nav class="fb.*?</nav>',mw,re.S)[0]
i=g_.find('<div class="bw"><div id="bd">');bd=g_[i:g_.find('</section></div></div>',i)+len('</section></div></div>')];dl=re.search(r'<datalist id="xl">.*?</datalist>',g_,re.S)[0];xd=g_[g_.find('<dialog id="xd"'):];xd=xd[:xd.find('</dialog>')+9]
mk=lambda n:f'<i style="--x:{n%15};--y:{n//15}"></i>' if n>=0 else '<img src="/gipax-mark.svg?v=2" alt="" width="34" height="34" loading="lazy">'
def grp(k,j):
    hs=[a for a in A if j in a[3] and a[2]];ex=[n for n in WX.get(k,[]) if n in NI and A[NI[n]][2]];hs.sort(key=lambda a:(ex.index(a[0]) if a[0] in ex else 99,len(a[3])));return hs[:5],cc(lambda a:j in a[3]),len(hs)
who=''
for j,(k,n,s) in enumerate(WHO):
    hs,tt,op=grp(k,j);who+=f'<section aria-labelledby="w{j}"><h3 id="w{j}">{n}</h3><p>{s}. 홈 {tt}곳, 지금 {op}곳 열림</p><ul>'+''.join(f'<li><a href="{a[2]}">{mk(a[8])}<span>{E(a[0])}</span></a></li>' for a in hs)+f'</ul><button type="button" class="mo" data-w="{j}">{n} 홈 모두 보기</button></section>'
ch=lambda g,l,c:f'<fieldset><legend>{l}</legend><div>'+''.join(f'<button type="button" data-g="{g}" data-v="{i}" aria-pressed="false">{n} <span>{x}</span></button>' for i,(n,x) in enumerate(c) if x)+'</div></fieldset>'
flt=ch('w','쓰는 곳',[(n,cc(lambda a,j=j:j in a[3])) for j,(k,n,s) in enumerate(WHO)])+ch('f','기능',[(n,cc(lambda a,k=k:a[4]==k)) for k,n,_ in FN])+ch('c','구성',[(n,cc(lambda a,k=k:a[5]==k)) for k,n in CM])+ch('p','값',[(n,cc(lambda a,k=k:a[6]==k)) for k,n in PR])
FQ=[('500곳이 모두 열렸나요?',f'아닙니다. 지금 {no}곳이 열려 있고 {500-no}곳은 짓는 중입니다. 짓는 중인 홈을 누르면 지금 대신 쓸 수 있는 열린 홈을 알려 드립니다.'),('무료 홈은 정말 돈이 안 드나요?','네. "모두 무료"로 나눈 홈은 돈을 받는 상품이 없습니다. 나머지 홈도 도구는 무료로 쓰고, 더 필요할 때만 상품을 고르면 됩니다.'),('값은 부가세를 더한 것인가요?','홈마다 가장 싼 상품의 값을 적었습니다. 부가세가 들어 있는지는 상품 화면에 적혀 있습니다.')]
T='GIPAX ORBIT 500개 홈 | 쓰는 곳, 기능, 값으로 한꺼번에 찾기';DS=f'정부부터 유치원, 대학, 중소기업, 금융기관까지 쓰는 곳별로 나눈 GIPAX ORBIT 홈 500곳. 기능과 구성, 무료와 가격으로 골라 바로 엽니다.'
ld=J({"@context":"https://schema.org","@type":"FAQPage","mainEntity":[{"@type":"Question","name":a,"acceptedAnswer":{"@type":"Answer","text":b}} for a,b in FQ]})
opt=''.join(f'<option value="g{i}">{E(x[0])}</option>' for i,x in enumerate(GR));op2=''.join(f'<option value="f{i}">{E(x)}</option>' for i,x in enumerate(F))
body=f'''{fb}
<header><div class="w"><a class="lg notranslate" translate="no" href="/500/"><img src="/500/h.svg" alt="GIPAX 500 HOME" width="236" height="88"></a><nav aria-label="주요 메뉴"><a href="#who">쓰는 곳</a><a href="#all">500곳</a><a href="#ring">연동표</a><a href="#link">200홈</a></nav></div></header>
<main id="main"><div class="sky"><div class="w"><div class="hx"><div><h1>홈 500곳을 한 건물에</h1><p>불 켜진 창 {no}곳은 지금 열려 있고, 나머지 {500-no}곳은 짓는 중입니다.</p></div><label class="q" for="q">무엇이 필요하세요<input id="q" type="search" autocomplete="off" placeholder="예: 월급, 전세, 통학버스"></label></div><canvas id="bl" aria-hidden="true"></canvas><p id="tip" aria-hidden="true">창을 누르면 어떤 홈인지 보입니다</p></div></div>
<section class="s5" id="who" aria-labelledby="hw"><div class="w"><h2 id="hw">누가 쓰시나요</h2><div class="wg">{who}</div></div></section>
<section class="s5 p" id="all" aria-labelledby="ha"><div class="w"><h2 id="ha">500곳 한꺼번에 보기</h2><form id="ff" onsubmit="return false">{flt}</form><div class="br"><p id="rs" role="status"></p><p class="ac"><button type="button" class="b o" id="vw" aria-pressed="false">설명과 값도 보기</button><button type="button" class="b o" id="rst">고른 것 지우기</button></p></div><ul id="ls"></ul></div></section>
<section class="s5" id="ring" aria-labelledby="hr"><div class="w"><h2 id="hr">홈앤드홈 원형 연동표</h2><p>첫째 원은 열린 홈 200곳을 묶은 40묶음, 둘째 원은 새 홈 300곳의 30분야입니다. 하나를 고르면 이어지는 짝이 두 원에서 함께 켜집니다.</p><label for="rs2">이름으로 고르기<select id="rs2"><optgroup label="열린 홈 40묶음">{opt}</optgroup><optgroup label="새 홈 30분야">{op2}</optgroup></select></label><div class="rg"><svg id="ra" viewBox="0 0 700 700" role="group" aria-label="열린 홈 40묶음"></svg><svg id="rb" viewBox="0 0 700 700" role="group" aria-label="새 홈 30분야"></svg></div><div class="rt" aria-live="polite"><div><h3 id="t1"></h3><ul id="u1"></ul></div><div><h3 id="t2"></h3><ul id="u2"></ul></div></div></div></section>
<section class="ci" aria-labelledby="hm"><div class="w"><img src="/500/ci.svg" alt="GIPAX 500 HOME 로고. 사람과 기업의 막힌 자리를 여는 AI 혁신 플랫폼" width="524" height="850" loading="lazy"><div><h2 id="hm">문턱은 낮추고, 시선은 한 걸음 앞에</h2><dl><dt>집과 열린 문</dt><dd>500개 홈이 모이는 집입니다. 언제든 드나들며 불편을 푸는 열린 창구입니다.</dd><dt>올라가는 계단</dt><dd>막힌 자리에서 딛고 올라서는 다음 한 걸음입니다. 황금빛은 이룬 것과 바뀐 것을 뜻합니다.</dd><dt>겹겹의 틀</dt><dd>AI 전환이 사람과 공간과 일을 잇고 지키는 바탕입니다.</dd><dt>이름</dt><dd>뿌리인 GIP에 AI 전환을 뜻하는 AX를 붙이고, 그것이 퍼져 나가는 500개 홈을 더했습니다.</dd><dt>우리가 지키는 것</dt><dd>누구나 쉽게 두드리는 창구, 홈마다 스스로 서는 힘, 사람과 회사의 불편이 줄었는지로 재는 성과.</dd></dl></div></div></section>
<section class="fq" aria-labelledby="hq"><div class="w"><h2 id="hq">자주 묻는 것</h2>{"".join(f"<details><summary>{a}</summary><p>{b}</p></details>" for a,b in FQ)}</div></section>
<section class="k" id="link" aria-labelledby="hl"><div class="w"><h2 id="hl">GIPAX ORBIT 200개 홈에서 여러분의 불편을 도와드립니다</h2><p>칸을 누르면 그 홈과 함께 쓰는 위, 아래, 왼쪽, 오른쪽 홈이 십자로 열리고 상품과 값도 나옵니다.</p><label class="q" for="xq">홈 이름으로 찾기<input id="xq" type="search" list="xl" autocomplete="off" placeholder="예: 보조24"></label>{dl}<p id="xs" role="status" class="asx"></p>{bd}</div></section></main>{xd}
<dialog id="pd" aria-labelledby="pn"><button type="button" class="b o" id="pc">닫기</button><p id="pf"></p><h2 id="pn"></h2><p id="pt"></p><h3>지금은 여기서 도와드립니다</h3><ul id="pl"></ul></dialog>
<footer><div class="w"><p class="fl0"><img src="/500/mark-w.svg" alt="" width="54" height="54" loading="lazy"><b>500개의 홈, 500개의 자립</b></p><p>지팍스(GIPAX)는 민간 회사이며 정부 기관이 아닙니다. 쓰는 곳은 도움이 될 만한 곳을 나눈 것이며 그 기관이 쓰고 있다는 뜻이 아닙니다.</p><p>운영 지팍스(GIPAX), 대표 조광진, 사업자등록번호 882-01-04477, 통신판매업 신고번호 제2026-서울강남-07366호. 서울 강남구 봉은사로 317, 2층 2426호.</p><p class="ln"><a href="tel:027833114">02-783-3114</a><a href="mailto:news@dailypress.co.kr">news@dailypress.co.kr</a><a href="/#privacy">개인정보처리방침</a><a href="/#terms">이용약관</a><a href="/price/">상품과 값</a><a href="/">지팍스 오르빗 첫 화면</a></p></div></footer>'''
page=f'''<!doctype html><html lang="ko"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>{T}</title><meta name="description" content="{DS}"><link rel="canonical" href="{H0}"><meta property="og:title" content="{T}"><meta property="og:description" content="{DS}"><meta property="og:image" content="{H0}og.png"><meta property="og:url" content="{H0}"><meta property="og:type" content="website"><meta property="og:locale" content="ko_KR"><meta name="twitter:card" content="summary_large_image"><meta name="theme-color" content="#0b2545"><link rel="icon" type="image/svg+xml" href="/500/mark.svg"><link rel="apple-touch-icon" href="/500/ci-180.png"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin><link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Hahmlet:wght@600;700&family=IBM+Plex+Sans+KR:wght@400;600;700&display=swap"><link rel="stylesheet" href="/minwon/s.css?v=7"><link rel="stylesheet" href="/500/s.css?v={V}"><script type="application/ld+json">{ld}</script></head><body><a class="sk" href="#main">본문 바로가기</a>
{body}
<script src="https://baroapp.kr/shared/gip-tr.js?v=1" defer></script><script src="/where/flag.js?v=1" defer></script><script src="/500/a.js?v={V}" defer></script><script src="/global/cross.js?v=1" defer></script><script src="https://baroapp.kr/shared/gip-stat.js?v=1" defer></script><script src="/lib/askai.js?v=1" defer></script><script src="https://baroapp.kr/shared/gip-bug.js?v=6" data-gip-bug="lite" data-gip-set="guard" defer></script></body></html>'''
O=R+'/500';open(O+'/index.html','w',encoding='utf8').write(page);open(O+'/s.css','w',encoding='utf8').write(rd(d+'/s.css'))
open(O+'/a.js','w',encoding='utf8').write(rd(d+'/a.js').replace('/*D*/[]',J(D)).replace('/*G*/[]',J(GR)).replace('/*F*/[]',J(F)).replace('/*L*/[]',J(FL)))
S=R+'/sitemap.xml';s=rd(S)
if H0 not in s:open(S,'w',encoding='utf8').write(s.replace('</urlset>',f'<url><loc>{H0}</loc><lastmod>2026-12-29</lastmod></url>\n</urlset>'))
print(no,'열림',len(page));print('쓰는 곳',[(n,cc(lambda a,j=j:j in a[3]),grp(k,j)[2]) for j,(k,n,s) in enumerate(WHO)]);print('기능',collections.Counter(a[4] for a in A));print('구성',collections.Counter(a[5] for a in A));print('값',collections.Counter(a[6] for a in A))
