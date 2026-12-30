import json,os,html,re
E=html.escape;B=os.path.dirname(os.path.abspath(__file__));G=B+'/../../'
def mf(p,n,c):
    json.dump(dict(name=n,short_name=n[:24],id=p,start_url=p,scope=p,display='standalone',background_color='#ffffff',theme_color=c,lang='ko',icons=[dict(src=f'/homes/icon-{z}.png?v=2',sizes=f'{z}x{z}',type='image/png',purpose='any') for z in(192,512)]),open(G+p[1:]+'app.webmanifest','w',encoding='utf8'),ensure_ascii=False,separators=(',',':'))
R=json.load(open(B+'/rows.json'));rows=[r for r in R if r['h']==12]
T=[l.rstrip('\n').split('|') for l in open(B+'/themes12.txt')];C=[l.rstrip('\n').split('|') for l in open(B+'/c12.txt')]
K={'S':'순서 안내','K':'점검표','C':'계산기','B':'비교표','F':'찾기','D':'날짜 알림','R':'기록장','W':'글 만들기','Q':'질문지'}
TIP={'S':'하나씩 끝낼 때마다 누르세요.','K':'해당하는 것을 누르세요.','C':'숫자를 바꾸면 바로 계산합니다.','B':'세 가지를 나란히 놓고 점수를 매깁니다.','F':'낱말을 넣으면 그것만 보입니다.','D':'날짜를 고르면 다음 날이 나오고 휴대폰 달력에 넣을 수 있습니다.','R':'적은 것은 이 기기에만 쌓입니다.','W':'칸을 채우면 글이 완성됩니다.','Q':'하나씩 답을 적어 보세요.'}
TL={'전기·가스·수도 요금':[['한국전력','123'],['가스안전공사','1544-4500']],'난방·단열':[['가스안전공사','1544-4500'],['불·응급','119']],'벌레·습기':[['소비자상담','1372'],['질병관리청','1339']],'이웃·층간 소음':[['층간소음 이웃사이센터','1661-2642'],['위협을 느낄 때','112']],'아파트 생활':[['정부민원 안내','110'],['소비자상담','1372']],'집 인터넷·TV':[['통신분쟁 상담','142-246'],['소비자상담','1372']],'고장·수리':[['전기안전공사','1588-7500'],['가스안전공사','1544-4500'],['소비자상담','1372']]}
NOTE={1:'1kWh 요금은 고지서를 보고 바꾸세요. 214.6원은 주택용 저압 2단계 값입니다. 기본요금과 세금은 빠져 있습니다.',2:'빼기 숫자면 아직 여유가 있다는 뜻입니다. 주택용 전기는 200과 400kWh, 7~8월에는 300과 450kWh에서 단계가 바뀝니다. 검침일은 고지서에 있습니다.',3:'켜 둔 동안 소비 전력이 늘 같지는 않습니다. 214.6원은 주택용 저압 2단계 값입니다.',17:'서울시는 50도가 넘는 뜨거운 물과 토치를 쓰지 말라고 안내합니다. 가스 냄새가 나면 바로 멈추고 밖에서 신고하세요.',22:'제품 설명에 적힌 적용 면적과 견주세요. 이미 물기가 많은 집은 여유를 더 잡습니다.',23:'생김새만으로 정확히 알 수는 없습니다. 사진을 찍어 보건소나 방역 업체에 물어보세요.',32:'나온 숫자는 올려서 사세요. 가장자리를 자르면 더 필요합니다.',35:'공사 소리, 동물 소리, 말소리, 담배 냄새는 이 센터의 층간소음 상담 범위에 들지 않는다고 안내합니다.',39:'공사 소리는 층간소음 이웃사이센터 상담 범위에 들지 않습니다. 관리사무소와 시·군·구에 물어보세요.',43:'공동주택관리법 시행령 제31조에 따라 세입자가 대신 낸 돈은 집주인이 돌려줍니다. 관리사무소에서 납부 확인서를 받으세요. 계약서 특약이나 등록 임대주택은 다를 수 있습니다.',44:'고지서에서 부과 면적을 확인하세요. 이웃 단지 값은 공동주택관리정보시스템(K-apt)에서 볼 수 있습니다. 빼기 숫자면 우리 집이 덜 냅니다.',51:'문과 창을 빼지 않은 어림입니다. 무늬를 맞추면 더 들고, 나온 숫자는 올려서 사세요.',52:'1L로 칠하는 넓이는 제품 통에 적혀 있습니다.',56:'집에서 흔히 쓰는 어림 기준입니다. 켜 보고 눈이 편한지로 정하세요.',61:'제품에 적힌 냉방 면적과 견주세요.',62:'해마다 달라집니다. 행사가 잦은 때를 정리한 것이니 값은 직접 견주세요.',64:'널리 쓰는 어림 기준입니다. 장을 자주 보면 더 작아도 됩니다.',65:'널리 쓰는 어림 기준입니다. 빨래 횟수에 따라 달라집니다.',67:'빼기 숫자면 렌탈이 더 쌉니다. 렌탈에 든 관리와 필터 값도 함께 보세요.',72:'중부 지방 기준의 어림입니다. 남부는 조금 빠르고 산간은 늦습니다.',73:'상추는 20~25cm, 고추는 35~45cm쯤 띄웁니다. 씨앗 봉투의 안내를 먼저 따르세요.',75:'독이 있는 식물은 더 많습니다. 동물이 먹었으면 바로 동물병원에 전화하세요.',81:'3년 약정을 기준으로 셌습니다. 내 약정 기간은 계약서나 고객센터에서 확인하세요.',87:'손님용 와이파이를 따로 만들면 더 안전합니다. 비밀번호를 AI에 넣지 마세요.',93:'절반을 넘으면 새로 사는 쪽도 견주어 봅니다. 쓴 햇수와 보증도 함께 보세요.',95:'일반적인 구분입니다. 계약서와 고장 난 까닭에 따라 달라집니다. 다툼이 있으면 주택임대차분쟁조정위원회나 법률구조공단 132에 물어보세요.',98:'타는 냄새나 연기가 나면 119가 먼저입니다.',100:'보증 기간은 제품마다 다릅니다. 보증서에 적힌 기간을 먼저 따르세요.'}
os.makedirs(G+'jip',exist_ok=True)
css=open(G+'teum/style.css').read().replace('#ff5a24','#F2542D').replace('#1c0f08','#142330').replace('#33231a','#20384a').replace('#17100c','#0f1b25').replace('#2a1e17','#1b2f3e').replace('#f4efeb','#F1F5F7')
open(G+'jip/style.css','w').write(css+'\n.fl{list-style:none;margin:12px 0 0;padding:0}.fl li{display:grid;grid-template-columns:minmax(110px,220px) 1fr;gap:4px 18px;padding:13px 0;border-bottom:1px solid var(--l)}.fl b{font-weight:900}@media(max-width:560px){.fl li{grid-template-columns:1fr}}')
a=open(G+'teum/app.js').read()
a=a.replace("K='teum'+D.no","K='jip'+D.no").replace("gipax.kr/teum/","gipax.kr/jip/").replace("PRODID:-//GIP//teum","PRODID:-//GIP//jip").replace("'teum'+location","'jip'+location").replace('/teum/list.json','/jip/list.json').replace('href="/teum/${x[0]}/"','href="/jip/${x[0]}/"')
F='''if(D.k=='F'){draw=()=>m.innerHTML=`<label class="f">무엇을 찾나요<input data-k="s" value="${e(S.s)}" placeholder="${e(D.i[0][0])}"></label><ul class="fl" id="o"></ul>`+bar();const hit=()=>{const q=(S.s||'').replace(/\\s/g,''),r=D.i.filter(x=>!q||x.join('').replace(/\\s/g,'').includes(q));return r};live=()=>{const r=hit();$('o').innerHTML=(r.length?'':'<li><b>없습니다</b><span>더 짧은 낱말로 찾아 보세요. 아래는 전체입니다.</span></li>')+(r.length?r:D.i).map(x=>`<li><b>${e(x[0])}</b><span>${e(x[1])}</span></li>`).join('')};text=()=>D.t+'\\n'+(hit().length?hit():D.i).map(x=>x.join(': ')).join('\\n')}
'''
n="if(D.k=='B'){const N";assert a.count(n)==1;a=a.replace(n,F+n)
a=a.replace("D:'아래 날짜를 기준으로","F:'아래 표에 내 경우가 없으면 비슷한 것을 찾아 쉽게 알려 줘.',D:'아래 날짜를 기준으로").replace(":D.i.map(x=>'- '+x).join('\\n');",":D.i.map(x=>'- '+(Array.isArray(x)?x.join(': '):x)).join('\\n');")
a=a.replace("법·금액·기한은","금액·안전·기준은")
a=re.sub(r'쉬는 날이면 하루가 늘기도[^<]*','보기로 정한 날입니다. 사정에 맞게 앞당기거나 늦추세요.',a)
assert 'teum' not in a,re.findall('.{30}teum.{20}',a)
a=a.replace("const FX={",'const FX={'+','.join(f'"{x}":(a,b,c,d)=>{x}' for x in ['a*b*c/1000*d','a/b*c-d','a*b/1000*c','a*b*c*30/1000','(a-b)/b*100','(a+b)*2*c/100','a*b*(1+d/100)/c','a*b+c*d','a/b*100'])+',',1).replace("일 지났습니다. 담당 기관에 바로 물어보세요.","일 지났습니다")
open(G+'jip/app.js','w').write(a)
H='''<!DOCTYPE html><html lang="ko"><head><meta charset="utf-8"><meta http-equiv="Content-Security-Policy" content="default-src 'self'; script-src 'self' https://baroapp.kr https://www.googletagmanager.com; style-src 'self' 'unsafe-inline' https://fonts.googleapis.com; font-src 'self' https://fonts.gstatic.com; img-src 'self' data: blob: https://*.google-analytics.com https://*.googletagmanager.com; connect-src 'self' https://baroapp.kr https://*.google-analytics.com https://*.analytics.google.com https://*.googletagmanager.com; frame-src 'none'; object-src 'none'; base-uri 'self'; form-action 'self'"><meta name="viewport" content="width=device-width,initial-scale=1"><title>%s</title><meta name="description" content="%s"><link rel="canonical" href="https://www.gipax.kr/jip/%s"><meta property="og:title" content="%s"><meta property="og:description" content="%s"><meta property="og:image" content="https://www.gipax.kr/homes/og.png?v=4"><meta name="theme-color" content="#142330"><link rel="icon" href="/homes/icon-192.png?v=2"><link rel="apple-touch-icon" href="/homes/icon-192.png?v=2"><link rel="manifest" href="app.webmanifest"><link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Black+Han+Sans&family=Noto+Sans+KR:wght@400;500;700;900&display=swap"><link rel="stylesheet" href="/jip/style.css?v=1"></head><body>'''
FT='''<footer><div class="w"><p>집과 이웃 일을 돕는 일반 안내입니다. 제품 설명서와 관리사무소 안내가 다르면 그쪽을 따르세요. 위급하면 119나 112에 먼저 전화하세요.</p><p>판매·운영 지팍스(GIPAX), 대표 조광진 · 대표전화 <a href="tel:027833114">02-783-3114</a></p><p><a href="/homes/">GIP-슈퍼 앱</a> <a href="/homes/12/">집·이웃 관</a> <a href="/teum/">AI로 배우는 생활 안내</a></p><p><a href="https://www.gipax.kr/#privacy">개인정보처리방침</a> <a href="https://www.gipax.kr/#terms">이용약관</a></p></div></footer>'''
NAV='<nav><div class="w"><a href="/jip/"><b>집·이웃 100</b></a><a href="/homes/">GIP-슈퍼 앱</a></div></nav>'
def nx(i,small):
    r=R[i];u=r.get('u')
    return f'<a class="nx" href="{E(u)}"><small>{small}</small><b>{E(r["n"])}</b><span>{E(r["t"])}</span></a>' if u else ''
