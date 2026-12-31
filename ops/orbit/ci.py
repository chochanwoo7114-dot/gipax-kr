"""GIPAX ORBIT(지팍스 오르빗) CI 파일 만들기. python3 ops/orbit/ci.py (로고를 고쳤을 때만)
마크의 원과 타원은 대표가 주신 원본(ci/original-ko.png, original-en.png)에서 자리와 굵기를 재어 그대로 다시 그렸다. 글자는 자유롭게 쓸 수 있는 Noto Sans KR 과 Montserrat 의 외곽선이다."""
import os,glob
D=os.path.dirname(os.path.abspath(__file__));R=os.path.dirname(os.path.dirname(D));O=R+'/brand/orbit'
N,B,RED='#071a2f','#2661e8','#ff2c3c'
FN='/usr/share/fonts/opentype/noto/NotoSansCJK-Bold.ttc';FM=os.environ.get('MONT','/home/claude/f/node_modules/@fontsource/montserrat/files')
def mark(n=N,p='o',one=None):
    T='rotate(-39.8 512 443)';e=lambda x,y,a='':f'<ellipse cx="512" cy="443" rx="{x}" ry="{y}" transform="{T}" {a}/>'
    c=lambda r,a='':f'<circle cx="512" cy="443.5" r="{r}" {a}/>'
    half='M204 443A308 {0} 0 0 0 820 443L900 443V700H100V443Z'
    d=f'''<defs><linearGradient id="{p}t" gradientUnits="userSpaceOnUse" x1="285" y1="640" x2="745" y2="250"><stop stop-color="#2058e4"/><stop offset=".45" stop-color="#1a72e4"/><stop offset="1" stop-color="#03b1ea"/></linearGradient><linearGradient id="{p}g" gradientUnits="userSpaceOnUse" x1="512" y1="372" x2="500" y2="520"><stop stop-color="#02ccfb"/><stop offset="1" stop-color="#2060e6"/></linearGradient><linearGradient id="{p}l" gradientUnits="userSpaceOnUse" x1="512" y1="443" x2="566" y2="388"><stop stop-color="#1d83ea"/><stop offset="1" stop-color="#02ccfb"/></linearGradient>'''
    for k,x,y in((1,354.7,293.3),(2,669.3,593.3)):d+=f'<radialGradient id="{p}{k}" gradientUnits="userSpaceOnUse" cx="{x}" cy="{y}" r="265"><stop offset=".08" stop-color="#00cefb"/><stop offset=".55" stop-color="#1590ec"/><stop offset="1" stop-color="#205fe6"/></radialGradient>'
    d+=f'<linearGradient id="{p}k" gradientUnits="userSpaceOnUse" x1="512" y1="372" x2="512" y2="426"><stop stop-color="#2f86f4"/><stop offset="1" stop-color="#0adfff"/></linearGradient><linearGradient id="{p}m" gradientUnits="userSpaceOnUse" x1="262" y1="0" x2="762" y2="0"><stop stop-color="#233a99" stop-opacity="0"/><stop offset=".22" stop-color="#233a99" stop-opacity=".9"/><stop offset=".78" stop-color="#233a99" stop-opacity=".9"/><stop offset="1" stop-color="#233a99" stop-opacity="0"/></linearGradient>'
    F=f'<g transform="{T}"><path d="M200 396L191 440A321 114 0 0 0 833 440L824 396H722L757 440A245 50 0 0 1 267 440L302 396Z"/></g>'   # 앞 고리와 그 둘레의 틈
    d+=f'''<mask id="{p}a" maskUnits="userSpaceOnUse" x="200" y="150" width="640" height="600"><path fill="#fff" d="M200 150h640v600H200Z"/>{e(319,110.5)}</mask><mask id="{p}b" maskUnits="userSpaceOnUse" x="200" y="150" width="640" height="600"><path fill="#fff" d="M200 150h640v600H200Z"/>{F}</mask><mask id="{p}d" maskUnits="userSpaceOnUse" x="200" y="150" width="640" height="600"><path fill="#fff" d="M200 150h640v600H200Z"/>{c(146)}</mask><mask id="{p}e" maskUnits="userSpaceOnUse" x="200" y="150" width="640" height="600"><path fill="#fff" d="M200 150h640v600H200Z"/>{c(130)}</mask><clipPath id="{p}f"><path transform="{T}" d="M190 430H834V570H190Z"/></clipPath><clipPath id="{p}h"><path transform="{T}" d="M190 300H834V443.6H190Z"/></clipPath><clipPath id="{p}i">{e(256.4,65.5)}</clipPath></defs>'''
    q=lambda v:one or v
    ring='M{}'
    t='M512 443m-308.2 0a308.2 99.6 0 1 0 616.4 0a308.2 99.6 0 1 0-616.4 0ZM512 443m-256.4 0a256.4 65.5 0 1 0 512.8 0a256.4 65.5 0 1 0-512.8 0Z'
    tube=lambda f:f'<path fill="{f}" fill-rule="evenodd" transform="{T}" d="{t}"/>'
    deep='#233a99'
    b=f'''<g fill="none" stroke-width="17"><path mask="url(#{p}a)" stroke="{q(f'url(#{p}1)')}" d="M512 226A217.5 217.5 0 0 1 700 334M512 226A217.5 217.5 0 0 0 320 545"/><path mask="url(#{p}a)" stroke="{q(f'url(#{p}2)')}" d="M512 661A217.5 217.5 0 0 1 330 560M512 661A217.5 217.5 0 0 0 704 342"/><g clip-path="url(#{p}i)"><path mask="url(#{p}b)" stroke="{q(deep)}" d="M600 244A217.5 217.5 0 0 1 716 368M308 519A217.5 217.5 0 0 0 424 643"/></g></g>
<g fill="none" stroke="{q('#7a36ee')}" stroke-width="10.5" stroke-linecap="round"><path d="M338 440A174 174 0 0 1 512 269.5M686 447A174 174 0 0 1 512 617.5"/></g><g fill="{q('#7a36ee')}"><circle cx="512" cy="269" r="14.5"/><circle cx="512" cy="617.5" r="14.5"/></g>
<g fill="none" stroke="{q(n)}"><g mask="url(#{p}e)"><g mask="url(#{p}b)">{e(186.5,47.8,'stroke-width="10.5"')}</g></g><g mask="url(#{p}b)">{c(125.7,'stroke-width="20"')}</g></g>
<g clip-path="url(#{p}h)"><g mask="url(#{p}d)">{tube(q(f'url(#{p}t)'))}'''
    if not one:b+=f'<path fill="{deep}" fill-rule="evenodd" transform="{T}" d="M521.6 446m-272 0a272 80 0 1 0 544 0a272 80 0 1 0-544 0ZM512 443m-256.4 0a256.4 65.5 0 1 0 512.8 0a256.4 65.5 0 1 0-512.8 0Z"/>'+tube(f'url(#{p}m)')+e(282.4,84.7,f'fill="none" stroke="url(#{p}k)" stroke-width="6"')
    b+=f'''</g></g><g clip-path="url(#{p}f)">{tube(q(f'url(#{p}t)'))}'''
    if not one:b+=e(282.4,84.7,f'fill="none" stroke="url(#{p}k)" stroke-width="7"')
    b+=f'''</g>
<g mask="url(#{p}b)" fill="none" stroke-width="20.5"><path stroke="{q(f'url(#{p}g)')}" d="M563 391A73 73 0 1 0 512 516.5A73 73 0 0 0 585 443.5"/><path stroke="{q('#1a86eb')}" d="M512 443.5H595"/></g><path stroke="{q(f'url(#{p}l)')}" stroke-width="12.5" d="M512 443L607 347"/>
<g fill="{q('#02cdfb')}"><circle cx="354.7" cy="293.3" r="23"/><circle cx="669.3" cy="593.3" r="23"/><circle cx="563.3" cy="391" r="19"/></g>'''+('' if one else '<circle cx="377" cy="622.5" r="11.7" fill="#0adfff"/>')+f'<circle cx="512" cy="443.5" r="25.3" fill="{q(RED)}"/>'
    return d+b
