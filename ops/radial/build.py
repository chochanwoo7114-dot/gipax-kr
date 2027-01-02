#!/usr/bin/env python3
"""홈 300 방사형 연동표 /300/ (2027-01-03 대표 지시: 290개 홈을 전문 분야로 묶어 대표 홈 열 곳에 30개씩, 오르빗을 가운데 두고 잇기, 더 필요한 홈 열 곳, 브리핑 대표 홈 배너).
묶음은 groups.txt(열쇠|분야|대표 홈 번호|색|한 줄|나머지 29), 준비하는 홈은 new10.txt. 홈의 번호와 이름은 ../baroapp-kr/shared/gip-desk200.js 를 읽는다.
새 홈을 열면 more90.txt 에 더한 뒤 여기 번호를 바꾼다. 순서: ops/growth/desk200.py → ops/radial/build.py → top100/apply.py --only /300/ → ops/radial/test.py"""
import json,math,html,os
A=os.path.dirname(os.path.abspath(__file__));R=os.path.dirname(os.path.dirname(A));e=html.escape
s=open(os.path.dirname(R)+'/baroapp-kr/shared/gip-desk200.js',encoding='utf8').read();L={x[3]:x for x in json.JSONDecoder().raw_decode(s[s.index('var L = ')+8:])[0]}
rd=lambda f:[l.split('|') for l in open(A+'/'+f,encoding='utf8').read().split('\n') if l]
G=rd('groups.txt');NW={r[0]:r for r in rd('new10.txt')};use=[i for g in G for i in [g[2]]+g[5].split(',')]
assert len(G)==10 and all(len(g[5].split(','))==29 for g in G),[(g[0],len(g[5].split(','))) for g in G]
assert len(use)==len(set(use))==300 and {int(i) for i in use if i[0]!='n'}==set(L) and {i for i in use if i[0]=='n'}==set(NW),({*L}-{int(i) for i in use if i[0]!='n'},[i for i in use if use.count(i)>1])
U=lambda u:'https://www.gipax.kr'+u if u[0]=='/' else u
def mk(i,z=30):
    if i=='o':return '<img src="/brand/orbit/mark-small.svg" width="%d" height="%d" alt="">'%(z,z)
    n=int(i)-1;f='';b=''
    if n>199:n-=200;f=' class="k2"'
    return f'<i{f} style="--x:{n%15};--y:{n//15}"></i>'
def node(i,x,y,c='',col=0,row=0):
    st=f'--l:{x:.2f}%;--t:{y:.2f}%;--c:{col};--r:{row}'
    if i[0]=='n':r=NW[i];return f'<li class="nw" style="{st}"><div data-k="{i}" title="{e(r[4])}"><i class="nn">새</i><b>{e(r[1])}</b><small>준비 중</small></div></li>'
    h=L[int(i)];return f'<li{c} style="{st}"><a href="{e(U(h[1]))}" target="_top" data-k="{i}" title="{e(h[0]+": "+h[5])}">{mk(i)}<b>{e(h[0])}</b><small>{e(h[5])}</small></a></li>'
def ring(n,rx,ry,off=0):return [(50+rx*math.cos(2*math.pi*(k+off)/n-math.pi/2),50+ry*math.sin(2*math.pi*(k+off)/n-math.pi/2)) for k in range(n)]
CELL=[(c,r) for r in range(1,8) for c in range(1,6) if not(r in(4,5) and 2<=c<=4)];assert len(CELL)==29
def lines(P,w=1):return '<svg viewBox="0 0 100 100" preserveAspectRatio="none" aria-hidden="true">'+''.join(f'<path d="M50 50L{x:.2f} {y:.2f}"/>' for x,y in P)+'</svg>'
def chart(g,n):
    k,t,rep,c,d,ids=g;ids=ids.split(',');P=ring(10,25.5,25)+ring(19,44.8,44.3,.5);h=L[int(rep)]
    sm=lines([((a-.5)*20,(b-.5)*100/7) for a,b in CELL]).replace('<svg','<svg class="ph"').replace('M50 50','M50 57.1')
    return f'''<section class="g" id="{k}" style="--k:{c};--w:{['#DCF1FD','#8FD3F8','#FFE3C2','#FFB866','#FFCFCB'][n%5]}" aria-labelledby="h-{k}"><h2 id="h-{k}">{t}</h2><p>{d}. 대표 홈 {e(h[0])}에서 시작해 아래 홈으로 이어집니다.</p><div class="st">{lines(P).replace('<svg','<svg class="pc"')}{sm}<a class="cn" href="{e(U(h[1]))}" target="_top" data-k="{rep}">{mk(rep)}<b>{e(h[0])}</b><small>{e(h[5])}</small></a><ul>{''.join(node(i,x,y,'',*CELL[j]) for j,(i,(x,y)) in enumerate(zip(ids,P)))}</ul></div></section>'''
