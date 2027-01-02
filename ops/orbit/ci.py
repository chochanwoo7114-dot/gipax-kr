"""GIPAX ORBIT(지팍스 오르빗) CI 파일 만들기. python3 ops/orbit/ci.py (로고를 고쳤을 때만)
마크의 원과 타원은 대표가 2027-01-03 에 주신 원본(ci/original-2027.png)에서 자리와 굵기를 재어 그대로 다시 그렸다. 영문은 원본 글자의 외곽선, 한글은 Noto Sans KR 의 외곽선이다."""
import os,glob
D=os.path.dirname(os.path.abspath(__file__));R=os.path.dirname(os.path.dirname(D));O=R+'/brand/orbit'
N,B,RED='#071a2f','#2661e8','#ff2c3c'
FN='/usr/share/fonts/opentype/noto/NotoSansCJK-Bold.ttc';FM=os.environ.get('MONT','/home/claude/f/node_modules/@fontsource/montserrat/files')
import sys;sys.path.insert(0,D);import mark27 as M7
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
T1,T2='#0a2450','#0b7fae';W1,W2='#ffffff','#7fe3f5'
K1=lambda:text(FN,'지팍스',236,500,674,772,num=1);K2=lambda:text(FN,'오르빗',532,788,677,772,num=1)
def ko(n=T1,b=T2,p='w'):return f'<path fill="{n}" d="{K1()}"/><path fill="{b}" d="{K2()}"/>'+M7.word(n,b if n==W1 else '#08508a',p,(314,806,.35))
def en(n='#08508a',b=T1,p='w'):return M7.word(n,b,p)
S=lambda vb,b,t='지팍스 오르빗(GIPAX ORBIT)':f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="{vb}" role="img" aria-label="{t}"><title>{t}</title>{b}</svg>'.replace('\n','')
VM='252 122 520 520';VK='168.5 115 687 790';VE='44 115 936 790'
fit=lambda m:f'<g transform="translate(262 210) scale(.896) translate(-252 -122)">{m}</g>'
HK=lambda n,b,m:fit(m)+f'<g transform="translate(332 -1060) scale(1.96)">{ko(n,b)}</g>';VHK='262 210 1710 466'
HE=lambda n,b,m:fit(m)+f'<g transform="translate(365 -917.5) scale(1.75)">{en(n,b)}</g>';VHE='262 210 1480 466'
ic=lambda m,k=.86:f'<rect width="512" height="512" rx="96" fill="#fff"/><g transform="translate(256 256) scale({k}) translate(-512 -382)">{m}</g>'
def A():
    m,w=M7.mark(),M7.mark('o',True);s,z=M7.small(),M7.small('s',True);q='262 132 500 500'
    return {'mark':S(VM,m),'mark-white':S(VM,w),'mark-navy':S(VM,M7.mono(T1)),'mark-one-white':S(VM,M7.mono('#fff')),'mark-small':S(q,s),'mark-small-white':S(q,z),
    'logo':S(VK,m+ko()),'logo-white':S(VK,w+ko(W1,W2)),'logo-en':S(VE,m+en()),'logo-en-white':S(VE,w+en(W1,W2)),'logo-h':S(VHK,HK(T1,T2,m)),'logo-h-white':S(VHK,HK(W1,W2,w)),'logo-h-en':S(VHE,HE('#08508a',T1,m)),'logo-h-en-white':S(VHE,HE(W1,W2,w)),'icon':S('0 0 512 512',ic(m,.9)),'badge':S('0 0 512 512',ic(s,.84))}
SQ=lambda b:S('252 122 520 520',b)
def swap(a):
    """예전 로고가 있던 자리에 같은 이름으로 새 로고를 넣는다. 주소가 그대로라 화면을 고치지 않아도 바뀐다"""
    m,w=M7.mark(),M7.mark('o',True);W=lambda f,v:open(R+'/'+f,'w',encoding='utf8').write(v)
    W('gipax-mark.svg',SQ(m));W('gipax-mark-w.svg',SQ(w));W('gipax-h.svg',a['logo-h']);W('gipax-h-w.svg',a['logo-h-white']);W('gipax-ci.svg',a['logo'])
    for f in('mark','mark-white','mark-navy','logo','logo-white','logo-h','logo-h-white','icon'):W(f'total/ci/{f}.svg',a[f])
    W('total/mark.svg',a['icon'])
    import shutil
    for f in('mark','mark-white','mark-navy','logo','logo-white','logo-h','logo-h-white','icon-1024','icon-180'):shutil.copy(f'{O}/{f}.png',f'{R}/total/ci/{f}.png')
    for z in(192,512):
        for f in(f'gipax-ci-{z}.png',f'icon-{z}.png'):shutil.copy(f'{O}/icon-{z}.png',R+'/'+f)
def og(b,out,h,sub,band=''):
    c="'Hahmlet','Noto Serif CJK KR','Noto Sans CJK KR',serif"
    fs=''.join(open(f,encoding='utf8').read().replace('url(./','url(file://'+os.path.dirname(f)+'/') for f in glob.glob(os.environ.get('HAHMLET','/home/claude/f/node_modules/@fontsource/hahmlet')+'/*800.css'))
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
