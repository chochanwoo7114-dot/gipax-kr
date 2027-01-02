#!/usr/bin/env python3
"""심부름 초대장 /invite/ (2027-01-02 대표 지시: 피클이 사람을 모은 방식을 확인해 우리에게 맞게 적용).
홈이 아니라 도구 화면들이 함께 쓰는 기능이다. 고를 도구 서른은 pick.txt, 움직임 a.js, 모양 s.css.
도구 화면의 '필요한 분께 보내기' 단추는 ops/aifinish/go.js 가 그린다.
쓰는 법: python3 ops/invite/build.py → top100/apply.py --only /invite/ → python3 ops/invite/test.py"""
import os,json,html,sys,hashlib
O=os.path.dirname(os.path.abspath(__file__));R=os.path.dirname(os.path.dirname(O));os.chdir(R)
E=html.escape;rd=lambda p:open(p,encoding='utf8').read();J=lambda o:json.dumps(o,ensure_ascii=False,separators=(',',':')).replace('<','\\u003c');U='https://www.gipax.kr/invite/'
def wr(p,t):os.makedirs(os.path.dirname(p) or '.',exist_ok=True);open(p,'w',encoding='utf8').write(t)
A={x[2]:x for g in json.load(open('global/all-apps.json'))['g'] for x in g[2]}
NM={'/hidmoney/':'숨은돈'};B=os.path.join(os.path.dirname(R),'baroapp-kr')
key=lambda u:u.replace('https://baroapp.kr/apps/','b:')
G=[];P=[]
for l in rd(O+'/pick.txt').splitlines():
    if not l or l[0]=='#':continue
    a,b=l.lstrip('>').split('|')
    if l[0]=='>':G.append((a,b,[]));continue
    p=os.path.join(B,a[len('https://baroapp.kr/'):],'index.html') if a[0]!='/' else a.strip('/')+'/index.html'
    assert os.path.isfile(p),a
    n=A[a][0] if a in A else NM[a];assert a not in A or len(A[a])==4 or not A[a][4],('값이 붙은 앱은 넣지 않는다',a)
    x={'k':key(a),'n':n,'d':b,'u':a};P.append(x);G[-1][2].append(x)
assert len(G)==6 and all(len(g[2])==5 for g in G) and len({x['k'] for x in P})==30
# '내기 전에 세 가지' 상자가 있는 도구 가운데 앱 목록에 없는 것(홈이나 모음). 상자에서 보내기를 누르면 여기서 이름을 찾는다
X=[]
for l in rd('ops/aifinish/items.txt').splitlines():
    if l and l[0] not in '#>':
        q=l.split('|');
        if q[4] not in A and q[4] not in {x['u'] for x in P}|{x['u'] for x in X}:X.append({'k':key(q[4]),'n':q[5],'d':q[0]+', 이 도구로 확인합니다','u':q[4],'h':1})
