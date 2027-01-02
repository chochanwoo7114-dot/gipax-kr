#!/usr/bin/env python3
"""잔돈상점 /jandon/ : 무료와 1만 원 이하 상품 가운데 추려 놓은 홈과, 거기서 대표 홈으로 잇는 장치(2027-01-02 대표 지시).
새 상품을 만들지 않는다. 고르는 것은 pick.txt, 이어질 홈은 ops/ladder/plan.py 의 불편 92가지와 homes.txt.
쓰는 법: python3 ops/jandon/build.py [baroapp-kr 폴더] → top100/apply.py --only /jandon/ → q100, box
상품 화면 끝에 나오는 '이어서 할 일' 상자는 go.js 이고, 이 프로그램이 상품 화면마다 한 줄씩 넣는다. 빠진 상품 화면에서는 저절로 뺀다."""
import os,re,sys,json,html,subprocess,hashlib
O=os.path.dirname(os.path.abspath(__file__));R=os.path.dirname(os.path.dirname(O));os.chdir(R);B=sys.argv[1] if len(sys.argv)>1 and sys.argv[1][0]!='-' else os.path.join(os.path.dirname(R),'baroapp-kr')
E=html.escape;rd=lambda p:open(p,encoding='utf8').read();J=lambda o:json.dumps(o,ensure_ascii=False,separators=(',',':'));U='https://www.gipax.kr/jandon/'
def wr(p,t):os.makedirs(os.path.dirname(p),exist_ok=True);open(p,'w',encoding='utf8').write(t)
s=rd('pay/gpx-ladder.js');D=json.JSONDecoder().raw_decode(s[s.index('var L=')+6:])[0]
PG=json.loads(subprocess.check_output(['node','-e',"global.window={};require('./pay/products.js');process.stdout.write(JSON.stringify(window.GIPAX_PAY.groups.map(g=>[g.id,g.items.map(x=>[x.id,x.name,x.price,x.desc])])))"]))
t=rd('200/index.html');H=json.JSONDecoder().raw_decode(t[t.index('H=[[')+2:])[0];u0=lambda u:u.replace('https://www.gipax.kr','').split('#')[0].rstrip('/');HN={u0(h[3]):h[0] for h in H}
HN.update({'/equity':'성과급 기준 정하기','/calldesk/chatbot':'묻는 말 챗봇','/hellawyer/store':'법률 서식 가게','/lease':'상가 재계약 도움','/adfilm/shorts':'사진 한 장 쇼츠','/tax/shop':'세무도움','/trainshort':'교육 쇼츠','/voice':'건의 창구'})  # 200홈 표와 주소가 다른 곳
Q={}
for k,i in PG:
    if k not in D['g']:continue
    g=D['g'][k];ten=next((x for x in i if x[0].endswith('-TENK')),None);mid=next(iter(sorted((x for x in i if 11000<=x[2]<=60000),key=lambda x:x[2])),None)
    Q[k]=dict(p=g[1],d=g[2],u=g[3],n=HN.get(u0(g[3]),''),x=g[5],ten=ten,mid=mid)
for l in rd(O+'/homes.txt').splitlines():
    if l and l[0]!='#':k,p,d,u,n,x=l.split('|');Q[k]=dict(p=p,d=d,u=u,n=n,x=x,ten=None,mid=None)
assert all(q['x'] in Q for q in Q.values())
LOW=json.load(open('ops/low500/list.json',encoding='utf8'));AP={a[0]:a for g in json.load(open('global/all-apps.json',encoding='utf8'))['g'] for a in reversed(g[2]) if len(a)<5};S=[]
for l in rd(O+'/pick.txt').splitlines():
    if not l or l[0]=='#':continue
    if l[0]=='@':k,p,n,x=l[1:].split('|');S.append(dict(k=k,p=p,n=n,x=x.split(','),i=[]));assert all(a in Q for a in S[-1]['x']),(k,x);continue
    for w in (l.split() if l[0].isdigit() and not re.match(r'\d+인',l) else [l]):
        a,_,g=w.partition('=');g=g or S[-1]['x'][0];assert g in Q,(w,g)
        if a.isdigit():y=LOW[int(a)];S[-1]['i'].append((y[0],y[2],y[3],y[4],g,y[1]))
        else:y=AP[a];S[-1]['i'].append((0,y[0],y[1],y[2],g,''))
