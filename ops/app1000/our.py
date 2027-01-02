#!/usr/bin/env python3
"""부서 묶음의 첫 화면 주소 만들기: python3 ops/app1000/our.py "○○시청 총무과" e   (위기 f 와 복지 g 는 저절로 들어간다). 이름은 주소 안에만 있고 저장소에 남지 않는다."""
import sys,json,base64
n,g=sys.argv[1],[x for x in sys.argv[2:] if x in list('abcdefghij')];g=''.join(dict.fromkeys(g+['f','g']))
print('https://www.gipax.kr/app1000/our/#'+base64.urlsafe_b64encode(json.dumps(dict(n=n,g=g),ensure_ascii=False).encode()).decode().rstrip('='))
