"""AI 솔루션 체크 로고를 벡터로 만든다. python3 solutioncheck_ci.py <Pretendard 폴더> <나갈 폴더>. 결과 logo.svg 는 홈에서 쓴다."""
import sys,os
from fontTools.ttLib import TTFont
from fontTools.pens.svgPathPen import SVGPathPen
from fontTools.pens.transformPen import TransformPen
from fontTools.pens.boundsPen import BoundsPen
B,C,N='#1A54FF','#00D4FF','#0A192F'
_P=[(250,272,79,0),(592,357,65,1),(133,583,72,1),(358,575,60,0),(276,885,76,0),(538,843,62,1)]
def mark(b=B,c=C,n=N,l1='#12B0EC',l2='#1286DA'):
    L=''.join(f'<path stroke="{k}" d="M{_P[i][0]} {_P[i][1]}L{_P[j][0]} {_P[j][1]}"/>' for i,j,k in((0,3,l1),(3,4,l1),(0,1,l2),(1,3,l2),(2,3,l2),(3,5,l2),(4,5,l2)))
    return f'<path fill="{b}" d="M640 50V137Q490 217 355 257L325 188Q485 137 640 50ZM195 365 250 388 226 511 167 487ZM177 672 246 658 277 775 218 800ZM355 943 412 908Q520 998 640 1043V1130Q475 1062 355 943Z"/><path fill="{n}" d="M640 50Q790 137 975 203L912 262Q770 217 640 137ZM1110 425 1022 518C1012 815 905 932 640 1043V1130C965 998 1118 800 1110 425Z"/><g fill="none" stroke-width="23">{L}</g>'+''.join(f'<circle cx="{x}" cy="{y}" r="{r}" fill="{b if k else c}"/>' for x,y,r,k in _P)+f'<path fill="{c}" d="M1077 150 1122 195 667 706 497 545 543 495 657 605Z"/><path fill="{b}" d="M1150 215 1203 270 669 808 450 578 490 545 667 706Z"/>'
def _g(font):
    f=TTFont(font);gs=f.getGlyphSet();cm=f.getBestCmap()
    def bb(n):
        p=BoundsPen(gs);gs[n].draw(p);return p.bounds
    return f,gs,cm,bb
def word(font,t,x,y,h,w,ref=0):
    f,gs,cm,bb=_g(font);g=[cm[ord(c)] for c in t]
    bs=[bb(n) for n in g];lo=min(b[1] for b in bs);hi=max(b[3] for b in bs);s=h/(hi-lo);ink=[(b[2]-b[0])*s for b in bs];gap=(w-sum(ink))/(len(t)-1);o='';cx=x
    for n,b,i in zip(g,bs,ink):
        p=SVGPathPen(gs,lambda v:f'{v:.1f}'.rstrip('0').rstrip('.'));gs[n].draw(TransformPen(p,(s,0,0,-s,cx-b[0]*s,y+hi*s)));o+=p.getCommands();cx+=i+gap
    return o
def line(font,t,x,y,h,w):
    """띄어쓰기가 있는 글. 글자 본래 너비에 자간만 고르게 더해 너비 w에 맞춘다."""
    f,gs,cm,bb=_g(font);g=[cm[ord(c)] for c in t];bs=[bb(n) for n in g];K=[b for b in bs if b];lo=min(b[1] for b in K);hi=max(b[3] for b in K);s=h/(hi-lo);ad=[gs[n].width for n in g]
    sp=(w/s-(sum(ad)-bs[0][0]-(ad[-1]-bs[-1][2])))/(len(g)-1);o='';cx=x/s-bs[0][0]
    for n,a in zip(g,ad):
        p=SVGPathPen(gs,lambda v:f'{v:.1f}'.rstrip('0').rstrip('.'));gs[n].draw(TransformPen(p,(s,0,0,-s,cx*s,y+hi*s)));o+=p.getCommands();cx+=a+sp
    return o
if __name__=='__main__':
    F,O=sys.argv[1:];os.makedirs(O,exist_ok=True)
    K=lambda *a:line(F+'/Pretendard-Bold.otf','AI 솔루션 체크',*a);E=lambda *a:line(F+'/Pretendard-Medium.otf','AI SOLUTION CHECK',*a)
    def sv(n,vb,b,bg=''):open(f'{O}/{n}.svg','w').write(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="{vb}" role="img" aria-label="AI 솔루션 체크 AI SOLUTION CHECK">{bg}{b}</svg>')
    h=K(1350,182,483,3030)+E(1350,770,215,3020);v=K(-540,1250,372,2340)+E(-540,1710,166,2330);W=mark(B,C,'#fff','#4CC8F5','#4CA6F5')
    sv('logo','20 20 4400 1140',mark()+f'<path fill="#0a0a0a" d="{h}"/>');sv('logo-white','20 20 4400 1140',W+f'<path fill="#fff" d="{h}"/>')
    sv('logo-vertical','-600 0 2460 1920',mark()+f'<path fill="#0a0a0a" d="{v}"/>');sv('mark','20 10 1220 1160',mark())
    sv('logo-mono','20 20 4400 1140',mark(N,N,N,N,N)+f'<path fill="{N}" d="{h}"/>')
    sv('app-icon','-205 -250 1680 1680',mark(B,C,B,'#4CC8F5','#4CA6F5'),f'<rect x="-205" y="-250" width="1680" height="1680" rx="330" fill="{N}"/>')
