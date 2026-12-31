#!/usr/bin/env python3
"""지팍스 오르빗 불편 해소 창구(/minwon/). 사례는 cases.txt, 국기 줄과 십자판은 /global/ 에서 그대로 가져온다.
쓰는 법: python3 ops/minwon/build.py  그다음 ops/top100/apply.py --only minwon, q100.py --web --only minwon"""
import os,re,html,json,subprocess
R=os.path.abspath(os.path.dirname(__file__)+'/../..');O=R+'/minwon';H='https://www.gipax.kr/minwon/';E=html.escape;os.makedirs(O,exist_ok=True)
rd=lambda p:open(p,encoding='utf8').read()
A={'110':('국민콜 110','tel:110','정부 민원 안내'),'120':('지역번호와 120','tel:120','시도 민원 전화, 있는 지역만'),'126':('국세상담 126','tel:126','국세청'),'132':('법률구조공단 132','tel:132','법률 상담'),'1372':('소비자상담 1372','tel:1372','환불, 위약금'),'1577':('건강보험 1577-1000','tel:15771000','국민건강보험공단'),
'epeople':('국민신문고','https://www.epeople.go.kr/','민원을 글로 내는 곳'),'acrc':('국민권익위원회','https://www.acrc.go.kr/','고충민원'),'gov24':('정부24','https://www.gov.kr/','증명서와 신청'),'open':('정보공개포털','https://www.open.go.kr/','자료 청구'),'simpan':('온라인 행정심판','https://www.simpan.go.kr/','거절을 다툴 때'),'safety':('안전신문고','https://www.safetyreport.go.kr/','사진으로 신고'),'alio':('알리오','https://www.alio.go.kr/','공공기관 담당과 자료'),'pqi':('민간자격정보서비스','https://www.pqi.or.kr/','등록된 자격인지 확인')}
G=[];
for l in rd(os.path.dirname(os.path.abspath(__file__))+'/cases.txt').splitlines():
    if l.startswith('#') or not l.strip():continue
    if l[0]=='@':a=l[1:].split('|');G.append(dict(n=a[0],s=a[1],h=a[2],d=a[3],c=[]))
    else:q,w,d,k,t,u=l.split('|');G[-1]['c'].append((q,w,d.split('/'),k.split(),t,u))
N=sum(len(g['c']) for g in G);g_=rd(R+'/global/index.html')
LG={'jp':'ja','vn':'vi','id':'id','in':'hi','th':'th','sg':'en','tw':'zh-TW','hk':'zh-TW','au':'en','gb':'en','de':'de','fr':'fr','it':'it','es':'es','ch':'de','ca':'en','br':'pt','mx':'es','ae':'ar','sa':'ar','za':'en','us':'en','cn':'zh-CN'}
fl=[];
for m in re.finditer(r'<a href="/global/(\w*)/?" lang="([^"]+)" title="([^"]+)"[^>]*><i class="fl" style="(--i:\d+)">',g_[g_.find('<nav class="fb"'):g_.find('</nav>',g_.find('<nav class="fb"'))]):
    c,l,t,i=m.groups();fl.append(f'<button type="button" data-gtl="{LG.get(c,"ko")}" data-c="{c or "kr"}" lang="{l}" title="{t}" aria-label="{t}"><i class="fl" style="{i}"></i></button>')
assert len(fl)==24,len(fl)
i=g_.find('<div class="bw"><div id="bd">');bd=g_[i:g_.find('</section></div></div>',i)+len('</section></div></div>')]
dl=re.search(r'<datalist id="xl">.*?</datalist>',g_,re.S)[0];xd=g_[g_.find('<dialog id="xd"'):];xd=xd[:xd.find('</dialog>')+9]
assert bd.count('data-i=')==200,bd.count('data-i=')
CJ=json.load(open(R+'/global/cross.json'))['h']
def nm(k):
    n=next(j for j,x in enumerate(CJ) if x[0]==k);return n,CJ[n]
