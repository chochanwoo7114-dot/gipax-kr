"""지역 본부장 지원실(/partner/)과 기관별 새 제안(/ideas/). python3 ops/partner/build.py  글은 data.json"""
import json,html,os
H=os.path.dirname(os.path.abspath(__file__));R=os.path.abspath(H+'/../..');D=json.load(open(H+'/data.json',encoding='utf8'));e=html.escape
CSS=open(H+'/style.css',encoding='utf8').read()
FOOT='<footer><div class="w"><p>파트너로 등록했다고 계약이 되는 것은 아니며, 수익을 약속하지 않습니다. 소개 몫과 조건은 일을 시작하기 전에 서류로 드립니다.</p><p>판매·운영 지팍스(GIPAX), 대표 조광진, 사업자등록번호 882-01-04477. 통신판매업 신고번호 제2026-서울강남-07366호. 서울 강남구 봉은사로 317, 2층 2426호(논현동, 아모제논현빌딩). <a href="tel:027833114">02-783-3114</a> <a href="mailto:news@dailypress.co.kr">news@dailypress.co.kr</a></p><p><a href="/">지팍스 오르빗 첫 화면</a> <a href="/branch/">지역 본부장 모집</a> <a href="/ideas/">기관별 새 제안</a> <a href="/buy/">기관 구매 안내</a> <a href="/#privacy">개인정보처리방침</a> <a href="/#terms">이용약관</a></p></div></footer>'
JS='<script src="https://baroapp.kr/shared/gip-stat.js?v=1" defer></script><script src="https://baroapp.kr/shared/gip-bug.js?v=6" data-gip-bug="lite" data-gip-set="guard" defer></script></body></html>'
def head(t,d,p):return f'<!DOCTYPE html><html lang="ko"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>{e(t)}</title><meta name="description" content="{e(d)}"><link rel="canonical" href="https://www.gipax.kr{p}"><meta property="og:title" content="{e(t)}"><meta property="og:description" content="{e(d)}"><meta property="og:url" content="https://www.gipax.kr{p}"><meta property="og:image" content="https://www.gipax.kr/branch/og.png"><meta name="twitter:card" content="summary_large_image"><meta name="theme-color" content="#12372a"><link rel="icon" href="/icon-192.png?v=2"><link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=IBM+Plex+Sans+KR:wght@400;600;700&display=swap"><style>{CSS}</style></head><body><header class="w top"><a href="/"><img src="/icon-192.png?v=2" alt="" width="34" height="34">지팍스 오르빗</a><nav aria-label="바로 가기">'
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
js=dict(q=D['quiz'],pick=D['pick'],say=D['say'],why=D['why'],k={'f':'소개 파트너 등록','t':'하루 무료 체험 신청','c':'30분 온라인 설명 신청','r':'만난 기관 등록','s':'판매와 정산 문의','m':'상생 협의체 안건','i':'아이디어','g':'우리 기관에 맞춰 보기','v':'견적과 시범 운영 문의'})
FORM=lambda ks,h,lead:f'''<section class="ask" id="req"><div class="w"><h2>{h}</h2><p>{lead}</p><form id="fm" novalidate><label for="k">구분</label><select id="k">{''.join(f'<option value="{k}">{js["k"][k]}</option>' for k in ks)}</select><label for="o">기관 이름 또는 활동할 지역</label><input id="o" autocomplete="organization"><label for="n">이름</label><input id="n" autocomplete="name"><label for="e">연락처(전화 또는 메일)</label><input id="e"><label for="x">내용</label><textarea id="x" rows="5"></textarea><label class="ck"><input type="checkbox" id="c">답을 드리기 위해 이름, 연락처, 적은 내용을 받는 데 동의합니다. 접수 시스템은 Google LLC 서비스를 쓰고, 처리가 끝나면 1년 안에 지웁니다. 동의하지 않으면 접수할 수 없습니다.</label><button class="b" id="b">보내기</button><p id="m" role="status"></p></form></div></section>'''
P=head('지역 본부장 지원실: 보증금 없이 소개부터 시작 | 지팍스 오르빗','보증금 없이 시작하는 지팍스 소개 파트너와 지역 본부장을 위한 지원실입니다. 소개 주소, 제안 글, 견적 계산, 방문 기록장 등 도구 20가지를 무료로 씁니다.','/partner/')+f'''<a href="#tools">도구 20</a><a href="#council">상생 협의체</a><a href="#req">등록</a></nav></header>
<main><section class="hero"><div class="w"><h1>보증금 없이 소개부터 시작하세요</h1><p>우리 지역 기관에 지팍스의 앱과 서식을 알리는 분을 위한 지원실입니다. 등록하지 않아도 아래 도구는 모두 쓰실 수 있습니다.</p><p><button class="b l" data-ask="f">소개 파트너 등록하기</button> <a class="b s l" href="#tools">도구 먼저 보기</a></p></div></section>
<section class="w two"><div><h2>세 걸음으로 올라갑니다</h2><ol class="st"><li><b>소개 파트너</b><span>보증금, 가입비, 할당이 없습니다. 기관을 소개하면 견적과 계약은 본사가 합니다.</span></li><li><b>실적으로 심사</b><span>소개한 계약이 쌓이면 본부장 심사를 먼저 받습니다.</span></li><li><b>지역 본부장</b><span>맡을 지역과 조건을 서류로 확인한 뒤에만 계약합니다. 그 전에는 돈을 받지 않습니다.</span></li></ol></div><div><h2>시작하는 분께 드리는 열 가지</h2><dl class="mr">{''.join(f'<div><dt>{e(a)}</dt><dd>{e(b)}</dd></div>' for a,b in D['mer'])}</dl></div></section>
<section class="w two" id="terms" style="padding-top:0"><div><h2>지역 본부장 몫</h2><dl class="mr"><div><dt>내가 소개한 첫 계약</dt><dd>기관이 낸 금액의 30%</dd></div><div><dt>다음 해 재계약</dt><dd>20%</dd></div><div><dt>본사가 찾아 맡긴 곳</dt><dd>10%</dd></div></dl><p class="n">부가세를 뺀 금액에 곱하고, 본사가 돈을 받은 뒤에 드립니다. 환불하면 그만큼 뺍니다. 소개 파트너의 몫은 일을 시작하기 전에 서류로 알려 드립니다. 다른 파트너를 데려온 대가는 없습니다.</p></div><div><h2>앞으로의 이용료를 미리 알려 드립니다</h2><dl class="mr"><div><dt>지금(1차)</dt><dd>등록과 도구 20가지 모두 0원입니다.</dd></div><div><dt>2차</dt><dd>파트너와 계약 기관이 1,000곳을 넘은 다음 달부터 지역 파트너 상품을 월 99,000원에 엽니다. 우리 시·군·구 문의를 먼저 연결하고 전담 답변을 드립니다.</dd></div><div><dt>3차</dt><dd>1,500곳을 넘으면 지역 본부 상품을 월 290,000원에 엽니다. 한 시·군·구에 한 분야 한 곳입니다.</dd></div><div><dt>바뀌지 않는 것</dt><dd>소개 파트너는 계속 0원입니다. 1차에 들어오신 분은 2차 상품을 12개월 0원, 다음 24개월 절반 값에 쓰십니다. 바뀔 때는 60일 전에 알려 드립니다.</dd></div></dl></div></section>
<section class="tools" id="tools"><div class="w"><h2>일할 때 쓰는 도구 20</h2><p>누르면 바로 열립니다. 적은 내용은 보내기를 누르기 전에는 이 기기 밖으로 나가지 않습니다.</p>{''.join(tool(i+1,D['sup'][i][0],D['sup'][i][1],B[i]) for i in range(20))}</div></section>
<section class="w cn" id="council"><h2>상생 협의체</h2><p>본사와 지역이 같은 표를 보고 이야기하는 자리입니다. 파트너 다섯 분이 모인 달에 첫 회의를 엽니다.</p><dl class="mr">{''.join(f'<div><dt>{e(a)}</dt><dd>{e(b)}</dd></div>' for a,b in D['cnc'][1:])}</dl><button class="b" data-ask="m">안건 내기</button></section>
{FORM('frtcsmi','등록과 접수','보내시면 접수번호가 나옵니다. 돈은 받지 않습니다. 돈을 먼저 보내라는 연락을 받으면 02-783-3114로 확인하세요.')}</main>'''+FOOT+f'<script type="application/json" id="d">{json.dumps(js,ensure_ascii=False).replace("</","<\\/")}</script><script src="/partner/app.js?v=2" defer></script>'+JS
g={};[g.setdefault(a,[]).append((b,c)) for a,b,c in D['kr']]
Q=head('기관별 새 제안 42가지: 자치단체, 도서관, 대학, 조합 | 지팍스 오르빗','자치단체, 도서관, 대학, 중소기업 협동조합, 아파트, 학교, 시장 등 14개 분야에 맞춘 새 앱과 안내 아이디어 42가지입니다. 기관이 요청하시면 먼저 맞춰 드립니다.','/ideas/')+f'''<a href="/city/">자치단체</a><a href="/libapp/">도서관</a><a href="/univ/">대학</a><a href="/sme/">조합</a></nav></header>
<main><section class="hero"><div class="w"><h1>우리 기관에 먼저 필요한 것을 골라 주세요</h1><p>14개 분야에 세 가지씩, 마흔두 가지 제안입니다. 아직 열려 있는 앱이 아니며, 요청하신 기관에 맞춰 먼저 만듭니다. 비슷한 앱이 이미 있으면 바로 보여 드립니다.</p><p><button type="button" class="b s" onclick="print()">제안 목록 인쇄하기</button></p></div></section>
<section class="w id">{''.join(f'<article><h2>{e(s)}</h2><dl>'+''.join(f'<div><dt>{e(a)}</dt><dd>{e(b)}</dd></div>' for a,b in v)+f'</dl><button class="b s" data-ask="g" data-seg="{e(s)}">이 분야로 묻기</button></article>' for s,v in g.items())}</section>
{FORM('gtc','우리 기관에 맞춰 보기','고른 제안 이름을 내용에 적어 주세요. 담당자가 영업일 하루 안에 답합니다.')}</main>'''+FOOT+f'<script type="application/json" id="d">{json.dumps(dict(k=js["k"]),ensure_ascii=False)}</script><script src="/partner/app.js?v=2" defer></script>'+JS
for p,x in(('partner',P),('ideas',Q)):os.makedirs(f'{R}/{p}',exist_ok=True);open(f'{R}/{p}/index.html','w',encoding='utf8').write(x)
s=open(R+'/sitemap.xml',encoding='utf8').read()
for p in('partner','ideas'):
    if f'gipax.kr/{p}/</loc>' not in s:s=s.replace('</urlset>',f'  <url><loc>https://www.gipax.kr/{p}/</loc><lastmod>2026-12-25</lastmod><changefreq>monthly</changefreq><priority>0.7</priority></url>\n</urlset>')
