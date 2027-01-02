#!/usr/bin/env python3
"""올리기 전에 반드시 지나가는 크로스체크 문. 2027-01-02 대표 지시(AI가 실수한 것을 막는 프로그램).
AI가 만든 것을 같은 AI의 말로 믿지 않고, 정해진 계산과 대조로 다시 본다. 틀림이 하나라도 있으면 올리기를 멈춘다.
쓰는 법: python3 ops/gate/gate.py            바뀐 것만(올리기 전, git 이 스스로 부른다)
        python3 ops/gate/gate.py --all      모든 화면과 자료
        python3 ops/gate/gate.py --book 파일 [파일...]   책 원고(txt, md, html, docx)
기준을 느슨하게 해서 통과시키지 않는다. 맞는데 걸린 것은 ok.txt 에 '번호|파일|걸린 글|까닭' 으로 적는다.
사실이 맞는지(통계, 법, 사람이 한 말)는 기계가 정하지 못한다. 그런 곳은 '볼 것'으로 모아 사람에게 보인다."""
import os,re,sys,json,html,subprocess,datetime,collections
from urllib.parse import urljoin,unquote
A=os.path.dirname(os.path.abspath(__file__));R=os.path.dirname(os.path.dirname(A))
NAME={1:'합치다 만 흔적',2:'자료 파일이 깨짐',3:'프로그램 글이 깨짐',4:'끊긴 길',5:'지운 파일을 아직 부름',6:'제목이나 설명이 없음',7:'열쇠나 비밀번호가 보임',8:'주민등록번호 모양',9:'셈이 틀림',10:'없는 날짜나 틀린 요일',11:'못 지킬 약속',12:'채우다 만 글',13:'옛 판매자 표시',14:'같은 문장이 너무 여러 번',15:'한꺼번에 너무 많이 지움',16:'본문이 갑자기 줄어듦',17:'계좌번호가 다른 곳에 보임',18:'값 검사',19:'딸린 시험',20:'겹친 이름표(id)',21:'있던 다른 화면을 덮어씀',22:'모르는 곳의 프로그램이나 숨긴 코드(ops/shield/hosts.txt)'}
LOOK={101:'출처 없이 조사나 통계를 말함',102:'사람이 한 말로 적음',103:'가장 크다, 처음이라고 말함'}
bad=[];look=[]
OKS=[l.split('|') for l in open(A+'/ok.txt',encoding='utf8').read().splitlines() if l and l[0]!='#'] if os.path.exists(A+'/ok.txt') else []
def no(n,f,w):
    w=re.sub(r'\s+',' ',str(w))[:150]
    if not any(o[0]==str(n) and (o[1]=='*' or f.startswith(o[1])) and o[2] in w for o in OKS):(bad if n<100 else look).append((n,f,w))
