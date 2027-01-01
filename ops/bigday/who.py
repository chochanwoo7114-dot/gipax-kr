#!/usr/bin/env python3
"""처지로 고르는 한 벌 100 (2027-01-01 대표 지시): /bigday/who/ 사람 20명 x 5벌. 글은 who.txt 한 곳. build.py 가 끝에 부른다.
값은 큰날과 같은 셈(2개 10%, 3~4개 15%, 5개 이상 20% 덜 받고 100원 아래 버림). 있는 상품만 묶고 새 상품을 만들지 않는다.
이야기는 꾸민 장면이라고 화면에 밝힌다. 사지 말라는 줄을 빼지 않는다. 심리 기술은 손님이 정말 한 일만 세고 거짓 재촉을 쓰지 않는다."""
import json,os,re,subprocess,sys,html,hashlib
O=os.path.dirname(os.path.abspath(__file__));G=os.path.dirname(os.path.dirname(O));os.chdir(G);sys.path.insert(0,O);from data import H
E=html.escape;rd=lambda p:open(p,encoding='utf8').read();won=lambda n:f'{n:,}원'
def wr(p,t):os.makedirs(os.path.dirname(p),exist_ok=True);open(p,'w',encoding='utf8').write(t)
COL={'가게':('#0f4c3a','#ffd166','#eef6f1'),'현장':('#74370f','#ffd9a0','#fbf3ea'),'회사':('#1f3a68','#ffd21f','#eef2f9'),'가족':('#5f2a4d','#ffd6e6','#faf1f6'),'집':('#0b4f60','#b9f0e0','#edf6f7'),'일':('#43357a','#ffe08a','#f3f1fa')}
GR=dict(solo='가게',online='가게',factory='현장',build='현장',foreign='현장',clerk='회사',boss='회사',unpaid='회사',heir='회사',carer='가족',far='가족',dementia='가족',tenant='집',landlord='집',newhome='집',rejob='일',startup='일',export='일',officer='일',center='가족')
M=json.loads(subprocess.check_output(['node','-e',"global.window={};require('./pay/products.js');const m={};window.GIPAX_PAY.groups.filter(g=>g.id!=='bigday'&&g.id!=='who').forEach(g=>g.items.forEach(i=>m[i.id]=[i.name,i.price]));console.log(JSON.stringify(m))"]))
W=[];P=[];nm=lambda c:M[c][0].replace('·',', ').replace(' — ',' ')
for l in open(O+'/who.txt',encoding='utf8'):
    l=l.strip()
    if not l or l[0]=='#':continue
    p=l.split('|')
    if l[0]=='@':
        assert len(p)==9,l;w=dict(s=p[0][1:],n=p[1],near=int(p[2]),m=p[3],d=p[4],x=p[5],f=[t.split('>') for t in p[6:]],g=[]);W.append(w)
        for n,u,_ in w['f']:assert os.path.exists('.'+u+('index.html' if u.endswith('/') else '')) and '옮겼습니다' not in rd('.'+u+('index.html' if u.endswith('/') else ''))[:3000],(w['s'],u)
    else:
        assert len(p)==5,l;cs=p[2].split(',');s=sum(M[c][1] for c in cs);r=10 if len(cs)<3 else 15 if len(cs)<5 else 20;v=s*(100-r)//10000*100
        q=f"WHO-{w['s'].upper()}-{len(w['g'])+1}";w['g'].append((q,p[0],v,s,p[1],cs,p[3],p[4]));P.append((q,p[0],v,s,p[1],cs,w))
