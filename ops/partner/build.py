"""지역 본부장 지원실(/partner/)과 기관별 새 제안(/ideas/). python3 ops/partner/build.py  글은 data.json"""
import json,html,os
H=os.path.dirname(os.path.abspath(__file__));R=os.path.abspath(H+'/../..');D=json.load(open(H+'/data.json',encoding='utf8'));e=html.escape
CSS=open(H+'/style.css',encoding='utf8').read()
FOOT='<footer><div class="w"><p>파트너로 등록했다고 계약이 되는 것은 아니며, 수익을 약속하지 않습니다. 소개 몫과 조건은 일을 시작하기 전에 서류로 드립니다.</p><p>판매 지팍스(GIPAX), 대표 조광진, 사업자등록번호 882-01-04477. 운영 국회일보사, 대표 조찬우, 사업자등록번호 868-15-02223. 서울 강남구 강남대로92길 31, 6층 107호. <a href="tel:027833114">02-783-3114</a> <a href="mailto:news@dailypress.co.kr">news@dailypress.co.kr</a></p><p><a href="/">지팍스 첫 화면</a> <a href="/branch/">지역 본부장 모집</a> <a href="/ideas/">기관별 새 제안</a> <a href="/#privacy">개인정보처리방침</a> <a href="/#terms">이용약관</a></p></div></footer>'
JS='<script src="https://baroapp.kr/shared/gip-stat.js?v=1" defer></script><script src="https://baroapp.kr/shared/gip-bug.js?v=6" data-gip-bug="lite" data-gip-set="guard" defer></script></body></html>'
def head(t,d,p):return f'<!DOCTYPE html><html lang="ko"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>{e(t)}</title><meta name="description" content="{e(d)}"><link rel="canonical" href="https://www.gipax.kr{p}"><meta property="og:title" content="{e(t)}"><meta property="og:description" content="{e(d)}"><meta property="og:url" content="https://www.gipax.kr{p}"><meta property="og:image" content="https://www.gipax.kr/branch/og.png"><meta name="twitter:card" content="summary_large_image"><meta name="theme-color" content="#12372a"><link rel="icon" href="/icon-192.png"><link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=IBM+Plex+Sans+KR:wght@400;600;700&display=swap"><style>{CSS}</style></head><body><header class="w top"><a href="/"><img src="/icon-192.png" alt="" width="34" height="34">지팍스</a><nav aria-label="바로 가기">'
SEL='<select id="{}">'+''.join(f'<option>{e(s)}</option>' for s in D['sec'])+'</select>'
def tool(i,n,d,b):return f'<details id="t{i}"><summary><b>{e(n)}</b><span>{e(d)}</span></summary><div class="tb">{b}</div></details>'
I=lambda i,l,v='',t='text',x='':f'<label for="{i}">{l}</label><input id="{i}" type="{t}" value="{v}" {x}>'
O=lambda i:f'<div class="out" id="{i}" aria-live="polite"></div>'
CP=lambda i:f'<button type="button" class="b" data-cp="{i}">글 복사</button>'
ASK=lambda k,t:f'<p>아래 접수 칸에 구분이 "{t}"로 바뀝니다.</p><button type="button" class="b" data-ask="{k}">{t}</button>'
B=[
 I('c1','내 코드(영문과 숫자 2~24자, 등록하면 본사가 알려 드립니다)','','text','maxlength="24" autocapitalize="characters" placeholder="KR-F01"')+'<label for="c2">보여 줄 화면</label><select id="c2">'+''.join(f'<option value="{u}">{e(n)}</option>' for n,u in D['pages'])+'</select>'+O('o1')+CP('o1'),
 '<p>위에서 만든 소개 주소를 넣으면 QR이 나옵니다. 명함과 전단에 쓰세요.</p><a class="b" href="/library/e/qr.html">QR 편집기 열기</a>',
 '<label for="c3">만날 기관</label>'+SEL.format('c3')+O('o3'),
 '<label for="c4">기관 종류</label>'+SEL.format('c4')+I('c41','기관 이름','○○시청')+I('c42','내 이름','')+O('o4')+CP('o4'),
 '<label for="c5">기관 종류</label>'+SEL.format('c5')+O('o5')+CP('o5'),
 I('c61','만난 날','','date')+I('c62','기관')+I('c63','나눈 이야기')+I('c64','다음 할 일')+'<button type="button" class="b" id="r6">적기</button> <button type="button" class="b s" id="x6">엑셀용 파일로 받기</button><p class="n">이 기기에만 남습니다. 상대의 휴대폰 번호는 적지 마세요.</p>'+O('o6'),
 I('c7','연락한 날','','date')+O('o7'),
 '<label for="c81">상품</label><select id="c81">'+''.join(f'<option value="{p}">{e(n)} ({p:,}원)</option>' for n,p in D['price'])+'</select>'+I('c82','개수','1','number','min="1" max="99" inputmode="numeric"')+O('o8')+'<p class="n">어림값입니다. 정식 견적은 본사가 냅니다.</p>',
 ASK('t','하루 무료 체험 신청'),ASK('c','30분 온라인 설명 신청'),
 '<p>시·군·구 243곳의 견본 화면이 있습니다. 공식 누리집이 아니라는 점을 꼭 함께 말씀하세요.</p><a class="b" href="/city/#local">우리 지역 찾기</a>',
 '<label for="c12">보낼 글</label><textarea id="c12" rows="5" placeholder="보내기 전에 붙여 보세요"></textarea>'+O('o12'),
 '<p>빈칸을 채워 인쇄합니다. 적은 내용은 이 기기에만 남습니다.</p><a class="b" href="/forms/write/privacy/">개인정보 수집 동의서</a> <a class="b" href="/forms/write/nda/">비밀 지킴 서약서</a>',
 '<dl>'+''.join(f'<dt>"{e(q)}"</dt><dd>{e(a)}</dd>' for q,a in D['no'])+'</dl>',
 '<div id="qz"></div>'+O('o15'),
 I('c161','한 달 목표 계약','1','number','min="1" max="50" inputmode="numeric"')+I('c162','설명한 곳 가운데 계약하는 비율(%)','10','number','min="1" max="100" inputmode="numeric"')+I('c163','연락한 곳 가운데 설명하는 비율(%)','20','number','min="1" max="100" inputmode="numeric"')+O('o16')+'<p class="n">비율은 보기입니다. 내 기록이 쌓이면 내 숫자로 바꾸세요.</p>',
 ASK('r','만난 기관 등록'),ASK('s','판매와 정산 묻기'),ASK('m','상생 협의체 안건 내기'),ASK('i','아이디어 보내기')]
