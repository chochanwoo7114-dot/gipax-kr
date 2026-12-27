#!/usr/bin/env python3
"""캐러셀 엔진 (2026-12-28 대표 지시): data/날짜.json 의 글을 카드 10장(1080x1350 JPG)으로 그리고, 검사를 통과한 것만 송출함(ops/sns/outbox.json)에 넣는다.
쓰는 법: python3 ops/carousel/make.py            오늘부터 뒤의 자료를 모두 그리고 송출함에 넣음
        python3 ops/carousel/make.py --check    그리지 않고 글만 검사
글 하나: {"slot":1|2|3,"key":"영문","tpl":"a"|"b","title":"표지","sub":"표지 아래 한 줄","cards":[["제목","설명"]x8],"end":["마무리 제목","마무리 설명"],"url":"https://…","tags":"#…","src":["근거 주소나 우리 홈 주소"],"id":"T001 주제 번호","lead":"글 셋째 줄에 넣을 한 문장(60자 안, 날마다 다르게)"}
틀 a 군청 판(실무), 틀 b 점검표(생활·돈 공부). 틀을 바꾸려면 CSS 만 고친다."""
import json,os,re,sys,glob,html,datetime
O=os.path.dirname(os.path.abspath(__file__));R=os.path.dirname(os.path.dirname(O));e=html.escape
KST=datetime.timezone(datetime.timedelta(hours=9));TODAY=datetime.datetime.now(KST).strftime('%Y-%m-%d');OUT=R+'/img/sns/car';SITE='https://www.gipax.kr/img/sns/car/'
AT={1:'07:00',2:'12:20',3:'19:00'};END='더 자세한 기사는 thedailymoney.com에서 확인'
BAN=re.compile(r'최초|최고(?!장)|유일|1위|보장(?!하지|보험|제도|급여)|무조건|벤치마킹|무료 미끼|공식 파트너|목표가|마감 임박|100\s?%|매수|매도|추천 ?종목|대박|급등|수익률 ?\d|[→—]|\.\.\.|…')
def cap(x):
    b='\n'.join('· '+t for t,_ in x['cards'][:3])
    return f"{x['title']}\n{b}\n{x.get('lead') or '카드 10장으로 정리했습니다. 저장해 두고 하나씩 확인하세요.'}\n{x['url']}\n※ 일반 정보 · 광고(GIP 자사 안내)\n{END}\n{x['tags']}"
def load():
    D={}
    for f in sorted(glob.glob(O+'/data/20*.json')):D[os.path.basename(f)[:10]]=json.load(open(f,encoding='utf8'))
    return D
def check(D):
    """글 검사. 문제가 있으면 [(날짜, 편, 까닭)]"""
    P=[];seen={}
    for d,L in D.items():
        a=lambda w,x=None:P.append((d,(x or {}).get('slot','-'),w))
        if sorted(x.get('slot') for x in L)!=[1,2,3]:a('하루 세 편(1, 2, 3)이 아님')
        if d>='2026-12-31' and sum('8가지' in x.get('title','') for x in L)>1:a('"8가지" 표지는 하루 한 편까지')
        for x in L:
            for k in('key','tpl','title','sub','cards','end','url','tags','src'):
                if not x.get(k):a('빈 칸: '+k,x)
            if len(x.get('cards',[]))!=8:a(f"본문 카드 {len(x.get('cards',[]))}장(8장이어야 함)",x);continue
            t=' '.join([x['title'],x['sub'],*sum(x['cards'],[]),*x['end']]);m=BAN.search(t)
            if m:a('쓰지 않는 말: '+m[0],x)
            if not re.fullmatch('[a-z0-9]+',x['key']):a('key 는 영문 소문자와 숫자만',x)
            if len(x['title'])>30:a(f"표지 제목 {len(x['title'])}자(30자까지)",x)
            if len(x['sub'])>44:a('표지 아래 글 44자 넘음',x)
            for i,(h,b) in enumerate(x['cards'],2):
                if len(h)>24:a(f'{i}장 제목 {len(h)}자(24자까지)',x)
                if not 20<=len(b)<=110:a(f'{i}장 설명 {len(b)}자(20~110자)',x)
            if len({h for h,_ in x['cards']})<8:a('같은 카드 제목이 있음',x)
            if x['title'] in seen:a('같은 표지가 이미 있음: '+seen[x['title']],x)
            seen[x['title']]=d
            u=x['url'];m=re.match(r'https://www\.gipax\.kr(/[^#?]*)',u)
            if m and not os.path.exists(R+m[1]+('index.html' if m[1].endswith('/') else '')):a('없는 주소 '+u,x)
            if any(h in u for h in('lifesignal','fingame')):a('홍보하지 않는 홈',x)
            if len(cap(x))>455:a(f'글 {len(cap(x))}자(455자까지)',x)
            if x['tags'].count('#')>5:a('해시태그 5개 넘음',x)
    return P
