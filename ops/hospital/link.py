#!/usr/bin/env python3
"""병원과 닿는 화면에서 병원용 앱 세트 20가지로 가는 길. 그 화면을 다시 만든 뒤에도 돌린다: python3 ops/hospital/link.py"""
import re,os
os.chdir(os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))))
for h in('calldesk/hospital','clinicnote','package','app1000'):
    p=h+'/index.html';s=open(p,encoding='utf8').read();s2=re.sub(r'<div id="hsp20"[^>]*>.*?</div><!--hsp20-->','',s,flags=re.S);i=s2.rfind('<footer');assert i>0,h
    x='<div id="hsp20" style="box-sizing:border-box;width:min(1180px,100% - 40px);margin:57px auto;padding:22px 24px;border:3px solid #0a6672;background:#fff;color:#16211d;font-size:18px;line-height:1.6;word-break:keep-all;grid-column:1/-1;clear:both"><b style="display:block;font-size:21px">병원 일이 밀리는 곳 스무 군데</b>의무교육, 의료폐기물 기한, 환자의 기다림, 부서 회신까지 병원용 앱 60개를 먼저 써 보세요. <a href="/app1000/hospital/" style="display:inline-flex;align-items:center;min-height:44px;color:#0a6672;font-weight:700;text-decoration:underline">병원용 20가지 보기</a></div><!--hsp20-->'
    s2=s2[:i]+x+s2[i:]
    if s2!=s:open(p,'w',encoding='utf8').write(s2)
print('병원용 길 넷')
