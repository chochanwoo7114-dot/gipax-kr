"""24개국 판매망 홈(/global/). 글은 ops/global/l/언어.txt(104줄)에서 고친다. python3 ops/global/build.py
미국·중국은 파트너를 모집하지 않는다(값과 요강 표를 싣지 않음). 다시 열려면 NO 에서 뺀다."""
import os,html,json,re
R=os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))));O=R+'/ops/global/';e=html.escape
B='https://www.gipax.kr/global/';NO={'us','cn'}
C=[('jp','일본','日本','ja',[]),('vn','베트남','Việt Nam','vi',[]),('id','인도네시아','Indonesia','id',[]),('in','인도','India','en',['hi']),('th','태국','ประเทศไทย','th',[]),('sg','싱가포르','Singapore','en',['zh-Hans']),('tw','대만','台灣','zh-Hant',[]),('hk','홍콩','香港','zh-Hant',['en']),('au','호주','Australia','en',[]),('gb','영국','United Kingdom','en',[]),('de','독일','Deutschland','de',[]),('fr','프랑스','France','fr',[]),('it','이탈리아','Italia','it',[]),('es','스페인','España','es',[]),('ch','스위스','Schweiz, Suisse, Svizzera','de',['fr','it']),('ca','캐나다','Canada','en',['fr']),('br','브라질','Brasil','pt',[]),('mx','멕시코','México','es',[]),('ae','아랍에미리트','الإمارات','ar',['en']),('sa','사우디아라비아','السعودية','ar',[]),('za','남아프리카공화국','South Africa','en',[]),('us','미국','United States','en',['es']),('cn','중국','中国','zh-Hans',[])]
LN={'ko':'한국어','en':'English','ja':'日本語','zh-Hans':'简体中文','zh-Hant':'繁體中文','hi':'हिन्दी','de':'Deutsch','fr':'Français','it':'Italiano','es':'Español','pt':'Português','vi':'Tiếng Việt','id':'Bahasa Indonesia','th':'ไทย','ar':'العربية'}
FT={'ja':'Noto+Sans+JP','zh-Hans':'Noto+Sans+SC','zh-Hant':'Noto+Sans+TC','ko':'Noto+Sans+KR','hi':'Noto+Sans+Devanagari','th':'Noto+Sans+Thai','ar':'Noto+Sans+Arabic'}
WD={'en':'/en/','zh-Hans':'/zh/','ko':'/app/','zh-Hant':'/world/zh-hant/'}
KP=['창구','서류','예약과 일정','돈','안전','알림과 언어'];PR=['1,900,000','3,900,000','6,900,000','12,900,000','22,900,000'];LOC={'us','cn','jp','in','id'}
KEY='h1 sub b1 b2 live la lw set s1 s2 s3 s4 s5 setn sec pk pkn cs csn nt r1 r2 r3 r4 r5 r6 w1 w2 no close today f fk fk1 fk2 fo fn fe fs ft fc fb ok ng fv fx fo2 ms mb'.split()
def load(l):
    a=open(f'{O}l/{l}.txt',encoding='utf8').read().strip().split('\n');assert len(a)==104,(l,len(a));n=len(KEY);assert n==49,n
    t=dict(zip(KEY,a));t['S']=[x.split('|') for x in a[n:n+14]];t['P']=[x.split('|') for x in a[n+14:n+19]];t['G']=[(a[n+19+i*6],a[n+20+i*6:n+25+i*6]) for i in range(6)];return t