OP=ring(10,39,39);OC=[(1,1),(2,1),(3,1),(1,2),(3,2),(1,3),(3,3),(1,4),(2,4),(3,4)]
over=f'''<div class="ov" id="ov"><div class="st">{lines(OP).replace('<svg','<svg class="pc"')}<span class="rg"></span><a class="cn" href="/total/" target="_top"><img src="/brand/orbit/mark-white.svg" width="150" height="150" alt=""><b>GIPAX ORBIT</b><small>대표 홈 열 곳의 가운데</small></a><ul>'''+''.join(f'<li style="--l:{x:.2f}%;--t:{y:.2f}%;--c:{c};--r:{r};--k:{g[3]}"><a href="#{g[0]}" data-g="{g[0]}">{mk(g[2])}<b>{g[1]}</b><small>{e(L[int(g[2])][0])} 외 29</small></a></li>' for g,(x,y),(c,r) in zip(G,OP,OC))+'</ul></div></div>'
# 3단 연동표(2027-01-03 대표 지시): 가운데 오르빗 마크, 둘레에 대표 홈 마크 열, 그 바깥에 홈 마크 스물아홉씩
def pol(r,d):return (620+r*math.sin(math.radians(d)),620-r*math.cos(math.radians(d)))
ROW=[(272,4),(334,5),(396,6),(458,7),(520,7)];assert sum(n for _,n in ROW)==29
# 2027-01-03 대표 지시: 바탕색은 연한 하늘, 하늘, 연한 오렌지, 오렌지, 연한 붉은색
BG=['#DCF1FD','#8FD3F8','#FFE3C2','#FFB866','#FFCFCB']*2
sv='<circle cx="620" cy="620" r="226" fill="#071a3a"/>';hl='';
for q,g in enumerate(G):
    m=q*36;x1,y1=pol(606,m-17.6);x2,y2=pol(606,m+17.6);x3,y3=pol(232,m+17.1);x4,y4=pol(232,m-17.1);sv+=f'<path d="M{x1:.1f} {y1:.1f}A606 606 0 0 1 {x2:.1f} {y2:.1f}L{x3:.1f} {y3:.1f}A232 232 0 0 0 {x4:.1f} {y4:.1f}Z" fill="{BG[q]}"/>'
    rx,ry=pol(178,m);cx,cy=pol(100,m);sv+=f'<path d="M{cx:.1f} {cy:.1f}L{rx:.1f} {ry:.1f}" stroke="#ffc44d" stroke-width="4"/>';lx,ly=pol(214,m);k=iter(g[5].split(','));LI=''
    for r,n in ROW:
        for j in range(n):
            i=next(k);d=m+(j-(n-1)/2)*(33.5/n);x,y=pol(r,d);sv+=f'<path d="M{lx:.0f} {ly:.0f}L{x:.0f} {y:.0f}" stroke="#0a2450" stroke-opacity=".26"/>';new=i[0]=='n';nm=NW[i][1] if new else L[int(i)][0]
            LI+=f'<li style="--l:{x/12.4:.2f}%;--t:{y/12.4:.2f}%">'+(f'<span class="a" tabindex="0" role="img" aria-label="{e(nm)}, 준비 중" data-n="{e(nm)} (준비 중)" data-k="{i}"><i class="nn">새</i></span>' if new else f'<a class="a" href="{e(U(L[int(i)][1]))}" target="_top" aria-label="{e(nm)}" data-n="{e(nm)}" data-k="{i}">{mk(i)}</a>')+'</li>'
    low=90<m<270;rr=580 if low else 564;a,b=(pol(rr,m+17),pol(rr,m-17)) if low else (pol(rr,m-17),pol(rr,m+17));sv+=f'<path id="tp{q}" d="M{a[0]:.1f} {a[1]:.1f}A{rr} {rr} 0 0 {0 if low else 1} {b[0]:.1f} {b[1]:.1f}"/><text fill="#0a2450" font-size="24" font-weight="700" letter-spacing="-.5" text-anchor="middle"><textPath href="#tp{q}" startOffset="50%">{g[1]}</textPath></text>'
    h=L[int(g[2])];hl+=f'<ul aria-label="{g[1]} 홈 서른 곳"><li class="rp" style="--l:{rx/12.4:.2f}%;--t:{ry/12.4:.2f}%"><a class="a" href="#{g[0]}" data-g="{g[0]}" aria-label="{g[1]}, 대표 홈 {e(h[0])}" data-n="대표 홈 {e(h[0])}" data-k="{g[2]}">{mk(g[2])}</a></li>{LI}</ul>'