CSS='''*{box-sizing:border-box;margin:0}body{width:1080px;height:1350px;font-family:"Noto Sans CJK KR","Noto Sans KR",sans-serif;word-break:keep-all;overflow-wrap:break-word;letter-spacing:-.02em}
.c{position:relative;width:1080px;height:1350px;overflow:hidden;display:flex;flex-direction:column}.m{flex:1;min-height:0;display:flex;flex-direction:column;justify-content:center;padding:0 88px}.f{display:flex;justify-content:space-between;align-items:center;height:112px;padding:0 88px;font-size:32px;font-weight:700}.f b{font-weight:900}
.a{background:#0A2A55;color:#fff}.a .f{background:#eec25a;color:#0A2A55}.a.in{background:#fff;color:#0A2A55}.a.in .f{background:#0A2A55;color:#fff}.t,.h{text-wrap:balance}.p,.s{text-wrap:pretty}.a .t{font-size:104px;font-weight:900;line-height:1.22}.a .s{margin-top:44px;font-size:46px;font-weight:500;line-height:1.5;color:#cfe0f5}.a .n{font-size:250px;font-weight:900;line-height:.95;color:#eec25a;letter-spacing:-.06em;margin-bottom:30px}.a .h{font-size:80px;font-weight:900;line-height:1.28}.a .p{margin-top:40px;font-size:53px;font-weight:500;line-height:1.56}.a.cv::before{content:"";width:100%;height:26px;background:#eec25a}
.b{background:#eec25a;color:#101820}.b .f{border-top:5px solid #101820}.b.in{background:#eaf2fa}.b.in .m{justify-content:flex-start;padding-top:96px;background:repeating-linear-gradient(#0000 0 74px,#c9dcef 74px 76px)}.b .t{font-size:106px;font-weight:900;line-height:1.22}.b .s{margin-top:44px;font-size:46px;font-weight:700;line-height:1.5}.b .n{display:flex;align-items:center;gap:28px;font-size:52px;font-weight:900;color:#c8102e;margin-bottom:46px}.b .n i{width:112px;height:112px;border:12px solid #c8102e;position:relative;background:#fff}.b .n i::after{content:"";position:absolute;left:26px;top:-22px;width:42px;height:86px;border:solid #c8102e;border-width:0 18px 18px 0;transform:rotate(42deg)}.b.in .x{background:#fff;border:5px solid #101820;padding:64px 54px;min-height:720px;display:flex;flex-direction:column;justify-content:center}.b .h{font-size:80px;font-weight:900;line-height:1.3}.b .p{margin-top:38px;font-size:54px;font-weight:500;line-height:1.6}
.end .t{font-size:88px}'''
def page(x,i):
    k=x['tpl'];f=lambda l,r:f'<div class="f"><b>{l}</b><span>{r}</span></div>'
    if i==1:return f'<div class="c {k} cv"><div class="m"><div class="t">{e(x["title"])}</div><div class="s">{e(x["sub"])}</div></div>{f("조찬우의 직설","옆으로 넘겨 보세요")}</div>'
    if i==10:return f'<div class="c {k} cv end"><div class="m"><div class="t">{e(x["end"][0])}</div><div class="s">{e(x["end"][1])}</div></div>{f(e(re.sub("https://(www.)?","",x["url"]).split("#")[0].rstrip("/")),"저장해 두세요")}</div>'
    h,b=x['cards'][i-2];n=i-1
    if k=='a':return f'<div class="c a in"><div class="m"><div class="n">{n}</div><div class="h">{e(h)}</div><div class="p">{e(b)}</div></div>{f("조찬우의 직설",f"{i} / 10")}</div>'
    return f'<div class="c b in"><div class="m"><div class="n"><i></i>{n}번째 확인</div><div class="x"><div class="h">{e(h)}</div><div class="p">{e(b)}</div></div></div>{f("조찬우의 직설",f"{i} / 10")}</div>'
