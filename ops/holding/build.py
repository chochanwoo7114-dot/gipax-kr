#!/usr/bin/env python3
"""지팍스 오르빗 종합 지주(/holding/)와 gipax.kr/이름/ 연결 주소. 명단은 domains.txt. 새 도메인이 생기면 한 줄 더하고 다시 돌린다.
python3 ops/holding/build.py [타워용 자료를 쓸 경로]"""
import os,re,sys,json,html,collections
d=os.path.dirname(os.path.abspath(__file__));R=os.path.abspath(d+'/../..');E=html.escape;V='3'
rd=lambda p:open(p,encoding='utf8').read();J=lambda o:json.dumps(o,ensure_ascii=False,separators=(',',':'));dec=json.JSONDecoder()
def wr(p,s):os.makedirs(os.path.dirname(p),exist_ok=True);open(p,'w',encoding='utf8').write(s)
DM=[l.split('|') for l in rd(d+'/domains.txt').splitlines() if l and l[0]!='#'];assert all(len(x)==6 for x in DM) and len({x[0] for x in DM})==len(DM)
# 1. 연결 주소. 이미 있는 화면은 덮지 않는다
MARK='<!--gip-link-->';W='https://www.gipax.kr/'
for a,n,s,u,dom,k in DM:
    p=f'{R}/{a}/index.html';assert not os.path.exists(p) or MARK in rd(p),('이미 다른 화면이 있음',a);assert not os.path.exists(f'{R}/{a}.html'),a
    wr(p,f'''<!doctype html>{MARK}<html lang="ko"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>{E(n)} | 지팍스 오르빗</title><meta name="description" content="{E(s)}. 지팍스에서 {E(n)} 홈으로 이어 드립니다."><meta name="robots" content="noindex,follow"><link rel="canonical" href="{E(u)}"><link rel="icon" type="image/svg+xml" href="/brand/orbit/mark-small.svg"><script>(function(){{var u={J(u)},s=location.search,h=location.hash;if(s)u=u.indexOf("?")<0?u.replace(/(#|$)/,s+"$1"):u;if(h)u=u.replace(/#.*$/,"")+h;location.replace(u)}})()</script><noscript><meta http-equiv="refresh" content="0;url={E(u)}"></noscript><style>body{{margin:0;min-height:100vh;display:grid;place-content:center;gap:14px;padding:24px;font:400 18px/1.6 system-ui,sans-serif;color:#0b2545;background:#fff}}h1{{font-size:30px;margin:0}}p{{margin:0}}a{{color:#007a6c;font-weight:700;display:inline-block;min-height:44px}}</style></head><body><main><h1>{E(n)}</h1><p>{E(s)}</p><p><a href="{E(u)}">{E(n)} 열기</a></p><p><a href="/holding/">지팍스 오르빗 종합 지주로 가기</a></p></main></body></html>''')
# 2. 뒤에 붙은 주소(gipax.kr/bojo24/debt/)도 이어 준다
BM={a:u.split('#')[0].split('?')[0] for a,n,s,u,dom,k in DM if '?' not in u}
s=rd(R+'/404.html');s=re.sub(r'<script id="gip-alias">.*?</script>','',s,flags=re.S);sc=f'<script id="gip-alias">(function(){{var M={J(BM)},p=location.pathname.match(/^\\/([a-z0-9]+)\\/(.+)$/);if(p&&M.hasOwnProperty(p[1]))location.replace(M[p[1]].replace(/\\/?$/,"/")+p[2]+location.search+location.hash)}})()</script>';assert s.count('<head>')==1;wr(R+'/404.html',s.replace('<head>','<head>'+sc,1))
# 3. 자료
t=rd(R+'/500/a.js');D=dec.raw_decode(t[t.index('D=[[')+2:])[0];assert len(D)==500
AL={}
for a,n,s_,u,dom,k in DM:AL[u.replace(W,'/')]=a
F=[]
for r in json.load(open(R+'/ops/h500/plan.json',encoding='utf8')):
    if r[0] not in F:F.append(r[0])
H=[]
for r in D:
    u=r[2];x=AL.get(u) or (AL.get(u.replace('https://','https://www.')) if u else None);H.append([r[0],r[1],('/'+x+'/') if x else u,r[9] if isinstance(r[9],str) else F[r[10]],r[7]])
