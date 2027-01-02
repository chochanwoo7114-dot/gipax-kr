#!/usr/bin/env python3
"""AI 마무리 확인 /aifinish/ (2027-01-02 대표 지시: 개인이 AI로 직접 하는 시대에 우리 시스템이 더 강해지는 대안 100가지를 각각 적용).
생각: AI와 겨루지 않는다. AI로 만든 것을 들고 온 사람에게 확인, 바뀐 법과 기한, 제출, 책임을 돕는다.
items.txt 한 줄이 하나(갈래 열, 갈래마다 꼭 열). 여기서 만드는 것: 모음 화면과, 도구 화면마다 나오는 '내기 전에 세 가지' 상자.
쓰는 법: python3 ops/aifinish/build.py [baroapp-kr 폴더] → top100/apply.py --only /aifinish/ → q100, box. 도구 화면을 다시 지은 뒤에도 돌린다."""
import os,re,sys,json,html,subprocess,hashlib
O=os.path.dirname(os.path.abspath(__file__));R=os.path.dirname(os.path.dirname(O));os.chdir(R);B=sys.argv[1] if len(sys.argv)>1 and sys.argv[1][0]!='-' else os.path.join(os.path.dirname(R),'baroapp-kr')
E=html.escape;rd=lambda p:open(p,encoding='utf8').read();J=lambda o:json.dumps(o,ensure_ascii=False,separators=(',',':'));U='https://www.gipax.kr/aifinish/'
def wr(p,t):os.makedirs(os.path.dirname(p) or '.',exist_ok=True);open(p,'w',encoding='utf8').write(t)
G=[]
for l in rd(O+'/items.txt').splitlines():
    if not l or l[0]=='#':continue
    if l[0]=='>':a,b=l[1:].split('>');G.append((a,b,[]))
    else:x=l.split('|');assert len(x)==6,l;G[-1][2].append(x)
assert len(G)==10 and all(len(g[2])==10 for g in G);N=[x for g in G for x in g[2]];assert len({x[0] for x in N})==100 and len({x[4] for x in N})>=99,[x[4] for x in N if sum(y[4]==x[4] for y in N)>1]
js=rd(O+'/go.js');V=hashlib.md5(js.encode()).hexdigest()[:6];wr('aifinish/go.js',js)
TX='AI 마무리 확인 | AI로 만든 것, 내기 전에 세 가지만';DX='견적서, 계약서, 세금 계산, 민원처럼 AI로 직접 한 일 100가지마다 자주 틀리는 세 곳을 적었습니다. 쓰시는 AI에게 검토를 맡기는 글도 복사해 갈 수 있습니다. 무료입니다.'
li=lambda i,x:f'<li><details id="i{i}" data-n="{E(x[0])}"><summary>{E(x[0])}</summary><div class="c">{"".join(f"<label><input type=checkbox><span>{E(c)}</span></label>" for c in x[1:4])}<button type="button">내 AI에게 검토 맡기는 글 복사</button><p role="status"></p><p><a href="{x[4]}">{E(x[5])}</a></p></div></details></li>'
k=0;body=''
for g in G:
    t=''
    for x in g[2]:k+=1;t+=li(k,x)
    body+=f'<section class="g" aria-labelledby="g{k}"><div class="w"><h2 id="g{k}">{E(g[0])}</h2><p class="y">{E(g[1])}</p><ul class="t">{t}</ul></div></section>'
