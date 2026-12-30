import json,os,html,re
E=html.escape;B=os.path.dirname(os.path.abspath(__file__));G=B+'/../../'
def mf(p,n,c):
    json.dump(dict(name=n,short_name=n[:24],id=p,start_url=p,scope=p,display='standalone',background_color='#ffffff',theme_color=c,lang='ko',icons=[dict(src=f'/homes/icon-{z}.png?v=2',sizes=f'{z}x{z}',type='image/png',purpose='any') for z in(192,512)]),open(G+p[1:]+'app.webmanifest','w',encoding='utf8'),ensure_ascii=False,separators=(',',':'))
R=json.load(open(B+'/rows.json'));rows=[r for r in R if r['h']==11]
T=[l.rstrip('\n').split('|') for l in open(B+'/themes11.txt')];C=[l.rstrip('\n').split('|') for l in open(B+'/c11.txt')]
K={'S':'순서 안내','K':'점검표','C':'계산기','B':'비교표','F':'찾기','D':'날짜 알림','R':'기록장','W':'글 만들기','Q':'질문지'}
TIP={'S':'하나씩 끝낼 때마다 누르세요.','K':'해당하는 것을 누르세요.','C':'숫자를 바꾸면 바로 계산합니다.','B':'세 가지를 나란히 놓고 점수를 매깁니다.','F':'낱말을 넣으면 그것만 보입니다.','D':'날짜를 고르면 다음 날이 나오고 휴대폰 달력에 넣을 수 있습니다.','R':'적은 것은 이 기기에만 쌓입니다.','W':'칸을 채우면 글이 완성됩니다.','Q':'하나씩 답을 적어 보세요.'}
TL={'집 쓰레기 버리기':[['폐가전 무상수거','1599-0903'],['정부민원 안내','110']],'식재료 보관':[['부정·불량식품 신고','1399'],['소비자상담','1372']],'도시락·집밥':[['부정·불량식품 신고','1399'],['소비자상담','1372']],'혼자 살기':[['불·응급','119'],['범죄 신고','112']],'청소':[['소비자상담','1372'],['불·응급','119']]}
NOTE={35:'영하 18도 이하로 얼렸을 때 맛과 품질이 유지되는 기간입니다. 미국 정부 식품안전 안내(foodsafety.gov)를 옮겼고, 제품에 적힌 날짜가 있으면 그것을 먼저 따르세요.',31:'냉장고 안에서 녹이고 다시 얼리지 않는 것은 식품의약품안전처 안내에 따랐습니다.',73:'동네마다 다를 수 있습니다. 시·군·구 안내를 마지막 기준으로 삼으세요.',74:'동네마다 다를 수 있습니다. 시·군·구 안내를 마지막 기준으로 삼으세요.',75:'동네마다 다를 수 있습니다. 주민센터에 먼저 물어보세요.',77:'동네마다 다를 수 있습니다. 주민센터에 먼저 물어보세요.',22:'지역과 날씨에 따라 조금씩 다릅니다.'}
os.makedirs(G+'salim',exist_ok=True)
css=open(G+'teum/style.css').read().replace('#ff5a24','#2fc48d').replace('#1c0f08','#06251a').replace('#33231a','#123d2d').replace('#17100c','#071812').replace('#2a1e17','#10291f').replace('#f4efeb','#ecf6f1')
open(G+'salim/style.css','w').write(css+'\n.fl{list-style:none;margin:12px 0 0;padding:0}.fl li{display:grid;grid-template-columns:minmax(110px,220px) 1fr;gap:4px 18px;padding:13px 0;border-bottom:1px solid var(--l)}.fl b{font-weight:900}@media(max-width:560px){.fl li{grid-template-columns:1fr}}')
a=open(G+'teum/app.js').read()
a=a.replace("K='teum'+D.no","K='salim'+D.no").replace("gipax.kr/teum/","gipax.kr/salim/").replace("PRODID:-//GIP//teum","PRODID:-//GIP//salim").replace("'teum'+location","'salim'+location").replace('/teum/list.json','/salim/list.json').replace('href="/teum/${x[0]}/"','href="/salim/${x[0]}/"')
F='''if(D.k=='F'){draw=()=>m.innerHTML=`<label class="f">무엇을 찾나요<input data-k="s" value="${e(S.s)}" placeholder="${e(D.i[0][0])}"></label><ul class="fl" id="o"></ul>`+bar();const hit=()=>{const q=(S.s||'').replace(/\\s/g,''),r=D.i.filter(x=>!q||x.join('').replace(/\\s/g,'').includes(q));return r};live=()=>{const r=hit();$('o').innerHTML=(r.length?'':'<li><b>없습니다</b><span>더 짧은 낱말로 찾아 보세요. 아래는 전체입니다.</span></li>')+(r.length?r:D.i).map(x=>`<li><b>${e(x[0])}</b><span>${e(x[1])}</span></li>`).join('')};text=()=>D.t+'\\n'+(hit().length?hit():D.i).map(x=>x.join(': ')).join('\\n')}
'''
n="if(D.k=='B'){const N";assert a.count(n)==1;a=a.replace(n,F+n)
a=a.replace("D:'아래 날짜를 기준으로","F:'아래 표에 내 경우가 없으면 비슷한 것을 찾아 쉽게 알려 줘.',D:'아래 날짜를 기준으로").replace(":D.i.map(x=>'- '+x).join('\\n');",":D.i.map(x=>'- '+(Array.isArray(x)?x.join(': '):x)).join('\\n');")
a=a.replace("법·금액·기한은","금액·안전·기준은")
a=re.sub(r'쉬는 날이면 하루가 늘기도[^<]*','보기로 정한 날입니다. 사정에 맞게 앞당기거나 늦추세요.',a)
assert 'teum' not in a,re.findall('.{30}teum.{20}',a)
open(G+'salim/app.js','w').write(a)
H='''<!DOCTYPE html><html lang="ko"><head><meta charset="utf-8"><meta http-equiv="Content-Security-Policy" content="default-src 'self'; script-src 'self' https://baroapp.kr https://www.googletagmanager.com; style-src 'self' 'unsafe-inline' https://fonts.googleapis.com; font-src 'self' https://fonts.gstatic.com; img-src 'self' data: blob: https://*.google-analytics.com https://*.googletagmanager.com; connect-src 'self' https://baroapp.kr https://*.google-analytics.com https://*.analytics.google.com https://*.googletagmanager.com; frame-src 'none'; object-src 'none'; base-uri 'self'; form-action 'self'"><meta name="viewport" content="width=device-width,initial-scale=1"><title>%s</title><meta name="description" content="%s"><link rel="canonical" href="https://www.gipax.kr/salim/%s"><meta property="og:title" content="%s"><meta property="og:description" content="%s"><meta property="og:image" content="https://www.gipax.kr/homes/og.png?v=4"><meta name="theme-color" content="#2fc48d"><link rel="icon" href="/homes/icon-192.png?v=2"><link rel="apple-touch-icon" href="/homes/icon-192.png?v=2"><link rel="manifest" href="app.webmanifest"><link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Black+Han+Sans&family=Noto+Sans+KR:wght@400;500;700;900&display=swap"><link rel="stylesheet" href="/salim/style.css?v=1"></head><body>'''
FT='''<footer><div class="w"><p>집안일을 돕는 일반 안내입니다. 제품 설명서와 우리 동네 안내가 다르면 그쪽을 따르세요. 위급하면 119나 112에 먼저 전화하세요.</p><p>판매·운영 지팍스(GIPAX), 대표 조광진 · 대표전화 <a href="tel:027833114">02-783-3114</a></p><p><a href="/homes/">GIP-슈퍼 앱</a> <a href="/homes/11/">집안일·식비 관</a> <a href="/teum/">AI로 배우는 생활 안내</a></p><p><a href="https://www.gipax.kr/#privacy">개인정보처리방침</a> <a href="https://www.gipax.kr/#terms">이용약관</a></p></div></footer>'''
NAV='<nav><div class="w"><a href="/salim/"><b>집안일·식비 100</b></a><a href="/homes/">GIP-슈퍼 앱</a></div></nav>'
def nx(i,small):
    r=R[i];u=r.get('u')
    return f'<a class="nx" href="{E(u)}"><small>{small}</small><b>{E(r["n"])}</b><span>{E(r["t"])}</span></a>' if u else ''
