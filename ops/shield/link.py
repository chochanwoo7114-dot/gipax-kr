#!/usr/bin/env python3
"""돈과 회사를 다루는 홈에서 해킹 상황판으로 가는 한 줄. 그 홈을 다시 만든 뒤에도 돌린다. 급한 불이 꺼지면 python3 ops/shield/link.py --off"""
import re,os,sys
os.chdir(os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))))
L={'total':'회사','holding':'회사','pro':'회사','package':'회사','safety':'회사','app1000':'회사','phish60':'돈','money100':'돈','tongjang':'돈','eldermoney':'돈','cardfight':'돈'};n=0
for h,k in L.items():
    p=h+'/index.html';s=open(p,encoding='utf8').read();t=re.sub(r'<a id="hacknow".*?</a><!--hacknow-->','',s,flags=re.S)
    if '--off' not in sys.argv:
        m=re.search(r'<main[^>]*>',t);assert m,h
        x=f'<a id="hacknow" href="https://gipguard.kr/now/" style="display:block;box-sizing:border-box;background:#a3131a;color:#fff;text-decoration:none;font-size:18px;font-weight:700;line-height:1.5;padding:14px 20px;text-align:center;word-break:keep-all;grid-column:1/-1">은행과 공항 해킹 소식, {"우리 회사가 오늘 할 12가지" if k=="회사" else "내 돈 지키기 8가지"} <span style="text-decoration:underline;text-underline-offset:4px;white-space:nowrap">상황판 열기</span></a><!--hacknow-->';t=t[:m.end()]+x+t[m.end():]
    if t!=s:open(p,'w',encoding='utf8').write(t);n+=1
print('한 줄 넣은 홈',n)
