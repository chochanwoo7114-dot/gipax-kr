#!/usr/bin/env python3
"""대표 홈 열 곳의 계약 브리핑(2027-01-03 대표 지시: 1,000만 원 이상 계약자용). 글은 d/홈.txt, 모양은 skin.py, 움직임은 brief.js.
python3 ops/brief10/build.py [홈 이름…] [--index 모음 화면도 새로, 그 뒤 top100/apply.py --only /briefing/]. 홈 화면을 다시 만든 뒤에도 돌린다(total 은 스스로 부른다). 보안관은 ../gipguard-kr 에 넣는다.
d/홈.txt: H 이름|주소|제목|누구 · 1,2,3 장면 · V 손님이 바꾸는 숫자 셋 · B 셈|단위|제목|내용|근거(꼭 12) · R 묶음 이름과 열 줄(꼭 8묶음) · P 값. 함께 쓰는 두 묶음(계약, 믿음)을 더해 근거가 꼭 100.
수치는 상품에 적힌 수, 출처가 있는 통계, 손님 숫자로 한 셈뿐이다. 납품 실적이나 효과를 지어내지 않는다."""
import os,re,sys,json,html,hashlib,shutil
O=os.path.dirname(os.path.abspath(__file__));R=os.path.dirname(os.path.dirname(O));W=os.path.dirname(R);os.chdir(R);sys.path.insert(0,O);from skin import SK
E=html.escape;rd=lambda p:open(p,encoding='utf8').read()
JS=rd(O+'/brief.js');BASE=rd(O+'/base.css');VER=hashlib.md5((JS+BASE).encode()).hexdigest()[:6]
ON=[('total','orbit','<section class="su"'),('package','box','<section id="apps1000"'),('world','pass_','<section class="al" id="ready"'),('app1000','seal','<section class="sec" id="why"'),('city','sign','<section id="why"'),('doneclass','chalk','<section id="lec"'),('newsroom','paper','<section id="when"'),('sitecheck','pen','<div class="w"><section|<div class="w">'),('pro','plan','<section id="toready"'),('guard','night','<section class="sec" id="gg-cash"')]
PAY=['돈은 세 번에 나눠 냅니다(계약할 때 30%, 절반을 받고 30%, 모두 확인하고 40%)','만든 것을 보신 뒤에 다음 돈을 냅니다','드리는 것과 날짜를 계약서에 하나씩 적습니다','들어 있지 않은 것도 계약 전에 적습니다','견적서는 영업일 이틀 안에 보냅니다','세금계산서를 보내 드립니다','중간에 그만두시면 드린 것만 셈하고 나머지를 돌려드립니다','우리가 약속을 못 지켜 끝나면 못 드린 몫을 모두 돌려드립니다','해마다 저절로 이어지거나 돈이 나가지 않습니다','필요 없는 것을 빼면 그만큼 값이 줄어듭니다']
PAYG=['설치비와 달마다 내는 값을 나눠 적습니다','무료 점검 결과를 보신 뒤에 정하십니다','하는 일의 범위를 계약서에 적습니다','장비 값이 따로인지 계약 전에 말씀드립니다','제휴 업체가 누구인지 견적에 적습니다','세금계산서를 보내 드립니다','큰 설치비는 단계마다 나눠 냅니다','설치한 뒤 다시 점검한 결과를 드립니다','모두 막아 준다고 약속하지 않습니다','필요 없는 겹은 빼고 견적을 냅니다']
TRU=['납품 기록이 아직 많지 않다는 것을 먼저 말씀드립니다','그래서 계약 전에 무료로 먼저 보시게 합니다','손님 자료를 공개된 곳에 두지 않습니다','비밀번호를 글로 보내 달라고 하지 않습니다','판매하는 회사와 대표 이름, 주소, 전화를 밝힙니다','정부와 제휴했다고 꾸미지 않습니다','AI가 쓴 글은 사람이 확인한 뒤 드립니다','우리 홈도 날마다 백 가지로 점검합니다','틀리면 까닭과 고칠 날짜를 알려 드립니다','신문 기사와 계약을 엮지 않습니다']
TRU[0]='납품 기록이 아직 없다는 것을 먼저 말씀드립니다'
ST=[('먼저 써 보기','무료 화면과 견본을 직원이 눌러 봅니다'),('견적','영업일 이틀 안에 하는 일과 값을 적어 보냅니다'),('계약과 30%','드리는 것과 날짜를 적습니다'),('절반과 30%','만든 것을 보고 고칠 곳을 말씀하십니다'),('확인과 40%','모두 확인하신 뒤 마지막 돈을 냅니다')]
STG=[('무료 점검','밖에서 보이는 빈틈을 봅니다'),('설명과 견적','급한 것부터 차례와 값을 적어 드립니다'),('계약','하는 일의 범위와 제휴 업체를 적습니다'),('설치','회사 크기에 따라 하루에서 여덟 주'),('다시 점검','막혔는지 확인하고 달마다 알려 드립니다')]
def cnt(k):
    t=json.loads(rd('ops/onto/today.json')) if os.path.exists('ops/onto/today.json') else {}
    s=rd('total/index.html');m=re.search(r'data-n="apps">([\d,]+)<',s) if k=='APPS' else re.search(r'열린 홈 (\d+)곳',s);return m[1].replace(',','')
