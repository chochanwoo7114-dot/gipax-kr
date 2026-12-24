"""조합 명단 → list.json. 원본: johap.kbiz.or.kr 협동조합 검색(2026-12-25). 이름, 시군구, 대표전화만 둔다"""
import re,json,collections,os
from content import IND,PRE
os.chdir(os.path.dirname(os.path.abspath(__file__)))
O=[];sec=-1;T=['연합회','지방조합','사업조합','전국조합','지방조합','사업조합'];s=''
FIX={'경기 의정부시':0}
for l in (open('l1.txt').read()+open('l2.txt').read()).split('\n'):
    if not l: continue
    if l[0]=='#': s=l[1:];sec+=1;continue
    n,a,p=l.split('|');n=n[1:] if n[0]=='=' else n+s;k=T[sec]
    a=a.strip()
    if a.startswith('광주 ') and not re.search(r'(동구|서구|남구|북구|광산구)$',a) or a.startswith('전남'): a='전남광주 '+a.split()[-1]
    elif a.startswith('광주 '): a='전남광주 광주 '+a.split()[-1]
    a=a.replace('세종 세종로','세종');p=re.sub('-+','-',p)
    g=next((i for r,i in PRE if re.search(r,n)),None)
    if g is None: g=next(i for i,x in enumerate(IND) if re.search(x['r'],n))
    O.append(dict(i=len(O)+1,n=n,k=k,a=a,p=p,g=g))
json.dump(O,open('list.json','w'),ensure_ascii=False,indent=0)
print(len(O),collections.Counter(x['k'] for x in O),[ (IND[g]['s'],c) for g,c in sorted(collections.Counter(x['g'] for x in O).items())])
if __name__=='__main__':
    import sys
    if len(sys.argv)>1:
        for g in range(10): print(IND[g]['s'],', '.join(re.sub('(사업)?협동조합(연합회)?$','',x['n']) for x in O if x['g']==g),'\n')
