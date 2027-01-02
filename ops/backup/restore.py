#!/usr/bin/env python3
"""백업에서 홈과 앱을 되살린다. 깃허브 공개 백업이나 내 컴퓨터의 백업 폴더에서 읽는다.
python3 restore.py 2027-01-03 되살릴폴더 [저장소이름…] [--from 내컴퓨터백업폴더] [--bare]
날짜 대신 last 를 쓰면 가장 새 백업. 되살린 뒤 파일 지문(tree)이 백업할 때와 같은지 견준다."""
import sys,os,json,urllib.request,hashlib,subprocess,re,shutil
a=sys.argv[1:];bare='--bare' in a;src=None
if '--from' in a:i=a.index('--from');src=a[i+1];del a[i:i+2]
a=[x for x in a if x!='--bare'];day,to,only=a[0],os.path.abspath(a[1]),a[2:];API='https://api.github.com/repos/chochanwoo7114-dot/gipax-kr/releases'
def get(u):
    q=urllib.request.Request(u,headers={'User-Agent':'gip-restore',**({'Authorization':'Bearer '+os.environ['GH_TOKEN']} if os.environ.get('GH_TOKEN') and 'api.github.com' in u else {})});return urllib.request.urlopen(q,timeout=900)
if src:T={d:{f:os.path.join(src,d,f) for f in os.listdir(os.path.join(src,d))} for d in os.listdir(src) if re.match(r'backup-\d{4}-\d\d-\d\d-(full|day)$',d)}
else:
    T={};p=1
    while True:
        r=json.load(get(f'{API}?per_page=100&page={p}'));T.update({x['tag_name']:{s['name']:s['browser_download_url'] for s in x['assets']} for x in r if x['tag_name'].startswith('backup-')});p+=1
        if len(r)<100:break
T={k:v for k,v in T.items() if 'manifest.json' in v};k=sorted(t for t in T if day=='last' or t[7:17]==day);assert k,('그날의 백업이 없다',sorted(T)[-9:])
k=sorted(k,key=lambda t:(t[7:17],t.endswith('full')))[-1];os.makedirs(to,exist_ok=True);tmp=to+'/.묶음';os.makedirs(tmp,exist_ok=True)
def man(t):
    u=T[t]['manifest.json'];return json.load(open(u,encoding='utf8') if src else get(u))
def take(t,x):
    f=tmp+'/'+x['bundle'];h=hashlib.sha256()
    with (open(T[t][x['bundle']],'rb') if src else get(T[t][x['bundle']])) as r,open(f,'wb') as w:
        for b in iter(lambda:r.read(1<<20),b''):h.update(b);w.write(b)
    assert h.hexdigest()==x['sha256'],('받은 파일이 깨졌다',x['bundle']);return f
g=lambda *c:subprocess.run(['git',*c],check=True,capture_output=True,text=True).stdout.strip()
M=man(k);B=man(f'backup-{M["base"]}-full') if M['base'] else None;ok=0;bad=[]
for n,x in M['repos'].items():
    if only and n not in only:continue
    try:
        d=to+'/'+n;shutil.rmtree(d,ignore_errors=True);whole=M['kind']=='full' or x['bundle'] and '.whole.' in x['bundle'] or n not in B['repos'];f=take(k,x) if whole else take(f'backup-{M["base"]}-full',B['repos'][n])
        g('clone','-q',*(['--bare'] if bare else []),'-b',x['branch'],f,d)
        if not whole and x['bundle']:f2=take(k,x);g('-C',d,'fetch','-q',f2,x['branch']);g('-C',d,*(['update-ref','refs/heads/'+x['branch'],'FETCH_HEAD'] if bare else ['reset','-q','--hard','FETCH_HEAD']))
        assert g('-C',d,'rev-parse','HEAD')==x['head'] and g('-C',d,'rev-parse','HEAD^{tree}')==x['tree'],'지문이 다르다'
        assert len(g('-C',d,'ls-tree','-r','--name-only','HEAD').split('\n'))==x['files'],'파일 수가 다르다';g('-C',d,'fsck','--connectivity-only')
        ok+=1
    except Exception as e:bad.append((n,str(e)[:200]))
    for f in os.listdir(tmp):os.remove(tmp+'/'+f)
os.rmdir(tmp);print('되살림',k,'저장소',ok,'틀림',len(bad),bad);sys.exit(bool(bad))
