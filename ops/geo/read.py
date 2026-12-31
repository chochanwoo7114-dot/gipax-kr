#!/usr/bin/env python3
"""AI와 검색이 읽는 화면 정보 채우기. 2026-12-30 대표 지시(비슷한 업체의 강점을 우리 홈에 적용).
홈 200곳과 묶음 안내 화면에 (1) 화면 이름표와 고친 날 (2) 길 안내 (3) 화면에 보이는 묻고 답하기를 넣는다.
고친 날은 보이는 글이 정말 바뀐 날만 바뀐다(seen.json 에 글의 지문을 둔다). 숨긴 글이나 지어낸 질문은 넣지 않는다.
쓰는 법: python3 ops/geo/read.py   org.py 다음에 돌린다."""
import re,json,sys,os,hashlib,datetime,html
from bs4 import BeautifulSoup
d=os.path.dirname(os.path.abspath(__file__));sys.path.insert(0,d+'/../top100');import q100
R=os.path.dirname(os.path.dirname(d));S=d+'/seen.json';seen=json.load(open(S)) if os.path.exists(S) else {}
day=(datetime.datetime.now(datetime.timezone.utc)+datetime.timedelta(hours=9)).date().isoformat()
src=open(R+'/200/index.html',encoding='utf8').read();H=json.loads(re.search(r'\bH=(\[\[.*?\]\])[;,\n]',src,re.S)[1])
U={};lm=dict(re.findall(r'<loc>(.*?)</loc>\s*<lastmod>(\d{4}-\d\d-\d\d)',open(R+'/sitemap.xml',encoding='utf8').read()))
for h in H:U.setdefault(h[3].split('#')[0].split('?')[0],h[0])
for r,f,_ in q100.pages():
    u=q100.url_of(r,f)
    if '/goods/' in u or u.rstrip('/').endswith(('/aimarketing','/aianswer','/jangrye','/total')):U.setdefault(u,None)
T=re.compile(r'\n?<script type="application/ld\+json" data-read="1">.*?</script>',re.S)
C=dict(화면=0,고침=0,묻고답하기=0,길안내=0,날짜바뀜=0,못찾음=0)
def clean(x):return re.sub(r'\s+',' ',x.get_text(' ',strip=True)).strip()
for u,name in U.items():
    p=q100.loc(u)
    if not p or '/ext/stockdojo' in p or not p.endswith('.html'):C['못찾음']+=1;continue
    raw=open(p,encoding='utf8',errors='surrogateescape').read();s=T.sub('',raw)
    if 'http-equiv="refresh"' in s or '</head>' not in s:continue
    C['화면']+=1;can=re.search(r'rel="canonical" href="([^"]+)"',s);url=can[1] if can else u
    body=re.sub(r'(?is)<head.*?</head>','',s);h=hashlib.sha1(re.sub(r'\d','',q100.text(body)).encode('utf8','ignore')).hexdigest()[:12]   # 날마다 바뀌는 숫자는 뺀다
    o=seen.get(url)
    if not o:seen[url]=o=[h,min(lm.get(url,day),day)]
    elif o[0]!=h:o[:]=[h,day];C['날짜바뀜']+=1
    t=html.unescape(re.search(r'<title>(.*?)</title>',s,re.S)[1]).strip();ld=' '.join(re.findall(r'(?s)<script[^>]*ld\+json[^>]*>(.*?)</script>',s));n=name or re.split(r'\s*[|·:]\s*',t)[0]
    me={"@type":"WebPage","@id":url+"#page","url":url,"name":t,"inLanguage":(re.search(r'<html[^>]*lang="([^"]+)"',s) or [0,'ko'])[1],"dateModified":o[1]}
    g=[me];root='https://www.gipax.kr/'
    if 'BreadcrumbList' not in ld and url!=root:
        L=[('지팍스 오르빗',root)]+([('상품 안내',root+'goods/')] if '/goods/' in url and not url.endswith('/goods/') else [])+[(n,url)]
        g.append({"@type":"BreadcrumbList","@id":url+"#path","itemListElement":[{"@type":"ListItem","position":i+1,"name":a,"item":b} for i,(a,b) in enumerate(L)]});me["breadcrumb"]={"@id":url+"#path"};C['길안내']+=1
    if 'FAQPage' not in ld and '<details' in s:
        B=BeautifulSoup(s,'html.parser');Q=[]
        for x in B.select('details'):
            m=x.find('summary',recursive=False)
            if not m or x.find('details') or x.find(['input','select','button','table']) or x.find_parent(attrs={'hidden':True}):continue
            q=clean(m);sec=x.find_parent(['section','div'],id=re.compile('faq|qna|^qa|^fq')) ;hd=x.find_previous(['h2','h3']);ok=sec or (hd and re.search(r'자주 묻|묻고 답|많이 묻|궁금|FAQ|Q ?& ?A',clean(hd)))
            m.extract();a=clean(x)
            if ok and 5<len(q)<160 and 15<len(a)<1200:Q.append((q,a))
        if len(Q)>=2:g.append({"@type":"FAQPage","@id":url+"#faq","mainEntity":[{"@type":"Question","name":q,"acceptedAnswer":{"@type":"Answer","text":a}} for q,a in Q[:20]]});C['묻고답하기']+=1
    z=s.replace('</head>','\n<script type="application/ld+json" data-read="1">'+json.dumps({"@context":"https://schema.org","@graph":g},ensure_ascii=False,separators=(',',':')).replace('</','<\\/')+'</script></head>',1)
    if z!=raw:C['고침']+=1;open(p,'w',encoding='utf8',errors='surrogateescape').write(z)
json.dump(seen,open(S,'w'),ensure_ascii=False,indent=0,sort_keys=True);print(C)
