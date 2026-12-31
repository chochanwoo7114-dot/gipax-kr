"""앱 값을 모든 화면에 넣는다. python3 ops/appprice/build.py  (다시 돌려도 결과가 같다. 앱 화면이나 홈을 새로 지은 뒤에도 돌린다)
1 table.json(주소 → 번호, 값, 까닭) 2 pay/gpx-home.js 의 앱 값 줄 3 pay/gpx-applist.js(이름과 주소) 4 global/all-apps.json 다섯째 칸(값) 5 앱 화면: 값 줄, 검색이 읽는 값, '무료' 글 6 앱을 모은 화면: 값 표시와 '무료' 글"""
import json,re,os,glob,sys
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)));import rules
A=rules.A;R=rules.R;U=rules.U;IDF=A+'/ids.json';V='1231d'
rd=lambda p:open(p,encoding='utf8').read()
def wr(p,s):
    if not os.path.exists(p) or rd(p)!=s:open(p,'w',encoding='utf8').write(s);return 1
    return 0
O=rules.rows();ids=json.loads(rd(IDF)) if os.path.exists(IDF) else {};T={}
for g,n,d,u,p,w,sold in O:
    if sold or w:continue
    if u not in ids:ids[u]=len(ids)+1
    T[u]=[ids[u],p,n,g]
wr(IDF,json.dumps(ids,ensure_ascii=False,indent=0))
free={x[3]:x[5] for x in O if x[5]};al={x[3]:x[4] for x in O}
wr(A+'/table.json',json.dumps(dict(pay={u:v[:2] for u,v in T.items()},free=free),ensure_ascii=False,separators=(',',':')))
D={1000:'1',2000:'2',3000:'3',4000:'4',5000:'5',10000:'9'};a=['0']*len(ids);nm=['']*len(ids)
for u,(i,p,n,g) in T.items():a[i-1]=D[p];nm[i-1]=[n,u]
h=rd(R+'/pay/gpx-home.js');h2=re.sub(r"var AP = '\d*'",f"var AP = '{''.join(a)}'",h);assert "var AP = '" in h2;wr(R+'/pay/gpx-home.js',h2)
wr(R+'/pay/gpx-applist.js','/* 앱 이용권의 이름과 주소. 만드는 곳 ops/appprice/build.py */\nwindow.GPXAPPN='+json.dumps(nm,ensure_ascii=False,separators=(',',':'))+';\n')
# 목록 파일: 다섯째 칸에 값. 무료는 칸을 두지 않는다
j=json.loads(rd(R+'/global/all-apps.json'))
for g in j['g']:g[2]=[x[:4]+([al[U(x[2])]] if al[U(x[2])] else []) for x in g[2]]
wr(R+'/global/all-apps.json',json.dumps(j,ensure_ascii=False,separators=(',',':')))
won=lambda p:f'{p:,}원'
SUB=[('가입하지 않고 무료로 씁니다','가입하지 않고 씁니다'),('가입과 설치 없이 무료로 씁니다','가입과 설치 없이 씁니다'),('무료, 가입 없음.','가입 없음.'),('무료이고 가입하지 않습니다','가입하지 않습니다'),('쓰는 무료 도구이며','쓰는 도구이며'),('이 도구는 무료이고 가입이 없습니다','이 도구는 가입이 없습니다'),('부서용 무료 앱입니다','부서용 앱입니다'),('만든 무료 민간 앱입니다','만든 민간 앱입니다'),('무료 도구의 결과는','도구의 결과는'),('적어 두면 같은 말을 되풀이하지 않아도 됩니다. 모두 무료입니다.','적어 두면 같은 말을 되풀이하지 않아도 됩니다.'),
('학생 무료 앱 100','학생 앱 100'),('학생 무료 100','학생 기본 100'),('무료 주민 앱 100','주민 앱 100'),('/sme/free/">무료 100<','/sme/free/">기본 100<'),('/sme/free/"><b>무료 100<','/sme/free/"><b>기본 100<'),('중소기업 무료 앱 100','중소기업 기본 앱 100'),('무료 앱 100개와 실무 앱 200개','기본 앱 100개와 실무 앱 200개'),('무료 앱 100개와 이 실무 앱','기본 앱 100개와 이 실무 앱'),('무료 앱 10개와 실무 앱','기본 앱 10개와 실무 앱'),('실무 앱 200개와 무료 앱 100개','실무 앱 200개와 기본 앱 100개'),('회사가 그냥 쓰는 무료 앱 100개','회사가 먼저 쓰는 기본 앱 100개'),
('바로 쓰는 무료 도구','바로 쓰는 도구'),('판단을 돕는 무료 도구','판단을 돕는 도구'),('소비자를 돕는 무료 도구','소비자를 돕는 도구'),('셈을 돕는 무료 도구','셈을 돕는 도구'),('. 무료 도구 열 가지','. 도구 열 가지'),('가지를 무료로 씁니다','가지를 씁니다'),('개와 AI 질문을 가입 없이 무료로 씁니다','개와 AI 질문을 가입 없이 씁니다'),('설치와 가입 없이 무료로 씁니다','설치와 가입 없이 씁니다'),('무료로 바로 쓰는 도구','바로 쓰는 도구'),('<h2>모두 무료입니다</h2>','<h2>가입 없이 씁니다</h2>'),('위의 도구 열 가지는 무료입니다. 아래는','위의 도구는 값이 적히지 않은 것이 무료입니다. 아래는'),('설치와 가입이 없고 무료입니다','설치와 가입이 없습니다. 값이 적히지 않은 앱은 무료입니다'),('부서용이고 모두 무료로 열립니다','부서용입니다. 주민용은 무료이고 부서용은 앱마다 값이 있습니다'),('현지 생활 앱 19개, 무료','현지 생활 앱 19개')]
KEEP={'city'}  # 주민 앱은 무료라고 그대로 적는다
def words(s,city):
    for x,y in SUB:
        if city and x.startswith('무료 주민'):continue
        s=s.replace(x,y)
    return s