base=next(i for i,r in enumerate(R) if r['h']==12)
lst=[]
for j,(r,c) in enumerate(zip(rows,C)):
    no=j+1;assert int(c[0])==no;k=c[1];ti=j//10;th=T[ti];assert th[0]==r['t'],(th[0],r['t'])
    d=dict(k=k,t=r['n'],no=no,th=th[0],safe=0,med=0,fr=0,sn=0)
    if k=='C': d['f']=[[a.split('=')[0],a.split('=')[1]] for a in c[2].split(';')];d.update(e=c[3],u=c[4] if c[4] in('원','장','포기','롤') else ' '+c[4],r=c[5]);assert f'"{c[3]}":' in a ,c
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
    p=H%(E(r['n'])+' | 집·이웃 100',E(ds),f'{no}/',E(r['n']),E(ds))+NAV+f'''<main><section class="hd" style="background:#142330"><div class="w"><p>{E(th[0])} · {K[k]}</p><h1>{E(r["n"])}</h1><p>{E(th[1])}</p></div></section>
<section class="w tool"><h2>{K[k]}</h2><p>{TIP[k]}</p><div id="m"><ul class="ls">{pv}</ul></div><p id="say" role="status"></p>{f'<p class="sm">{E(NOTE[no])} (2026년 12월 24일 확인)</p>' if no in NOTE else ''}<p class="sm">적은 내용은 이 기기에만 남습니다. 가입하지 않고 무료로 씁니다.</p></section>
<section class="ai"><div class="w"><h2>AI와 함께 풀기</h2><div class="fu"><div><small>지금 불편한 점</small><p>{E(th[2])}</p></div><div><small>AI가 하는 일</small><p>{E(th[3])}</p></div><div><small>사람이 지킬 일</small><p>{E(th[4])}</p></div></div><h3><label for="ap">1. 질문 창</label></h3><textarea id="ap" rows="9"></textarea><div class="row"><button id="ac">질문 복사</button><button class="q" id="am">내가 적은 내용도 넣기</button></div>
<h3>2. AI 열기</h3><div class="row op"><a data-ai="g" href="https://chatgpt.com/" target="_blank" rel="noopener">챗GPT 열기</a><a data-ai="m" href="https://gemini.google.com/app" target="_blank" rel="noopener">제미나이 열기</a><a data-ai="c" href="https://claude.ai/new" target="_blank" rel="noopener">클로드 열기</a></div><p class="sm">누르면 질문이 복사되면서 AI가 새 창으로 열립니다. 대화 칸이 비어 있으면 붙여 넣으세요.</p>
<h3><label for="an">3. AI 답 붙여 넣기 창</label></h3><textarea id="an" rows="5" placeholder="AI가 준 답을 복사해 와서 여기에 붙여 넣으세요."></textarea><div class="row"><button id="av">붙여 넣기</button><button class="q" id="ad">답 복사</button><button class="q" id="as">파일로 저장</button><button class="q" id="ax">답 지우기</button></div><p class="sm">AI 답은 틀릴 수 있습니다. 비밀번호와 계좌번호, 남의 이름은 넣지 마세요.</p></div></section>
<section class="w two"><div><h2>물어볼 곳</h2><div class="tl">{''.join(f'<a href="tel:{b.replace("-","")}">{a_}<b>{b}</b></a>' for a_,b in tl)}</div></div><div><h2>챙길 것</h2><ul class="dc">{''.join(f'<li>{E(x)}</li>' for x in th[5].split(','))}</ul></div></section>
<section class="or"><div class="w"><h2>이어서 볼 홈</h2><div class="nxs">{nxs}</div><p><button id="shr">가족이나 친구에게 보내기</button> <button id="ins" hidden>휴대폰에 앱으로 설치</button> <a href="/homes/12/">이 관의 홈 100곳 모두 보기</a></p></div></section></main>{FT}<script id="d" type="application/json">{json.dumps(d,ensure_ascii=False).replace('</','<\\/')}</script><script src="/jip/app.js?v=3"></script><script src="https://baroapp.kr/shared/gip-bug.js?v=6" data-gip-bug="lite" data-gip-set="embed nopop" defer></script></body></html>'''
    os.makedirs(f'{G}jip/{no}',exist_ok=True);open(f'{G}jip/{no}/index.html','w').write(p);mf(f'/jip/{no}/',r['n'],'#142330')
