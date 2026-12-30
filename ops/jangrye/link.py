#!/usr/bin/env python3
"""장례를 다루는 화면에 장례비 지킴이로 가는 줄을 넣는다(여러 번 돌려도 하나). ops/memorial/build.py 뒤에 돌린다."""
import os,re
R=os.path.abspath(os.path.dirname(__file__)+'/../..')
B='<!--gip-jangrye--><aside aria-label="장례비 지킴이" style="background:#26342c;color:#fff;padding:20px;font-size:18px;line-height:1.6"><p style="max-width:1120px;margin:0 auto;color:#fff"><b>장례 영수증은 세 장입니다.</b> 견적을 넣으면 모두 얼마인지, 상조와 겹친 값이 있는지 보입니다. <a href="/jangrye/" style="display:inline-block;padding:9px 0;color:#fff;font-weight:700;text-decoration:underline">장례비 지킴이 열기</a></p></aside><!--/gip-jangrye-->'
for p in ['ending','senior','elderguide','staffguide','in/t/condole']+[f'teum/{x}' for x in('t1','t2','t3',*range(1,11))]:
    f=f'{R}/{p}/index.html'
    if not os.path.exists(f):print('없음',p);continue
    s=open(f,encoding='utf8',newline='').read();s=re.sub(r'<!--gip-jangrye-->.*?<!--/gip-jangrye-->','',s,flags=re.S);i=s.rfind('<footer');i=i if i>0 else s.lower().rindex('</body>');open(f,'w',encoding='utf8',newline='').write(s[:i]+B+s[i:])
print('이음')
