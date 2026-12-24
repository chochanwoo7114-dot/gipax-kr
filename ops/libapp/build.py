"""도서관 앱 100 + 패키지 5. 자치단체 앱의 틀을 함께 쓴다. python3 ops/libapp/build.py (먼저 ops/city/build.py)"""
import os,re,json,html,subprocess
E=html.escape;H=os.path.dirname(os.path.abspath(__file__));R=os.path.abspath(H+'/../..')+'/';O=R+'libapp/';CT=R+'ops/city/';V='?v=2';CV='?v=3';SITE='https://www.gipax.kr'
JS="global.window={};const fs=require('fs');const [c,h]=process.argv.slice(1);new Function(fs.readFileSync(c+'lib.js','utf8')+fs.readFileSync(h+'/l.js','utf8')+';window.DB=DB')();console.log(JSON.stringify(Object.keys(window.DB).map(k=>{const a=window.DB[k];return{id:k,g:a.g,n:a.n,h:a.h,no:a.o.no||[],ct:a.o.ct||[]}})))"
L=json.loads(subprocess.check_output(['node','-e',JS,CT,H]));assert len(L)==100 and len({a['id'] for a in L})==100
CAT=['책 고르고 읽기','어린이와 가족','쓰고 나누기','공부와 자료 찾기','누구나 편한 독서','책 사고 버리기','빌려주고 답하기','프로그램과 행사','공간과 사람','숫자와 예산']
s=open(H+'/l.js').read();SRC={};HEAD=s[:s.index('/* ===== 1 ')]
for x in re.split(r"^(?=(?:A|CK|SC)\(')|^/\* =+.*$",s[len(HEAD):],flags=re.M):
    m=re.match(r"(?:A|CK|SC)\('([^']+)'",x or '')
    if m: SRC[m[1]]=x.strip()