js=rd(O+'/a.js');V=hashlib.md5(js.encode()).hexdigest()[:6];wr('invite/a.js',js)
TX='심부름 초대장 | 필요한 분께 도구 하나 보내기';DX='배달 마진, 근로계약서, 지원금 찾기처럼 지금 필요한 도구 하나를 골라 아는 분께 보냅니다. 받는 분은 설치나 가입 없이 바로 엽니다.'
MK='<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 64 64"><rect width="64" height="64" fill="#0d4a35"/><path d="M10 20h44v7a5 5 0 0 0 0 10v7H10v-7a5 5 0 0 0 0-10z" fill="#fff"/><path d="M24 32h15m-6-7 7 7-7 7" fill="none" stroke="#b93815" stroke-width="5"/></svg>';wr('invite/mark.svg',MK)
body=''.join(f'<section aria-labelledby="g{i}"><h2 id="g{i}">{E(a)}</h2><p>{E(b)}</p><ul>'+''.join(f'<li><button type="button" data-k="{E(x["k"])}" aria-pressed="false"><b>{E(x["n"])}</b><span>{E(x["d"])}</span></button></li>' for x in L)+'</ul></section>' for i,(a,b,L) in enumerate(G))
ld={'@context':'https://schema.org','@type':'CollectionPage','name':'심부름 초대장','url':U,'description':DX,'inLanguage':'ko','isPartOf':{'@type':'WebSite','name':'지팍스 오르빗(GIPAX ORBIT)','url':'https://www.gipax.kr/'},'mainEntity':{'@type':'ItemList','numberOfItems':30,'itemListElement':[{'@type':'ListItem','position':i+1,'name':x['n'],'url':('https://www.gipax.kr' if x['u'][0]=='/' else '')+x['u']} for i,x in enumerate(P)]}}
wr('invite/index.html',f'''<!DOCTYPE html><html lang="ko"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>{TX}</title><meta name="description" content="{DX}"><link rel="canonical" href="{U}"><meta property="og:type" content="website"><meta property="og:title" content="아는 분이 도구 하나를 보냈습니다"><meta property="og:description" content="누르면 바로 열립니다. 설치도 가입도 없습니다."><meta property="og:url" content="{U}"><meta property="og:image" content="{U}og.png"><meta name="twitter:card" content="summary_large_image"><meta name="theme-color" content="#0d4a35"><link rel="icon" href="/invite/mark.svg" type="image/svg+xml"><link rel="apple-touch-icon" href="/invite/icon-192.png"><link rel="manifest" href="/invite/app.webmanifest"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin><link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Hahmlet:wght@700&family=IBM+Plex+Sans+KR:wght@400;700&display=swap"><style>{rd(O+"/s.css").replace(chr(10),"")}</style><script type="application/ld+json">{J(ld)}</script></head><body>
<header><div class="w"><a class="lg" href="/invite/"><img src="/invite/mark.svg" alt="" width="40" height="40">심부름 초대장</a><nav aria-label="주요 메뉴"><a href="#pick">고르기</a><a href="/in/">앱 모두 보기</a><a href="/trust/">믿을 수 있나요</a></nav></div></header>
<main><div class="top"><div class="w"><div><h1 id="h">이 일, 이걸로 하면 끝나요</h1><p id="l">지금 그 일로 애쓰는 분이 떠오르면 도구 하나를 골라 보내세요. 받는 분은 설치나 가입 없이 바로 엽니다.</p></div>
<section id="ticket" aria-labelledby="tn"><p class="k">심부름 초대장</p><h2 id="tn" tabindex="-1">{E(P[0]["n"])}</h2><p id="td">{E(P[0]["d"])}</p><div class="b"><button type="button" id="sd">이 초대장 보내기</button><a id="go" href="{P[0]["u"]}">먼저 열어 보기</a><button type="button" id="cp">글로 복사하기</button></div><p id="st" role="status"></p><textarea id="ms" rows="4" aria-label="보낼 글" hidden></textarea></section></div></div>
<div class="w fd" id="pick"><label for="q">어떤 일을 끝내야 하나요?</label><input id="q" type="search" maxlength="30" placeholder="예: 연차, 이사, 견적서"><p id="n" role="status"></p><ul id="r"></ul></div>
<div class="w g">{body}</div>
<div class="no"><div class="w"><h2>이렇게는 하지 않습니다</h2><ul><li>연락처를 읽거나 저희가 대신 보내지 않습니다. 보내기는 직접 누르실 때만 됩니다.</li><li>받는 분의 이름과 전화번호를 묻지 않습니다. 초대장 주소에는 도구 이름만 들어갑니다.</li><li>초대했다고 돈이나 상품을 드리지 않습니다. 정말 필요한 분께만 보내 주세요.</li><li>계산과 서식은 참고용입니다. 법, 세금, 건강은 담당 기관이나 전문가에게 확인하세요.</li></ul></div></div></main>
<footer><div class="w"><p>판매·운영 국회일보사, 대표 조찬우, 사업자등록번호 868-15-02223. 서울 강남구 강남대로92길 31, 6층 6107호. <a href="tel:027833114">02-783-3114</a> <a href="mailto:news@dailypress.co.kr">news@dailypress.co.kr</a></p><p>어떤 도구가 보내지고 열렸는지만 방문 통계로 셉니다.</p><p><a href="/total/">지팍스 오르빗</a><a href="/pay/#refund">환불 안내</a><a href="/#privacy">개인정보처리방침</a><a href="/#terms">이용약관</a></p></div></footer>
<script type="application/json" id="iv">{J(P+X)}</script><script src="/invite/a.js?v={V}" defer></script><script src="https://baroapp.kr/shared/gip-stat.js?v=1" defer></script><script src="https://baroapp.kr/shared/gip-bug.js?v=6" data-gip-bug="lite" defer></script></body></html>''')
wr('invite/app.webmanifest',J({'name':'심부름 초대장','short_name':'초대장','start_url':'/invite/','display':'standalone','background_color':'#ffffff','theme_color':'#0d4a35','icons':[{'src':f'/invite/icon-{z}.png','sizes':f'{z}x{z}','type':'image/png'} for z in(192,512)]}))
for f in('sitemap.xml',):
    s=rd(f)
    if f'<loc>{U}</loc>' not in s:wr(f,s.replace('</urlset>',f'<url><loc>{U}</loc></url>\n</urlset>'))
if not os.path.exists('invite/og.png') or '--og' in sys.argv:
    from playwright.sync_api import sync_playwright
    with sync_playwright() as q:
        b=q.chromium.launch();g=b.new_page(viewport=dict(width=1200,height=630));g.set_content('<style>body{margin:0;background:#dcefe4;color:#10291f;font-family:"Noto Serif CJK KR",serif;padding:95px 90px}div{background:#fff;padding:60px 70px;height:320px}h1{font-size:76px;line-height:1.3;margin:0 0 36px}p{font:700 38px "Noto Sans CJK KR";margin:0;color:#b93815}</style><div><h1>아는 분이<br>도구 하나를 보냈습니다</h1><p>누르면 바로 열립니다</p></div>');g.screenshot(path='invite/og.png')
        for z in(192,512):g.set_viewport_size(dict(width=z,height=z));g.set_content(f'<style>body{{margin:0}}svg{{width:{z}px;height:{z}px;display:block}}</style>'+MK);g.screenshot(path=f'invite/icon-{z}.png')
        b.close()
print('초대장 도구',len(P))
