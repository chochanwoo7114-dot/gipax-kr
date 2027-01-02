#!/usr/bin/env python3
"""맡김 비서 /matgimai/do/ (2027-01-02 대표 지시: 피클, 뮤즈, 듀엣, 닷츠에서 쓸 만한 기능을 30가지씩 뽑아 우리 홈에 적용).
기능 목록 feat.txt(갈래마다 꼭 30), 셈과 판단 core.js, 화면 a.js, 모양 s.css. 다른 회사 이름은 화면에 쓰지 않는다.
순서: node ops/matgim/test.js → python3 ops/matgim/build.py → top100/apply.py --only /matgimai/do/ → python3 ops/matgim/web.py"""
import os,json,html,hashlib,sys
O=os.path.dirname(os.path.abspath(__file__));R=os.path.dirname(os.path.dirname(O));os.chdir(R)
E=html.escape;rd=lambda p:open(p,encoding='utf8').read();J=lambda o:json.dumps(o,ensure_ascii=False,separators=(',',':')).replace('<','\\u003c');U='https://www.gipax.kr/matgimai/do/'
def wr(p,t):os.makedirs(os.path.dirname(p),exist_ok=True);open(p,'w',encoding='utf8').write(t)
F=[l.split('|') for l in rd(O+'/feat.txt').splitlines() if l and l[0]!='#'];C=['심부름과 전화','목표와 생활','아침 보고와 업무','여러 일과 안전']
assert all(len(x)==4 for x in F) and [sum(x[0]==str(i) for x in F) for i in range(1,5)]==[30]*4 and len({x[1] for x in F})==120
for x in F:
    if x[3].startswith('go:/'):assert os.path.isfile(x[3][4:]+'index.html'),x
