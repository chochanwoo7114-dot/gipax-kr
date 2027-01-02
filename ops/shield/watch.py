#!/usr/bin/env python3
"""우리 시스템 지킴이(2027-01-02 대표 지시: 해킹 방어 강화). 하루 네 번 shield.yml 이 돌린다. 틀리면 1 로 끝나고 메일로 알린다.
1 모든 홈이 함께 부르는 프로그램과 주문 화면이 저장소와 같은가(몰래 바뀌었나)  2 도메인의 이름 서버와 주소가 바뀌었나(가로채기)  3 모르는 사람이 올린 것이 있나  4 자동 작업이 남의 프로그램을 번호로 묶어 부르나  5 열쇠가 저장소에 올라왔나
처음 보는 도메인 값은 dns.json 에 적고, 그 뒤로 달라지면 알린다. 우리가 옮긴 것이 맞으면 dns.json 의 그 줄을 지우면 새로 적힌다."""
import os,sys,json,hashlib,re,subprocess,time,urllib.request,urllib.parse,glob
H=os.path.dirname(os.path.abspath(__file__));R=os.path.dirname(os.path.dirname(H));os.chdir(R);B=os.path.dirname(R);bad=[]
def get(u,n=3):
    for i in range(n):
        try:return urllib.request.urlopen(urllib.request.Request(u,headers={'User-Agent':'gip-shield'}),timeout=25).read()
        except Exception as e:x=e;time.sleep(5*(i+1))
    raise x
h=lambda b:hashlib.sha256(b).hexdigest()
def same(L):
    o=[]
    for u,f in L:
        try:
            if h(get(u+'?s='+str(int(time.time()))))!=h(open(f,'rb').read()):o.append((u,f))
        except Exception as e:bad.append(f'열리지 않음 {u} {str(e)[:60]}')
    return o
T=[('https://baroapp.kr/shared/'+os.path.basename(f),f) for f in sorted(glob.glob(B+'/baroapp-kr/shared/*.js'))]+[('https://www.gipax.kr/'+f,f) for f in('pay/index.html','pay/products.js','pay/gpx-home.js','pay/gpx-dl.js','pay/bank/index.html','pay/bank/a.js','pay/get/index.html','pay/owner/index.html','pay/owner/a.js','pay/owner/phone/a.js')]
assert len(T)>12,'볼 프로그램이 모자란다'
d=same(T)
if d:  # 방금 올린 것이 아직 퍼지지 않았을 수 있다: 저장소를 새로 받고 12분 뒤 다시 본다
    if '--now' not in sys.argv:time.sleep(720)
    for r in(R,B+'/baroapp-kr'):subprocess.run(['git','-C',r,'pull','-q'],check=False)
    d=same(d)
bad+=[f'저장소와 다른 파일이 열린다 {u}' for u,_ in d]
p=H+'/dns.json';K=json.load(open(p)) if os.path.exists(p) else {};N=0
D=sorted({x.split('|')[4] for x in open('ops/holding/domains.txt',encoding='utf8').read().splitlines() if x and x[0]!='#' and x.count('|')>=5 and x.split('|')[4]}|{'gipax.kr','baroapp.kr'})
D=[x for x in D if re.fullmatch(r'[\w.-]+\.\w+',x)]
for x in D:
    try:
        v={t:sorted(a['data'].lower() for a in json.loads(get(f'https://dns.google/resolve?name={urllib.parse.quote(x)}&type={t}')).get('Answer',[]) if a['type']==c) for t,c in(('NS',2),('A',1))}
    except Exception as e:bad.append(f'도메인을 묻지 못함 {x}');continue
    if x not in K:K[x]=v;N+=1
    elif not v['A'] or any(set(v[t])-set(K[x][t]) for t in v):bad.append(f'도메인 값이 바뀜 {x}: {K[x]} 에서 {v}')
if N:json.dump(K,open(p,'w'),ensure_ascii=False,indent=0,sort_keys=True)
OK=set(open(H+'/who.txt').read().split())
for r in(R,B+'/baroapp-kr'):
    for l in subprocess.run(['git','-C',r,'log','--since=2 days ago','--format=%h %ae'],capture_output=True,text=True).stdout.splitlines():
        if l.split(' ')[1] not in OK:bad.append(f'모르는 사람이 올림 {os.path.basename(r)} {l.split(" ")[0]}')
    for f in glob.glob(r+'/.github/workflows/*.yml'):
        for m in re.finditer(r'uses: *([\w./-]+@(?![0-9a-f]{40})\S+)',open(f,encoding='utf8').read()):bad.append(f'번호로 묶지 않은 프로그램 {os.path.basename(f)} {m[1]}')
    q=subprocess.run(['git','-C',r,'grep','-lIE',r'AKIA[0-9A-Z]{16}|gh[pousr]_[A-Za-z0-9]{36}|github_pat_[A-Za-z0-9_]{40}|live_sk_[A-Za-z0-9]{16}|AIza[0-9A-Za-z_-]{35}|sk-(ant|proj)-[A-Za-z0-9_-]{32}|BEGIN [A-Z ]*PRIVATE KEY-----.?[A-Za-z0-9+/]{30}','--','.',':!notice/ocr',':!ops/gate'],capture_output=True,text=True).stdout.split()
    bad+=[f'열쇠로 보이는 글자 {os.path.basename(r)}/{f}' for f in q]
print('본 파일',len(T),'도메인',len(D),'새로 적음',N,'틀림',len(bad));[print('-',x) for x in bad];sys.exit(bool(bad))
