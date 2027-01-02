#!/usr/bin/env python3
"""홈과 앱 전체 백업(2027-01-03 대표 지시). 날마다 backup.yml 이 돌린다. 저장소를 모두 찾아(새로 생긴 것도 저절로) 통째로 묶고, 묶은 것을 다시 내려받아 풀어 보고, 원본과 같을 때만 백업으로 남긴다.
이레마다 전체 묶음(full), 그사이에는 전체 묶음 뒤로 바뀐 것(day). 되살리기는 restore.py. 지난 기록이 사라졌거나 파일이 갑자기 줄면 옛 백업을 지우지 않고 알린다."""
import os,sys,json,subprocess,hashlib,datetime,shutil,tempfile
O=os.environ.get('GITHUB_REPOSITORY_OWNER','chochanwoo7114-dot');H=O+'/gipax-kr';W=os.path.abspath(sys.argv[1] if len(sys.argv)>1 else 'bk');DRY='--dry' in sys.argv;os.makedirs(W,exist_ok=True)
def sh(*a,**k):
    r=subprocess.run(a,capture_output=True,text=True,**k)
    if r.returncode:raise SystemExit(f'멈춤 {" ".join(a)[:160]}: {r.stderr[-400:]}')
    return r.stdout.strip()
git=lambda d,*a:sh('git','-C',d,*a)
def sha(f):
    h=hashlib.sha256()
    with open(f,'rb') as x:
        for b in iter(lambda:x.read(1<<22),b''):h.update(b)
    return h.hexdigest()
now=datetime.datetime.now(datetime.timezone(datetime.timedelta(hours=9)));day=now.strftime('%Y-%m-%d')
RS=json.loads(sh('gh','api','--paginate','--slurp',f'users/{O}/repos?per_page=100'));RS=sorted({r['name'] for p in RS for r in p if not r['fork'] and r['size']})
assert len(RS)>=20,('저장소가 너무 적다',RS)
RL=[r for p in json.loads(sh('gh','api','--paginate','--slurp',f'repos/{H}/releases?per_page=100')) for r in p if r['tag_name'].startswith('backup-')]
def man(r):
    d=tempfile.mkdtemp();sh('gh','release','download',r['tag_name'],'-R',H,'-p','manifest.json','-D',d);return json.load(open(d+'/manifest.json'))
fulls=sorted((r for r in RL if r['tag_name'].endswith('-full')),key=lambda r:r['tag_name']);last=man(fulls[-1]) if fulls else None
full=not last or (now.date()-datetime.date.fromisoformat(last['day'])).days>=7 or '--full' in sys.argv
prev=man(sorted(RL,key=lambda r:r['created_at'])[-1]) if RL else None;warn=[];M={'day':day,'kind':'full' if full else 'day','base':None if full else last['day'],'at':now.isoformat()[:16],'repos':{}}
OUT=W+'/out';shutil.rmtree(OUT,ignore_errors=True);os.makedirs(OUT)
for n in RS:
    d=f'{W}/{n}.git'
    if not os.path.isdir(d):sh('git','clone','-q','--mirror',f'https://github.com/{O}/{n}',d)
    if not git(d,'for-each-ref','refs/heads'):continue
    b=os.path.basename(git(d,'symbolic-ref','HEAD'));h=git(d,'rev-parse',b);x={'branch':b,'head':h,'tree':git(d,'rev-parse',h+'^{tree}'),'files':len(git(d,'ls-tree','-r','--name-only',h).split('\n')),'bundle':None}
    l=(last or {'repos':{}})['repos'].get(n);f=f'{n}.{M["kind"]}.bundle'
    if full or not l:git(d,'bundle','create',f'{OUT}/{f}','--branches','--tags');x['bundle']=f
    elif l['head']!=h:
        if subprocess.run(['git','-C',d,'merge-base','--is-ancestor',l['head'],h]).returncode:warn.append(f'{n}: 지난 백업 뒤의 기록이 지워지거나 바뀌었다');f=f'{n}.whole.bundle';git(d,'bundle','create',f'{OUT}/{f}','--branches','--tags')
        else:git(d,'bundle','create',f'{OUT}/{f}',f'{l["head"]}..{b}')
        x['bundle']=f
    if x['bundle']:
        s=os.path.getsize(f'{OUT}/{f}');assert s<1.95e9,f'{n} 묶음이 2GB에 가깝다. 나눠야 한다';x.update(size=s,sha256=sha(f'{OUT}/{f}'))
    M['repos'][n]=x
    p=(prev or {'repos':{}})['repos'].get(n)
    if p and x['files']<p['files']-max(50,p['files']*.1):warn.append(f'{n}: 파일이 {p["files"]}개에서 {x["files"]}개로 줄었다')
for n in (prev or {'repos':{}})['repos']:
    if n not in M['repos']:warn.append(f'{n}: 저장소가 사라졌다')
M['files']=sum(x['files'] for x in M['repos'].values());M['warn']=warn;json.dump(M,open(OUT+'/manifest.json','w'),ensure_ascii=False,indent=1)
shutil.copy(os.path.dirname(os.path.abspath(__file__))+'/restore.py',OUT)
print(M['kind'],'저장소',len(M['repos']),'파일',M['files'],'크기',round(sum(x.get('size',0) for x in M['repos'].values())/1e6),'MB')
tag=f'backup-{day}-{M["kind"]}'
if DRY:print('시험만',tag,warn);sys.exit()
subprocess.run(['gh','release','delete',tag,'-R',H,'-y','--cleanup-tag'],capture_output=True)
sh('gh','release','create',tag,'-R',H,'--prerelease','--latest=false','--target',M['repos']['gipax-kr']['head'],'-t',f'홈과 앱 전체 백업 {day} '+('(전체)' if full else '(바뀐 것)'),'-n',f'저장소 {len(M["repos"])}곳, 파일 {M["files"]}개. 되살리는 법: python3 restore.py {day} 폴더',*[OUT+'/'+f for f in sorted(os.listdir(OUT))])
for n in M['repos']:shutil.rmtree(f'{W}/{n}.git',ignore_errors=True)  # 원본 없이 백업만으로 되살려 본다
T=W+'/try';shutil.rmtree(T,ignore_errors=True);r=subprocess.run([sys.executable,os.path.dirname(os.path.abspath(__file__))+'/restore.py',day,T,'--bare'],text=True)
if r.returncode:
    sh('gh','release','edit',tag,'-R',H,'-t',f'쓰지 마세요: 되살리기 시험 실패 {day}');sys.exit('되살리기 시험 실패')
if not warn:  # 정리: 전체 묶음 넷과 달마다 첫 묶음 여섯, 바뀐 것 묶음은 35일
    keep=[f['tag_name'] for f in fulls[-4:]]+[tag];mo={}
    for f in fulls:mo.setdefault(f['tag_name'][7:14],f['tag_name'])
    keep+=[mo[k] for k in sorted(mo)[-6:]]
    for r in RL:
        t=r['tag_name']
        if t in keep or t.endswith('-day') and t[7:17]>=(now-datetime.timedelta(days=35)).strftime('%Y-%m-%d'):continue
        subprocess.run(['gh','release','delete',t,'-R',H,'-y','--cleanup-tag'])
print('백업 끝. 되살리기 시험 통과');[print('- 살펴볼 것',w) for w in warn];sys.exit(bool(warn))
