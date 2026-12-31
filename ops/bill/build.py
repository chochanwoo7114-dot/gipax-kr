"""법안데스크(gipax.kr/bill)를 만든다. python3 ops/bill/build.py [--check] [--art]
기사는 data/<id>.json 한 건이 한 편. 틀리게 적으면 만들지 않고 멈춘다."""
import os,json,sys,re,glob,shutil,datetime
from html import escape as E
H=os.path.dirname(os.path.abspath(__file__));R=os.path.dirname(os.path.dirname(H));D=R+'/bill'
N='법안데스크';U='https://www.gipax.kr/bill/'
C=json.load(open(H+'/site.json',encoding='utf8'));CM=C['committees'];TG=C['targets'];AR=C['areas']
AO={c:a for a in AR for c in a[3]}
ST={'발의':1,'심사 중':2,'본회의 대기':3,'시행 예정':4,'시행 중':5};SN=['발의','위원회','법사위','본회의','시행']
B=[json.load(open(f,encoding='utf8')) for f in sorted(glob.glob(H+'/data/*.json'))]
bad=[]
for b in B:
    i=b.get('id','?');e=lambda m:bad.append(f'{i}: {m}')
    for k in 'id t law c sub st d dt fine lead what eco prob biz org who src hist pub up'.split():
        if k not in b:e(k+' 없음')
    if any(x.startswith(i+':') for x in bad):continue
    if not re.fullmatch(r'[a-z0-9-]{3,40}',i):e('id 형식')
    if b['c'] not in CM:e('위원회 '+b['c'])
    elif b['sub'] and b['sub'] not in CM[b['c']][2]:e('소위원회 '+b['sub'])
    if b['st'] not in ST:e('단계 '+b['st'])
    if len(b['t'])>44:e('제목이 44자를 넘음')
    for k in('what','eco','prob','biz','org'):
        if not b[k] or not all(isinstance(x,str) and x for x in b[k]):e(k+' 비어 있음')
    if not b['src'] or not all(re.match(r'https?://',s[1]) for s in b['src']):e('출처')
    for v in[b['d'],b['pub'],b['up']]+[h[0] for h in b['hist']]:
        if v:
            try:datetime.date.fromisoformat(v)
            except ValueError:e('날짜 '+v)
    if not b['who'].get('tg') or not set(b['who']['tg'])<=set(TG):e('대상')
    if re.search(r'반드시 망|폭탄|충격|경악|수익 보장|<|—',json.dumps(b,ensure_ascii=False)):e('쓰지 않는 표현')
