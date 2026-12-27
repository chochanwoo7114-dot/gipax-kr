"""24개국 판매망 홈(/global/). 글은 ops/global/l/언어.txt(147줄), 값과 판매망 조건은 ops/global/price.json 에서 고친다(컨트롤 타워의 '24개국' 메뉴에서 정한 값을 매일 작업이 옮긴다). python3 ops/global/build.py
미국·중국은 관심 등록만 받는다(값과 요강 표를 싣지 않음). 다시 열려면 NO 에서 뺀다.
지역 본부장 모집 창의 글은 pop.txt 한 줄에 한 말(2026-12-27 대표 지시: 24개국 홈마다 모집 창)."""
import os,html,json,re,sys
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
import top,ten
R=os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))));O=R+'/ops/global/';e=html.escape
B='https://www.gipax.kr/global/';NO={'us','cn'}
C=[('jp','일본','日本','ja',[]),('vn','베트남','Việt Nam','vi',[]),('id','인도네시아','Indonesia','id',[]),('in','인도','India','en',['hi']),('th','태국','ประเทศไทย','th',[]),('sg','싱가포르','Singapore','en',['zh-Hans']),('tw','대만','台灣','zh-Hant',[]),('hk','홍콩','香港','zh-Hant',['en']),('au','호주','Australia','en',[]),('gb','영국','United Kingdom','en',[]),('de','독일','Deutschland','de',[]),('fr','프랑스','France','fr',[]),('it','이탈리아','Italia','it',[]),('es','스페인','España','es',[]),('ch','스위스','Schweiz, Suisse, Svizzera','de',['fr','it']),('ca','캐나다','Canada','en',['fr']),('br','브라질','Brasil','pt',[]),('mx','멕시코','México','es',[]),('ae','아랍에미리트','الإمارات','ar',['en']),('sa','사우디아라비아','السعودية','ar',[]),('za','남아프리카공화국','South Africa','en',[]),('us','미국','United States','en',['es']),('cn','중국','中国','zh-Hans',[])]
LN={'ko':'한국어','en':'English','ja':'日本語','zh-Hans':'简体中文','zh-Hant':'繁體中文','hi':'हिन्दी','de':'Deutsch','fr':'Français','it':'Italiano','es':'Español','pt':'Português','vi':'Tiếng Việt','id':'Bahasa Indonesia','th':'ไทย','ar':'العربية'}
FT={'ja':'Noto+Sans+JP','zh-Hans':'Noto+Sans+SC','zh-Hant':'Noto+Sans+TC','ko':'Noto+Sans+KR','hi':'Noto+Sans+Devanagari','th':'Noto+Sans+Thai','ar':'Noto+Sans+Arabic'}
WD={'en':'/en/','zh-Hans':'/zh/','ko':'/app/','zh-Hant':'/world/zh-hant/'}
KP=['창구','서류','예약과 일정','돈','안전','알림과 언어'];LOC={'us','cn','jp','in','id'}
W=json.load(open(O+'price.json'))
def rate(c):
    """나라 c 의 값. co[c] = {k:기준값의 몇 %, pk:[5개], y2, app:[2개]} 가운데 있는 것만 바꾼다"""
    q=W['co'].get(c,{});m=lambda x:round(x*q.get('k',100)/100/10000)*10000
    return dict(pk=q.get('pk') or [m(x) for x in W['pk']],pk2=q.get('pk2') or [m(x) for x in W['pk2']],y2=q.get('y2') or m(W['y2']),app=q.get('app') or [m(x) for x in W['app']])
fee=lambda c:W['cof'].get(c) or W['fee']  # 나라별 구축비 [처음, 그다음]. cof 에 없으면 공통값
dn=lambda c:round(fee(c)[1]*W['dn']/100/10000)*10000  # 그다음 구축비 가운데 계약할 때 내는 돈
def check():
    assert set(W)=={'v','pk','pk2','y2','app','fee','quota','share','co','sold','cof','free','dn','mo'} and not set(W['co'])-{x[0] for x in C};z=[rate(x[0]) for x in C]
    for r in z:assert len(r['pk'])==5 and r['pk']==sorted(set(r['pk'])) and r['pk'][0]>=100000 and r['pk'][4]<=1e9 and r['pk'][0]<=r['y2']<=r['pk'][4] and 0<r['app'][0]<=r['app'][1]<r['pk'][0] and len(r['pk2'])==5 and all(r['pk'][0]<x<r['pk'][4] for x in r['pk2']),r
    assert all(len(f)==2 and 0<f[0]<=f[1] for f in W['cof'].values()) and set(W['cof'])<={x[0] for x in C} and 0<W['free']<100-W['share'][0] and 0<W['dn']<100 and 1<=W['mo']<=60
    assert all(0<=x<=100 for x in W['share']) and 0<W['fee'][0]<=W['fee'][1] and 0<W['quota'][0]<W['quota'][1]
