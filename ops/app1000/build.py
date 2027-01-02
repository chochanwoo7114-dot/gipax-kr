#!/usr/bin/env python3
"""혁신 앱 1,000 /app1000/ (2027-01-02 대표 지시). 열 분야에 꼭 100개씩. 내용은 d/a.txt ~ j.txt 한 줄이 앱 하나(이름|불편|방식|내용), 셈은 core.js, 화면은 a.js, 모양은 s.css.
순서: node ops/app1000/test.js → python3 ops/app1000/build.py → ops/global/appall.py → ops/appprice/build.py → ops/total/build.py → ops/onto/build.py → python3 ops/app1000/web.py(1,000개를 모두 눌러 본다). 한국 정부나 자치단체와 제휴했다고 쓰지 않는다. 비밀 문서와 개인정보를 보내는 데 쓰라고 하지 않는다."""
import os,json,html,hashlib,sys,re
O=os.path.dirname(os.path.abspath(__file__));R=os.path.dirname(os.path.dirname(O));os.chdir(R);E=html.escape;rd=lambda p:open(p,encoding='utf8').read();U='https://www.gipax.kr/app1000/'
J=lambda o:json.dumps(o,ensure_ascii=False,separators=(',',':')).replace('<','\\u003c')
def wr(p,t):
    os.makedirs(os.path.dirname(p),exist_ok=True)
    if not os.path.exists(p) or rd(p)!=t:open(p,'w',encoding='utf8').write(t)