def tag(s,own=None):
    """앱으로 가는 칸 안의 '무료' 표시를 그 앱의 값으로 바꾼다"""
    def f(m):
        u=U(m[2]).split('#')[0].split('?')[0]
        return m[0] if u not in T or (own and u==own) else m[1]+re.sub(r'>무료<',f'>{won(T[u][1])}<',m[3])
    return re.sub(r'(<a\b[^>]*?href="([^"]+)"[^>]*>)((?:(?!</a>).)*?>무료<(?:(?!</a>).)*?</a>)',f,s,flags=re.S)
_e='body:not(:has(#gpx-app)) main h1{padding-bottom:92px}body:not(:has(#gip-easy)) main h1{margin-bottom:60px!important}'
HOLD=dict(teum=_e,jip=_e,salim=_e,local='body:not(:has(#gpx-app)) main h1{padding-bottom:118px}header:has(.lg:empty){padding-bottom:52px}')
ch=0;SC=re.compile(r'<script src="/pay/gpx-app\.js[^>]*></script>')
for u,(i,p,n,g) in T.items():
    f=R+u+'index.html';s=rd(f);t=SC.sub('',s);t=words(t,0);t=tag(t,u)
    t=re.sub(r'<(em|td)>무료</\1>',r'<\1>앱 값에 포함</\1>',t)
    t=re.sub(r'("price": ?)"?\d+"?(, ?"priceCurrency": ?)"[A-Z]{3}"',rf'\g<1>"{p}"\g<2>"KRW"',t,count=1)
    # 값 줄과 큰 글씨 줄이 늦게 들어와 아래가 밀리지 않게 휴대폰에서 자리를 미리 비운다. 줄이 들어오면 저절로 없어진다
    t=re.sub(r'<style id="gpx-hold">.*?</style>','',t);r1=u.split('/')[1]
    if r1 in HOLD:t=t.replace('</head>','<style id="gpx-hold">@media(scripting:enabled) and (max-width:600px){'+HOLD[r1]+'}</style></head>',1)
    k=t.rfind('</body>');assert k>0,u
    t=t[:k]+f'<script src="/pay/gpx-app.js?v={V}" data-n="{i}" data-p="{p}" defer></script>'+t[k:];ch+=wr(f,t)