def small(n=N,p='s'):
    """32픽셀 아래에서 쓰는 단순한 마크: 가운데 G와 고리 하나만 남긴다"""
    T='rotate(-39.8 512 443)'
    return f'''<defs><linearGradient id="{p}t" gradientUnits="userSpaceOnUse" x1="285" y1="640" x2="745" y2="250"><stop stop-color="#2058e4"/><stop offset="1" stop-color="#03b1ea"/></linearGradient><mask id="{p}a" maskUnits="userSpaceOnUse" x="200" y="150" width="640" height="600"><path fill="#fff" d="M200 150h640v600H200Z"/><path transform="{T}" d="M170 440A342 142 0 0 0 854 440H746A234 34 0 0 1 278 440Z"/></mask><mask id="{p}b" maskUnits="userSpaceOnUse" x="200" y="150" width="640" height="600"><path fill="#fff" d="M200 150h640v600H200Z"/><circle cx="512" cy="443" r="190"/></mask><clipPath id="{p}f"><path transform="{T}" d="M170 440H854V620H170Z"/></clipPath></defs><g fill="none"><g mask="url(#{p}a)"><circle cx="512" cy="443" r="158" stroke="{n}" stroke-width="46"/></g><g mask="url(#{p}b)"><ellipse cx="512" cy="443" rx="280" ry="86" transform="{T}" stroke="url(#{p}t)" stroke-width="44"/></g><g clip-path="url(#{p}f)"><ellipse cx="512" cy="443" rx="280" ry="86" transform="{T}" stroke="url(#{p}t)" stroke-width="44"/></g></g><circle cx="512" cy="443" r="62" fill="{RED}"/>'''
