# 마침표 DONE CLASS 로고를 선 그림(SVG)으로 만든다. 글자는 모두 선으로 바꿔 글꼴이 없어도 같게 보인다.
import sys,os
from fontTools.ttLib import TTFont
from fontTools.varLib.instancer import instantiateVariableFont as iv
from fontTools.pens.svgPathPen import SVGPathPen
from fontTools.pens.transformPen import TransformPen
N='#0B192C';G='#D4AF37'
MO=iv(TTFont('/usr/share/fonts/truetype/google-fonts/ofl/montserrat/Montserrat[wght].ttf'),{'wght':800})
def kr(p,num,**v):
    f=TTFont(p,fontNumber=num) if num is not None else TTFont(p)
    return iv(f,v) if v else f
KP=os.environ['KR_FONT'];KB=kr(KP,int(os.environ.get('KR_NUM','-1')) if 'KR_NUM' in os.environ else None,**({'wght':900} if 'fvar' in TTFont(KP,fontNumber=int(os.environ.get('KR_NUM','0'))) else {}))
KM=KB
def text(f,s,x,y,z,sp=0):
    gs=f.getGlyphSet();cm=f.getBestCmap();k=z/f['head'].unitsPerEm;o=[]
    for c in s:
        g=gs[cm[ord(c)]];p=SVGPathPen(gs,ntos=lambda v:f'{v:.1f}'.rstrip('0').rstrip('.'));g.draw(TransformPen(p,(k,0,0,-k,x,y)));o.append(p.getCommands());x+=g.width*k+sp
    return ''.join(o),x-sp
def mark(n=N,g=G,t=''):
    return f'<g{t}><path fill="{n}" d="M52 39H342A347 347 0 0 1 522 92L446 167A243 243 0 0 0 342 143H155V258L52 358ZM654 237A347 347 0 0 1 342 733H232A135 135 0 0 0 264 630H342A243 243 0 0 0 577 315ZM84 394L157 321L258 420L639 39L712 112L258 566Z"/><circle fill="{g}" cx="126" cy="646" r="89"/></g>'
def svg(w,h,b,bg=None):return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w:.0f} {h:.0f}" role="img" aria-label="마침표 DONE CLASS">'+(f'<rect width="100%" height="100%" fill="{bg}"/>' if bg else '')+b+'</svg>'
def main(n):
    a,x1=text(KB,'마침표',0,0,300,-6);b,x2=text(MO,'DONE CLASS',0,0,250,5)
    return a,x1,b,x2
def sig(n):
    a,x1,b,x2=main(n);W=800+x2+20
    return W,760,mark(n)+f'<path fill="{n}" transform="translate(826 345)" d="{a}"/><path fill="{n}" transform="translate(826 640)" d="{b}"/>'
def horiz(n):
    a,x1=text(KB,'마침표',0,0,380,-8);b,x2=text(MO,'DONE CLASS',0,0,320,6)
    return 830+x1+90+x2+20,760,mark(n)+f'<path fill="{n}" transform="translate(830 525)" d="{a}"/><path fill="{n}" transform="translate({830+x1+90:.0f} 515)" d="{b}"/>'
def vert(n):
    a,x1=text(KB,'마침표',0,0,330,-6);b,x2=text(MO,'DONE CLASS',0,0,146,3);W=max(x1,x2,760)+40
    return W,1300,mark(n,t=f' transform="translate({(W-764)/2:.0f} 0)"')+f'<path fill="{n}" transform="translate({(W-x1)/2:.0f} 1080)" d="{a}"/><path fill="{n}" transform="translate({(W-x2)/2:.0f} 1265)" d="{b}"/>'
if __name__=='__main__':
    o=sys.argv[1];w=lambda f,s:open(f'{o}/{f}.svg','w').write(s)
    w('mark',svg(764,772,mark()));w('mark-white',svg(764,772,mark('#fff')))
    for k,f in(('signature',sig),('horizontal',horiz),('vertical',vert)):
        for s,c in(('',N),('-white','#fff')):W,H,b=f(c);w(k+s,svg(W,H,b))
    w('app-icon',svg(1024,1024,mark('#fff',t=' transform="translate(166 164) scale(.9)"'),N))