if len({b['id'] for b in B})!=len(B):bad.append('id 겹침')
if bad:print('\n'.join(bad));sys.exit(1)
print(len(B),'건 정상')
if '--check' in sys.argv:sys.exit()
for x in('b','c','for','politics','economy','society','culture'):shutil.rmtree(D+'/'+x,ignore_errors=True)
os.makedirs(D,exist_ok=True)
UP=max(b['up'] for b in B)
kd=lambda s:(lambda x:f'{x.year}년 {x.month}월 {x.day}일')(datetime.date.fromisoformat(s))
B.sort(key=lambda b:(b['pub'],b['up'],b['id']),reverse=True)
css=open(H+'/style.css',encoding='utf8').read()
FT=f'''<footer><div class="w"><p>판매·운영 지팍스(GIPAX), 대표 조광진, 사업자등록번호 882-01-04477. 통신판매업 신고번호 제2026-서울강남-07366호. 서울 강남구 봉은사로 317, 2층 2426호(논현동, 아모제논현빌딩). <a href="tel:027833114">02-783-3114</a> <a href="mailto:news@dailypress.co.kr">news@dailypress.co.kr</a></p><p>공개 자료를 바탕으로 AI가 쓰고 자동으로 올리는 해설입니다. 국회의 공식 자료가 아니며 법률, 세무 자문이 아닙니다. 결정하기 전에 법령 원문과 전문가에게 확인하세요. 틀린 곳을 알려 주시면 고치겠습니다.</p><p>더 자세한 기사는 <a href="https://www.thedailymoney.com" rel="noopener">thedailymoney.com</a>에서 확인</p><p class="fl"><a href="/">지팍스 오르빗 첫 화면</a><a href="/200/">지팍스 오르빗 200홈</a><a href="/app/">GIP 슈퍼앱</a><a href="https://globalinvestpartner.com/">GIP 지주</a><a href="/newsroom/">기관 편집국</a><a href="/safety/">안전도움</a><a href="/pay/#refund">환불 규정</a><a href="/#privacy">개인정보처리방침</a><a href="/#terms">이용약관</a></p></div></footer>'''
JS='<script src="/bill/app.js?v=1" defer></script>'
TAIL='<script src="https://baroapp.kr/shared/gip-stat.js?v=1" defer></script><script src="https://baroapp.kr/shared/gip-bug.js?v=6" data-gip-bug="lite" data-gip-set="guard" defer></script><script src="/lib/askai.js?v=1" defer></script><script src="https://baroapp.kr/shared/gip-desk200.js?v=1" defer></script></body></html>'
def page(path,t,ds,body,ld=None,cur='',form=False):
    u=U+path
    nav=''.join(f'<a href="/bill/{a[0]}/"{" aria-current=page" if a[0]==cur else ""}>{a[1]}</a>' for a in AR)
    h=f'''<!DOCTYPE html><html lang="ko"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>{E(t)}</title><meta name="description" content="{E(ds)}"><link rel="canonical" href="{u}"><link rel="manifest" href="/bill/app.webmanifest"><link rel="alternate" type="application/rss+xml" title="{N}" href="/bill/feed.xml"><meta property="og:type" content="{'article' if path.startswith('b/') else 'website'}"><meta property="og:title" content="{E(t)}"><meta property="og:description" content="{E(ds)}"><meta property="og:url" content="{u}"><meta property="og:image" content="{U}og.png"><meta name="twitter:card" content="summary_large_image"><meta name="theme-color" content="#0f4c49"><link rel="icon" href="/bill/mark.png"><link rel="apple-touch-icon" href="/bill/mark.png"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin><link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Gothic+A1:wght@400;600;700&family=Hahmlet:wght@500;700&display=swap"><style>{css}</style>{''.join('<script type="application/ld+json">'+json.dumps(x,ensure_ascii=False).replace('<','\\u003c')+'</script>' for x in(ld or[]))}</head><body><header><div class="w top"><a class="lg" href="/bill/"><img src="/bill/mark.png" alt="" width="40" height="40">{N}</a><nav aria-label="분야">{nav}</nav></div></header><main>{body}</main>{FT}{JS}{'<script src="/bill/send.js?v=1" defer></script>' if form else ''}{TAIL}'''
    os.makedirs(D+'/'+path,exist_ok=True);open(D+'/'+path+'index.html','w',encoding='utf8').write(h)
