#!/usr/bin/env python3
"""큰날 열 홈에 '마음'과 '이런 분은 사지 마세요' 칸을 끼워 넣는다 (2027-01-01 대표 지시: 공감 패키지).
글은 care.txt, 짧은 이야기는 story.txt 에서 고친다. 화면을 다시 만든 뒤(build.py)에도 이것을 돌린다. 여러 번 돌려도 같다.
지킬 것: 손님 말이나 후기를 지어내지 않는다. 좋은 점을 말한 다음에 모자란 점을 말한다. 사지 말라는 말은 진심일 때만 쓰고 값으로 겁주지 않는다."""
import os,re,html
O=os.path.dirname(os.path.abspath(__file__));G=os.path.dirname(os.path.dirname(O));os.chdir(G);E=html.escape
D={};C={};k=''
for l in open(O+'/care.txt',encoding='utf8'):
    l=l.strip()
    if not l or l[0]=='#':continue
    p=l.split('|')
    if l[0]=='@':k=p[0][1:];assert len(p)==4,l;D[k]=p[1:]
    else:assert len(p)==3 and p[0].startswith(k.upper()+'-'),l;C['BIG-'+p[0]]=p[1:]
S={('BIG-'+a):b for a,b in (l.strip().split('|') for l in open(O+'/story.txt',encoding='utf8') if l.strip() and l[0]!='#')}
assert len(D)==10 and len(C)==50 and set(S)==set(C)
JS='''<script id="care-js">document.addEventListener('click',function(e){var b=e.target.closest('.sd');if(!b)return;var t=b.dataset.t,u=location.origin+location.pathname+'#plan',o=b.textContent;function ok(m){b.textContent=m;setTimeout(function(){b.textContent=o},2500)}if(navigator.share)navigator.share({text:t,url:u}).catch(function(){});else if(navigator.clipboard)navigator.clipboard.writeText(t+' '+u).then(function(){ok('복사했습니다. 붙여 넣어 보내세요')},function(){ok('주소창의 주소를 보내 주세요')});else ok('주소창의 주소를 보내 주세요')})</script>'''
CSS='<style id="care-css">.care{background:var(--s);margin-top:60px;padding:46px 0 50px}.care h2{max-width:20em}.care .two{display:grid;grid-template-columns:repeat(auto-fit,minmax(290px,1fr));gap:24px 57px;margin-top:22px}.care h3{font-size:19px}.care .two p{font-size:17px}.g .cw{margin-top:10px;font-weight:700;color:var(--c)}.g .cx{margin-top:6px;padding-left:14px;border-left:3px solid var(--c);color:#33363c}.g .cx b{display:block}.g .cs{margin-top:6px}.sd{min-height:44px;margin-top:10px;padding:0;border:0;background:none;color:#1b1b1d;font:700 15px/1.4 inherit;font-family:inherit;text-decoration:underline;text-underline-offset:4px;cursor:pointer}.sd:focus-visible{outline:3px solid var(--c)}</style>'
for s,(m,t,w) in D.items():
    f=f'bigday/{s}/index.html';h=open(f,encoding='utf8',newline='').read()
    h=re.sub(r'<style id="care-css">.*?</style>|<div class="care" id="care">.*?</div><!--/care-->|<p class="cw">.*?</p>(?:<p class="cs">.*?</p>)?<p class="cx">.*?</p>(?:<button class="sd".*?</button>)?|<script id="care-js">.*?</script>','',h,flags=re.S)
    b=f'<div class="care" id="care"><div class="w"><h2>{E(m)}</h2><div class="two"><div><h3>먼저 드리는 말씀</h3><p>{E(t)}</p></div><div><h3>저희가 못 하는 것</h3><p>{E(w)}</p><p>이 약속은 국회일보사 대표 조찬우가 책임집니다. 전화 <a href="tel:02-783-3114">02-783-3114</a></p><p>아래 상품의 짧은 이야기는 있을 법한 장면을 그린 것이고 실제 손님의 사연이 아닙니다.</p></div></div></div></div><!--/care-->'
    a='<section class="w goods" id="goods">';assert h.count(a)==1,f;h=h.replace(a,b+a)
    assert h.count('</head>')==1;h=h.replace('</head>',CSS+'</head>');h=h.replace('</body>',JS+'</body>')
    n=0
    def row(x):
        global n
        r=x.group(0);c=re.search(r'data-id="([^"]+)"',r)
        if not c or c.group(1) not in C:return r
        n+=1;a,z=C[c.group(1)];q=r.index('</p></td>')+4
        return r[:q]+f'<p class="cw">{E(a)}</p><p class="cs">{E(S[c.group(1)])}</p><p class="cx"><b>이런 분은 사지 마세요</b> {E(z)}</p><button class="sd" type="button" data-t="{E(a)} 할 일표는 무료입니다.">필요한 분께 무료 할 일표 보내기</button>'+r[q:]
    h=re.sub(r'<tr>.*?</tr>',row,h,flags=re.S);assert n==5,(f,n)
    open(f,'w',encoding='utf8',newline='').write(h)
f='bigday/index.html';h=open(f,encoding='utf8',newline='').read()
if '/bigday/world/' not in h:
    a='<a href="/bigday/">큰날 모두 보기</a>';assert h.count(a)==1;open(f,'w',encoding='utf8',newline='').write(h.replace(a,a+'<a href="/bigday/world/" lang="en">In 10 languages</a>'))
print('공감 칸',len(D),'상품 말',len(C))
