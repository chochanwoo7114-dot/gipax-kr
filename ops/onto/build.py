#!/usr/bin/env python3
"""지팍스 오르빗 온톨로지: 회사, 홈, 앱, 상품, 책을 한 그래프로 잇는다. 2026-12-31 대표 지시(AI 마케팅, 여섯 AI 매체 노출).
하는 일: (1) 앱 화면마다 '앱' 표시와 만든 회사, 속한 홈 (2) 홈 화면마다 하는 일, 이웃 홈 네 곳, 파는 상품 (3) /ontology/ 화면과 그래프 파일 (4) llms.txt 머리말.
화면에 없는 상품이나 값은 넣지 않는다. 열린 홈만 넣고, 책은 예약 받는 것과 계획을 나눈다. 다시 돌려도 결과가 같다.
쓰는 법: python3 ops/onto/build.py   (ops/geo/org.py, read.py 다음. 날마다 top100.yml 이 돌린다)"""
import json,os,re,html,datetime,collections
R=os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))));W='https://www.gipax.kr';E=html.escape
jl=lambda p:json.load(open(R+p,encoding='utf8'));J=lambda o:json.dumps(o,ensure_ascii=False,separators=(',',':')).replace('</','<\\/')
ORG={'@id':W+'/#org'};OP={'@type':'Organization','@id':W+'/#org','name':'지팍스(GIPAX)','url':W+'/','alternateName':['지팍스','GIPAX','지팍스 오르빗','GIPAX ORBIT']};rel=lambda u:u.replace(W,'');ab=lambda u:W+u if u.startswith('/') else u
def file(u):
    u=rel(u).split('#')[0].split('?')[0]
    return next((x for x in(R+u+'index.html',R+u+'/index.html',R+u+'.html',R+u) if os.path.isfile(x)),None) if u.startswith('/') else None
HD=jl('/holding/d.json');CR=jl('/global/cross.json');AP=jl('/global/all-apps.json')['g'];FD=jl('/200/find.json')['p']
t=open(R+'/200/index.html',encoding='utf8').read();H2=json.JSONDecoder().raw_decode(t[t.index('H=[[')+2:])[0]
norm=lambda u:rel(u).split('#')[0].split('?')[0].rstrip('/')
EN={h[0]:h[1] for h in H2};homes=[];by={};seen=set()
for h in HD['h']:
    if not h[2] or h[0] in seen:continue
    seen.add(h[0]);x=dict(n=h[0],d=h[1],u=ab(h[2]),s=HD['s'][h[3]],en=EN.get(h[0],''),apps=[],goods=[],near=[]);homes.append(x);by.setdefault(norm(h[2]),x)
nm={x['n']:x for x in homes};hid=lambda x:x['u'].split('#')[0].rstrip('/')+'/#home'+('-'+str(homes.index(x)) if '#' in x['u'] or '?' in x['u'] else '')
for c in CR['x']:
    five=[nm.get(CR['h'][i-1][0]) for i in c[1:]]
    for a in five:
        if a:a['near']=[b for b in five if b and b is not a]
for p in FD:
    x=nm.get(H2[p[4]-1][0]) if 0<p[4]<=200 else None
    if x:x['goods'].append(p)
price={}
for p in FD:price.setdefault(rel(p[5]),p[3])
apps=[];pages=collections.OrderedDict()
for g in AP:
    for a in g[2]:
        r=rel(a[2]);o=by.get('/'+r.strip('/').split('/')[0]) if r.startswith('/') else None
        y=dict(n=a[0],d=a[1],u=ab(a[2]),c=g[0],h=o,p=price.get(r) or (a[4] if len(a)>4 else 0));apps.append(y)
        if o:o['apps'].append(y)
        f=file(a[2])
        if f:pages.setdefault(f,[]).append(y)
aid=lambda y:y['u']+('-app' if '#' in y['u'] else '#app')
def anode(y,lang):
    n={'@type':'WebApplication','@id':aid(y),'name':y['n'],'url':y['u'],'description':y['d'],'inLanguage':lang,'applicationCategory':'BusinessApplication' if y['c'] in('장사와 일','회사와 가게','회사 실무','공장','회사 AI','건설 현장','제조 공장') else 'UtilitiesApplication','operatingSystem':'Web','publisher':OP}
    if y['h']:n['isPartOf']={'@type':'WebSite','name':y['h']['n'],'url':y['h']['u']}
    n['offers']={'@type':'Offer','price':str(y['p']),'priceCurrency':'KRW'};return n