git=lambda *a:subprocess.run(['git','-c','core.quotepath=off',*a],cwd=R,capture_output=True,text=True).stdout
def text(s):return re.sub(r'[ \t]+',' ',html.unescape(re.sub(r'</?(?:p|li|h\d|tr|dt|dd|div|section|br|td|th|label|summary|button|option)\b[^>]*>','\n',re.sub(r'(?is)<(script|style|noscript|template|svg|del)\b.*?</\1>|<!--.*?-->','',s)))).replace('\u200b','') if '<' in s else s
def plain(s):return re.sub(r'<[^>]+>','',text(s))
num=lambda x:float(x.replace(',',''))
WD='월화수목금토일'
def words(f,t,book=False):
    """글 자체를 본다: 셈, 날짜, 약속, 채우다 만 곳"""
    N=r'(\d[\d,]*(?:\.\d+)?)';U=r'\s*(?:원|개|명|장|가지|만 원|%|점|곳)?'
    for m in re.finditer(rf'(?<![\d.,/~-])(?<![÷×xX*/+−–-] )(?<![÷×*/+]){N}{U}\s*([+×xX*−–-])\s*{N}{U}\s*(?:([+×xX*−–-])\s*{N}{U}\s*)?[=＝]\s*(?:약\s*)?{N}(?![\d.,]*\s*[+×xX*/÷−–-]\s*\d)',t):
        a,o,b,o2,c,r=m.groups()
        if '약' in m[0]:continue
        try:
            f1=lambda x,o,y:x+y if o=='+' else x*y if o in '×xX*' else x-y
            if o2 and o=='+' and o2 in '×xX*':v=num(a)+num(b)*num(c)
            else:v=f1(num(a),o,num(b));v=f1(v,o2,num(c)) if o2 else v
        except ValueError:continue
        if '%' in m[0] and o in '×xX*':v/=100
        d=len(r.split('.')[1]) if '.' in r else 0
        if abs(v-num(r))>0.51*10**-d and not re.search(r'만 원|만원|억',m[0]):no(9,f,m[0]+f' (다시 셈하면 {v:g})')
    for m in re.finditer(r'공급가(?:액)?\s*:?\s*([\d,]{4,})\s*원[^\n]{0,24}?(?:부가세|세액)\s*:?\s*([\d,]{3,})\s*원[^\n]{0,24}?(?:합계|더하면|모두)\s*:?\s*([\d,]{4,})\s*원',t):
        a,b,c=map(num,m.groups())
        if abs(a+b-c)>1 or abs(a*.1-b)>1:no(9,f,m[0])
    for m in re.finditer(r'(20\d\d)\s*[년.\-/]\s*(\d{1,2})\s*[월.\-/]\s*(\d{1,2})\s*일?\.?(?:\s*\(\s*([월화수목금토일])(?:요일)?\s*\)|\s*([월화수목금토일])요일)?',t):
        y,mo,d=int(m[1]),int(m[2]),int(m[3])
        if not('년' in m[0] or '-' in m[0] or m[4] or m[5]):continue
        try:k=WD[datetime.date(y,mo,d).weekday()]
        except ValueError:
            if 1<=mo<=12 or '년' in m[0]:no(10,f,m[0]+' 은 없는 날짜')
            continue
        w=m[4] or m[5]
        if w and w!=k:no(10,f,f'{m[0]} 은 {k}요일')
    for m in re.finditer(r'(?<![가-힣])(?:TODO|FIXME|Lorem ipsum|undefined|\[object Object\]|NaN원|NaN개|null원)(?![\w-])|\{\{\s*\w+\s*\}\}|\$\{\w+\}|여기에 (?:내용|제목|본문)을 (?:입력|넣으)',t):
        x=t[max(0,m.start()-20):m.end()+20]
        if not re.search(r'프롬프트|지시문|바꿔|채워|예:|변수',t[max(0,m.start()-80):m.end()+60]):no(12,f,x)
    for m in re.finditer(r'(?<!\d)\d{6}-[1-4]\d{6}(?!\d)',t):
        if len(set(m[0][7:]))>3 and not re.match(r'(?:000000|123456)',m[0]):no(8,f,m[0][:8]+'…')
    L=[x.strip() for x in re.split(r'(?<=[.!?。])\s+|\n+',t) if len(x.strip())>=(40 if not book else 34)]
    for x,c in collections.Counter(L).items():
        if c>(3 if book else 12) and re.search(r'[.!?。]$',x) and not re.search(r'@|\d{4}$',x):no(14,f,f'{c}번: {x}')
    if book:
        for x in L:
            if re.search(r'(?:조사|연구|통계|보고서|설문)(?:에|를|의)?\s*(?:따르면|보면|결과)|\d+(?:\.\d+)?%(?:가|는|나|에 달)',x) and not re.search(r'19\d\d|20\d\d|출처|원|부|청|대학|연구소|재단|은행|협회|공사|주석|\[\d+\]|[A-Z]{3,}',x):no(101,f,x)
            if re.search(r'[“"][^”"]{12,}[”"]\s*(?:라고|고|이라고)?\s*(?:말|했|밝|강조|주장|썼|적)',x):no(102,f,x)
            if re.search(r'세계 최초|국내 최초|유일(?:한|하게)|세계에서 가장|(?:저희|우리|국회일보사|지팍스)[^.]{0,12}업계 1위|가장 많이 팔린',x):no(103,f,x)
KEY=r'AIza[0-9A-Za-z_-]{35}|sk-(?:ant-|proj-)?[A-Za-z0-9_-]{32,}|gh[pousr]_[A-Za-z0-9]{36}|xox[bap]-[0-9A-Za-z-]{20,}|-----BEGIN (?:RSA |EC )?PRIVATE KEY|(?:DL_MASTER|BANK_KEY|PAYAPP_KEY|PAYAPP_VALUE|FINLIFE_KEY|ORDER_KEY)\s*[=:]\s*[\'"][A-Za-z0-9+/=_-]{16,}|live_sk_[A-Za-z0-9]{10,}'
def loc(u):
    u=unquote(re.sub(r'^https?://(?:www\.)?gipax\.kr','',u).split('#')[0].split('?')[0])
    if not u.startswith('/'):return True
    p=u.strip('/');return not p or any(os.path.exists(R+'/'+x) for x in(p+'/index.html',p+'.html',p)) 