base=next(i for i,r in enumerate(R) if r['h']==11)
lst=[]
for j,(r,c) in enumerate(zip(rows,C)):
    no=j+1;assert int(c[0])==no;k=c[1];ti=j//10;th=T[ti];assert th[0]==r['t'],(th[0],r['t'])
    d=dict(k=k,t=r['n'],no=no,th=th[0],safe=0,med=0,fr=0,sn=0)
    if k=='C': d['f']=[[a.split('=')[0],a.split('=')[1]] for a in c[2].split(';')];d.update(e=c[3],u=c[4] if c[4] in('원','개') else ' '+c[4],r=c[5]);assert f'"{c[3]}":' in a or f'"{c[3]}"' in open(G+'teum/app.js').read(),c
    elif k=='D': d['b']=c[2];d['d']=[a.split('=') for a in c[3].split(';')]
    elif k=='F': d['i']=[a.split('=',1) for a in c[2].split(';')];assert all(len(x)==2 for x in d['i']),c
    else: d['i']=c[2].split(';')
    lst.append([no,r['n'],th[0],K[k]])
    pv=''.join(f'<li>{E(x if isinstance(x,str) else ": ".join(x))}</li>' for x in (d.get('i') or d.get('f') or d.get('d')))
    ds=f'{r["n"]}. {K[k]}{'로' if (ord(K[k][-1])-0xac00)%28 in(0,8) else '으로'} 바로 씁니다. 무료이고 가입하지 않습니다.'
    same=[ti*10+(j%10+s)%10 for s in(1,2)]
    nxs=''.join(nx(base+x,'같은 주제') for x in same)
    o=R[r['o']] if r.get('o') is not None else None
    nxs+=nx(r['o'],'다른 관') if o and o.get('u') else nx(base+(j+10)%100,'같은 관')
    nxs+=f'<a class="nx" href="{E(r["a"][1])}"><small>함께 쓰는 대표 홈</small><b>{E(r["a"][0])}</b><span>더 깊이 풀기</span></a>'
    tl=TL.get(th[0],[['소비자상담','1372'],['정부민원 안내','110']])
    p=H%(E(r['n'])+' | 집안일·식비 100',E(ds),f'{no}/',E(r['n']),E(ds))+NAV+f'''<main><section class="hd" style="background:#0a7d5a"><div class="w"><p>{E(th[0])} · {K[k]}</p><h1>{E(r["n"])}</h1><p>{E(th[1])}</p></div></section>
<section class="w tool"><h2>{K[k]}</h2><p>{TIP[k]}</p><div id="m"><ul class="ls">{pv}</ul></div><p id="say" role="status"></p>{f'<p class="sm">{E(NOTE[no])} (2026년 12월 24일 확인)</p>' if no in NOTE else ''}<p class="sm">적은 내용은 이 기기에만 남습니다. 가입하지 않고 무료로 씁니다.</p></section>
<section class="ai"><div class="w"><h2>AI와 함께 풀기</h2><div class="fu"><div><small>지금 불편한 점</small><p>{E(th[2])}</p></div><div><small>AI가 하는 일</small><p>{E(th[3])}</p></div><div><small>사람이 지킬 일</small><p>{E(th[4])}</p></div></div><h3><label for="ap">1. 질문 창</label></h3><textarea id="ap" rows="9"></textarea><div class="row"><button id="ac">질문 복사</button><button class="q" id="am">내가 적은 내용도 넣기</button></div>
<h3>2. AI 열기</h3><div class="row op"><a data-ai="g" href="https://chatgpt.com/" target="_blank" rel="noopener">챗GPT 열기</a><a data-ai="m" href="https://gemini.google.com/app" target="_blank" rel="noopener">제미나이 열기</a><a data-ai="c" href="https://claude.ai/new" target="_blank" rel="noopener">클로드 열기</a></div><p class="sm">누르면 질문이 복사되면서 AI가 새 창으로 열립니다. 대화 칸이 비어 있으면 붙여 넣으세요.</p>
<h3><label for="an">3. AI 답 붙여 넣기 창</label></h3><textarea id="an" rows="5" placeholder="AI가 준 답을 복사해 와서 여기에 붙여 넣으세요."></textarea><div class="row"><button id="av">붙여 넣기</button><button class="q" id="ad">답 복사</button><button class="q" id="as">파일로 저장</button><button class="q" id="ax">답 지우기</button></div><p class="sm">AI 답은 틀릴 수 있습니다. 비밀번호와 계좌번호, 남의 이름은 넣지 마세요.</p></div></section>
<section class="w two"><div><h2>물어볼 곳</h2><div class="tl">{''.join(f'<a href="tel:{b.replace("-","")}">{a_}<b>{b}</b></a>' for a_,b in tl)}</div></div><div><h2>챙길 것</h2><ul class="dc">{''.join(f'<li>{E(x)}</li>' for x in th[5].split(','))}</ul></div></section>
<section class="or"><div class="w"><h2>이어서 볼 홈</h2><div class="nxs">{nxs}</div><p><button id="shr">가족이나 친구에게 보내기</button> <button id="ins" hidden>휴대폰에 앱으로 설치</button> <a href="/homes/11/">이 관의 홈 100곳 모두 보기</a></p></div></section></main>{FT}<script id="d" type="application/json">{json.dumps(d,ensure_ascii=False).replace('</','<\\/')}</script><script src="/salim/app.js?v=3"></script><script src="https://baroapp.kr/shared/gip-bug.js?v=6" data-gip-bug="lite" data-gip-set="embed nopop" defer></script></body></html>'''
    os.makedirs(f'{G}salim/{no}',exist_ok=True);open(f'{G}salim/{no}/index.html','w').write(p);mf(f'/salim/{no}/',r['n'],'#2fc48d')
