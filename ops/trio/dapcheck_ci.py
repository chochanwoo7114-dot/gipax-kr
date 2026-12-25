"""답체크 로고를 벡터로 만든다. python3 dapcheck_ci.py <Pretendard 폴더> <나갈 폴더>. 결과 logo.svg 는 홈에서 쓴다."""
import sys,os
from fontTools.ttLib import TTFont
from fontTools.pens.svgPathPen import SVGPathPen
from fontTools.pens.transformPen import TransformPen
B,C,N='#1E60FF','#00C2FF','#0B192C'
def mark(b=B,c=C,n=N):return f'<path fill="{b}" d="M408 60H135A98 98 0 0 0 37 158V367A98 98 0 0 0 133 465V560C165 525 180 500 180 466V409H135A42 42 0 0 1 93 367V160A42 42 0 0 1 135 118H354Z"/><path fill="{n}" d="M568 186V380A85 85 0 0 1 483 465H265L133 560C165 525 180 500 180 466L250 409H470A43 43 0 0 0 513 366V242Z"/><path fill="{b}" d="M180 207 299 312 250 359 139 248ZM470 39 512 80 347 250 307 209Z"/><path fill="{c}" d="M288 227 350 289 577 58 614 97 350 370 247 270Z"/>'
def word(font,t,x,y,h,w,ref):
    f=TTFont(font);gs=f.getGlyphSet();cm=f.getBestCmap();g=[cm[ord(c)] for c in t]
    from fontTools.pens.boundsPen import BoundsPen
    def bb(n):
        p=BoundsPen(gs);gs[n].draw(p);return p.bounds
    bs=[bb(n) for n in g];lo=min(b[1] for b in bs);hi=max(b[3] for b in bs);s=h/(hi-lo);ink=[(b[2]-b[0])*s for b in bs];gap=(w-sum(ink))/(len(t)-1);o='';cx=x
    for n,b,i in zip(g,bs,ink):
        p=SVGPathPen(gs,lambda v:f'{v:.1f}'.rstrip('0').rstrip('.'));gs[n].draw(TransformPen(p,(s,0,0,-s,cx-b[0]*s,y+hi*s)));o+=p.getCommands();cx+=i+gap
    return o
if __name__=='__main__':
    F,O=sys.argv[1:];os.makedirs(O,exist_ok=True)
    K=lambda x,y,h,w:word(F+'/Pretendard-ExtraBold.otf','답체크',x,y,h,w,0);E=lambda x,y,h,w:word(F+'/Pretendard-SemiBold.otf','DAPCHECK',x,y,h,w,0)
    def sv(n,vb,b,bg=''):
        open(f'{O}/{n}.svg','w').write(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="{vb}" role="img" aria-label="답체크 DAPCHECK">{bg}{b}</svg>')
    h1,h2=K(706,70,290,800),E(712,405,98,790);v1,v2=K(-40,640,250,730),E(-36,935,86,720)
    sv('logo','20 20 1510 560',mark()+f'<path fill="#0a0a0a" d="{h1}"/><path fill="{N}" d="{h2}"/>');sv('logo-white','20 20 1510 560',mark(B,C,'#fff')+f'<path fill="#fff" d="{h1}{h2}"/>',)
    sv('logo-vertical','-60 20 770 1020',mark()+f'<path fill="#0a0a0a" d="{v1}"/><path fill="{N}" d="{v2}"/>');sv('mark','0 0 650 600',mark())
    sv('logo-mono','20 20 1510 560',mark(N,N,N)+f'<path fill="{N}" d="{h1}{h2}"/>')
    sv('app-icon','-105 -130 860 860',mark(B,C,'#fff'),f'<rect x="-105" y="-130" width="860" height="860" rx="170" fill="{N}"/>')