js=rd(O+'/core.js')+rd(O+'/a.js');V=hashlib.md5(js.encode()).hexdigest()[:6];wr('matgimai/do/a.js',js)
TX='맡김 비서 | 할 일과 전화, 약속을 챙기는 무료 비서';DX='할 일을 한 줄로 적으면 날짜를 나누고, 돈이 나가기 전에 확인하고, 아침마다 오늘 볼 일을 정리합니다. 가입하지 않고 무료로 씁니다.'
MK='<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 64 64"><rect width="64" height="64" fill="#12263f"/><path d="M14 16h36v34H14z" fill="#fff"/><path d="M24 11h16v10H24z" fill="#4fc3c9"/><path d="m22 35 7 7 14-14" fill="none" stroke="#c0392b" stroke-width="6"/></svg>';wr('matgimai/do/mark.svg',MK)
QA=[('돈을 내야 하나요?','아닙니다. 가입 없이 무료로 쓰십니다.'),('적은 내용은 어디에 남나요?','쓰시는 기기의 브라우저에만 남습니다. 저희에게 오지 않습니다. 기기를 바꾸실 때는 규칙에서 파일로 옮기세요.'),('전화나 결제를 대신 해 주나요?','아닙니다. 전화번호와 대본, 보낼 글을 준비하고, 전화와 결제와 보내기는 직접 누르십니다.'),('AI가 글을 지어내나요?','아닙니다. 정해진 규칙과 틀로 움직입니다. 쓰시는 AI에게 맡길 때는 넘길 글을 만들어 드립니다.')]
ld={'@context':'https://schema.org','@graph':[{'@type':'WebApplication','@id':U+'#app','name':'맡김 비서','url':U,'description':DX,'applicationCategory':'BusinessApplication','operatingSystem':'Web','inLanguage':'ko','offers':{'@type':'Offer','price':'0','priceCurrency':'KRW'},'featureList':[x[1] for x in F]},{'@type':'FAQPage','mainEntity':[{'@type':'Question','name':q,'acceptedAnswer':{'@type':'Answer','text':a}} for q,a in QA]}]}
fl=''.join(f'<h3>{c}</h3><ul>'+''.join(f'<li><a href="{E(x[3][3:])}"><b>{E(x[1])}</b><span>{E(x[2])}</span></a></li>' if x[3].startswith('go:') else f'<li><a href="#pn" data-f="{E(x[3])}"><b>{E(x[1])}</b><span>{E(x[2])}</span></a></li>' for x in F if x[0]==str(i+1))+'</ul>' for i,c in enumerate(C))
wr('matgimai/do/index.html',f'''<!DOCTYPE html><html lang="ko"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>{TX}</title><meta name="description" content="{DX}"><link rel="canonical" href="{U}"><meta property="og:type" content="website"><meta property="og:title" content="{TX}"><meta property="og:description" content="{DX}"><meta property="og:url" content="{U}"><meta property="og:image" content="{U}og.png"><meta name="twitter:card" content="summary_large_image"><meta name="theme-color" content="#12263f"><link rel="icon" href="/matgimai/do/mark.svg" type="image/svg+xml"><link rel="apple-touch-icon" href="/matgimai/do/icon-192.png"><link rel="manifest" href="/matgimai/do/app.webmanifest"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin><link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=IBM+Plex+Sans+KR:wght@400;700&display=swap"><style>{rd(O+"/s.css").replace(chr(10),"")}</style><script type="application/ld+json">{J(ld)}</script></head><body>
<header><div class="w"><a class="lg" href="/matgimai/do/"><img src="/matgimai/do/mark.svg" alt="" width="40" height="40"><span><span id="nm">맡김</span> 비서</span></a><nav aria-label="주요 메뉴"><a href="#pn">내 일</a><a href="#all">기능 120가지</a><a href="https://matgimai.com/">맡김 소개</a></nav></div></header>
<main><div class="top"><div class="w"><h1>무엇을 맡기시겠어요?</h1><p id="l">할 일을 한 줄로 적으세요. 날짜와 금액, 전화번호를 나눠 적고 때가 되면 다시 보여 드립니다.</p>
<form id="f"><input id="q" type="text" maxlength="300" autocomplete="off" aria-label="맡길 일" placeholder="금요일까지 견적서 보내기"><button type="button" id="mic">말로 적기</button><button class="go">맡기기</button></form><p id="ms" role="status" aria-live="polite"></p><div id="in" hidden></div></div></div>
<div class="w"><p class="nj">맡긴 일을 보려면 자바스크립트를 켜 주세요. 전화 문의는 02-783-3114입니다.</p><div id="tb" role="tablist" aria-label="화면"></div><div id="pn" role="tabpanel" tabindex="-1"></div></div>
<dialog id="jb" aria-label="일 한 장"></dialog>
<div class="f4" id="all"><div class="w"><h2>할 수 있는 일 120가지</h2><p>이름을 누르면 그 자리로 가서 바로 써 보실 수 있습니다.</p>{fl}</div></div>
<div class="no"><div class="w"><h2>자주 묻는 것</h2>{"".join(f"<h3>{q}</h3><p>{a}</p>" for q,a in QA)}<h2 style="margin-top:38px">이렇게는 하지 않습니다</h2><ul><li>전화, 결제, 보내기를 대신 누르지 않습니다.</li><li>비밀번호, 카드 번호, 주민등록번호, 인증번호는 적으셔도 저장하지 않습니다.</li><li>날짜와 금액을 잘못 읽을 수 있습니다. 중요한 일은 적힌 것을 한 번 더 보세요.</li><li>법, 세금, 건강의 판단은 담당 기관이나 전문가에게 확인하세요.</li></ul></div></div></main>
<footer><div class="w"><p>판매·운영 국회일보사, 대표 조찬우, 사업자등록번호 868-15-02223. 서울 강남구 강남대로92길 31, 6층 6107호. <a href="tel:027833114">02-783-3114</a> <a href="mailto:news@dailypress.co.kr">news@dailypress.co.kr</a></p><p><a href="/total/">지팍스 오르빗</a><a href="/trust/">믿을 수 있나요</a><a href="/pay/#refund">환불 안내</a><a href="/#privacy">개인정보처리방침</a><a href="/#terms">이용약관</a></p></div></footer>
<script src="/matgimai/do/a.js?v={V}" defer></script><script src="https://baroapp.kr/shared/gip-stat.js?v=1" defer></script><script src="https://baroapp.kr/shared/gip-bug.js?v=6" data-gip-bug="lite" data-gip-set="nopop" defer></script></body></html>''')
wr('matgimai/do/app.webmanifest',J({'name':'맡김 비서','short_name':'맡김','start_url':'/matgimai/do/','scope':'/matgimai/do/','display':'standalone','background_color':'#ffffff','theme_color':'#12263f','icons':[{'src':f'/matgimai/do/icon-{z}.png','sizes':f'{z}x{z}','type':'image/png'} for z in(192,512)]}))
for f in('sitemap.xml','sitemap-first.xml'):
    s=rd(f)
    if f'<loc>{U}</loc>' not in s:wr('./'+f,s.replace('</urlset>',f'<url><loc>{U}</loc></url>\n</urlset>'))
if not os.path.exists('matgimai/do/og.png') or '--og' in sys.argv:
    from playwright.sync_api import sync_playwright
    with sync_playwright() as q:
        b=q.chromium.launch();g=b.new_page(viewport=dict(width=1200,height=630));g.set_content('<style>body{margin:0;background:#dfeef0;color:#12263f;font-family:"Noto Sans CJK KR";padding:120px 90px}h1{font-size:84px;margin:0 0 50px}div{background:#fff;border:5px solid #12263f;display:flex;font-size:42px;line-height:120px}span{flex:1;padding-left:40px}b{background:#12263f;color:#fff;padding:0 60px}p{font-size:36px;margin-top:44px}</style><h1>무엇을 맡기시겠어요?</h1><div><span>금요일까지 견적서 보내기</span><b>맡기기</b></div><p>가입 없이 무료로 쓰는 맡김 비서</p>');g.screenshot(path='matgimai/do/og.png')
        for z in(192,512):g.set_viewport_size(dict(width=z,height=z));g.set_content(f'<style>body{{margin:0}}svg{{width:{z}px;height:{z}px;display:block}}</style>'+MK);g.screenshot(path=f'matgimai/do/icon-{z}.png')
        b.close()
print('맡김 비서 기능',len(F))
