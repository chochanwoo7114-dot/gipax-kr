#!/usr/bin/env python3
"""상품 제안서 /offer/ (2027-01-03 대표 지시: 상품마다 강렬한 메시지, 믿을 수 있는 내용과 강점 열 가지를 담은 제안서를 만들고 상품을 열면 보이게).
메시지와 그 묶음만의 강점 둘은 msg.txt(묶음 열쇠|메시지|강점 둘|약속하지 않는 것의 갈래), 불편과 덜어 주는 일은 ops/ladder/plan.py, 큰날과 처지 한 벌의 한 줄은 ops/bigday/care.txt 와 who.txt,
받는 것과 값과 만드는 방식은 상품표에서 읽는다. 상품이나 값을 바꾸면 python3 ops/pricing/check.py → python3 ops/offer/build.py → top100/apply.py --only /offer/ → python3 ops/offer/test.py(틀림 0).
지킬 것: 팔린 기록, 후기, 몇 퍼센트 같은 수를 지어내지 않는다. 약속하지 않는 것을 한 칸 꼭 둔다."""
import json,os,re,html,subprocess,collections,sys,importlib.util,glob
A=os.path.dirname(os.path.abspath(__file__));R=os.path.dirname(os.path.dirname(A));e=html.escape;rd=lambda p:open(p,encoding='utf8').read()
G=json.loads(subprocess.check_output(['node','-e',"global.window={};require(process.argv[1]);process.stdout.write(JSON.stringify(window.GIPAX_PAY.groups))",R+'/pay/products.js']))
P=json.load(open(R+'/ops/pricing/result.json',encoding='utf8'))['p'];FD={p[0]:p[2] for p in json.load(open(R+'/200/find.json',encoding='utf8'))['p']}
s=rd(R+'/ops/ladder/plan.py');PL={r[1]:r[2:] for r in (l.split('|') for l in s[s.index("RAW='''")+7:s.index("'''",s.index("RAW='''")+9)].split('\n'))}
MS={}
for l in rd(A+'/msg.txt').split('\n'):
    if l:
        r=l.split('|');assert len(r)==5 and all(x.count('=')==1 for x in r[2:4]),l[:40]
        for k in r[0].split(','):MS[k]=[r[0].split(',')[0]]+r[1:]
fx=lambda s:re.sub(r'\s+,',',',re.sub(r'\s*→\s*',', ',s.replace(' · ',', ').replace('·',', ').replace('(100%) ',' ').replace('100% ','모두 '))).strip()
cl=lambda s:fx(re.sub(r'\s*[·—,]\s*공급가[^·]*$','',s or '').replace(' — ',': ').replace(' · ',', ').strip()).rstrip('.')
IN={i['id']:(g['id'],i['desc']) for g in G for i in g['items']}
CARE={}
for f,a,b in((R+'/ops/bigday/care.txt',1,2),):
    for l in rd(f).split('\n'):
        r=l.split('|')
        if len(r)==3 and re.fullmatch(r'[A-Z0-9-]+',r[0]):CARE[r[0]]=(r[a],r[b])
k0=None;n0=0
for l in rd(R+'/ops/bigday/who.txt').split('\n'):
    r=l.split('|')
    if l[:1]=='@':k0=r[0][1:].upper();n0=0;big=r[3]
    elif l and l[0]!='#' and len(r)==5:n0+=1;CARE[f'WHO-{k0}-{n0}']=(big,r[4])
