#!/usr/bin/env python3
"""이미 있는 홈 넷(콜데스크, 뷰티수출관, 사진 한 장 쇼츠, 맡김)과 첫 화면 200홈, 500홈에 /trend/ 로 가는 띠를 넣는다. 다시 돌려도 한 번만 들어간다."""
import os,re
R=os.path.abspath(os.path.dirname(os.path.abspath(__file__))+'/../..');W=os.path.dirname(R);U='https://www.gipax.kr'
S={R+'/calldesk/index.html':('전화 말고 AI 답에서도 우리 가게가 나오는지 확인해 보세요.','AI 답에 우리 가게','/aianswer/'),R+'/kbeauty.html':('라이브 방송으로 팔 계획이면 방송 순서와 남는 돈부터 적어 보세요.','라이브 방송표','/livesell/'),R+'/adfilm/shorts/index.html':('영상을 본 손님을 방송으로 부를 때 쓰는 순서표도 있습니다.','라이브 방송표','/livesell/'),W+'/matgimai-com/index.html':('비서에게 맡길 가게 정보, AI 답에도 바르게 나오는지 보세요.','AI 답에 우리 가게','/aianswer/'),R+'/200/index.html':('라이브 판매, 수집품, 중고 명품, 폰 쉬기까지 새 홈 여섯을 열었습니다.','',''),R+'/500/index.html':('라이브 판매, 수집품, 중고 명품, 폰 쉬기까지 새 홈 여섯을 열었습니다.','','')}
a=lambda u,t:f'<a href="{U}{u}" style="display:inline-block;padding:9px 14px 9px 0;color:#14213d;font-weight:700;text-decoration:underline">{t}</a>'
for p,(t,n,u) in S.items():
    s=open(p,encoding='utf8',newline='').read();s=re.sub(r'<!--gip-trend-->.*?<!--/gip-trend-->','',s,flags=re.S);b=f'<!--gip-trend--><aside aria-label="요즘 찾는 열 가지" style="background:#eef2f7;color:#14213d;padding:20px;font-size:18px;line-height:1.6"><p style="max-width:1160px;margin:0 auto;color:#14213d">{t} {a(u,n+" 열기") if n else ""}{a("/trend/","요즘 찾는 열 가지 보기")}</p></aside><!--/gip-trend-->'
    i=s.rfind('<footer');i=i if i>0 else s.lower().rindex('</body>');open(p,'w',encoding='utf8',newline='').write(s[:i]+b+s[i:])