ld={'@context':'https://schema.org','@type':'CollectionPage','name':'AI 마무리 확인','url':U,'description':DX,'inLanguage':'ko','isPartOf':{'@type':'WebSite','name':'지팍스 오르빗(GIPAX ORBIT)','url':'https://www.gipax.kr/'},'mainEntity':{'@type':'ItemList','numberOfItems':100,'itemListElement':[{'@type':'ListItem','position':i+1,'name':x[0],'url':U+f'#i{i+1}'} for i,x in enumerate(N)]}}
MK='<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 64 64"><rect width="64" height="64" fill="#1b1f3b"/><path d="M14 18h36M14 30h22" stroke="#fff" stroke-width="5"/><path d="M22 46l8 8 20-24" fill="none" stroke="#ff4d63" stroke-width="6"/></svg>';wr('aifinish/mark.svg',MK)
wr('aifinish/index.html',f'''<!DOCTYPE html><html lang="ko"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>{TX}</title><meta name="description" content="{DX}"><link rel="canonical" href="{U}"><meta property="og:type" content="website"><meta property="og:title" content="{TX}"><meta property="og:description" content="{DX}"><meta property="og:url" content="{U}"><meta property="og:image" content="{U}og.png"><meta name="twitter:card" content="summary_large_image"><meta name="theme-color" content="#1b1f3b"><link rel="icon" href="/aifinish/mark.svg" type="image/svg+xml"><link rel="apple-touch-icon" href="/aifinish/icon-192.png"><link rel="manifest" href="/aifinish/app.webmanifest"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin><link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Gowun+Batang:wght@700&family=IBM+Plex+Sans+KR:wght@400;700&display=swap"><style>{rd(O+"/s.css").replace(chr(10),"")}</style><script type="application/ld+json">{J(ld)}</script></head><body>
<header><div class="w"><a class="lg" href="/aifinish/"><img src="/aifinish/mark.svg" alt="" width="40" height="40">AI 마무리 확인</a><nav aria-label="주요 메뉴"><a href="#pick">찾기</a><a href="/pro/ready/">맡기기</a><a href="/invite/">보내기</a><a href="/trust/">믿을 수 있나요</a></nav></div></header>
<main><div class="top"><div class="w"><h1>AI로 만든 것,<br>내기 전에 세 가지만</h1><p class="l">초안은 AI로 직접 만드셔도 됩니다. 여기서는 틀리기 쉬운 곳만 짚어 드립니다. 일 100가지마다 볼 것이 세 가지씩입니다.</p>
<p class="pf">공급가액 1,200,000원, 부가세 <del>100,000원</del> <ins>120,000원</ins><br>합계 <del>1,300,000원</del> <ins>1,320,000원</ins><br>견적 유효 기간: <ins>빠졌습니다</ins></p>
<div class="fd" id="pick"><label for="q">어떤 일을 AI로 하셨나요?<input id="q" type="search" maxlength="30" placeholder="예: 견적서, 퇴직금, 민원"></label><p id="n" role="status"></p></div></div></div>
{body}
<section class="en"><div class="w"><h2>확인까지 맡기고 싶으면</h2><p>보내 주신 자료로 완성해 드립니다. 무엇을 받으시는지, 몇 번 고쳐 드리는지, 값이 얼마인지 먼저 적어 놓았습니다. 세금 신고와 법률 대리는 하지 않습니다.</p><a href="/pro/ready/">끝내 드림 열 가지</a><a href="/jandon/">1만 원 아래에서 고르기</a></div></section></main>
<footer><div class="w"><p>판매·운영 국회일보사, 대표 조찬우, 사업자등록번호 868-15-02223. 서울 강남구 강남대로92길 31, 6층 6107호. <a href="tel:027833114">02-783-3114</a> <a href="mailto:news@dailypress.co.kr">news@dailypress.co.kr</a></p><p>이 화면은 확인을 돕는 안내이며 법률, 세무, 안전 자문을 대신하지 않습니다. 누른 단추의 이름만 방문 통계로 세고, 적으신 글은 받지 않습니다.</p><p><a href="/total/">지팍스 오르빗</a><a href="/pay/#refund">환불 안내</a><a href="/#privacy">개인정보처리방침</a><a href="/#terms">이용약관</a></p></div></footer>
<script src="/aifinish/go.js?v={V}" defer></script><script src="https://baroapp.kr/shared/gip-stat.js?v=1" defer></script><script src="https://baroapp.kr/shared/gip-bug.js?v=6" data-gip-bug="lite" defer></script></body></html>''')
wr('aifinish/app.webmanifest',J({'name':'AI 마무리 확인','short_name':'AI 마무리','start_url':'/aifinish/','display':'standalone','background_color':'#ffffff','theme_color':'#1b1f3b','icons':[{'src':f'/aifinish/icon-{z}.png','sizes':f'{z}x{z}','type':'image/png'} for z in(192,512)]}))
want={};skip=[]
for x in N:
    u=x[4];p=None
    if u.startswith('https://baroapp.kr/'):p=os.path.join(B,u[len('https://baroapp.kr/'):],'index.html')
    elif u[0]=='/':p=next((q for q in(u.strip('/')+'/index.html',u.strip('/')+'.html') if os.path.isfile(q)),None);assert p,u
    if p:assert os.path.isfile(p),u;want[os.path.normpath(p)]=x
    else:skip.append(u)
old=subprocess.run(['grep','-rl','--include=*.html','data-aifinish','.',B],capture_output=True,text=True).stdout.split();n=0
for p in set(want)|{os.path.normpath(z) for z in old}:
    s=rd(p);z=re.sub(r'<script src="(?:https://www\.gipax\.kr)?/aifinish/go\.js[^>]*data-aifinish[^>]*></script>','',s)
    if p in want:
        x=want[p];i=z.rindex('</body>');h='https://www.gipax.kr' if 'baroapp' in p else ''
        z=z[:i]+f'<script src="{h}/aifinish/go.js?v={V}" data-aifinish data-n="{E(x[0])}" data-c="{E("|".join(x[1:4]))}" defer></script>'+z[i:]
    if z!=s:wr(p,z);n+=1
s=rd('sitemap.xml')
if f'<loc>{U}</loc>' not in s:wr('sitemap.xml',s.replace('</urlset>',f'<url><loc>{U}</loc></url>\n</urlset>'))
if not os.path.exists('aifinish/og.png') or '--og' in sys.argv:
    from playwright.sync_api import sync_playwright
    with sync_playwright() as q:
        b=q.chromium.launch();g=b.new_page(viewport=dict(width=1200,height=630));g.set_content('<style>body{margin:0;background:#1b1f3b;color:#fff;font-family:"Noto Serif CJK KR",serif;padding:90px}h1{font-size:92px;line-height:1.3;margin:0 0 70px}p{font:40px "Noto Sans CJK KR",sans-serif;margin:0}</style><h1>AI로 만든 것,<br>내기 전에 세 가지만</h1><p>AI 마무리 확인. 일 100가지, 무료</p>');g.screenshot(path='aifinish/og.png')
        for z in(192,512):g.set_viewport_size(dict(width=z,height=z));g.set_content(f'<style>body{{margin:0}}svg{{width:{z}px;height:{z}px;display:block}}</style>'+MK);g.screenshot(path=f'aifinish/icon-{z}.png')
        b.close()
print('AI 마무리 확인',len(N),'상자를 넣은 화면',len(want),'바깥 홈',skip,'고친 화면',n)