t3=f'''<div class="t3w" id="all"><div class="t3"><svg viewBox="0 0 1240 1240" aria-hidden="true" fill="none"><circle cx="620" cy="620" r="178" stroke="#3ecfe0" stroke-width="2"/>{sv}</svg><a class="c0 a" href="/total/" target="_top" aria-label="지팍스 오르빗 대표 홈" data-n="지팍스 오르빗 대표 홈"><img src="/brand/orbit/mark-white.svg" width="196" height="196" alt=""></a>{hl}</div></div><p class="tip"><span class="pcs">마크 위에 손을 올리면 이름이 나오고, 누르면 그 홈이 열립니다. 둘레의 대표 마크를 누르면 그 분야 표로 내려갑니다.</span><span class="phs">표를 옆으로 밀어 보세요. 마크를 누르면 홈이 열립니다. 이름까지 보시려면 아래 분야 표가 편합니다.</span></p>'''
BR=[('o','지팍스 오르빗','/total/','GIPAX ORBIT','150개국 대표 홈'),('271',),('282',),('244',),('174',),('197',),('110',),('145',),('272',),('120',)]
def ban(b):
    if len(b)>1:_,n,u,en,d=b
    else:h=L[int(b[0])];n,u,en,d=h[0],h[1],h[4],h[5]
    return f'<li><a href="{e(U(u))}?brief=1#brief" target="_top" title="{e(n)} 계약 브리핑">{mk(b[0],30)}<b lang="en" class="notranslate">{e(en)}</b><small>{e(d)}</small></a></li>'