def name(d,x):return f"{d}-car{x['slot']}-{x['key']}"
def render(D):
    from playwright.sync_api import sync_playwright
    os.makedirs(OUT,exist_ok=True);bad=[];n=0
    with sync_playwright() as p:
        b=p.chromium.launch();g=b.new_page(viewport={'width':1080,'height':1350})
        for d,L in D.items():
            if d<TODAY:continue
            for x in L:
                import hashlib;h=hashlib.sha256((json.dumps(x,ensure_ascii=False,sort_keys=True)+CSS).encode()).hexdigest()[:12];hf=f'{OUT}/{name(d,x)}.txt'
                if os.path.exists(hf) and open(hf).read()==h:continue
                for i in range(1,11):
                    g.set_content(f'<meta charset="utf-8"><style>{CSS}</style>'+page(x,i));g.evaluate('document.fonts.ready')
                    o=g.evaluate("""()=>{const m=document.querySelector('.m'),r=m.getBoundingClientRect();let v=0;m.querySelectorAll('*').forEach(e=>{const q=e.getBoundingClientRect();v=Math.max(v,q.bottom-r.bottom+30,r.top+30-q.top,q.right-1080+60)});return v}""")
                    if o>0:bad.append((d,x['slot'],f'{i}장 글이 칸을 {o:.0f}px 넘음'))
                    g.screenshot(path=f'{OUT}/{name(d,x)}-{i:02d}.jpg',type='jpeg',quality=84);n+=1
                open(hf,'w').write(h)
        b.close()
    return bad,n
def main():
    D=load();P=check(D)
    if '--check' in sys.argv:
        for p in P:print(' ',*p)
        print('글 검사',sum(map(len,D.values())),'편, 고칠 것',len(P));sys.exit(1 if P else 0)
    bad,n=render(D);P+=bad;no={(d,s) for d,s,_ in P if s!='-'}
    q=R+'/ops/sns/outbox.json';B=json.load(open(q,encoding='utf8'));B=[y for y in B if not(y.get('src')=='캐러셀' and y['date']>=TODAY)];k=0
    for d,L in D.items():
        if d<TODAY:continue
        for x in L:
            if (d,x['slot']) in no:continue
            B.append({'id':name(d,x),'date':d,'at':AT[x['slot']],'text':cap(x),'media':[f'{SITE}{name(d,x)}-{i:02d}.jpg' for i in range(1,11)],'src':'캐러셀'});k+=1
    json.dump(B,open(q,'w',encoding='utf8'),ensure_ascii=False,indent=1)
    lim=(datetime.datetime.now(KST)-datetime.timedelta(days=12)).strftime('%Y-%m-%d')   # 올라간 지 12일 넘은 그림은 지워 자리를 아낀다(각 채널에 이미 올라감)
    for f in glob.glob(OUT+'/20*'):
        if os.path.basename(f)[:10]<lim:os.remove(f)
    json.dump({'at':datetime.datetime.now(KST).strftime('%Y-%m-%d %H:%M'),'days':{d:len(L) for d,L in D.items()},'cards':10*sum(map(len,D.values())),'queued':k,'fix':[list(p) for p in P]},open(O+'/status.json','w',encoding='utf8'),ensure_ascii=False,indent=1)
    print('새로 그린 카드',n,'송출함',k,'고칠 것',P);sys.exit(1 if P else 0)
if __name__=='__main__':main()