# 글자, 이름, 짧은 이름, 색, 한 줄, 찾은 것, 출처 이름, 출처, 바꾼 것
G=[('a','생활 불편 해소','생활 불편','#a12a5e','택배, 주차, 층간소음, 병원 예약처럼 날마다 겪는 불편','국민신문고를 찾은 사람이 2026년에 1억 명을 넘었습니다. 한 해 전보다 절반쯤 늘었습니다.','뉴시스 2026.12.30','https://www.newsis.com/view/NISX20261230_0003928706','화내기 전에 기록과 보낼 글이 먼저 나옵니다'),
('b','시간과 경비 절약','시간과 경비','#8a5200','회의, 메일, 전기, 배송에서 새는 시간과 돈','서울시는 되풀이되는 일 열세 가지를 자동으로 바꿔 달마다 2,000시간 넘게 덜어 냈습니다.','서울시 2025.11.13','https://news.seoul.go.kr/gov/archives/573211','얼마가 새는지 먼저 돈과 시간으로 보여 줍니다'),
('c','행정 간소화','행정 간소화','#3f6b10','서류, 결재, 위원회, 자료 요구 줄이기','정부가 1,658개 행정 서비스에서 내는 서류를 줄였습니다. 지방정부가 맡은 것이 절반을 넘습니다.','행정안전부 2026.10.19','https://www.korea.kr/news/policyNewsView.do?newsId=148973756','없앨 서류와 낮출 결재를 찾아 숫자로 보여 줍니다'),
('d','공무원 행정 일원화','행정 일원화','#0a6a5e','부서와 기관이 같은 일을 두 번 하지 않게','공무원 7만 3,795명에게 물으니 형식적인 문서에 하루 평균 76분을 쓴다고 답했습니다.','뉴시스 2025.4.24','https://www.newsis.com/view/NISX20250424_0003152221','겹친 지시, 다른 숫자, 안 낸 기관을 바로 찾습니다'),
('e','도청부터 동까지 명령판','명령 시스템','#115a9c','도청, 시청, 구청, 동 주민센터로 내려가고 돌아오는 지시','같은 조사에서 절반 가까이가 바깥의 요구 때문에 제 일을 하기 어렵다고 답했습니다.','뉴시스 2025.4.24','https://www.newsis.com/view/NISX20250424_0003152221','누가 받았고 누가 답하지 않았는지 한 표에 모입니다'),
('f','위기 대응','위기 대응','#c1270f','불, 물, 지진, 인파, 정전, 감염병의 첫 행동','감사원은 대형 재난 세 건을 살펴 미리 준비하지 않은 것과 첫 대응이 늦은 것이 피해를 키웠다고 보았습니다.','뉴스1 2025.10.23','https://www.news1.kr/amp/politics/president/5951469','상황을 누르면 지금 할 일이 나오고 시각이 남습니다'),
('g','복지 혜택 찾아 주기','복지 혜택','#2b4fb3','사정을 누르면 물어볼 혜택과 창구가 나오는 앱','아동수당, 부모급여, 첫만남이용권을 신청 없이 주는 법이 국회를 지났습니다. 공포하고 석 달이 지나면 시작합니다.','정책브리핑 2026.10.2','https://www.korea.kr/news/policyNewsView.do?newsId=148972937','그래도 신청해야 하는 것을 빠뜨리지 않게 모읍니다'),
('h','공기업 혁신','공기업','#4a5560','점검, 안전, 계약, 민원, 공시','공공기관 105곳이 AI로 일을 바꾼 사례 316건을 냈습니다.','재정경제부 2026.10.28','https://eiec.kdi.re.kr/policy/materialView.do?num=288691&topic=C','큰 시스템을 사기 전에 현장의 작은 일부터 줄입니다'),
('i','협회와 조합 혁신','협회와 조합','#7a4a2b','회원, 회비, 총회, 공동 구매, 건의','중소기업중앙회가 조합 실무자에게 AI로 일 줄이는 법을 가르치기 시작했습니다.','연합뉴스 2026.11.3','https://www.koreancenter.or.kr/news/articleView.html?idxno=1433895','세 사람이 하는 사무국도 명부와 회비를 바로 맞춥니다'),
('j','대학 혁신','대학','#1f3f66','학사, 연구비, 학생 안전, 공시','전주비전대는 업무 자료 만드는 시간을 2시간에서 10분으로 줄인 제안에 상을 주었습니다.','더팩트 2026.11.30','https://news.tf.co.kr/read/ogmeta/2407113.htm','학생이 부서를 돌지 않게 한 창구로 모읍니다')]
KD=dict(F='기한 장부',C='바로 셈하기',K='점검표',T='보낼 글',R='순서 정하기',S='날짜표',D='상황별 순서',O='명령판',E='혜택 찾기',M='표 맞추기',G='나누기',L='기록과 알림')
HOW=dict(F='칸을 적고 누르면 기한이 잡힙니다. 지난 것이 맨 위로 올라오고, 여러 사람이 적은 장부는 파일로 합칩니다.',C='숫자를 바꾸면 바로 다시 셈하고, 어떻게 하면 좋을지 한 줄로 알려 줍니다.',K='됐으면 누르세요. 남은 것과 맡은 사람만 모아 보낼 수 있습니다.',T='칸을 채우면 글이 완성됩니다. 복사해서 메일이나 문자로 보내세요.',R='기준마다 점수를 매기면 먼저 할 순서가 나옵니다.',S='날짜 하나를 고르면 앞뒤로 할 일의 날이 모두 잡힙니다. 달력에 넣을 수 있습니다.',D='지금 상황을 누르면 할 일이 차례로 나옵니다. 한 일을 누르면 시각이 남아 나중에 그대로 보고합니다.',O='명령을 만들면 주소가 나옵니다. 받은 부서가 주소를 열어 답을 고르고, 그 글을 붙여 넣으면 한 표에 모입니다.',E='맞는 사정을 누르면 물어볼 혜택과 창구가 나옵니다. 금액과 조건은 해마다 바뀌므로 창구에서 확인하세요.',M='엑셀에서 복사해 붙여 넣으면 바로 찾아 줍니다. 띄어쓰기와 (주) 같은 차이는 같은 이름으로 봅니다.',G='사람과 일을 적으면 고르게 나눕니다. 빠지는 사람을 누르면 다시 나눕니다.',L='숫자를 넣으면 기준을 벗어났는지 바로 알려 줍니다. 기준은 우리 것으로 바꾸세요.')
sp=lambda s,c:[x.strip() for x in s.split(c)]
A=[]
for g in G:
    L=[l for l in rd(f'{O}/d/{g[0]}.txt').split('\n') if l];assert len(L)==100,(g[0],len(L))
    for i,l in enumerate(L,1):
        n,w,k,p=l.split('|');A.append(dict(id=f'{g[0]}{i}',g=g[0],n=n,w=w,k=k,p=p))
