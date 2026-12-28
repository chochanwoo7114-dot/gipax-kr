'''기관 홈 8곳에 맞춤 앱 안내 띠를 넣는다. 그 홈을 다시 만든 뒤 한 번 돌린다. 이미 있으면 그대로 둔다.'''
import os
R=os.path.abspath(os.path.dirname(os.path.abspath(__file__))+'/../..')+'/'
BAND='<section style="background:#123a5a;color:#fff;padding:36px 0"><div class="w"><h2 style="color:#fff;margin:0 0 8px">우리 기관에 맞는 앱도 만들어 드립니다</h2><p style="color:#fff">가장 불편하고 번거로운 행정 일을 자동화해 드립니다. 장점 10가지와 사례 20가지, 기관별 제안서를 보세요.</p><p><a href="/custom/" style="display:inline-flex;align-items:center;min-height:50px;padding:8px 22px;background:#ff6b4a;color:#2a0b03;font-weight:700;text-decoration:none;border-radius:4px">맞춤 앱 개발 안내 보기</a></p></div></section>'
for h in'buy ideas city/kit city libapp univ biz newsroom'.split():
    f=R+h+'/index.html';s=open(f,encoding='utf8',newline='').read()
    if '/custom/"' in s: continue
    assert s.count('</main>')==1,f;open(f,'w',encoding='utf8',newline='').write(s.replace('</main>',BAND+'</main>'));print(h)
