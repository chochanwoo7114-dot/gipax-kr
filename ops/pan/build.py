#!/usr/bin/env python3
"""생활 판 100(ops/pan): 대표 홈 열 곳에 '오늘의 판'을 넣고 하루한판 안에 모음(/hanpan/life/)을 만든다. 2026-12-30 대표 지시.
문제는 pan.txt 한 곳에서 고친다. 줄 하나가 판 하나: 상황|맞는 것|다른 것|다른 것|풀이. 머리줄은 # 이름|홈|주소 이름|제목|단추|단추 주소.
쓰는 법: node ops/pan/test.js(틀림 0) → python3 ops/pan/build.py → top100/apply.py --only /hanpan/. 열 홈을 다시 만든 뒤에도 돌린다.
지킬 것: 연속 기록을 끊어 겁주지 않는다. 점수, 돈, 뽑기, 순위표를 넣지 않는다. 법과 기한은 확인한 것만 적는다(2026-12-30 확인)."""
import os,re,json,html,sys
H=os.path.dirname(os.path.abspath(__file__));R=os.path.dirname(os.path.dirname(H));E=html.escape
C=dict(cash='#17456b',insa='#0b5c4a',forms='#7a3b12',buy='#2b3f73',mureum='#3d5a1c',bizauto='#5a2d6e',money='#1a5a6b',phish='#8c1c1c',trade='#4a4a1a',safety='#8a4300')
F=dict(cash=('cashflow','<!--gip-rate-->'),insa=('insa','<footer class="ft">'),forms=('forms','<footer>'),buy=('buy','<section class="ask" id="req">'),mureum=('mureum','<!--gip-trio-->'),bizauto=(None,'<footer class="gip-footer"'),money=('money100','<footer>'),phish=('phish60','<footer>'),trade=('trade','<footer>'),safety=('safety','<footer class="ft">'))
G=[];cur=None
for l in open(H+'/pan.txt',encoding='utf8'):
    l=l.strip()
    if not l:continue
    if l[0]=='#':
        a=l[2:].split('|');cur=dict(id=a[0],n=a[1],h=a[2],t=a[3],b=a[4],u=a[5],q=[]);G.append(cur)
    else:
        a=l.split('|');assert len(a)==5,l;cur['q'].append(a)
assert len(G)==10 and all(len(g['q'])==10 for g in G)
W='https://www.gipax.kr'
def full(u):return u if u.startswith('http') else W+u
O=R+'/hanpan/life';os.makedirs(O,exist_ok=True)
open(O+'/d.js','w',encoding='utf8').write('window.GPAN='+json.dumps({g['id']:dict(t=g['t'],c=C[g['id']],s=i,b=g['b'],u=full(g['u']),q=g['q']) for i,g in enumerate(G)},ensure_ascii=False,separators=(',',':'))+';\n')
for f in('pan.js','pan.css'):open(O+'/'+f,'w',encoding='utf8').write(open(H+'/'+f,encoding='utf8').read())
def box(g,home,abs_=''):
    p='열 판을 모두 해도 10분이 걸리지 않습니다. 틀려도 잃는 것은 없습니다.'
    more=f'<a href="{abs_}/hanpan/life/">다른 상황 100가지</a>' if home else f'<a href="{full(g["u"])}">{E(g["n"])} 홈</a>'
    q=g['q'][0]
    return f'<section class="gpan" id="{"pan" if home else "p-"+g["id"]}" data-pan="{g["id"]}" data-no-art aria-labelledby="ph-{g["id"]}" style="--c:{C[g["id"]]}"><div><h2 id="ph-{g["id"]}">{E(g["t"])}</h2><p class="gp-pl">진짜 겪는 상황입니다. 읽고 하나를 고르세요. {p}</p><ol class="gp-pr" aria-label="판 고르기"></ol><div class="gp-bd"><div><p class="gp-q">{E(q[0])}</p></div><div><p>{E(q[4])}</p></div></div><p class="gp-nt">기록은 이 기기에만 남습니다. 일반적인 안내이며 내 사정에 따라 답이 달라질 수 있습니다. {more} <button type="button" class="gp-rs" style="background:none;border:0;padding:8px;font:inherit;color:inherit;text-decoration:underline;cursor:pointer">기록 지우기</button></p></div></section>'
import hashlib
V=hashlib.md5(''.join(open(O+'/'+f,encoding='utf8').read() for f in('d.js','pan.js','pan.css')).encode()).hexdigest()[:6]
t=open(O+'/pan.js',encoding='utf8').read().replace('d.js?v=1','d.js?v='+V);open(O+'/pan.js','w',encoding='utf8').write(t)
def inc(a):return f'<link rel="stylesheet" href="{a}/hanpan/life/pan.css?v={V}"><script src="{a}/hanpan/life/pan.js?v={V}" defer></script>'
for g in G:
    d,at=F[g['id']];f=R+f'/{d}/index.html' if d else os.path.join(os.path.dirname(R),'ext/bizauto-co-kr/index.html');a='' if d else W
    s=open(f,encoding='utf8').read();s=re.sub(r'<!--gip-pan-->.*?<!--/gip-pan-->\n?','',s,flags=re.S);k=s.find(at);assert k>0,(g['id'],at)
    s=s[:k]+'<!--gip-pan-->'+inc(a)+box(g,1,a)+'<!--/gip-pan-->\n'+s[k:];open(f,'w',encoding='utf8').write(s)