open(R+'/sitemap.xml','w',encoding='utf8').write(s)
# 분야 홈 네 곳 맨 아래에 새 제안 세 가지. city/libapp/univ/sme build.py 를 돌린 뒤에는 이 파일도 다시 돌린다
import re
for f,s in(('city','자치단체'),('libapp','도서관'),('univ','대학'),('sme','중소기업 협동조합')):
    q=f'{R}/{f}/index.html';t=re.sub(r'<!--idea-->.*?<!--/idea-->','',open(q,encoding='utf8').read(),flags=re.S)
    b='<!--idea--><section id="newidea"><div class="w"><h2>요청하시면 먼저 만들 새 제안</h2><ul>'+''.join(f'<li style="margin-bottom:10px"><b>{e(a)}</b><br>{e(x)}</li>' for a,x in g[s])+'</ul><p><a href="/ideas/">다른 제안까지 보고 우리 기관에 맞춰 묻기</a></p><p><a class="ln" href="/buy/">담당자용 결재 서류와 견적 요청서 받기</a></p></div></section><!--/idea-->'
    assert t.count('</main>')==1;open(q,'w',encoding='utf8').write(t.replace('</main>',b+'</main>'))
# AI 연결 안내 /aitools/
src=open(R+'/ops/aitools/fn.ts',encoding='utf8').read();TL=re.findall(r'\{ n: "(\w+)", t: "([^"]+)", d: "([^"]+)"',src);assert len(TL)==10
U='https://ai-tools-production-04622f63.up.railway.app'
A=head('AI 비서에 연결하는 무료 계산 도구 10 | 지팍스 오르빗','만 나이, 디데이, 평수, 부가세, 3.3% 원천징수, 대출, 주휴수당, 퇴직금, 전월세 전환, 손익분기 계산을 AI 비서가 바로 부를 수 있게 열어 둔 무료 도구입니다.','/aitools/')+f'''<a href="/app/">앱 보기</a></nav></header><main><section class="hero"><div class="w"><h1>AI 비서가 계산은 정확한 도구에 맡기게</h1><p>한국에서 자주 쓰는 계산 열 가지를 AI 비서에 연결할 수 있습니다. 가입과 열쇠가 필요 없고, 넣은 값은 저장하지 않습니다. 부른 횟수만 셉니다.</p></div></section>
<section class="w cn"><h2>연결 주소</h2><p>AI 비서 설정의 커넥터(MCP) 칸에 아래 주소를 넣으세요.</p><div class="out" id="mc">{U}/mcp</div><button class="b" data-cp="mc">주소 복사</button><p class="n">개발자용 설명서: <a href="{U}/openapi.json">openapi.json</a>. 시험으로 열어 둔 도구라 예고 후 멈출 수 있습니다.</p></section>
<section class="tools"><div class="w"><h2>할 수 있는 계산</h2><dl class="mr">{''.join(f'<div><dt>{e(t)}</dt><dd>{e(re.sub(r"^[^가-힣]*(?=[가-힣])","",d.split(". ",1)[-1]) or d)}</dd></div>' for n,t,d in TL)}</dl><p class="n">세금과 급여 결과는 참고용입니다. 신고하거나 지급하기 전에 국세청, 고용노동부 자료나 전문가에게 확인하세요.</p></div></section></main>'''+FOOT+'<script type="application/json" id="d">{"k":{}}</script><script src="/partner/app.js?v=2" defer></script>'+JS
os.makedirs(R+'/aitools',exist_ok=True);open(R+'/aitools/index.html','w',encoding='utf8').write(A)
s=open(R+'/sitemap.xml',encoding='utf8').read()
if '/aitools/</loc>' not in s:open(R+'/sitemap.xml','w',encoding='utf8').write(s.replace('</urlset>','  <url><loc>https://www.gipax.kr/aitools/</loc><lastmod>2026-12-25</lastmod><changefreq>monthly</changefreq><priority>0.7</priority></url>\n</urlset>'))
l=open(R+'/llms.txt',encoding='utf8').read()
if '/aitools/' not in l:open(R+'/llms.txt','a',encoding='utf8').write(f'''- [AI 비서 연결 계산 도구 10](https://www.gipax.kr/aitools/): MCP {U}/mcp, OpenAPI {U}/openapi.json. Free Korean calculators, no login
- [본부장 지원실](https://www.gipax.kr/partner/): 보증금 없는 소개 파트너 등록과 도구 20가지
- [기관별 새 제안 42](https://www.gipax.kr/ideas/): 자치단체, 도서관, 대학, 조합 등 14개 분야
''')
# 손님이 온 홈만 담은 작은 사이트맵
F=['','calldesk/','hellawyer/','ceoclass/','export/','kbeauty','kwave/','dub','meditour','academy/','ieum/','growth/','stock/','margin/','partner/','ideas/','city/','libapp/','univ/','sme/','global/','aitools/','buy/']
urls=set(re.findall(r'<loc>https://www.gipax.kr/([^<]*)</loc>',open(R+'/sitemap.xml',encoding='utf8').read()));print('사이트맵에 없는 것',[x for x in F if x not in urls])
open(R+'/sitemap-first.xml','w').write('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'+''.join(f'<url><loc>https://www.gipax.kr/{x}</loc><lastmod>2026-12-25</lastmod></url>\n' for x in F)+'</urlset>\n')
r=open(R+'/robots.txt').read()
if 'sitemap-first' not in r:open(R+'/robots.txt','w').write(r.replace('Sitemap: https://www.gipax.kr/sitemap.xml','Sitemap: https://www.gipax.kr/sitemap.xml\nSitemap: https://www.gipax.kr/sitemap-first.xml'))
# 기관 구매 안내 /buy/ 와 서류 묶음(buy/files, 만드는 곳: 작업 폴더 kit.js)
from urllib.parse import quote
DOC=[('도입_검토_보고서_틀.docx','도입 검토 보고서 틀','담당자가 결재를 올릴 때 씁니다'),('견적_요청서.xlsx','견적 요청서','개수를 넣으면 부가세까지 셉니다'),('보안과_개인정보_설명서.docx','보안과 개인정보 설명서','있는 것과 아직 없는 것을 적었습니다'),('시범_운영_합의서.docx','시범 운영 합의서 초안','석 달 동안 무엇을 재고 언제 그만둘지 정합니다'),('석_달_사용_보고서_틀.docx','석 달 사용 보고서 틀','계속 쓸지 정하는 자료입니다'),('협동조합_공동사업_제안서_틀.docx','협동조합 공동사업 제안서 틀','조합이 공동사업을 준비할 때 씁니다'),('총회_자료집_한_쪽_원고.docx','조합 총회 자료집 한 쪽 원고','조합원에게 앱을 알릴 때 그대로 싣습니다'),('조합_단가_근거_양식.xlsx','조합원 단가 근거 양식','조합 이름을 넣어 나누면 조합원이 오른 재료값을 엑셀로 셉니다'),('협회_소식지_의무_달력_2027.docx','협회 소식지 의무 달력 2027','회원사에 보내는 신고와 교육 날짜를 한 쪽에 모았습니다')]
for f,_,_ in DOC:assert os.path.exists(f'{R}/buy/files/{f}'),f
QA=[('새 앱을 또 만드는 것 아닌가요','앱 장터에 올리는 앱이 아니라 누리집에 주소를 연결하는 화면입니다. 쓰지 않는 화면은 석 달마다 뺍니다.'),('GS인증이나 클라우드 보안인증이 있나요','아직 없습니다. 그래서 개인정보를 모으는 업무에는 권하지 않습니다. 필요한 기관은 보안 설명서를 먼저 보신 뒤 정해 주세요.'),('적은 내용이 밖으로 나가나요','서식과 계산 앱에 적은 내용은 쓰는 분의 기기에만 남습니다. 문의를 보낼 때 적은 이름과 연락처만 접수함으로 갑니다.'),('이미 쓰는 기관이 있나요','아직 알려 드릴 기관이 없습니다. 하루 무료 체험과 시범 운영으로 직접 확인해 주세요.'),('중간에 그만두면요','그만둘 때 돌려드리는 돈과 셈하는 방법을 계약서에 적습니다. 개인 결제는 환불 규정을 따릅니다.'),('회사가 문을 닫으면요','화면 파일을 넘겨받아 기관 서버에서 계속 쓰는 조건을 계약서에 넣을 수 있습니다. 계약 전에 의논해 주세요.')]
Q=head('기관 구매 안내: 견적, 결재 서류, 시범 운영 | 지팍스 오르빗','자치단체, 도서관, 대학, 협동조합 담당자를 위한 구매 안내입니다. 도입 검토 보고서 틀, 견적 요청서, 보안 설명서, 시범 운영 합의서를 내려받으세요.','/buy/')+f'''<a href="#files">서류 받기</a><a href="#saving">시간 계산</a><a href="#req">문의</a></nav></header>
<main><section class="hero"><div class="w"><h1>결재 올릴 서류부터 드립니다</h1><p>기관 담당자가 앱을 고르고, 써 보고, 결재를 올리는 데 필요한 것을 한곳에 모았습니다.</p><p><a class="b" href="#files">서류 일곱 가지 받기</a> <button class="b s" data-ask="t">하루 무료 체험 신청</button></p></div></section>
<section class="w two"><div><h2>네 단계로 정합니다</h2><ol class="st" id="bs"><li><b>하루 써 보기</b><span>담당자가 직접 눌러 봅니다. 돈은 받지 않습니다.</span></li><li><b>시범 운영 의논하기</b><span>석 달 동안 잴 숫자, 비용, 범위를 합의서에 적습니다.</span></li><li><b>견적과 계약</b><span>계약 방법은 기관의 계약 부서가 정합니다. 세금계산서를 드립니다.</span></li><li><b>석 달마다 보고</b><span>연 횟수와 고친 것을 드립니다. 쓰지 않는 화면은 바꿉니다.</span></li></ol></div>
<div id="files"><h2>내려받는 서류</h2><dl class="mr">{''.join(f'<div><dt><a href="/buy/files/{quote(f)}" download>{e(n)}</a></dt><dd>{e(x)}</dd></div>' for f,n,x in DOC)}</dl><p class="n">초안입니다. 서명하기 전에 기관의 계약, 법무 담당자가 확인해 주세요.</p></div></section>
<section class="w cn" id="group" style="padding-top:0"><h2>여러 기관이 함께 사면</h2><dl class="mr"><div><dt>10곳에서 49곳</dt><dd>한 곳 값이 정가의 60%입니다. 교육지원청, 도서관 연합처럼 한 번에 계약할 때입니다.</dd></div><div><dt>50곳 이상</dt><dd>한 곳 값이 정가의 40%입니다.</dd></div><div><dt>빠지는 것</dt><dd>협동조합 단체 값, 전용 홈페이지, 맞춤 제작, 교육에는 적용하지 않습니다. 같은 날 한 계약으로 묶을 때만 적용합니다.</dd></div></dl></section>
<section class="tools" id="saving"><div class="w"><h2>같은 문의에 쓰는 시간이 얼마나 되나요</h2><p>우리 기관의 숫자를 넣어 보세요. 줄어드는 비율은 시범 운영으로 재기 전에는 알 수 없습니다.</p><div class="tb" style="padding:0"><label for="v1">같은 내용의 문의, 한 달(건)</label><input id="v1" type="number" min="0" max="100000" value="200" inputmode="numeric"><label for="v2">한 건에 걸리는 시간(분)</label><input id="v2" type="number" min="0" max="600" value="6" inputmode="numeric"><label for="v3">줄어들 것으로 보는 비율(%)</label><input id="v3" type="number" min="0" max="100" value="20" inputmode="numeric"><div class="out" id="vo" aria-live="polite"></div></div></div></section>
<section class="w cn"><h2>자주 묻는 것</h2><dl class="mr">{''.join(f'<div><dt>{e(a)}</dt><dd>{e(b)}</dd></div>' for a,b in QA)}</dl><p>상품과 값: <a href="/city/">자치단체</a>, <a href="/libapp/">도서관</a>, <a href="/univ/price/">대학</a>, <a href="/sme/price/">중소기업과 협동조합</a>, <a href="/biz/">기업과 기관 묶음</a></p></section>
{FORM('vtcg','문의와 신청','영업일 하루 안에 답합니다.')}</main>'''+FOOT.replace('파트너로 등록했다고 계약이 되는 것은 아니며, 수익을 약속하지 않습니다. 소개 몫과 조건은 일을 시작하기 전에 서류로 드립니다.','이 화면의 안내와 서류는 계약이 아니며, 확정된 값과 조건은 견적서와 계약서를 따릅니다.')+f'<script type="application/json" id="d">{json.dumps(dict(k=js["k"]),ensure_ascii=False)}</script><script src="/partner/app.js?v=2" defer></script>'+JS
open(R+'/buy/index.html','w',encoding='utf8').write(Q)
s=open(R+'/sitemap.xml',encoding='utf8').read()
if 'gipax.kr/buy/</loc>' not in s:open(R+'/sitemap.xml','w',encoding='utf8').write(s.replace('</urlset>','  <url><loc>https://www.gipax.kr/buy/</loc><lastmod>2026-12-25</lastmod><changefreq>monthly</changefreq><priority>0.8</priority></url>\n</urlset>'))
import subprocess;subprocess.run(['python3',__import__('os').path.join(__import__('os').path.dirname(__import__('os').path.dirname(__import__('os').path.abspath(__file__))),'marks12','apply.py')])  # 대표가 정한 마크와 색
