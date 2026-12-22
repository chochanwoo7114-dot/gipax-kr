#!/usr/bin/env python3
"""내려받기에 동봉하는 한 파일짜리 점검기(pay/bugcatch-offline.html)를 core.js 최신판으로 다시 만듦"""
import re, os, hashlib
R = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))); p = os.path.join(R, 'pay/bugcatch-offline.html')
c = open(os.path.join(R, 'bugcatch/core.js'), encoding='utf-8').read(); s = open(p, encoding='utf-8').read()
k = 'core:' + hashlib.sha256(c.encode()).hexdigest()[:16]
i = s.index('<script>', s.index('</main>')); j = s.index('</script>', i)
s = s[:i] + '<script>/*' + k + '*/\n' + c.replace('</script', '<\\/script') + s[j:]
open(p, 'w', encoding='utf-8').write(s)
a = s.replace('<main>', '<header class="top"><div class="w"><a class="brand" href="./"><img src="mark.png" alt="" width="36" height="36">버그 파멸로 돌아가기</a></div></header><main>', 1).replace('<link rel="icon" href="data:,">', '<link rel="icon" href="mark.png"><link rel="manifest" href="manifest.webmanifest"><link rel="canonical" href="https://www.gipax.kr/bugcatch/">')
open(os.path.join(R, 'bugzero/check.html'), 'w', encoding='utf-8').write(a); print(k, len(s))