def tile(k,cl,s):
    n,x=nm(k);return f'<a class="{cl}" href="{x[2]}"><i style="--x:{n%15};--y:{n//15}"></i><b>{E(k)}</b><span>{s}</span></a>'
mini='<div class="mx">'+tile('국민 불편 다풀어','u','생활 불편 500가지')+tile('공공기관 다풀어','l','기관과 거래하는 회사')+f'<div class="m"><img src="/gipax-mark-w.svg?v=2" alt="" width="54" height="54"><b>지팍스 오르빗 창구</b><span>지금 보는 곳</span></div>'+tile('우리 동네 앱','r','자치단체와 주민')+tile('사회보장 다풀어','d','연금, 보험, 급여')+'</div>'
def ask(k):
    n,u,d=A[k];t=u.startswith('tel');return f'<a class="ak{" t" if t else ""}" href="{u}"'+('' if t else ' target="_blank" rel="noopener"')+f'><b>{n}</b><span>{d}</span></a>'
def box(g,j,c):
    q,w,d,k,t,u=c;no=f'{g["n"]}-{j:02d}';more=''
    if u:a,b=u.split(' ',1);more=f'<a class="mo" href="{a}">{E(b)}</a>'
    return f'<details class="c" id="c{g["n"]}{j:02d}" data-k="{E(q+w+" ".join(d))}"><summary><span class="no">{no}</span><strong>{E(q)}</strong></summary><div class="in"><p class="wy">{E(w)}</p><div><h3>오늘 할 일</h3><ol>'+''.join(f'<li>{E(x)}</li>' for x in d)+f'</ol></div><div><h3>물어볼 곳</h3><p class="as">'+(''.join(map(ask,k)) or '그 단체의 사무국에 먼저 물어보세요.')+f'</p>{more}</div><p class="ac"><button type="button" class="b" data-t="{t}" data-n="{no}" data-q="{E(q)}">이 일로 글 쓰기</button></p></div></details>'
