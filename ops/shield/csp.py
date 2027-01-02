#!/usr/bin/env python3
"""주문, 받기, 대표 확인 화면이 정해진 곳의 프로그램만 부르게 한다(바뀐 프로그램이 끼어드는 것을 막음). python3 ops/shield/csp.py 뒤에 ops/bank/web.py 가 틀림 0이어야 한다."""
import os,re
os.chdir(os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))))
G='https://script.google.com https://script.googleusercontent.com';Y='https://*.payapp.kr';L='https://*.paypal.com';C='https://cdn.jsdelivr.net'
b=f"default-src 'self'; style-src 'self' 'unsafe-inline' {C}; font-src 'self' data: {C}; img-src 'self' data: blob: https:; object-src 'none'; base-uri 'none'; "
BUY=b+f"script-src 'self' {Y} {L} https://*.paypalobjects.com; connect-src 'self' {G} {Y} {L}; frame-src {Y} {L}; form-action 'self' {Y} {L}"
OWN=b+f"script-src 'self'; connect-src 'self' {G}; frame-src 'none'; form-action 'self'"
for f,c in(('pay/bank/index.html',BUY),('pay/get/index.html',BUY),('pay/owner/index.html',OWN),('pay/owner/phone/index.html',OWN)):
    s=open(f,encoding='utf8').read();assert not re.search(r'<script(?![^>]*(?:src=|ld\+json))[^>]*>|\son\w+="',s),f+' 안에 바로 적은 코드가 있다'
    s=re.sub(r'<meta http-equiv="Content-Security-Policy"[^>]*>','',s);s,n=re.subn(r'(<meta charset=[^>]*>)',lambda m:m[1]+f'<meta http-equiv="Content-Security-Policy" content="{c}">',s,1,flags=re.I);assert n,f;open(f,'w',encoding='utf8').write(s)
print('막은 화면 넷')
