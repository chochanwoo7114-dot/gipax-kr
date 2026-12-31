#!/usr/bin/env python3
"""지팍스 오르빗 상품 안내(/goods/). 2026-12-30 대표 지시: 상품도 AI와 검색이 읽을 수 있게.
상품표(pay/products.js)의 묶음마다 화면 하나를 글자로 만들고 상품 정보(Product)를 넣는다. 값과 설명은 상품표가 바뀌면 다시 돌려 맞춘다. 새 상품을 만들지 않는다.
쓰는 법: python3 ops/goods/build.py → ops/top100/apply.py --only /goods/ """
import os,re,json,html,subprocess
d=os.path.dirname(os.path.abspath(__file__));R=os.path.abspath(d+'/../..');E=html.escape;U='https://www.gipax.kr';rd=lambda p:open(p,encoding='utf8').read();J=lambda o:json.dumps(o,ensure_ascii=False,separators=(',',':')).replace('</','<\\/')
G=json.loads(subprocess.check_output(['node','-e',"global.window={};require(process.argv[1]);process.stdout.write(JSON.stringify(window.GIPAX_PAY.groups))",R+'/pay/products.js']))
ORG={'@type':'Organization','@id':U+'/#org','name':'지팍스(GIPAX)','url':U+'/'}
fb=re.search(r'<nav class="fb.*?</nav>',rd(R+'/minwon/index.html'),re.S)[0]
foot=re.search(r'<footer.*?</footer>',rd(R+'/aianswer/index.html'),re.S)[0]
if '환불' not in foot:foot=foot.replace('이용약관</a>','이용약관</a><a href="/#refund">환불 안내</a>',1)
ASK='<script src="/lib/askai.js?v=1" defer></script>'  # 첫 화면의 AI 질문 창
W=lambda n:f'{n:,}원'
def cl(s):return re.sub(r'\s*[·—]\s*공급가[^·]*$','',s).replace(' — ',': ').replace(' · ',', ').strip()
def page(p,t,D,body,ld,h,q,nav,go=''):
    u=f'{U}/goods/{p}';o=R+'/goods/'+p;os.makedirs(o,exist_ok=True)
    open(o+'index.html','w',encoding='utf8').write(f'''<!doctype html><html lang="ko"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>{E(t)}</title><meta name="description" content="{E(D)}"><link rel="canonical" href="{u}"><meta property="og:title" content="{E(t)}"><meta property="og:description" content="{E(D)}"><meta property="og:image" content="{U}/goods/og.png"><meta property="og:url" content="{u}"><meta property="og:type" content="website"><meta property="og:locale" content="ko_KR"><meta name="twitter:card" content="summary_large_image"><meta name="referrer" content="strict-origin-when-cross-origin"><meta name="theme-color" content="#12304a"><link rel="icon" type="image/svg+xml" href="/goods/mark.svg"><link rel="apple-touch-icon" href="/goods/icon-192.png"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin><link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=IBM+Plex+Sans+KR:wght@400;600;700&display=swap"><link rel="stylesheet" href="/trend/t.css?v=4"><link rel="stylesheet" href="/goods/g.css?v=3"><script type="application/ld+json">{J(ld)}</script></head><body style="--k:#12304a;--a:#1b5e8c;--p:#eef4f8;--y:#ffc94d"><a class="gip-skip" href="#gip-main">본문 바로가기</a>{fb}
<header><div class="w"><a class="lg" href="/goods/"><img src="/goods/mark.svg" alt="" width="44" height="44"><span><b>지팍스 오르빗 상품 안내</b><small class="notranslate" translate="no">GIPAX ORBIT GOODS</small></span></a><nav aria-label="주요 메뉴">{nav}</nav></div></header>
<main id="gip-main"><div class="he"><div class="w"><h1>{h}</h1><p>{E(q)}</p>{go}</div></div>{body}</main>
{foot}<script src="https://baroapp.kr/shared/gip-tr.js?v=1" defer></script><script src="/where/flag.js?v=3" defer></script><script src="https://baroapp.kr/shared/gip-stat.js?v=1" defer></script><script src="https://baroapp.kr/shared/gip-bug.js?v=6" data-gip-bug="lite" data-gip-set="guard" defer></script><script src="https://baroapp.kr/shared/gip-art.js?v=1" defer></script>{ASK if not p else ""}</body></html>''')
    return u