def still(x):
    """자바스크립트가 꺼져 있어도 읽히는 글"""
    k,a=x['k'],sp(x['p'],';')
    ol=lambda t,z:f'<h2>{t}</h2><ul>'+''.join(f'<li>{E(y)}</li>' for y in z)+'</ul>'
    if k=='D':return ''.join(f'<h2>{E(y.split(">")[0])}</h2><ol>'+''.join(f'<li>{E(z)}</li>' for z in sp(y.split('>')[1],'/'))+'</ol>' for y in a)
    if k=='K':return ol('살필 것',sp(a[0],'/'))
    if k=='E':return ''.join(f'<h2>{E(y.split("=")[0])}</h2><ul>'+''.join(f'<li>{E(z.replace("@",", 물을 곳 "))}</li>' for z in y.split('=')[1].split('+'))+'</ul>' for y in a)
    if k=='S':return ol(a[0]+'에 맞춰 할 일',[(f'{-int(y.split()[0])}일 전' if int(y.split()[0])<0 else '그날' if y.startswith('0 ') else f'{y.split()[0]}일 뒤')+': '+y.split(' ',1)[1] for y in a[1:]])
    if k=='T':return f'<h2>보낼 글</h2><p>{E(re.sub(r"{(\d+)}",lambda m:"["+sp(a[0],",")[int(m[1])-1].split("=")[0]+"]","; ".join(a[1:])))}</p>'
    if k=='C':return ol('넣을 숫자',[y.split('=')[0] for y in sp(a[0],',')])+ol('나오는 답',[y.split(':')[0] for y in a[1:] if y[0]!='?'])
    if k=='F':return ol('적는 칸',sp(a[0],','))+ol('진행 단계',sp(a[1],'>'))
    if k=='O':return ol('보낼 명령',[a[0]])+ol('답에 들어갈 것',sp(a[2],'/'))
    if k=='R':return ol('견주는 기준',[y.split('*')[0] for y in sp(a[0],',')])
    if k=='G':return ol('나눌 것',sp(a[1],','))
    if k=='L':return ol('적는 것',[a[0].replace('[',' (').replace(']',')')])+f'<p>{E(a[2])}.</p>'
    return ol('넣을 칸',sp(a[1],','))
js=rd(O+'/core.js')+rd(O+'/a.js');wr('app1000/a.js',js);wr('app1000/s.css',rd(O+'/s.css'));V=hashlib.md5((js+rd(O+'/s.css')).encode()).hexdigest()[:6]
MK='<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 64 64"><path fill="#16211d" d="M6 6h46v52H6z"/><path fill="#fff" d="M14 14h30v36H14z"/><path fill="#a12a5e" d="M52 8h8v9h-8z"/><path fill="#3f6b10" d="M52 20h8v9h-8z"/><path fill="#115a9c" d="M52 32h8v9h-8z"/><path fill="#c1270f" d="M52 44h8v9h-8z"/><path fill="none" stroke="#16211d" stroke-width="5" d="m20 32 7 7 12-14"/></svg>';wr('app1000/mark.svg',MK)
FT='<footer><div class="w"><p>판매·운영 국회일보사, 대표 조찬우, 사업자등록번호 868-15-02223. 서울 강남구 강남대로92길 31, 6층 6107호. <a href="tel:027833114">02-783-3114</a> <a href="mailto:news@dailypress.co.kr">news@dailypress.co.kr</a></p><p>민간 회사가 만든 도구이며 정부나 자치단체가 운영하지 않습니다.</p><p><a href="/app1000/">혁신 앱 1,000</a><a href="/total/">지팍스 오르빗</a><a href="/trust/">믿을 수 있나요</a><a href="/pay/#refund">환불 안내</a><a href="/#privacy">개인정보처리방침</a><a href="/#terms">이용약관</a></p></div></footer>'
SC='<script src="https://baroapp.kr/shared/gip-stat.js?v=1" defer></script><script src="https://baroapp.kr/shared/gip-bug.js?v=6" data-gip-bug="lite" data-gip-set="nopop" defer></script></body></html>'
def head(t,d,u,ld):return f'<!DOCTYPE html><html lang="ko"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>{E(t)}</title><meta name="description" content="{E(d)}"><link rel="canonical" href="{u}"><meta property="og:type" content="website"><meta property="og:title" content="{E(t)}"><meta property="og:description" content="{E(d)}"><meta property="og:url" content="{u}"><meta property="og:image" content="{U}og.png"><meta name="twitter:card" content="summary_large_image"><meta name="theme-color" content="#16211d"><link rel="icon" href="/app1000/mark.svg" type="image/svg+xml"><link rel="stylesheet" href="/app1000/s.css?v={V}"><script type="application/ld+json">{J(ld)}</script>'
HD='<header><div class="w"><a class="lg" href="/app1000/"><img src="/app1000/mark.svg" alt="" width="38" height="38">혁신 앱 1,000</a><nav aria-label="주요 메뉴"><a href="/app1000/#find">앱 찾기</a><a href="/app1000/#order">명령판</a><a href="/app1000/#why">조사한 것</a><a href="/app1000/#org">기관용</a></nav></div></header>'
app=lambda x:f'<li><a href="/app1000/{x["id"]}/"><b>{E(x["n"])}</b><span>{E(x["w"])}</span></a></li>'
for i,x in enumerate(A):
    g=G['abcdefghij'.index(x['g'])];u=U+x['id']+'/';t=f'{x["n"]} | {KD[x["k"]]} | 혁신 앱 1,000';d=f'{x["w"]}. {HOW[x["k"]].split(". ")[0].rstrip(".")}. 가입 없이 바로 씁니다.'
    S=[y for y in A if y['g']==x['g'] and y is not x];j=(i%100);near=[S[(j+q)%99] for q in range(3)];same=[y for y in S if y['k']==x['k'] and y not in near];near+=[same[(j*7+q)%len(same)] for q in range(min(3,len(same)))]
    near=list({y['id']:y for y in near}.values())
    ld={'@context':'https://schema.org','@type':'WebApplication','name':x['n'],'url':u,'description':d,'applicationCategory':'BusinessApplication','operatingSystem':'Web','inLanguage':'ko','isPartOf':{'@type':'WebSite','name':'혁신 앱 1,000','url':U},'offers':{'@type':'Offer','price':'0','priceCurrency':'KRW'}}
    sos='<div class="sos"><div class="w"><b>지금 위험하면 먼저 전화하세요.</b><a href="tel:119">119</a><a href="tel:112">112</a></div></div>' if x['g']=='f' else ''
    warn='<p class="ex">일반적인 순서입니다. 현장에서는 119, 112 상담원과 기관의 매뉴얼, 지휘하는 사람의 말을 먼저 따르세요.</p>' if x['g']=='f' else '<p class="ex">이름과 창구는 2027년 1월 2일에 정리했습니다. 받을 수 있는지와 금액은 129나 주민센터에서 확인하세요.</p>' if x['g']=='g' else ''
    wr(f'app1000/{x["id"]}/index.html',head(t,d,u,ld)+f'</head><body style="--k:{g[3]}"{" data-safe" if x["g"]=="f" else ""}>{HD}{sos}<main><div class="w n"><div class="hd"><small>{g[2]}, {KD[x["k"]]}</small><h1>{E(x["n"])}</h1><p>{E(x["w"])}.</p></div><p class="ex" style="margin-top:20px">{HOW[x["k"]]}</p>{warn}<div id="t">{still(x)}</div><script>window.AP={J({z:x[z] for z in("id","n","k","p")})}</script><script src="/app1000/a.js?v={V}"></script><p class="ex" style="margin-top:26px">적은 내용은 이 기기에만 남고 저희에게 오지 않습니다.</p></div><section class="sec"><div class="w n"><h2>함께 쓰면 좋은 앱</h2><ul class="mo">{"".join(app(y) for y in near)}</ul><p><a href="/app1000/{x["g"]}/">{g[1]} 앱 100개 모두 보기</a></p></div></section></main>{FT}{SC}')