old={frozenset(c) for h in H for _,_,c in h['p']};sets=[frozenset(p[5]) for p in P]
assert len(W)==20 and all(len(w['g'])==5 for w in W) and len(set(sets))==100 and not set(sets)&old and len({p[1] for p in P})==100 and set(GR)=={w['s'] for w in W}
bad=re.compile(r'최초|최고의|유일|1위|100%|무조건|반드시 성공|마감 임박|선착순');t=rd(O+'/who.txt');assert not bad.search(t),bad.search(t)
V=hashlib.md5((rd(O+'/style.css')+rd(O+'/who.css')+rd(O+'/who.js')).encode()).hexdigest()[:6]
wr('bigday/who/who.css',rd(O+'/who.css'));wr('bigday/who/who.js',rd(O+'/who.js'))
def head(t,d,u,c,ld):return f'<!DOCTYPE html><html lang="ko"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>{E(t)}</title><meta name="description" content="{E(d)}"><link rel="canonical" href="https://www.gipax.kr{u}"><meta property="og:type" content="website"><meta property="og:title" content="{E(t)}"><meta property="og:description" content="{E(d)}"><meta property="og:url" content="https://www.gipax.kr{u}"><meta property="og:image" content="https://www.gipax.kr/bigday/who/og.png"><meta name="twitter:card" content="summary_large_image"><meta name="theme-color" content="{c[0]}"><link rel="icon" href="/bigday/mark.svg" type="image/svg+xml"><link rel="apple-touch-icon" href="/bigday/icon-192.png"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin><link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Gowun+Batang:wght@700&family=Noto+Sans+KR:wght@400;700&display=swap"><link rel="stylesheet" href="/bigday/style.css?v={V}"><link rel="stylesheet" href="/bigday/who/who.css?v={V}"><style>:root{{--c:{c[0]};--a:{c[1]};--s:{c[2]};--f:"Gowun Batang"}}</style><script type="application/ld+json">{json.dumps(ld,ensure_ascii=False,separators=(",",":")).replace("</","<"+chr(92)+"/")}</script></head>'
FOOT='<footer><div class="w"><p style="margin:0">판매 국회일보사, 대표 조찬우, 사업자등록번호 868-15-02223. 서울 강남구 강남대로92길 31, 6층 6107호. 이 안내는 2027년 1월 1일에 만들었습니다. 고객센터 <a href="tel:02-783-3114">02-783-3114</a></p><p><a href="/bigday/">큰날</a><a href="/bigday/who/">처지로 고르기</a><a href="/pay/">결제 센터</a><a href="/pay/#refund">환불 안내</a><a href="/#privacy">개인정보처리방침</a><a href="/#terms">이용약관</a></p></div></footer>'
TAIL=f'<script src="/bigday/who/who.js?v={V}"></script><script src="/lib/askai.js?v=1" defer></script><script src="https://baroapp.kr/shared/gip-bug.js?v=6" data-gip-bug="lite" data-gip-set="nopop" defer></script></body></html>'
LOGO='<img src="/bigday/mark.svg" alt="" width="40" height="40">'
NOTE='짧은 이야기는 있을 법한 장면을 그린 것이고 실제 손님의 사연이 아닙니다.'
for w in W:
    u=f"/bigday/who/{w['s']}/";c=COL[GR[w['s']]];f0=w['f'][0]
    ld={'@context':'https://schema.org','@graph':[{'@type':'CollectionPage','name':w['n'],'url':'https://www.gipax.kr'+u,'description':w['m'],'inLanguage':'ko'},{'@type':'BreadcrumbList','itemListElement':[{'@type':'ListItem','position':i,'name':a,'item':'https://www.gipax.kr'+b} for i,(a,b) in enumerate([('큰날','/bigday/'),('처지로 고르기','/bigday/who/'),(w['n'],u)],1)]}]}
    fr=''.join(f'<li><a href="{b}" data-free="{i}"><b>{E(a)}</b><span>{E(z)}</span></a></li>' for i,(a,b,z) in enumerate(w['f']))
    gd=''.join(f'<article class="kit" id="{q}"><div><h3>{E(n)}</h3><p class="for">{E(a)}께</p><p class="st">{E(y)}</p><p class="no"><b>이런 분은 사지 마세요</b> {E(z)}</p></div><div class="buy"><ul>{"".join(f"<li>{E(nm(x))}</li>" for x in cs)}</ul><p class="pr">{won(v)}<small>따로 사면 {won(s)}, {won(s-v)} 덜 냅니다</small></p><p class="bt"><button type="button" class="b" data-id="{q}">담기</button> <a class="b o" href="/pay/#{q}">자세히</a></p></div></article>' for q,n,v,s,a,cs,y,z in w['g'])
    oth=''.join(f'<a href="/bigday/who/{x["s"]}/">{E(x["n"])}</a>' for x in W if x is not w and GR[x['s']]==GR[w['s']])+'<a href="/bigday/who/">스무 사람 모두 보기</a>'
    wr('.'+u+'index.html',head(f"{w['n']}: {w['m']} | 큰날",f"{w['n']}께. 무료 도구 셋부터 써 보시고, 벅찬 일만 다섯 벌 가운데 고르세요. 사지 말아야 할 분도 적었습니다.",u,c,ld)+f'''<body data-who="{w['s']}"><header class="top"><div class="w"><a href="/bigday/">{LOGO}큰날</a><nav class="r"><a href="#free">무료 도구</a><a href="#when">시간 정하기</a><a href="#kits">다섯 벌</a><a id="bag" href="/global/cart/" hidden>장바구니</a></nav></div></header><main><div class="hero"><div class="w one"><div><p class="who">{E(w['n'])}</p><h1>{E(w['m'])}</h1><p>{E(w['d'])}</p></div></div></div>
<div class="steps"><ol class="w" id="steps"><li class="on">내 처지를 골랐습니다</li><li>무료로 하나 해 보기</li><li>할 시간 정하기</li><li>벅찬 것만 고르기</li></ol></div>
<section class="w" id="free"><h2>돈 들이기 전에, 이 셋부터</h2><p>가입하지 않고 씁니다. 여기서 풀리면 아래 상품은 사지 않으셔도 됩니다.</p><ul class="fr">{fr}</ul></section>
<section class="w" id="when"><h2>언제 하실지 적어 두세요</h2><p>시간까지 적어 두면 실제로 하게 될 때가 많습니다. 달력에 넣을 파일을 드립니다.</p><form class="d" id="wf" data-u="https://www.gipax.kr{f0[1]}" data-n="{E(f0[0])}"><label>할 날과 시간<input type="datetime-local" id="wt" required></label><button class="b">달력에 넣기</button><button type="button" class="b o" id="wsh" data-t="{E(w['n'])}께. {E(w['m'])}">같은 처지인 분께 보내기</button></form><p id="wo" role="status"></p></section>
<div class="care"><div class="w"><h2>저희가 못 하는 것</h2><p>{E(w['x'])}</p><p>이 약속은 국회일보사 대표 조찬우가 책임집니다. 전화 <a href="tel:02-783-3114">02-783-3114</a></p></div></div>
<section class="w" id="kits"><h2>그래도 벅찬 일은 덜어 드립니다</h2><p>이미 따로 파는 서식, 교재, 점검 보고서를 처지에 맞게 묶었습니다. {NOTE}</p>{gd}<p class="s">값은 부가세 포함입니다. 서두르실 까닭이 없습니다. 내일 사셔도 값은 같습니다. 법률, 세무, 노무 대리와 진료는 하지 않습니다.</p></section>
<section class="w"><h2>옆 사람의 하루</h2><p class="nx">{oth}</p></section></main>{FOOT}{TAIL}''')
hubc=('#1c1c22','#ffd21f','#f4f4f5');D='혼자 가게를 보는 사장님부터 부모님을 돌보는 분까지 스무 사람. 내 처지를 고르면 무료 도구 셋과 꼭 맞는 한 벌 다섯이 나옵니다.'
sec=''.join(f'<section class="w"><h2>{g}</h2><ul class="ppl" style="--c:{COL[k][0]}">'+''.join(f'<li><a href="/bigday/who/{w["s"]}/"><b>{E(w["n"])}</b><span>{E(w["m"])}</span></a></li>' for w in W if GR[w['s']]==k)+'</ul></section>' for k,g in [('가게','가게를 꾸리는 분'),('현장','현장과 공장에서 일하는 분'),('회사','회사를 이끌고 챙기는 분'),('가족','가족과 어르신을 돌보는 분'),('집','집에서 시작되는 걱정'),('일','새 길을 찾는 분과 기관')])
wr('bigday/who/index.html',head('처지로 고르는 한 벌 100 | 큰날',D,'/bigday/who/',hubc,{'@context':'https://schema.org','@type':'CollectionPage','name':'처지로 고르는 한 벌 100','url':'https://www.gipax.kr/bigday/who/','description':D,'inLanguage':'ko'})+f'''<body><header class="top"><div class="w"><a href="/bigday/">{LOGO}큰날</a><nav class="r"><a href="/bigday/">날짜로 고르기</a><a href="/bigday/world/" lang="en">In 54 languages</a><a id="bag" href="/global/cart/" hidden>장바구니</a></nav></div></header><main><div class="hero"><div class="w one"><div><h1>상품 이름 말고, 내 처지로 고르세요</h1><p>{D}</p></div></div></div>{sec}
<div class="care" id="story"><div class="w"><h2>왜 이런 묶음을 만들었나</h2><p>1997년 3월, 창간 동지 셋과 신문을 냈습니다. 그해 겨울 외환위기가 왔습니다. 그 겨울을 넘긴 사람이 지금 큰날을 책임집니다. 그래서 큰날은 응원 대신 순서를 드립니다.</p><p>무엇을 사라는 말보다 사지 말아야 할 분을 먼저 적습니다. 무료로 풀리는 일은 무료로 끝내시고, 벅찬 일만 맡기세요.</p><p>국회일보사 대표 조찬우</p></div></div></main>{FOOT}{TAIL}''')
# 상품표, 승인 서버, 묶음, 찾기 자료
q=lambda s:s.replace("'","\\'")
grp="    { id: 'who', brand: '큰날 · 처지로 고르는 한 벌', home: 'https://www.gipax.kr/bigday/who/',\n      note: '이미 따로 파는 서식, 교재, 점검 보고서를 쓰는 분의 처지에 맞게 묶은 상품입니다. 법률·세무·노무 대리, 진단과 치료, 투자 판단은 하지 않습니다.',\n      deliver: '신청하신 뒤 2영업일 안에 담당자가 연락해 드릴 자료와 날짜를 정하고, 묶음에 든 것을 이메일로 차례로 보내 드립니다. 작업을 시작하기 전에 취소하면 전액 환불합니다. 자동으로 다시 결제되지 않습니다. 결제 금액은 부가세 포함입니다.',\n      items: [\n"+',\n'.join(f"        {{ id: '{c}', name: '{q(n)}', price: {v}, desc: '{q(a)}께 — {q(', '.join(M[x][0]+(' 문서' if x=='CASH-REPORT' else '') for x in cs))} · 따로 사면 {won(s)} · 공급가 {won(round(v/1.1))} + 부가세' }}" for c,n,v,s,a,cs,w in P)+'\n      ]},\n'
s=rd('pay/products.js');s=re.sub(r"    \{ id: 'who'.*?\n      \]\},\n",'',s,flags=re.S);a="    { id: 'webstudio'";assert s.count(a)==1;s=s.replace(a,grp+a)
if "'who'" not in s[s.index('consultTiers'):s.index('\n',s.index('consultTiers'))]:s=s.replace("consultTiers: { B: [","consultTiers: { B: ['who',",1)
open('pay/products.js','w',encoding='utf8').write(s)
s=rd('pay/worker/bundle.js');m=re.search(r'BUNDLE = (\{.*?\});',s,re.S);B={k:v for k,v in json.loads(m[1]).items() if not k.startswith('WHO-')};B.update({p[0]:p[5] for p in P});open('pay/worker/bundle.js','w',encoding='utf8').write(s[:m.start(1)]+json.dumps(B)+s[m.end(1):])
s=rd('pay/worker/confirm.js');s=re.sub(r"  'WHO-SOLO-1'[^\n]*\n",'',s);a="  'WEB-SITE': 1089000";assert s.count(a)==1;open('pay/worker/confirm.js','w',encoding='utf8').write(s.replace(a,'  '+', '.join(f"'{p[0]}': {p[2]}" for p in P)+', // 처지로 고르는 한 벌\n'+a))
f=json.loads(rd('200/find.json'));f['p']=[p for p in f['p'] if not p[0].startswith('WHO-')]+[[c,n,f"{a}께: "+', '.join(nm(x) for x in cs),v,w['near'],'/pay/#'+c] for c,n,v,s,a,cs,w in P];f['a']=[x for x in f['a'] if not x[2].startswith('/bigday/who/')]+[[w['n'],w['m']+'. 무료 도구 셋과 한 벌 다섯',f"/bigday/who/{w['s']}/"] for w in W];wr('200/find.json',json.dumps(f,ensure_ascii=False,separators=(',',':')))
s=rd('sitemap.xml')
for u in ['/bigday/who/']+[f"/bigday/who/{w['s']}/" for w in W]:
    if f'kr{u}</loc>' not in s:s=s.replace('</urlset>',f'<url><loc>https://www.gipax.kr{u}</loc></url>\n</urlset>')
