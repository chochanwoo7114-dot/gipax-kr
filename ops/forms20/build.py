import json,subprocess,html,re
E=html.escape;R='/home/claude/gipax-kr/';W=R+'forms/write/'
D=json.loads(subprocess.check_output(['node','-e',"global.window=global;require('"+W+"defs.js');console.log(JSON.stringify(FD.map(x=>({id:x.id,n:x.n,g:x.g,p:x.p}))))"]))
C='?v=3'
NX={'loan':[('/baddon/','받을돈 지킴이','갚는 날을 놓치지 않게 장부에 적고 독촉 문자를 만듭니다'),('/hellawyer/','헬로법','돈을 빌려줄 때 알아야 할 생활법률을 봅니다')],
'demand':[('/baddon/','받을돈 지킴이','권리가 사라지는 날을 계산하고 받을 돈을 관리합니다'),('/hellawyer/','헬로법','편지를 보낸 뒤의 절차를 확인합니다')],
'deposit':[('/hellawyer/','헬로법','임차권등기와 소송 절차를 확인합니다'),('/jeonse/','전세 안심 점검','다음 집은 계약 전에 보증금이 안전한지 봅니다')],
'moveout':[('/jeonse/','전세 안심 점검','새 집 계약 전에 보증금이 안전한지 봅니다'),('/precheck/','입주 점검 도우미','새 집의 흠을 빠짐없이 찾습니다')],
'interior':[('/safehome/','집 고쳐 살기','부모님 집을 안전하게 고칠 곳을 찾습니다'),('/precheck/','입주 점검 도우미','공사가 끝난 뒤 흠을 찾아 기록합니다')],
'quote':[('/unitcost/','원가·납품단가 연동','이 값에 팔면 얼마 남는지 계산합니다'),('/margin/','남는장사','오른 원가를 단가에 반영합니다')],
'statement':[('/invoice/','대금 흐름 관리','받을 돈과 줄 돈의 날짜를 맞춥니다'),('/baddon/','받을돈 지킴이','쌓인 외상을 장부로 관리합니다')],
'invoice':[('/cashflow/','13주 자금표','이 돈이 늦으면 통장이 언제 비는지 봅니다'),('/baddon/','받을돈 지킴이','입금이 늦을 때 독촉 문자를 만듭니다')],
'receipt':[('/tax/','세무도움','받은 돈을 어떻게 신고하는지 봅니다'),('/docvault/','서류 보관 기한','이 확인서를 언제까지 둘지 봅니다')],
'freelance':[('/tax/','세무도움','3.3% 뗀 돈의 신고를 준비합니다'),('/subcontract/','하도급 계약 안심표','대금이 늦지 않게 조건을 점검합니다')],
'partner':[('/tax/','세무도움','함께 하는 장사의 세금을 준비합니다'),('/bizcredit/','사업자 신용 키우기','시작부터 신용을 지키는 순서를 봅니다')],
'resign':[('/severance/','퇴직금 미리보기','세금을 떼고 받을 퇴직금을 계산합니다'),('/rejob/','다시 일터','실업급여부터 다음 일까지 순서를 봅니다')],
'cert':[('/insa/','인사도움','직원 서류와 노무 일을 챙깁니다'),('/docvault/','서류 보관 기한','직원 서류를 언제까지 둘지 봅니다')],
'incident':[('/safety/','안전도움','같은 일이 생기지 않게 위험을 점검합니다'),('/insa/','인사도움','직원 서류와 노무 일을 챙깁니다')],
'minutes':[('/boss/','사장님 하루','장부와 직원 시간, 서류를 한곳에서 봅니다'),('/docvault/','서류 보관 기한','회의 서류를 언제까지 둘지 봅니다')],
'privacy':[('/entrust/','개인정보 위탁 점검','택배와 문자 업체에 넘기는 정보를 점검합니다'),('/docvault/','서류 보관 기한','동의서를 언제까지 둘지 봅니다')],
'nda':[('/insa/','인사도움','직원 서류와 노무 일을 챙깁니다'),('/subcontract/','하도급 계약 안심표','함께 일할 업체와의 조건을 점검합니다')],
'proxy':[('/hellawyer/','헬로법','대신 맡길 때 알아야 할 법을 봅니다'),('/library/','GIP 자료실','다른 양식도 무료로 받습니다')],
'settle':[('/hellawyer/','헬로법','합의 전에 알아야 할 법을 봅니다'),('/library/','GIP 자료실','다른 양식도 무료로 받습니다')],
'usedsale':[('/usedmachine/','중고 설비·유휴 장비','중고 설비를 사고팔 때 값을 따져 봅니다'),('/hellawyer/','헬로법','거래가 틀어졌을 때 할 일을 봅니다')]}
AL=open(R+'ops/h5000/all_src.txt').read()
def mk(u):
    import os
    if u=='/homes/': return '/homes/icon.svg'
    m=re.search(r'href="https://www\.gipax\.kr'+re.escape(u)+r'"[^>]*>\s*(?:<span[^>]*>\s*)*<img[^>]*src="([^"]+)"',AL)
    return ('/all/'+m[1] if m and not m[1].startswith(('/','http')) else m[1] if m else None) or next(u+z for z in('mark.svg','mark-192.png','mark.png') if os.path.exists(R+u[1:]+z))