for g in G:
    L=[x for x in A if x['g']==g[0]];u=U+g[0]+'/';t=f'{g[1]} 앱 100개 | 혁신 앱 1,000';d=f'{g[4]}. {L[0]["n"]}, {L[1]["n"]}, {L[2]["n"]} 등 100개를 가입 없이 바로 씁니다.'
    ld={'@context':'https://schema.org','@type':'CollectionPage','name':g[1]+' 앱 100개','url':u,'description':d,'mainEntity':{'@type':'ItemList','numberOfItems':100,'itemListElement':[{'@type':'ListItem','position':i+1,'name':x['n'],'url':U+x['id']+'/'} for i,x in enumerate(L)]}}
    ks=[k for k in KD if any(x['k']==k for x in L)];ks.sort(key=lambda k:-sum(x['k']==k for x in L))
    wr(f'app1000/{g[0]}/index.html',head(t,d,u,ld)+f'</head><body style="--k:{g[3]}">{HD}<main><div class="w"><div class="hd"><h1>{g[1]} 앱 100개</h1><p>{g[4]}</p></div><p style="max-width:44em;margin-top:22px">{g[5]} <a href="{g[7]}" rel="noopener">{g[6]}</a>. 그래서 이 앱들은 {g[8].replace("습니다","도록 만들었습니다") if 0 else g[8]}.</p></div>'+''.join(f'<section class="sec"><div class="w"><h2>{KD[k]}</h2><p>{HOW[k]}</p><ul class="mo">{"".join(app(x) for x in L if x["k"]==k)}</ul></div></section>' for k in ks)+f'</main>{FT}{SC}')
exec(rd(O+'/home.py'))
for f in('sitemap.xml','sitemap-first.xml'):
    s=rd(f);add=[U]+[U+g[0]+'/' for g in G]+([U+x['id']+'/' for x in A] if f=='sitemap.xml' else []);rest=rd('sitemap-rest.xml') if f=='sitemap.xml' else ''
    new=''.join(f'<url><loc>{q}</loc></url>\n' for q in add if f'<loc>{q}</loc>' not in s and f'<loc>{q}</loc>' not in rest)
    if new:wr('./'+f,s.replace('</urlset>',new+'</urlset>'))
json.dump([[x['id'],x['n'],x['w'],x['g'],x['k']] for x in A],open(O+'/apps.json','w',encoding='utf8'),ensure_ascii=False,separators=(',',':'))
print('혁신 앱',len(A),{k:sum(x['k']==k for x in A) for k in KD})