def load(k):
    d=dict(s={},b=[],r=[],p=[])
    for l in rd(f'{O}/d/{k}.txt').splitlines():
        if l[1:2]=='|':
            a=l.split('|')
            if l[0]=='H':d['h']=a[1:]
            elif l[0] in'123':d['s'][l[0]]=a[1:]
            elif l[0]=='V':d['v']=[re.fullmatch(r'(.+)=(\d+)(.*)',x).groups() for x in a[1:]]
            elif l[0]=='B':d['b'].append([re.sub(r'\{(\w+)\}',lambda m:cnt(m[1]),a[1])]+a[2:])
            elif l[0]=='R':d['r'].append((a[1],[]))
            elif l[0]=='P':d['p'].append(a[1:])
        elif l:d['r'][-1][1].append(l)
    d['r']+=[('계약이 안전합니다',PAYG if k=='guard' else PAY),('믿고 물어볼 수 있습니다',TRU)]
    assert len(d['b'])==12 and len(d['r'])==10 and all(len(x[1])==10 for x in d['r']) and len({y for x in d['r'] for y in x[1]})==100 and len(d['v'])==3,k
    for b in d['b']:assert len(b)==5 and re.fullmatch(r'[abc\d.+\-*/() ]+',b[0]),(k,b)
    return d
def won(v):
    v=round(v/1e4)*10000
    if v<1e4:return f'{v:,}원'
    e,m=divmod(v,10**8);m//=10000;return (f'{e:,}억'+(' ' if m else '') if e else '')+(f'{m:,}만' if m else '')+' 원'
def fm(v,u):return (won(v) if v>=1e4 else f'{round(v):,}원') if u=='원' else (f'{round(v,1):g}' if v<10 or u=='%' and v<100 else f'{int(v+.5):,}')+u
def sec(k,sk):
    d=load(k);nm,css,pre=SK[sk];V=[float(x[1]) for x in d['v']];n=[0];url='https://gipguard.kr/' if k=='guard' else f'https://www.gipax.kr/{d["h"][0]}/'
    bx=''.join(f'<li><strong data-i="{i}" data-u="{E(b[1])}">{fm(eval(b[0],{},dict(a=V[0],b=V[1],c=V[2])),b[1])}</strong><b>{E(b[2])}</b><p>{E(b[3])}</p><small>{E(b[4])}</small></li>' for i,b in enumerate(d['b']))
    if k=='total':
        os.makedirs('briefing',exist_ok=True);json.dump(d['r'],open('briefing/total.json','w',encoding='utf8'),ensure_ascii=False,separators=(',',':'))
        g='<div class="bf-g" data-src="/briefing/total.json"></div><div class="bf-bt bf-ld"><button type="button" class="bf-b">근거 100가지 펼치기</button></div>'.replace('class="bf-bt bf-ld"><button type="button" class="bf-b"','class="bf-bt"><button type="button" class="bf-b bf-ld"')
    else:g='<div class="bf-g">'+''.join(f'<details{" open" if i==0 else ""}><summary>{E(a)}</summary><ol start="{i*10+1}">{"".join(f"<li>{E(y)}</li>" for y in L)}</ol></details>' for i,(a,L) in enumerate(d['r']))+'</div>'
    jsf='['+','.join(f'function(a,b,c){{return {b[0]}}}' for b in d['b'])+']'
    z=k=='total'  # 이 홈은 화면 부품 3,000개까지라 묶어 적는다
    su=E(d['h'][1]);mail='mailto:news@dailypress.co.kr?subject='+html.escape(__import__('urllib.parse').parse.quote('계약 브리핑 문의: '+d['h'][1]))
    return f'''<!--bf10--><style>{BASE}{css}</style><section id="brief" class="gbf s-{sk}" aria-labelledby="bf-t"><div class="bf-h">{pre}<h2 id="bf-t">{su}</h2><p>{E(d["h"][2])}께 드리는 계약 브리핑</p><div class="bf-bt"><button type="button" class="bf-b m" data-bf="show">브리핑 화면으로 크게 보기</button><button type="button" class="bf-b" data-bf="print">인쇄하기</button></div></div><div class="bf-3">{"".join(f'<div class="bf-c"><span class="bf-n">{nm[i]}</span><h3>{E(d["s"][str(i+1)][0])}</h3><p>{E(d["s"][str(i+1)][1])}</p></div>' for i in range(3))}</div><div class="bf-4"><div class="bf-t4"><h3>우리 숫자로 본 달라지는 열두 가지</h3><p>보기로 든 숫자입니다. 우리 것으로 바꾸시면 아래 셈이 따라 바뀝니다. 셈은 목표를 정하는 데 쓰시고, 효과를 약속하는 뜻은 아닙니다.</p></div><div class="bf-in">{"".join(f'<label>{E(a)}<span><input type="number" inputmode="decimal" min="0" step="any" value="{b}">{E(c)}</span></label>' for a,b,c in d["v"])}</div><ol class="bf-r">{bx}</ol></div><div class="bf-5"><h3>우리 시스템을 들여야 하는 까닭 100가지</h3>{"" if z else "<p>결재에 필요한 것만 골라 쓰십시오.</p>"}{g}</div><div class="bf-e"><h3>{"점검부터 설치까지" if k=="guard" else "써 보기부터 계약까지"}</h3><ol class="bf-st">{"".join((f"<li>{a}. {b}</li>" if z else f"<li><b>{a}</b><span>{b}</span></li>") for a,b in (STG if k=="guard" else ST))}</ol><div class="bf-pr">{"".join(f'<div><b>{E(a)}{", "+E(c) if z else ""}</b><strong>{E(b)}</strong>{"" if z else "<span>"+E(c)+"</span>"}</div>' for a,b,c,u in d["p"])}</div><p class="bf-x">부가세는 따로입니다. 납품한 기록이 아직 없어 먼저 써 보시기를 권합니다. 판매: 국회일보사, 대표 조찬우.</p><div class="bf-bt"><a class="bf-b m" href="tel:02-783-3114">02-783-3114 상담</a><a class="bf-b" href="{mail}">메일로 견적 묻기</a></div></div></section><script src="/{"briefing" if k!="guard" else "brief"}{"/" if k!="guard" else "-"}brief.js?v={VER}"></script><script>BF({{f:{jsf}}})</script><!--/bf10-->''',d
