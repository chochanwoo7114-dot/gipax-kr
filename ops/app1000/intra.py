#!/usr/bin/env python3
"""기관 내부망 설치 파일 만들기 (2027-01-02 대표 승인: 기관 묶음과 소속까지 묶음에 들어간다).
쓰는 법: python3 ops/app1000/intra.py 설정.json 내보낼폴더
설정.json: {"name":"○○시청","fields":["e","c","d"],"units":["총무과","1동"],"until":"2028-01-31","no":"계약 번호"}
병원용 세트: {"name":"○○병원","hospital":[1,8,15],"fit":{"h8-1":"바꾼 내용 줄"},"mark":"/바깥/마크.png"} 를 넣으면 고른 세트만 든 파일이 나온다(hospital 에 "all" 이면 20가지). fit 과 mark 는 없어도 된다.
fields 를 빼면 1,000개 모두. f(위기)와 g(복지)는 언제나 들어간다. 바깥 인터넷을 전혀 부르지 않고, 서버 프로그램도 필요 없다.
기관 이름과 명단, 만든 파일은 이 저장소에 두지 않는다."""
import os,sys,json,zipfile,re,io
O=os.path.dirname(os.path.abspath(__file__));R=os.path.dirname(os.path.dirname(O));cf,out=sys.argv[1:3];c=json.load(open(cf,encoding='utf8'));out=os.path.abspath(out)
if out.startswith(R):sys.exit('저장소 안에는 만들지 않습니다.')
s=open(O+'/build.py',encoding='utf8').read();i=s.index("def still(x):");j=s.index("js=rd(O+'/core.js')");k=s.index("app=lambda x:")
exec(compile(s[:i].replace("os.path.abspath(__file__)","'"+O+"/x'"),'b','exec'))
F=[g for g in 'abcdefghij' if g in set(c.get('fields') or 'abcdefghij')|{'f','g'}];NM=E(c['name']);un=[re.sub(r'[,;|]',' ',u).strip() for u in c.get('units',[]) if u.strip()];GD={g[0]:g for g in G}
X=[dict(x) for x in A if x['g'] in F]
if c.get('hospital'):
    HC=dict(N='#a3261b',P='#0a6672',I='#3f5d10');HS={q[0]:q for q in (l[1:].split('|') for l in rd(R+'/ops/hospital/sets.txt').splitlines() if l[:1]=='@')};F=[str(q) for q in (range(1,21) if c['hospital']=='all' else c['hospital'])]
    X=[dict(x,p=c.get('fit',{}).get(x['id'],x['p'])) for x in json.loads(rd(R+'/ops/hospital/apps.json')) if x['g'] in F];GD={g:(g,HS[g][2],'병원용 '+g+'번',HC[HS[g][1]]) for g in F}
for x in X:
    if x['k']=='O' and un:q=x['p'].split(';');q[1]=','.join(un[:50]);x['p']=';'.join(q)
SRC='국회일보사, 사업자등록번호 868-15-02223, 02-783-3114'
def page(t,body,up,js='',col='#115a9c',safe=''):return f'''<!DOCTYPE html><html lang="ko"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><meta name="robots" content="noindex"><title>{t} | {NM}</title><link rel="icon" href="{up}mark.svg" type="image/svg+xml"><link rel="stylesheet" href="{up}s.css"></head><body style="--k:{col}"{safe}><header><div class="w"><a class="lg" href="{up}index.html"><img src="{up}mark.svg" alt="" width="38" height="38">{NM} 업무 앱</a></div></header>{body}<footer><div class="w"><p>{NM} 안에서만 쓰는 판입니다. 쓰는 기간 {E(c.get("until",""))}까지, 계약 {E(c.get("no",""))}.</p><p>만든 곳 {SRC}. 공식 결재와 공문은 정해진 시스템에서 하세요.</p></div></footer>{js}</body></html>'''
li=lambda x,up:f'<li><a href="{up}{x["id"]}/index.html"><b>{E(x["n"])}</b><span>{E(x["w"])}</span></a></li>'
Z={'a.js':rd(O+'/core.js')+rd(O+'/a.js'),'s.css':rd(O+'/s.css'),'mark.svg':rd('app1000/mark.svg')}
if c.get('mark'):
    import base64;mk=c['mark'];Z['mark.svg']=rd(mk) if mk.endswith('.svg') else '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 100 100"><image width="100" height="100" href="data:image/'+('jpeg' if mk[-3:]!='png' else 'png')+';base64,'+base64.b64encode(open(mk,'rb').read()).decode()+'"/></svg>'