check();krw=lambda n:f'KRW {n:,}'
# 같은 말이라도 나라마다 다른 표기: 스위스는 ß 를 쓰지 않고, 멕시코와 미국은 중남미 스페인어, 미국과 캐나다는 -ize
_ES=[('en el móvil','en el celular'),('al móvil','al celular'),('sin coste','sin costo'),('Coste','Costo'),('coste','costo'),('Vídeo','Video'),('vídeo','video'),('siempre comunica','siempre está ocupado'),('Fianza','Depósito'),('Sin fianza','Sin depósito'),('Comunidades de vecinos','Condominios'),('coches de visita','autos de visitas'),('existencias','inventario'),('Guarderías|Llegadas','Guarderías|Entradas'),('5.000','5,000')]
_CA=[('rganisation','rganization'),('ocalisation','ocalization'),('nrolment','nrollment')]
_US=_CA+[('olour','olor'),('abour','abor'),('rogramme','rogram'),('nquiry','nquiry'),('Enquir','Inquir'),('enquir','inquir'),('Mould','Mold'),('mould','mold'),('icence','icense'),('Cheque','Check'),('Rubbish','Trash'),('rubbish','trash'),('metres','meters'),('Neighbour','Neighbor'),('Litres','Liters')]
def regional(c,l,x):
    if c=='ch' and l=='de':return x.replace('ß','ss').replace('Maßgeblich','Massgeblich')
    for a,b in (_ES if l=='es' and c in('mx','us') else _US if l=='en' and c=='us' else _CA if l=='en' and c=='ca' else []):x=x.replace(a,b)
    return x
def fill(x,c):
    f=dict(f1=krw(fee(c)[0]),f2=krw(fee(c)[1]),f3=krw(dn(c)),f4=krw(fee(c)[1]-dn(c)),g1=W['free'],mo=W['mo'],s1=W['share'][0],s2=W['share'][1],q1=W['quota'][0],q2=W['quota'][1],q3=W['quota'][0]+1,y2=krw(rate(c)['y2']))
    return re.sub(r'\{(f1|f2|f3|f4|g1|mo|s1|s2|q1|q2|q3|y2)\}',lambda m:str(f[m[1]]),x) if isinstance(x,str) else type(x)(fill(y,c) for y in x)
K2='s2 s3 s4 s4b p1 p2 p3 p4 p5 pks pkc tr tr1 td tr2 trb fk3 fk4 rg rgn rg0 rk0 rk1 rk2 sb pkt r7 r8 r0 ff ffd f1r f2r f3r f4r f5r ffb fk5 ref'.split()
REG=json.load(open(O+'reg.json'))
# 현지화 지원: ops/support/scan.py 가 나눈 목록. 더운 나라에서는 눈·난방 앱을 뺀다
SUP={l:open(f'{O}s/{l}.txt',encoding='utf8').read().strip().split('\n') for l in LN};SA=json.load(open(R+'/ops/support/all.json'))['items'];SE=json.load(open(R+'/ops/support/en.json'));WARM={'id','sg','th','vn','hk','ae','sa','br'}
lv=lambda c,r:0 if r[4]==0 else 3 if (c in WARM and 'c' in r[6]) or ('p' in r[6] and c in('id','ae','sa')) else r[4]
def cnt(c):
    n=[0]*4
    for r in SA:
        if r[4] or r[5]==c:n[lv(c,r)]+=1
    return n
# 나라 전용 상품 가운데 앱 두 가지. idea.txt 한 줄 = 나라|언어|이름|설명|이름|설명
IDEA={tuple(x[:2]):x[2:] for x in (y.split('|') for y in open(O+'idea.txt',encoding='utf8').read().strip().split('\n'))}
def sup(c,l,t):
    m=[e(x) for x in SUP[l]];n=cnt(c);assert len(m)==17
    f=lambda i,k:f'<div><dt>{m[2+i]}</dt><dd>{n[k]:,}</dd></div>'
    return f'''<section class="k" id="sup"><div class="w"><h2>{m[0]}</h2><p class="lead">{m[1].replace('{n}',f'{sum(n[1:]):,}')}</p><dl class="sv">{f(0,0) if n[0] else ''}{f(1,1)}{f(2,2)}{f(3,3)}</dl><button class="btn l" id="sl" aria-expanded="false" aria-controls="sg">{m[13]}</button><div id="sg" hidden>{'' if l in('en','ko') else f'<p>{m[14]}</p>'}<div id="sx"></div></div><h3 class="ap">{m[6]}</h3><dl class="so">{''.join('<div><dt>%s</dt><dd>%s</dd></div>'%tuple(x.split('|')) for x in m[7:12])}</dl><p class="lead" style="margin-top:16px">{m[12]}</p><button class="btn" data-k="q">{m[16]}</button></div></section>'''