NO=dict(m='승인, 선정, 얼마를 아낀다는 말씀은 드리지 않습니다. 준비를 빠짐없이 하는 데까지 돕습니다.',l='법률, 세무, 노무 대리를 하지 않습니다. 다툼이 크면 전문가께 보여 드릴 자료까지만 돕습니다.',s='손님이나 매출이 얼마 는다고 말씀드리지 않습니다. 바꿀 수 있는 것과 없는 것을 나눠 드립니다.',c='진단과 치료를 대신하지 않습니다. 병원과 공단에 물을 것을 정리해 드립니다.',g='아직 납품한 기관이 없다는 것을 먼저 말씀드립니다. 그래서 작게 써 보신 뒤에 정하시길 권합니다.',t='AI도 틀릴 수 있습니다. 중요한 숫자와 약속은 사람이 마지막에 보셔야 합니다.',h='값이 오른다거나 낙찰된다는 말씀은 드리지 않습니다. 위험한 것부터 보여 드립니다.',i='무엇을 사라고 하지 않고 수익을 말씀드리지 않습니다. 읽는 법만 가르쳐 드립니다.')
KD={'앱':['설치하지 않고 바로 씁니다','휴대폰이나 컴퓨터에서 화면을 열면 됩니다. 사기 전에 어떤 화면인지 먼저 보실 수 있습니다.'],'파일':['파일로 남습니다','받은 파일은 컴퓨터와 휴대폰에서 다시 열어 쓰십니다. 내용을 고쳐 우리 것으로 만드시면 됩니다.'],'맞춤':['우리 이야기로 정리합니다','적어 주신 내용을 읽고 그에 맞춰 정리합니다. 모자란 것은 다시 여쭙니다.'],'사람':['자료를 보고 만듭니다','보내 주신 자료를 먼저 읽고, 만든 뒤 확인표로 한 번 더 봅니다.'],'자동':['필요할 때마다 여십니다','정해진 기간 동안 쓰시고, 기간과 값은 사기 전에 화면에 보입니다.']}
TR=['파는 사람이 분명합니다','국회일보사, 대표 조찬우, 사업자등록번호 868-15-02223. 궁금한 것은 02-783-3114로 물으시면 됩니다.']
s=rd(os.path.dirname(R)+'/baroapp-kr/shared/gip-desk200.js');L={x[3]:x for x in json.JSONDecoder().raw_decode(s[s.index('var L = ')+8:])[0]};HN={h[0]:0 for h in []}
t2=rd(R+'/200/index.html');H2=json.JSONDecoder().raw_decode(t2[t2.index('H=[[')+2:])[0]
NX={}
for l in rd(R+'/ops/radial/flow.txt').split('\n'):
    if l:
        w=[i for i in l.split('|')[2].split(',') if i[0]!='n']
        for a,b in zip(w,w[1:]+w[:1]):NX[int(a)]=int(b)
U=lambda u:'https://www.gipax.kr'+u if u[0]=='/' else u
D=collections.OrderedDict();AP={};HM={};seen=collections.Counter()
for c,n,pr,h,ln,kd,st,*_ in P:
    g=IN[c][0] if c in IN else re.match(r'[A-Z0-9]+',c)[0];k=g if g in MS else re.match(r'[A-Z0-9]+',c)[0]
    if k not in MS and c.startswith('W-') or k=='W':k='W'
    assert k in MS,(c,k);m=MS[k];k=m[0]
    de=cl(IN[c][1] if c in IN else FD.get(c,''));h=int(h)
    if k not in D:
        pl=PL.get(k);ho=H2[h-1] if h<=200 else None
        D[k]={'m':m[1],'q':pl[0] if pl else '','s':[['가장 답답한 것부터 풉니다',pl[1]+'.'] if pl else ['이 일 하나에 맞췄습니다',fx(ho[0]+': '+ho[2] if ho else L[h][0]+': '+L[h][5])+'.']]+[x.split('=') for x in m[2:4]],'n':NO[m[4]],'i':{}}
        for x in D[k]['s'][1:]:x[1]+='.'
    D[k]['i'][c]=[fx(n),de,pr,'앱' if re.match(r'/(teum|univ|sme|relief|app1000)/.+',ln) and kd=='파일' else kd,st,h,ln]+([list(CARE[q0])] if (q0:=c[4:] if c[:4]=='BIG-' else c) in CARE else []);seen[k]+=1
    p=re.sub(r'#.*','',ln)
    if re.match(r'^/(teum|univ|sme|relief)/.+',p):AP[p+(re.search(r'#.*',ln)[0] if '#' in ln and k in('teum','RLF') else '')]=[k,c]
    HM.setdefault(re.sub(r'^https?://','',U(L[h][1])).split('#')[0].rstrip('/'),[]);z=HM[re.sub(r'^https?://','',U(L[h][1])).split('#')[0].rstrip('/')]
    if k not in z:z.append(k)
    if p!='/pay/' and p[0]=='/':
        q='www.gipax.kr'+p.rstrip('/');z=HM.setdefault(q,[])
        if k not in z and not re.match(r'^/(teum|univ|sme|relief)/.+',p):z.append(k)