T='홈 300 방사형 연동표 | 지팍스 오르빗 대표 홈 열 곳';X='지팍스 오르빗을 가운데 두고 전문 분야 열 곳의 대표 홈과 홈 300곳을 둥글게 이은 표입니다. 열린 홈 290곳과 준비하는 홈 열 곳을 한눈에 봅니다.'
page=f'''<!DOCTYPE html><html lang="ko"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>{T}</title><meta name="description" content="{X}"><link rel="canonical" href="https://www.gipax.kr/300/"><meta property="og:title" content="{T}"><meta property="og:description" content="{X}"><meta property="og:url" content="https://www.gipax.kr/300/"><meta property="og:type" content="website"><meta property="og:image" content="https://www.gipax.kr/total/og.png"><meta name="twitter:card" content="summary_large_image"><link rel="icon" href="/brand/orbit/badge.svg"><style>{open(A+'/s.css',encoding='utf8').read()}</style><script>if(/[?&]in=1/.test(location.search))document.documentElement.className='in'</script></head><body>
<header><a href="/total/"><img src="/brand/orbit/logo-h.svg" width="220" height="60" alt="지팍스 오르빗(GIPAX ORBIT)"></a></header><main>
<div class="hd"><h1>홈 300곳이 대표 홈 열 곳으로 모입니다</h1><p>가운데 지팍스 오르빗에서 분야를 고르고, 대표 홈에서 필요한 홈으로 가시면 됩니다. 지금 열린 홈은 290곳이고 열 곳은 준비하고 있습니다.</p><form id="f" role="search"><label for="q">홈 이름으로 찾기</label><div><input id="q" type="search" placeholder="예: 근로계약서, 전세, 수출" autocomplete="off"><button>표에서 찾기</button></div><p id="m" role="status"></p></form></div>
{t3}{over}<nav id="tb" aria-label="분야 고르기">{''.join(f'<button type="button" data-g="{g[0]}" style="--k:{g[3]}">{g[1]}</button>' for g in G)}</nav>
<div id="gs">{''.join(chart(g,n) for n,g in enumerate(G))}</div>
<section class="n10" id="new"><h2>새로 준비하는 홈 열 곳</h2><p>앱은 몇 개씩 있지만 한곳에 모은 홈이 없던 일입니다. 아직 열지 않았고, 열리면 위의 표에서 바로 눌러집니다.</p><dl>{''.join(f'<div><dt>{r[1]} <span lang="en">{r[2]}</span></dt><dd>{r[4]}</dd></div>' for r in NW.values())}</dl></section>
<section class="br" id="briefing"><h2>계약 전에 보시는 대표 홈 열 곳</h2><p>1,000만 원 이상 계약을 생각하신다면 여기부터 보세요. 누르면 그 홈의 계약 브리핑이 큰 화면으로 열립니다.</p><ul>{''.join(ban(b) for b in BR)}</ul></section></main><script>{open(A+'/a.js',encoding='utf8').read()}</script></body></html>'''
p=R+'/300/index.html'
if os.path.exists(p):assert '홈 300 방사형' in open(p,encoding='utf8').read(),'300/ 에 다른 화면이 있다'
os.makedirs(R+'/300',exist_ok=True);open(p,'w',encoding='utf8').write(page);print('분야',len(G),'홈',len(use)-10,'준비',len(NW),len(page)//1024,'KB')

# 화살표 연동표 /300/arrow/ (2027-01-03 대표 지시): 상황 예순 가지마다 홈 다섯 곳을 쓰는 차례대로 화살표로 잇는다. 글은 flow.txt
FL={};[FL.setdefault(r[0],[]).append(r) for r in rd('flow.txt')]
for g in G:
    w=[i for r in FL[g[0]] for i in r[2].split(',')];assert len(FL[g[0]])==6 and sorted(w)==sorted([g[2]]+g[5].split(',')) and w[0]==g[2],(g[0],set(w)^set([g[2]]+g[5].split(',')))
ORD=['learn','fund','trade','people','work','ai','global','public','home','family'];GD={g[0]:g for g in G}
WY={'learn':'배워서 시작하고','fund':'돈을 마련하고','trade':'팔기 시작하고','people':'직원을 두고','work':'현장을 다듬고','ai':'일을 맡기고','global':'밖으로 알리고','public':'기관과 일하고','home':'내 돈과 집을 챙기고','family':'가족을 돌봅니다'}
def step(i):
    if i[0]=='n':r=NW[i];return f'<li class="nw"><div><i class="nn">새</i><span><b>{e(r[1])}</b><small>준비 중</small></span></div></li>'
    h=L[int(i)];return f'<li><a href="{e(U(h[1]))}" target="_top" data-k="{i}">{mk(i)}<span><b>{e(h[0])}</b><small>{e(h[5])}</small></span></a></li>'
def fsec(k,nx):
    g=GD[k];return f'''<section class="f" id="{k}" style="--k:{g[3]}" aria-labelledby="h-{k}"><h2 id="h-{k}"><button type="button" aria-expanded="true">{mk(g[2])}{g[1]}</button></h2><div class="bd">{''.join(f'<div class="rw"><h3>{r[1]}</h3><ol>{"".join(step(i) for i in r[2].split(","))}</ol></div>' for r in FL[k])}<a class="nx" href="#{nx}">다음 분야, {GD[nx][1]}</a></div></section>'''
pts=[(620+505*math.cos(2*math.pi*k/10-math.pi/2),380+300*math.sin(2*math.pi*k/10-math.pi/2)) for k in range(10)];ar=''
for k in range(10):  # 상자 가장자리에서 다음 상자 가장자리까지
    (ax,ay),(bx,by)=pts[k],pts[(k+1)%10];dx,dy=bx-ax,by-ay;c=min(86/abs(dx) if dx else 9,58/abs(dy) if dy else 9);d=math.hypot(dx,dy);e2=c+13/d;ar+=f'<path d="M{ax+dx*c:.0f} {ay+dy*c:.0f}L{bx-dx*e2:.0f} {by-dy*e2:.0f}" marker-end="url(#ah)"/>'
loop=f'''<div class="lp"><svg viewBox="0 0 1240 760" aria-hidden="true"><defs><marker id="ah" viewBox="0 0 10 10" refX="5" refY="5" markerWidth="4.4" markerHeight="4.4" orient="auto"><path d="M0 0L10 5L0 10Z" fill="#ffc44d"/></marker></defs><g fill="none" stroke="#ffc44d" stroke-width="7">{ar}</g></svg><a class="ct" href="/total/" target="_top"><img src="/brand/orbit/mark-white.svg" width="210" height="210" alt="지팍스 오르빗(GIPAX ORBIT) 대표 홈"></a><ol>{''.join(f'<li style="--l:{x/12.4:.2f}%;--t:{y/7.6:.2f}%;--k:{GD[k][3]}"><a href="#{k}">{mk(GD[k][2])}<b>{GD[k][1]}</b><small>{WY[k]}</small></a></li>' for k,(x,y) in zip(ORD,pts))}</ol></div>'''
T2='홈 300 화살표 연동표 | 지금 상황에서 다음에 쓸 홈까지';X2='상황 예순 가지마다 홈 다섯 곳을 쓰는 차례대로 화살표로 이었습니다. 지팍스 오르빗의 열린 홈 290곳과 준비하는 홈 열 곳이 모두 들어 있습니다.'
TAB=lambda a:f'<nav class="two" aria-label="연동표 고르기"><a href="/300/"{" aria-current=page" if a else ""}>둥근 연동표</a><a href="/300/arrow/"{"" if a else " aria-current=page"}>화살표 연동표</a></nav>'
ap=page[:page.index('<title>')]+f'''<title>{T2}</title><meta name="description" content="{X2}"><link rel="canonical" href="https://www.gipax.kr/300/arrow/"><meta property="og:title" content="{T2}"><meta property="og:description" content="{X2}"><meta property="og:url" content="https://www.gipax.kr/300/arrow/"><meta property="og:type" content="website"><meta property="og:image" content="https://www.gipax.kr/total/og.png"><meta name="twitter:card" content="summary_large_image"><link rel="icon" href="/brand/orbit/badge.svg"><style>{open(A+'/s.css',encoding='utf8').read()}{open(A+'/flow.css',encoding='utf8').read()}</style><script>if(/[?&]in=1/.test(location.search))document.documentElement.className='in'</script></head><body>
<header><a href="/total/"><img src="/brand/orbit/logo-h.svg" width="220" height="60" alt="지팍스 오르빗(GIPAX ORBIT)"></a></header><main><div class="hd"><h1>지금 상황을 고르면 다음에 쓸 홈까지 이어집니다</h1><p>화살표를 따라 다음에 필요한 홈을 여시면 됩니다. 꼭 이 차례대로 쓰셔야 하는 것은 아니고, 필요한 곳부터 여셔도 됩니다.</p></div>{TAB(0)}{loop}{''.join(fsec(k,ORD[(n+1)%10]) for n,k in enumerate(ORD))}</main><script>{open(A+'/flow.js',encoding='utf8').read()}</script></body></html>'''
q=R+'/300/arrow/index.html'
if os.path.exists(q):assert '홈 300 화살표' in open(q,encoding='utf8').read()
os.makedirs(R+'/300/arrow',exist_ok=True);open(q,'w',encoding='utf8').write(ap)
page=page.replace('\n<div class="t3w"','\n'+TAB(1)+'<div class="t3w"',1);assert 'class="two"' in page;open(p,'w',encoding='utf8').write(page);print('화살표 상황',sum(len(v) for v in FL.values()),len(ap)//1024,'KB')