json.dump(lst,open(G+'salim/list.json','w'),ensure_ascii=False,separators=(',',':'))
ds='빨래, 장보기, 보관, 청소, 혼자 살기까지 집안일에 바로 쓰는 무료 도구 100가지입니다.'
p=H%('집안일·식비 100 | GIP-슈퍼 앱',ds,'','집안일·식비 100',ds)+NAV+'<main><section class="hero"><div class="w"><h1>집안일·식비 100</h1><p>빨래부터 혼자 살기까지, 막히는 일마다 바로 쓰는 도구를 모았습니다.</p><form id="f"><input id="q" type="search" placeholder="예: 곰팡이, 해동, 견적" aria-label="집안일 찾기"></form><div class="gl" id="r"></div></div></section>'+''.join(f'<section class="w sec"><h2>{E(t[0])}</h2><p>{E(t[1])}</p><div class="gl">'+''.join(f'<a href="/salim/{x[0]}/"><b>{E(x[1])}</b><span>{x[3]}</span></a>' for x in lst[i*10:i*10+10])+'</div></section>' for i,t in enumerate(T))+f'</main>{FT}<p id="say" role="status" hidden></p><script src="/salim/app.js?v=3"></script><script src="https://baroapp.kr/shared/gip-bug.js?v=6" data-gip-bug="lite" data-gip-set="embed nopop" defer></script></body></html>'
open(G+'salim/index.html','w').write(p);mf('/salim/','집안일·식비 100','#2fc48d');print('salim',len(lst))
