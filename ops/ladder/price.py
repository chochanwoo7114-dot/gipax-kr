"""상품과 값 모두 보기(/price/). 상담으로만 안내하던 상품도 종류, 받는 것, 값을 모두 적는다. python3 ops/ladder/price.py"""
import os,re,html;from build import *
TY={1:('맞춰 드림','적어 주신 내용으로 만들어 5영업일 안에'),2:('파일로 받기','결제하면 바로'),3:('맞춰 드림','자료를 받은 뒤 만들어 드림'),4:('계속 쓰기','정해진 기간 동안'),5:('맡기기','2영업일 안에 연락해 날짜를 정함')}
def kind(i,s):return 2 if i.startswith('BAL-') else s
def page():
    M,S=main();ON=set(G['online']);sec='';nav='';n=0;cnt={}
    for c,cn in CAT:
        nav+=f'<li><a href="#p-{c}">{cn}</a></li>';h=''
        for cc,g,pain,_ in R+([['life','balloon','응원하는 마음을 보내고 싶어요','']] if c=='life' else []):
            if cc!=c:continue
            x=M[g];h+=f'<h3 id="g-{g}">{E(pain)}</h3><ul>'
            for y in sorted(x['items'],key=lambda y:(kind(y['id'],S[y['id']]),y['price'])):
                k=kind(y['id'],S[y['id']]);t=TY[k][0];cnt[t]=cnt.get(t,0)+1;n+=1
                d=re.sub(r'\s*(·\s*)?\(?(공급가 )?[\d,]+원 \+ 부가세\)?\.?\s*$','',y['desc']).rstrip(' ·')
                u=('/pay/#'+y['id']) if g in ON else loc(x['home'])
                h+=f'<li data-t="{k if k!=3 else 1}"><a href="{E(u)}">{E(y["name"])}</a><b>{W(y["price"])}</b><small>{t}</small>{E(d)}</li>'
            h+='</ul>'
        sec+=f'<section id="p-{c}"><h2>{cn}</h2><div>{h}</div></section>'
    f=open(ROOT+'/ops/ladder/fix.html',encoding='utf8').read();css=f[f.index('<style>')+7:f.index('</style>')];foot=f[f.index('<footer'):f.index('</footer>')+9]
    css+='''.hero h1{font-size:clamp(2.4rem,8vw,5.2rem)}.kd{display:flex;flex-wrap:wrap;gap:10px;margin:18px 0 0;padding:0;border:0}.kd label{display:inline-flex;align-items:center;gap:8px;min-height:48px;padding:6px 16px;background:#fff;border:2px solid var(--i);font-weight:700;cursor:pointer}.kd input{width:22px;height:22px;accent-color:var(--g)}h3{font-size:1.2rem;line-height:1.45;margin:30px 0 6px}h3:first-child{margin-top:14px}section ul{list-style:none;margin:0;padding:0}section li{border-top:1px solid var(--l);padding:14px 130px 14px 0;position:relative;font-size:1rem;color:var(--m)}section li a{display:block;color:var(--i);font-weight:700;font-size:1.1rem;min-height:32px}section li b{position:absolute;right:0;top:14px;color:var(--i);font-size:1.12rem;white-space:nowrap}section li small{display:inline-block;margin-right:10px;padding:0 9px;background:#e2f1e8;color:var(--g);font-weight:700;font-size:.92rem}@media(max-width:480px){section li{padding-right:0}section li b{position:static;display:block}}'''
    t=f'상품 {n}개의 값을 모두 적었습니다. 이름, 받는 것, 부가세가 들어간 값을 보고 고르세요.'
    o=f'''<!doctype html><html lang="ko"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>상품과 값 모두 보기 | 지팍스 오르빗</title><meta name="description" content="{t}"><link rel="canonical" href="https://www.gipax.kr/price/"><meta property="og:title" content="상품과 값 모두 보기"><meta property="og:description" content="{t}"><meta property="og:image" content="https://www.gipax.kr/fix/og.png"><meta property="og:url" content="https://www.gipax.kr/price/"><meta property="og:type" content="website"><meta name="twitter:card" content="summary_large_image"><meta name="theme-color" content="#0b4d36"><link rel="icon" href="/icon-192.png?v=2"><link rel="apple-touch-icon" href="/icon-192.png?v=2"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin><link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Noto+Sans+KR:wght@400;600;800;900&display=swap"><style>{css}</style></head><body>
<header><div class="w"><a href="/">지팍스 오르빗</a><div><a href="/fix/">불편으로 찾기</a><a href="/pay/">결제 센터</a></div></div></header>
<main id="main"><div class="hero"><div class="w"><h1>상품과 값<br>모두 보기</h1><input id="q" type="search" aria-label="상품 찾기" placeholder="예: 급여, 전세, 수출" autocomplete="off"><fieldset class="kd"><legend class="lg">종류</legend>{"".join(f'<label><input type="checkbox" value="{k}" checked>{v}</label>' for k,v in((2,"파일로 받기"),(1,"맞춰 드림"),(4,"계속 쓰기"),(5,"맡기기")))}</fieldset><p id="st" role="status">{t}</p></div></div>
<div class="w"><ul class="jump">{nav}</ul><div id="ls">{sec}</div><p id="none" hidden>맞는 상품이 없습니다. 다른 말로 찾거나 02-783-3114로 물어보세요.</p></div>
<div class="how"><div class="w"><h2>종류는 네 가지입니다</h2><p>파일로 받기: 결제하면 바로 내려받습니다. 맞춰 드림: 적어 주신 내용이나 자료로 만들어 보내 드립니다. 계속 쓰기: 정해진 기간 동안 쓰며 저절로 다시 결제되지 않습니다. 맡기기: 상품 소개에서 신청하면 담당자가 2영업일 안에 연락해 날짜와 자료를 정합니다.</p><p>적힌 값은 상품 설명에 있는 일까지의 값입니다. 일이 더 늘면 시작하기 전에 먼저 말씀드리고, 동의 없이 더 받지 않습니다. 법률, 세무, 노무 대리와 진단은 하지 않습니다.</p><p><a href="/pay/#refund">환불 규정 보기</a></p></div></div></main>{foot}
<script>(function(){{var D=document,q=D.getElementById('q'),L=[].slice.call(D.querySelectorAll('#ls li')),K=[].slice.call(D.querySelectorAll('.kd input')),st=D.getElementById('st'),base=st.textContent;L.forEach(function(l){{l._t=(l.textContent+' '+l.parentNode.previousElementSibling.textContent).toLowerCase()}});function go(){{var w=q.value.trim().toLowerCase().split(/\\s+/).filter(Boolean),k={{}},n=0;K.forEach(function(x){{if(x.checked)k[x.value]=1}});L.forEach(function(l){{var ok=!!k[l.dataset.t]&&w.every(function(x){{return l._t.indexOf(x)>=0}});l.hidden=!ok;if(ok)n++}});[].forEach.call(D.querySelectorAll('#ls ul'),function(u){{var h=!u.querySelector('li:not([hidden])');u.hidden=h;u.previousElementSibling.hidden=h}});[].forEach.call(D.querySelectorAll('#ls section'),function(s){{s.hidden=!s.querySelector('li:not([hidden])')}});D.getElementById('none').hidden=n>0;st.textContent=n===L.length?base:n+'개를 찾았습니다.'}}q.addEventListener('input',go);K.forEach(function(x){{x.addEventListener('change',go)}})}})()</script><script src="/lib/askai.js?v=1" defer></script></body></html>'''
    o=o.replace('.lg','.lg').replace('</style>','.lg{position:absolute;width:1px;height:1px;overflow:hidden;clip-path:inset(50%)}</style>')
    os.makedirs(ROOT+'/price',exist_ok=True);open(ROOT+'/price/index.html','w',encoding='utf8').write(o)
    p=ROOT+'/sitemap.xml';s=open(p,encoding='utf8').read()
    if '/price/</loc>' not in s:open(p,'w',encoding='utf8').write(s.replace('</urlset>','<url><loc>https://www.gipax.kr/price/</loc></url>\n</urlset>'))
    print('값 화면',n,cnt)
def find():   # 200/find.json(국내 홈 찾기와 장바구니 자료)에 빠진 상품을 같은 묶음의 홈 번호로 더하고 이름과 값을 맞춘다
    f=ROOT+'/200/find.json';j=json.load(open(f,encoding='utf8'));P={x[0]:x for x in j['p']};a=0
    for g in G['groups']:
        h=next((P[y['id']][4] for y in g['items'] if y['id'] in P),None)
        for y in g['items']:
            d=re.sub(r'\s*·\s*공급가.*$','',y['desc'])
            if y['id'] in P:P[y['id']][1]=y['name'];P[y['id']][3]=y['price']
            elif h and y['id'].endswith('-Y1'):j['p'].append([y['id'],y['name'],d,y['price'],h,'/pay/#'+y['id']]);a+=1
    json.dump(j,open(f,'w',encoding='utf8'),ensure_ascii=False,separators=(',',':'));print('찾기 자료에 더함',a)
if __name__=='__main__':page();find()
