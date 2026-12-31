"""대표가 주신 CI 여섯 벌(original-set.png, original-pro.png, 2026-12-31)을 원본 자리를 재어 그대로 다시 그린 마크. 좌표 단위는 원본의 점 하나."""
import math
def form():
    n='#263a4d';o='#f9a857'
    L=[(27.8,34.6,45.6,41.8),(43.2,49.2,56.8,59.6)]
    top=[(35.6,46.8),(46.8,59.2),(59.2,72.2),(72.2,84.6),(84.6,95.4)];bot=[(27.8,43.2),(43.2,58.3),(58.3,73.4),(73.4,88.6),(88.6,103.8)]
    s=f'<path d="M91.6 50V29.4H72.6Q70 28 70 24.6V7.4H12.6Q6 7.4 6 14V115.6Q6 122.3 12.6 122.3H33.5V57H91.6Z" fill="#edf1f5"/><path d="M70 8.4V24Q70 29.4 75.4 29.4H91.2Z" fill="#c3cfd8"/>'
    s+=f'<g fill="none" stroke="{n}" stroke-width="3.4" stroke-linecap="round" stroke-linejoin="round"><path d="M26.4 122.3H12.6Q6 122.3 6 115.6V14Q6 7.4 12.6 7.4H68.6Q70.6 7.4 72 8.8L90.4 26.4Q91.6 27.6 91.6 29.4V48.6"/><path d="M70 8V24Q70 29.4 75.4 29.4H91"/></g><path d="M20.6 31H50.6M20.6 42.6H76.4" stroke="#9fb0bc" stroke-width="3.2" stroke-linecap="round"/>'
    s+=f'<path d="M33.7 82V122.3H97.7V82Z" fill="#f1f3f6" stroke="{n}" stroke-width="3.4" stroke-linejoin="round"/>'
    for i,((a,b),(c,d)) in enumerate(zip(top,bot)):
        f=o if i%2==0 else '#f4f5f7';s+=f'<path d="M{a} 55.6H{b}L{d} 73.4H{c}Z" fill="{f}"/><path d="M{c} 73.4H{d}V75.6A{(d-c)/2:.2f} 8.2 0 0 1 {c} 75.6Z" fill="{"#f79a50" if i%2==0 else "#f4f5f7"}"/>'
    s+=f'<g fill="none" stroke="{n}" stroke-width="3.2" stroke-linecap="round" stroke-linejoin="round"><path d="M35.6 55.6H95.4L103.8 73.4H27.8Z"/>'+''.join(f'<path d="M{t[1]} 55.6L{b[1]} 73.4"/>' for t,b in list(zip(top,bot))[:4])+''.join(f'<path d="M{c} 73.4V75.6A{(d-c)/2:.2f} 8.2 0 0 0 {d} 75.6V73.4"/>' for c,d in bot)+f'</g><g fill="#f9ab58" stroke="{n}" stroke-width="3" stroke-linejoin="round"><path d="M43 93.2H63V108.8H43Z"/><path d="M71.8 122.3V93.2H88V122.3Z"/></g>'
    return s
