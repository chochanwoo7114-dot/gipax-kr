"""지팍스 오르빗 새 마크(2027-01-03 대표가 주신 CI, ci/original-2027.png). 원과 타원의 자리와 굵기를 원본에서 재어 선으로 다시 그렸다. 글자는 원본 글자의 외곽선을 따왔다(word.json).
가운데 (512,382). 구슬은 중심, 고리는 이어짐과 순환, 점은 나라와 기관과 회사와 사용자."""
import os,json
D=os.path.dirname(os.path.abspath(__file__));A=43.3
def mark(p='o',dark=False,one=None):
    n1,n2=('#2377b8','#1d4f9c') if dark else ('#0b5a92','#0a1f4d')
    g=lambda i,a,b,x1,y1,x2,y2:f'<linearGradient id="{p}{i}" gradientUnits="userSpaceOnUse" x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}"><stop stop-color="{a}"/><stop offset="1" stop-color="{b}"/></linearGradient>'
    d='<defs>'+g('n',n1,n2,430,140,590,630)+g('c','#40f2e6','#3270cc',380,180,640,600)+g('b','#26a3c6','#2c4f9e',380,180,640,600)+g('y','#ffd978','#f0803c',470,230,550,540)+f'<linearGradient id="{p}e" gradientUnits="userSpaceOnUse" x1="-240" y1="0" x2="240" y2="0"><stop stop-color="#40f2e6"/><stop offset="1" stop-color="#3270cc"/></linearGradient><linearGradient id="{p}h" gradientUnits="userSpaceOnUse" x1="-240" y1="0" x2="240" y2="0"><stop stop-color="#36c9cf"/><stop offset="1" stop-color="#40f2e6"/></linearGradient><radialGradient id="{p}o"><stop stop-color="#2ef5ea"/><stop offset=".45" stop-color="#33a9c4"/><stop offset=".72" stop-color="#8f9aa0"/><stop offset=".9" stop-color="#f4984e"/><stop offset="1" stop-color="#ffb053"/></radialGradient><radialGradient id="{p}g"><stop offset=".6" stop-color="#ff9d45" stop-opacity=".95"/><stop offset=".76" stop-color="#e98a4a" stop-opacity=".5"/><stop offset="1" stop-color="#1c5b86" stop-opacity="0"/></radialGradient><radialGradient id="{p}q" cx=".36" cy=".32" r=".7"><stop stop-color="#4df0e8"/><stop offset="1" stop-color="#1f74b8"/></radialGradient><clipPath id="{p}f"><path d="M-300 -.7H300V120H-300Z"/></clipPath><clipPath id="{p}k"><path d="M-300 -120H300V0H-300Z"/></clipPath></defs>'
    N=f'url(#{p}n)';C=f'url(#{p}c)';o='<g fill="none">'
    import math
    def arc(r,a,b,col,w=3.6):
        P=lambda t:(512+r*math.cos(math.radians(t)),382+r*math.sin(math.radians(t)));x,y=P(a);u,v=P(b);return f'<path d="M{x:.1f} {y:.1f}A{r} {r} 0 0 1 {u:.1f} {v:.1f}" stroke="{col}" stroke-width="{w}"/>'
    for a,b,c in((238,259,'#2fd0d6'),(281,298.5,'#1b6fa6'),(331.5,348.5,'#1f72ad'),(11.5,28.5,'#22529c'),(61.5,79,'#1f9fc0'),(101,122,'#234f9a'),(151.5,168.5,'#1b6fa6'),(191.5,208.5,'#2bbfcb')):o+=arc(237,a,b,c)
    o+='</g><circle cx="625.5" cy="173" r="10" fill="#1b6fa6"/><circle cx="622.4" cy="590" r="10" fill="#22b3c6"/><circle cx="288" cy="464.5" r="7.5" fill="#1b6fa6"/>'
    def el(s,half):
        e=lambda a,b:f'M{-a} 0A{a} {b} 0 1 1 {a} 0A{a} {b} 0 1 1 {-a} 0Z'
        return f'<g transform="translate(512 382) rotate({s*A})"><g clip-path="url(#{p}{half})" fill-rule="evenodd"><path fill="{("#1d66a8" if dark else "#0c3a70")}" d="{e(278.5,82)}{e(245,52)}"/><path fill="url(#{p}b)" transform="scale(1)" d="{e(270.5,74.5)}{e(253,59.5)}"/><ellipse rx="267.5" ry="71.5" fill="none" stroke="url(#{p}{"e" if s>0 else "h"})" stroke-width="6.4"/></g></g>'
    o+=el(1,'k')+el(-1,'k')
    ring=lambda r,w,c:f'<circle cx="512" cy="382" r="{r}" stroke="{c}" stroke-width="{w}"/>'
    o+=f'<g fill="none">{ring(199.8,37.6,N)}{ring(196,7,C)}</g>'
    o+=''.join(f'<circle cx="{x}" cy="{y}" r="9.6" fill="{c}"/>' for x,y,c in((655.7,245.7,'#2ba3c0'),(711.3,382,'#2b8fbb'),(655.7,517.6,'#2e7dbd'),(512,577.5,'#2e86bf'),(312.3,382,'#2fb4c4')))
    E=lambda x,y,w,c:f'<ellipse cx="512" cy="382" rx="{x}" ry="{y}" stroke="{c}" stroke-width="{w}"/>'
    o+=f'<g fill="none">{E(61,240.5,16,N)}{E(61,240.5,7.2,C)}{E(247,61,16,N)}{E(247,61,7.2,C)}</g>'
    Y=f'url(#{p}y)';star=''.join(f'<path transform="rotate({a} 512 382)" d="M508.6 {382-r0}L512 {382-r1}L515.4 {382-r0}Z"/>' for a,r0,r1 in((0,100,169),(90,100,171),(180,100,169),(270,100,171)))
    o+=f'<g fill="{Y}">{star}</g><g fill="none">{ring(131.5,16,N)}{ring(131.5,7.4,C)}</g><circle cx="512" cy="382" r="106.3" fill="{N}"/><g fill="none">{ring(92.5,6.2,C)}</g><circle cx="512" cy="382" r="102" fill="url(#{p}g)"/>'
    o+=f'<g fill="{Y}">'+''.join(f'<path transform="rotate({a} 512 382)" d="M508.4 316L511 213L512 210L513 213L515.6 316Z"/>' for a in(45,135,225,315))+f'</g><circle cx="512" cy="382" r="66.4" fill="url(#{p}o)" stroke="#ffcf6b" stroke-width="7.4"/><ellipse cx="488.5" cy="353.5" rx="31" ry="17.5" transform="rotate(-43 488.5 353.5)" fill="#ffe3b0" opacity=".62"/><path d="M561 388C559 408 541 426 520 428C533 425 551 404 561 388Z" fill="#ffd9a0" opacity=".5"/><circle cx="544.6" cy="348" r="4" fill="#ffe2a8"/><circle cx="480" cy="415" r="3.5" fill="#ffd9a8"/>'
    o+=el(1,'f')+el(-1,'f')
    for x,y,r,c in((419,289.5,9.8,'#ffcf73'),(604,289,14,f'url(#{p}q)'),(418,475.5,13.5,f'url(#{p}q)'),(604,474.5,9.6,'#ffad55')):o+=f'<circle cx="{x}" cy="{y}" r="{r}" fill="{c}" stroke="{("#1d66a8" if dark else "#0c3568")}" stroke-width="5"/>'
    return d+o
