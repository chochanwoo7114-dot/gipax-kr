'''노무사 앱 10과 맞춤 앱 100 목록(gipax.kr/laborapp). 자치단체 앱의 틀을 함께 쓴다. python3 ops/laborapp/build.py'''
import os,re,json,html,subprocess
E=html.escape;H=os.path.dirname(os.path.abspath(__file__));R=os.path.abspath(H+'/../..')+'/';O=R+'laborapp/';CT=R+'ops/city/';V='?v=1';CV='?v=3';SITE='https://www.gipax.kr'
JS="global.window={};const fs=require('fs');const [c,h]=process.argv.slice(1);new Function(fs.readFileSync(c+'lib.js','utf8')+fs.readFileSync(h+'/l.js','utf8')+';window.DB=DB')();console.log(JSON.stringify(Object.keys(window.DB).map(k=>{const a=window.DB[k];return{id:k,g:a.g,n:a.n,h:a.h,no:a.o.no||[],ct:a.o.ct||[]}})))"
L=json.loads(subprocess.check_output(['node','-e',JS,CT,H]));assert len(L)==10
s=open(H+'/l.js').read();HEAD=s[:s.index('/* =====')];SRC={}
for x in re.split(r"^(?=(?:A|CK|SC)\(')",s[len(HEAD):],flags=re.M):
    m=re.match(r"(?:A|CK|SC)\('([^']+)'",x)
    if m: SRC[m[1]]=x.strip()
HUN=[];c=''
for l in open(H+'/hundred.txt'):
    l=l.strip()
    if l.startswith('#'): c=l[1:]
    elif l: p=l.split('|');HUN.append(dict(c=c,n=p[0],h=p[1],u=p[2] if len(p)>2 else ''))
