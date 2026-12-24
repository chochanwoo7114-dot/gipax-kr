from fontTools.ttLib import TTFont,TTCollection
from fontTools.pens.svgPathPen import SVGPathPen
from fontTools.pens.transformPen import TransformPen
import os,shutil,json,re
from PIL import Image
from playwright.sync_api import sync_playwright
N,Or,T,W='#142330','#F2542D','#0E947A','#FFFFFF'
PB=TTFont('f/package/files/poppins-latin-700-normal.woff2');PR=TTFont('f/package/files/poppins-latin-400-normal.woff2')
KR=next(f for f in TTCollection('/usr/share/fonts/opentype/noto/NotoSansCJK-Black.ttc').fonts if 'KR' in f['name'].getDebugName(1))
def text(runs,x,y):
    d=''
    for f,s,t,tr in runs:
        gs=f.getGlyphSet();cm=f.getBestCmap();k=s/f['head'].unitsPerEm
        for c in t:
            g=cm[ord(c)];p=SVGPathPen(gs,ntos=lambda v:f'{v:.1f}'.rstrip('0').rstrip('.'));gs[g].draw(TransformPen(p,(k,0,0,-k,x,y)));d+=p.getCommands();x+=gs[g].width*k+tr
    return d,x
def sym(n=N,bg=W):
    R=lambda x,y,X,Y:f'M{x} {y}H{X}V{Y}H{x}Z'
    navy='M242 377L512 133L782 377H732L512 178L291 377Z'+R(403,276,505,377)+R(429,301,480,352)+R(518,276,620,377)
    navy+='M288 390H390V421H319V461H390V567H288V535H359V492H288Z'
    for x in(403,518,633): navy+=f'M{x} 390H{x+102}V567H{x}Z'+R(x+31,421,x+71,536)
    navy+='M288 580H319V628H518V580H620V628H735V659H288Z'
    orange='M505 184V264H416Z M518 184L607 264H518Z M390 288V377H291Z'+R(403,580,505,628)+R(633,580,735,628)
    teal=R(429,301,480,352)+'M633 288L732 377H633Z'+R(319,580,390,628)
    return f'<path fill="{n}" fill-rule="evenodd" d="{navy}"/><path fill="{Or}" d="{orange}"/><path fill="{T}" d="{teal}"/>'
S=lambda vb,b,t='GIP 슈퍼 홈':f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="{vb}" role="img" aria-label="{t}"><title>{t}</title>{b}</svg>'
def word(size,x,y): return text([(PB,size,'GIP',0),(KR,size*.93,' 슈퍼 홈',-size*.02)],x,y)
def center(fn,y):
    d,X=fn(0);return fn(512-X/2)[0]
def full(n,url=True):
    b=sym(n)+f'<path fill="{n}" d="{center(lambda x:word(134,x,807),0)}"/>'
    if url: b+=f'<path fill="{n}" d="{center(lambda x:text([(PR,66,"gipsuperhome.com",0)],x,892),0)}"/>'
    return S('180 100 664 830' if url else '180 100 664 740',b)
def horiz(n):
    d,X=word(230,600,470);return S(f'0 0 {X+10:.0f} 540',f'<g transform="translate(-242 -127)">{sym(n)}</g><path fill="{n}" d="{word(230,585,352)[0]}"/>')
def icon(n,bg,r=0): return S('0 0 1024 1024',f'<rect width="1024" height="1024" rx="{r}" fill="{bg}"/><g transform="translate(512 512) scale(1.42) translate(-512 -404)">{sym(n)}</g>')
fs={'01_기본_주소포함':full(N),'02_기본_주소없음':full(N,False),'03_가로형':horiz(N),'04_심볼':S('232 123 560 546',sym(N)),'05_어두운배경_주소포함':full(W),'06_어두운배경_가로형':horiz(W),'07_어두운배경_심볼':S('232 123 560 546',sym(W)),'08_앱아이콘_흰바탕':icon(N,W,220),'09_앱아이콘_네이비':icon(W,N,220)}
if __name__=='__main__':
    shutil.rmtree('out',ignore_errors=True);os.makedirs('out/SVG_벡터');os.makedirs('out/PNG')
    O='/home/claude/gipax-kr/homes/'
    with sync_playwright() as p:
        b=p.chromium.launch();g=b.new_page()
        def shot(svg,w,path):
            v=[float(x) for x in re.search(r'viewBox="([^"]+)"',svg)[1].split()];h=round(w*v[3]/v[2]);g.set_viewport_size(dict(width=w,height=h));g.set_content('<style>*{margin:0}svg{display:block}</style>'+svg.replace('<svg',f'<svg width="{w}" height="{h}"',1));g.screenshot(path=path,omit_background=True)
        for k,s in fs.items(): open(f'out/SVG_벡터/{k}.svg','w').write(s);shot(s,2000 if '가로' in k else 1024,f'out/PNG/{k}.png')
        im=Image.open('out/PNG/08_앱아이콘_흰바탕.png')
        for z in(192,512): im.resize((z,z),3).save(O+f'icon-{z}.png')
        open(O+'icon.svg','w').write(fs['08_앱아이콘_흰바탕']);open(O+'mark.svg','w').write(fs['04_심볼']);open(O+'logo.svg','w').write(fs['03_가로형'])
        g.set_viewport_size(dict(width=1200,height=630));g.set_content(f'<style>*{{margin:0;box-sizing:border-box}}body{{background:#F7F9FA;width:1200px;height:630px;display:flex;align-items:center;gap:64px;padding:0 76px;font-family:Noto Sans CJK KR;color:{N};word-break:keep-all}}</style><div>{fs["04_심볼"].replace("<svg","<svg width=420",1)}</div><div><h1 style="font-size:92px;font-weight:900;line-height:1.15">GIP 슈퍼 홈</h1><p style="font-size:38px;line-height:1.45;margin-top:22px">한국 앱 5,000개를<br>한 집에 다 모읍니다</p><i style="display:block;width:120px;height:12px;background:{Or};margin-top:34px"></i></div>');g.screenshot(path='og.png');Image.open('og.png').convert('RGB').quantize(128,dither=0).save(O+'og.png')
        c=lambda k,bg:f'<div style="background:{bg};padding:34px;display:grid;place-items:center">{fs[k].replace("<svg","<svg width="+("420" if "가로" in k else "300"),1)}</div>'
        g.set_viewport_size(dict(width=1500,height=1000));g.set_content('<body style="margin:0;display:grid;grid-template-columns:repeat(3,1fr);gap:8px;background:#ccc">'+c('01_기본_주소포함',W)+c('02_기본_주소없음',W)+c('03_가로형',W)+c('05_어두운배경_주소포함',N)+c('06_어두운배경_가로형',N)+c('09_앱아이콘_네이비','#F7F9FA'));g.screenshot(path='sheet.png',full_page=True)
    j=json.load(open(O+'app.webmanifest'));j.update(name='GIP 슈퍼 홈',short_name='슈퍼 홈',theme_color=N);json.dump(j,open(O+'app.webmanifest','w'),ensure_ascii=False)
