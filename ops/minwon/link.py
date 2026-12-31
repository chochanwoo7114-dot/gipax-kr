#!/usr/bin/env python3
"""겹치기 쉬운 네 홈의 끝에 창구로 가는 줄을 넣는다(여러 번 돌려도 하나). python3 ops/minwon/link.py"""
import os,re
R=os.path.abspath(os.path.dirname(__file__)+'/../..')
B='<!--gip-minwon--><aside aria-label="불편 해소 창구" style="background:#ffd84a;color:#10231e;padding:22px 20px;font-size:18px;line-height:1.6"><p style="max-width:1100px;margin:0 auto;color:#10231e"><b style="font-size:1.1em">기관이 답을 미루거나 서류를 또 내라고 하나요?</b> <a href="/minwon/" style="display:inline-block;padding:9px 0;color:#10231e;font-weight:700;text-decoration:underline">지팍스 오르빗 불편 해소 창구 열기</a></p></aside><!--/gip-minwon-->'
for d in('relief','agency','city','welfare'):
    p=f'{R}/{d}/index.html';s=open(p,encoding='utf8').read();s=re.sub(r'<!--gip-minwon-->.*?<!--/gip-minwon-->','',s,flags=re.S);i=s.rfind('<footer');assert i>0;open(p,'w',encoding='utf8').write(s[:i]+B+s[i:])