T={l:load(l) for l in LN};assert [g[0] for g in T['ko']['G']]==KP
CSP="default-src 'self'; script-src 'self' 'unsafe-inline' https://baroapp.kr https://www.googletagmanager.com; style-src 'self' 'unsafe-inline' https://fonts.googleapis.com; font-src https://fonts.gstatic.com; img-src 'self' data: https:; connect-src 'self' https://baroapp.kr https://www.google-analytics.com https://*.google-analytics.com https://www.googletagmanager.com https://script.google.com https://script.googleusercontent.com; base-uri 'none'; object-src 'none'"
def url(c,l,p): return f'/global/{c}/' if l==p else f'/global/{c}/{l.lower()}/'
def head(l,title,desc,path,idx=True,alt=''):
    f=FT.get(l,'Noto+Sans');return f'''<!DOCTYPE html>
<html lang="{'pt-BR' if l=='pt' else l}"{' dir="rtl"' if l=='ar' else ''}><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><meta http-equiv="Content-Security-Policy" content="{CSP}">
<title>{e(title)}</title><meta name="description" content="{e(desc)}"><link rel="canonical" href="https://www.gipax.kr{path}">{'' if idx else '<meta name="robots" content="noindex">'}{alt}<link rel="icon" href="/icon-192.png"><link rel="manifest" href="/manifest.webmanifest"><meta name="theme-color" content="#1c1d4f"><meta property="og:type" content="website"><meta property="og:title" content="{e(title)}"><meta property="og:description" content="{e(desc)}"><meta property="og:url" content="https://www.gipax.kr{path}"><meta property="og:image" content="{B}og.png"><meta name="twitter:card" content="summary_large_image">
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family={f}:wght@400;700;800&amp;display=swap"><style>:root{{--ff:"{f.replace('+',' ')}",system-ui,sans-serif}}</style><link rel="stylesheet" href="/global/style.css?v=3"></head>'''
BUG='<script src="https://baroapp.kr/shared/gip-bug.js?v=6" data-gip-bug="lite" data-gip-set="guard" defer></script>'
def terms(t): return '<dl>'+''.join('<div><dt>%s</dt><dd>%s</dd></div>'%tuple(x.replace('KRW 100,000,000','<strong class="nw">KRW 100,000,000</strong>') for x in map(e,t[k].split('|'))) for k in('r1','r2','r3','r4','r5','r6'))+'</dl>'
def page(c,ko,nm,p,l,ls):
    t={k:(e(v) if isinstance(v,str) else v) for k,v in T[l].items()};no=c in NO
    langs=''.join(f'<a href="{url(c,x,p)}" lang="{x}"{" aria-current=page" if x==l else ""}>{LN[x]}</a>' for x in ls)
    alt=''.join(f'<link rel="alternate" hreflang="{x}-{c.upper()}" href="https://www.gipax.kr{url(c,x,p)}">' for x in ls if x!='ko')
    live=(f'<a href="/local/{c}/">{t["la"].replace("{n}","19")}</a>' if c in LOC else '')+f'<a href="{WD.get(l,"/world/"+l+"/")}">{t["lw"]}</a>'
    kinds=('' if no else f'<option value="p">{t["fk1"]}</option>')+f'<option value="q">{t["fk2"]}</option>'
    note=f'<p class="st">{t["no"]}</p>' if no else f'{terms(T[l])}<p class="st">{t["w1"]}</p><p class="sm">{t["w2"]}</p>'
    js={'S':[x[1] for x in T[l]['S']],'KS':[x[0] for x in T['ko']['S']],'ok':T[l]['ok'],'ng':T[l]['ng'],'fv':T[l]['fv'],'c':ko,'cc':c,'l':l}
    return head(l,f'GIPAX {nm} | {T[l]["h1"]}',T[l]['sub'],url(c,l,p),l==p or (l in dict((x[0],x[4]) for x in C)[c]),alt)+f'''<body>
<div class="w top"><a class="b" href="/global/"><img src="/icon-192.png" alt="" width="32" height="32">GIPAX {e(nm)}</a><nav class="lg" aria-label="Language">{langs}</nav></div>
<main><div class="hero"><div class="w hg"><div><h1>{t['h1']}</h1><p class="s">{t['sub']}</p><div class="bt"><button class="btn" id="on">{t['b1']}</button><a class="btn o" href="#req">{t['b2']}</a></div></div>
<div class="sheet"><label>{t['sec']}<select id="hs">{''.join(f'<option value="{i}">{e(x[0])}</option>' for i,x in enumerate(T[l]['S']))}</select></label><p class="nd" id="nd" aria-live="polite">{e(T[l]['S'][0][1])}</p><ul class="pp"><li>{t['s1']}</li><li>{t['s2']}</li><li>{t['s3']}</li><li>{t['s4']}</li><li>{t['s5']}</li></ul></div></div></div>
<div class="live"><div class="w"><strong>{t['live']}</strong>{live}</div></div>
<section class="k"><div class="w"><h2>{t['pk']}</h2><p class="lead">{t['pkn']}</p><p class="lead">{t['setn']}</p><table class="pk"><tbody>{''.join(f'<tr><th scope="row">{e(a)}</th><td>{e(b)}</td><td>KRW {PR[i]}</td></tr>' for i,(a,b) in enumerate(T[l]['P']))}</tbody></table></div></section>
<section class="k wash"><div class="w"><h2>{t['cs']}</h2><p class="lead">{t['csn']}</p><div class="cs">{''.join(f'<div><h3>{e(g)}</h3><ul>{"".join(f"<li>{e(x)}</li>" for x in v)}</ul></div>' for g,v in T[l]['G'])}</div></div></section>
<section class="k"><div class="w"><h2>{t['sec']}</h2><ul class="sc">{''.join(f'<li><b>{e(a)}</b>{e(b)}</li>' for a,b in T[l]['S'])}</ul></div></section>
<section class="k" id="terms"><div class="w nt" style="padding-top:22px"><h2>{t['nt']}</h2>{note}</div></section>
<section class="k wash" id="req"><div class="w"><h2>{t['f']}</h2><form id="fm" novalidate><label>{t['fk']}<select id="k">{kinds}</select></label><label>{t['fs']}<select id="s">{''.join(f'<option value="{i}">{e(x[0])}</option>' for i,x in enumerate(T[l]['S']))}</select></label><label>{t['fo']}<input id="o" maxlength="80" autocomplete="organization"></label><label>{t['fn']}<input id="n" maxlength="60" autocomplete="name"></label><label class="x">{t['fe']}<input id="e" type="email" maxlength="100" autocomplete="email" dir="ltr"></label><label class="x">{t['ft']}<textarea id="t" rows="4" maxlength="1500"></textarea></label><label class="ck x"><input type="checkbox" id="c"><span>{t['fc']}</span></label><button class="btn" id="b">{t['fb']}</button><p id="m" class="x" role="status"></p></form></div></section></main>
<footer><div class="w"><p>{t['fx']}</p><p>{t['fo2']}</p><p>Assembly Daily News (국회일보사), CEO Cho Chan Woo, 868-15-02223. GIPAX (지팍스), 882-01-04477. Seoul, Korea. <a href="tel:+82-2-783-3353" dir="ltr">+82-2-783-3353</a><a href="mailto:news@dailypress.co.kr">news@dailypress.co.kr</a></p><p><a href="/#privacy" lang="ko">개인정보처리방침</a><a href="/#terms" lang="ko">이용약관</a><a href="/global/">GIPAX 24</a></p></div></footer>
<dialog id="dg" class="nt" aria-labelledby="dh"><div class="in"><h2 id="dh" tabindex="-1">{t['nt']}</h2><p><strong>{e(nm)}</strong></p>{note if no else f'<p class="st">{t["w1"]}</p>{terms(T[l])}<p class="sm">{t["w2"]}</p>'}</div><div class="f"><button class="btn" id="go">{t['fk2'] if no else t['fk1']}</button><button class="btn l" id="cl">{t['close']}</button><button class="btn l" id="td">{t['today']}</button></div></dialog>
<script id="d" type="application/json">{json.dumps(js,ensure_ascii=False).replace('<','\\u003c')}</script><script src="/global/g.js?v=1" defer></script>{BUG}</body></html>'''
G=R+'/global/';os.makedirs(G,exist_ok=True)
for f in('style.css','g.js'):open(G+f,'w').write(open(O+f).read())
U=['/global/']
for c,ko,nm,p,x in C:
    ls=[p]+x+(['en'] if 'en' not in [p]+x else [])+['ko']
    for l in ls:
        u=url(c,l,p);os.makedirs(R+u,exist_ok=True);open(R+u+'index.html','w').write(page(c,ko,nm,p,l,ls))
        if l==p or l in x:U.append(u)