def text(f,t,x0,x1,top,bot,track=None,num=0):
    """글자 외곽선을 원본의 자리(왼쪽, 오른쪽, 위, 아래)에 맞춘다"""
    from fontTools.ttLib import TTFont;from fontTools.pens.svgPathPen import SVGPathPen;from fontTools.pens.transformPen import TransformPen;from fontTools.pens.boundsPen import BoundsPen
    q=TTFont(f,fontNumber=num) if f.endswith('ttc') else TTFont(f);g=q.getGlyphSet();cm=q.getBestCmap();L=[];x=0
    def lay(sp):
        x=0;o=[]
        for ch in t:o.append((cm[ord(ch)],x));x+=g[cm[ord(ch)]].width+sp
        return o
    def bb(o):
        b=[1e9,1e9,-1e9,-1e9]
        for k,x in o:
            p=BoundsPen(g);g[k].draw(p)
            if p.bounds:b=[min(b[0],p.bounds[0]+x),min(b[1],p.bounds[1]),max(b[2],p.bounds[2]+x),max(b[3],p.bounds[3])]
        return b
    b=bb(lay(0));s=(bot-top)/(b[3]-b[1]);sp=((x1-x0)/s-(b[2]-b[0]))/(len(t)-1);o=lay(sp);b=bb(o);p=SVGPathPen(g,ntos=lambda v:f'{v:.1f}'.rstrip('0').rstrip('.'))
    for k,x in o:g[k].draw(TransformPen(p,(s,0,0,-s,x0+(x-b[0])*s,bot+b[1]*s)))
    return p.getCommands()
K1=lambda:text(FN,'지팍스',228,497,723,815,num=1);K2=lambda:text(FN,'오르빗',529,794,726,815,num=1)
SB=lambda:text(FM+'/montserrat-latin-500-normal.woff2','GIPAX ORBIT',334,691,842,877)
E1=lambda:text(FM+'/montserrat-latin-700-normal.woff2','GIPAX',162,493,732,806);E2=lambda:text(FM+'/montserrat-latin-400-normal.woff2','ORBIT',535,861,732,806)
ko=lambda n=N,b=B:f'<path fill="{n}" d="{K1()}"/><path fill="{b}" d="{K2()}"/><path fill="{n}" d="{SB()}"/>'
en=lambda n=N,b=B:f'<path fill="{n}" d="{E1()}"/><path fill="{b}" d="{E2()}"/>'
S=lambda vb,b,t='지팍스 오르빗(GIPAX ORBIT)':f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="{vb}" role="img" aria-label="{t}"><title>{t}</title>{b}</svg>'.replace('\n','')
VM='262 210 500 466';VK='212 204 600 690';VE='146 204 732 618'
HK=lambda n,b,m:m+f'<g transform="translate(330 -1206) scale(2.05)">{ko(n,b)}</g>';VHK='262 210 1710 466'
HE=lambda n,b,m:m+f'<g transform="translate(470 -1134) scale(2.05)">{en(n,b)}</g>';VHE='262 210 1980 466'
WB='#6fb3ff'
ic=lambda m,k=.86:f'<rect width="512" height="512" rx="96" fill="#fff"/><g transform="translate(256 256) scale({k}) translate(-512 -443)">{m}</g>'
def A():
    m,w=mark(),mark('#fff')
    return {'mark':S(VM,m),'mark-white':S(VM,w),'mark-navy':S(VM,mark(one=N)),'mark-one-white':S(VM,mark(one='#fff')),'mark-small':S('240 171 544 544',small()),'mark-small-white':S('240 171 544 544',small('#fff')),
    'logo':S(VK,m+ko()),'logo-white':S(VK,w+ko('#fff',WB)),'logo-en':S(VE,m+en()),'logo-en-white':S(VE,w+en('#fff',WB)),'logo-h':S(VHK,HK(N,B,m)),'logo-h-white':S(VHK,HK('#fff',WB,w)),'logo-h-en':S(VHE,HE(N,B,m)),'logo-h-en-white':S(VHE,HE('#fff',WB,w)),'icon':S('0 0 512 512',ic(m)),'badge':S('0 0 512 512',ic(small(),.8))}