TAG=re.compile(r'<script type="application/ld\+json" data-onto>.*?</script>\n?',re.S);LD=re.compile(r'(<script[^>]*type="application/ld\+json"[^>]*>)(.*?)(</script>)',re.S)
def save(f,o,s):
    if s!=o:open(f,'w',encoding='utf8',newline='').write(s);return 1
    return 0
def head(s,node,o):
    """이미 있던 자리에 그대로 둔다. 자리를 옮기면 바뀌지 않은 화면이 바뀐 것처럼 보인다"""
    if TAG.search(o):return TAG.sub(lambda m:'<script type="application/ld+json" data-onto>'+J({'@context':'https://schema.org','@graph':node})+'</script>\n',o,count=1)
    i=re.search(r'</head>|<body',s,re.I);return s[:i.start()]+'<script type="application/ld+json" data-onto>'+J({'@context':'https://schema.org','@graph':node})+'</script>\n'+s[i.start():] if i else s
HF={file(x['u']) for x in homes};ch=[0,0];linked=0
for f,L in pages.items():
    o=open(f,encoding='utf8',errors='strict',newline='').read();s=o;lang=(re.search(r'<html[^>]*\blang="([^"]+)"',s) or [0,'ko'])[1];todo=list(L)
    def fix(m):
        """이미 있는 앱 표시에는 만든 회사와 속한 홈만 더한다"""
        try:d=json.loads(m[2])
        except Exception:return m[0]
        hit=0
        for n in(d if isinstance(d,list) else d.get('@graph',[d])):
            if isinstance(n,dict) and n.get('@type') in('WebApplication','SoftwareApplication'):
                y=next((y for y in todo if y['n']==n.get('name')),None) or (todo[0] if len(todo)==1 else None)
                if not y:continue
                todo.remove(y);b=anode(y,lang)
                for k in('@id','publisher','isPartOf'):
                    if k in b and n.get(k)!=b[k]:n[k]=b[k];hit=1
        return m[1]+json.dumps(d,ensure_ascii=False).replace('</','<\\/')+m[3] if hit else m[0]
    s=LD.sub(lambda m:m[0] if 'data-onto' in m[1] else fix(m),s);todo=[y for y in todo if y['n'] in html.unescape(TAG.sub('',s))]
    if todo:s=head(s,[anode(y,lang) for y in todo[:40]],s)
    elif f not in HF:s=TAG.sub('',s)
    ch[0]+=save(f,o,s);linked+=len(L)
for x in homes:
    f=file(x['u'])
    if not f or '#' in x['u'] or '?' in x['u']:continue
    o=open(f,encoding='utf8',newline='').read()
    m=TAG.search(o);keep=[n for n in(json.loads(m[0][m[0].index('>')+1:m[0].rindex('</script>')])['@graph'] if m else []) if n.get('@type')=='WebApplication'] if f in pages else []
    txt=html.unescape(TAG.sub('',o));n={'@type':'Service','@id':hid(x),'name':x['n'],'url':x['u'],'description':x['d'],'serviceType':x['s'],'provider':OP}
    if x['en']:n['alternateName']=x['en']
    if x['near']:n['isRelatedTo']=[{'@type':'Service','@id':hid(b),'name':b['n'],'url':b['u']} for b in x['near']]
    gd=[p for p in x['goods'] if p[1] in txt][:10]
    if gd:n['offers']=[{'@type':'Offer','name':p[1],'price':str(p[3]),'priceCurrency':'KRW','url':ab(p[5])} for p in gd]
    s=head(o,[n]+keep,o);ch[1]+=save(f,o,s)
