#!/usr/bin/env python3
"""지난 하루에 바뀐 화면만 골라 IndexNow 로 알린다(빙, 네이버, 얀덱스가 함께 쓴다. 챗GPT 검색과 코파일럿은 빙 색인을 본다).
한 번에 10,000건까지. 바뀌지 않은 화면은 보내지 않는다. 결과는 today.json. 쓰는 법: python3 ops/onto/ping.py [시간=26] [--dry]"""
import json,os,re,subprocess,sys,urllib.request,datetime
A=os.path.dirname(os.path.abspath(__file__));R=os.path.dirname(os.path.dirname(A));K='78c3124981b88eb812880ecdc18b00d2';W='https://www.gipax.kr'
h=next((a for a in sys.argv[1:] if a.isdigit()),'26')
f=subprocess.run(['git','-c','core.quotepath=off','log',f'--since={h} hours ago','--name-only','--pretty=format:','--diff-filter=AMR'],cwd=R,capture_output=True,text=True).stdout.split('\n')
sm=set(re.findall(r'<loc>([^<]+)',open(R+'/sitemap.xml',encoding='utf8').read()));first=re.findall(r'<loc>([^<]+)',open(R+'/sitemap-first.xml',encoding='utf8').read());U=[]
for x in dict.fromkeys(f):
    if not x.endswith('.html') or x.startswith('ops/'):continue
    u=W+'/'+(x[:-10] if x.endswith('index.html') else x)
    if u in sm or u.rstrip('/') in sm:U.append(u)
U=sorted(set(U),key=lambda u:(u not in first,len(u)))[:9990]+[W+'/llms.txt'];st='시험'
if '--dry' not in sys.argv:
    try:
        q=urllib.request.Request('https://api.indexnow.org/indexnow',data=json.dumps({'host':'www.gipax.kr','key':K,'keyLocation':f'{W}/{K}.txt','urlList':U}).encode(),headers={'Content-Type':'application/json; charset=utf-8','User-Agent':'GIP-IndexNow/1.0'},method='POST')
        with urllib.request.urlopen(q,timeout=60) as r:st=str(r.status)
    except urllib.error.HTTPError as e:st='오류 '+str(e.code)
    except Exception as e:st='오류 '+type(e).__name__
    p=A+'/today.json';L=json.load(open(p,encoding='utf8')) if os.path.isfile(p) else []
    L.append({'at':datetime.datetime.now(datetime.timezone(datetime.timedelta(hours=9))).strftime('%Y-%m-%d %H:%M'),'urls':len(U),'res':st});json.dump(L[-120:],open(p,'w',encoding='utf8'),ensure_ascii=False,indent=0)
print('알린 화면',len(U),st,U[:3])
