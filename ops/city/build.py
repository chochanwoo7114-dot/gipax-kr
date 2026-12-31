"""우리 동네 앱 200 + 자치단체 243곳 화면. python3 ops/city/build.py"""
import os,re,json,html,subprocess
from openpyxl import load_workbook
E=html.escape;H=os.path.dirname(os.path.abspath(__file__));R=os.path.abspath(H+'/../..')+'/';O=R+'city/';V='?v=4'
SITE='https://www.gipax.kr'
def cities():
    f=H+'/cities.json'
    if os.path.exists(f): return json.load(open(f))
    t=open(R+'biz/local/index.html').read();L=json.loads(re.search(r'const L=(\[\[.*?\]\])[;,]',t,re.S)[1])
    X={}
    for r in list(load_workbook('/home/claude/work/city/l243.xlsx',read_only=True).worksheets[0].iter_rows(values_only=True))[1:]: X[(r[0] or r[1],r[1])]=r
    num=lambda z:float(str(z).replace(',','')) if z else 0
    out=[]
    for i,(p,n,t_,sea) in enumerate(L,1):
        x=X.get((p,n or p));assert x,(p,n)
        if t_==0: to=(p+'지사') if p.endswith('도') else p+'장'
        else: to=n+('수' if n.endswith('군') else '청장' if n.endswith('구') else '장')
        if to.endswith('군수'): pass
        out.append(dict(i=i,p=p,n=n,t=t_,sea=sea,to=to,pop=int(num(x[3])),km=num(x[4]),dec=1 if x[5] else 0))
    json.dump(out,open(f,'w'),ensure_ascii=False,indent=0);return out