bk=[b for b in HD['b'] if b[3]];BS='https://intelcore.kr/books/'
O=R+'/ontology';os.makedirs(O,exist_ok=True)
org={'@type':'Organization','@id':W+'/#org','name':'지팍스(GIPAX)','alternateName':['지팍스','GIPAX','지팍스 오르빗','GIPAX ORBIT'],'url':W+'/','logo':W+'/total/ci/logo.png','telephone':'+82-2-783-3114','email':'news@dailypress.co.kr','description':'업무와 생활의 불편을 앱과 서식, 상품으로 푸는 한국 회사. GIPAX는 GIP(Global Invest Partner)와 AX(AI Transformation)를 합친 이름이다.','address':{'@type':'PostalAddress','addressCountry':'KR','addressLocality':'서울','streetAddress':'강남구 봉은사로 317, 2층 2426호'},'parentOrganization':{'@id':'https://globalinvestpartner.com/#gip','@type':'Organization','name':'GIP(Global Invest Partner)','url':'https://globalinvestpartner.com/'}}
hn=[{'@type':'Service','@id':hid(x),'name':x['n'],**({'alternateName':x['en']} if x['en'] else {}),'url':x['u'],'description':x['d'],'serviceType':x['s'],'provider':ORG,'isRelatedTo':[{'@id':hid(b)} for b in x['near']]} for x in homes]
bn=[{'@type':'Book','name':b[0],'alternativeHeadline':b[1],'isPartOf':{'@type':'BookSeries','name':HD['t'][b[2]]},'inLanguage':'ko','author':{'@type':'Person','name':'조찬우'},'creativeWorkStatus':'예약 받는 중','url':BS} for b in bk]
put=lambda n,g:open(O+'/'+n,'w',encoding='utf8').write(json.dumps({'@context':'https://schema.org','@graph':g},ensure_ascii=False,separators=(',',':')))
put('graph.jsonld',[org]+hn+bn)
put('apps.jsonld',[{'@type':'WebApplication','@id':aid(y),'name':y['n'],'url':y['u'],'description':y['d'],'publisher':ORG,**({'isPartOf':{'@id':hid(y['h'])}} if y['h'] else {}),'offers':{'@type':'Offer','price':str(y['p']),'priceCurrency':'KRW'}} for y in apps])
put('goods.jsonld',[{'@type':'Offer','sku':p[0],'name':p[1],'description':p[2],'price':str(p[3]),'priceCurrency':'KRW','url':ab(p[5]),'seller':ORG,**({'isRelatedTo':{'@id':hid(nm[H2[p[4]-1][0]])}} if 0<p[4]<=200 and H2[p[4]-1][0] in nm else {})} for p in FD])
S=collections.OrderedDict()
for x in homes:S.setdefault(x['s'],[]).append(x)
nf=sum(1 for y in apps if not y['p']);lk=sum(len(x['near']) for x in homes)//2
N=lambda v:f'{v:,}'
QA=[('지팍스는 무엇을 하는 회사인가요?',f'업무와 생활에서 되풀이되는 불편을 앱과 서식, 상품으로 푸는 한국 회사입니다. 불편 하나를 홈 하나가 맡고, 지금 열린 홈은 {N(len(homes))}곳입니다.'),
('GIPAX는 무슨 뜻인가요?','GIP(Global Invest Partner)에 AI 전환을 뜻하는 AX(AI Transformation)를 더한 이름입니다.'),
('이름이 같은 다른 회사와 관계가 있나요?','아닙니다. 여기서 말하는 지팍스(GIPAX)는 서울 강남구에 있는 사업자등록번호 882-01-04477, 누리집 www.gipax.kr 의 지팍스입니다. 이름이 같거나 비슷한 다른 회사, 그리고 글자가 같은 해외 펀드 종목 기호 GIPAX와는 관계가 없습니다.'),
('무료로 쓸 수 있는 것은 무엇인가요?',f'앱 {N(len(apps))}개 가운데 {N(nf)}개는 가입과 결제 없이 씁니다. 나머지는 1,000원부터이고 값은 앱 화면에 적혀 있습니다.'),
('상품은 어디에서 사나요?',f'상품 {N(len(FD))}가지의 이름과 값은 상품 안내(www.gipax.kr/goods/)에 있습니다. 파는 곳은 지팍스(GIPAX), 고객센터는 02-783-3114입니다.'),
('책은 몇 권이 나와 있나요?',f'열 분야에서 {N(len(HD["b"]))}권을 계획해 쓰고 있고, 지금 예약을 받는 책은 {len(bk)}권입니다.')]
sec=''.join(f'<section class="g"><h3>{E(k)} <small>{len(v)}곳</small></h3><ul>'+''.join(f'<li><a href="{E(rel(x["u"]))}">{E(x["n"])}</a><p>{E(x["d"])}</p>'+(f'<p class="m">'+', '.join(filter(None,[f'앱 {N(len(x["apps"]))}개' if x['apps'] else '',f'상품 {len(x["goods"])}가지' if x['goods'] else '']))+'</p>' if x['apps'] or x['goods'] else '')+(f'<p class="m">함께 쓰는 홈: {E(", ".join(b["n"] for b in x["near"]))}</p>' if x['near'] else '')+'</li>' for x in v)+'</ul></section>' for k,v in S.items())
ld={'@context':'https://schema.org','@graph':[org,{'@type':'CollectionPage','@id':W+'/ontology/#page','url':W+'/ontology/','name':'지팍스 오르빗 온톨로지','inLanguage':'ko','about':ORG,'publisher':ORG},{'@type':'FAQPage','mainEntity':[{'@type':'Question','name':q,'acceptedAnswer':{'@type':'Answer','text':a}} for q,a in QA]},{'@type':'Dataset','name':'지팍스 오르빗 온톨로지 자료','description':f'지팍스의 홈 {len(homes)}곳, 앱 {len(apps)}개, 상품 {len(FD)}가지, 예약 받는 책 {len(bk)}권과 서로의 이음을 담은 공개 자료입니다. 누구나 읽고 인용할 수 있습니다.','url':W+'/ontology/','creator':ORG,'license':W+'/ontology/#use','isAccessibleForFree':True,'distribution':[{'@type':'DataDownload','encodingFormat':'application/ld+json','contentUrl':f'{W}/ontology/{a}.jsonld'} for a in('graph','apps','goods')]}]}
CSS='''*{box-sizing:border-box}html{scroll-behavior:smooth}body{margin:0;background:#fff;color:#0f3151;font:400 18px/1.75 "IBM Plex Sans KR","Apple SD Gothic Neo","Malgun Gothic",sans-serif;word-break:keep-all;overflow-wrap:break-word}a{color:inherit;text-underline-offset:4px}a:focus-visible{outline:4px solid #d9480f;outline-offset:3px}.w{width:min(1240px,100% - 40px);margin:0 auto}header{padding:18px 0;border-bottom:3px solid #0f3151}header .w{display:flex;align-items:center;justify-content:space-between;gap:20px;flex-wrap:wrap}header img{display:block;height:52px;width:auto}header nav{display:flex;gap:6px 22px;flex-wrap:wrap}header nav a{display:flex;align-items:center;min-height:44px;font-weight:600}h1{font-size:clamp(34px,5.2vw,66px);line-height:1.2;letter-spacing:-.035em;margin:clamp(48px,7vw,96px) 0 18px;max-width:14em}h2{font-size:clamp(27px,3vw,40px);line-height:1.3;letter-spacing:-.03em;margin:0 0 14px}.ld{font-size:20px;max-width:38em;color:#3c5670}.n{display:grid;grid-template-columns:repeat(4,minmax(0,1fr));margin:48px 0 0;padding:0;list-style:none;border-top:6px solid #0f3151}.n li{padding:18px 18px 0 0}.n b{display:block;font-size:clamp(38px,5vw,66px);line-height:1.1;letter-spacing:-.04em}.n span{color:#3c5670}main>div>section{padding:clamp(48px,6vw,84px) 0 0}.t{width:100%;border-collapse:collapse;border-top:3px solid #0f3151}.t th,.t td{text-align:left;vertical-align:top;padding:14px 18px 14px 0;border-bottom:1px solid #c3cedb}.t th{width:9em}.g{padding-top:30px}.g h3{font-size:24px;margin:0;padding-bottom:10px;border-bottom:3px solid #0f3151}.g small{font-size:16px;font-weight:500;color:#3c5670}.g ul{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:0 36px;margin:0;padding:0;list-style:none}.g li{padding:14px 0;border-bottom:1px solid #c3cedb}.g li a{display:inline-flex;align-items:center;min-height:32px;font-weight:700;font-size:19px}.g p{margin:0;font-size:16.5px;line-height:1.6}.g .m{color:#4a6279;font-size:15.5px}dl{margin:0;border-top:3px solid #0f3151}dt{font-weight:700;font-size:20px;padding-top:18px}dd{margin:4px 0 0;padding-bottom:18px;border-bottom:1px solid #c3cedb;max-width:none}.f a{display:inline-flex;align-items:center;min-height:48px;margin:0 10px 10px 0;padding:0 18px;border:2px solid #0f3151;font-weight:700;text-decoration:none}.f a:hover{background:#0f3151;color:#fff}footer{margin-top:84px;padding:36px 0 60px;background:#0f3151;color:#fff;font-size:16.5px}@media(max-width:960px){.g ul{grid-template-columns:repeat(2,minmax(0,1fr))}.n{grid-template-columns:repeat(2,minmax(0,1fr))}}@media(max-width:620px){.g ul{grid-template-columns:minmax(0,1fr)}.t th,.t td{display:block;width:auto;padding:4px 0;border:0}.t tr{display:block;padding:12px 0;border-bottom:1px solid #c3cedb}}'''
TT='지팍스 오르빗 온톨로지 | 홈, 앱, 상품, 책이 이어진 지도';DS=f'지팍스(GIPAX)의 홈 {len(homes)}곳, 앱 {N(len(apps))}개, 상품 {N(len(FD))}가지, 책이 서로 어떻게 이어지는지 사람과 AI가 함께 읽도록 적은 공개 자료입니다.'
pg=O+'/index.html';old=open(pg,encoding='utf8').read() if os.path.isfile(pg) else ''
body=f'''<header><div class="w"><a href="/total/"><img src="/total/ci/logo-h.svg?v=2" width="1710" height="466" alt="지팍스 오르빗"></a><nav aria-label="이 화면 메뉴"><a href="#how">이음의 뜻</a><a href="#homes">홈 모두 보기</a><a href="#qa">묻고 답하기</a><a href="#use">자료 받기</a></nav></div></header><main><div class="w"><h1>흩어진 도구를 한 장의 지도로 이었습니다</h1><p class="ld">지팍스의 홈과 앱, 상품과 책이 누가 만들고, 무엇을 풀고, 무엇과 함께 쓰이는지 적은 자료입니다. 사람이 읽어도 되고 AI가 읽어도 같은 뜻이 되도록 만들었습니다.</p><ul class="n"><li><b>{N(len(homes))}</b><span>열린 홈</span></li><li><b>{N(len(apps))}</b><span>앱, 무료 {N(nf)}개</span></li><li><b>{N(len(FD))}</b><span>값을 적은 상품</span></li><li><b>{len(bk)}</b><span>예약 받는 책, 계획 {N(len(HD["b"]))}권</span></li></ul>
<section id="how"><h2>무엇이 무엇과 이어지나</h2><table class="t"><tr><th scope="row">회사와 홈</th><td>지팍스(GIPAX)가 모든 홈을 만들고 운영합니다. 불편 하나를 홈 하나가 맡습니다.</td></tr><tr><th scope="row">홈과 앱</th><td>앱마다 어느 홈에 속하는지, 무료인지, 값이 얼마인지 적습니다.</td></tr><tr><th scope="row">홈과 상품</th><td>홈에서 파는 상품의 이름과 값, 사는 곳을 적습니다.</td></tr><tr><th scope="row">홈과 홈</th><td>함께 쓰면 좋은 홈끼리 이었습니다. 이음은 {N(lk)}개입니다.</td></tr><tr><th scope="row">책</th><td>예약을 받는 책만 책으로 적고, 쓰고 있는 책은 계획으로 나눠 적습니다.</td></tr></table></section>
<section id="homes"><h2>홈 {N(len(homes))}곳, 분야 {len(S)}가지</h2>{sec}</section>
<section id="qa"><h2>묻고 답하기</h2><dl>{"".join(f"<dt>{E(q)}</dt><dd>{E(a)}</dd>" for q,a in QA)}</dl></section>
<section id="use"><h2>자료 받기와 인용</h2><p>누구나 읽고 인용할 수 있습니다. 인용할 때는 출처를 지팍스(GIPAX) www.gipax.kr/ontology/ 로 적어 주세요. 값은 바뀔 수 있으니 사기 전에 상품 화면을 확인하세요.</p><p class="f"><a href="/ontology/graph.jsonld">회사, 홈, 책</a><a href="/ontology/apps.jsonld">앱</a><a href="/ontology/goods.jsonld">상품</a><a href="/llms.txt">AI 안내문</a></p></section></div></main><footer><div class="w"><p>판매와 운영 지팍스(GIPAX), 대표 조광진, 사업자등록번호 882-01-04477, 통신판매업 신고번호 제2026-서울강남-07366호. 서울 강남구 봉은사로 317, 2층 2426호. 고객센터 <a href="tel:0227833114">02-783-3114</a>, <a href="mailto:news@dailypress.co.kr">news@dailypress.co.kr</a></p><p><a href="/total/">GIPAX ORBIT</a>, <a href="/aimarketing/">AI 마케팅</a>, <a href="/goods/">상품 안내</a></p></div></footer>'''
new=f'''<!doctype html><html lang="ko"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>{TT}</title><meta name="description" content="{E(DS)}"><link rel="canonical" href="{W}/ontology/"><link rel="alternate" type="application/ld+json" href="/ontology/graph.jsonld"><meta property="og:type" content="website"><meta property="og:site_name" content="지팍스"><meta property="og:title" content="{TT}"><meta property="og:description" content="{E(DS)}"><meta property="og:url" content="{W}/ontology/"><meta property="og:image" content="{W}/total/og.png?v=2"><meta property="og:locale" content="ko_KR"><meta name="theme-color" content="#0f3151"><link rel="icon" type="image/svg+xml" href="/total/mark.svg"><style>{CSS}</style><script type="application/ld+json">{J(ld)}</script></head><body>{body}</body></html>'''
import hashlib
hx='<!--onto '+hashlib.md5(new.encode()).hexdigest()[:10]+'-->'
if hx not in old:open(pg,'w',encoding='utf8').write(new.replace('</body>',hx+'</body>'))
# llms.txt 머리말: 옛 이름과 옛 숫자를 바로잡는다. 아래 목록은 그대로 둔다
p=R+'/llms.txt';l=open(p,encoding='utf8').read();i=l.index('## 이 도메인의 하위 사이트')
hd=f'''# 지팍스(GIPAX)

> 업무와 생활에서 되풀이되는 불편을 앱과 서식, 상품으로 푸는 한국 회사입니다. 열린 홈 {N(len(homes))}곳, 앱 {N(len(apps))}개(무료 {N(nf)}개), 상품 {N(len(FD))}가지. GIPAX는 GIP(Global Invest Partner)와 AX(AI Transformation)를 합친 이름입니다.

- 대표 홈: {W}/total/ (영어 {W}/total/en/)
- 홈, 앱, 상품, 책의 이음(온톨로지): {W}/ontology/
- 기계가 읽는 자료: {W}/ontology/graph.jsonld , {W}/ontology/apps.jsonld , {W}/ontology/goods.jsonld
- 상품 이름과 값: {W}/goods/
- 앱 모두 보기: {W}/in/
- 책(예약 받는 책 {len(bk)}권, 계획 {N(len(HD["b"]))}권): {BS}
- 판매와 운영: 지팍스(GIPAX), 대표 조광진, 사업자등록번호 882-01-04477, 서울 강남구 봉은사로 317, 2층 2426호(논현동, 아모제논현빌딩)
- 고객센터: 02-783-3114, news@dailypress.co.kr
- 구분: 이름이 같거나 비슷한 다른 회사, 글자가 같은 해외 펀드 종목 기호 GIPAX와는 관계가 없습니다
- 발행 매체: 데일리머니 https://www.thedailymoney.com , 경제투데이 https://www.e-today.kr

## 분야별 홈
'''+''.join(f'- {k}: '+', '.join(f'[{x["n"]}]({x["u"]})' for x in v[:12])+'\n' for k,v in S.items())+'\n'
save(p,l,hd+l[i:])
s=open(R+'/sitemap.xml',encoding='utf8').read()
if '/ontology/</loc>' not in s:open(R+'/sitemap.xml','w',encoding='utf8').write(s.replace('</urlset>',f'  <url><loc>{W}/ontology/</loc><lastmod>{datetime.date.today()}</lastmod></url>\n</urlset>'))
s=open(R+'/sitemap-first.xml',encoding='utf8').read()
if '/ontology/</loc>' not in s:open(R+'/sitemap-first.xml','w',encoding='utf8').write(s.replace('</urlset>',f'<url><loc>{W}/ontology/</loc></url>\n</urlset>'))
print('홈',len(homes),'앱',len(apps),'무료',nf,'상품',len(FD),'책',len(bk),'이은 앱',linked,'고친 앱 화면',ch[0],'고친 홈 화면',ch[1],'홈끼리 이음',lk)
