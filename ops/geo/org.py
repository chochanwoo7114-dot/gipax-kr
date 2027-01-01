#!/usr/bin/env python3
"""AI와 검색이 읽는 회사 정보를 한 이름으로 맞춘다. 2026-12-30 대표 지시(강점 적용: 이름은 어디서나 같게).
쓰는 법: python3 ops/geo/org.py [--check]   누가 운영하는지는 바꾸지 않고 같은 회사의 다른 표기만 맞춘다. 화면에 보이는 글은 건드리지 않는다."""
import re,json,sys,os
d=os.path.dirname(os.path.abspath(__file__));sys.path.insert(0,d+'/../top100');import q100
G={'@id':'https://www.gipax.kr/#org','name':'지팍스(GIPAX)','url':'https://www.gipax.kr/','alternateName':['지팍스','GIPAX','지팍스 오르빗','GIPAX ORBIT'],'legalName':'국회일보사'}  # 2027-01-01: 브랜드는 지팍스, 운영과 판매는 국회일보사
A={'@id':'https://globalinvestpartner.com/#assembly','name':'국회일보사','alternateName':['Assembly Daily News']}
P={'@id':'https://globalinvestpartner.com/#gip','name':'GIP(Global Invest Partner)','url':'https://globalinvestpartner.com/'}
N={'지팍스':G,'지팍스(GIPAX)':G,'GIPAX (지팍스)':G,'GIPAX(지팍스)':G,'GIPAX':G,'국회일보사':A,'국회일보사(Assembly Daily News)':A,'GIP Global Invest Partner':P,'GIP(Global Invest Partner)':P,'GIP (Global Invest Partner)':P}
def walk(o):
    n=0
    if isinstance(o,dict):
        if o.get('@type')=='Organization' and o.get('name') in N and (o.get('@id') or '').split('#')[-1] in('','org','assembly','gip'):
            for k,v in N[o['name']].items():
                if o.get(k)!=v:o[k]=v;n=1
        for v in o.values():n+=walk(v)
    elif isinstance(o,list):
        for v in o:n+=walk(v)
    return n
def one(m):
    try:j=json.loads(m[2])
    except Exception:return m[0]
    return m[1]+json.dumps(j,ensure_ascii=False,separators=(',',':')).replace('</','<\\/')+m[3] if walk(j) else m[0]
c=t=0
for r,f,_ in q100.pages():
    p=q100.loc(q100.url_of(r,f))
    if not p or '/ext/stockdojo' in p:continue
    s=open(p,encoding='utf8',errors='surrogateescape').read()
    z=re.sub(r'(<script type="application/ld\+json"[^>]*>)(.*?)(</script>)',one,s,flags=re.S);t+=1
    if z!=s:
        c+=1
        if '--check' not in sys.argv:open(p,'w',encoding='utf8',errors='surrogateescape').write(z)
print('본 화면',t,'고친 화면' if '--check' not in sys.argv else '다른 표기 남은 화면',c)
