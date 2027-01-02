#!/usr/bin/env python3
"""관련 홈에서 혁신 앱 1,000 으로 가는 길을 넣는다. 그 홈을 다시 만든 뒤에도 돌린다: python3 ops/app1000/link.py"""
import re,os
os.chdir(os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))));n=0
L={'city':('e','도청부터 동 주민센터까지, 지시를 내리고 답을 모으는 앱 100개','명령판 앱 보기'),'univ':('j','학생이 부서를 돌지 않게 하는 대학 업무 앱 100개','대학 업무 앱 보기'),'minwon':('a','택배, 주차, 층간소음처럼 날마다 겪는 불편을 푸는 앱 100개','생활 불편 앱 보기'),'relief':('a','날마다 겪는 불편을 기록하고 글로 알리는 앱 100개','생활 불편 앱 보기'),'where':('c','서류와 결재를 줄이는 행정 간소화 앱 100개','행정 간소화 앱 보기'),'safety':('f','불, 물, 지진, 인파, 정전에서 첫 행동을 알려 주는 앱 100개','위기 대응 앱 보기')}
for h,(g,t,b) in L.items():
    p=h+'/index.html';s=open(p,encoding='utf8').read();s2=re.sub(r'<div id="ap1000"[^>]*>.*?</div><!--ap1000-->','',s,flags=re.S);i=s2.rfind('<footer');assert i>0,h
    x=f'<div id="ap1000" style="box-sizing:border-box;max-width:1180px;margin:57px auto;padding:22px 24px;border:3px solid #16211d;background:#fff;color:#16211d;font-size:18px;line-height:1.6;word-break:keep-all;grid-column:1/-1;clear:both"><b style="display:block;font-size:21px">{t}</b>혁신 앱 1,000 가운데 하나를 골라 바로 쓰세요. <a href="/app1000/{g}/" style="display:inline-flex;align-items:center;min-height:44px;color:#115a9c;font-weight:700;text-decoration:underline">{b}</a></div><!--ap1000-->'
    s2=s2[:i]+x+s2[i:]
    if s2!=s:open(p,'w',encoding='utf8').write(s2);n+=1
print('길을 넣은 홈',n)