def nx(i): return '<section class="nx no" id="nx"><div class="w"><h2>다음에 필요한 일</h2><ul>'+''.join(f'<li><a href="{u}"><img src="{mk(u)}" alt="" width="56" height="56"><span><b>{E(n)}</b>{E(d)}</span></a></li>' for u,n,d in NX[i])+'</ul></div></section>'

def page(path,t,d,body,js=''):
    u='https://www.gipax.kr/forms/write/'+path
    import os;os.makedirs(W+path,exist_ok=True)
    ld=json.dumps({"@context":"https://schema.org","@type":"WebApplication","name":t,"url":u,"description":d,"inLanguage":"ko","applicationCategory":"BusinessApplication","operatingSystem":"Web","offers":{"@type":"Offer","price":"0","priceCurrency":"KRW"}},ensure_ascii=False)
    open(W+path+'index.html','w').write(f'''<!DOCTYPE html><html lang="ko"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>{E(t)} | 서식 + 양식 백화점</title><meta name="description" content="{E(d)}"><link rel="canonical" href="{u}"><meta property="og:title" content="{E(t)}"><meta property="og:description" content="{E(d)}"><meta property="og:url" content="{u}"><meta property="og:image" content="https://www.gipax.kr/forms/og.png?v=2"><meta name="theme-color" content="#1a2257"><link rel="icon" href="/forms/mark.png"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin><link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Noto+Serif+KR:wght@900&family=Noto+Sans+KR:wght@400;500;700&display=swap"><link rel="stylesheet" href="/forms/write/style.css{C}"><script type="application/ld+json">{ld}</script></head>{body}<footer><div class="w"><p>서식은 참고용 일반 정보이며 법률·세무·노무 자문이 아닙니다. 금액이 크거나 다툼이 있으면 전문가에게 확인하세요. 법률 상담은 대한법률구조공단 132입니다. 기준일 2026년 12월 24일.</p><p>서식의 저작권은 국회일보사에 있습니다. 임의로 도용하면 저작권 위반으로 처벌받을 수 있습니다. 완성한 문서는 자유롭게 쓰세요.</p><p>판매·운영 지팍스(GIPAX), 대표 조광진 <a href="tel:027833114">02-783-3114</a> <a href="https://www.gipax.kr/#privacy">개인정보처리방침</a> <a href="https://www.gipax.kr/#terms">이용약관</a></p></div></footer>{js}<script src="https://baroapp.kr/shared/gip-stat.js?v=1" defer></script><script src="https://baroapp.kr/shared/gip-bug.js?v=6" data-gip-bug="lite" data-gip-set="guard" defer></script></body></html>''')
