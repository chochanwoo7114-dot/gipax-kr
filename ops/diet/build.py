#!/usr/bin/env python3
"""구글에 먼저 읽힐 화면만 사이트맵에 남긴다. 2027-01-02 대표 지시(시스템 전체 점검).
까닭: 알린 화면 4,771장 가운데 2,944장을 구글이 '발견했지만 읽지 않음'으로 두었고, 3,259장은 서로 겹치지 않는 글이 거의 없었다.
하는 일: 다섯 낱말 묶음 가운데 다른 화면에 없는 것이 60개가 안 되는 화면의 주소를 sitemap.xml 에서 sitemap-rest.xml 로 옮긴다.
화면과 주소는 그대로 열린다. sitemap-rest.xml 은 robots.txt 에 적지 않는다(우리 검사 프로그램만 본다).
글을 더해 60개가 넘으면 다음번에 저절로 돌아온다. 쓰는 법: python3 ops/diet/build.py [--dry]"""
import re,os,sys,html,collections
R=os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))));W='https://www.gipax.kr/';MIN=60
rd=lambda p:open(R+'/'+p,encoding='utf8',errors='ignore').read() if os.path.isfile(R+'/'+p) else ''
EN=lambda s:{re.search(r'<loc>\s*(.*?)\s*</loc>',x)[1]:x for x in re.findall(r'<url>.*?</url>',s,re.S)}
main,rest=rd('sitemap.xml'),rd('sitemap-rest.xml');A={**EN(rest),**EN(main)};first=set(EN(rd('sitemap-first.xml')))
def words(u):
    u=html.unescape(u.replace(W,'')).strip('/');p=next((x for x in((u+'/index.html').lstrip('/'),u+'.html',u) if os.path.isfile(R+'/'+x)),None)
    if not p:return None
    s=re.sub(r'(?s)<(script|style|nav|footer|header|svg|noscript)\b.*?</\1>',' ',rd(p))
    return html.unescape(re.sub(r'<[^>]+>',' ',s)).split()
from urllib.parse import unquote
S={};gone=[]
for u in A:
    w=words(unquote(u))
    if w is None:gone.append(u);continue
    S[u]={' '.join(w[i:i+5]) for i in range(len(w)-4)}
C=collections.Counter(x for v in S.values() for x in v)
keep=[u for u in A if u in S and (u in first or u.replace(W,'').strip('/').count('/')==0 or sum(C[x]<=2 for x in S[u])>=MIN)]
out=[u for u in A if u in S and u not in set(keep)]
H=lambda t:'<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'+''.join(re.sub(r'\s*\n\s*','',A[u])+'\n' for u in t)+'</urlset>\n'
print('남김',len(keep),'뒤로 옮김',len(out),'파일이 없는 주소',len(gone),gone[:3])
if '--dry' not in sys.argv:
    for n,t in(('sitemap.xml',keep),('sitemap-rest.xml',out)):
        if H(t)!=rd(n):open(R+'/'+n,'w',encoding='utf8').write(H(t))
