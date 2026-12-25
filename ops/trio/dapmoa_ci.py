"""답모아 로고를 벡터로 만든다. python3 dapmoa_ci.py <Pretendard 폴더> <나갈 폴더>"""
import sys,os;sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from solutioncheck_ci import word
N,M,G='#243160','#00C896','#FF9F1C'
def mark(n=N,m=M,g=G):return f'<path fill="{n}" d="M82 46H264A36 36 0 0 1 300 82V198A36 36 0 0 1 264 234H158L92 288V234H82A36 36 0 0 1 46 198V82A36 36 0 0 1 82 46ZM327 55A243 243 0 0 1 429 93L399 125A198 198 0 0 0 327 98ZM505 169A243 243 0 0 1 540 265H495A198 198 0 0 0 476 199ZM64 311H107A198 198 0 0 0 125 377L95 407A243 243 0 0 1 64 311ZM275 519A243 243 0 0 1 173 481L201 451A198 198 0 0 0 275 477Z"/><path fill="{m}" d="M497 52 545 99 428 217 458 260 334 267 337 145 379 171ZM107 521 59 471 177 352 145 315 266 309 262 434 224 406Z"/><path fill="{g}" d="M337 340H443L508 288V340H519A36 36 0 0 1 555 376V490A36 36 0 0 1 519 526H501V578L437 526H337A36 36 0 0 1 301 490V376A36 36 0 0 1 337 340Z"/>'
if __name__=='__main__':
    F,O=sys.argv[1:];os.makedirs(O,exist_ok=True)
    K=lambda x,y,h,w:word(F+'/Pretendard-Bold.otf','답모아',x,y,h,w,0);E=lambda x,y,h,w:word(F+'/Pretendard-SemiBold.otf','DAPMOA',x,y,h,w,0)
    def sv(n,vb,b,bg=''):open(f'{O}/{n}.svg','w').write(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="{vb}" role="img" aria-label="답모아 DAPMOA">{bg}{b}</svg>')
    h1,h2=K(659,80,264,746),E(682,390,103,698);v1,v2=K(-35,640,235,670),E(-10,915,90,620)
    sv('logo','30 30 1390 565',mark()+f'<path fill="#0a0a0a" d="{h1}{h2}"/>');sv('logo-white','30 30 1390 565',mark('#fff')+f'<path fill="#fff" d="{h1}{h2}"/>')
    sv('logo-vertical','-60 30 720 990',mark()+f'<path fill="#0a0a0a" d="{v1}{v2}"/>');sv('mark','20 15 565 590',mark())
    sv('logo-mono','30 30 1390 565',mark(N,N,N)+f'<path fill="{N}" d="{h1}{h2}"/>')
    sv('app-icon','-110 -98 820 820',mark('#fff'),f'<rect x="-110" y="-98" width="820" height="820" rx="165" fill="{N}"/>')