assert len(B)==len(D['sup'])==20
js=dict(q=D['quiz'],pick=D['pick'],say=D['say'],why=D['why'],k={'f':'소개 파트너 등록','t':'하루 무료 체험 신청','c':'30분 온라인 설명 신청','r':'만난 기관 등록','s':'판매와 정산 문의','m':'상생 협의체 안건','i':'아이디어','g':'우리 기관에 맞춰 보기'})
FORM=lambda ks,h,lead:f'''<section class="ask" id="req"><div class="w"><h2>{h}</h2><p>{lead}</p><form id="fm" novalidate><label for="k">구분</label><select id="k">{''.join(f'<option value="{k}">{js["k"][k]}</option>' for k in ks)}</select><label for="o">기관 이름 또는 활동할 지역</label><input id="o" autocomplete="organization"><label for="n">이름</label><input id="n" autocomplete="name"><label for="e">연락처(전화 또는 메일)</label><input id="e"><label for="x">내용</label><textarea id="x" rows="5"></textarea><label class="ck"><input type="checkbox" id="c">답을 드리기 위해 이름, 연락처, 적은 내용을 받는 데 동의합니다. 접수 시스템은 Google LLC 서비스를 쓰고, 처리가 끝나면 1년 안에 지웁니다. 동의하지 않으면 접수할 수 없습니다.</label><button class="b" id="b">보내기</button><p id="m" role="status"></p></form></div></section>'''
P=head('지역 본부장 지원실: 보증금 없이 소개부터 시작 | 지팍스','보증금 없이 시작하는 지팍스 소개 파트너와 지역 본부장을 위한 지원실입니다. 소개 주소, 제안 글, 견적 계산, 방문 기록장 등 도구 20가지를 무료로 씁니다.','/partner/')+f'''<a href="#tools">도구 20</a><a href="#council">상생 협의체</a><a href="#req">등록</a></nav></header>
<main><section class="hero"><div class="w"><h1>보증금 없이 소개부터 시작하세요</h1><p>우리 지역 기관에 지팍스의 앱과 서식을 알리는 분을 위한 지원실입니다. 등록하지 않아도 아래 도구는 모두 쓰실 수 있습니다.</p><p><button class="b l" data-ask="f">소개 파트너 등록하기</button> <a class="b s l" href="#tools">도구 먼저 보기</a></p></div></section>
<section class="w two"><div><h2>세 걸음으로 올라갑니다</h2><ol class="st"><li><b>소개 파트너</b><span>보증금, 가입비, 할당이 없습니다. 기관을 소개하면 견적과 계약은 본사가 합니다.</span></li><li><b>실적으로 심사</b><span>소개한 계약이 쌓이면 본부장 심사를 먼저 받습니다.</span></li><li><b>지역 본부장</b><span>맡을 지역과 조건을 서류로 확인한 뒤에만 계약합니다. 그 전에는 돈을 받지 않습니다.</span></li></ol></div><div><h2>시작하는 분께 드리는 열 가지</h2><dl class="mr">{''.join(f'<div><dt>{e(a)}</dt><dd>{e(b)}</dd></div>' for a,b in D['mer'])}</dl></div></section>
<section class="tools" id="tools"><div class="w"><h2>일할 때 쓰는 도구 20</h2><p>누르면 바로 열립니다. 적은 내용은 보내기를 누르기 전에는 이 기기 밖으로 나가지 않습니다.</p>{''.join(tool(i+1,D['sup'][i][0],D['sup'][i][1],B[i]) for i in range(20))}</div></section>
<section class="w cn" id="council"><h2>상생 협의체</h2><p>본사와 지역이 같은 표를 보고 이야기하는 자리입니다. 파트너 다섯 분이 모인 달에 첫 회의를 엽니다.</p><dl class="mr">{''.join(f'<div><dt>{e(a)}</dt><dd>{e(b)}</dd></div>' for a,b in D['cnc'][1:])}</dl><button class="b" data-ask="m">안건 내기</button></section>
{FORM('frtcsmi','등록과 접수','보내시면 접수번호가 나옵니다. 돈은 받지 않습니다. 돈을 먼저 보내라는 연락을 받으면 02-783-3114로 확인하세요.')}</main>'''+FOOT+f'<script type="application/json" id="d">{json.dumps(js,ensure_ascii=False).replace("</","<\\/")}</script><script src="/partner/app.js?v=1" defer></script>'+JS
g={};[g.setdefault(a,[]).append((b,c)) for a,b,c in D['kr']]
Q=head('기관별 새 제안 42가지: 자치단체, 도서관, 대학, 조합 | 지팍스','자치단체, 도서관, 대학, 중소기업 협동조합, 아파트, 학교, 시장 등 14개 분야에 맞춘 새 앱과 안내 아이디어 42가지입니다. 기관이 요청하시면 먼저 맞춰 드립니다.','/ideas/')+f'''<a href="/city/">자치단체</a><a href="/libapp/">도서관</a><a href="/univ/">대학</a><a href="/sme/">조합</a></nav></header>
<main><section class="hero"><div class="w"><h1>우리 기관에 먼저 필요한 것을 골라 주세요</h1><p>14개 분야에 세 가지씩, 마흔두 가지 제안입니다. 아직 열려 있는 앱이 아니며, 요청하신 기관에 맞춰 먼저 만듭니다. 비슷한 앱이 이미 있으면 바로 보여 드립니다.</p></div></section>
<section class="w id">{''.join(f'<article><h2>{e(s)}</h2><dl>'+''.join(f'<div><dt>{e(a)}</dt><dd>{e(b)}</dd></div>' for a,b in v)+f'</dl><button class="b s" data-ask="g" data-seg="{e(s)}">이 분야로 묻기</button></article>' for s,v in g.items())}</section>
{FORM('gtc','우리 기관에 맞춰 보기','고른 제안 이름을 내용에 적어 주세요. 담당자가 영업일 하루 안에 답합니다.')}</main>'''+FOOT+f'<script type="application/json" id="d">{json.dumps(dict(k=js["k"]),ensure_ascii=False)}</script><script src="/partner/app.js?v=1" defer></script>'+JS
for p,x in(('partner',P),('ideas',Q)):os.makedirs(f'{R}/{p}',exist_ok=True);open(f'{R}/{p}/index.html','w',encoding='utf8').write(x)
s=open(R+'/sitemap.xml',encoding='utf8').read()
for p in('partner','ideas'):
    if f'gipax.kr/{p}/</loc>' not in s:s=s.replace('</urlset>',f'  <url><loc>https://www.gipax.kr/{p}/</loc><lastmod>2026-12-25</lastmod><changefreq>monthly</changefreq><priority>0.7</priority></url>\n</urlset>')