NM=lambda g:re.split(r'\s*[·:]\s*',g['brand'].replace(' — ',': '))[0].strip()
TW={x for x in map(NM,G) if sum(NM(g)==x for g in G)>1}   # 이름이 같은 묶음은 뒤의 설명을 붙여 제목이 겹치지 않게 한다
urls=[];rows=[];n=0
for g in G:
    B=g['brand'].replace(' — ',': ');nm=NM(g);nm=B.replace(' · ',', ',1) if nm in TW else nm;it=sorted(g['items'],key=lambda x:x['price']);n+=len(it)
    if not it:continue
    lo,hi=it[0]['price'],it[-1]['price'];H=g.get('home') or U+'/';R1=W(lo) if lo==hi else f'{W(lo)}부터 {W(hi)}까지'
    u=f"{U}/goods/{g['id']}/"
    ld=[{'@context':'https://schema.org','@type':'ItemList','name':nm+' 상품과 값','url':u,'numberOfItems':len(it),'itemListElement':[{'@type':'ListItem','position':i+1,'item':{'@type':'Product','name':x['name'],'sku':x['id'],'description':cl(x['desc']),'image':U+'/goods/og.png','url':f"{u}#{x['id']}",'brand':{'@type':'Brand','name':nm},'offers':{'@type':'Offer','price':x['price'],'priceCurrency':'KRW','url':f"{U}/pay/#{x['id']}",'seller':ORG}}} for i,x in enumerate(it)]},
     {'@context':'https://schema.org','@type':'BreadcrumbList','itemListElement':[{'@type':'ListItem','position':1,'name':'지팍스 오르빗 상품 안내','item':U+'/goods/'},{'@type':'ListItem','position':2,'name':nm,'item':u}]}]
    fr=''.join(f'<li><a href="{E(f["link"])}">{E(f["name"])}</a><span>{E(cl(f.get("desc","")))}</span></li>' for f in g.get('free',[]) if f.get('link'))
    li=''.join(f'<article id="{x["id"]}"><h3>{E(x["name"])}</h3><p>{E(cl(x["desc"]))}</p><p class="pr"><strong>{W(x["price"])}</strong><span>부가세 포함, 상품 번호 {x["id"]}</span><a class="b o s" href="/pay/#{x["id"]}">이 상품 고르기</a></p></article>' for x in it)
    body=f'''<section class="gl" id="list"><div class="w"><h2>값이 낮은 것부터 {len(it)}가지</h2><div class="gls">{li}</div></div></section>
{f'<section class="gl"><div class="w"><h2>먼저 무료로 써 보세요</h2><ul class="fr">{fr}</ul></div></section>' if fr else ''}
<section class="gl gz"><div class="w"><h2>사기 전에 알아 두실 것</h2><dl class="kn"><dt>어떻게 받나요</dt><dd>{E(cl(g.get('deliver') or '상품마다 받는 방법을 결제 화면에 적어 두었습니다.'))}</dd><dt>꼭 알아 두실 것</dt><dd>{E(cl(g.get('note') or '상품 설명과 다르면 환불 규정에 따라 돌려 드립니다.'))}</dd><dt>파는 곳</dt><dd>지팍스(GIPAX), 전화 02-783-3114, 메일 news@dailypress.co.kr</dd></dl><p class="ac"><a class="b" href="{E(H)}">{E(nm)} 홈 열기</a><a class="b o" href="/goods/">다른 상품 보기</a></p></div></section>'''
    D=f"{nm} 상품 {len(it)}가지의 이름, 받는 것, 값을 한 화면에 적었습니다. {R1}, 부가세 포함. 지팍스(GIPAX)가 팝니다."
    page(g['id']+'/',f'{nm} 상품과 값 | 지팍스 오르빗',D,body,ld,f'{E(nm)}<br>상품과 값',(B if B!=nm else nm)+f'. {len(it)}가지가 있고 값은 {R1}입니다.',f'<a href="/goods/">모든 상품</a><a href="{E(H)}">홈 열기</a>',f'<p class="ac"><a class="b" style="background:var(--y);border-color:var(--y);color:var(--k)" href="#list">상품 {len(it)}가지 보기</a></p>');urls.append(u)
    rows.append((nm,g['id'],len(it),lo,hi,B,[x['name'] for x in it[:3]]))