assert set(SRC)=={a['id'] for a in L}
LIB=open(CT+'lib.js').read()+HEAD;U=[]
F=lambda n:f'{n:,}'
def put(p,t): os.makedirs(os.path.dirname(O+p),exist_ok=True);open(O+p,'w').write(t)
FONT='<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin><link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=IBM+Plex+Sans+KR:wght@400;500;600;700&display=swap">'
def head(t,d,u,icon='/libapp/icon.svg',x=''): return f'<!DOCTYPE html><html lang="ko"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>{E(t)}</title><meta name="description" content="{E(d)}"><link rel="canonical" href="{SITE}{u}"><meta property="og:title" content="{E(t)}"><meta property="og:description" content="{E(d)}"><meta property="og:url" content="{SITE}{u}"><meta property="og:image" content="{SITE}/libapp/og.png"><meta name="twitter:card" content="summary_large_image"><meta name="theme-color" content="#1f3a5f"><link rel="icon" href="{icon}" type="image/svg+xml">{FONT}<link rel="stylesheet" href="/city/style.css{CV}"><link rel="stylesheet" href="/libapp/style.css{V}">{x}</head>'
NAV='<header class="np"><div class="w"><a class="br" href="/libapp/"><img src="/libapp/icon.svg" alt="">도서관 앱</a><nav><a href="/libapp/#reader">이용자 앱 50</a><a href="/libapp/#staff">사서 앱 50</a><a href="/city/r/">무료 주민 앱 100</a><a href="/libapp/#price">패키지 5</a></nav></div></header>'
FOOT='<footer class="np"><div class="w"><p>국회일보사와 지팍스(GIPAX)가 만든 민간 앱입니다. 특정 도서관의 공식 누리집이 아닙니다. 책 검색, 예약, 대출은 각 도서관에서 하셔야 합니다.</p><p>적은 내용은 이 기기에만 남고 밖으로 보내지 않습니다. 안내는 참고용입니다. 2026년 12월 25일 확인.</p><p>판매 지팍스(GIPAX), 대표 조광진, 사업자등록번호 882-01-04477. 운영 국회일보사, 사업자등록번호 868-15-02223. <a href="tel:027833114">02-783-3114</a> <a href="mailto:news@dailypress.co.kr">news@dailypress.co.kr</a> <a href="/#privacy">개인정보처리방침</a> <a href="/#terms">이용약관</a> <a href="/homes/">GIP 슈퍼 홈</a></p></div></footer>'
BOT='<script src="/city/bot.js?v=1" data-lib="1" defer></script><script src="https://baroapp.kr/shared/gip-bug.js?v=6" data-gip-bug="lite" data-gip-set="guard frame" defer></script>'
def li(a,k): return f'<li><a class="k{k}" href="/libapp/{a["id"]}/"><i aria-hidden="true">{E(a["g"])}</i><span><b>{E(a["n"])}</b>{E(a["h"])}</span></a></li>'
COL=['#a4342a','#d98324','#8a7a16','#2f7d4f','#1c7c8c','#2a5db0','#5b4a9e','#97407f','#6b5a48','#172033']
def spine(g,c): return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><rect width="512" height="512" fill="#1f3a5f"/><rect x="116" y="56" width="280" height="400" rx="12" fill="#fff"/><path d="M128 56h256a12 12 0 0 1 12 12v68H116V68a12 12 0 0 1 12-12z" fill="{c}"/><text x="256" y="368" text-anchor="middle" font-family="Noto Sans CJK KR,sans-serif" font-weight="700" font-size="190" fill="#172033">{E(g)}</text></svg>'
for n,a in enumerate(L):
    i=a['id'];k=n//10;u=f'/libapp/{i}/';U.append(u);put(f'{i}/icon.svg',spine(a['g'],COL[k]))
    put(f'{i}/app.webmanifest',json.dumps(dict(name=a['n'],short_name=a['n'][:12],start_url=u,scope=u,display='standalone',background_color='#ffffff',theme_color='#1f3a5f',lang='ko',icons=[dict(src='icon.svg',sizes='any',type='image/svg+xml',purpose='any')]),ensure_ascii=False))
    ld=json.dumps({"@context":"https://schema.org","@type":"WebApplication","name":a['n'],"url":SITE+u,"description":a['h'],"inLanguage":"ko","applicationCategory":"EducationalApplication","operatingSystem":"Web"},ensure_ascii=False)
    ct=''.join(f'<li><span>{E(q[0])}</span><a href="{E(q[2])}" target="_blank" rel="noopener">{E(q[1])}</a></li>' for q in a['ct']) or '<li><span>전국 도서관 책 찾기</span><a href="https://www.nl.go.kr/kolisnet/" target="_blank" rel="noopener">국가자료종합목록</a></li>'
    no=''.join(f'<li>{E(q)}</li>' for q in a['no']+['처음 값은 예시입니다. 내 숫자로 바꾸면 결과가 바로 바뀝니다.' if k<5 else '처음 값은 예시입니다. 우리 도서관의 규정과 시스템 숫자가 먼저입니다.'])
    put(f'{i}/index.html',head(f'{a["n"]} | 도서관 앱',a['h'],u,'icon.svg',f'<link rel="manifest" href="app.webmanifest"><script type="application/ld+json">{ld}</script>')+f'''<body class="lb k{k}" data-id="{i}">{NAV}
<main><div class="w"><div class="sign"><h1>{E(a['h'])}</h1><p>{E(a['n'])}. {'도서관을 쓰는 주민' if k<5 else '도서관에서 일하는 사서'}을 위한 앱입니다.</p></div>
<div class="mp"><div><form id="fm" autocomplete="off"></form><div class="bs np"><button type="button" class="ln" id="cl">비우고 쓰기</button><button type="button" class="ln" id="rs">예시로 되돌리기</button></div></div><div><div id="res" aria-live="polite"><p id="oh"></p><p id="os"></p><dl id="or"></dl></div><div class="bs np"><button type="button" class="ln" id="bg" aria-pressed="false">큰 글씨</button><button type="button" class="ln" id="rd" hidden>소리로 듣기</button><button type="button" class="ln" id="in" hidden>앱으로 설치</button></div><div id="tw"><h2>날짜</h2><ul id="tl"></ul><div class="bs"><button type="button" class="ln" id="ic">달력에 넣기</button></div></div></div></div></div>
<section class="tint" style="margin-top:40px"><div class="w tw2"><div><h2>저장하거나 보낼 글</h2><pre id="doc" tabindex="0"></pre><div class="bs np"><button type="button" class="bt" id="cp">복사</button><button type="button" class="ln" id="wd">워드로 받기</button><button type="button" class="ln" id="pr">인쇄·PDF</button><button type="button" class="ln" id="sh" hidden>보내기</button></div><p id="msg" role="status"></p></div><div class="np"><h2>우리 동네</h2><p><strong id="cn"></strong></p><label for="cs">시·군·구 고르기</label><select id="cs"><option value="">고르지 않음</option></select><p style="margin-top:12px"><a id="ch" href="/city/"></a></p><h2 style="margin-top:28px">찾아볼 곳</h2><ul class="ct">{ct}</ul></div></div></section>
<section class="np"><div class="w tw2"><div><h2>기록장</h2><form id="rf"><div><label for="r1">남길 말</label><input id="r1" maxlength="160"></div><button class="bt" type="submit">적기</button></form><ul id="rl"></ul><p id="rn">책 이름과 쪽수를 적어 두세요.</p></div><div><h2>알아 두세요</h2><ul>{no}</ul></div></div></section>
<section class="tint np"><div class="w"><h2>{CAT[k]} 앱 더 보기</h2><ul class="chips">{''.join(f'<li><a href="/libapp/{x["id"]}/">{E(x["n"])}</a></li>' for x in L[k*10:k*10+10] if x is not a)}<li><a href="/libapp/">도서관 앱 100개 모두</a></li></ul></div></section></main>{FOOT}
<script src="/city/c.js{CV}"></script><script src="/city/docx.js{CV}"></script><script src="a.js{V}"></script><script src="/city/app.js{CV}"></script>{BOT}</body></html>''')
    put(f'{i}/a.js',LIB+SRC[i])