f=R+'/hanpan/index.html';s=open(f,encoding='utf8').read();s=re.sub(r'<!--gip-pan-->.*?<!--/gip-pan-->\n?','',s,flags=re.S);k=s.find('<footer')
s=s[:k]+'<!--gip-pan--><section style="background:#1a5a6b;color:#fff;padding:40px 18px"><div style="max-width:1080px;margin:0 auto"><h2 style="margin:0 0 8px;font-size:28px;color:#fff">생활 판 100</h2><p style="margin:0 0 18px;font-size:18px;color:#fff">보이스피싱, 첫 직원, 돈 빌려주기. 진짜 겪는 상황에서 고르는 게임입니다.</p><a href="/hanpan/life/" style="display:inline-block;padding:14px 22px;background:#fff;color:#123f4c;font-weight:700;font-size:18px;text-decoration:none;border-radius:4px">상황 100가지 해 보기</a></div></section><!--/gip-pan-->\n'+s[k:];open(f,'w',encoding='utf8').write(s)
# 모음
h=open(R+'/hanpan/index.html',encoding='utf8').read();head=h[:h.index('<main')];foot=h[h.index('<footer'):]
head=re.sub(r'<title>.*?</title>','<title>생활 판 100 | 진짜 겪는 상황에서 고르는 게임</title>',head)
D='보이스피싱, 첫 직원, 외상값, 전세, 안전사고까지. 진짜 겪는 상황 100가지를 읽고 하나를 고르는 무료 게임입니다. 가입, 광고, 결제가 없습니다.'
head=re.sub(r'(<meta name="description" content=")[^"]*',lambda m:m[1]+D,head);head=re.sub(r'(<meta property="og:description" content=")[^"]*',lambda m:m[1]+D,head);head=re.sub(r'(<meta property="og:title" content=")[^"]*',lambda m:m[1]+'생활 판 100',head)
head=head.replace('"https://www.gipax.kr/hanpan/"','"https://www.gipax.kr/hanpan/life/"')
head=re.sub(r'<script type="application/ld\+json">.*?</script>','',head,flags=re.S).replace('</head>','<script type="application/ld+json">'+json.dumps({"@context":"https://schema.org","@type":"Game","name":"생활 판 100","url":W+"/hanpan/life/","description":D,"inLanguage":"ko","isAccessibleForFree":True,"publisher":{"@type":"Organization","name":"지팍스(GIPAX)","url":W+"/"}},ensure_ascii=False)+'</script>'+inc('')+'<style>.gtop{background:#123f4c;color:#fff;padding:56px 18px}.gtop>div{max-width:1080px;margin:0 auto}.gtop h1{font-size:clamp(34px,5.4vw,58px);line-height:1.2;margin:0 0 12px;color:#fff;letter-spacing:-.02em}.gtop p{font-size:20px;line-height:1.6;margin:0 0 24px;max-width:34em;color:#fff}.gtop ul{list-style:none;margin:0;padding:0;display:grid;grid-template-columns:repeat(auto-fill,minmax(190px,1fr));gap:1px;background:#3f6b78}.gtop li a{display:block;padding:16px;background:#123f4c;color:#fff;text-decoration:none;font-weight:700;font-size:18px;min-height:88px}.gtop li span{display:block;font-weight:400;font-size:16px;margin-top:4px}.gpan:nth-of-type(odd){background:#fff}.gpan:nth-of-type(odd) .gp-bd{background:#f3f6f7}</style></head>')
nav=''.join(f'<li><a href="#p-{g["id"]}">{E(g["n"])}<span>{E(g["t"])}</span></a></li>' for g in G)
open(O+'/index.html','w',encoding='utf8').write(head+f'<main id="m" tabindex="-1"><div class="gtop"><div><h1>이럴 때 어떻게 하시겠어요?</h1><p>가입도 광고도 없습니다. 돈, 사람, 법, 안전에서 진짜 겪는 상황 100가지를 미리 겪어 봅니다.</p><ul>{nav}</ul></div></div>'+''.join(box(g,0) for g in G)+'</main>'+foot)
p=O+'/index.html';z=open(p,encoding='utf8').read().replace('href="#all"','href="/hanpan/#all"').replace('href="#stamp"','href="/hanpan/#stamp"').replace('<main id="m"','<main id="gip-main"');open(p,'w',encoding='utf8').write(z)
print('판 100, 홈 10, 판본',V)
