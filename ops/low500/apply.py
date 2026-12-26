"""1,000원~5,000원 상품 500개. python3 ops/low500/apply.py 를 다시 돌려도 결과가 같습니다.
값: 1,000 학생 심화 앱 100 · 2,000 생활 안내 '보내는 글 3가지' 100 · 3,000 중소기업 실무 앱(영업·구매·생산·온라인·운영) 100
    4,000 국민 불편 '신청·민원 글 만들기' 100 · 5,000 중소기업 실무 앱(돈·세금·사람·계약·안전) 100. 모두 부가세 포함, 1년.
값의 원본은 pay/gpx-home.js 의 LT·LR 과 item(). teum·relief·univ·sme 화면을 새로 지으면 이 파일을 한 번 더 돌립니다."""
import json,re,subprocess,html
W=__file__.rsplit('/ops/',1)[0]+'/'
LT=[5,10,12,13,16,27,73,101,102,105,110,111,112,115,117,118,121,123,124,125,128,132,138,141,142,148,152,154,155,161,162,171,172,180,184,190,191,194,197,325,504,521,523,524,525,527,537,538,547,560,581,583,585,586,601,602,603,604,606,612,623,632,642,643,646,650,654,751,755,757,763,764,774,781,792,798,801,803,809,812,815,816,820,822,851,855,858,863,887,912,916,921,928,931,935,939,955,991,992,995]
LR=[92,102,123,130,196,255,303,305,446,287,288,345,394,452,458,404,34,87,215,254,326,456,476,496,333,318,356,126,95,370,428,481,493,494,233,166,101,150,183,203,238,265,281,282,372,380,390,393,444,447,454,463,488,46,50,131,232,397,353,129,147,163,291,331,124,251,261,290,398,59,70,359,260,346,362,376,419,178,243,319,395,468,61,103,154,216,364,457,106,125,325,492,72,17,198,302,228,392,462,100]
assert len(set(LT))==100==len(set(LR)),(len(set(LT)),len(set(LR)))
R=lambda p:open(W+p).read()
def P(p,s):
    if R(p)!=s:open(W+p,'w').write(s)
def ed(p,a,b,n=1):
    s=R(p)
    if b in s and a not in s.replace(b,''):return
    assert s.count(a)==n,(p,s.count(a),a[:70]);P(p,s.replace(a,b))
# 1) 결제 코드
g='pay/gpx-home.js'
ed(g,"  // 코드 → 상품. 팔지 않는 코드면 null\n","  // 1,000원~5,000원 상품 500개(2026-12-26). 부가세 포함 값. 고르는 기준과 화면 고치기는 ops/low500/apply.py\n  var LT = "+json.dumps(sorted(LT),separators=(',',':'))+", LR = "+json.dumps(sorted(LR),separators=(',',':'))+";\n  // 코드 → 상품. 팔지 않는 코드면 null\n")
ed(g,"base: TT[+m[3]][1] };\n","base: TT[+m[3]][1] };\n      if (x && x.p === 7 && LT.indexOf(h) >= 0) { x.fix = 2000; x.low = 1; }\n")
ed(g,"' + RT[m[2] - 1], base: n };\n","' + RT[m[2] - 1], base: n };\n      if (x.p === 2 && LR.indexOf(x.h) >= 0) { x.fix = 4000; x.low = 1; }\n")
ed(g,"name: '학생 심화 앱 ' + +m[2] + '번', fix: 1900 }","name: '학생 심화 앱 ' + +m[2] + '번', fix: 1000, low: 1 }")
ed(g,"x.base = 99000; }\n","x.base = 99000; }\n    else if ((m = /^SME-P(\\d{3})$/.exec(id))) { var q = +m[1]; if (q < 1 || q > 200) return null; x = { k: 'M', h: q, name: '중소기업 실무 앱 ' + q + '번', fix: q <= 80 || q > 140 && q <= 160 ? 5000 : 3000, low: 1 }; }\n")
ed(g,"    x.id = id; x.price","    if (x.low) x.base = Math.round(x.fix / 1.1);\n    x.id = id; x.price")
ed(g,"r === 'm' && h >= 1 && h <= 200;","r === 'm' && h >= 1 && h <= 200 && (!!x.all || x.h === h);")
ed(g,"중소기업 앱(sme): SME-ALL 공통 실무 앱 200개 1년","중소기업 앱(sme): SME-P001 낱개 1년 · SME-ALL 공통 실무 앱 200개 1년")
c='pay/worker/confirm.js'
ed(c,"const coupon = data.status === 'DONE' ?","const coupon = data.status === 'DONE' && !(H.item(m[1]) || {}).low ?") # 5,000원 이하 상품은 할인 쿠폰을 주지 않음
# 2) 중소기업 앱
old='if(b)b.innerHTML=X.box("SME-ALL",f,location.pathname);';new='if(b)b.innerHTML="<p><b>이 앱 하나만</b></p>"+X.box("SME-P"+X.p3(n),f,location.pathname)+"<p><b>200개 모두</b></p>"+X.box("SME-ALL",null,location.pathname);'
ed('sme/pass.js',old,new);ed('ops/sme/build.py',old,new)
for p in('sme/work/index.html','ops/sme/build.py'):
    a='직원 5명까지 1년 99,000원(부가세 별도). 결제';ed(p,a,'앱 하나는 1년에 3,000원이나 5,000원(부가세 포함)이고, 모두 쓰면 직원 5명까지 1년 99,000원(부가세 별도)입니다. 결제')
# 3) 학생 앱
U=[x for x in json.load(open(W+'ops/univ/apps.json')) if x['k']=='p']
for p in[f"univ/{x['id']}/index.html" for x in U]+['univ/p/index.html','ops/univ/build.py']:
    s=R(p);P(p,s.replace('하나 1,900원(1년)','하나 1,000원(1년)'))
