"""150개국과 55개 말(2026-12-31 대표 지시: 48개국 → 100개국, 2027-01-02 대표 지시: 개발도상국 50곳을 더해 150개국). 나라 자료는 c52.txt, 말과 나라 짝은 c100.txt, 안내 원고는 intro.txt, 음성은 voice.py, 국기는 flags.py, 화면 움직임은 world.js."""
import os,json,more
A=os.path.dirname(os.path.abspath(__file__));R=os.path.dirname(os.path.dirname(A))
ln=lambda f:[l.split('|') for l in open(A+'/'+f,encoding='utf8').read().splitlines() if l and l[0]!='#']
C52={x[0]:(x[1],x[2],x[3],float(x[4]),float(x[5])) for x in ln('c52.txt')}
LG={c:l for l,cs in ln('c100.txt') for c in cs.split()}
ORDER=list(more.LL)+list(more.NX)+list(C52)
assert len(ORDER)==150==len(set(ORDER)) and set(ORDER)==set(LG),set(ORDER)^set(LG)
XY=lambda k:(k%10*100/9,k//10*100/14)  # 국기 한 장은 가로 10, 세로 15칸
fl=lambda c:'background-position:%.2f%% %.2f%%'%XY(ORDER.index(c))
# 맨 위 24개 말: [말, 대표 나라]
TOP=[('ko','kr'),('en','us'),('ja','jp'),('zh-CN','cn'),('zh-TW','tw'),('vi','vn'),('th','th'),('id','id'),('ms','my'),('fil','ph'),('hi','in'),('bn','bd'),('ar','sa'),('tr','tr'),('de','de'),('fr','fr'),('it','it'),('es','es'),('pt','br'),('nl','nl'),('pl','pl'),('sv','se'),('el','gr'),('uk','ua')]
assert len(TOP)==24 and all(LG[c]==l for l,c in TOP)
# 지도 가까이 보기: [이름, 영어, 서, 남, 동, 북]
REG=[('세계','World',None),('아시아','Asia',(60,-12,150,54)),('유럽','Europe',(-25,34,45,66)),('아프리카','Africa',(-26,-42,60,24)),('중동','Middle East',(26,10,66,44)),('아메리카','Americas',(-128,-57,-32,62)),('태평양','Pacific',(112,-48,179.5,6))]
def intro():
    import re,io;d={};k=None
    for l in open(A+'/intro.txt',encoding='utf8').read().splitlines():
        if l.startswith('@'):h=l[1:].split('|');k=h[0];d[k]=dict(n=h[1],u=h[2:],s=[])
        elif l and l[0]!='#':d[k]['s'].append(l)
    return d
def write():
    """말마다 total/say/말.json: n 이름, u 단추 셋, s 문장 아홉, t 문장이 시작하는 때(녹음이 있을 때만)"""
    D=intro();O=R+'/total/say/';T=json.load(open(A+'/say.json')) if os.path.exists(A+'/say.json') else {}
    assert set(D)==set(LG.values()),set(D)^set(LG.values())
    for l,x in D.items():
        if l in T and os.path.exists(O+l+'.mp3'):x['t']=T[l]
        json.dump(x,open(O+l+'.json','w',encoding='utf8'),ensure_ascii=False,separators=(',',':'))
    return {l:x['n'] for l,x in D.items()}
def native():
    """나라 이름을 그 나라 말로. 손님 기기에 그 말 자료가 없을 때도 나오게 미리 뽑아 native.json 에 둔다(나라를 더하면 지우고 다시)"""
    import subprocess;f=A+'/native.json'
    if not os.path.exists(f):
        t=subprocess.run(['node','-e','const L='+json.dumps(LG)+';const o={};for(const c in L)o[c]=new Intl.DisplayNames([L[c]],{type:"region"}).of(c.toUpperCase());console.log(JSON.stringify(o))'],capture_output=True,text=True,check=True).stdout;open(f,'w',encoding='utf8').write(t)
    return json.load(open(f,encoding='utf8'))
