"""CI 여섯 벌의 파일을 만든다: python3 ops/ci6/ci.py (마크를 고쳤을 때만. FONT=몬세라트 woff2 폴더, KR=IBM Plex Sans KR css 폴더)
홈마다 ci/ 에 마크, 세로 로고, 가로 로고(흰 바탕, 어두운 바탕), 한 색(검정, 흰색), 앱 아이콘, 공유 그림. 글자는 모두 선으로 바꿔 넣어 어디서나 같은 모양이다."""
import os,re,sys,glob,json
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)));import marks as M
from data import D
from fontTools.ttLib import TTFont
from fontTools.pens.svgPathPen import SVGPathPen
from fontTools.pens.transformPen import TransformPen
R=os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))));F=os.environ['FONT'];FT={}
def text(t,x,y,z,w=700,ls=0):
    f=FT.setdefault(w,TTFont(f'{F}/montserrat-latin-{w}-normal.woff2'));g=f.getGlyphSet();c=f.getBestCmap();k=z/f['head'].unitsPerEm;p=SVGPathPen(g,ntos=lambda v:f'{v:.1f}'.rstrip('0').rstrip('.'))
    for ch in t:n=c[ord(ch)];g[n].draw(TransformPen(p,(k,0,0,-k,x,y)));x+=g[n].width*k+ls
    return p.getCommands(),x-ls
# 마크를 128 칸에 맞춘다: 이름, 그림 함수, 보이는 자리(x y w h)
BOX=dict(form=(4,5.6,102,118.6),dongne=(14.4,5.2,91.2,119),pro=(256,186,513,502),ai=(4.6,3.8,119.6,119.6),insa=(4.8,4,110.4,118.2),safe=(5.8,3.8,111,119.8))
def line(s,c):# 한 색: 면은 비우고 선만 남긴다
    s=re.sub(r'<defs>.*?</defs>','',s);s=re.sub(r'fill="(?!none)[^"]+"','fill="none"',s);return re.sub(r'stroke="(?!none)[^"]+"',f'stroke="{c}"',s)
def mk(k,one=None):
    f=getattr(M,{'form':'form','dongne':'dongne','pro':'pro','ai':'ai','insa':'insa','safe':'safe'}[k])
    return f() if not one else f(one) if k in('pro','ai','insa') else line(f(),one)
def fit(k,x,y,h,one=None):a,b,w,H=BOX[k];z=h/H;return f'<g transform="translate({x-a*z:.2f} {y-b*z:.2f}) scale({z:.4f})">{mk(k,one)}</g>',w*z
S=lambda w,h,b,t:f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w:.0f} {h:.0f}" role="img" aria-label="{t}">{b}</svg>'
def words(e,x,y,z,c):
    a=e.split(' ');o='';
    for i,w in enumerate(a):d,x2=text(w,x,y,z,700 if not(e=='GIPAX PRO' and i) else 500,z*.01);o+=f'<path fill="{c}" d="{d}"/>';x=x2+z*.3
    return o,x-z*.3
def logos(k,e):
    A={}
    for n,c,o in(('',D[k]['ink'],None),('-white','#fff','#fff'),('-black','#000','#000')):
        g,w=fit(k,0,0,240,o);t,W=words(e,0,0,58,c);WW=max(w,W)+40;A['logo-v'+n]=S(WW,350,f'<g transform="translate({(WW-w)/2:.1f} 14)">{g}</g><g transform="translate({(WW-W)/2:.1f} 326)">{t}</g>',e)
        g,w=fit(k,10,10,120,o);t,W=words(e,w+34,91,60,c);A['logo-h'+n]=S(W+12,140,g+t,e)
        g,w=fit(k,0,0,480,o);A['mark'+n]=S(512,512,f'<g transform="translate({256-w/2:.1f} 16)">{g}</g>',e) if w<=480 else S(512,512,'<g transform="translate(16 %.1f)">%s</g>'%(256-480*480/w/2,fit(k,0,0,480*480/w,o)[0]),e)
    w=BOX[k][2]*350/BOX[k][3];h=350 if w<=370 else 350*370/w;g,w=fit(k,0,0,h);A['icon']=S(512,512,f'<rect width="512" height="512" fill="#fff"/><g transform="translate({256-w/2:.1f} {256-h/2:.1f})">{g}</g>',e);return A
if __name__=='__main__':
    from playwright.sync_api import sync_playwright
    css=''.join(open(f,encoding='utf8').read().replace('url(./','url(file://'+os.path.dirname(f)+'/') for f in glob.glob(os.environ.get('KR','/none')+'/[67]00.css'))
    with sync_playwright() as p:
        b=p.chromium.launch()
        def shot(svg,w,h,out,bg=None):
            g=b.new_page(viewport=dict(width=round(w),height=round(h)));g.set_content(f'<style>*{{margin:0}}body{{{"background:"+bg if bg else ""}}}svg{{display:block;width:{w}px;height:{h}px}}</style>'+svg);g.screenshot(path=out,omit_background=not bg);g.close()
        for k,x in D.items():
            O=f'{R}/{x["dir"]}/ci';os.makedirs(O,exist_ok=True);A=logos(k,x['en'])
            for n,v in A.items():open(f'{O}/{n}.svg','w').write(v)
            for n in('logo-v','logo-h','mark','logo-v-white','logo-v-black'):w,h=map(float,re.search(r'viewBox="0 0 (\d+) (\d+)"',A[n]).groups());z=1200/w;shot(A[n],1200,round(h*z),f'{O}/{n}.png')
            for n in(180,192,512,1024):shot(A['icon'],n,n,f'{O}/icon-{n}.png','#fff')
            # 홈마다 쓰던 이름의 파일도 새 마크로 바꾼다
            for f in x['old']:
                q=f'{R}/{x["dir"]}/{f}'
                if f.endswith('.svg'):open(q,'w').write(A['mark'])
                elif f.startswith('icon'):shot(A['icon'],int(re.search(r'\d+',f)[0]),int(re.search(r'\d+',f)[0]),q,'#fff')
                else:n=512 if '512' in f else 192;shot(A['mark'] if n==192 else A['icon'],n,n,q,None if n==192 else '#fff')
            open('/tmp/og.html','w',encoding='utf8').write(f'<meta charset=utf-8><style>{css}*{{margin:0;box-sizing:border-box}}body{{width:1200px;height:630px;background:#fff;color:{x["ink"]};display:grid;grid-template-columns:500px 1fr;align-items:center;font-family:"IBM Plex Sans KR","Noto Sans CJK KR",sans-serif}}.l svg{{display:block;width:320px;height:400px;margin:0 auto}}h1{{font-size:66px;font-weight:700;line-height:1.25;letter-spacing:-.03em;word-break:keep-all}}p{{font-size:31px;margin-top:22px;line-height:1.45;word-break:keep-all;padding-right:50px}}i{{position:absolute;left:0;right:0;bottom:0;height:22px;background:{x["bar"]}}}</style><div class="l">{A["logo-v"]}</div><div><h1>{x["ko"]}</h1><p>{x["sub"]}</p></div><i></i>')
            g=b.new_page(viewport=dict(width=1200,height=630));g.goto('file:///tmp/og.html');g.wait_for_timeout(700);g.screenshot(path=f'{R}/{x["dir"]}/og.png');g.close()
        b.close()
    print('CI',len(D))
