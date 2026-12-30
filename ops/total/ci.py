"""GIPAX TOTAL CI 파일 만들기: 마크, 세로형, 가로형, 한 색, 흰색, 앱 아이콘, 공유 그림. python3 ops/total/ci.py (로고를 고쳤을 때만)
마크의 꼭짓점은 대표가 주신 원본(ops/total/ci/original.png)에서 읽은 자리다. 글자도 원본의 자리와 굵기를 재어 그대로 다시 그렸다."""
import os,glob
R=os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))));O=R+'/total/ci';os.makedirs(O,exist_ok=True)
N,C,T='#0f3151','#14c4d0','#128cb0'
G='M512 170L326.3 282V504L512 616L697.7 504V362.5H532.6L472 440H592V449.5L512 498L432 449.8V336.3L512 288L600.2 341.2L697.7 282Z'
W=('M351 674A59 56 0 1 0 354.2 749.2V704.6H305.9V723.6H333V740A36.3 35.2 0 1 1 336.2 688.7Z'  # G
'M381.2 659.7H405V766.3H381.2Z'  # I
'M436.3 659.7H483C512 659.7 530 674 530 697.4C530 720.6 512 734.9 483 734.9H460.4V766.3H436.3ZM460.4 680.9H482C497.5 680.9 506.2 687 506.2 697.6C506.2 708.3 497.5 714.6 482 714.6H460.4Z'  # P
'M581.3 659.7H608.2L657 766.3H631.4L622.4 746.6H578.6L587.4 726.6H613.4L594.8 683L558.2 766.3H532.5Z'  # A
'M666.6 659.7H693.6L720.2 697.2L745.7 659.7H773L734.6 713L773.6 766.3H746.4L719.5 728.8L693.2 766.3H666L704.5 713Z'  # X
'M340.2 795H388.9V805.1H369.8V852.2H358.7V805.1H340.2Z'
'M409.9 823.7A30.6 30 0 1 0 471.1 823.7A30.6 30 0 1 0 409.9 823.7ZM421 823.7A19.5 20 0 1 1 460 823.7A19.5 20 0 1 1 421 823.7Z'
'M490.6 795H539.4V805.1H520.2V852.2H509.1V805.1H490.6Z'
'M580.6 795H593L619 852.2H607.2L601.7 841.2H571.7L566.3 852.2H554.5ZM586.4 807.8L597 831.3H575.9Z'
'M641.8 795H653V842H683.6V852.2H641.8Z')
H='M354.5 424L374.2 448.5L511.5 531L587.5 486L511.5 582L354.5 488.5ZM669.5 390.5V488.5L572 547L620.3 487V412H529.3L546.3 390.5ZM404 341.5V445.5L362.5 393ZM451.5 239L354.5 361.5V297.5ZM436.5 300.5L513 204L644.5 282.5L600.2 308.5L512 255.5Z'
CY='M436.5 300.5L513 204L556 229.5L512 255.5ZM404 341.5V445.5L362.5 393ZM620.3 412L656 390.5H669.5V425L620.3 487ZM587.5 486L511.5 582L467.5 557L511.5 531Z'
TE='M512 255.5L533.5 242.8L622.3 295.5L600.2 308.5ZM374.2 448.5L511.5 531L490 543.7L411.5 497Z'
def mark(n=N,c=C,t=T):return f'<path fill="{t}" d="{TE}"/><path fill="{c}" d="{CY}"/><path fill="{n}" fill-rule="evenodd" d="{G}{H}"/>'
def one(n):return f'<path fill="{n}" fill-rule="evenodd" d="{G}{H}"/>'
word=lambda n=N:f'<path fill="{n}" fill-rule="evenodd" d="{W}"/>'
S=lambda vb,b,t='GIPAX TOTAL':f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="{vb}" role="img" aria-label="{t}">{b}</svg>'
VM,VV='326 170 372 446','248 170 528 686'
# 가로형: 마크 높이 446, 글자 묶음(높이 199)을 1.42배로 옆에 세운다
hz=lambda m,n:m+f'<g transform="translate(436 -684.5) scale(1.42)">{word(n)}</g>';VH='326 170 1214 446'
ic=lambda bg,m:f'<rect width="512" height="512" rx="96" fill="{bg}"/><g transform="translate(256 256) scale(.86) translate(-512 -393)">{m}</g>'
A={'mark':S(VM,mark()),'mark-white':S(VM,one('#fff')),'mark-navy':S(VM,one(N)),'logo':S(VV,mark()+word()),'logo-white':S(VV,mark('#fff')+word('#fff')),'logo-h':S(VH,hz(mark(),N)),'logo-h-white':S(VH,hz(mark('#fff'),'#fff')),'icon':S('0 0 512 512',ic('#fff',mark()))}
if __name__=='__main__':
    for k,v in A.items():open(f'{O}/{k}.svg','w').write(v)
    open(R+'/total/mark.svg','w').write(A['icon'])
    from playwright.sync_api import sync_playwright
    with sync_playwright() as p:
        b=p.chromium.launch()
        def shot(svg,w,h,out,bg=None):
            g=b.new_page(viewport=dict(width=w,height=h));g.set_content(f'<style>*{{margin:0}}body{{{"background:"+bg if bg else ""}}}svg{{display:block;width:{w}px;height:{h}px}}</style>'+svg);g.screenshot(path=out,omit_background=not bg);g.close()
        for k,w,h in(('mark',744,892),('mark-white',744,892),('mark-navy',744,892),('logo',1056,1372),('logo-white',1056,1372),('logo-h',1214,446),('logo-h-white',1214,446)):shot(A[k],w,h,f'{O}/{k}.png')
        shot(A['icon'],1024,1024,O+'/icon-1024.png');shot(A['icon'],180,180,O+'/icon-180.png','#fff')
        css=''.join(open(f,encoding='utf8').read().replace('url(./','url(file://'+os.path.dirname(f)+'/') for f in glob.glob(os.environ.get('HAHMLET','/none')+'/*800.css'))
        sb=''.join(f'<i style="flex:{q};background:{c}"></i>' for q,c in((3,'#d6301f'),(6,'#f6b40e'),(5,'#1f5fc4'),(6,'#0e7c5a'),(4,'#f29cb7'),(5,'#6a2c91'),(8,'#7cc6c3'),(9,N)))
        g=b.new_page(viewport=dict(width=1200,height=630));open('/tmp/og.html','w',encoding='utf8').write(f'<meta charset=utf-8><style>{css}*{{margin:0;box-sizing:border-box}}body{{width:1200px;height:630px;background:#fff;color:{N};display:grid;grid-template-columns:500px 1fr;align-items:center}}.l svg{{display:block;width:330px;margin:0 auto}}h1{{font:800 66px/1.28 Hahmlet,"Noto Serif CJK KR","Noto Sans CJK KR",serif;word-break:keep-all}}.b{{position:absolute;left:0;right:0;bottom:0;height:38px;display:flex}}</style><div class="l">{A["logo"]}</div><h1>대한민국 대표<br>홈 500 + 앱 5,000<br>GIPAX TOTAL에<br>다 모았다</h1><div class="b">{sb}</div>');g.goto('file:///tmp/og.html');g.wait_for_timeout(900);g.screenshot(path=R+'/total/og.png')
        b.close()
    print('CI',len(A))