for z in S: # 선반마다 1만 원 점검표: 그 선반에서 이어지는 불편의 것
    for g in z['x']:
        c=Q[g]['ten']
        if c and not any(i[5]==c[0] for y in S for i in y['i']):z['i'].append((c[2],c[1],re.split(r'(?::| —)? 결과를 정리한| · 공급가',c[3])[0],'/pay/#'+c[0],g,c[0]))
    z['i'].sort(key=lambda a:a[0])
N=[i for z in S for i in z['i']];assert len({i[3] for i in N})==len(N),[i[1] for i in N if sum(j[3]==i[3] for j in N)>1]
F=sum(i[0]==0 for i in N);C=sum(0<i[0]<10000 for i in N);M=len(N)-F-C;W=lambda n:f'{n:,}원'
assert all(Q[g]['n'] for g in {i[4] for i in N}|{Q[i[4]]['x'] for i in N}|{g for z in S for g in z['x']}),'이름 없는 홈'
# 잇는 자료: 상품 주소 → 불편. 상품 화면의 go.js 와 상점 화면이 함께 쓴다
use={g for i in N for g in(i[4],Q[i[4]]['x'])}|{g for z in S for g in z['x']}
GO=dict(g={k:[Q[k]['p'],Q[k]['d'],Q[k]['u'],Q[k]['n'],Q[k]['x']] for k in sorted(use)},i={i[3].replace('https://www.gipax.kr','').split('#')[0]:[i[4],i[1]] for i in N if not i[3].startswith('/pay/')})
js=rd(O+'/go.js').replace('/*DATA*/0',J(GO));V=hashlib.md5(js.encode()).hexdigest()[:6];wr('jandon/go.js',js)
def coin(p):return '무료' if not p else f'{p//1000}천' if p<10000 else '1만'
def li(i):
    p=W(i[0]) if i[0] else '';fr='<small class="gpx-fr">런칭 기념 무료</small>' if 0<i[0]<10000 else ''
    return f'<li data-v="{0 if not i[0] else 2 if i[0]>=10000 else 1}"><a href="{i[3]}"><em class="c{i[0]//1000}" {'aria-hidden="true"' if i[0] else ''}>{coin(i[0])}</em><span><b>{E(i[1])}</b>{E(i[2])}</span><i>{p}{fr}</i></a></li>'
def nx(g,h):
    q=Q[g];m=q['mid'];pr=f'<p class="m"><a href="/pay/#{m[0]}">{E(m[1])}</a> {W(m[2])}</p>' if m else ''
    return f'<div><h4>{E(q["p"])}</h4><p>{E(q["d"])}.</p>{pr}<p><a class="go" data-to="{g}" href="{q["u"]}">{E(q["n"] or "대표 홈")} 열기</a></p></div>'