li=lambda q:''.join(f'<li><a href="/global/{c}/ko/"><b>{ko}</b><span>{e(nm)}<br>{", ".join(LN[l] for l in [p]+x)}</span></a></li>' for c,ko,nm,p,x in C if (c in NO)==q)
open(G+'index.html','w').write(head('ko','GIPAX 24개국 | 나라마다 다른 업무 앱과 판매 파트너','관청, 도서관, 대학, 작은 회사의 되풀이 일을 줄이는 앱을 24개국 말로 소개합니다. 나라별 상품과 파트너 모집 요강을 보세요.','/global/')+f'''<body><div class="w top"><a class="b" href="/"><img src="/icon-192.png" alt="" width="32" height="32">GIPAX</a><nav class="lg"><a href="/global/gb/" lang="en">English</a><a href="/branch/">국내 지역 본부장</a></nav></div>
<main><div class="hero"><div class="w"><h1>나라를 고르면 그 나라 말로 열립니다</h1><p class="s">관청, 도서관, 대학, 작은 회사가 되풀이하는 일을 줄이는 앱과 홈페이지입니다. 나라마다 상품 5가지와 현지 판매 파트너 모집 요강을 볼 수 있습니다.</p></div></div>
<section class="k"><div class="w"><h2>파트너 관심 등록을 받는 나라 21곳</h2><p class="lead">보증금은 없습니다. 지금은 관심 등록만 받으며 돈은 받지 않습니다. 계약은 그 나라 법에 맞는 서류를 드린 뒤에 합니다.</p><ul class="gl">{li(False)}</ul></div></section>
<section class="k wash"><div class="w"><h2>견적 문의만 받는 나라</h2><p class="lead">미국과 중국은 지금 파트너를 모집하지 않습니다.</p><ul class="gl">{li(True)}</ul></div></section>
<section class="k"><div class="w"><h2>대한민국</h2><ul class="gl"><li><a href="/city/"><b>자치단체 앱</b><span>주민과 부서가 쓰는 앱</span></a></li><li><a href="/libapp/"><b>도서관 앱</b><span>이용자와 사서가 쓰는 앱</span></a></li><li><a href="/univ/"><b>대학 앱</b><span>학생과 행정 부서가 쓰는 앱</span></a></li><li><a href="/sme/"><b>중소기업 앱</b><span>업종과 고민으로 고르는 앱</span></a></li></ul></div></section></main>
<footer><div class="w"><p>외국어 화면은 AI가 번역했고 아직 현지인 감수를 받지 않았습니다. 정부나 공공기관의 공식 누리집이 아닙니다.</p><p>운영 국회일보사, 대표 조찬우, 사업자등록번호 868-15-02223. 판매 지팍스(GIPAX), 대표 조광진, 사업자등록번호 882-01-04477. <a href="tel:02-783-3114">02-783-3114</a></p><p><a href="/#privacy">개인정보처리방침</a><a href="/#terms">이용약관</a></p></div></footer>{BUG}</body></html>''')
s=open(R+'/sitemap.xml').read();s=re.sub(r'<url><loc>https://www\.gipax\.kr/global/[^<]*</loc></url>','',s);s=s.replace('</urlset>',''.join(f'<url><loc>https://www.gipax.kr{u}</loc></url>' for u in U)+'</urlset>');open(R+'/sitemap.xml','w').write(s)
print('화면',sum(1 for _,_,fs in os.walk(G) for f in fs if f=='index.html'),'색인',len(U))