sec=''.join(f'<section class="ct" id="g{g["n"]}" aria-labelledby="h{g["n"]}"><div class="w"><div class="sg"><b aria-hidden="true">{g["n"]}</b><div><h2 id="h{g["n"]}">{g["h"]}</h2><p>{g["d"]} {len(g["c"])}가지</p></div></div><div class="bx">'+''.join(box(g,j,c) for j,c in enumerate(g['c'],1))+'</div></div></section>' for g in G)
win=''.join(f'<a href="#g{g["n"]}"><b>{g["n"]}</b><span><strong>{g["s"]}</strong>{g["d"]}</span></a>' for g in G)
# 로고 옆 하얀 띠: 1번과 2번 창구의 사례 24가지. 첫 화면(home_ci.py)도 이 조각을 쓴다
RL=[(g,j,c) for g in G[:2] for j,c in enumerate(g['c'],1)]
ROLL='<div class="gxr" role="region" aria-label="정부와 자치단체 민원 불편 사례"><ul>'+''.join(f'<li{" class=on" if n==0 else ""}><a href="/minwon/#c{g["n"]}{j:02d}"><b>{g["s"]}</b><span>{E(c[0])}</span></a></li>' for n,(g,j,c) in enumerate(RL))+'</ul><button type="button" hidden aria-label="사례 멈추기"><i></i></button></div>'
assert len(RL)==24;open(os.path.dirname(os.path.abspath(__file__))+'/roll.html','w',encoding='utf8').write(ROLL)
T='지팍스 GIPAX 불편 해소 창구 | 정부, 자치단체, 협회, 공기업 민원';D=f'정부, 자치단체, 단체와 협회, 공기업 민원이 막힐 때 불편 {N}가지의 오늘 할 일, 물어볼 곳, 보낼 글을 알려 드립니다. 24개국 말로 바뀌고 가입이 없습니다.'
FQ=[('지팍스는 정부 기관인가요?','아닙니다. 지팍스는 민간 회사입니다. 민원을 받거나 처리하는 곳은 각 기관이고, 지팍스는 어디에 무엇을 말할지 정리해 드립니다.'),('민원을 대신 내 주나요?','대신 써서 내거나 결과를 약속하지 않습니다. 글은 직접 고쳐서 직접 내세요. 서류를 맡겨야 하는 일이면 행정사나 변호사에게 물어보세요.'),('쓴 내용이 남나요?','글 쓰기 칸에 적은 것은 이 화면 안에서만 쓰고 지팍스로 보내지 않습니다. 창을 닫으면 사라집니다.'),('다른 나라 말로도 볼 수 있나요?','맨 위 국기를 누르면 화면이 그 나라 말로 바뀝니다. 기계 번역이라 틀릴 수 있으니 날짜와 돈은 한국어로 다시 확인하세요.')]
body=f'''<nav class="fb notranslate" translate="no" aria-label="24개국 언어, 24 countries" dir="ltr"><div>{"".join(fl)}</div></nav>
<header><div class="w"><a class="lg notranslate" translate="no" href="/minwon/"><img src="/gipax-h.svg?v=2" alt="GIPAX ORBIT 지팍스 오르빗 불편 해소 창구" width="236" height="66"></a>{ROLL}<nav aria-label="주요 메뉴"><a href="#write">글 쓰기</a><a href="#day">날짜 보기</a><a href="#link">200홈</a></nav></div></header>
<main id="main"><div class="hero"><div class="w"><div class="hd"><p class="sl">막힌 자리에서 다음 한 걸음</p><h1>어디서 막히셨나요?</h1><p>불편 {N}가지마다 오늘 할 일, 물어볼 곳, 보낼 글이 있습니다.</p><label class="q" for="q">겪은 일로 찾기<input id="q" type="search" autocomplete="off" placeholder="예: 답이 안 와요"></label><p id="qn" role="status"></p></div><nav class="win" aria-label="창구 고르기">{win}</nav></div></div>
<p class="nt"><span class="w">지팍스(GIPAX)는 민간 회사이며 정부 기관이 아닙니다. 민원은 각 기관이 받고 처리합니다.</span></p>
<div class="tb0"><div class="w" role="group" aria-label="창구 골라 보기"><button type="button" data-g="" aria-pressed="true">모두 보기</button>{"".join(f'<button type="button" data-g="g{g["n"]}" aria-pressed="false">{g["n"]} {g["s"]}</button>' for g in G)}</div></div>
{sec}
<section class="wr" id="write" aria-labelledby="hw"><div class="w"><div><h2 id="hw">국민 불편 사항, 해당 기관에 보낼 글 쓰기</h2><p>칸을 채우면 글이 바로 바뀝니다. 적은 내용은 지팍스로 보내지 않습니다.</p><form id="f" onsubmit="return false"><label for="ft">어떤 글인가요<select id="ft"></select></label><label for="fo">기관이나 단체 이름<input id="fo" autocomplete="off" placeholder="예: ○○구청 건축과"></label><label for="fd">그 일이 있던 날<input id="fd" type="date"></label><label for="fn">접수번호 (있으면)<input id="fn" autocomplete="off"></label><label class="l2" for="fw">겪은 일<textarea id="fw" rows="4" placeholder="언제, 어디서, 무슨 말을 들었는지 적어 주세요"></textarea></label><label class="l2" for="fy">답을 받을 날<input id="fy" type="date"></label></form></div><div class="pp"><output id="out" for="ft fo fd fn fw fy"></output><p class="ac"><button type="button" class="b" id="cp">글 복사하기</button><a class="b o" href="https://www.epeople.go.kr/" target="_blank" rel="noopener">국민신문고 열기</a></p><p id="cs" role="status"></p><p class="sm">주민등록번호와 계좌번호는 적지 마세요. 필요한 기관이 따로 받습니다.</p></div></div></section>
<section class="dy" id="day" aria-labelledby="hd2"><div class="w"><div><h2 id="hd2">다툴 수 있는 마지막 날</h2><p>통지를 받은 날을 넣으세요. 날짜가 남았어도 며칠 먼저 내는 것이 안전합니다.</p><label for="dd">통지를 받은 날<input type="date" id="dd"></label></div><div class="tb"><table><caption class="vh">통지를 받은 날부터 세는 마지막 날</caption><thead><tr><th scope="col">무엇을</th><th scope="col">기간</th><th scope="col">마지막 날</th></tr></thead><tbody><tr><th scope="row">정보공개 비공개에 이의신청</th><td>30일</td><td data-d="30">날짜를 넣으세요</td></tr><tr><th scope="row">민원 거절에 이의신청</th><td>60일</td><td data-d="60">날짜를 넣으세요</td></tr><tr><th scope="row">과태료에 이의</th><td>60일</td><td data-d="60">날짜를 넣으세요</td></tr><tr><th scope="row">행정심판, 지방세와 건강보험 이의신청</th><td>90일</td><td data-d="90">날짜를 넣으세요</td></tr></tbody></table><p class="sm">받은 다음 날부터 셉니다. 기관이 다른 기간을 알렸거나 법에 따로 정한 일은 통지서를 따르세요. 근거: 공공기관의 정보공개에 관한 법률 제18조, 민원 처리에 관한 법률 제35조, 질서위반행위규제법 제20조, 행정심판법 제27조, 지방세기본법 제90조와 제91조, 국민건강보험법 제87조. 2026년 12월 29일 확인.</p></div></div></section>
<section class="cl" aria-labelledby="hc"><div class="w"><div><h2 id="hc">여기 없는 불편이면 알려 주세요</h2><p>같은 불편이 또 들어오면 창구에 박스를 더합니다. 이름과 주민등록번호는 적지 않아도 됩니다.</p></div><p><a class="b" href="tel:027832999">02-783-2999</a><a class="b o" href="mailto:news@dailypress.co.kr?subject=%EC%A7%80%ED%8C%8D%EC%8A%A4%20%EC%B0%BD%EA%B5%AC%EC%97%90%20%EC%97%86%EB%8A%94%20%EB%B6%88%ED%8E%B8">메일로 보내기</a></p></div></section>
<section class="nx" aria-labelledby="hx"><div class="w"><div><h2 id="hx">창구 옆 다른 문</h2><p>민원이 아니라 일 자체가 불편할 때 이어서 볼 네 곳입니다.</p><p><a class="mo" href="/fix/">가게와 회사의 불편 88가지</a><a class="mo" href="/price/">상품과 값 모두 보기</a></p></div>{mini}</div></section>
<section class="k" id="link" aria-labelledby="hl"><div class="w"><h2 id="hl">GIPAX ORBIT 200개 홈에서 여러분의 불편을 도와드립니다</h2><p>칸을 누르면 그 홈과 함께 쓰는 위, 아래, 왼쪽, 오른쪽 홈이 십자로 열리고 상품과 값도 나옵니다.</p><label class="q" for="xq">홈 이름으로 찾기<input id="xq" type="search" list="xl" autocomplete="off" placeholder="예: 보조24"></label>{dl}<p id="xs" role="status" class="asx"></p>{bd}</div></section>
<section class="ci" aria-labelledby="hm"><div class="w"><img src="/gipax-ci.svg?v=2" alt="지팍스 오르빗 로고" width="600" height="690" loading="lazy"><div><h2 id="hm">가운데 G와 도는 고리</h2><dl><dt>붉은 점</dt><dd>모든 일이 시작하는 중심입니다. 막힌 곳을 여기에서 묻습니다.</dd><dt>엇갈려 도는 고리</dt><dd>묻는 사람과 답하는 사람이 끊기지 않고 이어집니다.</dd><dt>고리 위의 점</dt><dd>나라와 기관, 회사, 가게입니다. 언제든 더할 수 있습니다.</dd><dt>이름</dt><dd>GIP에 AI 전환을 뜻하는 AX를 더한 GIPAX, 그리고 궤도를 뜻하는 오르빗입니다.</dd></dl></div></div></section>
<section class="fq" aria-labelledby="hq"><div class="w"><h2 id="hq">자주 묻는 것</h2>{"".join(f"<details><summary>{a}</summary><p>{b}</p></details>" for a,b in FQ)}</div></section></main>{xd}
<footer><div class="w"><p class="fl0"><img src="/gipax-mark-w.svg?v=2" alt="" width="44" height="44" loading="lazy"><b>막힌 자리에서 다음 한 걸음</b></p><p>일반 안내이며 법률 자문이 아닙니다. 법과 기간은 바뀔 수 있으니 통지서와 담당 기관에서 다시 확인하세요. 지팍스는 특정 기관과 제휴하지 않았습니다.</p><p>운영 지팍스(GIPAX), 대표 조광진, 사업자등록번호 882-01-04477, 통신판매업 신고번호 제2026-서울강남-07366호. 서울 강남구 봉은사로 317, 2층 2426호.</p><p class="ln"><a href="tel:027833114">02-783-3114</a><a href="mailto:news@dailypress.co.kr">news@dailypress.co.kr</a><a href="/#privacy">개인정보처리방침</a><a href="/#terms">이용약관</a><a href="https://www.law.go.kr/" target="_blank" rel="noopener">국가법령정보센터</a><a href="/">지팍스 오르빗 첫 화면</a></p></div></footer>'''
ld=json.dumps({"@context":"https://schema.org","@type":"FAQPage","mainEntity":[{"@type":"Question","name":a,"acceptedAnswer":{"@type":"Answer","text":b}} for a,b in FQ]},ensure_ascii=False)
page=f'''<!doctype html><html lang="ko"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>{T}</title><meta name="description" content="{D}"><link rel="canonical" href="{H}"><meta property="og:title" content="{T}"><meta property="og:description" content="{D}"><meta property="og:image" content="{H}og.png"><meta property="og:url" content="{H}"><meta property="og:type" content="website"><meta property="og:locale" content="ko_KR"><meta name="twitter:card" content="summary_large_image"><meta name="theme-color" content="#0c1f41"><link rel="icon" type="image/svg+xml" href="/brand/orbit/mark-small.svg"><link rel="apple-touch-icon" href="/gipax-ci-192.png?v=2"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin><link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Hahmlet:wght@600;700&family=IBM+Plex+Sans+KR:wght@400;600;700&display=swap"><link rel="stylesheet" href="/minwon/roll.css?v=2"><link rel="stylesheet" href="/minwon/s.css?v=7"><script type="application/ld+json">{ld}</script></head><body><a class="sk" href="#main">본문 바로가기</a>
{body}
<script src="https://baroapp.kr/shared/gip-tr.js?v=1" defer></script><script src="/minwon/a.js?v=3" defer></script><script src="/minwon/roll.js?v=2" defer></script><script src="/global/cross.js?v=1" defer></script><script src="https://baroapp.kr/shared/gip-stat.js?v=1" defer></script><script src="https://baroapp.kr/shared/gip-bug.js?v=6" data-gip-bug="lite" data-gip-set="guard" defer></script></body></html>'''
open(O+'/index.html','w',encoding='utf8').write(page)
S=R+'/sitemap.xml';s=rd(S)
if H not in s:open(S,'w',encoding='utf8').write(s.replace('</urlset>',f'<url><loc>{H}</loc><lastmod>2026-12-29</lastmod></url>\n</urlset>'))
print(N,len(page))
