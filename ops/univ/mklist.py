import json,collections
o=[];t=''
for l in open('list.txt'):
    l=l.strip()
    if l[0]=='#': t=l[1:];continue
    n,s,g,f,d,p=l.split(',')
    if t=='폴리텍': n='한국폴리텍대학 '+n
    o.append(dict(n=n,t=t,s=s,g=g,f=f,d=d,p=p))
assert len({x['n'] for x in o})==len(o)
json.dump(o,open('list.json','w'),ensure_ascii=False);print(len(o),collections.Counter(x['t'] for x in o),collections.Counter(x['f'] for x in o if x['t'] in('대학','산업대학','교육대학')))
