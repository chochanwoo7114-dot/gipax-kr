#!/usr/bin/env python3
"""불편 창구와 첫 화면 끝에 세 도구로 가는 줄을 넣는다(여러 번 돌려도 하나). python3 ops/trio/link.py"""
import os,re
R=os.path.abspath(os.path.dirname(__file__)+'/../..');A='display:inline-block;padding:9px 0;margin-right:20px;color:#0c1f41;font-weight:700;text-decoration:underline'
B=f'<!--gip-trio--><aside aria-label="민원 도구 셋" style="background:#e9f3dd;color:#0c1f41;padding:22px 20px;font-size:18px;line-height:1.6"><p style="max-width:1200px;margin:0 auto;color:#0c1f41"><b style="font-size:1.1em">기관 일이 막혔나요?</b> <a href="/where/" style="{A}">민원 어디로</a><a href="/once/" style="{A}">서류 한 번만</a><a href="/notice/" style="{A}">처분 통지서 풀이</a></p></aside><!--/gip-trio-->'
for d in('','minwon','relief','agency','city','welfare','mureum'):
    p=os.path.join(R,d,'index.html');s=open(p,encoding='utf8',newline='').read();s=re.sub(r'<!--gip-trio-->.*?<!--/gip-trio-->','',s,flags=re.S);i=s.rfind('<footer');i=i if i>0 else s.lower().rindex('</body>');open(p,'w',encoding='utf8',newline='').write(s[:i]+B+s[i:])