ext=[h for h in H if h[2] and not h[2].startswith('/')];assert not ext,('지팍스 주소가 없는 홈',ext)
SC=list(dict.fromkeys(h[3] for h in H));H=[[h[0],h[1],h[2],SC.index(h[3])] for h in H]
b=json.load(open(R+'/../baroapp-kr/shared/books-data.json',encoding='utf8'));rs=rd(R+'/../ext/gip-reserve/index.html');RB={re.sub(r'\s','',x[0]) for x in dec.raw_decode(rs[rs.index('const BOOKS=[[')+12:])[0]}
B=[[x[2],x[3],x[6],1 if re.sub(r'\s','',x[2]) in RB else 0] for x in b['books']];assert len(B)==1000
ap=json.load(open(R+'/homes/link/app/apps.json',encoding='utf8'));AP=ap['a'];gc=collections.Counter(a[3] for a in AP);bc=collections.Counter(x[2] for x in B);no=sum(1 for h in H if h[2]);rb=sum(x[3] for x in B)
wr(R+'/holding/d.json',J({'h':H,'s':SC,'b':B,'t':b['themes']}))
n0=lambda n:f'{n:,}'
T='지팍스 오르빗 종합 지주 | 홈 500, 앱 5,000, 책 1,000을 한 주소에서';DS=f'gipax.kr 하나로 홈 500곳, 앱 5,000개, 책 1,000권과 신문을 찾습니다. 지금 홈 {no}곳과 앱 {n0(len(AP))}개가 열려 있습니다.'
mw=rd(R+'/minwon/index.html');fb=re.search(r'<nav class="fb.*?</nav>',mw,re.S)[0]
br=lambda k:''.join(f'<li><a href="/{a}/"><b>/{a}</b><span>{E(n)}<small>{E(s_)}</small></span>'+(f'<em>{dom}</em>' if dom else '<em>지팍스 주소로만 열림</em>')+'</a></li>' for a,n,s_,u,dom,kk in DM if kk==k)
sc=collections.Counter(h[3] for h in H);so=collections.Counter(h[3] for h in H if h[2]);top=[i for i in range(len(SC)) if so[i]]
sec=''.join(f'<li><button type="button" data-s="{i}">{E(SC[i])}<small>{sc[i]}곳, {('열림 '+str(so[i])) if so[i] else '짓는 중'}</small></button></li>' for i in sorted(range(len(SC)),key=lambda i:(-so[i],i)))
apg=''.join(f'<li><button type="button" data-a="{i}">{E(g)}<small>{n0(gc[i])}개</small></button></li>' for i,g in enumerate(ap['g']) if gc[i])
bk=''.join(f'<li><button type="button" data-b="{i}">{E(x)}<small>{bc[i]}권</small></button></li>' for i,x in enumerate(b['themes']))
FQ=[('홈마다 도메인이 달라도 여기서 갈 수 있나요?','네. 도메인이 따로 있는 홈도 gipax.kr 뒤에 이름을 붙이면 열립니다. 예를 들어 gipax.kr/bojo24 는 보조24로 이어집니다. 원래 도메인도 그대로 씁니다.'),('홈 500, 앱 5,000, 책 1,000이 모두 나와 있나요?',f'아닙니다. 지금 홈 {no}곳과 앱 {n0(len(AP))}개가 열려 있고, 책은 {rb}권의 예약을 받고 있습니다. 나머지는 만드는 중이며 목록에 그렇게 적어 두었습니다.'),('종합 지주는 어떤 회사인가요?','지팍스의 홈, 앱, 책을 한곳에 모은 화면의 이름입니다. 공정거래법에서 말하는 지주회사는 아닙니다. 신문은 국회일보사가 운영합니다.')]
ld=J({"@context":"https://schema.org","@type":"FAQPage","mainEntity":[{"@type":"Question","name":a,"acceptedAnswer":{"@type":"Answer","text":c}} for a,c in FQ]})
body=f'''{fb}
<header><div class="w"><a class="lg notranslate" translate="no" href="/"><img src="/gipax-h.svg?v=2" alt="GIPAX" width="236" height="60"></a><nav aria-label="주요 메뉴"><a href="#dom">도메인</a><a href="#home">홈</a><a href="#app">앱</a><a href="#book">책</a></nav></div></header>
<main id="main"><section class="ad" aria-labelledby="h1"><div class="w"><h1 id="h1">지팍스 오르빗 종합 지주</h1><p>홈 500, 앱 5,000, 책 1,000을 주소 하나로 찾습니다.</p>
<label class="bar" for="q"><span class="notranslate" translate="no">gipax.kr/</span><input id="q" type="search" autocomplete="off" placeholder="이름을 적어 보세요" aria-label="홈, 앱, 책 이름으로 찾기"></label><p id="n" role="status">지금 홈 {no}곳과 앱 {n0(len(AP))}개가 열려 있습니다. 책 {rb}권은 예약을 받습니다. 2026년 12월 30일 기준입니다.</p><ul id="r" class="rs"></ul></div></section>
<section class="s" id="dom" aria-labelledby="hd"><div class="w"><h2 id="hd">도메인이 따로 있어도 모두 gipax.kr에서 이어집니다</h2><p>주소를 누르면 그 홈이 열립니다. 원래 도메인도 그대로 쓸 수 있습니다.</p><div class="tr"><p class="tk notranslate" translate="no">gipax.kr</p><ul class="br">{br('h')}</ul></div><h3>신문</h3><p>국회일보사가 운영하는 신문입니다. 국회일보와 한국행정일보는 여는 준비를 하고 있습니다.</p><div class="tr"><p class="tk notranslate" translate="no">gipax.kr</p><ul class="br">{br('m')}</ul></div></div></section>
<section class="s p" id="home" aria-labelledby="hh"><div class="w"><h2 id="hh">홈 500곳</h2><p>{no}곳은 열려 있고 {500-no}곳은 짓는 중입니다. 분야를 고르면 목록이 나옵니다.</p><ul class="pk">{sec}</ul><div class="out" id="oh"></div><p class="go"><a class="b" href="/500/">500곳 한 화면에서 보기</a></p></div></section>
<section class="s" id="app" aria-labelledby="ha"><div class="w"><h2 id="ha">앱 5,000개</h2><p>{n0(len(AP))}개가 열려 있고 나머지는 차례로 엽니다. 설치하지 않고 바로 씁니다.</p><ul class="pk">{apg}</ul><div class="out" id="oa"></div><p class="go"><a class="b" href="/homes/">GIP-슈퍼 앱에서 보기</a> <a class="b o" href="/homes/link/app/">앱끼리 이어지는 표</a></p></div></section>
<section class="s p" id="book" aria-labelledby="hb"><div class="w"><h2 id="hb">책 1,000권</h2><p>열 가지 주제에 100권씩입니다. {rb}권은 지금 예약을 받고, 나머지는 쓸 차례를 기다리는 책입니다.</p><ul class="pk">{bk}</ul><div class="out" id="ob"></div><p class="go"><a class="b" href="/mybook/">책 예약하기</a></p></div></section>
<section class="fq" aria-labelledby="hq"><div class="w"><h2 id="hq">자주 묻는 것</h2>{"".join(f"<details><summary>{a}</summary><p>{c}</p></details>" for a,c in FQ)}</div></section></main>
<footer><div class="w"><p class="fl0"><b>주소 하나, gipax.kr</b></p><p>운영 지팍스(GIPAX), 대표 조광진, 사업자등록번호 882-01-04477, 통신판매업 신고번호 제2026-서울강남-07366호. 서울 강남구 봉은사로 317, 2층 2426호.</p><p class="ln"><a href="tel:027833114">02-783-3114</a><a href="mailto:news@dailypress.co.kr">news@dailypress.co.kr</a><a href="/#privacy">개인정보처리방침</a><a href="/#terms">이용약관</a><a href="/price/">상품과 값</a><a href="/">지팍스 오르빗 첫 화면</a></p></div></footer>'''
wr(R+'/holding/index.html',f'''<!doctype html><html lang="ko"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>{T}</title><meta name="description" content="{DS}"><link rel="canonical" href="{W}holding/"><meta property="og:title" content="{T}"><meta property="og:description" content="{DS}"><meta property="og:image" content="{W}og.png"><meta property="og:url" content="{W}holding/"><meta property="og:type" content="website"><meta property="og:locale" content="ko_KR"><meta name="twitter:card" content="summary_large_image"><meta name="theme-color" content="#0b2545"><link rel="icon" type="image/svg+xml" href="/brand/orbit/mark-small.svg"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin><link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Hahmlet:wght@600;700&family=IBM+Plex+Sans+KR:wght@400;600;700&display=swap"><link rel="stylesheet" href="/minwon/s.css?v=7"><link rel="stylesheet" href="/holding/s.css?v={V}"><script type="application/ld+json">{ld}</script></head><body><a class="sk" href="#main">본문 바로가기</a>
{body}
<script src="https://baroapp.kr/shared/gip-tr.js?v=1" defer></script><script src="/where/flag.js?v=1" defer></script><script src="/holding/a.js?v={V}" defer></script><script src="https://baroapp.kr/shared/gip-stat.js?v=1" defer></script><script src="https://baroapp.kr/shared/gip-desk200.js?v=1" defer></script><script src="/lib/askai.js?v=1" defer></script><script src="https://baroapp.kr/shared/gip-bug.js?v=6" data-gip-bug="lite" data-gip-set="guard" defer></script></body></html>''')
wr(R+'/holding/s.css',rd(d+'/s.css'));wr(R+'/holding/a.js',rd(d+'/a.js'))
S=R+'/sitemap.xml';s=rd(S)
if W+'holding/' not in s:wr(S,s.replace('</urlset>',f'<url><loc>{W}holding/</loc><lastmod>2026-12-30</lastmod></url>\n</urlset>'))
if len(sys.argv)>1:wr(os.path.abspath(sys.argv[1]),J({'h':H,'s':SC,'b':B,'t':b['themes'],'g':ap['g'],'a':[[a[0],a[2],a[3]] for a in AP],'d':DM}))
print('홈',len(H),'열림',no,'앱',len(AP),'책',len(B),'예약',rb,'연결 주소',len(DM),'예약 이름',len(RB))
