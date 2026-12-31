"""물음길(gipax.kr/mureum) 만들기. 자료는 ops/mureum/data.js, 화면 모양은 mureum/s.css, 움직임은 mureum/a.js
쓰는 법: python3 ops/mureum/build.py  그다음 ops/top100/apply.py --only mureum, q100.py --web --only mureum
지킬 것: 수임료 견적, 입찰, 비교, 순위, 별점, 승소율, 전관 표시를 넣지 않는다(변호사 광고에 관한 규정, 세무사법 광고 기준). 피해 내용은 받지 않는다."""
import json,subprocess,os,html
R=os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))));O=R+'/mureum';H='https://www.gipax.kr/mureum/';E=lambda x:html.escape(str(x),quote=True)
D=json.loads(subprocess.check_output(['node','-e',open(R+'/ops/mureum/data.js',encoding='utf8').read()+';process.stdout.write(JSON.stringify(MR))']))
C=D['C'];A=dict(D['A']);F=D['F'];DAY='2026년 12월 29일'
P=[('변호사','소송, 고소, 합의, 협상을 대신할 수 있습니다.','재판이 열리거나 상대가 변호사를 썼을 때, 다치거나 큰돈이 걸렸을 때','대한변호사협회 변호사 검색','https://www.koreanbar.or.kr/pages/search/search1.asp'),
('법무사','법원과 등기소에 내는 서류를 씁니다. 재판에 대신 나가지는 못합니다.','지급명령, 가압류, 등기, 개인회생처럼 서류가 중심일 때','대한법무사협회',''),
('세무사','세금 신고, 세무조사 대응, 세금 불복을 맡습니다.','고지서가 잘못됐거나 신고를 놓쳤을 때, 집을 팔거나 물려받았을 때','한국세무사회 세무사 찾기','https://www.kacta.or.kr/kacpta_view/kac_search/taxaccountant_n.asp'),
('공인회계사','장부와 재무제표를 살피고, 등록하면 세금 일도 맡습니다.','동업자와 정산이 안 맞거나 회사 가치, 횡령을 따질 때','한국공인회계사회',''),
('공인노무사','임금, 해고, 산재, 괴롭힘을 노동청과 노동위원회에서 맡습니다.','회사와 다툼이 생겼을 때','한국공인노무사회',''),
('손해사정사','다치거나 부서진 손해가 얼마인지, 보험금이 맞는지 따집니다.','보험금이 깎이거나 거절됐을 때. 합의 협상은 변호사 일입니다.','한국손해사정사회 손해사정사 찾기','https://kicaa.or.kr/new/search/search.html'),
('보험계리사','보험료와 준비금, 연금 값을 셈합니다.','연금이나 배당이 맞게 계산됐는지 숫자로 확인할 때','한국보험계리사회',''),
('행정사','행정기관에 내는 서류를 씁니다. 노동 사건과 소송은 맡지 못합니다.','영업정지 의견서, 행정심판 서류, 인허가가 필요할 때','대한행정사회',''),
('감정평가사','땅, 집, 물건의 값을 매깁니다.','상속재산을 나누거나 보상금이 너무 적을 때','한국감정평가사협회',''),
('변리사','특허, 상표, 디자인을 맡습니다.','이름이나 기술을 베꼈을 때','대한변리사회',''),
('관세사','수입, 수출 통관과 관세를 맡습니다.','통관이 막히거나 관세를 더 냈을 때','한국관세사회','')]
def page(path,t,d,body,js=''):
    u=H+path;os.makedirs(f'{O}/{path}',exist_ok=True);nav=''.join(f'<a href="/mureum/{a}"{" aria-current=page" if a==path else ""}>{b}</a>' for a,b in [('ask/','요청서 쓰기'),('compare/','답 견주기'),('office/','사무실 등록')])
    s=f'''<!doctype html><html lang="ko"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>{E(t)}</title><meta name="description" content="{E(d)}"><link rel="canonical" href="{u}"><meta property="og:title" content="{E(t)}"><meta property="og:description" content="{E(d)}"><meta property="og:image" content="{H}og.png"><meta property="og:url" content="{u}"><meta property="og:type" content="website"><meta name="twitter:card" content="summary_large_image"><meta name="theme-color" content="#23205c"><link rel="icon" type="image/svg+xml" href="/mureum/mark.svg"><link rel="apple-touch-icon" href="/mureum/mark-192.png"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin><link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=IBM+Plex+Sans+KR:wght@400;600;700&display=swap"><link rel="stylesheet" href="/mureum/s.css?v=1"></head><body>
<header><div class="w"><a class="lg" href="/mureum/"><img src="/mureum/mark.svg" alt="" width="40" height="40">물음길</a><nav aria-label="주요 메뉴">{nav}</nav></div></header>
<main id="main">{body}</main>
<footer><div class="w"><p>물음길은 일반 안내입니다. 변호사나 세무사가 아니며, 사건을 대신하거나 특정 사무실을 추천하지 않습니다. 기한 옆에 근거 법 조문을 적었습니다. 법은 바뀔 수 있고 예외가 있으니 내 사정에 맞는지는 전문가에게 확인하세요.</p><p><a href="https://www.law.go.kr/" target="_blank" rel="noopener">국가법령정보센터</a><a href="https://www.easylaw.go.kr/" target="_blank" rel="noopener">찾기쉬운 생활법령</a><a href="/hellawyer/">내용증명, 고소장 서식</a><a href="/tax/">세무도움</a></p><p>운영 지팍스(GIPAX), 대표 조광진, 사업자등록번호 882-01-04477. 통신판매업 신고번호 제2026-서울강남-07366호.</p><p><a href="tel:027833114">02-783-3114</a><a href="mailto:news@dailypress.co.kr">news@dailypress.co.kr</a><a href="/#privacy">개인정보처리방침</a><a href="/#terms">이용약관</a><a href="/homes/">GIP-슈퍼 앱</a></p></div></footer>
<script src="/mureum/a.js?v=1" defer></script>{js}<script src="https://baroapp.kr/shared/gip-stat.js?v=1" defer></script><script src="https://baroapp.kr/shared/gip-bug.js?v=6" data-gip-bug="lite" data-gip-set="guard" defer></script></body></html>'''
    if not path:s=s.replace('<script src="https://baroapp.kr/shared/gip-bug.js','<script src="/lib/askai.js?v=1" defer></script><script src="https://baroapp.kr/shared/gip-bug.js',1)
    open(f'{O}/{path}index.html','w',encoding='utf8').write(s)
