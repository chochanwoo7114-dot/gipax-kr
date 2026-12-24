import json,subprocess,html,re
E=html.escape;R='/home/claude/gipax-kr/';W=R+'forms/write/'
D=json.loads(subprocess.check_output(['node','-e',"global.window=global;require('"+W+"defs.js');console.log(JSON.stringify(FD.map(x=>({id:x.id,n:x.n,g:x.g,p:x.p}))))"]))
C='?v=2'
def page(path,t,d,body,js=''):
    u='https://www.gipax.kr/forms/write/'+path
    import os;os.makedirs(W+path,exist_ok=True)
    ld=json.dumps({"@context":"https://schema.org","@type":"WebApplication","name":t,"url":u,"description":d,"inLanguage":"ko","applicationCategory":"BusinessApplication","operatingSystem":"Web","offers":{"@type":"Offer","price":"0","priceCurrency":"KRW"}},ensure_ascii=False)
    open(W+path+'index.html','w').write(f'''<!DOCTYPE html><html lang="ko"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>{E(t)} | 서식 + 양식 백화점</title><meta name="description" content="{E(d)}"><link rel="canonical" href="{u}"><meta property="og:title" content="{E(t)}"><meta property="og:description" content="{E(d)}"><meta property="og:url" content="{u}"><meta property="og:image" content="https://www.gipax.kr/forms/og.png?v=2"><meta name="theme-color" content="#1a2257"><link rel="icon" href="/forms/mark.png"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin><link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Noto+Serif+KR:wght@900&family=Noto+Sans+KR:wght@400;500;700&display=swap"><link rel="stylesheet" href="/forms/write/style.css{C}"><script type="application/ld+json">{ld}</script></head>{body}<footer><div class="w"><p>서식은 참고용 일반 정보이며 법률·세무·노무 자문이 아닙니다. 금액이 크거나 다툼이 있으면 전문가에게 확인하세요. 법률 상담은 대한법률구조공단 132입니다. 기준일 2026년 12월 24일.</p><p>서식의 저작권은 국회일보사에 있습니다. 임의로 도용하면 저작권 위반으로 처벌받을 수 있습니다. 완성한 문서는 자유롭게 쓰세요.</p><p>운영 국회일보사, 판매자 지팍스(GIPAX) <a href="tel:027833114">02-783-3114</a> <a href="https://www.gipax.kr/#privacy">개인정보처리방침</a> <a href="https://www.gipax.kr/#terms">이용약관</a></p></div></footer>{js}</body></html>''')
H='<header><div class="w"><a class="br" href="/forms/"><img src="/forms/mark.png" alt="" width="40" height="40">서식 + 양식 백화점</a><nav><a href="/forms/write/">채우면 완성되는 서식</a><a href="/forms/#floor">층별 보기</a><a href="/homes/">GIP 슈퍼 홈</a></nav></div></header>'
G=['돈','집','장사','직장','생활']
ls=''.join(f'<h2>{g}</h2><ul class="ls">'+''.join(f'<li><a href="/forms/write/{x["id"]}/"><b>{E(x["n"])}</b>{E(x["p"])}</a></li>' for x in D if x['g']==g)+'</ul>' for g in G)
page('','채우면 완성되는 서식 20종','빈칸만 채우면 글이 완성되고, 빠진 곳과 법에 어긋나는 곳을 짚어 줍니다. 워드, 인쇄, 카카오톡 글로 받습니다. 무료이고 가입하지 않습니다.',f'''<body>{H}<main><div class="hd"><div class="w"><h1>채우면 완성되는 서식 {len(D)}종</h1><p>빈칸만 채우세요. 빠진 곳과 위험한 곳을 짚어 드리고, 워드 파일과 카카오톡으로 보낼 글까지 만들어 드립니다.</p></div></div><section><div class="w">{ls}<p>20종 모두 계속 무료이고 가입하지 않습니다. 적은 내용은 이 기기에만 남습니다.</p></div></section></main>''')
for x in D:
    ot=[y for y in D if y['g']==x['g'] and y['id']!=x['id']];ot=(ot+[y for y in D if y['g']!=x['g']])[:4]
    page(x['id']+'/',x['n']+' 무료로 쓰기',x['p']+' 워드 파일과 카카오톡 글로 받습니다. 가입하지 않습니다.',f'''<body data-f="{x["id"]}">{H}<main><div class="hd"><div class="w"><h1>{E(x["n"])}</h1><p>{E(x["p"])}</p></div></div><div class="w g2"><div class="no"><div class="mt"><b id="mt" role="status"></b><progress id="bar" value="0" max="1" aria-label="채운 칸"></progress><div id="ms"></div></div><div class="rw"><button class="btn y" type="button" id="ex">예시로 채워 보기</button><button class="btn o" type="button" id="cl">모두 지우기</button></div><form id="fm" autocomplete="off"></form><p><small>이 서식은 계속 무료입니다. 적은 내용은 이 기기에만 남고 어디에도 보내지 않습니다. 이름과 주소는 다른 서식에도 채워집니다. 함께 쓰는 기기라면 끝나고 모두 지우세요.</small></p></div>
<div><div class="no" id="ckw"><h2>점검 결과</h2><ul id="ck"></ul></div><dl class="no" id="nu"></dl><article id="pp" aria-label="완성된 문서"></article><div class="rw no"><button class="btn" type="button" id="wd">워드 파일 받기</button><button class="btn o" type="button" id="pr">인쇄·PDF 저장</button></div><div class="kk no"><h2>카카오톡·문자로 보낼 글</h2><pre id="kk" tabindex="0"></pre><div class="rw"><button class="btn o" type="button" id="cp">글 복사</button></div></div><p id="msg" class="no" role="status"></p></div></div>
<section class="tint no"><div class="w"><h2>이어서 쓰는 서식</h2><ul class="ls">{''.join(f'<li><a href="/forms/write/{y["id"]}/"><b>{E(y["n"])}</b>{E(y["p"])}</a></li>' for y in ot)}</ul></div></section></main>''',f'<script src="/forms/write/docx.js{C}"></script><script src="/forms/write/defs.js{C}"></script><script src="/forms/write/write.js{C}"></script>')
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