def dongne():
    n='#a34a30'
    return f'''<path d="M60 122.6C45 110 16.2 78 16.2 50.4A43.8 43.4 0 0 1 103.8 50.4C103.8 78 75 110 60 122.6Z" fill="#ee7f62" stroke="{n}" stroke-width="3.2" stroke-linejoin="round"/><circle cx="60" cy="51.4" r="32.4" fill="#fff" stroke="{n}" stroke-width="3"/>
<path d="M69.3 40V33.4H74.8V45Z" fill="#f4a06d"/><path d="M44 46.6L60 32.2L76 46.6V69.4H44Z" fill="#f5c786"/><path d="M55.3 69.4V59.6Q55.3 55.8 59 55.8H61Q64.7 55.8 64.7 59.6V69.4Z" fill="#f3b189"/>
<g fill="none" stroke="{n}" stroke-width="3" stroke-linecap="round" stroke-linejoin="round"><path d="M39 50.2L60 31.4L81 50.2M69.3 39V33.4H74.8V44"/><path d="M44 48.4V69.4H75.6V48.4M55.3 69.4V59.6Q55.3 55.8 59 55.8H61Q64.7 55.8 64.7 59.6V69.4"/></g>'''
def ai(fill=None):
    c=(64.4,63.6)
    q='<path d="M63.1 16L62.9 32C62 38 59.8 45 57.6 48.6C53 48 48.6 45.6 45.4 42.8L29.4 27.6L28 29.4L43.4 45.4C46.8 49 49.2 53.4 49.6 57.4C45 59.4 39 61.4 33 62.3L17 62.5V63.6H48.6C56 62 60 60.4 61.6 56C63 53 63.8 50 64.4 47.4V16Z"/>'
    s=''.join(f'<g fill="{fill or f'url(#ai{a})'}" transform="rotate({a} {c[0]} {c[1]})">{q}<circle cx="25.7" cy="25" r="6"/><path d="M64.4 4A6.9 6.9 0 1 0 64.41 4ZM64.4 6.9A4 4 0 1 1 64.39 6.9Z" fill-rule="evenodd"/><circle cx="49.5" cy="28.8" r="4.8"/><circle cx="79.3" cy="28.8" r="4.8"/><path d="M59.4 15.4L61 16.8L52.4 26.4L50.6 24.8ZM69.4 15.4L67.8 16.8L76.4 26.4L78.2 24.8Z"/><path d="M49.6 31.6L51.4 30.8L55.4 41.2A.95 .95 0 0 1 53.6 42ZM79.2 31.6L77.4 30.8L73.4 41.2A.95 .95 0 0 0 75.2 42Z"/></g>' for a in(0,90,180,270))
    st='<stop offset="0" stop-color="#25dfe2"/><stop offset=".25" stop-color="#3fb0dc"/><stop offset=".5" stop-color="#5a82ec"/><stop offset=".76" stop-color="#7156dd"/><stop offset="1" stop-color="#9036ec"/>'
    return ('' if fill else '<defs>'+''.join(f'<linearGradient id="ai{a}" gradientUnits="userSpaceOnUse" x1="22" y1="21" x2="107" y2="106" gradientTransform="rotate({-a} {c[0]} {c[1]})">{st}</linearGradient>' for a in(0,90,180,270))+'</defs>')+s
def insa(fill=None):
    G=lambda k,a,b,y0,y1:f'<linearGradient id="{k}" gradientUnits="userSpaceOnUse" x1="0" y1="{y0}" x2="0" y2="{y1}"><stop offset="0" stop-color="{a}"/><stop offset="1" stop-color="{b}"/></linearGradient>'
    d='' if fill else '<defs>'+G('i1','#3aaea4','#2e7fae',34,120)+G('i2','#86c25f','#3ba578',34,122)+G('i3','#8bc460','#6ab174',4,38)+G('i4','#56b184','#3fa58b',15,40)+G('i5','#389ba0','#7fbf62',52,20)+'</defs>'
    c=(lambda k:fill) if fill else (lambda k:k if k[0]=='#' else f'url(#{k})')
    return d+f'''<path fill="{c('i1')}" d="M17 34.2C18.4 32.6 20.6 34 19.8 36.2C15.6 42.6 14 47 14 54C14 64 20 70.6 29 70.6C36 70.6 45.6 65 50.6 60.4C58 53.6 61 46 61.6 36L64 33.4C63.6 48 61 56 55.4 64C50 71 44.4 75.4 40.6 80C37 85 36.2 89.6 36.2 95.6C36.4 107.6 43 115.6 53.2 121.4C52.6 122.2 51 122 49 121.6C24.6 118.4 5 95 5 68C5 54 9.2 42.4 17 34.2Z"/>
<path fill="{c('i5')}" d="M61.9 34.6C61.4 23 66 12.6 80 7.4L80 12L70.6 22C66.6 26.6 64.6 31 63.9 38.4L61.4 41Z"/>
<path fill="{c('i3')}" d="M61.8 30C61.6 14 73 5.6 92.2 4.2C92.6 25 86 37 67.2 38.4C68.8 29 73.6 22 80.4 15.4C71 20.6 65.4 28 63.7 36.6L61.7 37Z"/>
<path fill="{c('i4')}" d="M34.9 15.2C50 15.6 59.2 24 57.8 37.1C54.8 32.6 51 28 45.6 24.8C50.6 30 53.4 34.4 55.2 39.9C42.4 39.6 35 31.6 34.9 15.2Z"/>
<circle cx="30.4" cy="54" r="9.4" fill="{c('#35a7a2')}"/><circle cx="89.8" cy="54" r="9.4" fill="{c('#77bd67')}"/>
<path fill="{c('i2')}" d="M100.4 36.2C99.6 34 101.8 32.6 103.4 34.6C110.6 43.6 115 55 115 68C115 98 92.6 121.6 66 122L63.4 121.6C74 119 84 108 83.4 90C82.6 84 79 79 74.4 74.4C70 70 65.6 66.4 62.8 62.8C62.8 60 64 57.2 65.4 54.6C71 61.4 82 70.6 92 70.6C101 70.6 106 63.6 106 54C106 47 104 42 100.4 36.2Z"/>
<path fill="{fill or '#2f8d78'}" d="M41.3 94.4C47 102 55 105.8 63.4 105.8C73.6 105.8 81.8 99.6 82.8 91L83.4 88.6C86.6 105 77.6 118 65 122C51 118.6 41 107.6 41.3 94.4Z"/>'''
def safe():
    n='#1c4c7e';sh='M61.6 5.6C70.6 12.4 83 17.8 95.6 19C97.4 46 90 76 61.6 86.6C33.4 76 25.6 46 27.4 19C40 17.8 52.6 12.4 61.6 5.6Z';i='M61.6 14.8C69.4 20.2 78.6 23.8 88.8 25C90 46 84.4 69.6 61.6 78.8C38.8 69.6 33 46 34.2 25C44.4 23.8 53.8 20.2 61.6 14.8Z'
    h='M34.4 121.8V118C34.2 112.6 31.4 109.6 27.6 106.6L16 97.8C12.6 95.2 11 91.4 9.8 86C8.4 80 7.7 75 7.7 70V57.6C7.7 50.6 16 50.2 17.4 56.6L19.4 73.6L20.4 75.6C22.6 74.4 25.6 75.4 28 77.6L36 85.2C38.4 87.4 41.4 88.2 44.6 89.8C51.6 93.4 54.9 99.4 55 107V121.8Z'
    hand=f'<path d="{h}" fill="url(#s3)"/><g fill="none" stroke="{n}" stroke-width="3.2" stroke-linecap="round" stroke-linejoin="round"><path d="{h[:-1].replace("M34.4 121.8V118","M34.4 121.4V118")}"/><path d="M20.4 75.6C17.4 77 17.4 79.4 19 81.4L32 96.8"/></g>'
    return f'''<defs><linearGradient id="s3" x1="0" y1="0" x2=".6" y2="1"><stop offset="0" stop-color="#c3dff6"/><stop offset="1" stop-color="#9fc8e8"/></linearGradient></defs><path d="{sh}" fill="#b9d8f3"/><path d="M61.6 5.6C70.6 12.4 83 17.8 95.6 19C97.4 46 90 76 61.6 86.6Z" fill="#96c0e6"/><path d="{sh}" fill="none" stroke="{n}" stroke-width="3.2" stroke-linejoin="round"/><path d="{i}" fill="#4596d6"/><path d="M61.6 14.8C69.4 20.2 78.6 23.8 88.8 25C90 46 84.4 69.6 61.6 78.8Z" fill="#3074b6"/>
<path d="M45 46.6L50 41.6L57.8 48.8L74 32.4L79.4 37.6L57.8 59.4Z" fill="#fff" stroke="{n}" stroke-width="2.8" stroke-linejoin="round"/>{hand}<g transform="translate(122.6 0) scale(-1 1)">{hand}</g>'''
def pro(one=None):
    import json,os
    J=json.load(open(os.path.dirname(os.path.abspath(__file__))+'/pro.json'));P={'n':'#0b1a2c','b':'#245fe6','c':'#11a1e4'}
    return '<g transform="scale(.25)">'+''.join(f'<g fill="{one or P[k]}">'+''.join(f'<path transform="translate({t[0]} {t[1]})" d="{d}"/>' for d,t,_ in J[k+'m'])+'</g>' for k in 'ncb')+'</g>'