C=cities()
JS="global.window={};const fs=require('fs');const h=process.argv[1],o={};for(const f of['r','g','n']){new Function(fs.readFileSync(h+'/lib.js','utf8')+fs.readFileSync(h+'/'+f+'.js','utf8')+';window.DB=DB')();o[f]=Object.keys(window.DB).map(k=>{const a=window.DB[k];return{id:k,g:a.g,n:a.n,h:a.h,no:a.o.no||[],ct:a.o.ct||[]}})}console.log(JSON.stringify(o))"
DB=json.loads(subprocess.check_output(['node','-e',JS,H]))
CAT=dict(r=['민원과 서류','교통과 주차','쓰레기와 환경','안전과 재난','병원과 건강','어르신과 돌봄','아이와 교육','집과 동네','일자리와 가게','농어촌과 마을'],g=['민원실','총무와 인사','기획과 예산','의회와 감사','계약과 회계','복지','안전과 건설','교통과 환경','홍보와 문화관광','농정, 경제, 인구'],n=['새로 만든 앱'])
A={a['id']:dict(a,s=s,c=CAT[s][k//10]) for s in 'rgn' for k,a in enumerate(DB[s])};assert len(A)==209
for i in('app-retire','app-check'): A[i]['k']='g'
K_=lambda a:a.get('k') or ('g' if a['s']=='g' else 'r')
def parts(f):
    s=open(f'{H}/{f}.js').read();return {re.match(r"(?:A|CK|SC)\('([^']+)'",x)[1]:x.strip() for x in re.split(r"^(?=(?:A|CK|SC)\(')|^/\* =+.*$",s,flags=re.M) if re.match(r"(?:A|CK|SC)\('",x or '')}
SRC={**parts('r'),**parts('g'),**parts('n')};assert set(SRC)==set(A),set(A)-set(SRC)
def put(p,t):
    os.makedirs(os.path.dirname(O+p),exist_ok=True);open(O+p,'w').write(t)
FONT='<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin><link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=IBM+Plex+Sans+KR:wght@400;500;600;700&display=swap">'
def head(t,d,u,side='r',icon='/city/icon.svg',x=''):
    k='#00613a' if side=='r' else '#0a4a9e'
    return f'<!DOCTYPE html><html lang="ko"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>{E(t)}</title><meta name="description" content="{E(d)}"><link rel="canonical" href="{SITE}{u}"><meta property="og:title" content="{E(t)}"><meta property="og:description" content="{E(d)}"><meta property="og:url" content="{SITE}{u}"><meta property="og:image" content="{SITE}/city/og.png"><meta name="twitter:card" content="summary_large_image"><meta name="theme-color" content="{k}"><link rel="icon" href="{icon}" type="image/svg+xml">{FONT}<link rel="stylesheet" href="/city/style.css{V}">{x}</head>'
NAV='<header class="np"><div class="w"><a class="br" href="/city/"><img src="/city/icon.svg" alt="" width="36" height="36">우리 동네 앱</a><nav><a href="/city/r/">주민 앱 100</a><a href="/city/g/">부서 앱 100</a><a href="/city/n/">새 앱 12</a><a href="/city/#local">243곳 화면</a><a href="/city/bot/">보이스 봇</a><a href="/city/kit/">제작 상품</a></nav></div></header>'
FOOT='<footer class="np"><div class="w"><p><img src="https://www.gipax.kr/brand/orbit/badge.svg" alt="" width="26" height="26" style="display:inline-block;width:26px;height:26px;margin:-5px 7px -5px 0;vertical-align:middle">지팍스 오르빗(GIPAX ORBIT)이 만든 민간 안내입니다. 시청, 군청, 구청의 공식 누리집이 아닙니다.</p><p>적은 내용은 이 기기에만 남고 밖으로 보내지 않습니다. 안내는 참고용이며 법률, 세무, 의료 자문이 아닙니다. 2026년 12월 24일 확인.</p><p>판매·운영 지팍스(GIPAX), 대표 조광진, 사업자등록번호 882-01-04477. 통신판매업 신고번호 제2026-서울강남-07366호. <a href="tel:027833114">02-783-3114</a> <a href="mailto:news@dailypress.co.kr">news@dailypress.co.kr</a> <a href="/#privacy">개인정보처리방침</a> <a href="/#terms">이용약관</a> <a href="/#refund">환불 안내</a> <a href="/homes/">GIP-슈퍼 앱</a></p><p><a href="/doneclass/">부서별 AI 영상 강의 168강, 마침표 DONE CLASS</a></p></div></footer>'
BOT='<script src="/city/bot.js?v=1" defer></script><script src="https://baroapp.kr/shared/gip-stat.js?v=1" defer></script><script src="https://baroapp.kr/shared/gip-bug.js?v=6" data-gip-bug="lite" data-gip-set="guard frame" defer></script>'
def ic(g): return f'<i aria-hidden="true"{" class=s" if len(g)>1 else ""}>{E(g)}</i>'
def li(a,q=''): return f'<li data-n="{E(a["n"]+" "+a["h"]+" "+a["c"])}"><a class="{K_(a)}" href="/city/{a["s"]}/{a["id"]}/{q}">{ic(a["g"])}<span><b>{E(a["n"])}</b>{E(a["h"])}</span></a></li>'
# 앱 200
DOCX=open(R+'forms/write/docx.js').read()
put('docx.js',DOCX);put('app.js',open(H+'/app.js').read());put('style.css',open(H+'/style.css').read())
put('c.js','var CITIES='+json.dumps({c['i']:[c['p'],c['n'],c['to']] for c in C},ensure_ascii=False,separators=(',',':'))+';')
LIB=open(H+'/lib.js').read();U=[]
for s in 'rgn':
    ids=[a['id'] for a in DB[s]]
    for n,i in enumerate(ids):
        a=A[i];u=f'/city/{s}/{i}/';U.append(u);S=K_(a);k,pt=('#00613a','rx="96"') if S!='g' else ('#0a4a9e','rx="256"')
        z=a['g'];fs={1:260,2:180}.get(len(z),120)
        put(f'{s}/{i}/icon.svg',f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><rect width="512" height="512" fill="{k}"/><rect x="36" y="36" width="440" height="440" {pt.replace("256","220")} fill="none" stroke="#fff" stroke-width="14"/><text x="256" y="{256+fs*.36:.0f}" text-anchor="middle" font-family="Noto Sans CJK KR,sans-serif" font-weight="700" font-size="{fs}" fill="#fff">{E(z)}</text></svg>')
        put(f'{s}/{i}/app.webmanifest',json.dumps(dict(name=a['n'],short_name=a['n'][:12],start_url=u,scope=u,display='standalone',background_color='#ffffff',theme_color=k,lang='ko',icons=[dict(src=f'icon-{y}.png',sizes=f'{y}x{y}',type='image/png',purpose=q) for y in(192,512) for q in('any','maskable')]),ensure_ascii=False))
        ld=json.dumps({"@context":"https://schema.org","@type":"WebApplication","name":a['n'],"url":SITE+u,"description":a['h'],"inLanguage":"ko","applicationCategory":"UtilitiesApplication" if S!='g' else "BusinessApplication","operatingSystem":"Web","offers":{"@type":"Offer","price":"0","priceCurrency":"KRW"}},ensure_ascii=False)
        same=[A[x] for x in (ids[n//10*10:n//10*10+10] if s!='n' else ids) if x!=i][:6]
        ct=''.join(f'<li><span>{E(q[0])}</span><a href="{E(q[2])}"{" target=_blank rel=noopener" if q[2].startswith("http") else ""}>{E(q[1])}</a></li>' for q in a['ct']) or ('<li><span>정부 민원 안내</span><a href="tel:110">110</a></li>' if S!='g' else '<li><span>법령 확인</span><a href="https://www.law.go.kr/" target="_blank" rel="noopener">law.go.kr</a></li>')
        no=''.join(f'<li>{E(q)}</li>' for q in a['no']+(['처음 값은 예시입니다. 내 내용으로 바꾸면 결과가 바로 바뀝니다.'] if S!='g' else ['처음 값은 예시입니다. 기관의 규정과 시스템 값이 먼저입니다.','이름이나 주민번호 대신 관리 번호를 쓰세요.']))
        put(f'{s}/{i}/index.html',head(f'{a["n"]} | 우리 동네 앱',a['h'],u,S,'icon.svg',f'<link rel="manifest" href="app.webmanifest"><link rel="apple-touch-icon" href="icon-192.png"><script type="application/ld+json">{ld}</script>')+f'''<body data-id="{i}" class="{'gov' if S=='g' else ''}">{NAV}
<main><div class="w"><div class="sign"><h1>{E(a['h'])}</h1><p>{E(a['n'])}. {'주민' if S!='g' else E(a['c'])+' 부서'}용 무료 앱입니다.</p></div>
<div class="mp"><div><form id="fm" autocomplete="off"></form><div class="bs np"><button type="button" class="ln" id="cl">비우고 쓰기</button><button type="button" class="ln" id="rs">예시로 되돌리기</button></div></div><div><div id="res" aria-live="polite"><p id="oh"></p><p id="os"></p><dl id="or"></dl></div><div class="bs np"><button type="button" class="ln" id="bg" aria-pressed="false">큰 글씨</button><button type="button" class="ln" id="rd" hidden>소리로 듣기</button><button type="button" class="ln" id="in" hidden>앱으로 설치</button></div><div id="tw"><h2>날짜</h2><ul id="tl"></ul><div class="bs"><button type="button" class="ln" id="ic">달력에 넣기</button></div></div></div></div></div>
<section class="tint" style="margin-top:40px"><div class="w tw2"><div><h2>저장하거나 보낼 글</h2><pre id="doc" tabindex="0"></pre><div class="bs np"><button type="button" class="bt" id="cp">복사</button><button type="button" class="ln" id="wd">워드로 받기</button><button type="button" class="ln" id="pr">인쇄·PDF</button><button type="button" class="ln" id="sh" hidden>보내기</button></div><p id="msg" role="status"></p></div><div class="np"><h2>우리 동네</h2><p><strong id="cn"></strong> 이름이 글에 들어갑니다.</p><label for="cs">시·군·구 고르기</label><select id="cs"><option value="">고르지 않음</option></select><p style="margin-top:12px"><a id="ch" href="/city/"></a></p><h2 style="margin-top:28px">물어볼 곳</h2><ul class="ct">{ct}</ul></div></div></section>
<section class="np"><div class="w tw2"><div><h2>기록장</h2><form id="rf"><div><label for="r1">오늘 있었던 일</label><input id="r1" maxlength="160"></div><button class="bt" type="submit">적기</button></form><ul id="rl"></ul><p id="rn">전화한 날, 접수번호, 담당자를 적어 두세요.</p></div><div><h2>알아 두세요</h2><ul>{no}</ul></div></div></section>
<section class="tint np"><div class="w"><h2>{E(a['c'])} 앱 더 보기</h2><ul class="chips">{''.join(f'<li><a href="/city/{s}/{x["id"]}/">{E(x["n"])}</a></li>' for x in same)}<li><a href="/city/{s}/">{dict(r='주민 앱 100개 모두',g='부서 앱 100개 모두',n='새 앱 모두')[s]}</a></li></ul></div></section></main>{FOOT}
<script src="/city/c.js{V}"></script><script src="/city/docx.js{V}"></script><script src="a.js{V}"></script><script src="/city/app.js{V}"></script>{BOT}</body></html>''')
        put(f'{s}/{i}/a.js',LIB+SRC[i])
SB="<script>(function(){var q=document.getElementById('q');q.oninput=function(){var v=q.value.replace(/\\s/g,'').toLowerCase(),n=0;document.querySelectorAll('.ap li').forEach(function(l){l.hidden=v&&l.dataset.n.replace(/\\s/g,'').toLowerCase().indexOf(v)<0;n+=!l.hidden});document.querySelectorAll('.gr').forEach(function(g){g.hidden=!g.querySelector('.ap li:not([hidden])')});document.getElementById('qn').textContent=v?n+'개를 찾았습니다.':''}})()</script>"
def grp(s,q=''): return ''.join(f'<div class="gr"><h3 class="hd">{E(c)}</h3><ul class="ap">{"".join(li(A[a["id"]],q) for a in DB[s][k*10:k*10+10])}</ul></div>' for k,c in enumerate(CAT[s]))
for s,t,d in(('r','주민이 자주 겪는 일 100가지','주차, 쓰레기, 병원, 돌봄처럼 자주 막히는 일을 계산하고 글로 만들어 드립니다.'),('g','행정 부서 일 100가지','민원실부터 농정까지 열 개 부서가 날마다 하는 계산과 문서를 줄여 드립니다.')):
    u=f'/city/{s}/';U.append(u)
    put(f'{s}/index.html',head(t+' | 우리 동네 앱',d,u,s)+f'<body class="{"gov" if s=="g" else ""}">{NAV}<main><div class="w"><div class="sign"><h1>{t}</h1><p>{d}</p></div><section><label for="q">앱 찾기</label><input id="q" type="search" placeholder="예: 주차, 답변, 계약"><p id="qn" role="status"></p>{grp(s)}</section></div></main>{FOOT}{SB}{BOT}</body></html>')
exec(open(H+'/new3.py').read())
exec(open(H+'/local.py').read())
exec(open(H+'/kit.py').read())
exec(open(H+'/bot.py').read())
sm=R+'sitemap.xml';t=open(sm).read();new=[u for u in U if f'<loc>{SITE}{u}</loc>' not in t];open(sm,'w').write(t.replace('</urlset>',''.join(f'<url><loc>{SITE}{u}</loc></url>' for u in new)+'</urlset>'))
put('sw.js',"var C='gip-city-1';self.addEventListener('install',function(){self.skipWaiting()});self.addEventListener('activate',function(e){e.waitUntil(caches.keys().then(function(k){return Promise.all(k.filter(function(x){return x.indexOf('gip-city-')==0&&x!=C}).map(function(x){return caches.delete(x)}))}).then(function(){return clients.claim()}))});self.addEventListener('fetch',function(e){var u=new URL(e.request.url);if(e.request.method!='GET'||u.origin!=location.origin||u.pathname.indexOf('/city/')!=0)return;e.respondWith(fetch(e.request).then(function(r){if(r.ok){var c=r.clone();caches.open(C).then(function(x){x.put(e.request,c)})}return r}).catch(function(){return caches.match(e.request,{ignoreSearch:true})}))});")
print('앱',len(A),'자치단체',len(C),'주소',len(U),'새 주소',len(new))