open('sitemap.xml','w',encoding='utf8').write(s)
h=rd('bigday/index.html')
if 'id="towho"' not in h:
    a='</section></main>';assert h.count(a)==1;h=h.replace(a,'</section><section class="w" id="towho"><h2>날이 아니라 처지로 찾으시나요</h2><p>혼자 가게를 보는 분, 부모님을 돌보는 분, 처음 대표가 된 분. 스무 사람의 처지에 맞춘 한 벌 100가지가 있습니다.</p><p class="row"><a class="b" href="/bigday/who/">내 처지로 고르기</a></p></section></main>');open('bigday/index.html','w',encoding='utf8').write(h)
if not os.path.exists('bigday/who/og.png') or '--img' in sys.argv:
    from playwright.sync_api import sync_playwright
    with sync_playwright() as p:
        b=p.chromium.launch();g=b.new_page(viewport=dict(width=1200,height=630));g.set_content('<style>body{margin:0;background:#1c1c22;color:#fff;font-family:"Noto Serif CJK KR","Noto Sans CJK KR",serif;padding:70px 80px;height:490px;display:flex;flex-direction:column;justify-content:space-between;word-break:keep-all}h1{font-size:82px;line-height:1.25;margin:0}p{font-size:34px;margin:0;color:#ffd21f;font-family:"Noto Sans CJK KR"}</style><h1>상품 이름 말고,<br>내 처지로 고르세요</h1><p>스무 사람의 하루, 한 벌 100가지. gipax.kr/bigday/who</p>');g.screenshot(path='bigday/who/og.png');b.close()
print('처지',len(W),'묶음',len(P),'값',min(p[2] for p in P),max(p[2] for p in P))