def page(f,s,names):
    if '<title' in s[:30000] and 'http-equiv="refresh"' not in s[:4000]:
        if not re.search(r'<title[^>]*>\s*\S',s) or not re.search(r'<meta[^>]+name="description"[^>]+content="[^"]{10,}',s) and 'noindex' not in s[:6000]:no(6,f,'title 또는 description')
    b=re.sub(r'(?is)<(script|style|template)\b.*?</\1>|<!--.*?-->','',s);base='https://www.gipax.kr/'+f.replace('index.html','')
    for u in set(re.findall(r'<(?:a|link|img|source|iframe|video|audio)\b[^>]*?\s(?:href|src)="([^"#][^"]*)"',b)):
        u=html.unescape(u)
        if re.match(r'(?:mailto|tel|sms|data|blob|javascript|intent|kakao|about)',u) or '${' in u or "'+" in u:continue
        a=urljoin(base,u)
        if re.match(r'https?://(?:www\.)?gipax\.kr(?:/|$)',a) and not loc(a):no(4,f,u)
    for m in re.finditer(r'(?is)<script[^>]+application/ld\+json[^>]*>(.*?)</script>',s):
        try:json.loads(m[1])
        except Exception as e:no(2,f,'검색용 표시: '+str(e))
    for i,c in collections.Counter(re.findall(r'\sid="([^"]+)"',re.sub(r'(?is)<svg\b.*?</svg>','',b))).items():
        if c>1:no(20,f,f'{i} {c}개')
    sys.path.insert(0,R+'/ops/top100')
    import q100
    t=plain(s)
    for x in q100.claims(t):no(11,f,x)
    words(f,t)
    if re.search(r'882-01-04477|대표\s*조광진',t):no(13,f,'앞 판매자 표시')
def over(o,w):
    """같은 주소의 화면이 전혀 다른 내용으로 바뀌었나(새 화면을 만들다 있던 홈을 덮은 일, 2027-01-03)"""
    g=lambda s:set(re.findall(r'[가-힣A-Za-z]{2,}',(re.search(r'<title[^>]*>([^<|]*)',s) or [0,''])[1]));b=lambda s:set(re.findall(r'[가-힣]{2,}',plain(s)))
    if not o or not w or 'http-equiv="refresh"' in w[:4000]:return False
    a,c,m,n=g(o),g(w),b(o),b(w);return bool(a) and not a&c and len(m)>40 and len(m&n)<len(m)*.25
def run(fs,all_=False):
    acc=re.search(r"ACCOUNT\s*=\s*['\"{][^;]*?(\d{3}-\d{4}-\d{4}-\d{2})",open(R+'/ops/bank/Order.gs',encoding='utf8').read());acc=acc and acc[1];js=[]
    for f in fs:
        p=R+'/'+f
        if not os.path.isfile(p) or f.startswith(('ops/gate/','ext/')) or not f.endswith(('.html','.js','.mjs','.json','.py','.txt','.md','.yml','.css','.gs','.xml','.webmanifest','.csv')):continue
        s=open(p,encoding='utf8',errors='replace').read()
        if re.search(r'(?m)^(?:<{7} |>{7} |={7}$)',s):no(1,f,'<<<<<<<')
        k=re.search(KEY,s)
        if k:no(7,f,k[0][:14]+'…')
        if acc and acc in s and f not in('ops/bank/Order.gs','ops/bank/server.txt','pay/index.html'):no(17,f,'계좌번호')
        if f.endswith(('.json','.webmanifest')):
            try:json.loads(s)
            except Exception as e:no(2,f,e)
        if f.endswith(('.js','.mjs')):js.append(f)
        if f.endswith(('.html','.js','.mjs','.svg')) and not f.startswith('ops/'):
            for x in GD.find(s):no(22,f,x)
        if f.endswith('.html') and not f.startswith('ops/'):page(f,s,None)
    J="const fs=require('fs'),vm=require('vm');for(const f of fs.readFileSync(0,'utf8').split('\\n').filter(Boolean)){const s=fs.readFileSync(f,'utf8');if(f.endsWith('.mjs')||/^\\s*(import|export)\\s/m.test(s))continue;try{new vm.Script(s,{filename:f})}catch(e){if(!/await is only valid|Illegal return|Unexpected token 'export'/.test(e.message))console.log(f+'|'+e.message)}}"
    for l in subprocess.run(['node','-e',J],input='\n'.join(js),cwd=R,capture_output=True,text=True).stdout.splitlines():f,w=l.split('|',1);no(3,f,w)