for d in os.listdir(R+'/goods'):
    if d in D:HM['www.gipax.kr/goods/'+d]=[d]
O=R+'/offer/d';os.makedirs(O,exist_ok=True);[os.remove(f) for f in glob.glob(O+'/*.json')]
J=lambda o:json.dumps(o,ensure_ascii=False,separators=(',',':'))
for k,v in D.items():open(f'{O}/{k}.json','w',encoding='utf8').write(J(v))
CM={c:k for k,v in D.items() for c in v['i']};open(R+'/offer/map.json','w',encoding='utf8').write(J({'c':CM,'x':{h:[L[h][0].replace('·',', '),U(L[h][1]),L[h][5],L[b][0].replace('·',', '),U(L[b][1]),L[b][5]] for h in {i[5] for v in D.values() for i in v['i'].values()} for b in[NX.get(h,89)]},'kd':KD,'tr':TR}))
open(R+'/offer/app.json','w',encoding='utf8').write(J(AP));open(R+'/offer/home.json','w',encoding='utf8').write(J(HM))
for f in('view.js','in.js'):open(f'{R}/offer/{f}','w',encoding='utf8').write(rd(A+'/'+f))
NMG={k:(next((g['brand'].split(' · ')[0].split(' — ')[0] for g in G if g['id']==k),None) or L[next(iter(v['i'].values()))[5]][0]).replace('·',', ') for k,v in D.items()}
T='상품 제안서 | 사기 전에 읽는 한 장, 지팍스 오르빗';X=f'지팍스 오르빗 상품 {sum(seen.values()):,}가지의 제안서입니다. 무엇이 달라지는지, 무엇을 받는지, 무엇을 약속하지 않는지까지 강점 열 가지로 한 장에 담았습니다.'
CARDS=''.join(f'<li><h2>{e(v["m"])}</h2><p>{e(NMG[k])}</p><details><summary>제안서 {len(v["i"]):,}장 보기</summary><div data-k="{k}"></div></details></li>' for k,v in D.items())
page=f'''<!DOCTYPE html><html lang="ko"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>{T}</title><meta name="description" content="{X}"><link rel="canonical" href="https://www.gipax.kr/offer/"><meta property="og:title" content="{T}"><meta property="og:description" content="{X}"><meta property="og:url" content="https://www.gipax.kr/offer/"><meta property="og:type" content="website"><meta property="og:image" content="https://www.gipax.kr/total/og.png"><meta name="twitter:card" content="summary_large_image"><link rel="icon" href="/brand/orbit/badge.svg"><style>{rd(A+'/page.css')}</style></head><body><header><a href="/total/"><img src="/brand/orbit/logo-h.svg" width="220" height="60" alt="지팍스 오르빗(GIPAX ORBIT)"></a></header><main><div id="one"></div><div id="all"><h1>사기 전에, 이 한 장부터 읽어 보세요</h1><p class="ld">상품마다 제안서가 한 장씩 있습니다. 무엇이 달라지는지, 무엇을 받는지, 무엇을 약속하지 않는지까지 적었습니다.</p><form id="f" role="search"><label for="q">상품 이름으로 찾기</label><div><input id="q" type="search" placeholder="예: 근로계약서, 홈페이지, 외상값" autocomplete="off"><button>제안서 찾기</button></div><p id="m" role="status"></p><ul id="r"></ul></form><ul class="ls">{CARDS}</ul></div></main><script src="/offer/view.js?v=1"></script><script src="/offer/page.js?v=1"></script></body></html>'''
q=R+'/offer/index.html'
if os.path.exists(q):assert '상품 제안서' in rd(q)
open(q,'w',encoding='utf8').write(page);open(R+'/offer/page.js','w',encoding='utf8').write(rd(A+'/page.js'))
print('제안서',sum(seen.values()),'묶음',len(D),'앱 화면',len(AP),'홈',len(HM),'큰 묶음 KB',max(os.path.getsize(f) for f in glob.glob(O+'/*.json'))//1024,'설명 없는 것',sum(1 for v in D.values() for i in v['i'].values() if not i[1]))
