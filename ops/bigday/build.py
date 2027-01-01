#!/usr/bin/env python3
"""큰날: 하루를 정하면 할 일이 날짜로 나오고, 그 일마다 이미 있는 홈과 앱을 여는 홈 10곳 (2026-12-28 대표 지시).
내용은 data.py. 상품은 홈마다 10개(있는 상품 5 + 있는 상품을 묶은 것 5). 묶음 값 = 따로 살 때 합계에서 2개 10%, 3~4개 15%, 5개 이상 20% 를 뺀 값(100원 아래 버림).
고친 뒤: python3 ops/bigday/build.py && python3 ops/growth/find200.py && python3 ops/growth/desk200.py && node ops/next/check.js, 그리고 top100."""
import json,os,re,subprocess,sys,html,hashlib
O=os.path.dirname(os.path.abspath(__file__));G=os.path.dirname(os.path.dirname(O));os.chdir(G);sys.path.insert(0,O);from data import H
E=html.escape;J=lambda o:json.dumps(o,ensure_ascii=False,separators=(',',':')).replace('</','<\\/');rd=lambda p:open(p,encoding='utf8').read();won=lambda n:f'{n:,}원'
def wr(p,t):os.makedirs(os.path.dirname(p),exist_ok=True);open(p,'w',encoding='utf8').write(t)
M=json.loads(subprocess.check_output(['node','-e',"global.window={};require('./pay/products.js');const m={};window.GIPAX_PAY.groups.filter(g=>g.id!=='bigday').forEach(g=>g.items.forEach(i=>m[i.id]=[i.name,i.price,i.desc]));console.log(JSON.stringify(m))"]))
V=hashlib.md5((rd(O+'/style.css')+rd(O+'/app.js')).encode()).hexdigest()[:6]
def short(d):return re.split(r' · 공급가',d)[0].replace(' — ',': ').replace('·',', ').strip()
P=[];PH={}
for h in H:
    a=[(c,M[c][0].replace('·',', ').replace(' — ',' '),short(M[c][2]),M[c][1],0,'') for c in h['e']]
    for i,(n,w,cs) in enumerate(h['p'],1):
        s=sum(M[c][1] for c in cs);r=10 if len(cs)<3 else 15 if len(cs)<5 else 20;v=s*(100-r)//10000*100;q=f"BIG-{h['s'].upper()}-{i}"
        a.append((q,n,(lambda w:w+('을' if (ord(w.rstrip(')')[-1])-0xac00)%28 else '를'))(', '.join(M[c][0].replace('·',', ') for c in cs))+' 함께 드립니다.',v,s,w));P.append((q,n,v,s,w,cs,h))
    assert len(a)==10 and len({x[0] for x in a})==10,h['s'];PH[h['s']]=a