for x in X:
    g=GD[x['g']];sos='<div class="sos"><div class="w"><b>지금 위험하면 먼저 전화하세요.</b><a href="tel:119">119</a><a href="tel:112">112</a></div></div>' if x['g']=='f' else '';S=[y for y in X if y['g']==x['g'] and y is not x];n=X.index(x)+1
    Z[x['id']+'/index.html']=page(E(x['n']),f'''{sos}<main><div class="w n"><div class="hd"><small>{g[2]}, {KD[x["k"]]}</small><h1>{E(x["n"])}</h1><p>{E(x["w"])}.</p></div><p class="ex" style="margin-top:20px">{HOW[x["k"]]}</p><div id="t"></div><p class="ex" style="margin-top:26px">적은 내용은 이 컴퓨터에만 남습니다. 다른 컴퓨터와 나누려면 장부 파일이나 회신 글을 보내세요.</p></div><section class="sec"><div class="w n"><h2>함께 쓰면 좋은 앱</h2><ul class="mo">{"".join(li(S[(n-1+q)%len(S)],"../") for q in range(min(4,len(S))))}</ul></div></section></main>''','../',f'<script>window.AP={J({z:x[z] for z in("id","n","k","p")})}</script><script src="../a.js"></script>',g[3],' data-safe' if x['g']=='f' else '')
FJ='<script>(function(){var q=document.getElementById("q"),L=[].slice.call(document.querySelectorAll(".mo li")),S=[].slice.call(document.querySelectorAll("section[data-g]")),m=document.getElementById("m");q.oninput=function(){var w=q.value.trim().toLowerCase().split(/\\s+/).filter(Boolean),n=0;L.forEach(function(l){var o=w.every(function(x){return l.textContent.toLowerCase().indexOf(x)>=0});l.hidden=!o;if(o)n++});S.forEach(function(s){s.hidden=!s.querySelector("li:not([hidden])")});m.textContent=w.length?(n?n+"개를 찾았습니다.":"없습니다. 더 짧은 낱말로 찾아보세요."):""}})()</script>'
Z['index.html']=page('업무 앱',f'<main><div class="w"><div class="hd"><h1>{NM} 업무 앱 {len(X):,}개</h1><p>인터넷이 끊겨도 기관 안에서 그대로 씁니다.</p></div><div class="fd"><label for="q">앱 찾기</label><input id="q" type="search" placeholder="예: 지시, 명단, 기한" autocomplete="off"><p class="say" id="m" role="status"></p></div></div>'+''.join(f'<section class="sec" data-g style="--k:{GD[g][3]}"><div class="w"><h2>{GD[g][1]}</h2><ul class="mo">{"".join(li(x,"") for x in X if x["g"]==g)}</ul></div></section>' for g in F)+'</main>','',FJ)
Z['설치 안내.txt']='\r\n'.join(f'''{c["name"]} 업무 앱 설치 안내

1. 이 압축 파일을 풀면 폴더 하나가 나옵니다. 안의 파일은 모두 글과 그림이고 실행 파일이 없습니다.
2. 먼저 써 보기: 폴더의 index.html 을 두 번 눌러 엽니다. 설치하지 않아도 됩니다. 이때 명령판 주소는 그 컴퓨터에서만 열립니다.
3. 모두 함께 쓰기: 폴더를 기관 내부 웹 서버(아파치, 엔진엑스, IIS)의 공개 폴더에 넣습니다. 데이터베이스, 자바, PHP는 필요 없습니다.
   예: 내부 주소/apps/index.html
4. 바탕 화면이나 내부 포털에 그 주소를 걸어 둡니다.
5. 명령판에서 만든 주소는 기관 메신저로 보냅니다. 받는 분이 같은 내부망에 있어야 열립니다.

전산 담당자께
- 바깥 인터넷 주소를 부르지 않습니다. 이 폴더 안의 파일만 읽습니다.
- 적은 내용은 쓰는 컴퓨터의 브라우저에만 남습니다. 서버에는 쌓이지 않습니다. 브라우저 기록을 지우면 함께 지워지므로 중요한 장부는 파일로 저장하세요.
- 여러 사람이 쓰는 공용 컴퓨터에서는 쓴 뒤 '모두 지우기'를 누르세요.
- 명령판 주소 안에는 명령 글이 들어갑니다. 비밀 문서, 이름, 전화번호는 적지 않도록 알려 주세요.
- 새 판을 받으면 폴더째 바꿔 넣습니다. 주소가 같으면 적어 둔 내용은 그대로 남습니다.
- 보안성 검토가 필요하면 이 폴더를 그대로 검토하시면 됩니다.

물을 곳: 국회일보사 02-783-3114, news@dailypress.co.kr'''.split('\n'))
for p,t in Z.items():
    b=re.findall(r'(?:src|href|url)\s*[=(]\s*["\']?(https?:[^"\') ]+)',t)
    if b:sys.exit(f'바깥 주소가 남아 있습니다: {p} {b[:2]}')
os.makedirs(out,exist_ok=True);f=f'{out}/{re.sub(r"[^0-9A-Za-z가-힣]","",c["name"])} 업무 앱.zip'
with zipfile.ZipFile(f,'w',zipfile.ZIP_DEFLATED) as z:
    for p,t in Z.items():z.writestr('apps/'+p,t)
print('앱',len(X),'파일',len(Z),round(os.path.getsize(f)/1e6,2),'MB',f)