lamp=lambda b:'<ol class="lamp" aria-label="국회 단계">'+''.join(f'<li{" class=on" if n<ST[b["st"]] else ""}>{s}</li>' for n,s in enumerate(SN))+'</ol>'
dd=lambda b:f'<b class="dd" data-d="{b["d"]}">{kd(b["d"])}</b>' if b['d'] else f'<b class="dd no">{b["st"]}</b>'
card=lambda b,h='h3':f'<li class="it"><a href="/bill/b/{b["id"]}/">{dd(b)}<{h}>{E(b["t"])}</{h}><p>{E(b["lead"])}</p></a><div class="mt"><span>{E(b["law"])}</span><a href="/bill/c/{b["c"]}/">{CM[b["c"]][0]}</a></div>{lamp(b)}</li>'
ul=lambda x:'<ul>'+''.join(f'<li>{E(i)}</li>' for i in x)+'</ul>'
nm=lambda c:sum(b['c']==c for b in B)
# 기사
for b in B:
    c=CM[b['c']];a=AO[b['c']];re_=[x for x in B if x is not b and x['c']==b['c']]+[x for x in B if x['c']!=b['c'] and set(x['who']['tg'])&set(b['who']['tg'])-{'all'}]
    who=', '.join(TG[t] for t in b['who']['tg'])+(f', 직원 {b["who"]["mn"]}명 이상' if b['who']['mn']>1 else '')
    body=f'''<article class="w ar"><p class="cr"><a href="/bill/{a[0]}/">{a[1]}</a><a href="/bill/c/{b["c"]}/">{c[0]}</a>{f'<span>{b["sub"]}</span>' if b['sub'] else ''}</p><h1>{E(b['t'])}</h1><p class="ld">{E(b['lead'])}</p>
<div class="bx"><div>{dd(b)}<p>{E(b['dt'])}</p></div><dl><div><dt>놓치면</dt><dd>{E(b['fine'])}</dd></div><div><dt>해당하는 곳</dt><dd>{E(who)}</dd></div><div><dt>법 이름</dt><dd>{E(b['law'])}</dd></div></dl>{lamp(b)}</div>
<div class="cols"><div><h2>무엇이 바뀌나</h2>{ul(b['what'])}<h2>경제에 미치는 영향</h2>{ul(b['eco'])}<h2>문제점과 엇갈리는 의견</h2>{ul(b['prob'])}</div>
<div class="act"><h2>기업이 할 일</h2>{ul(b['biz'])}<h2>협회와 단체가 할 일</h2>{ul(b['org'])}<div class="row"><button type="button" class="bt" id="cp">할 일 복사</button><a class="bt p" href="/bill/?law={b['id']}#ask">우리 업종에 맞게 물어보기</a></div><p class="msg" id="cm" role="status"></p></div></div>
<h2>지나온 길과 다음 날짜</h2><ol class="hs">{''.join(f'<li><time datetime="{x[0]}">{kd(x[0])}</time>{E(x[1])}</li>' for x in b['hist'])}</ol>
<h2>출처</h2><ul class="sr">{''.join(f'<li><a href="{E(s[1])}" rel="noopener" target="_blank">{E(s[0])}</a></li>' for s in b['src'])}<li><a href="https://www.law.go.kr" rel="noopener" target="_blank">국가법령정보센터에서 법령 원문 찾기</a></li></ul><p class="sm">올린 날 {kd(b['pub'])}, 확인한 날 {kd(b['up'])}. AI가 공개 자료로 쓴 해설입니다.</p></article>
<section class="w"><h2>이어서 볼 해설</h2><ul class="ls">{''.join(card(x) for x in re_[:3])}</ul></section>'''
    page(f'b/{b["id"]}/',f'{b["t"]} | {N}',b['lead'],body,[{"@context":"https://schema.org","@type":"NewsArticle","headline":b['t'],"description":b['lead'],"datePublished":b['pub'],"dateModified":b['up'],"inLanguage":"ko","mainEntityOfPage":U+f'b/{b["id"]}/',"image":U+'og.png',"author":{"@type":"Organization","name":N},"publisher":{"@type":"Organization","name":"지팍스(GIPAX)"}}],a[0])
# 위원회와 분야
def subs(c):
    o='';k=CM[c]
    for s in k[2]+['']:
        L=[b for b in B if b['c']==c and b['sub']==s]
        if s=='' and not L:continue
        o+=f'<h2 id="s{k[2].index(s) if s else "x"}">{s or "특별위원회와 그 밖"}</h2>'+(f'<ul class="ls">{"".join(card(b) for b in L)}</ul>' if L else '<p>아직 올린 해설이 없습니다. 이 소위원회 법안이 궁금하면 <a href="/bill/#ask">알려 주세요</a>.</p>')
    return o
NT='<p class="sm">소위원회 이름과 구성은 바뀔 수 있습니다. 최신 명단은 <a href="https://www.assembly.go.kr" rel="noopener" target="_blank">국회 누리집</a>에서 확인하세요.</p>'
for c,k in CM.items():
    a=AO[c];page(f'c/{c}/',f'{k[0]} 법안 해설 | {N}',f'{k[0]}에서 다루는 법안을 소위원회별로 나누어 경제 영향과 기업, 협회가 할 일을 설명합니다.',f'<section class="w pg"><p class="cr"><a href="/bill/{a[0]}/">{a[1]}</a></p><h1>{k[0]}</h1><p class="ld">{k[1]}을 다룹니다. 해설 {nm(c)}편이 있습니다.</p>{subs(c)}{NT}</section>',None,a[0])
for a in AR:
    page(a[0]+'/',f'{a[1]} 법안 해설 | {N}',f'{a[1]} 분야 국회 법안({a[2]})을 위원회와 소위원회별로 풀어 쓴 해설입니다.',f'<section class="w pg"><h1>{a[1]}</h1><p class="ld">{a[2]}에 관한 법안입니다. 위원회와 소위원회를 골라 보세요.</p><ul class="cm">{"".join(f"""<li><a href="/bill/c/{c}/"><b>{CM[c][0]}</b><span>해설 {nm(c)}편</span></a>{"".join(f"<a class=sb href=/bill/c/{c}/#s{i}>{s}</a>" for i,s in enumerate(CM[c][2]))}</li>""" for c in a[3])}</ul><h2>{a[1]} 해설 모두 보기</h2><ul class="ls">{"".join(card(b) for b in B if b["c"] in a[3])}</ul>{NT}</section>',None,a[0])
