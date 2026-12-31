#!/usr/bin/env python3
"""큰 목록 화면 끝에 500개 홈으로 가는 줄을 넣는다(여러 번 돌려도 하나). python3 ops/h500/link.py"""
import os,re
R=os.path.abspath(os.path.dirname(__file__)+'/../..')
B='<!--gip-500--><aside aria-label="GIPAX 500 HOME" style="background:#f4a011;color:#0b2545;padding:22px 20px;font-size:18px;line-height:1.6"><p style="max-width:1200px;margin:0 auto;color:#0b2545"><b style="font-size:1.1em">정부부터 유치원, 대학, 회사까지 쓰는 곳별로 찾으세요.</b> <a href="/500/" style="display:inline-block;padding:9px 0;color:#0b2545;font-weight:700;text-decoration:underline">GIPAX ORBIT 500개 홈 한꺼번에 보기</a></p></aside><!--/gip-500-->'
for d in('','200','homes','minwon','rate','where','once','notice'):
    p=os.path.join(R,d,'index.html');s=open(p,encoding='utf8',newline='').read();s=re.sub(r'<!--gip-500-->.*?<!--/gip-500-->','',s,flags=re.S);i=s.rfind('<footer');i=i if i>0 else s.lower().rindex('</body>');open(p,'w',encoding='utf8',newline='').write(s[:i]+B+s[i:])