H='<header><div class="w"><a class="br" href="/forms/"><img src="/forms/mark.png" alt="" width="40" height="40">서식 + 양식 백화점</a><nav><a href="/forms/write/">채우면 완성되는 서식</a><a href="/forms/#floor">층별 보기</a><a href="/homes/">GIP-슈퍼 앱</a></nav></div></header>'
# 데일리머니 독자용 이달의 묶음. 달이 바뀌면 다시 고른다
RD='''<section class="tint" id="reader" aria-labelledby="reader-h"><div class="w"><h2 id="reader-h">데일리머니 독자와 함께 쓰는 1월 서식 묶음</h2><p>새해 첫 달에 자주 쓰는 다섯 가지를 골랐습니다. 독자가 아니어도 쓸 수 있습니다.</p><ul class="ls"><li><a href="/forms/write/statement/"><b>12월 거래를 맞춰 볼 때: 거래명세서</b>부가세 신고 마감인 1월 25일 전에 거래처와 금액이 같은지 확인하세요.</a></li><li><a href="/forms/write/invoice/"><b>지난해 못 받은 돈이 있을 때: 대금 청구서</b>금액과 받을 날짜, 계좌를 한 장에 적어 보냅니다.</a></li><li><a href="/forms/write/quote/"><b>새해 값을 다시 알릴 때: 견적서</b>견적이 언제까지 유효한지도 함께 적으세요.</a></li><li><a href="/forms/write/moveout/"><b>3월에 전세나 월세 계약이 끝날 때: 통보 글</b>계약이 끝나기 두 달 전까지 알려야 하므로 1월에 날짜부터 확인하세요.</a></li><li><a href="/forms/write/loan/"><b>가족이나 친구에게 돈을 빌려줄 때: 차용증</b>갚을 날과 이자를 적고 두 사람이 한 부씩 가집니다.</a></li></ul><p>데일리머니와 지팍스는 모두 GIP에 속한 곳이라 자사 안내입니다. 2026년 12월 31일에 골랐습니다.</p></div></section>'''
G=['돈','집','장사','직장','생활']
ls=''.join(f'<h2>{g}</h2><ul class="ls">'+''.join(f'<li><a href="/forms/write/{x["id"]}/"><b>{E(x["n"])}</b>{E(x["p"])}</a></li>' for x in D if x['g']==g)+'</ul>' for g in G)
page('','채우면 완성되는 서식 20종','빈칸만 채우면 글이 완성되고, 빠진 곳과 법에 어긋나는 곳을 짚어 줍니다. 워드, 인쇄, 카카오톡 글로 받습니다. 무료이고 가입하지 않습니다.',f'''<body>{H}<main><div class="hd"><div class="w"><h1>채우면 완성되는 서식 {len(D)}종</h1><p>빈칸만 채우세요. 빠진 곳과 위험한 곳을 짚어 드리고, 워드 파일과 카카오톡으로 보낼 글까지 만들어 드립니다.</p></div></div>{RD}<section><div class="w">{ls}<p>20종 모두 계속 무료이고 가입하지 않습니다. 적은 내용은 이 기기에만 남습니다.</p></div></section><section class="nx"><div class="w"><h2>서식 다음 일은 GIP 홈에서</h2><ul>{''.join(f'<li><a href="{u}"><img src="{mk(u)}" alt="" width="56" height="56"><span><b>{n}</b>{d}</span></a></li>' for u,n,d in [('/baddon/','받을돈 지킴이','받을 돈을 장부로 관리합니다'),('/hellawyer/','헬로법','생활법률을 확인합니다'),('/insa/','인사도움','직원 서류와 노무를 챙깁니다'),('/homes/','GIP-슈퍼 앱','필요한 일을 넣으면 맞는 홈을 찾습니다')])}</ul></div></section></main>''')
for x in D:
    ot=[y for y in D if y['g']==x['g'] and y['id']!=x['id']];ot=(ot+[y for y in D if y['g']!=x['g']])[:4]
    page(x['id']+'/',x['n']+' 무료로 쓰기',x['p']+' 워드 파일과 카카오톡 글로 받습니다. 가입하지 않습니다.',f'''<body data-f="{x["id"]}">{H}<main><div class="hd"><div class="w"><h1>{E(x["n"])}</h1><p>{E(x["p"])}</p></div></div><div class="w g2"><div class="no"><div class="mt"><b id="mt" role="status"></b><progress id="bar" value="0" max="1" aria-label="채운 칸"></progress><div id="ms"></div></div><div class="rw"><button class="btn y" type="button" id="ex">예시로 채워 보기</button><button class="btn o" type="button" id="cl">모두 지우기</button></div><form id="fm" autocomplete="off"></form><p><small>이 서식은 계속 무료입니다. 적은 내용은 이 기기에만 남고 어디에도 보내지 않습니다. 이름과 주소는 다른 서식에도 채워집니다. 함께 쓰는 기기라면 끝나고 모두 지우세요.</small></p></div>
<div><div class="no" id="ckw"><h2>점검 결과</h2><ul id="ck"></ul></div><dl class="no" id="nu"></dl><article id="pp" aria-label="완성된 문서"></article><div class="rw no"><button class="btn" type="button" id="wd">워드 파일 받기</button><button class="btn o" type="button" id="pr">인쇄·PDF 저장</button></div><div class="kk no"><h2>카카오톡·문자로 보낼 글</h2><pre id="kk" tabindex="0"></pre><div class="rw"><button class="btn o" type="button" id="cp">글 복사</button></div></div><p id="msg" class="no" role="status"></p></div></div>
{nx(x["id"])}<section class="tint no"><div class="w"><h2>이어서 쓰는 서식</h2><ul class="ls">{''.join(f'<li><a href="/forms/write/{y["id"]}/"><b>{E(y["n"])}</b>{E(y["p"])}</a></li>' for y in ot)}</ul></div></section></main>''',f'<script src="/forms/write/docx.js{C}"></script><script src="/forms/write/defs.js{C}"></script><script src="/forms/write/write.js{C}"></script>')
# 백화점 첫 화면과 자료실, 사이트맵에 연결
p=R+'forms/index.html';t=open(p).read()
if '/forms/write/' not in t:
    a='<ul class="fp"><li><img src="/welfare/mark.png"';assert t.count(a)==1
    t=t.replace(a,'<ul class="fp"><li><img src="/forms/mark.png" alt="" width="64" height="64"><div><h3>채우면 완성되는 서식 20종</h3><p>차용증, 내용증명, 견적서, 공사 계약서까지. 빈칸만 채우면 빠진 곳과 위험한 곳을 짚어 주고 워드와 카카오톡 글로 만들어 줍니다.</p><a class="btn" href="/forms/write/">무료로 쓰기</a></div></li><li><img src="/welfare/mark.png"')
    t=t.replace('가입 없이 바로 내려받습니다. 압축을 풀고 ‘먼저읽어주세요’ 파일부터 보세요.','가입 없이 바로 씁니다. 내려받는 프로그램은 압축을 풀고 ‘먼저읽어주세요’ 파일부터 보세요.').replace('무료 프로그램 2가지','무료 프로그램 3가지').replace('<td>102개</td>','<td>103개</td>')
    h=re.search(r'<header>.*?<nav[^>]*>',t,re.S);t=t[:h.end()]+'<a href="/forms/write/">채우면 완성</a>'+t[h.end():]
    open(p,'w').write(t)
p=R+'library/index.html';t=open(p).read()
if '/forms/write/' not in t:
    h=re.search(r'<nav[^>]*>',t);t=t[:h.end()]+'<a href="/forms/write/">채우면 완성</a>'+t[h.end():];open(p,'w').write(t)
p=R+'sitemap.xml';t=open(p).read()
if 'forms/write/' not in t: open(p,'w').write(t.replace('</urlset>',''.join(f'<url><loc>https://www.gipax.kr/forms/write/{i}</loc></url>' for i in ['']+[x['id']+'/' for x in D])+'</urlset>'))
print(len(D))