CATS=list(dict.fromkeys(x['c'] for x in HUN));assert len(HUN)==100 and len({x['n'] for x in HUN})==100 and all(sum(y['c']==c for y in HUN)==10 for c in CATS)
for x in HUN: assert not x['u'] or x['u'].startswith('/laborapp/') or os.path.exists(R+x['u'][1:]+'index.html'),x
json.dump(HUN,open(H+'/hundred.json','w'),ensure_ascii=False);json.dump(L,open(H+'/apps.json','w'),ensure_ascii=False)
U=[]
def put(p,t): os.makedirs(os.path.dirname(O+p),exist_ok=True);open(O+p,'w').write(t)
def head(t,d,u,icon='/laborapp/icon.svg',x=''): return f'<!DOCTYPE html><html lang="ko"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>{E(t)}</title><meta name="description" content="{E(d)}"><link rel="canonical" href="{SITE}{u}"><meta property="og:title" content="{E(t)}"><meta property="og:description" content="{E(d)}"><meta property="og:url" content="{SITE}{u}"><meta property="og:image" content="{SITE}/laborapp/og.png"><meta name="twitter:card" content="summary_large_image"><meta name="theme-color" content="#2b2f4a"><link rel="icon" href="{icon}" type="image/svg+xml"><link rel="apple-touch-icon" href="/laborapp/icon-192.png"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin><link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=IBM+Plex+Sans+KR:wght@400;500;600;700&display=swap"><link rel="stylesheet" href="/city/style.css{CV}"><link rel="stylesheet" href="/laborapp/style.css{V}">{x}</head>'
NAV='<header class="np"><div class="w"><a class="br" href="/laborapp/"><img src="/laborapp/icon.svg" alt="">노무사 앱</a><nav><a href="/laborapp/#ten">앱 10</a><a href="/laborapp/#hundred">맞춤 앱 100</a><a href="/custom/">맞춤 개발</a><a href="/buy/#req">문의</a></nav></div></header>'
FOOT='<footer class="np"><div class="w"><p>지팍스(GIPAX)가 만든 민간 앱입니다. 한국공인노무사회의 공식 앱이 아니며, 지팍스는 공인노무사 사무소가 아닙니다. 노동 상담과 신고 대리를 하지 않습니다.</p><p>날짜와 계산은 참고용입니다. 내기 전에 담당 노무사나 기관이 확인해야 합니다. 2026년 12월 28일 확인.</p><p>판매·운영 지팍스(GIPAX), 대표 조광진, 사업자등록번호 882-01-04477. 통신판매업 신고번호 제2026-서울강남-07366호. <a href="tel:027833114">02-783-3114</a> <a href="mailto:news@dailypress.co.kr">news@dailypress.co.kr</a> <a href="/#privacy">개인정보처리방침</a> <a href="/#terms">이용약관</a> <a href="/pay/#refund">환불 안내</a> <a href="/homes/">GIP 슈퍼 홈</a></p></div></footer>'
BOT='<script src="https://baroapp.kr/shared/gip-stat.js?v=1" defer></script><script src="https://baroapp.kr/shared/gip-bug.js?v=6" data-gip-bug="lite" data-gip-set="guard frame" defer></script>'
li=lambda a:f'<li><a href="/laborapp/{a["id"]}/"><i aria-hidden="true">{E(a["g"])}</i><span><b>{E(a["n"])}</b>{E(a["h"])}</span></a></li>'
def svg(g): return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><rect width="512" height="512" fill="#2b2f4a"/><path d="M72 120h150l36 44h182v276H72z" fill="#fff"/><path d="M72 120h150l36 44H72z" fill="#e2725b"/><text x="256" y="378" text-anchor="middle" font-family="Noto Sans CJK KR,sans-serif" font-weight="700" font-size="{190 if len(g)<2 else 130}" fill="#1d2033">{E(g)}</text></svg>'
# 고객 이름이 들어가는 앱이라 적은 내용은 기기에도 남기지 않는다(기록장만 남김)
NK="(function(){var S=Storage.prototype,f=S.setItem;S.setItem=function(k,v){if(/^gip-city-/.test(k))try{v=JSON.stringify({rec:JSON.parse(v).rec})}catch(e){}return f.call(this,k,v)}})();\n"
for a in L:
    i=a['id'];u=f'/laborapp/{i}/';U.append(u);put(f'{i}/icon.svg',svg(a['g']))
    put(f'{i}/app.webmanifest',json.dumps(dict(name=a['n'],short_name=a['n'][:12],start_url=u,scope=u,display='standalone',background_color='#ffffff',theme_color='#2b2f4a',lang='ko',icons=[dict(src='icon.svg',sizes='any',type='image/svg+xml',purpose='any')]),ensure_ascii=False))
    ld=json.dumps({"@context":"https://schema.org","@type":"WebApplication","name":a['n'],"url":SITE+u,"description":a['h'],"inLanguage":"ko","applicationCategory":"BusinessApplication","operatingSystem":"Web","offers":{"@type":"Offer","price":"0","priceCurrency":"KRW"}},ensure_ascii=False)
    ct=''.join(f'<li><span>{E(q[0])}</span><a href="{E(q[2])}"{" target=_blank rel=noopener" if q[2][:4]=="http" else ""}>{E(q[1])}</a></li>' for q in a['ct']) or '<li><span>고용노동부 상담</span><a href="tel:1350">1350</a></li>'
    no=''.join(f'<li>{E(q)}</li>' for q in a['no']+['처음 값은 예시입니다. 적은 내용은 창을 닫으면 사라집니다. 남기려면 복사하거나 워드로 받으세요.'])
    put(f'{i}/index.html',head(f'{a["n"]} | 노무사 앱',a['h'],u,'icon.svg',f'<link rel="manifest" href="app.webmanifest"><script type="application/ld+json">{ld}</script>')+f'''<body class="la" data-id="{i}">{NAV}
<main><div class="w"><div class="sign"><h1>{E(a['h'])}</h1><p>{E(a['n'])}. 무료로 바로 씁니다.</p></div>
<div class="mp"><div><form id="fm" autocomplete="off"></form><div class="bs np"><button type="button" class="ln" id="cl">비우고 쓰기</button><button type="button" class="ln" id="rs">예시로 되돌리기</button></div></div><div><div id="res" aria-live="polite"><p id="oh"></p><p id="os"></p><dl id="or"></dl></div><div class="bs np"><button type="button" class="ln" id="bg" aria-pressed="false">큰 글씨</button><button type="button" class="ln" id="rd" hidden>소리로 듣기</button><button type="button" class="ln" id="in" hidden>앱으로 설치</button></div><div id="tw"><h2>날짜</h2><ul id="tl"></ul><div class="bs"><button type="button" class="ln" id="ic">달력에 넣기</button></div></div></div></div></div>
<section class="tint" style="margin-top:40px"><div class="w tw2"><div><h2>저장하거나 보낼 글</h2><pre id="doc" tabindex="0"></pre><div class="bs np"><button type="button" class="bt" id="cp">복사</button><button type="button" class="ln" id="wd">워드로 받기</button><button type="button" class="ln" id="pr">인쇄·PDF</button><button type="button" class="ln" id="sh" hidden>보내기</button></div><p id="msg" role="status"></p></div><div class="np"><h2>찾아볼 곳</h2><ul class="ct">{ct}</ul><div hidden><span id="cn"></span><select id="cs" aria-label="지역"><option value="">-</option></select><a id="ch" href="/city/">지역</a></div><h2 style="margin-top:28px">알아 두세요</h2><ul>{no}</ul></div></div></section>
<section class="np"><div class="w"><h2>기록장</h2><form id="rf"><div><label for="r1">남길 말(고객 이름은 적지 마세요)</label><input id="r1" maxlength="160"></div><button class="bt" type="submit">적기</button></form><ul id="rl"></ul><p id="rn">이 기기에만 남습니다.</p></div></section>
<section class="tint np"><div class="w"><h2>노무사 앱 더 보기</h2><ul class="chips">{''.join(f'<li><a href="/laborapp/{x["id"]}/">{E(x["n"])}</a></li>' for x in L if x is not a)}</ul></div></section></main>{FOOT}
<script src="/city/c.js{CV}"></script><script src="/city/docx.js{CV}"></script><script src="a.js{V}"></script><script src="/city/app.js{CV}"></script>{BOT}</body></html>''')
    put(f'{i}/a.js',NK+open(CT+'lib.js').read()+HEAD+SRC[i])
