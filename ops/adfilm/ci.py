"""AD FILM CI(마크, 로고, 앱 아이콘, 공유 그림) 만들기. python3 ops/adfilm/ci.py"""
import os,io
from fontTools.ttLib import TTFont
from fontTools.pens.svgPathPen import SVGPathPen
from fontTools.pens.transformPen import TransformPen
from playwright.sync_api import sync_playwright
R=os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))));O=R+'/adfilm/ci';os.makedirs(O,exist_ok=True)
N,G='#0f2f4c','#f15a29';F='/usr/share/fonts/truetype/google-fonts/Poppins-'
def mark(n=N,g=G):return f'<path fill="{n}" d="M150 414h56v12h-44v44h-12zM150 610h56v-12h-44v-44h-12zM227 438H352a6 6 0 0 1 6 6V580a6 6 0 0 1-6 6H227L250 571H344V453H250zM227 456L264 512 227 568z"/><path fill="{g}" d="M383 414h-56v12h44v44h12zM383 610h-56v-12h44v-44h12zM214 438H180a6 6 0 0 0-6 6V580a6 6 0 0 0 6 6H214V571H189V453H214zM227 456L325 512 227 568 264 512z"/>'
def word(s,w,x,y,h,x2,c,cap='H'):
    f=TTFont(F+w+'.ttf');gs=f.getGlyphSet();cm=f.getBestCmap();k=h/f['OS/2'].sCapHeight;adv=[f['hmtx'][cm[ord(a)]][0]*k for a in s];lsb=f['hmtx'][cm[ord(s[0])]][1]*k
    g=f['glyf'][cm[ord(s[-1])]];end=sum(adv[:-1])+g.xMax*k-lsb;tr=(x2-x-end)/(len(s)-1);o='';q=x-lsb
    for a,b in zip(s,adv):
        if a!=' ':p=SVGPathPen(gs,ntos=lambda v:f'{v:.1f}'.rstrip('0').rstrip('.'));gs[cm[ord(a)]].draw(TransformPen(p,(k,0,0,-k,q,y)));o+=p.getCommands()
        q+=b+tr
    return f'<path fill="{c}" d="{o}"/>'
def text(c=N):return word('AD','Bold',431,535,84,601,c)+word('FILM','Regular',642,535,84,873,c)+word('VIDEO ADVERTISING','Regular',431,583,24,874,c)
S=lambda vb,b,t:f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="{vb}" role="img" aria-label="{t}">{b}</svg>'
A={'mark.svg':S('150 414 233 196',mark(),'AD FILM'),'mark-w.svg':S('150 414 233 196',mark('#fff'),'AD FILM'),'logo.svg':S('150 414 725 196',mark()+text(),'AD FILM VIDEO ADVERTISING'),'logo-w.svg':S('150 414 725 196',mark('#fff')+text('#fff'),'AD FILM VIDEO ADVERTISING'),
 'icon.svg':S('126.5 372 280 280','<rect x="126.5" y="372" width="280" height="280" rx="52" fill="#fff"/>'+f'<g transform="translate(266.5 512) scale(.86) translate(-266.5 -512)">{mark()}</g>','AD FILM')}
for k,v in A.items():open(f'{O}/{k}','w').write(v)
FT='<link rel="stylesheet" href="file:///nofont"><style>*{margin:0;box-sizing:border-box}body{font-family:"Noto Sans KR","Noto Sans CJK KR",sans-serif;word-break:keep-all}</style>'
with sync_playwright() as p:
    b=p.chromium.launch()
    def shot(svg,w,h,out,bg=None):
        g=b.new_page(viewport=dict(width=w,height=h));g.set_content(f'<style>*{{margin:0}}body{{{"background:"+bg if bg else ""}}}svg{{display:block;width:{w}px;height:{h}px}}</style>'+svg);g.screenshot(path=out,omit_background=not bg);g.close()
    shot(A['icon.svg'],192,192,R+'/adfilm/app-192.png');shot(A['icon.svg'],512,512,R+'/adfilm/app-512.png');shot(A['icon.svg'],180,180,R+'/adfilm/mark.png','#fff')
    for k in('logo','logo-w'):shot(A[k+'.svg'],1450,392,f'{O}/{k}.png')
    for k in('mark','mark-w'):shot(A[k+'.svg'],932,784,f'{O}/{k}.png')
    shot(A['icon.svg'],1024,1024,O+'/profile-1024.png','#fff')
    import base64
    im=lambda n:'data:image/webp;base64,'+base64.b64encode(open(f'{R}/adfilm/shorts/demo/{n}.webp','rb').read()).decode()
    g=b.new_page(viewport=dict(width=1200,height=630));g.set_content(FT+f'<body style="width:1200px;height:630px;background:#fff;color:{N};display:grid;grid-template-columns:660px 1fr;overflow:hidden"><div style="padding:66px 0 0 64px"><div style="width:470px">{A["logo.svg"]}</div><h1 style="font-size:66px;line-height:1.24;font-weight:900;letter-spacing:-.04em;margin-top:62px">제품 사진 한 장으로<br>만드는 쇼츠 광고</h1><p style="font-size:30px;font-weight:500;margin-top:26px">작은 가게, 온라인 판매자, 중소기업</p></div><div style="display:flex;gap:16px;transform:rotate(6deg) translate(0,-40px)">'+''.join(f'<div style="display:grid;gap:16px;align-content:start;margin-top:{m}px">'+''.join(f'<img src="{im(n)}" style="width:250px;height:444px;display:block;border-radius:14px">' for n in a)+'</div>' for m,a in((-60,('03b','09b')),(-190,('17b','01b'))))+'</div></body>');g.wait_for_timeout(500);g.screenshot(path=R+'/adfilm/og.png');b.close()
print('CI',len(A))