# 대상별 대응 전략
srt=lambda L:sorted(L,key=lambda b:(b['d'] or '9999','원 이하' not in b['fine'],b['id']))
live=[b for b in B if ST[b['st']]>3];pend=[b for b in B if ST[b['st']]<4]
def plan(L,k):return ''.join(f'<li>{dd(b)}<div><h3><a href="/bill/b/{b["id"]}/">{E(b["t"])}</a></h3><p class="sm">{E(b["dt"])}</p>{ul(b[k])}</div></li>' for b in srt(L))
FOR=[('company','기업 대응 전략','날짜가 정해진 법부터 순서대로 하면 됩니다',live,'biz','시행 중이거나 시행일이 정해진 법에서 기업이 할 일만 모았습니다.'),('association','협회 대응 전략','법이 굳기 전에 업종의 의견을 내세요',pend,'org','아직 심사 중이거나 본회의를 기다리는 법안입니다. 의견을 낼 수 있는 때는 지금입니다.'),('group','조합과 단체 대응 전략','회원에게 먼저 알리는 것이 가장 큰 도움입니다',live,'org','이미 정해진 법입니다. 회원에게 알리고 함께 준비할 일을 모았습니다.')]
for p,t,h,L,k,d in FOR:
    page(f'for/{p}/',f'{t} | {N}',d,f'<section class="w pg"><p class="cr"><span>{t}</span></p><h1>{h}</h1><p class="ld">{d} 해설이 올라오면 이 목록도 함께 바뀝니다. 마지막 확인 {kd(UP)}.</p><ol class="pl">{plan(L,k)}</ol><p><a class="bt" href="/bill/#ask">우리 업종에 맞는 정리 물어보기</a></p></section>')