def book(p):
    s=subprocess.run(['pandoc','-t','plain','--wrap=none',p],capture_output=True,text=True).stdout if p.endswith('.docx') else open(p,encoding='utf8',errors='replace').read()
    t=plain(s);f=os.path.basename(p);words(f,t,True)
    import importlib;sys.path.insert(0,R+'/ops/top100');q=importlib.import_module('q100')
    for x in q.claims(t):
        if not re.search(r'1위(?:라고|인지|가 너무)',x):no(11,f,x)
    c=[int(x) for x in re.findall(r'(?m)^\s*#*\s*제?\s*(\d{1,2})\s*장(?:[.:\s]|$)',t)];c=list(dict.fromkeys(c))
    if c and sorted(c)!=list(range(min(c),min(c)+len(c))):no(12,f,f'장 번호가 이어지지 않음 {c}')
    return len(t)
sys.path.insert(0,R+'/ops/shield');import guard as GD
def main():
    a=sys.argv[1:];t0=datetime.datetime.now()
    if '--book' in a:
        for p in a[a.index('--book')+1:]:print(os.path.basename(p),f'{book(p):,}자')
        n='책'
    elif '--all' in a:fs=git('ls-files').splitlines();n=f'모든 파일 {len(fs):,}';run(fs,True)
    else:
        up=git('merge-base','HEAD','origin/main').strip() or 'HEAD~1'
        st=[l.split('\t') for l in git('diff','--name-status','--no-renames',up).splitlines()];fs=[x[1] for x in st if x[0]!='D']+git('ls-files','-o','--exclude-standard').splitlines();de=[x[1] for x in st if x[0]=='D'];n=f'바뀐 파일 {len(fs):,}, 지운 파일 {len(de):,}';run(fs)
        if len(de)>300:no(15,'.',f'{len(de)}개')
        for f in de:
            if f.endswith(('.html','.js','.css','.png','.jpg','.webp','.svg','.mp4','.mp3','.json')):
                k=('/'+f).replace('/index.html','/');r=git('grep','-lF','-e',f'"{k}"','-e',f"'{k}'",'--','*.html','*.js','*.json').split()
                if r:no(5,r[0],k)
        for l in git('diff','--numstat',up,'--','*.html').splitlines():
            p,m,f=l.split('\t')
            if f in de or not m.isdigit():continue
            o=git('show',f'{up}:{f}');w=open(R+'/'+f,encoding='utf8',errors='replace').read() if os.path.isfile(R+'/'+f) else ''
            x,y=len(plain(o)),len(plain(w))
            if over(o,w):no(21,f,(re.search(r'<title[^>]*>([^<]*)',o) or [0,''])[1])
            if x>1500 and y<x*.5:no(16,f,f'{x:,}자에서 {y:,}자로')
        ch=' '.join(fs)
        if re.search(r'pay/|200/find\.json|ops/(?:ladder|pricing)/',ch):
            r=subprocess.run(['python3','ops/pricing/check.py'],cwd=R,capture_output=True,text=True).stdout
            if '틀린 것 0' not in r:no(18,'ops/pricing',r[-150:])
        for k,c in(('ops/hanpan/',['node','ops/hanpan/test.js']),('ops/pan/',['node','ops/pan/test.js']),('ops/bank/',['node','ops/bank/test.mjs']),('ops/govkit/',['node','ops/govkit/test.js']),('usedmachine/',['node','ops/usedmachine/test.js'])):
            if k in ch:
                r=subprocess.run(c,cwd=R,capture_output=True,text=True)
                if r.returncode:no(19,k,(r.stdout+r.stderr)[-150:])
    C=collections.Counter(x[0] for x in bad)
    for k in sorted(C):
        print(f'\n{k}. {NAME[k]}: {C[k]}곳')
        for _,f,w in [x for x in bad if x[0]==k][:400 if '-v' in a else 8]:print('   ',f,'|',w)
    L=collections.Counter(x[0] for x in look)
    for k in sorted(L):
        print(f'\n사람이 볼 것. {LOOK[k]}: {L[k]}곳')
        for _,f,w in [x for x in look if x[0]==k][:400 if '-v' in a else 5]:print('   ',w)
    print(f'\n크로스체크 문: {n}, 스물두 가지 확인, 틀림 {len(bad)}, 사람이 볼 것 {len(look)}, {(datetime.datetime.now()-t0).seconds}초')
    if bad:print('틀린 곳을 고친 뒤 다시 올리세요. 맞는 글이면 ops/gate/ok.txt 에 까닭을 적으세요.');sys.exit(1)
if __name__=='__main__':main()