assert len(P)==50 and len({p[1] for p in P})==50
mark=lambda h,x='':f'<svg {x}viewBox="0 0 96 96" role="img" aria-label="{h["n"]}"><rect x="8" y="12" width="80" height="76" rx="6" fill="{h["c"][0]}"/><path d="M8 18a6 6 0 0 1 6-6h68a6 6 0 0 1 6 6v8H8z" fill="{h["c"][2]}"/><g fill="none" stroke="#fff" stroke-width="4" stroke-linejoin="round" stroke-linecap="round">{h["g"]}</g></svg>'
FONT=lambda fs:'<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin><link rel="stylesheet" href="https://fonts.googleapis.com/css2?'+'&'.join('family='+f for f in fs)+'&family=Noto+Sans+KR:wght@400;700&display=swap">'
def head(t,d,u,h,fs,ld):return f'<!DOCTYPE html><html lang="ko"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>{E(t)}</title><meta name="description" content="{E(d)}"><link rel="canonical" href="https://www.gipax.kr{u}"><meta property="og:type" content="website"><meta property="og:title" content="{E(t)}"><meta property="og:description" content="{E(d)}"><meta property="og:url" content="https://www.gipax.kr{u}"><meta property="og:image" content="https://www.gipax.kr{u}og.png"><meta name="twitter:card" content="summary_large_image"><meta name="theme-color" content="{h["c"][0]}"><link rel="icon" href="{u}mark.svg" type="image/svg+xml"><link rel="apple-touch-icon" href="{u}icon-192.png"><link rel="manifest" href="{u}app.webmanifest">{FONT(fs)}<link rel="stylesheet" href="/bigday/style.css?v={V}"><style>:root{{--c:{h["c"][0]};--a:{h["c"][2]};--s:{h["c"][3]};--f:"{h["f"].split("|")[1]}"}}</style><script type="application/ld+json">{J(ld)}</script></head>'
FOOT='<footer><div class="w"><p style="margin:0">판매 국회일보사, 대표 조찬우, 사업자등록번호 868-15-02223. 서울 강남구 강남대로92길 31, 6층 6107호. 고객센터 <a href="tel:02-783-3114">02-783-3114</a></p><p><a href="/bigday/">큰날 모두 보기</a><a href="/pay/">결제 센터</a><a href="/pay/#refund">환불 안내</a><a href="/#privacy">개인정보처리방침</a><a href="/#terms">이용약관</a></p></div></footer>'
TAIL='<script src="/lib/askai.js?v=1" defer></script><script src="https://baroapp.kr/shared/gip-bug.js?v=6" data-gip-bug="lite" data-gip-set="nopop" defer></script></body></html>'
wr('bigday/style.css',rd(O+'/style.css'));wr('bigday/app.js',rd(O+'/app.js'))
def man(u,n,h):wr('.'+u+'app.webmanifest',J(dict(name=n,short_name=n,start_url=u,scope=u,display='standalone',lang='ko',background_color='#ffffff',theme_color=h['c'][0],icons=[dict(src=f'{u}icon-{z}.png',sizes=f'{z}x{z}',type='image/png') for z in(192,512)])));wr('.'+u+'mark.svg',mark(h,'xmlns="http://www.w3.org/2000/svg" '))
for h in H:
    u=f"/bigday/{h['s']}/";n=h['n'];pr=PH[h['s']]
    ld={'@context':'https://schema.org','@graph':[{'@type':'WebApplication','name':n,'url':'https://www.gipax.kr'+u,'applicationCategory':'LifestyleApplication','operatingSystem':'Web','inLanguage':'ko','description':h['d'],'offers':{'@type':'Offer','price':'0','priceCurrency':'KRW'}},{'@type':'BreadcrumbList','itemListElement':[{'@type':'ListItem','position':1,'name':'큰날','item':'https://www.gipax.kr/bigday/'},{'@type':'ListItem','position':2,'name':n,'item':'https://www.gipax.kr'+u}]}]}
    st=''.join(f'<li><div class="when"><span class="wd">{"그날" if not a else f"{abs(a)}일 "+("전" if a<0 else "뒤")}</span><small></small></div><input type="checkbox" id="k{i}" aria-label="{E(t)} 했음"><div><h3><label for="k{i}" style="font:inherit">{E(t)}</label></h3><p>{E(w)}</p></div><a class="go" href="{l}">{E(ap)}</a></li>' for i,(a,t,w,ap,l) in enumerate(h['t']))
    if h['calc']:
        q,fs,js=h['calc'];tool=f'<h2>{q}</h2><form id="cf" onsubmit="return false">'+''.join(f'<label>{E(a)}<input type="number" inputmode="decimal" min="0" step="any" value="{b}"></label>' for a,b in fs)+f'</form><div id="out" role="status"></div><script>window.BIGCALC=function(a,b,c,d,e,W){{{js}}}</script>'
    else:tool='<h2>먼저 찾는 서류 열 가지, 있는 것에 표시하세요</h2><div class="ck" id="ck">'+''.join(f'<label><input type="checkbox">{E(x)}</label>' for x in h['ck'])+'</div><div id="out" role="status"></div>'
    rows=''.join(f'<tr><th scope="row">{E(a)}</th><td><p>{"<b>"+E(w)+"</b><br>" if w else ""}{E(d)}</p></td><td class="pr">{won(v)}{f"<small>따로 사면 {won(s)}<br>{won(s-v)} 덜 냅니다</small>" if s else ""}</td><td class="bt"><button type="button" class="b" data-id="{c}">담기</button> <a class="b o" href="/pay/#{c}">자세히</a></td></tr>' for c,a,d,v,s,w in pr[5:]+pr[:5])
    oth=''.join(f'<a href="/bigday/{x["s"]}/" style="background:{x["c"][0]}">{mark(x)}{x["n"]}</a>' for x in H if x is not h)
    wr('.'+u+'index.html',head(f"{n}: {h['h1']} | 큰날",h['d'],u,h,[h['f'].split('|')[0]],ld)+f'''<body><header class="top"><div class="w"><a href="/bigday/">{mark(h,'width="40" height="40" ')}{n}</a><nav class="r"><a href="#plan">할 일</a><a href="#tool">셈해 보기</a><a href="#goods">상품 10가지</a><a id="bag" href="/global/cart/" hidden>장바구니</a></nav></div></header><main><div class="hero"><div class="w"><div><h1>{h['h1']}</h1><p>{h['d']}</p><form class="d" id="df"><label>{h['l']}<input type="date" id="dt" min="2020-01-01" max="2099-12-31" required></label><button class="b">할 일 날짜 보기</button></form></div><div class="sheet" aria-hidden="true"><i id="sm"></i><div class="day" id="sd"></div><b id="sw"></b></div></div></div>
<section class="w" id="plan"><h2>{n}까지 할 일 {len(h['t'])}가지</h2><p id="st" role="status"></p><ol class="plan">{st}</ol><div class="row"><button type="button" class="b" id="ics">내 달력에 넣기</button><button type="button" class="b o" id="sh">가족이나 직원에게 보내기</button><button type="button" class="b o" id="pr">인쇄</button></div><p class="s">날짜와 표시는 이 기기에만 저장됩니다. 법으로 정한 기한은 바뀔 수 있으니 신고하기 전에 맡은 기관에서 한 번 더 확인하세요.</p></section>
<div class="calc" id="tool"><div class="w">{tool}</div></div>
<section class="w goods" id="goods"><h2>혼자 하기 벅찬 일은 맡기거나 서식으로 덜어 내세요</h2><p>위 할 일과 셈하기는 무료입니다. 아래 상품은 서식, 점검 보고서, 실행표입니다. 한 벌은 따로 파는 상품을 묶어 값을 낮춘 것입니다.</p><table class="g"><tbody>{rows}</tbody></table><p class="s">값은 부가세 포함입니다. 카드 결제는 준비하고 있어 지금은 신청을 받고 담당자가 연락드립니다. 법률, 세무, 노무 대리와 진료는 하지 않습니다.</p></section>
<section class="w"><h2>다른 큰날도 준비하세요</h2><div class="other">{oth}</div></section></main>{FOOT}<script type="application/json" id="bd">{J(dict(s=h['s'],n=n,off=h['off'],t=[t[0] for t in h['t']]))}</script><script src="/bigday/app.js?v={V}"></script>{TAIL}''');man(u,n,h)
hub=dict(H[2],n='큰날',s='',c=('#1c1c22','#ffffff','#ffd21f','#f4f4f5'),f='Do+Hyeon|Do Hyeon',g='<path d="m32 58 11 11 22-25"/>');ap=len({t[4] for h in H for t in h['t']})
li=''.join(f'<li><a href="/bigday/{h["s"]}/" style="--c:{h["c"][0]};--f:\'{h["f"].split("|")[1]}\'">{mark(h)}<b>{h["n"]}</b><p>{h["d"]}</p><em>할 일 {len(h["t"])}가지</em></a></li>' for h in H)
D='첫 직원이 오는 날, 가게 여는 날, 이사하는 날, 부모님 퇴원하는 날. 날짜 하나만 넣으면 할 일이 차례로 나오고, 일마다 바로 쓰는 앱이 열립니다.'
wr('bigday/index.html',head('큰날: 날짜 하나를 넣으면 할 일이 차례로 나옵니다 | 지팍스 오르빗',D,'/bigday/',hub,[h for h in dict.fromkeys(['Do+Hyeon']+[h['f'].split('|')[0] for h in H])],{'@context':'https://schema.org','@type':'CollectionPage','name':'큰날','url':'https://www.gipax.kr/bigday/','description':D,'inLanguage':'ko'})+f'''<body><header class="top"><div class="w"><a href="/bigday/">{mark(hub,'width="40" height="40" ')}큰날</a><nav class="r"><a href="/pay/#BIG-HIRE-1">상품</a><a href="/200/">지팍스 오르빗 200홈</a></nav></div></header><main><div class="hero"><div class="w" style="grid-template-columns:minmax(0,1fr)"><div><h1>큰일은 하루에 오지 않습니다</h1><p>{D}</p><p><a class="b" href="#days">내 큰날 고르기</a></p></div></div></div><section class="w" id="days"><h2>어떤 날이 다가오나요</h2><p>열 홈이 앱 {ap}개를 날짜 순서로 이어 줍니다. 가입하지 않고 무료로 씁니다.</p><ul class="hub">{li}</ul></section></main>{FOOT}{TAIL}''');man('/bigday/','큰날',hub)
# 상품표, 승인 서버, 200홈 상품 자료
q=lambda s:s.replace("'","\\'")
grp="    { id: 'bigday', brand: '큰날 · 날짜로 준비하는 한 벌', home: 'https://www.gipax.kr/bigday/',\n      note: '이미 따로 파는 서식, 점검 보고서, 실행표를 한 번에 묶은 상품입니다. 법률·세무·노무 대리, 진단과 치료, 투자 판단은 하지 않습니다.',\n      deliver: '신청하신 뒤 2영업일 안에 담당자가 연락해 드릴 자료와 날짜를 정하고, 묶음에 든 것을 이메일로 차례로 보내 드립니다. 작업을 시작하기 전에 취소하면 전액 환불합니다. 자동으로 다시 결제되지 않습니다. 결제 금액은 부가세 포함입니다.',\n      items: [\n"+',\n'.join(f"        {{ id: '{c}', name: '{q(n)}', price: {v}, desc: '{q(w)}께 — {q(', '.join(M[x][0] for x in cs))} · 따로 사면 {won(s)} · 공급가 {won(round(v/1.1))} + 부가세' }}" for c,n,v,s,w,cs,h in P)+",\n        { id: 'BIG-Y1', name: '우리 집과 가게 큰날 1년 달력', price: 22000, desc: '이사, 개업, 월급날처럼 챙길 날이 많은 분께. 날짜를 넣으면 열두 달 할 일이 놓이고, 휴대폰 달력 알림과 기록장, 엑셀, 인쇄용 PDF를 함께 받아 1년 동안 씁니다. 자동으로 다시 결제되지 않습니다 · 공급가 20,000원 + 부가세' }"+'\n      ]},\n' # BIG-Y1 은 묶음이 아닌 1년 달력(지우지 않는다)
s=rd('pay/products.js');s=re.sub(r"    \{ id: 'bigday'.*?\n      \]\},\n",'',s,flags=re.S);a="    { id: 'webstudio'";assert s.count(a)==1;s=s.replace(a,grp+a)
if "'bigday'" not in s[s.index('consultTiers'):s.index('\n',s.index('consultTiers'))]:s=s.replace("consultTiers: { B: [","consultTiers: { B: ['bigday',",1)
open('pay/products.js','w',encoding='utf8').write(s)
BUN={p[0]:p[5] for p in P};BUN['SUB-DUTY-Y1']=['SUB-DUTY-M1'];wr('pay/worker/bundle.js','// 묶음 상품 안에 든 상품(ops/bigday/build.py 가 씁니다). 결제가 끝나면 안에 든 파일의 열쇠를 모두 드립니다\nexport const BUNDLE = '+json.dumps(BUN)+';\n')
s=rd('pay/worker/confirm.js');s=re.sub(r"  'BIG-HIRE-1'[^\n]*\n",'',s);a="  'WEB-SITE': 1089000";assert s.count(a)==1;s=s.replace(a,'  '+', '.join(f"'{p[0]}': {p[2]}" for p in P)+', // 큰날 묶음\n'+a);open('pay/worker/confirm.js','w',encoding='utf8').write(s)
f=json.loads(rd('200/find.json'));f['p']=[p for p in f['p'] if not p[0].startswith('BIG-') or p[0]=='BIG-Y1']+[[c,n,f"{w}께: "+', '.join(M[x][0].replace('·',', ') for x in cs),v,h['near'],'/pay/#'+c] for c,n,v,s,w,cs,h in P];f['a']=[x for x in f['a'] if not x[2].startswith('/bigday/')]+[[h['n']+': '+h['h1'],h['d'],f"/bigday/{h['s']}/"] for h in H];wr('200/find.json',json.dumps(f,ensure_ascii=False,separators=(',',':')))
s=rd('sitemap.xml')
for u in ['/bigday/']+[f"/bigday/{h['s']}/" for h in H]:
    if f'kr{u}</loc>' not in s:s=s.replace('</urlset>',f'<url><loc>https://www.gipax.kr{u}</loc></url>\n</urlset>')