json.dump(lst,open(G+'jip/list.json','w'),ensure_ascii=False,separators=(',',':'))
ds='요금, 난방, 벌레, 층간 소음, 아파트, 고장까지 집에서 생기는 일에 바로 쓰는 무료 도구 100가지입니다.'
p=H%('집·이웃 100 | GIP-슈퍼 앱',ds,'','집·이웃 100',ds)+NAV+'<main><section class="hero"><div class="w"><h1>집·이웃 100</h1><p>요금 고지서부터 층간 소음과 고장까지, 집에서 막히는 일마다 바로 쓰는 도구를 모았습니다.</p><form id="f"><input id="q" type="search" placeholder="예: 소음, 보일러, 견적" aria-label="집 도구 찾기"></form><div class="gl" id="r"></div></div></section>'+''.join(f'<section class="w sec"><h2>{E(t[0])}</h2><p>{E(t[1])}</p><div class="gl">'+''.join(f'<a href="/jip/{x[0]}/"><b>{E(x[1])}</b><span>{x[3]}</span></a>' for x in lst[i*10:i*10+10])+'</div></section>' for i,t in enumerate(T))+f'</main>{FT}<p id="say" role="status" hidden></p><script src="/jip/app.js?v=3"></script><script src="https://baroapp.kr/shared/gip-bug.js?v=6" data-gip-bug="lite" data-gip-set="embed nopop" defer></script></body></html>'
open(G+'jip/index.html','w').write(p);mf('/jip/','집·이웃 100','#142330');print('jip',len(lst))