# 같이 사는 사람이 볼 수 있는 일은 확인 표시를 기기에 남기지 않는다
def SV(c,x):return '' if c['i'] in('violence','sexual','stalk','divorce') else f' data-chk="{c["i"]}{x}"'
def tel(k):
    n,t,*u=F[k];return f'<a class="tel" href="tel:{t.replace("-","")}"><b>{t}</b><span>{E(n)}</span></a>'
sec=''
for a,n in D['A']:
    L=''.join(f'<li data-k="{E(c["n"]+" "+c["k"])}"><a href="/mureum/{c["i"]}/">{E(c["n"])}</a></li>' for c in C if c['a']==a)
    sec+=f'<section class="cat" id="{a}"><h2>{n}</h2><ul>{L}</ul></section>'
page('','물음길: 피해를 입었을 때 법률, 세금 상담 길잡이 | 지팍스 오르빗',f'사기, 임금, 전세, 이혼, 상속, 세금까지 피해 {len(C)}가지의 먼저 할 일, 기한, 무료 상담 전화를 알려 줍니다. 상담 요청서도 바로 씁니다. 가입이 없습니다.',f'''
<div class="hero"><div class="w"><h1>무슨 일을 겪으셨나요?</h1><label class="q"><span class="vh">겪은 일 찾기</span><input id="q" type="search" placeholder="예: 월급을 못 받았어요" autocomplete="off"></label><p id="qn" role="status">먼저 할 일, 놓치면 안 되는 기한, 돈 안 드는 상담 전화를 바로 보여 드립니다.</p></div></div>
<div class="now"><div class="w"><strong>지금 위험하거나 방금 돈을 보냈다면</strong>{tel('police')}{tel('phish')}{tel('w1366')}</div></div>
<div class="w cats" id="cats">{sec}<p id="none" hidden>맞는 것을 찾지 못했습니다. 다른 낱말로 찾거나, 대한법률구조공단 <a href="tel:132">132</a>에 전화해 보세요.</p></div>
<div class="path"><div class="w"><h2>상담부터 결정까지</h2><ol><li><h3>돈 안 드는 곳에 먼저 묻습니다</h3><p>나라에서 하는 상담은 무료입니다. 여기서 끝나는 일도 많습니다.</p></li><li><h3>상담 요청서를 씁니다</h3><p>있었던 일을 한 장으로 줄이면 어디에 물어도 같은 말을 되풀이하지 않습니다. <a href="/mureum/ask/">요청서 쓰기</a></p></li><li><h3>사무실 두세 곳에 직접 보냅니다</h3><p>자격이 있는지 협회에서 이름을 확인하고 보냅니다. 비용과 범위를 글로 답해 달라고 합니다.</p></li><li><h3>받은 답을 견주고 내가 정합니다</h3><p>싼 값만 보지 않고 무엇이 들어 있는지 나란히 놓습니다. <a href="/mureum/compare/">답 견주기</a></p></li></ol></div></div>
<div class="w pro"><h2>누구에게 맡길까요?</h2><div class="pl">{''.join(f'<div id="p{i}"><h3>{n}</h3><p>{E(a)}</p><p><b>이럴 때</b> {E(b)}</p>'+(f'<p><a href="{l}" target="_blank" rel="noopener">{o}</a></p>' if l else f'<p>자격 확인은 {o}에서 합니다.</p>')+'</div>' for i,(n,a,b,o,l) in enumerate(P))}</div></div>
<div class="join"><div class="w"><h2>사무실을 등록하려는 분께</h2><p>잘하는 분야와 일하는 방식을 소개하는 칸을 준비하고 있습니다. 지금 신청을 받고, 자격을 확인한 뒤 엽니다.</p><a class="b" href="/mureum/office/">사무실 등록 신청</a></div></div>
<div class="w faq"><h2>자주 묻는 것</h2><details><summary>제가 쓴 내용이 어디로 가나요?</summary><p>어디로도 보내지 않습니다. 요청서와 견주기 표는 지금 쓰는 휴대폰이나 컴퓨터에만 남고, 지우기 단추로 바로 지울 수 있습니다.</p></details><details><summary>왜 변호사 비용을 싼 순서로 보여 주지 않나요?</summary><p>변호사와 세무사는 보수를 비교하거나 최저가로 내세우는 광고가 금지돼 있습니다. 그래서 물음길은 값을 줄 세우지 않습니다. 대신 내가 직접 받은 답을 내 표에 적어 견줄 수 있게 했습니다.</p></details><details><summary>돈이 없는데 변호사를 쓸 수 있나요?</summary><p>소득과 사건에 따라 대한법률구조공단이 무료나 적은 돈으로 소송을 도와줍니다. 132에 먼저 물어보세요.</p></details></div>''')
for c in C:
    dl=''.join(f'<option value="{x[1]},{x[2]}" data-f="{E(x[3])}">{E(x[0])}</option>' for x in c['d'])
    U={'d':'일','m':'개월','y':'년','w':'주','e':'개월(그달 마지막 날부터 셈)'}
    dt=''.join(f'<li>{E(x[0])}: <b>{E(x[3])}부터 {x[1]}{U[x[2]]}</b> ({E(x[4])})</li>' for x in c['d'])
    ded=f'''<section class="dl"><h2>놓치면 안 되는 날</h2><ul>{dt}</ul><div class="dc" data-dl><label>무엇의 기한<select>{dl}</select></label><label><span data-from>{E(c["d"][0][3])}</span><input type="date"></label><p role="status" data-out>날짜를 넣으면 며칠 남았는지 셈합니다.</p></div></section>''' if c['d'] else ''
    rel=''.join(f'<li><a href="/mureum/{x["i"]}/">{E(x["n"])}</a></li>' for x in C if x['a']==c['a'] and x is not c)
    pros=''.join(f'<li><b>{n}</b> {E(a)}</li>' for n,a,*_ in P if n in c['p'])
    web=''.join(f'<p class="web"><a href="{F[k][2]}" target="_blank" rel="noopener">{E(F[k][0])} 누리집</a></p>' for k in c['f'] if len(F[k])>2)
    page(c['i']+'/',f'{c["n"]}, 먼저 할 일과 기한 | 물음길',f'{c["n"]}면 지금 무엇부터 해야 할까요? 먼저 할 일 {len(c["w"])}가지, 버리면 안 되는 증거, 기한, 돈 안 드는 상담 전화를 순서대로 알려 줍니다.',f'''<div class="ch"><div class="w"><p class="bc"><a href="/mureum/">물음길</a> <a href="/mureum/#{c["a"]}">{A[c["a"]]}</a></p><h1>{E(c["n"])}</h1></div></div>
<div class="w two"><div><section><h2>먼저 할 일</h2><ol class="do"{SV(c,"")}>{''.join(f'<li><label><input type="checkbox"><span>{E(x)}</span></label></li>' for x in c["w"])}</ol></section>{ded}<section><h2>버리지 말 것</h2><ul class="ev"{SV(c,"-e")}>{''.join(f'<li><label><input type="checkbox"><span>{E(x)}</span></label></li>' for x in c["e"])}</ul></section><section class="wn"><h2>조심할 것</h2><p>{E(c["t"])}</p></section></div>
<aside><section class="free"><h2>돈 안 드는 상담</h2>{''.join(tel(k) for k in c["f"])}{web}</section><section><h2>맡긴다면</h2><ul class="ps">{pros}</ul><a class="b" href="/mureum/ask/?c={c["i"]}">상담 요청서 쓰기</a></section></aside></div>
<div class="w rel"><h2>{A[c["a"]]}, 다른 일</h2><ul>{rel}</ul></div>''')
op=''.join(f'<optgroup label="{n}">'+''.join(f'<option value="{c["i"]}">{E(c["n"])}</option>' for c in C if c['a']==a)+'</optgroup>' for a,n in D['A'])
page('ask/','법률, 세무 상담 요청서 무료 작성 | 물음길','있었던 일을 칸에 적으면 변호사, 법무사, 세무사, 노무사 사무실에 보낼 상담 요청서 한 장이 됩니다. 비용을 같은 형식으로 답해 달라는 질문까지 들어갑니다.',f'''<div class="w fm"><h1>상담 요청서 쓰기</h1><p>적은 내용은 이 기기에만 남습니다. 보낼 곳은 직접 고릅니다. 주민등록번호와 계좌 비밀번호는 적지 마세요.</p>
<form id="ask" class="two"><div><label>겪은 일<select id="c"><option value="">고르세요</option>{op}</select></label><label>언제부터 있었던 일인가요<input id="when" maxlength="60" placeholder="예: 2026년 11월 3일부터"></label><label>무슨 일이 있었나요<textarea id="what" rows="6" maxlength="1500" placeholder="날짜 순서대로 짧게. 느낌보다 있었던 일을 적습니다."></textarea></label><label>손해 본 돈<input id="loss" maxlength="60" placeholder="예: 약 420만 원"></label><label>지금까지 한 일<textarea id="did" rows="3" maxlength="600" placeholder="예: 노동청에 진정을 냈고 12월 20일에 조사받음"></textarea></label><label>바라는 것<textarea id="want" rows="2" maxlength="400" placeholder="예: 밀린 월급을 받고 싶습니다"></textarea></label><label>다가오는 기한<input id="due" maxlength="60" placeholder="예: 2027년 1월 5일까지 답변서"></label><label>연락받을 방법<input id="how" maxlength="80" placeholder="예: 이 메일로 답장 부탁드립니다"></label></div>
<div class="out"><h2>보낼 글</h2><pre id="doc" tabindex="0"></pre><div class="bs"><button type="button" class="b" id="copy">글 복사</button><button type="button" class="b g" id="share">보내기</button><button type="button" class="b g" id="print">인쇄</button><button type="button" class="b g" id="clear">모두 지우기</button></div><p id="msg" role="status"></p></div></form>
<section class="nx"><h2>어디로 보낼까요?</h2><p id="who">겪은 일을 고르면 어떤 전문가가 맞는지 알려 드립니다.</p><p>상대편 사건을 이미 맡은 사무실일 수도 있습니다. 처음에는 요청서만 보내고, 증거 원본은 맡기기로 한 뒤에 건넵니다.</p></section></div>
<script>window.MP={json.dumps({c["i"]:c["p"] for c in C},ensure_ascii=False)};window.MT={json.dumps({c["i"]:[c["n"],c["f"]] for c in C},ensure_ascii=False)};window.MF={json.dumps({k:v[:2] for k,v in F.items()},ensure_ascii=False)}</script>''')
page('compare/','변호사, 세무사에게 받은 답 견주기 표 | 물음길','사무실 여러 곳에서 받은 비용과 범위를 직접 적어 나란히 봅니다. 착수금, 성공보수, 실비, 부가세를 더해 이겼을 때와 졌을 때 낼 돈을 셈합니다.','''<div class="w fm"><h1>받은 답 견주기</h1><p>직접 받은 답만 적습니다. 이 표는 이 기기에만 있고 다른 사람에게 보이지 않습니다. 적은 순서대로 놓이며, 싼 순서로 바꾸지 않습니다.</p>
<div id="cmp"></div><div class="bs"><button type="button" class="b" id="add">사무실 더하기</button><button type="button" class="b g" id="print">인쇄</button><button type="button" class="b g" id="clear">모두 지우기</button></div><p id="msg" role="status"></p>
<section class="nx"><h2>정하기 전에 물을 것 열 가지</h2><ol class="ten"><li>누가 직접 맡나요? 상담한 사람과 같은 사람인가요?</li><li>비용에 어디까지 들어 있나요? 1심만인가요, 항소도인가요?</li><li>성공보수는 무엇을 성공으로 보나요?</li><li>인지대, 송달료, 감정료는 누가 내나요?</li><li>부가세가 들어간 값인가요?</li><li>도중에 그만두면 얼마를 돌려받나요?</li><li>가장 나쁜 결과는 무엇인가요?</li><li>얼마나 걸리나요?</li><li>진행 상황을 언제, 어떻게 알려 주나요?</li><li>이 모든 것을 계약서에 적어 주나요?</li></ol><p>결과를 보장하거나 아는 판사가 있다고 말하는 곳은 피합니다. 형사 사건의 성공보수는 대법원이 무효로 본 적이 있으니 계약하기 전에 따져 묻습니다.</p></section></div>''')
page('office/','법률, 세무 사무실 등록 신청 | 물음길','변호사, 법무사, 회계사, 세무사, 계리사, 노무사, 손해사정사 사무실의 등록 신청을 받습니다. 잘하는 분야와 장점을 적으면 소개 칸 모습을 바로 볼 수 있습니다.',f'''<div class="w fm"><h1>사무실 등록 신청</h1><p>지금은 신청만 받습니다. 자격을 확인하고 법률 검토를 마친 뒤 소개 칸을 엽니다. 신청에는 돈이 들지 않습니다.</p>
<form id="of" class="two"><div><label>직종<select id="o1" required><option value="">고르세요</option>{''.join(f'<option>{n}</option>' for n,*_ in P)}<option>그 밖의 자격</option></select></label><label>사무실 이름<input id="o2" required maxlength="40"></label><label>대표 전문가 이름<input id="o3" required maxlength="20"></label><label>지역<input id="o4" required maxlength="30" placeholder="예: 서울 강남"></label><label>주로 하는 일<input id="o5" required maxlength="80" placeholder="예: 임금체불, 부당해고, 산재"></label><label>우리 사무실의 일하는 방식<textarea id="o6" rows="4" maxlength="300" placeholder="확인할 수 있는 사실만 적습니다. 예: 처음 상담부터 끝까지 같은 사람이 맡습니다."></textarea></label><label>상담 방법과 시간<input id="o7" maxlength="80" placeholder="예: 전화, 방문. 평일 9시부터 18시"></label><label>상담료<input id="o8" maxlength="40" placeholder="예: 30분 5만 원"></label><label>이메일<input id="o9" type="email" required maxlength="80" autocomplete="email"></label><label class="ck"><input type="checkbox" id="ok"><span>[필수] 등록 심사를 위해 위에 적은 내용을 받습니다. 심사가 끝난 뒤 1년 보관하고 지웁니다. 접수함은 GIP 구글 계정(국외 서버)에 있습니다. 동의하지 않으면 신청할 수 없습니다.</span></label><button class="b">등록 신청 보내기</button><p id="msg" role="status"></p></div>
<div><h2>소개 칸 미리보기</h2><div class="cd" id="pv"></div><p class="sm">적는 대로 바뀝니다. 아직 손님에게 보이지 않습니다.</p></div></form>
<section class="nx"><h2>물음길이 지키는 것</h2><ul class="ten"><li>사건을 소개하고 수수료를 받지 않습니다. 수임료를 나눠 받지도 않습니다.</li><li>변호사와 세무사의 수임료를 입찰에 부치거나 비교하거나 최저가로 내세우지 않습니다.</li><li>소개 칸은 열 때마다 무작위로 놓습니다. 돈을 더 냈다고 위에 올리지 않습니다.</li><li>별점, 승소율, 판검사와의 인연을 적지 않습니다.</li><li>자격 등록과 징계 여부를 협회 자료로 확인합니다. 확인되지 않으면 올리지 않습니다.</li><li>의뢰인이 쓴 요청서는 물음길이 받지 않습니다. 의뢰인이 고른 사무실에 직접 보냅니다.</li></ul></section></div>''')
S=R+'/sitemap.xml';s=open(S,encoding='utf8').read()
add=''.join(f'<url><loc>{H}{p}</loc><lastmod>2026-12-29</lastmod></url>' for p in ['','ask/','compare/','office/']+[c['i']+'/' for c in C] if f'<loc>{H}{p}</loc>' not in s)
if add:open(S,'w',encoding='utf8').write(s.replace('</urlset>',add+'\n</urlset>'))
print(len(C)+4,'화면')