put('style.css',open(H+'/style.css').read());put('icon.svg',svg('노'));U.append('/laborapp/')
row=lambda x:f'<li>{f"""<a href="{x["u"]}">{E(x["n"])}</a>""" if x['u'] else f"<b>{E(x['n'])}</b>"}<span>{E(x["h"])}</span></li>'
live=sum(bool(x['u']) for x in HUN)
put('index.html',head('노무사 앱 10과 맞춤 앱 100 | 지팍스','사건 기한, 첫 상담, 증거 목록, 자문사 보고까지 공인노무사 사무소에서 쓰는 무료 앱 10개와 맞춤으로 만들 수 있는 앱 100가지입니다.','/laborapp/','/laborapp/icon.svg','<style>.hd2{font-size:1.3rem;margin:30px 0 6px}.h100{list-style:none;margin:0;padding:0;display:grid;gap:0 36px}@media(min-width:720px){.h100{grid-template-columns:1fr 1fr}}.h100 li{border-top:1px solid var(--l);padding:10px 0;display:grid;gap:0}.h100 a{font-weight:700;min-height:32px;display:inline-flex;align-items:center;justify-self:start}.h100 span{color:#4a4e66}</style>')+f'''<body class="la">{NAV}<main><div class="w"><div class="sign"><h1>기한은 놓치지 않고,<br>서류는 두 번 쓰지 않게</h1><p>공인노무사 사무소와 노무사회 사무처가 쓰는 앱입니다. 설치와 가입이 없습니다.</p></div>
<section id="ten"><h2>지금 무료로 쓰는 앱 10개</h2><ul class="ap">{"".join(li(a) for a in L)}</ul></section></div>
<section class="tint"><div class="w"><h2>적은 내용은 이렇게 다룹니다</h2><div class="cap"><div><b>밖으로 보내지 않습니다</b>계산과 글은 쓰는 분의 기기 안에서만 만들어집니다.</div><div><b>기기에도 남기지 않습니다</b>고객 이야기가 들어가는 칸은 창을 닫으면 사라집니다.</div><div><b>AI가 답을 지어내지 않습니다</b>정해 둔 날짜 규칙과 계산식으로 움직입니다.</div><div><b>마지막 판단은 노무사가 합니다</b>기준일과 이자율은 담당 노무사가 고쳐 넣습니다.</div></div></div></section>
<section id="hundred"><div class="w"><h2>맞춤으로 만들 수 있는 앱 100가지</h2><p>밑줄 있는 {live}가지는 지금 열립니다. 나머지 {100-live}가지는 고르시면 노무사회나 사무소의 양식에 맞춰 만듭니다.</p>{"".join(f'<h3 class="hd2">{c}</h3><ul class="h100">{"".join(row(x) for x in HUN if x["c"]==c)}</ul>' for c in CATS)}<p style="margin-top:28px"><a class="bt" href="/buy/#req" style="display:inline-flex;align-items:center;text-decoration:none">필요한 앱 알려 주기</a></p></div></section></main>{FOOT}{BOT}<script src="https://baroapp.kr/shared/gip-desk200.js?v=1" defer></script></body></html>''')
import json as _j
put('app.webmanifest',_j.dumps(dict(name='노무사 앱',short_name='노무사 앱',start_url='/laborapp/',scope='/laborapp/',display='standalone',background_color='#ffffff',theme_color='#2b2f4a',lang='ko',icons=[dict(src='icon-192.png',sizes='192x192',type='image/png'),dict(src='icon-512.png',sizes='512x512',type='image/png')]),ensure_ascii=False))
_p=R+'laborapp/index.html';_s=open(_p,encoding='utf8').read().replace('</head>','<link rel="manifest" href="/laborapp/app.webmanifest"></head>',1).replace('<script src="https://baroapp.kr/shared/gip-bug.js','<script src="/lib/askai.js?v=1" defer></script><script src="https://baroapp.kr/shared/gip-bug.js',1);open(_p,'w',encoding='utf8').write(_s)
sm=R+'sitemap.xml';t=open(sm).read();new=[u for u in U if f'<loc>{SITE}{u}</loc>' not in t];open(sm,'w').write(t.replace('</urlset>',''.join(f'<url><loc>{SITE}{u}</loc></url>' for u in new)+'</urlset>'))
print('노무사 앱',len(L),'지금 열리는 것',live,'새 주소',len(new))