back=0
for u in list(ids)+[x for x in free if x.startswith('/')]:  # 무료로 되돌린 앱
    if u in T:continue
    f=R+u+'index.html'
    if os.path.exists(f):
        s=rd(f)
        if SC.search(s):back+=wr(f,re.sub(r'("price": ?)"\d+"',r'\g<1>"0"',SC.sub('',s),count=1))
# 무료 앱에는 무료라고 적는다. 화면에 '무료' 글이 없는 우리말 앱만(2027-01-01: 유료로 바꿀 때 '무료' 글이 함께 빠져 무료 앱인지 알 수 없었다)
FREE='<p class="gpx-free" style="margin:12px 0 14px;padding:9px 14px;background:#fff;color:#14233b;border:1px solid #14233b;font-size:16px;line-height:1.5;width:fit-content;max-width:100%;box-sizing:border-box"><b>무료</b> 가입하지 않고 씁니다.</p>';fr=0
for u in list(ids)+list(free):
    f=R+u+'index.html'
    if not re.match(r'/(salim|jip|in|libapp|city)/',u) or not os.path.exists(f):continue
    s=rd(f);t=s.replace(FREE,'')
    if u in free and '무료' not in t:t=re.sub(r'</h1>(?:\s*<p\b[^>]*>(?:(?!</p>).)*</p>)?',lambda m:m[0]+FREE,t,count=1,flags=re.S)
    if t!=s:fr+=wr(f,t)
# 앱을 모은 화면
ST='<style id="gpx-won">a[data-won]:after{content:attr(data-won);display:inline-block;margin-left:.4em;font-weight:700;font-size:.88em;white-space:nowrap;opacity:.85;grid-column:-2/-1}</style>'
ROOT={u.strip('/').split('/')[0] for u in T}|{'trade','money100','global','homes','aianswer','pro'};hub=0
for f in glob.glob(R+'/**/index.html',recursive=True):
    q=f[len(R):-10];r0=q.strip('/').split('/')[0]
    if q in T or r0 not in ROOT:continue
    s=rd(f);t=tag(words(s,r0 in KEEP))
    t=re.sub(r' data-won="[^"]*"','',t);t=re.sub(r'<style id="gpx-won">.*?</style>','',t)
    if r0 not in('local','global','homes'):
        cnt=[0]
        def g(m):
            x=U(m[2]).split('?')[0]
            if x not in T:return m[0]
            tail=t[m.end():m.end()+900].split('</a>')[0]
            if won(T[x][1]) in tail or not tail.strip():return m[0]
            cnt[0]+=1;return m[0][:-1]+f' data-won="{won(T[x][1])}">'
        z=re.sub(r'<a\b([^>]*?)href="([^"#]+)"[^>]*>',g,t)
        if cnt[0]:t=z.replace('</head>',ST+'</head>',1)
    hub+=wr(f,t)
js=0
for f in('teum/app.js','teum/goods.js','relief/app.js'):
    s=rd(R+'/'+f);t=s.replace("에 바로 쓰는 무료 도구입니다.`","에 바로 쓰는 도구입니다.`").replace("n?n.toLocaleString()+'원':'무료'}","n?n.toLocaleString()+'원':h.T.g=='c'?'무료':'앱 값에 포함'}").replace('화면에서 써 보는 것은 무료','결제가 열리기 전까지 화면에서 써 보는 것은 무료') if '결제가 열리기 전까지 화면에서' not in s else s
    js+=wr(R+'/'+f,t)
print('유료로 바꾼 앱',len(T),'무료',len(free),'이미 파는 것',sum(x[6] for x in O),'| 고친 앱 화면',ch,'되돌림',back,'무료라고 적은 앱',fr,'모은 화면',hub,'스크립트',js)
