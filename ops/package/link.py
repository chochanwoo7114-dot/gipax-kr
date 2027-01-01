#!/usr/bin/env python3
"""기관과 회사 화면 끝에 패키지관으로 가는 줄을 넣는다(여러 번 돌려도 하나). 그 화면들을 다시 만든 뒤에도 돌린다. python3 ops/package/link.py"""
import os,re
R=os.path.abspath(os.path.dirname(__file__)+'/../..')
L={'city':('CITY-10','자치단체'),'city/kit':('CITY-20','자치단체'),'univ':('UNIV-10','대학교'),'univ/price':('UNIV-20','대학교'),'sme':('SME-5','중소기업'),'sme/price':('SME-10','중소기업'),'pro':('MFG-20','업종별'),'trade':('BLD-10','건설과 공장'),'newsroom':('ASSN-20','협회'),'sitecheck':('GOV-10','정부와 기관'),'doneclass/package':('GOV-20','정부와 기관'),'biz':('CITY-10','기관과 회사'),'govkit':None}
S='background:#1f3a6e;color:#fff;padding:22px 20px;font-size:18px;line-height:1.6'
for d,x in L.items():
    p=f'{R}/{d}/index.html';s=open(p,encoding='utf8',newline='').read();s=re.sub(r'<!--gip-pkg-->.*?<!--/gip-pkg-->','',s,flags=re.S)
    t=f'{x[1]} 일을 500만 원부터 1억 원까지 여섯 값으로 묶었습니다. <a href="/package/#PKG-{x[0]}" style="color:#fff;font-weight:700;text-decoration:underline">패키지관에서 보기</a>' if x else 'Need more than a trial? Six fixed price packages for organisations outside Korea. <a href="/package/en/" style="color:#fff;font-weight:700;text-decoration:underline">See the packages</a>'
    b=f'<!--gip-pkg--><aside aria-label="{"패키지관" if x else "GIPAX PACKAGE"}" style="{S}"><p style="max-width:1200px;margin:0 auto;color:#fff">{t}</p></aside><!--/gip-pkg-->'
    i=s.rindex('<footer');open(p,'w',encoding='utf8',newline='').write(s[:i]+b+s[i:])
print('이은 화면',len(L))