rows.sort(key=lambda r:r[0])
lst=''.join(f'<li><a href="/goods/{i}/"><b>{E(a)}</b><span>{E(", ".join(x))}</span><em>{c}가지, {W(lo)}부터</em></a></li>' for a,i,c,lo,hi,B,x in rows)
page('','지팍스 오르빗 상품 안내 | 묶음 %d개, 상품 %d가지의 값'%(len(rows),n),f'지팍스가 파는 상품 {n}가지를 {len(rows)}묶음으로 나눠 이름과 받는 것, 값을 글자로 적은 안내. 서류, 교육, 누리집, 광고 영상, AI 상담까지 값이 낮은 것부터 봅니다.',
 f'<section class="gl gz"><div class="w"><h2>묶음 {len(rows)}개</h2><ul class="gi">{lst}</ul></div></section>',[{'@context':'https://schema.org','@type':'CollectionPage','name':'지팍스 오르빗 상품 안내','url':U+'/goods/','inLanguage':'ko','publisher':ORG,'mainEntity':{'@type':'ItemList','numberOfItems':len(rows),'itemListElement':[{'@type':'ListItem','position':i+1,'name':r[0],'url':f'{U}/goods/{r[1]}/'} for i,r in enumerate(rows)]}}],'무엇을 얼마에<br>드리는지 적었습니다',f'상품 {n}가지의 이름, 받는 것, 값입니다. 1,000원짜리 작은 앱은 앱 화면에 값이 적혀 있습니다.','<a href="/pay/">결제 화면</a><a href="/200/">200홈</a><a href="/aimarketing/">AI 마케팅</a>')
open(R+'/goods/g.css','w').write('''.gl{padding-top:57px}.gz{padding-bottom:70px}.gz h2{margin-bottom:18px}.gls{margin-top:20px}.gls article{display:grid;grid-template-columns:minmax(0,1fr) 300px;gap:4px 40px;padding:20px 0;border-top:1px solid #b9c0ca;scroll-margin-top:20px}.gls article:target{background:#fff6d9}.gls h3{grid-column:1}.gls article>p:not(.pr){grid-column:1;max-width:44em}.gls .pr{grid-column:2;grid-row:1/3;display:grid;gap:4px;justify-items:end;align-content:start;text-align:right}.gls strong{font-size:23px;line-height:1.3}.gls .pr span{font-size:15px;color:#454d5a}.gls .pr a{margin-top:6px}
.fr{margin-top:14px}.fr li{padding:12px 0;border-top:1px solid #b9c0ca}.fr a{font-weight:700;color:var(--a);display:inline-flex;align-items:center;min-height:40px}.fr span{display:block;font-size:17px}.kn{display:grid;grid-template-columns:200px minmax(0,1fr);gap:14px 30px;margin-top:16px}.kn dt{font-weight:700}.gi{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:0 57px;margin-top:16px}.gi a{display:block;padding:16px 0;border-top:1px solid #b9c0ca;text-decoration:none;height:100%}.gi a:hover b{text-decoration:underline;text-underline-offset:4px}.gi b{font-size:20px;display:block}.gi span{display:block;font-size:16px;line-height:1.5}.gi em{font-style:normal;font-weight:600;color:var(--a);font-size:17px}
@media print{.gi{grid-template-columns:repeat(3,1fr);gap:0 14px}.gi a{padding:5px 0}.gi b{font-size:12px}.gi span,.gi em{font-size:10px;line-height:1.35}}
@media(max-width:760px){.gls article,.kn,.gi{grid-template-columns:minmax(0,1fr)}.gls .pr{grid-column:1;grid-row:auto;justify-items:start;text-align:left}.kn dd{margin-bottom:10px}}''')
open(R+'/goods/mark.svg','w').write('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 64 64"><path d="M8 20h48v36H8z" fill="#12304a"/><path d="M20 20c0-16 24-16 24 0" stroke="#1b5e8c" stroke-width="6" fill="none"/><path d="M18 34h28M18 45h18" stroke="#ffc94d" stroke-width="5"/></svg>')
S=R+'/sitemap.xml';z=rd(S);z=re.sub(r'<url><loc>https://www\.gipax\.kr/goods/[^<]*</loc>.*?</url>\n?','',z)
import datetime;t=datetime.datetime.now(datetime.timezone(datetime.timedelta(hours=9))).strftime('%Y-%m-%d')
open(S,'w',encoding='utf8').write(z.replace('</urlset>',''.join(f'<url><loc>{x}</loc><lastmod>{t}</lastmod></url>\n' for x in [U+'/goods/']+urls)+'</urlset>'))
print('묶음',len(rows),'상품',n)
