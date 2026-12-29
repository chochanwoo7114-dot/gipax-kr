#!/usr/bin/env python3
"""돈과 관련된 홈과 첫 화면 끝에 금리 전광판으로 가는 줄을 넣는다(여러 번 돌려도 하나). python3 ops/rate/link.py"""
import os,re
R=os.path.abspath(os.path.dirname(__file__)+'/../..')
B='<!--gip-rate--><aside aria-label="금리 전광판" style="background:#0c1f41;color:#fff;padding:22px 20px;font-size:18px;line-height:1.6"><p style="max-width:1200px;margin:0 auto;color:#fff"><b style="font-size:1.1em;color:#fff">은행, 저축은행, 신협 어디가 이자를 더 줄까요?</b> <a href="/rate/" style="display:inline-block;padding:9px 0;color:#62e0d2;font-weight:700;text-decoration:underline">금리 전광판에서 견주기</a></p></aside><!--/gip-rate-->'
for d in('','refi','bizcredit','cashflow','subcut','rbf','invoice','200','relief'):
    p=os.path.join(R,d,'index.html');s=open(p,encoding='utf8',newline='').read();s=re.sub(r'<!--gip-rate-->.*?<!--/gip-rate-->','',s,flags=re.S);i=s.rfind('<footer');i=i if i>0 else s.lower().rindex('</body>');open(p,'w',encoding='utf8',newline='').write(s[:i]+B+s[i:])