TX='잔돈상점 | 무료부터 1만 원까지, 필요한 것 하나만';DX=f'무료 도구 {F}가지와 1,000원~5,000원 앱 {C}가지, 1만 원 점검표 {M}가지를 손님 사정대로 골라 놓았습니다. 작은 것으로 안 풀리면 다음에 열 곳을 알려 드립니다.'
ld={'@context':'https://schema.org','@type':'CollectionPage','name':'잔돈상점','url':U,'description':DX,'inLanguage':'ko','isPartOf':{'@type':'WebSite','name':'지팍스 오르빗(GIPAX ORBIT)','url':'https://www.gipax.kr/'},'mainEntity':{'@type':'ItemList','numberOfItems':len(S),'itemListElement':[{'@type':'ListItem','position':n+1,'name':z['n'],'url':U+'#'+z['k']} for n,z in enumerate(S)]}}
FQ=[('정말 무료인가요?','1만 원 아래 상품은 지금 런칭 기념 무료입니다. 가입하지 않고 바로 열어 쓰시면 됩니다. 무료 행사가 끝나면 적힌 값을 받습니다. 처음부터 무료라고 적은 도구는 계속 무료입니다.'),('1만 원 점검표는 무엇이 다른가요?','사정을 적어 보내시면 내용을 정리한 상세판을 이메일로 드립니다. 국회일보사 계좌로 받고, 결제 화면에서 받는 것을 먼저 확인하실 수 있습니다.'),('왜 다른 홈으로 이어 주나요?','계산기 하나로 끝나는 일도 있고, 다음 서류가 필요한 일도 있습니다. 작은 것으로 끝났으면 그냥 닫으시면 됩니다.'),('적은 내용이 저장되나요?','상점은 지난번에 어떤 도구를 쓰셨는지만 이 기기에 적어 둡니다. 도구에 적은 내용은 가져오지 않습니다. 아래 단추로 지우실 수 있습니다.')]
cards=''.join(f'<section class="sh" id="{z["k"]}" aria-labelledby="h-{z["k"]}"><div class="w"><h2 id="h-{z["k"]}">{E(z["p"])}</h2><ul class="it">{"".join(li(i) for i in z["i"])}</ul><div class="nx"><h3>작은 것으로 안 풀리면</h3><div class="n3">{"".join(nx(g,z) for g in z["x"])}</div></div></div></section>' for z in S)
wr('jandon/index.html',f'''<!DOCTYPE html><html lang="ko"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>{TX}</title><meta name="description" content="{DX}"><link rel="canonical" href="{U}"><meta property="og:type" content="website"><meta property="og:title" content="{TX}"><meta property="og:description" content="{DX}"><meta property="og:url" content="{U}"><meta property="og:image" content="{U}og.png"><meta name="twitter:card" content="summary_large_image"><meta name="theme-color" content="#1d5c4a"><link rel="icon" href="/jandon/mark.svg" type="image/svg+xml"><link rel="apple-touch-icon" href="/jandon/icon-192.png"><link rel="manifest" href="/jandon/app.webmanifest"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin><link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Do+Hyeon&family=IBM+Plex+Sans+KR:wght@400;700&display=swap"><style>{rd(O+"/s.css").replace(chr(10),"")}</style><script type="application/ld+json">{J(ld)}</script></head><body>
<header><div class="w"><a class="lg" href="/jandon/"><img src="/jandon/mark.svg" alt="" width="44" height="44">잔돈상점 <small lang="en">SMALL CHANGE</small></a><nav aria-label="주요 메뉴"><a href="#pick">고르기</a><a href="/coin/">500가지 모두</a><a href="/total/">지팍스 오르빗</a></nav></div></header>
<main><div class="top"><div class="w"><h1>잔돈으로 급한 일 하나부터</h1><p>무료 도구 {F}가지, 1,000원에서 5,000원까지 {C}가지, 1만 원 점검표 {M}가지를 골라 놓았습니다. 1만 원 아래는 지금 <b>런칭 기념 무료</b>입니다.</p><div id="last" hidden><p></p><a class="go" href="#pick"></a><button type="button" id="fg">기록 지우기</button></div>
<div id="pick"><h2>지금 어떤 일인가요?</h2><ul class="ch">{"".join(f'<li><a href="#{z["k"]}">{E(z["p"])}</a></li>' for z in S)}</ul><div class="fd"><label for="q">이름으로 찾기<input id="q" type="search" maxlength="30" placeholder="예: 퇴직금, 견적, 자막"></label><div role="group" aria-label="값으로 보기"><button type="button" data-f="" aria-pressed="true">모두</button><button type="button" data-f="0" aria-pressed="false">무료</button><button type="button" data-f="1" aria-pressed="false">5,000원까지</button><button type="button" data-f="2" aria-pressed="false">1만 원</button></div></div><p id="n" role="status"></p></div></div></div>
{cards}
<section class="qa"><div class="w"><h2>쓰기 전에</h2>{"".join(f"<details><summary>{a}</summary><p>{b}</p></details>" for a,b in FQ)}</div></section></main>
<footer><div class="w"><p>판매·운영 국회일보사, 대표 조찬우, 사업자등록번호 868-15-02223. 서울 강남구 강남대로92길 31, 6층 6107호. <a href="tel:027833114">02-783-3114</a> <a href="mailto:news@dailypress.co.kr">news@dailypress.co.kr</a></p><p><a href="/coin/">1,000원~5,000원 500가지</a><a href="/total/">지팍스 오르빗</a><a href="/pay/#refund">환불 안내</a><a href="/#privacy">개인정보처리방침</a><a href="/#terms">이용약관</a></p></div></footer>
<script src="/jandon/go.js?v={V}" defer></script><script src="https://baroapp.kr/shared/gip-stat.js?v=1" defer></script><script src="https://baroapp.kr/shared/gip-bug.js?v=6" data-gip-bug="lite" defer></script></body></html>''')
wr('jandon/app.webmanifest',J({'name':'잔돈상점','short_name':'잔돈상점','start_url':'/jandon/','display':'standalone','background_color':'#ffffff','theme_color':'#1d5c4a','icons':[{'src':f'/jandon/icon-{k}.png','sizes':f'{k}x{k}','type':'image/png'} for k in(192,512)]}))
MK='<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 64 64"><circle cx="32" cy="32" r="30" fill="#1d5c4a"/><circle cx="32" cy="32" r="24" fill="none" stroke="#f0b35a" stroke-width="2.5"/><path d="M15 45V39H24V32H33V25H42V18H49V45Z" fill="#f0b35a"/></svg>';wr('jandon/mark.svg',MK)
# 상품 화면마다 한 줄 넣기(뺀 것은 지우기)
TAG=f'<script src="https://www.gipax.kr/jandon/go.js?v={V}" data-jandon defer></script>';want={};miss=[]
for i in N:
    u=i[3]
    if u.startswith('/pay/'):continue
    p=os.path.join(B,u[len('https://baroapp.kr/'):],'index.html') if u.startswith('https://baroapp.kr/') else '.'+u.replace('https://www.gipax.kr','').split('#')[0]+'index.html'
    want[os.path.normpath(p)]=1
    if not os.path.exists(p):miss.append(u)