def mono(c,p='m'):
    """한 가지 색(도장, 실크 인쇄, 각인). 고리 굵기 비율은 그대로 두고 앞뒤는 틈으로 보인다"""
    f=lambda s,w,k:f'<ellipse cx="512" cy="382" rx="262" ry="67" transform="rotate({s*A} 512 382)" stroke-width="{w}" {k}/>'
    half=lambda s,y:f'<path transform="rotate({s*A} 512 382)" d="M200 {y}H824V{y+140}H200Z"/>'
    F=''.join(f'<clipPath id="{p}{i}">{half(s,382)}</clipPath>' for i,s in(('a',1),('b',-1)))
    front=f'<g clip-path="url(#{p}a)">{{0}}</g><g clip-path="url(#{p}b)">{{1}}</g>'
    return f'''<defs>{F}<mask id="{p}x" maskUnits="userSpaceOnUse" x="240" y="110" width="544" height="544"><path fill="#fff" d="M240 110h544v544H240Z"/><g fill="none" stroke="#000">{front.format(f(1,30,''),f(-1,30,''))}</g></mask><mask id="{p}y" maskUnits="userSpaceOnUse" x="240" y="110" width="544" height="544"><path fill="#fff" d="M240 110h544v544H240Z"/><circle cx="512" cy="382" r="109"/></mask></defs><g mask="url(#{p}x)"><g mask="url(#{p}y)" fill="none" stroke="{c}">{f(1,14,'')}{f(-1,14,'')}<ellipse cx="512" cy="382" rx="61" ry="240" stroke-width="10"/><ellipse cx="512" cy="382" rx="247" ry="61" stroke-width="10"/><circle cx="512" cy="382" r="200" stroke-width="26"/><circle cx="512" cy="382" r="131" stroke-width="10"/></g><circle cx="512" cy="382" r="88" fill="none" stroke="{c}" stroke-width="16"/><circle cx="512" cy="382" r="56" fill="{c}"/></g><g fill="none" stroke="{c}">{front.format(f(1,14,''),f(-1,14,''))}</g><g fill="{c}">{''.join(f'<circle cx="{x}" cy="{y}" r="13"/>' for x,y in((419,289),(604,289),(418,475),(604,475)))}</g>'''