open(R+'/sitemap.xml','w',encoding='utf8').write(s)
# 분야 홈 네 곳 맨 아래에 새 제안 세 가지. city/libapp/univ/sme build.py 를 돌린 뒤에는 이 파일도 다시 돌린다
import re
for f,s in(('city','자치단체'),('libapp','도서관'),('univ','대학'),('sme','중소기업 협동조합')):
    q=f'{R}/{f}/index.html';t=re.sub(r'<!--idea-->.*?<!--/idea-->','',open(q,encoding='utf8').read(),flags=re.S)
    b='<!--idea--><section id="newidea"><div class="w"><h2>요청하시면 먼저 만들 새 제안</h2><ul>'+''.join(f'<li style="margin-bottom:10px"><b>{e(a)}</b><br>{e(x)}</li>' for a,x in g[s])+'</ul><p><a href="/ideas/">다른 제안까지 보고 우리 기관에 맞춰 묻기</a></p></div></section><!--/idea-->'
    assert t.count('</main>')==1;open(q,'w',encoding='utf8').write(t.replace('</main>',b+'</main>'))
# AI 연결 안내 /aitools/
src=open(R+'/ops/aitools/fn.ts',encoding='utf8').read();TL=re.findall(r'\{ n: "(\w+)", t: "([^"]+)", d: "([^"]+)"',src);assert len(TL)==10
U='https://ai-tools-production-04622f63.up.railway.app'
A=head('AI 비서에 연결하는 무료 계산 도구 10 | 지팍스','만 나이, 디데이, 평수, 부가세, 3.3% 원천징수, 대출, 주휴수당, 퇴직금, 전월세 전환, 손익분기 계산을 AI 비서가 바로 부를 수 있게 열어 둔 무료 도구입니다.','/aitools/')+f'''<a href="/app/">앱 보기</a></nav></header><main><section class="hero"><div class="w"><h1>AI 비서가 계산은 정확한 도구에 맡기게</h1><p>한국에서 자주 쓰는 계산 열 가지를 AI 비서에 연결할 수 있습니다. 가입과 열쇠가 필요 없고, 넣은 값은 저장하지 않습니다. 부른 횟수만 셉니다.</p></div></section>
<section class="w cn"><h2>연결 주소</h2><p>AI 비서 설정의 커넥터(MCP) 칸에 아래 주소를 넣으세요.</p><div class="out" id="mc">{U}/mcp</div><button class="b" data-cp="mc">주소 복사</button><p class="n">개발자용 설명서: <a href="{U}/openapi.json">openapi.json</a>. 시험으로 열어 둔 도구라 예고 후 멈출 수 있습니다.</p></section>
<section class="tools"><div class="w"><h2>할 수 있는 계산</h2><dl class="mr">{''.join(f'<div><dt>{e(t)}</dt><dd>{e(re.sub(r"^[^가-힣]*(?=[가-힣])","",d.split(". ",1)[-1]) or d)}</dd></div>' for n,t,d in TL)}</dl><p class="n">세금과 급여 결과는 참고용입니다. 신고하거나 지급하기 전에 국세청, 고용노동부 자료나 전문가에게 확인하세요.</p></div></section></main>'''+FOOT+'<script type="application/json" id="d">{"k":{}}</script><script src="/partner/app.js?v=1" defer></script>'+JS
os.makedirs(R+'/aitools',exist_ok=True);open(R+'/aitools/index.html','w',encoding='utf8').write(A)
s=open(R+'/sitemap.xml',encoding='utf8').read()
if '/aitools/</loc>' not in s:open(R+'/sitemap.xml','w',encoding='utf8').write(s.replace('</urlset>','  <url><loc>https://www.gipax.kr/aitools/</loc><lastmod>2026-12-25</lastmod><changefreq>monthly</changefreq><priority>0.7</priority></url>\n</urlset>'))
l=open(R+'/llms.txt',encoding='utf8').read()
if '/aitools/' not in l:open(R+'/llms.txt','a',encoding='utf8').write(f'''- [AI 비서 연결 계산 도구 10](https://www.gipax.kr/aitools/): MCP {U}/mcp, OpenAPI {U}/openapi.json. Free Korean calculators, no login
- [본부장 지원실](https://www.gipax.kr/partner/): 보증금 없는 소개 파트너 등록과 도구 20가지
- [기관별 새 제안 42](https://www.gipax.kr/ideas/): 자치단체, 도서관, 대학, 조합 등 14개 분야
''')
# 손님이 온 홈만 담은 작은 사이트맵
F=['','calldesk/','hellawyer/','ceoclass/','export/','kbeauty','kwave/','dub','meditour','academy/','ieum/','growth/','stock/','margin/','partner/','ideas/','city/','libapp/','univ/','sme/','global/','aitools/']
urls=set(re.findall(r'<loc>https://www.gipax.kr/([^<]*)</loc>',open(R+'/sitemap.xml',encoding='utf8').read()));print('사이트맵에 없는 것',[x for x in F if x not in urls])
open(R+'/sitemap-first.xml','w').write('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'+''.join(f'<url><loc>https://www.gipax.kr/{x}</loc><lastmod>2026-12-25</lastmod></url>\n' for x in F)+'</urlset>\n')
r=open(R+'/robots.txt').read()
if 'sitemap-first' not in r:open(R+'/robots.txt','w').write(r.replace('Sitemap: https://www.gipax.kr/sitemap.xml','Sitemap: https://www.gipax.kr/sitemap.xml\nSitemap: https://www.gipax.kr/sitemap-first.xml'))