assert not miss,miss
old=subprocess.run(['grep','-rl','--include=index.html','data-jandon','.',B],capture_output=True,text=True).stdout.split();n=0
for p in set(want)|{os.path.normpath(x) for x in old}:
    s=rd(p);z=re.sub(r'<script src="(?:https://www\.gipax\.kr)?/jandon/go\.js[^>]*data-jandon[^>]*></script>','',s)
    if p in want:k=z.rindex('</body>');z=z[:k]+(TAG if 'baroapp' in p else TAG.replace('https://www.gipax.kr',''))+z[k:]
    if z!=s:open(p,'w',encoding='utf8').write(z);n+=1
s=rd('sitemap.xml')
if f'<loc>{U}</loc>' not in s:open('sitemap.xml','w',encoding='utf8').write(s.replace('</urlset>',f'<url><loc>{U}</loc></url>\n</urlset>'))
if not os.path.exists('jandon/og.png') or '--og' in sys.argv:
    from playwright.sync_api import sync_playwright
    with sync_playwright() as p:
        b=p.chromium.launch();g=b.new_page(viewport=dict(width=1200,height=630));g.set_content('<style>body{margin:0;background:#1d5c4a;color:#fff;font-family:"Noto Sans CJK KR","Noto Sans KR",sans-serif;padding:90px}h1{font-size:96px;line-height:1.2;margin:0 0 80px}p{font-size:40px;margin:0}svg{width:130px;float:right}</style>'+MK.replace('fill="#1d5c4a"','fill="#14443a"')+'<h1>잔돈으로<br>급한 일 하나부터</h1><p>잔돈상점. 무료부터 1만 원까지</p>');g.screenshot(path='jandon/og.png')
        for k in(192,512):g.set_viewport_size(dict(width=k,height=k));g.set_content(f'<style>body{{margin:0}}svg{{width:{k}px;height:{k}px;display:block}}</style>'+MK);g.screenshot(path=f'jandon/icon-{k}.png',omit_background=True)
        b.close()
print('잔돈상점 선반',len(S),'상품',len(N),'무료',F,'5천까지',C,'1만',M,'이은 불편',len(use),'고친 상품 화면',n)