def small(p='s',dark=False):
    """32픽셀 아래: 가운데 구슬, 고리 하나, 엇갈린 궤도 둘"""
    n='#3aa0e0' if dark else '#0b4a82';t=lambda s,c,w:f'<ellipse cx="512" cy="382" rx="246" ry="86" transform="rotate({s*A} 512 382)" fill="none" stroke="{c}" stroke-width="{w}"/>'
    return f'<defs><radialGradient id="{p}o"><stop stop-color="#2ef5ea"/><stop offset=".55" stop-color="#2aa6c6"/><stop offset="1" stop-color="#1f7fb0"/></radialGradient></defs><circle cx="512" cy="382" r="196" fill="none" stroke="{n}" stroke-width="40"/>{t(1,"#22b8cc",34)}{t(-1,"#1d86c4" if not dark else "#57c8f0",34)}<circle cx="512" cy="382" r="84" fill="url(#{p}o)" stroke="#ffb53f" stroke-width="26"/>'
def word(c1='#08508a',c2='#0a2450',p='w',line=None):
    """원본 글자. line=(왼쪽, 위, 배율)이면 한 줄로 늘어놓는다"""
    w=json.load(open(D+'/word.json'));G=f'<defs><linearGradient id="{p}" gradientUnits="userSpaceOnUse" x1="0" y1="665" x2="0" y2="{889 if not line else 766}"><stop stop-color="{c1}"/><stop offset="1" stop-color="{c2}"/></linearGradient></defs>'
    if not line:return G+f'<path fill="url(#{p})" fill-rule="evenodd" d="{w["a"]}{w["b"]}"/>'
    x,y,s=line;return G+f'<g fill="url(#{p})" fill-rule="evenodd" transform="translate({x} {y}) scale({s})"><path transform="translate(-242 -665)" d="{w["a"]}"/><path transform="translate(360 -665)" d="{w["l"]}"/></g>'