# 첫 화면
dl=srt([b for b in B if b['d'] and b['d']>'2026-12-26'])
J=[dict(i=b['id'],t=b['t'],f=b['fine'],d=b['d'],n=b['dt'],s=ST[b['st']],m=b['who']['mn'],g=b['who']['tg'],b=b['biz'][0]) for b in B]
PR=[('기업','우리 회사 법안 알림','업종과 직원 수에 맞는 법만 골라 할 일과 날짜를 정리해 보내 드립니다.','대표, 총무, 인사 담당자'),('협회','협회 이름으로 내는 해설','업종에 걸린 법안을 다달이 정리해 협회 이름으로 회원사에 보낼 수 있게 만들어 드립니다.','사무국, 정책 담당자'),('조합과 단체','소식지에 싣는 법안 면','지금 내는 소식지에 법안 해설 면을 더합니다. 소식지가 없으면 <a href="/newsroom/">기관 편집국</a>에서 함께 만듭니다.','조합, 상인회, 연합회'),('협회와 단체','의견서 초안','심사 중인 법안에 낼 의견의 근거와 조항별 요구를 글로 정리합니다. 제출은 단체가 직접 합니다.','입법예고와 심사에 대응할 때')]
FQ=[('기사를 보는 데 돈이 드나요?','아닙니다. 이곳의 해설은 모두 무료입니다. 업종에 맞게 따로 정리해 달라고 맡기실 때만 비용이 들고, 규모를 듣고 견적을 먼저 드립니다.'),('얼마나 자주 새 법안이 올라오나요?','평일에 국회 소식과 정부 발표를 확인해 새 법안이나 바뀐 단계를 올립니다. 확인할 만한 출처가 없으면 그날은 올리지 않습니다.'),('기사는 누가 쓰나요?','AI가 공개된 기사, 법무법인 자료, 정부 발표를 읽고 쓰고 자동으로 올립니다. 기사마다 출처와 확인한 날을 적습니다. 중요한 결정은 법령 원문과 전문가에게 확인하세요.'),('정치적인 의견을 담나요?','아닙니다. 다툼이 있는 법안은 양쪽 주장을 함께 적고, 사업하는 분이 준비할 일에 집중합니다.')]
opt=lambda d:''.join(f'<option value="{k}">{v}</option>' for k,v in d.items() if k!='all')
home=f'''<section class="hero"><div class="w"><h1>법은 몰랐다고<br>봐주지 않습니다</h1><p>국회에서 바뀌는 법이 우리 회사에 언제, 얼마로 돌아오는지 풀어 씁니다. 기업과 협회가 할 일까지 무료로 보세요.</p></div></section>
<section class="w bw"><div class="bd"><h2>다가오는 날짜</h2><ol class="dl">{''.join(f'<li><a href="/bill/b/{b["id"]}/">{dd(b)}<span class="n">{E(b["t"])}</span><span class="f">{E(b["fine"])}</span></a></li>' for b in dl)}</ol></div></section>
<section class="w s" id="my"><h2>우리 회사에 걸리는 법 찾기</h2><p>두 가지만 고르면 해당하는 법과 놓쳤을 때의 부담이 나옵니다. 고른 내용은 이 기기 밖으로 나가지 않습니다.</p><div class="pk"><label>어떤 일을 하시나요<select id="g">{opt(TG)}</select></label><label>직원은 몇 명인가요<select id="m"><option value="0">혼자 일함</option><option value="5" selected>1명에서 49명</option><option value="50">50명에서 499명</option><option value="500">500명 이상</option></select></label></div><p class="big" id="mc" role="status"></p><ol class="dl my" id="ml"></ol></section>
<section class="gr"><div class="w"><h2>분야와 소위원회로 찾기</h2><div class="g4">{''.join(f"""<div><h3><a href="/bill/{a[0]}/">{a[1]}</a></h3>{"".join(f'<details><summary>{CM[c][0]} <span>{nm(c)}</span></summary>'+"".join(f'<a href="/bill/c/{c}/#s{i}">{s}</a>' for i,s in enumerate(CM[c][2]))+f'<a href="/bill/c/{c}/">위원회 전체 보기</a></details>' for c in a[3])}</div>""" for a in AR)}</div></div></section>
<section class="w s"><h2>법안 해설</h2><p>해설 {len(B)}편. 마지막 확인 {kd(UP)}. <a href="/bill/feed.xml">RSS로 받아 보기</a></p><label class="q">찾기<input type="search" id="q" placeholder="자사주, 렌터카, 과태료" autocomplete="off"></label><p id="qn" role="status"></p><ul class="ls" id="ls">{''.join(card(b) for b in B)}</ul></section>
<section class="w s"><h2>누구의 대응이 필요한가요</h2><ul class="fr">{''.join(f'<li><a href="/bill/for/{p}/"><b>{t}</b><span>{d}</span></a></li>' for p,t,h,L,k,d in FOR)}</ul></section>
<section class="ask" id="ask"><div class="w tw"><div><h2>맡기면 이렇게 해 드립니다</h2><p>해설을 읽는 것은 무료입니다. 업종에 맞춘 정리가 필요할 때만 맡기세요. 규모를 듣고 비용을 글로 먼저 알려 드린 뒤 시작합니다.</p><ul class="pr">{''.join(f'<li><b>{n}</b><span class="sm">{k}: {w}</span>{d}</li>' for k,n,d,w in PR)}</ul></div>
<form id="fm" data-home="{N}" novalidate><label>무엇이 필요하세요<select id="fm-k">{''.join(f'<option>{n}</option>' for _,n,_,_ in PR)}<option>다뤄 줬으면 하는 법안</option><option>틀린 곳 알리기</option></select></label><label>회사나 단체 이름<input id="fm-o" autocomplete="organization" maxlength="60"></label><label>이름<input id="fm-n" autocomplete="name" maxlength="40"></label><label>전화번호 또는 메일<input id="fm-e" maxlength="80"></label><label>궁금한 점<textarea id="fm-x" rows="5" maxlength="1500"></textarea></label><label class="ck"><input type="checkbox" id="fm-c"><span>[필수] CONSENT</span></label><button class="bt" id="fm-b">보내기</button><p id="fm-m" role="status"></p></form></div></section>
<section class="w s"><h2>자주 묻는 질문</h2>{''.join(f'<details class="fq"><summary>{q}</summary><p>{a}</p></details>' for q,a in FQ)}</section><script type="application/json" id="dt">{json.dumps(J,ensure_ascii=False).replace('<','\\u003c')}</script>'''
con=re.search(r'\[필수\] (.*?)</span>',open(R+'/ops/yakjeong/build.py',encoding='utf8').read(),re.S).group(1)
home=home.replace('CONSENT',con)
DS='국회에서 바뀌는 법을 정치, 경제, 사회, 문화와 소위원회별로 나누어 경제 영향, 문제점, 기업과 협회가 할 일을 해설합니다.'
page('',f'{N}: 국회 법안이 우리 회사에 미치는 영향과 할 일 | 지팍스 오르빗',DS,home,[{"@context":"https://schema.org","@type":"WebSite","name":N,"url":U,"description":DS,"inLanguage":"ko","publisher":{"@type":"Organization","name":"지팍스(GIPAX)","telephone":"02-783-3114"}},{"@context":"https://schema.org","@type":"FAQPage","mainEntity":[{"@type":"Question","name":q,"acceptedAnswer":{"@type":"Answer","text":a}} for q,a in FQ]}],form=True)
w=lambda f,s:open(D+'/'+f,'w',encoding='utf8').write(s)
w('app.js','(()=>{'+open(H+'/app.src.js',encoding='utf8').read()+'})();\n');w('send.js',open(R+'/ops/trio/send.js',encoding='utf8').read())
json.dump({'name':N,'short_name':N,'description':DS,'id':'/bill/','start_url':'/bill/','scope':'/bill/','display':'standalone','lang':'ko','background_color':'#ffffff','theme_color':'#0f4c49','icons':[{'src':f'/bill/app-{z}.png','sizes':f'{z}x{z}','type':'image/png'} for z in(192,512)]},open(D+'/app.webmanifest','w',encoding='utf8'),ensure_ascii=False)
rf=lambda s:datetime.datetime.fromisoformat(s+'T08:00:00+09:00').strftime('%a, %d %b %Y %H:%M:%S +0900')
w('feed.xml','<?xml version="1.0" encoding="UTF-8"?><rss version="2.0"><channel><title>'+N+'</title><link>'+U+'</link><description>'+DS+'</description><language>ko</language>'+''.join(f'<item><title>{E(b["t"])}</title><link>{U}b/{b["id"]}/</link><guid>{U}b/{b["id"]}/</guid><pubDate>{rf(b["pub"])}</pubDate><description>{E(b["lead"])}</description></item>' for b in B[:40])+'</channel></rss>')
# sitemap: 이 홈의 주소만 새로 쓴다
sm=open(R+'/sitemap.xml',encoding='utf8').read();sm=re.sub(r'<url><loc>https://www\.gipax\.kr/bill/.*?</url>\n?','',sm,flags=re.S)
us=['']+[a[0]+'/' for a in AR]+[f'c/{c}/' for c in CM]+[f'for/{f[0]}/' for f in FOR]+[f'b/{b["id"]}/' for b in B];um={f'b/{b["id"]}/':b['up'] for b in B}
open(R+'/sitemap.xml','w',encoding='utf8').write(sm.replace('</urlset>',''.join(f'<url><loc>{U}{x}</loc><lastmod>{um.get(x,UP)}</lastmod></url>\n' for x in us)+'</urlset>'))
if '--art' in sys.argv:
    from playwright.sync_api import sync_playwright
    from PIL import Image
    s='<svg viewBox="0 0 96 96"><rect width="96" height="96" fill="#0f4c49"/><path d="M20 44a28 22 0 0 1 56 0z" fill="#fff"/><path d="M14 50h68v7H14zM14 78h68v7H14z" fill="#fff"/><path d="M22 61h8v13h-8zM44 61h8v13h-8z" fill="#fff"/><path d="M66 61h8v13h-8z" fill="#f4b81c"/></svg>'
    with sync_playwright() as p:
        g=p.chromium.launch().new_page(viewport=dict(width=512,height=512));g.set_content('<body style="margin:0">'+s.replace('<svg','<svg width=512 height=512'));g.screenshot(path=D+'/mark.png')
        g.set_viewport_size(dict(width=1200,height=630));g.set_content(f'<style>body{{margin:0;width:1200px;height:630px;box-sizing:border-box;padding:60px 76px;background:#0f4c49;color:#fff;font-family:"Noto Serif CJK KR",serif;display:flex;flex-direction:column;justify-content:space-between}}div{{display:flex;align-items:center;gap:20px;font-size:42px;font-weight:700}}h1{{font-size:96px;line-height:1.25;margin:0;letter-spacing:-.03em}}</style><div>{s.replace("<svg","<svg width=92 height=92")}{N}</div><h1>법은 몰랐다고<br>봐주지 않습니다</h1><div style="font-size:30px;color:#f4b81c">국회 법안의 경제 영향과 할 일  gipax.kr/bill</div>');g.screenshot(path=D+'/og.png')
    for z in(192,512):Image.open(D+'/mark.png').convert('RGB').resize((z,z),Image.LANCZOS).save(D+f'/app-{z}.png')
