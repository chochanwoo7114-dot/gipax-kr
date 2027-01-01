#!/usr/bin/env python3
"""큰날 이야기 카드 10장(bigday/card/<날>.jpg 1080x1350)과 30초 세로 영상 한 편(bigday/card/story.mp4). 글은 care.txt, story.txt 에서 읽는다."""
import os,html,base64,re,subprocess,tempfile
import sys
O=os.path.dirname(os.path.abspath(__file__));sys.path.insert(0,O);os.chdir(os.path.dirname(os.path.dirname(O)));E=html.escape
import data
from playwright.sync_api import sync_playwright
PICK=dict(hire='HIRE-1',open='OPEN-3',payday='PAYDAY-1',deliver='DELIVER-3',check='CHECK-1',move='MOVE-1',home='HOME-3',after='AFTER-2',ship='SHIP-2',**{'pass':'PASS-2'})
rd=lambda f:[l.strip().split('|') for l in open(O+'/'+f,encoding='utf8') if l.strip() and l[0]!='#']
S={a[0]:a[1] for a in rd('story.txt')};C={a[0]:a for a in rd('care.txt')}
n={h['s']:h['n'] for h in data.H}
def col(s):
    t=open(f'bigday/{s}/index.html',encoding='utf8').read();f=lambda k:re.search(r'--'+k+r':\s*(#[0-9a-fA-F]{3,6})',t).group(1);return f('c'),f('a'),f('s')
B='body{margin:0;font-family:"Noto Sans CJK KR","Noto Sans KR",sans-serif;word-break:keep-all}'
def sent(t):return ''.join(f'<p>{E(x)}</p>' for x in re.split(r'(?<=[.])\s+',t))
os.makedirs('bigday/card',exist_ok=True)
with sync_playwright() as p:
    b=p.chromium.launch();g=b.new_page(viewport=dict(width=1080,height=1350))
    for s,k in PICK.items():
        c,a,l=col(s);m=base64.b64encode(open(f'bigday/{s}/mark.svg','rb').read()).decode()
        g.set_content(f'<style>{B}body{{background:{c};color:#fff;height:1350px;box-sizing:border-box;padding:84px 84px 76px;display:flex;flex-direction:column;justify-content:space-between}}.t{{display:flex;align-items:center;gap:22px;font-size:38px;font-weight:700}}p{{font-size:62px;line-height:1.42;font-weight:800;margin:0 0 26px}}.x{{background:#fff;color:#1b1b1d;padding:34px 40px;font-size:36px;line-height:1.5}}.x b{{display:block;color:{c};font-size:34px}}.f{{font-size:32px;color:{a};font-weight:700}}.f small{{display:block;color:#fff;font-weight:400;font-size:25px;margin-top:10px}}</style><div class="t"><img src="data:image/svg+xml;base64,{m}" width="84" height="84">{n[s]}</div><div>{sent(S[k])}</div><div class="x"><b>이런 분은 사지 마세요</b>{E(C[k][2])}</div><div class="f">할 일표는 무료입니다. gipax.kr/bigday/{s}<small>있을 법한 장면을 그린 이야기입니다. 광고, GIP 자사 안내</small></div>')
        g.wait_for_timeout(120);assert g.evaluate('document.body.scrollHeight')<=1350,s
        g.screenshot(path=f'bigday/card/{s}.jpg',type='jpeg',quality=88)
    V=[(4,'파는 사람이<br>사지 말라고 합니다','A seller who tells you not to buy','#1c1c22','#fff'),(5,'화장실 문턱 3센티미터.<br>어머니가 아니면<br>평생 재 볼 일이<br>없던 높이입니다','A 3 cm bathroom step. You never measured it until your mother came home.','#5f2a4d','#fff'),(5,'그래서 집 고치기<br>한 벌을 만들었습니다','So we made a home safety package','#5f2a4d','#fff'),(6,'그런데 이런 분은<br>사지 마세요.<br>한두 달만 지내실 집.<br>매트부터 놓아 보세요','But do not buy it if the stay is short. Start with a non-slip mat.','#fff','#5f2a4d'),(5,'먼저 할 일표는<br>무료입니다','The day-by-day plan is free','#ffd21f','#1c1c22'),(5,'큰날은<br>하루에 오지 않습니다','Big days don’t arrive in one day<br>gipax.kr/bigday<br><br>더 자세한 기사는<br>thedailymoney.com에서 확인<br>광고, GIP 자사 안내','#1c1c22','#ffd21f')]
    d=tempfile.mkdtemp();g=b.new_page(viewport=dict(width=1080,height=1920));L=[]
    for i,(t,k,e,bg,fg) in enumerate(V):
        g.set_content(f'<style>{B}body{{background:{bg};color:{fg};height:1920px;box-sizing:border-box;padding:330px 90px 460px;display:flex;flex-direction:column;justify-content:center}}h1{{font-size:96px;line-height:1.32;margin:0;font-weight:800}}p{{font-size:44px;line-height:1.45;margin:56px 0 0}}small{{position:absolute;left:90px;bottom:400px;font-size:28px}}</style><h1>{k}</h1><p>{e}</p>'+('<small>있을 법한 장면을 그린 이야기입니다</small>' if i==1 else ''));g.wait_for_timeout(120);g.screenshot(path=f'{d}/{i}.png');L.append(t)
    b.close()
inp=[];f=''
for i,t in enumerate(L):
    inp+=['-loop','1','-t',str(t),'-r','30','-i',f'{d}/{i}.png'];f+=f"[{i}:v]scale=1080:1920,fade=in:0:10,format=yuv420p,setsar=1[v{i}];"
T=sum(L);a='+'.join(f'0.05*sin(2*PI*{h}*t)*(0.6+0.4*sin(2*PI*0.1*t))' for h in(220,277.18,329.63))
subprocess.run(['ffmpeg','-y','-loglevel','error',*inp,'-f','lavfi','-t',str(T),'-i',f"aevalsrc={a}:s=44100",'-filter_complex',f+''.join(f'[v{i}]' for i in range(len(L)))+f'concat=n={len(L)}:v=1[v];[{len(L)}:a]afade=in:0:d=2,afade=out:st={T-3}:d=3[a]','-map','[v]','-map','[a]','-c:v','libx264','-crf','24','-c:a','aac','-movflags','+faststart','bigday/card/story.mp4'],check=True)
print('카드 10, 영상',T,'초')