put('style.css',open(H+'/style.css').read());put('icon.svg',spine('책','#a4342a'))
PK=json.load(open(H+'/packs.json'))
DIF=[('누구를 위한 앱인가요','주민과 시청·군청·구청 부서','책 읽는 사람과 사서'),('무엇을 돕나요','주차, 쓰레기, 민원, 계약, 예산','책 고르기, 독서 모임, 책 구입, 장서점검, 이용 통계'),('어디에 붙이나요','자치단체 누리집의 주민 앱 메뉴','도서관 누리집, 자료실 QR, 어린이실 태블릿'),('겹치는 앱','없음','없음. 100개를 모두 새로 만들었습니다.')]
def grp(a,b): return ''.join(f'<h3 class="hd" id="c{k}">{CAT[k]}</h3><ul class="ap">{"".join(li(x,k) for x in L[k*10:k*10+10])}</ul>' for k in range(a,b))
U.append('/libapp/')
put('index.html',head('도서관 앱 100 | 이용자 50, 사서 50','청구기호 읽기, 희망도서 신청, 독서 모임, 장서점검, 이용 통계까지 도서관에서 쓰는 앱 100개입니다.','/libapp/')+f'''<body class="lb">{NAV}<main><div class="w"><div class="sign"><h1>책 읽는 사람과 사서를 위한<br>도서관 앱 100개</h1><p>설치하지 않고 바로 열립니다. 자료실 QR 하나로 주민이 쓰고, 사서의 계산과 안내문도 줄입니다.</p></div>
<ul class="shelf" aria-label="앱 갈래">{''.join(f'<li><a class="k{k}" href="#c{k}"><span>{c}</span><b>{k}00</b></a></li>' for k,c in enumerate(CAT))}</ul></div>
<section id="reader"><div class="w"><h2>이용자 앱 50</h2>{grp(0,5)}</div></section>
<section id="staff" class="tint"><div class="w"><h2>사서 앱 50</h2>{grp(5,10)}</div></section>
<section><div class="w"><h2>자치단체 앱과 다른 점</h2><table class="st"><thead><tr><th>비교</th><th>자치단체 앱 200</th><th>도서관 앱 100</th></tr></thead><tbody>{''.join(f'<tr><th scope="row">{a}</th><td>{b}</td><td>{c}</td></tr>' for a,b,c in DIF)}</tbody></table></div></section>
<section id="price"><div class="w"><h2>도서관 패키지 다섯 가지</h2><p>도서관 한 곳의 1년 이용료입니다. 부가세는 따로입니다. 모든 묶음에 무료 주민 앱 100개가 함께 들어갑니다.</p><div class="pks">{''.join(f'<article><div><h3>{E(p["n"])}</h3><p>{E(p["w"])}</p></div><ul>{"".join(f"<li>{E(x)}</li>" for x in p["i"])}</ul><div class="n"><strong>{F(p["p"])}원</strong><small>부가세 포함 {F(p["p"]*11//10)}원</small><small>{E(p["y"])}</small></div></article>' for p in PK)}</div><p style="margin-top:22px">한 자치단체가 도서관 여러 곳을 함께 계약하면 둘째 도서관부터 같은 묶음의 절반 값입니다. 다섯째 묶음은 홈페이지 한 곳에 분관을 모두 넣을 수 있습니다. 서버 이용료와 도메인 등록비는 다섯째 묶음에서 따로입니다.</p><p>도서관 통합 시스템(책 검색, 예약, 대출)과 이어 붙이는 일은 들어 있지 않습니다. 필요하면 시스템 회사와 함께 범위를 정한 뒤 견적을 드립니다.</p><div class="bs"><a class="bt" href="/biz/?seg=2#req">도서관 제안서 받기</a><a class="ln" href="tel:027833114">02-783-3114</a></div></div></section></main>{FOOT}{BOT}</body></html>''')
sm=R+'sitemap.xml';t=open(sm).read();new=[u for u in U if f'<loc>{SITE}{u}</loc>' not in t];open(sm,'w').write(t.replace('</urlset>',''.join(f'<url><loc>{SITE}{u}</loc></url>' for u in new)+'</urlset>'))
json.dump([dict(id=a['id'],n=a['n'],h=a['h'],c=CAT[k//10]) for k,a in enumerate(L)],open(H+'/apps.json','w'),ensure_ascii=False)
print('도서관 앱',len(L),'새 주소',len(new))
