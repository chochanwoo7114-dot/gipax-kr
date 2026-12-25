"""곡 그림. 분위기와 씨앗 숫자로 그린다. svg(곡, 제목 넣기) → 1280x720 SVG 글"""
import random
C={'night':('#0f1b33','#f4c95d','#27406f'),'cafe':('#3b2417','#f3dfc1','#8a5a3a'),'rain':('#1d3540','#b8d8d8','#3f6673'),'walk':('#1f3d2b','#e9f0c9','#4f7a52'),'dawn':('#3a2347','#ffb88c','#7d4a6e')}
def svg(S,text=True):
    R=random.Random(S['seed']*7+1);b,f,m=C[S['mood']];o=[f'<rect width="1280" height="720" fill="{b}"/>'];u=R.uniform
    if S['mood']=='night':
        for x in range(7):
            h=R.randint(240,560);X=40+x*172;o.append(f'<rect x="{X}" y="{720-h}" width="150" height="{h}" fill="{m}"/>')
            for r in range(h//70):
                for c in range(3):
                    if R.random()<.32:o.append(f'<rect x="{X+18+c*42}" y="{740-h+r*66}" width="28" height="38" fill="{f}" opacity="{u(.45,1):.2f}"/>')
    elif S['mood']=='cafe':
        X=u(820,980)
        for r,w in((250,70),(150,190)):o.append(f'<circle cx="{X:.0f}" cy="370" r="{r}" fill="none" stroke="{m if r>200 else f}" stroke-width="{w if r>200 else 10}"/>')
        o.append(f'<circle cx="{X:.0f}" cy="370" r="138" fill="{m}"/><path d="M{X-70:.0f} 350q35-46 70 0t70 0" fill="none" stroke="{f}" stroke-width="12"/>')
        for _ in range(9):o.append(f'<circle cx="{u(60,560):.0f}" cy="{u(40,300):.0f}" r="{u(6,34):.0f}" fill="{m}" opacity=".5"/>')
    elif S['mood']=='rain':
        for _ in range(130):
            x,y,l=u(0,1280),u(-40,720),u(30,120);o.append(f'<path d="M{x:.0f} {y:.0f}l-{l*.22:.0f} {l:.0f}" stroke="{f if R.random()<.3 else m}" stroke-width="{R.choice([3,4,6])}" stroke-linecap="round"/>')
    elif S['mood']=='walk':
        for i in range(6):
            y=250+i*85;o.append(f'<path d="M0 {y}Q320 {y-u(30,110):.0f} 640 {y}T1280 {y+u(-30,30):.0f}V720H0z" fill="{m if i%2 else b}" stroke="{f}" stroke-width="{3 if i%2 else 0}"/>')
        o.append(f'<circle cx="{u(850,1120):.0f}" cy="150" r="58" fill="{f}"/>')
    else:
        o.append(f'<circle cx="{u(700,1050):.0f}" cy="430" r="190" fill="{f}"/>')
        for i in range(8):o.append(f'<rect x="0" y="{430+i*36}" width="1280" height="{10+i*3}" fill="{m if i%2 else b}"/>')
    if text:
        t=S['t'].replace('&','&amp;').replace('<','&lt;');o.append(f'<rect width="1280" height="720" fill="{b}" opacity=".34"/><text x="70" y="560" font-family="Noto Sans CJK KR,sans-serif" font-weight="900" font-size="92" fill="#fff">{t}</text><text x="74" y="625" font-family="Noto Sans CJK KR,sans-serif" font-size="32" fill="#fff">AI와 만든 조용한 재즈</text>')
    return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1280 720">{"".join(o)}</svg>'