def put(k,sk,anc):
    p=(W+'/gipguard-kr' if k=='guard' else load(k)['h'][0])+'/index.html'
    if k=='guard' and not os.path.exists(p):return print('보안관 저장소가 없어 건너뜀')
    s=rd(p);s=re.sub(r'<!--bf10-->.*?<!--/bf10-->','',s,flags=re.S);s=re.sub(r'<a class="bf-go".*?</a>','',s,flags=re.S);h,d=sec(k,sk)
    if k=='sitecheck':i=s.index('<div class="w">',s.index('class="look"'))
    else:assert s.count(anc)==1,(k,s.count(anc));i=s.index(anc)
    s=s[:i]+h+s[i:];m=re.search(r'<a id="hacknow".*?<!--hacknow-->|<!--/ggnow-->',s,re.S);j=m.end() if m else re.search(r'<main[^>]*>',s).end()
    s=s[:j]+'<a class="bf-go" href="#brief">1,000만 원 이상 계약을 생각하십니까? <u>계약 브리핑 보기</u></a>'+s[j:];open(p,'w',encoding='utf8').write(s);return len(re.findall('<[a-z]',s))
if __name__=='__main__':
    only=[x for x in sys.argv[1:] if x[0]!='-'];os.makedirs('briefing',exist_ok=True);open('briefing/brief.js','w',encoding='utf8').write(JS)
    if os.path.isdir(W+'/gipguard-kr'):open(W+'/gipguard-kr/brief-brief.js','w',encoding='utf8').write(JS)
    for k,sk,a in ON:
        if not only or k in only:print(k,sk,'화면 부품',put(k,sk,a))
    NM=dict(total='지팍스 오르빗',package='패키지관',world='150개국 패키지',app1000='혁신 앱',city='우리 동네 앱',doneclass='마침표 교육',newsroom='기관 편집국',sitecheck='누리집 정기 점검',pro='회사용 앱과 맞춤판',guard='GIP 보안관');li='';n=0
    for k,sk,a in ON:
        d=load(k);n+=1;u='https://gipguard.kr/' if k=='guard' else f'/{d["h"][0]}/';li+=f'<li><div><h2><a href="{u}#brief">{NM[k]}</a></h2><p>{E(d["h"][2])}</p></div><p class="q">{E(d["h"][1])}</p><p class="v">{E(d["p"][-1][1])}<small>{E(d["p"][-1][0])}</small></p><a class="b" href="{u}?brief=1">크게 보기</a></li>'
    T='계약 브리핑 열 가지 | 지팍스 오르빗';X='1,000만 원 이상 계약을 생각하시는 기관과 회사를 위한 브리핑 열 가지입니다. 달라지는 열두 가지와 근거 100가지, 계약 순서를 홈마다 모았습니다.'
    if os.path.exists('briefing/index.html'):assert '계약 브리핑 열 가지' in rd('briefing/index.html'),'briefing/ 에 다른 화면이 있다. 덮지 않는다'
    if '--index' in sys.argv or not os.path.exists('briefing/index.html'):open('briefing/index.html','w',encoding='utf8').write(f'''<!DOCTYPE html><html lang="ko"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>{T}</title><meta name="description" content="{X}"><link rel="canonical" href="https://www.gipax.kr/briefing/"><meta property="og:title" content="{T}"><meta property="og:description" content="{X}"><meta property="og:url" content="https://www.gipax.kr/briefing/"><meta property="og:type" content="website"><meta property="og:image" content="https://www.gipax.kr/total/og.png"><meta name="twitter:card" content="summary_large_image"><link rel="icon" href="/brand/orbit/mark-small.svg" type="image/svg+xml"><meta name="theme-color" content="#0c1c3a"><link rel="manifest" href="/manifest.webmanifest"><style>*{{box-sizing:border-box;min-width:0}}body{{margin:0;font:400 18px/1.6 "Noto Sans KR",system-ui,"Apple SD Gothic Neo","Malgun Gothic",sans-serif;color:#0c1c3a;background:#fff;word-break:keep-all;overflow-wrap:anywhere}}.w{{width:min(1200px,100% - 40px);margin-inline:auto}}h1,h2,p{{margin:0;line-height:1.35}}a{{color:inherit}}:focus-visible{{outline:3px solid #d3121f;outline-offset:2px}}header .w,footer .w{{display:flex;flex-wrap:wrap;gap:4px 20px;align-items:center;min-height:64px}}header a,footer a{{display:inline-flex;align-items:center;min-height:44px;font-weight:700;text-decoration:none}}header{{border-bottom:2px solid #0c1c3a}}header a:first-child{{margin-right:auto}}h1{{font-size:clamp(34px,5.4vw,62px);padding-top:52px;text-wrap:balance}}.in{{font-size:20px;max-width:38em;margin-top:16px;line-height:1.6}}ol{{list-style:none;margin:44px 0 0;padding:0;border-top:5px solid #d3121f}}li{{display:grid;grid-template-columns:minmax(0,1.1fr) minmax(0,1.4fr) 170px 130px;gap:6px 26px;align-items:center;padding:20px 0;border-bottom:1px solid #b7c3d9}}h2{{font-size:24px}}h2 a{{display:inline-flex;min-height:44px;align-items:center}}li p{{font-size:17px;line-height:1.5}}.q{{font-weight:700;font-size:19px!important}}.v{{font-weight:800;font-size:21px!important;text-align:right}}.v small{{display:block;font-weight:400;font-size:15px}}.b{{display:inline-flex;align-items:center;justify-content:center;min-height:48px;background:#d3121f;color:#fff;font-weight:700;text-decoration:none;border-radius:3px}}footer{{margin-top:64px;border-top:2px solid #0c1c3a;padding:18px 0 100px;font-size:16px}}@media(max-width:900px){{li{{grid-template-columns:minmax(0,1fr)}}.v{{text-align:left}}}}</style></head><body><header><div class="w"><a href="/total/">지팍스 오르빗</a><a href="/package/">패키지관</a><a href="tel:02-783-3114">02-783-3114</a></div></header><main><div class="w"><h1>무엇이 걱정이신지에 따라 펼칠 브리핑이 다릅니다</h1><p class="in">하나를 고르시면 지금의 하루, 그대로 둘 때, 바꾼 뒤, 달라지는 열두 가지, 근거 100가지, 계약 순서가 차례로 나옵니다. 값은 공급가이고 가장 큰 구성의 보기입니다.</p><ol>{li}</ol></div></main><footer><div class="w"><span>판매와 운영: 국회일보사, 대표 조찬우, 사업자등록번호 868-15-02223, 서울 강남구 강남대로92길 31, 6층 6107호, 02-783-3114</span><a href="/trust/">믿을 수 있나요</a><a href="/pay/#refund">환불 안내</a></div></footer></body></html>''')
    s=rd('sitemap.xml');q='https://www.gipax.kr/briefing/'
    if f'<loc>{q}</loc>' not in s:open('sitemap.xml','w',encoding='utf8').write(s.replace('</urlset>',f'<url><loc>{q}</loc></url>\n</urlset>'))