open('sitemap.xml','w',encoding='utf8').write(s)
if '--img' in sys.argv:
    from playwright.sync_api import sync_playwright
    with sync_playwright() as pw:
        b=pw.chromium.launch()
        for h in H+[hub]:
            d='bigday/'+(h['s']+'/' if h['s'] else '')
            for z in(192,512):
                g=b.new_page(viewport=dict(width=z,height=z));g.set_content(f'<style>body{{margin:0;background:#fff}}svg{{width:100vw;display:block}}</style>'+mark(h));g.screenshot(path=f'{d}icon-{z}.png');g.close()
            t=h.get('h1') if h['s'] else '큰일은 하루에 오지 않습니다'
            g=b.new_page(viewport=dict(width=1200,height=630));g.set_content(f'<style>body{{margin:0;background:{h["c"][0]};color:#fff;font-family:"Noto Sans CJK KR","Noto Sans KR",sans-serif;padding:70px 80px;word-break:keep-all}}h1{{font-size:78px;line-height:1.25;margin:0;height:400px;max-width:1040px}}div{{display:flex;align-items:center;gap:22px;font-size:40px;font-weight:700}}svg{{width:92px}}</style><h1>{t}</h1><div>{mark(h)}{h["n"]}</div>');g.screenshot(path=f'{d}og.png');g.close()
        b.close()
print('홈',len(H),'묶음',len(P),'잇는 앱',ap,'값',min(p[2] for p in P),max(p[2] for p in P))
# 이야기와 '이런 분은 사지 마세요', 해외 안내 (2027-01-01)
import subprocess
for x in ('care.py','who.py','world.py'):subprocess.run(['python3',os.path.dirname(os.path.abspath(__file__))+'/'+x],check=True)