SQ=lambda b:S('262 193 500 500',b)
def swap(a):
    """예전 로고가 있던 자리에 같은 이름으로 새 로고를 넣는다. 주소가 그대로라 화면을 고치지 않아도 바뀐다"""
    m,w=mark(),mark('#fff');W=lambda f,v:open(R+'/'+f,'w',encoding='utf8').write(v)
    W('gipax-mark.svg',SQ(m));W('gipax-mark-w.svg',SQ(w));W('gipax-h.svg',a['logo-h']);W('gipax-h-w.svg',a['logo-h-white']);W('gipax-ci.svg',a['logo'])
    for f in('mark','mark-white','mark-navy','logo','logo-white','logo-h','logo-h-white','icon'):W(f'total/ci/{f}.svg',a[f])
    W('total/mark.svg',a['icon'])
    import shutil
    for f in('mark','mark-white','mark-navy','logo','logo-white','logo-h','logo-h-white','icon-1024','icon-180'):shutil.copy(f'{O}/{f}.png',f'{R}/total/ci/{f}.png')
    for z in(192,512):
        for f in(f'gipax-ci-{z}.png',f'icon-{z}.png'):shutil.copy(f'{O}/icon-{z}.png',R+'/'+f)
def og(b,out,h,sub,band=''):
    c="'Hahmlet','Noto Serif CJK KR','Noto Sans CJK KR',serif"
    fs=''.join(open(f,encoding='utf8').read().replace('url(./','url(file://'+os.path.dirname(f)+'/') for f in glob.glob(os.environ.get('HAHMLET','/none')+'/*800.css'))
    g=b.new_page(viewport=dict(width=1200,height=630));open('/tmp/og.html','w',encoding='utf8').write(f'<meta charset=utf-8><style>{fs}*{{margin:0;box-sizing:border-box}}body{{width:1200px;height:630px;background:#fff;color:{N};display:grid;grid-template-columns:510px 1fr;align-items:center}}.l svg{{display:block;width:390px;margin:0 auto}}h1{{font:800 60px/1.3 {c};word-break:keep-all}}p{{font:500 28px/1.5 "Noto Sans CJK KR";margin-top:18px}}.b{{position:absolute;left:0;right:0;bottom:0;height:38px;display:flex}}</style><div class="l">{A()["logo"]}</div><div><h1>{h}</h1><p>{sub}</p></div>{band}');g.goto('file:///tmp/og.html');g.wait_for_timeout(900);g.screenshot(path=R+'/'+out);g.close()
if __name__=='__main__':
    os.makedirs(O,exist_ok=True);a=A()
    for k,v in a.items():open(f'{O}/{k}.svg','w',encoding='utf8').write(v)
    from playwright.sync_api import sync_playwright
    with sync_playwright() as p:
        b=p.chromium.launch()
        def shot(svg,w,h,out,bg=None):
            g=b.new_page(viewport=dict(width=w,height=h));g.set_content(f'<style>*{{margin:0}}body{{{"background:"+bg if bg else ""}}}svg{{display:block;width:{w}px;height:{h}px}}</style>'+svg);g.screenshot(path=out,omit_background=not bg);g.close()
        for k,v in a.items():
            if k=='icon':continue
            x=v.split('viewBox="')[1].split('"')[0].split();shot(v,int(1000*float(x[2])/float(x[3])) if float(x[2])<float(x[3])*2 else 1200,1000 if float(x[2])<float(x[3])*2 else int(1200*float(x[3])/float(x[2])),f'{O}/{k}.png')
        for z in(1024,512,192,180,96):shot(a['icon'],z,z,f'{O}/icon-{z}.png','#fff' if z==180 else None)
        swap(a);sb=''.join(f'<i style="flex:{q};background:{c}"></i>' for q,c in((3,'#d6301f'),(6,'#f6b40e'),(5,'#1f5fc4'),(6,'#0e7c5a'),(4,'#f29cb7'),(5,'#6a2c91'),(8,'#7cc6c3'),(9,N)))
        og(b,'total/og.png','대한민국 대표<br>홈 500 + 앱 5,000<br>GIPAX ORBIT에<br>다 모았다','','<div class="b">'+sb+'</div>');og(b,'og.png','막힌 자리에서<br>다음 한 걸음','중소기업 AI 전환과 업종별 프로그램')
        b.close()
    print('CI',len(a))