KEY='h1 sub b1 b2 live la lw set s1 s2 s3 s4 s5 setn sec apt ap1 ap2 pk pkn cs csn nt r1 r2 r2b r3 r4 r5 r6 w1 w2 no close today f fk fk1 fk2 fo fn fe fs ft fc fb ok ng fv fx fo2 ms mb'.split()
def load(l):
    a=open(f'{O}l/{l}.txt',encoding='utf8').read().strip().split('\n');assert len(a)==147,(l,len(a));n=len(KEY);assert n==53,n
    t=dict(zip(KEY,a));t['S']=[x.split('|') for x in a[n:n+14]];t['P']=[x.split('|') for x in a[n+14:n+19]];t['G']=[(a[n+19+i*6],a[n+20+i*6:n+25+i*6]) for i in range(6)];z=dict(zip(K2,a[108:]));t.update(z);t['P']=[[x[0],z[f'p{i}']] for i,x in enumerate(t['P'],1)];t['P2']=[[x[0],z['pks']] for x in t['S'][:4]]+[z['pkc'].split('|')];t['pk']=z['pkt'];t['w2']+=' '+z['sb'];return t
T={l:load(l) for l in LN};assert [g[0] for g in T['ko']['G']]==KP
POP={x[0]:x[1:] for x in (y.split('|') for y in open(O+'pop.txt',encoding='utf8').read().strip().split('\n'))};assert set(POP)==set(LN) and all(len(x)==12 for x in POP.values())
EN=dict(jp='Japan',vn='Vietnam',id='Indonesia',th='Thailand',tw='Taiwan',hk='Hong Kong',de='Germany',fr='France',it='Italy',es='Spain',ch='Switzerland',br='Brazil',mx='Mexico',ae='United Arab Emirates',sa='Saudi Arabia',cn='China')
CSP="default-src 'self'; script-src 'self' 'unsafe-inline' https://baroapp.kr https://www.googletagmanager.com; style-src 'self' 'unsafe-inline' https://fonts.googleapis.com; font-src https://fonts.gstatic.com; img-src 'self' data: https:; connect-src 'self' https://baroapp.kr https://www.google-analytics.com https://*.google-analytics.com https://www.googletagmanager.com https://script.google.com https://script.googleusercontent.com; base-uri 'none'; object-src 'none'"
def url(c,l,p): return f'/global/{c}/' if l==p else f'/global/{c}/{l.lower()}/'
def head(l,title,desc,path,idx=True,alt=''):
    f=FT.get(l,'Noto+Sans');return f'''<!DOCTYPE html>
<html lang="{'pt-BR' if l=='pt' else l}"{' dir="rtl"' if l=='ar' else ''}><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><meta http-equiv="Content-Security-Policy" content="{CSP}">
<title>{e(title)}</title><meta name="description" content="{e(desc)}"><link rel="canonical" href="https://www.gipax.kr{path}">{'' if idx else '<meta name="robots" content="noindex">'}{alt}<link rel="icon" href="/icon-192.png"><link rel="manifest" href="/manifest.webmanifest"><meta name="theme-color" content="#1c1d4f"><meta property="og:type" content="website"><meta property="og:title" content="{e(title)}"><meta property="og:description" content="{e(desc)}"><meta property="og:url" content="https://www.gipax.kr{path}"><meta property="og:image" content="{B}og.png"><meta name="twitter:card" content="summary_large_image">
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family={f}:wght@400;700;800&amp;display=swap"><style>:root{{--ff:"{f.replace('+',' ')}",system-ui,sans-serif}}</style><link rel="stylesheet" href="/global/style.css?v=14"></head>'''
BUG='<script src="https://baroapp.kr/shared/gip-stat.js?v=1" defer></script><script src="https://baroapp.kr/shared/gip-bug.js?v=6" data-gip-bug="lite" data-gip-set="guard" defer></script>'
def terms(t,c): return '<dl>'+''.join('<div><dt>%s</dt><dd>%s</dd></div>'%tuple(re.sub(r'KRW \d[\d,]*\d',r'<strong class="nw">\g<0></strong>',x) for x in map(e,t[k].split('|'))) for k in(['r0','r1']+(['r2'] if W['sold'].get(c,0)<W['quota'][0] else [])+['r2b','r8','r7','r3','r4','r5','r6']))+'</dl>'
def page(c,ko,nm,p,l,ls):
    T={l:{k:fill(v,c) for k,v in globals()['T'][l].items()},'ko':globals()['T']['ko']} if l!='ko' else {'ko':{k:fill(v,c) for k,v in globals()['T']['ko'].items()}};pr=rate(c)
    t={k:(e(v) if isinstance(v,str) else v) for k,v in T[l].items()};no=c in NO
    langs=''.join(f'<a href="{url(c,x,p)}" lang="{x}"{" aria-current=page" if x==l else ""}>{LN[x]}</a>' for x in ls)
    alt=''.join(f'<link rel="alternate" hreflang="{x}-{c.upper()}" href="https://www.gipax.kr{url(c,x,p)}">' for x in ls if x!='ko')
    live=(f'<a href="/local/{c}/">{t["la"].replace("{n}","19")}</a>' if c in LOC else '')+f'<a href="{WD.get(l,"/world/"+l+"/")}">{t["lw"]}</a>'
    po=[e(x) for x in fill(POP[l],c)];cn=ko if l=='ko' else EN.get(c,nm) if l=='en' else nm
    kinds=f'<option value="p">{po[9]}</option>'+f'{"" if no else f'<option value="f">{t["fk5"]}</option>'}<option value="q">{t["fk2"]}</option><option value="t">{t["fk3"]}</option><option value="c">{t["fk4"]}</option>'
    rs=REG['r'][c];ix=1 if l==p or c=='ch' else 3;rg=[];sep='、' if l in('ja','zh-Hans','zh-Hant') else '، ' if l=='ar' else ', '
    for k in(0,1,2):
        for b in dict.fromkeys(x[2] for x in rs if x[0]==k):rg.append(((b if ix==1 else REG['big'].get(b,b)) if k==0 else t[f'rk{k}'],[x[ix] for x in rs if x[0]==k and x[2]==b]))
    note=f'<p class="st">{po[11]}</p>' if no else f'{terms(T[l],c)}<p class="st">{t["w1"]}</p><p class="sm">{t["w2"]}</p>'
    free='' if no else f'''<section class="k wash" id="free"><div class="w fr"><div><h2>{t['ff']}</h2><p>{t['ffd']}</p><button class="btn" data-k="f">{t['ffb']}</button></div><dl>{''.join('<div><dt>%s</dt><dd>%s</dd></div>'%tuple(t[k].split('|')) for k in('f1r','f2r','f3r','f4r','f5r'))}</dl></div></section>'''
    js={'sn':[x[0] for x in T[l]['S'][:4]]+[SUP[l][15]],'wm':int(c in WARM),'rf':T[l]['ref'],'S':[x[1] for x in T[l]['S']],'KS':[x[0] for x in T['ko']['S']],'ok':T[l]['ok'],'ng':T[l]['ng'],'fv':T[l]['fv'],'c':ko,'cc':c,'l':l}
    return head(l,f'GIPAX {nm} | {T[l]["h1"]}',T[l]['sub'],url(c,l,p),l==p or (l in dict((x[0],x[4]) for x in C)[c]),alt)+f'''<body>
{top.flags(C,c)}<div class="hd"><div class="w top"><a class="b" href="/global/"><img src="/icon-192.png" alt="" width="32" height="32">GIPAX {e(nm)}</a><nav class="nv">{top.dm(top.I[l][0],"<ul>"+"".join(f'<li><a href="#t{i}">{e(x[1])}</a></li>' for i,x in enumerate(ten.items(c,l,IDEA[c,l],pr["app"][1]),1))+f'<li><a href="#pk"><b>{t["pk"]}</b></a></li></ul>')}<a href="#sec">{t['sec']}</a><a href="#try">{t['tr1']}</a><a href="#more">GIPAX +</a></nav><nav class="lg" aria-label="Language">{langs}</nav></div></div>
<main><div class="hero v"><div class="w hg hx"><div><h1>{t['h1']}</h1><p class="s">{t['sub']}</p><div class="bt"><button class="btn" id="on">{t['b1']}</button><a class="btn o" href="#req">{t['b2']}</a></div><p class="ain">{e(top.I[l][10])}</p></div>{top.video(c,cn,l)}
<div class="sheet"><label>{t['sec']}<select id="hs">{''.join(f'<option value="{i}">{e(x[0])}</option>' for i,x in enumerate(T[l]['S']))}</select></label><p class="nd" id="nd" aria-live="polite">{e(T[l]['S'][0][1])}</p><ul class="pp"><li>{t['s1']}</li><li>{t['s2']}</li><li>{t['s3']}</li><li>{t['s4']}</li><li>{t['s4b']}</li><li>{t['s5']}</li></ul></div></div></div>
<div class="live"><div class="w"><strong>{t['live']}</strong>{live}</div></div>
<section class="k wash" id="try"><div class="w"><h2>{t['tr']}</h2><div class="ty"><div><h3>{t['tr1']}</h3><p>{t['td']}</p><button class="btn" data-k="t">{t['trb']}</button></div><div><h3>{t['tr2'].split('|')[0]}</h3><p>{t['tr2'].split('|')[1]}</p><button class="btn" data-k="c">{t['trb']}</button></div></div></div></section>
{ten.section(c,l,cn,IDEA[c,l],pr["app"][1])}
<section class="k wash" id="pk"><div class="w"><h2>{t['pk']}</h2><p class="lead">{t['pkn']}</p><p class="lead">{t['setn']}</p><table class="pk"><tbody>{''.join(f'<tr><th scope="row">{e(a)}</th><td>{e(b)}</td><td>{krw(pr["pk"][i])}</td></tr>' for i,(a,b) in enumerate(T[l]['P']))}{''.join(f'<tr><th scope="row">{e(a)}</th><td>{e(b)}</td><td>{krw(pr["pk2"][i])}</td></tr>' for i,(a,b) in enumerate(T[l]['P2']))}</tbody></table><h3 class="ap">{t['apt']}</h3><table class="pk"><tbody>{''.join('<tr><th scope="row">%s</th><td>%s</td><td>%s</td></tr>'%(*t[k].split('|'),krw(pr['app'][i])) for i,k in enumerate(('ap1','ap2')))}</tbody></table></div></section>
<section class="k wash"><div class="w"><h2>{t['cs']}</h2><p class="lead">{t['csn']}</p><div class="cs">{''.join(f'<div><h3>{e(g)}</h3><ul>{"".join(f"<li>{e(x)}</li>" for x in v)}</ul></div>' for g,v in T[l]['G'])}</div></div></section>
<section class="k" id="sec"><div class="w"><h2>{t['sec']}</h2><ul class="sc">{''.join(f'<li><b>{e(a)}</b>{e(b)}</li>' for a,b in T[l]['S'])}</ul></div></section>
{top.more(c,l,t,WD.get(l,"/world/"+l+"/"),c in LOC)}
{sup(c,l,t)}
<section class="k wash"><div class="w"><h2>{t['rg'].replace('{n}',str(len(rs)))}</h2><p class="lead">{t['rgn']}</p><dl class="rg">{''.join(f'<div><dt>{e(g)}</dt><dd>{e(sep.join(v))}</dd></div>' for g,v in rg)}</dl></div></section>
<section class="k" id="terms"><div class="w nt" style="padding-top:22px"><h2>{t['nt']}</h2>{note}</div></section>
{free}<section class="k" id="req"><div class="w"><h2>{t['f']}</h2><p id="rf" class="rf" hidden></p><form id="fm" novalidate><label>{t['fk']}<select id="k">{kinds}</select></label><label>{t['fs']}<select id="s">{''.join(f'<option value="{i}">{e(x[0])}</option>' for i,x in enumerate(T[l]['S']))}</select></label><label>{t['rg0']}<select id="r"><option value="">-</option>{''.join(f'<optgroup label="{e(g)}">'+''.join(f'<option>{e(x)}</option>' for x in v)+'</optgroup>' for g,v in rg)}</select></label><label>{t['fo']}<input id="o" maxlength="80" autocomplete="organization"></label><label>{t['fn']}<input id="n" maxlength="60" autocomplete="name"></label><label class="x">{t['fe']}<input id="e" type="email" maxlength="100" autocomplete="email" dir="ltr"></label><label class="x">{t['ft']}<textarea id="t" rows="4" maxlength="1500"></textarea></label><label class="ck x"><input type="checkbox" id="c"><span>{t['fc']}</span></label><button class="btn" id="b">{t['fb']}</button><p id="m" class="x" role="status"></p></form></div></section></main>
<footer><div class="w"><p>{t['fx']}</p><p>{t['fo2']}</p><p>GIPAX (지팍스), CEO 조광진, 882-01-04477. Seoul, Korea. <a href="tel:+82-2-783-3353" dir="ltr">+82-2-783-3353</a><a href="mailto:news@dailypress.co.kr">news@dailypress.co.kr</a></p><p>{'<a href="/dubai/ar/" lang="ar">GIPAX دبي</a><a href="/dubai/" lang="en" dir="ltr">GIPAX Dubai</a>' if c=='ae' else ''}</p><p><a href="/#privacy" lang="ko">개인정보처리방침</a><a href="/#terms" lang="ko">이용약관</a><a href="/global/">GIPAX 24</a></p></div></footer>
<dialog id="dg" class="nt pop" aria-labelledby="dh"><div class="in"><p class="cn">{e(cn)}</p><h2 id="dh" tabindex="-1">{po[0]}</h2><p>{po[1]}</p><dl>{f'<div><dt>{po[2]}</dt><dd>{po[3]}</dd></div><div><dt>{po[4]}</dt><dd>{po[5]}</dd></div><div><dt>{po[6]}</dt><dd>{po[7]}</dd></div>' if not no else ''}</dl>{f'<p class="st">{po[11]}</p>' if no else ''}<label class="rl">{po[8]}<select id="dr"><option value="">-</option>{''.join(f'<optgroup label="{e(g)}">'+''.join(f'<option>{e(x)}</option>' for x in v)+'</optgroup>' for g,v in rg)}</select></label>{'' if no else f'<details><summary>{po[10]}</summary>{terms(T[l],c)}</details><p class="st">{t["w1"]}</p><p class="sm">{t["w2"]}</p>'}</div><div class="f"><button class="btn" id="go">{po[9]}</button><button class="btn l" id="cl">{t['close']}</button><button class="btn l" id="td">{t['today']}</button></div></dialog>
<script id="d" type="application/json">{json.dumps(js,ensure_ascii=False).replace('<','\\u003c')}</script><script src="/global/g.js?v=5" defer></script><script src="/global/hello.js?v=3" defer></script>{"" if l=="ko" else '<script src="/global/ask.js?v=1" defer></script>'}{BUG}</body></html>'''
mw=lambda i:(lambda a:f'{a[0]:,}만 원' if a[0]==a[-1] else f'나라에 따라 {a[0]:,}만~{a[-1]:,}만 원')(sorted(fee(c[0])[i]//10000 for c in C if c[0] not in NO))
HF=f'나라마다 처음 {W["quota"][0]}곳은 구축비가 {mw(0)}이고 그다음은 {mw(1)}입니다. 그다음부터는 계약할 때 {W["dn"]}%를 내고 나머지는 {W["mo"]}개월 안에 판매 대금에서 나눠 냅니다.'
G=R+'/global/';os.makedirs(G,exist_ok=True)
for f in('style.css','g.js','sales.js','hello.js','apps.js','cross.js'):open(G+f,'w').write(open(O+f).read())
# 현지인에게 문구가 정확한지 묻는 창(ask.js.tpl, ask.txt). 한국어 화면에는 넣지 않는다
AK={x[0]:x[1:] for x in (y.split('|') for y in open(O+'ask.txt',encoding='utf8').read().strip().split('\n'))};assert set(AK)==set(LN)-{'ko'} and all(len(x)==21 and all(x) for x in AK.values()),{k:len(v) for k,v in AK.items()}
open(G+'ask.js','w',encoding='utf8').write(open(O+'ask.js.tpl',encoding='utf8').read().replace('__A__',json.dumps(AK,ensure_ascii=False,separators=(',',':'))))
json.dump([[r[3],r[1],SE.get(r[0],''),int('c' in r[6])] for r in SA if r[4]==1 and 1<=r[3]<=5],open(G+'apps.json','w'),ensure_ascii=False,separators=(',',':'))
U=['/global/']
for c,ko,nm,p,x in C:
    ls=[p]+x+(['en'] if 'en' not in [p]+x else [])+['ko']
    for l in ls:
        u=url(c,l,p);os.makedirs(R+u,exist_ok=True);open(R+u+'index.html','w').write(regional(c,l,page(c,ko,nm,p,l,ls)))
        if l==p or l in x:U.append(u)
li=lambda q:''.join(f'<li><a href="/global/{c}/ko/"><b>{ko}</b><span>{e(nm)}<br>{", ".join(LN[l] for l in [p]+x)}</span></a></li>' for c,ko,nm,p,x in C if (c in NO)==q)
AP=top.apps();import appall;AA=appall.build();AN=sum(k for _,k in AA);PN={'kr':('대한민국',[(x[1],x[3],x[4]) for x in ten.items('kr','ko',0,0)])};PN.update({c:(ko,[(x[1],x[3],f'/global/{c}/ko/#t{i}') for i,x in enumerate(ten.items(c,'ko',IDEA[c,'ko'],rate(c)['app'][1]),1)]) for c,ko,nm,p,x in C});HD=json.dumps([['kr','대한민국',*top.HI['kr'],'/200/']]+[[c,ko,*top.HI[c],f'/global/{c}/'] for c,ko,nm,p,x in C],ensure_ascii=False);assert [x[0] for x in json.loads(HD)]==top.O
DU='<li><a href="/dubai/ko/"><b>두바이</b><span>دبي, Dubai<br>English, العربية</span></a></li>'  # 도시라서 나라 수에는 넣지 않고 아랍에미리트 바로 뒤에 둔다
def DB(h):
    i=h.index('</li>',h.index('/global/ae/'))+5;return h[:i]+DU+h[i:]
open(G+'index.html','w').write(head('ko','GIPAX 24개국 | 나라마다 다른 업무 앱과 판매 파트너','관청, 도서관, 대학, 작은 회사의 되풀이 일을 줄이는 앱을 24개국 말로 소개합니다. 나라별 상품과 파트너 모집 요강을 보세요.','/global/')+f'''<body>{top.flags(C,'kr')}<div class="hd"><div class="w top"><a class="b" href="/"><img src="/icon-192.png" alt="" width="32" height="32">GIPAX</a><nav class="nv">{top.nations(PN)}{top.menu()}<a href="#homes">홈</a><a href="#link">연결표</a><a href="#apps">앱</a><a href="#co">본부장 모집</a></nav></div></div>
<main><div class="hero v"><div class="w hg"><div><h1>나라를 고르면 그 나라 말로 열립니다</h1><p class="s">관청, 도서관, 대학, 작은 회사가 되풀이하는 일을 줄이는 앱과 홈페이지입니다. 맨 위 국기를 누르면 그 나라 말로 쓴 상품과 현지 판매 파트너 모집 요강이 나옵니다.</p><div class="bt"><a class="btn" href="#homes">파는 상품과 홈 보기</a><a class="btn o" href="#co">나라별 본부장 모집</a></div><p class="ain">{top.I['ko'][10]}</p></div>{top.video('kr','대한민국','ko',True)}</div></div>
<section class="k" id="homes"><div class="w"><h2>지팍스가 만든 홈</h2><p class="lead">이미 열려 있는 홈 가운데 24곳입니다. 한국어 홈이며, 모두 보려면 200홈을 누르세요.</p><ul class="bn">{''.join(map(top.tile,top.SHOW))}</ul><p class="ml"><a class="btn" href="#link">200곳 연결표 보기</a> <a class="btn l" href="/200/">200홈 열기</a></p></div></section>
{top.cross()}
<section class="k wash" id="apps"><div class="w"><h2>가입 없이 바로 쓰는 앱 {AN:,}개</h2><p class="lead">내려받지 않고 휴대폰에서 바로 열립니다. 지금은 모두 열려 있고, 결제가 열리면 일부 앱은 이용권으로 씁니다.</p><div class="af"><label for="aq">앱 찾기</label><input id="aq" type="search" autocomplete="off" placeholder="예: 월급, 전세, 견적서"><div class="ac" role="group" aria-label="갈래"><button type="button" data-g="-1" aria-pressed="true">전체 {AN:,}</button>{"".join(f'<button type="button" data-g="{i}" aria-pressed="false">{e(n)} {k:,}</button>' for i,(n,k) in enumerate(AA))}</div><p id="as" role="status" class="asx"></p></div><ul class="bn" id="al">{AP[0]}</ul><p class="ml"><button type="button" class="btn" id="am">더 보기</button> <button type="button" class="btn l" id="az" hidden>처음 {AP[1]}개만 보기</button></p><noscript><p>갈래별로 보기: <a href="/in/">생활</a>, <a href="https://baroapp.kr/">바로앱</a>, <a href="/sme/">회사</a>, <a href="/city/">우리 동네</a>, <a href="/univ/">대학</a>, <a href="/libapp/">도서관</a></p></noscript></div></section>
<section class="k" id="co"><div class="w"><h2>지역 본부장을 찾는 나라 21곳과 두바이</h2><p class="lead">보증금은 없습니다. {HF} 세금은 따로입니다. 구축비를 내지 않고 소개만 하는 무료 파트너도 있습니다. 지금은 관심 등록만 받으며 돈은 받지 않습니다. 계약은 그 나라 법에 맞는 서류를 드린 뒤에 합니다. 두바이는 현지 사업 허가가 있는 회사와 제휴하며, 하는 일은 두바이 홈에 따로 적었습니다.</p><ul class="gl">{DB(li(False))}</ul></div></section>
<section class="k wash"><div class="w"><h2>관심 등록부터 받는 나라</h2><p class="lead">미국과 중국은 조건을 현지 법에 맞춰 확인한 뒤 알려 드립니다. 지금은 관심 등록과 견적 문의를 받습니다.</p><ul class="gl">{li(True)}</ul></div></section>
<section class="k"><div class="w"><h2>대한민국</h2><ul class="gl"><li><a href="/branch/"><b>국내 지역 본부장</b><span>보증금 없는 소개 파트너부터</span></a></li><li><a href="/city/"><b>자치단체 앱</b><span>주민과 부서가 쓰는 앱</span></a></li><li><a href="/libapp/"><b>도서관 앱</b><span>이용자와 사서가 쓰는 앱</span></a></li><li><a href="/univ/"><b>대학 앱</b><span>학생과 행정 부서가 쓰는 앱</span></a></li><li><a href="/sme/"><b>중소기업 앱</b><span>업종과 고민으로 고르는 앱</span></a></li></ul></div></section></main>
<footer><div class="w"><p>외국어 화면은 AI가 번역했고 아직 현지인 감수를 받지 않았습니다. 정부나 공공기관의 공식 누리집이 아닙니다.</p><p>판매·운영 지팍스(GIPAX), 대표 조광진, 사업자등록번호 882-01-04477. <a href="tel:02-783-3114">02-783-3114</a></p><p><a href="/#privacy">개인정보처리방침</a><a href="/#terms">이용약관</a></p></div></footer><script id="hd" type="application/json">{HD}</script><script src="/global/hello.js?v=3" defer></script><script src="/global/apps.js?v=1" defer></script><script src="/global/cross.js?v=1" defer></script><script src="https://baroapp.kr/shared/gip-desk200.js?v=1" defer></script>{BUG}</body></html>''')
# 판매 신고 화면: 계약한 파트너만 쓴다. 색인하지 않고 어디에도 연결하지 않는다
P2=[(a[0],b[0]) for a,b in zip(T['ko']['P'],T['en']['P'])];S2=[(a[0],b[0]) for a,b in zip(T['ko']['S'],T['en']['S'])]
os.makedirs(G+'sales',exist_ok=True);op=lambda L:''.join(f'<option value="{e(k)}">{e(en)} ({e(k)})</option>' for k,en in L)
open(G+'sales/index.html','w').write(head('en','GIPAX partner sales report','Contracted GIPAX partners report each sale or refund here.','/global/sales/',False)+f'''<body><div class="w top"><a class="b" href="/global/"><img src="/icon-192.png" alt="" width="32" height="32">GIPAX</a></div>
<main class="w" style="padding-block:28px 60px"><h1 style="font-size:clamp(28px,4vw,42px)">Partner sales report</h1><p class="lead" style="margin-top:10px">For contracted partners only. Send one report for each payment or refund. Head office checks it against the contract before it counts. Head office’s share follows the list price, even when you sell for less. <span lang="ko">계약한 파트너가 결제나 환불을 한 건씩 신고하는 화면입니다. 깎아 팔아도 본사 몫은 정가로 셈합니다.</span></p>
<form id="fm" novalidate><label>Partner number (파트너 번호)<input id="no" maxlength="10" placeholder="JP-001" autocomplete="off"></label><label>Report (구분)<select id="k"><option value="판매">Sale (판매)</option><option value="환불">Refund (환불)</option></select></label><label>Customer organisation (산 기관)<input id="o" maxlength="80" autocomplete="off"></label><label>Sector (분야)<select id="s">{op(S2)}</select></label><label>Product (상품)<select id="p"><optgroup label="Package">{op(P2)}{op([(a[0]+' 전문' if i<4 else a[0],b[0]+' pack') for i,(a,b) in enumerate(zip(T['ko']['P2'],T['en']['P2']))])}</optgroup><optgroup label="Single app">{op([(T['ko']['ap1'].split('|')[0],T['en']['ap1'].split('|')[0]),(T['ko']['ap2'].split('|')[0],T['en']['ap2'].split('|')[0])])}</optgroup></select></label><label>App name, for a single app (앱 이름)<input id="a" maxlength="60" autocomplete="off"></label><label>Original report number, for a refund (원래 신고 번호)<input id="g" maxlength="24" placeholder="S261225-0900-ABC" autocomplete="off"></label><label>Quantity (수량)<input id="q" type="number" min="1" max="1000" step="1" value="1" inputmode="numeric"></label><label>Amount in KRW, tax not included (원, 세금 뺀 금액)<input id="w" type="number" min="1" step="1" inputmode="numeric"></label><label>Payment date (결제한 날)<input id="d" type="date"></label><label class="x">Note, no personal details (메모, 개인정보는 빼고)<textarea id="t" rows="3" maxlength="500"></textarea></label><button class="btn x" id="b">Send report (신고 보내기)</button><p id="m" class="x" role="status"></p></form></main>
<footer><div class="w"><p>GIPAX (지팍스), CEO 조광진, 882-01-04477. <a href="mailto:news@dailypress.co.kr">news@dailypress.co.kr</a></p></div></footer><script src="/global/sales.js?v=2" defer></script></body></html>''')
s=open(R+'/sitemap.xml').read();s=re.sub(r'<url><loc>https://www\.gipax\.kr/global/[^<]*</loc></url>','',s);s=s.replace('</urlset>',''.join(f'<url><loc>https://www.gipax.kr{u}</loc></url>' for u in U)+'</urlset>');open(R+'/sitemap.xml','w').write(s)
print('화면',sum(1 for _,_,fs in os.walk(G) for f in fs if f=='index.html'),'색인',len(U))
import subprocess;subprocess.run(['python3',__import__('os').path.join(__import__('os').path.dirname(__import__('os').path.dirname(__import__('os').path.abspath(__file__))),'marks12','apply.py')])  # 대표가 정한 마크와 색