# 4) 생활 안내
g='teum/goods.js'
ed(g,"따로 사면 35,000원, 패키지는 20,000원입니다.</p>","따로 사면 ${LOW?'31,818':'35,000'}원, 패키지는 20,000원입니다.</p>")
ed(g,"['이 홈 도구 10개','35,000원','20,000원']","['이 홈 도구 10개',LOW?'31,818원':'35,000원','20,000원']")
ed(g,"const PH={","const LOW=document.getElementById('goods').dataset.low;const PH={")
for h in LT:
    p=f'teum/{h}/index.html';s=R(p)
    if 'data-low' in s:continue
    a='<b>보내는 글 3가지</b><em>5,000원</em>';assert s.count(a)==1 and s.count(' id="goods">')==1,p
    P(p,s.replace(a,'<b>보내는 글 3가지</b><em>2,000원(부가세 포함)</em>').replace(' id="goods">',' id="goods" data-low="1">'))
# 5) 국민 불편
D=json.loads(subprocess.run(['node','-e',"global.window={};global.self=window;require('./relief/data.js');console.log(JSON.stringify(window.RELIEF))"],capture_output=True,text=True,cwd=W,check=True).stdout)
s=R('relief/data.js')
if '.low=' not in s:P('relief/data.js',s.rstrip().rstrip(';')+';window.RELIEF.low='+json.dumps(sorted(LR),separators=(',',':'))+';\n')
g='relief/app.js'
ed(g,"const pr=(h,i)=>{const n=D.price[h.T.g][i];return n?","const lw=(h,i)=>i==1&&D.low.includes(h.no),bp=h=>D.price[h.T.g].map((v,i)=>lw(h,i)?3636:v);\nconst pr=(h,i)=>{const n=D.price[h.T.g][i];return lw(h,i)?'4,000원(부가세 포함)':n?")
ed(g,"b=D.price[T.g];return","b=bp(h);return")
ed(g,"D.price[h.T.g].slice(1,11).reduce","bp(h).slice(1,11).reduce")
ed(g,"${D.price[h.T.g][i]?' (부가세 별도)':''}","${D.price[h.T.g][i]&&!lw(h,i)?' (부가세 별도)':''}")
T={t['id']:t for t in D['t']};H={h[0]:h for h in D['h']}
pc=lambda b:int((1-b[11]/sum(b[1:11]))*100+.5)
for n in LR:
    p=f'relief/h-{n}/index.html';s=R(p);b=D['price'][T[H[n][2]]['g']];assert b[1]==10000,n
    if '4,000원(부가세 포함)' in s:continue
    m=re.findall(r'신청·민원 글 만들기</b>[^<]*<[^>]*>\s*10,000원',s) or re.findall(r'신청·민원 글 만들기.{0,40}?10,000원',s);assert len(m)==1,(p,m)
    s=s.replace(m[0],m[0].replace('10,000원','4,000원(부가세 포함)'))
    a,z=f'따로 살 때보다 {pc(b)}% 쌉니다',f'따로 살 때보다 {pc([b[0],3636]+b[2:])}% 쌉니다'
    if T[H[n][2]]['g']!='w':assert s.count(a)==1,(p,a)
    P(p,s.replace(a,z))
# 6) 목록 자료
C=json.load(open(W+'ops/sme/apps.json'))['common'];L=[]
for i,x in enumerate(U,1):
    assert re.search(rf'data-p="{i}"',R(f"univ/{x['id']}/index.html")),x
    L.append([1000,f'UNIV-P{i:03d}',x['n'],x['h'],f"/univ/{x['id']}/",x['c']])
SC=['이별과 상속','법원과 관청 혼자 하기','몸이 불편할 때','외국인과 동포','농촌·어촌·산촌','현장과 플랫폼에서 일하기','모임과 단체 꾸리기','탈것과 길','집과 건물 다툼','온라인과 AI 시대']
for h in sorted(LT):
    s=R(f'teum/{h}/index.html');L.append([2000,f'TEUM-H{h:04d}-P07',html.unescape(re.search(r'<h1>(.*?)</h1>',s).group(1)),'문의, 서류 제출, 답변 요청 글 3가지를 완성합니다',f'/teum/{h}/#p7',SC[(h-1)//100]])
for i,x in enumerate(C,1):
    assert re.search(rf'data-p="{i}"',R(f"sme/{x['id']}/index.html")),x
    L.append([5000 if i<=80 or 140<i<=160 else 3000,f'SME-P{i:03d}',x['n'],x['h'],f"/sme/{x['id']}/",x['c']])
for n in sorted(LR):L.append([4000,f'RLF-H{n:03d}-P02',H[n][1],'상황을 고르고 이름을 넣으면 신청·민원 글 초안이 됩니다',f'/relief/h-{n}/#p2',T[H[n][2]]['n']])
L.sort(key=lambda x:x[0]);json.dump(L,open(W+'ops/low500/list.json','w'),ensure_ascii=False,indent=0)
import collections;print(collections.Counter(x[0] for x in L),len({x[1] for x in L}))
q=subprocess.run(['node','-e',"const fs=require('fs');require('./pay/gpx-home.js');const L=JSON.parse(fs.readFileSync('ops/low500/list.json'));let b=0;for(const x of L){const i=GPXHOME.item(x[1]);if(!i||i.price!==x[0]||!i.low){b++;console.log(x[1],i)}}console.log('결제 값 틀림',b)"],capture_output=True,text=True,cwd=W);print(q.stdout[-800:],q.stderr[-500:])
