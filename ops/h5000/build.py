#!/usr/bin/env python3
"""GIP-슈퍼 앱 만들기: 열린 홈을 다시 세고 관 50장, 홈앤드홈 연동표, 검색 자료, 엑셀용 표를 새로 씀.
새 홈을 열 때: open.json 에 {"H12-001":"/주소/"} 를 더하고 이 파일을 실행. --live 는 바깥 주소도 열어 봄."""
import json,os,html,sys,re,csv,urllib.request,datetime
E=lambda s:html.escape(str(s));B=os.path.dirname(os.path.abspath(__file__));G=os.path.normpath(B+'/../..')+'/';O=G+'homes/'
rows=json.load(open(B+'/rows.json'));halls=json.load(open(B+'/halls.json'))
today=datetime.datetime.now(datetime.timezone(datetime.timedelta(hours=9))).strftime('%Y-%m-%d')
def exists(u):
    p=u.split('#')[0].split('?')[0].strip('/');return any(os.path.exists(G+x) for x in(p+'/index.html',p+'.html')) or p==''
ch=0;op=json.load(open(B+'/open.json')) if os.path.exists(B+'/open.json') else {}
for r in rows:
    if r['id'] in op and not r.get('u') and exists(op[r['id']]): r['u']=op[r['id']];r['d']=today;ch=1
bad=[]
for r in rows:
    u=r.get('u')
    if not u: continue
    if u.startswith('/'):
        if not exists(u): bad.append((r['id'],r['n'],u))
    elif '--live' in sys.argv:
        try: urllib.request.urlopen(urllib.request.Request(u,headers={'User-Agent':'Mozilla/5.0 GIP-check'}),timeout=25).close()
        except Exception as x: print('주의 바깥 주소 응답 없음',r['n'],u,str(x)[:60])
badid={b[0] for b in bad}
if ch: json.dump(rows,open(B+'/rows.json','w'),ensure_ascii=False,separators=(',',':'))
for b in bad: print('파일 없음, 준비 중으로 돌림',b)
ok=lambda r:bool(r.get('u')) and r['id'] not in badid
P=lambda r:r['id'][-3:].lstrip('0')
# 대표 홈 200곳: 명단은 gipax.kr/200 과 같은 것을 쓴다. 마크도 200/marks.webp 한 장 (2026-12-28 대표 지시: 136곳에서 200곳으로)
_t=open(G+'200/index.html',encoding='utf-8').read();H2=json.JSONDecoder().raw_decode(_t[_t.index('H=[[')+2:])[0];assert len(H2)==200
SEC=['돈과 지원금','장사와 창업','배움과 AI','사무 일','손님과 홍보','해외와 외국인','직원','지킬 것','서식과 단체','기관과 학교','가족과 생활','집과 자동차']
rep=[(h[3],h[2],'',h[0],h[1]) for h in H2]
# 24개국 국기와 번역: 국기 순서는 /global/flags.webp, 언어 표시는 gip-tr.js, 제목 번역은 tr/ui.txt, 영어 설명은 tr/en200.txt
CC=[('kr','대한민국','ko'),('jp','日本','ja'),('vn','Việt Nam','vi'),('id','Indonesia','id'),('in','भारत','hi'),('th','ประเทศไทย','th'),('sg','Singapore','en'),('tw','台灣','zh-TW'),('hk','香港','zh-TW'),('au','Australia','en'),('gb','United Kingdom','en'),('de','Deutschland','de'),('fr','France','fr'),('it','Italia','it'),('es','España','es'),('ch','Schweiz','de'),('ca','Canada','en'),('br','Brasil','pt'),('mx','México','es'),('ae','الإمارات','ar'),('sa','السعودية','ar'),('za','South Africa','en'),('us','United States','en'),('cn','中国','zh-CN')]
FB='<div class="fb notranslate" translate="no"><nav class="w" aria-label="24개국 말로 보기">'+''.join(f'<a href="/global/{"" if c=="kr" else c+"/"}" data-c="{c}" data-l="{l}" lang="{l}" title="{n}" aria-label="{n}"><i style="--i:{i}"></i></a>' for i,(c,n,l) in enumerate(CC))+'</nav><p class="w" id="tn">나라를 누르면 그 나라 말로 바뀝니다.</p></div>'
N=sum(map(ok,rows));F=lambda n:f'{n:,}';cnt={h['no']:sum(ok(r) for r in rows if r['h']==h['no']) for h in halls};name={h['no']:h['n'] for h in halls}
CSS=open(B+'/style.css').read();os.makedirs(O,exist_ok=True)
if not os.path.exists(O+'style.css') or open(O+'style.css').read()!=CSS: open(O+'style.css','w').write(CSS)
def page(path,t,d,body,js=True):
    h=f'''<!DOCTYPE html><html lang="ko"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>{E(t)}</title><meta name="description" content="{E(d)}"><link rel="canonical" href="https://www.gipax.kr/homes/{path}"><meta property="og:title" content="{E(t)}"><meta property="og:description" content="{E(d)}"><meta property="og:image" content="https://www.gipax.kr/homes/og.png?v=4"><meta property="og:url" content="https://www.gipax.kr/homes/{path}"><meta name="theme-color" content="#142330"><link rel="icon" type="image/svg+xml" href="/homes/mark.svg"><link rel="icon" type="image/png" href="/homes/icon-192.png?v=2"><link rel="apple-touch-icon" href="/homes/icon-192.png?v=2"><link rel="manifest" href="/homes/app.webmanifest"><link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Noto+Sans+KR:wght@400;700;900&display=swap"><link rel="stylesheet" href="/homes/style.css?v={len(CSS)}"></head><body><a class="skip" href="#main">본문 바로가기</a>{FB}<header class="top"><div class="w"><a class="br" href="/homes/"><img src="/homes/mark.svg" alt="" width="44" height="43"><span class="notranslate" translate="no" data-t="br">GIP-슈퍼 앱</span></a><nav aria-label="주요 메뉴"><a href="/homes/#halls">50개 관</a><a href="/homes/link/app/">앱앤드앱</a><a href="/homes/link/">연동표</a><a href="/homes/#rep">대표 홈</a></nav></div></header><main id="main">{body}</main><footer><div class="w"><p>「준비 중」으로 적힌 홈은 아직 열지 않았습니다. 정부나 공공기관이 운영하는 곳이 아닙니다.</p><p>판매·운영 지팍스(GIPAX), 대표 조광진 · 대표전화 <a href="tel:027833114">02-783-3114</a></p><p><a href="https://www.thedailymoney.com/">더 자세한 기사는 데일리머니에서 확인</a> <a href="https://www.gipax.kr/">더 자세한 내용은 지팍스 오르빗으로 이동</a></p><p><a href="https://www.gipax.kr/#privacy">개인정보처리방침</a> <a href="https://www.gipax.kr/#terms">이용약관</a></p></div></footer>{'<script src="https://baroapp.kr/shared/gip-tr.js?v=1" defer></script><script src="/homes/lang.js?v=3" defer></script><script src="/homes/app.js?v=2" defer></script><script src="/homes/keep.js?v=2" defer></script>' if js else ''}<script src="https://baroapp.kr/shared/gip-bug.js?v=6" data-gip-bug="lite" data-gip-set="nopop" defer></script>{'' if path else '<script src="/lib/askai.js?v=1" defer></script><script src="https://baroapp.kr/shared/gip-desk200.js?v=1" defer></script>'}</body></html>'''
    f=O+path+('' if path.endswith('.html') else 'index.html');os.makedirs(os.path.dirname(f),exist_ok=True)
    if not os.path.exists(f) or open(f).read()!=h: open(f,'w').write(h)
def win(h):
    a=b=''
    for i,r in enumerate(rows[(h-1)*100:h*100]):
        s=f'M{i%10*6+1} {i//10*7+1}h4v5h-4z'
        if ok(r): a+=s
        else: b+=s
    return f'<svg viewBox="0 0 60 71" aria-hidden="true"><path class="off" d="{b}"/><path class="on" d="{a}"/></svg>'
def lk(r,c=''):
    return f'<a href="{E(r["u"])}">{E(r["n"])}</a>' if ok(r) else f'<span class="no">{E(r["n"])}</span>'
def ext(a): return f'<a href="{E(a[1])}">{E(a[0])}</a>'
fl={}
for h in halls: fl.setdefault((h['f'],h['fn']),[]).append(h)
search='<form id="f" role="search"><label for="q" data-t="2">무엇이 필요하세요?</label><div class="go"><input id="q" type="search" placeholder="예: 상속, 곰팡이, 근로계약서" autocomplete="off"><button data-t="4">찾기</button></div></form><div id="r" aria-live="polite"></div>'
NW={r['h'] for r in rows if r.get('d') and ok(r) and (datetime.date.fromisoformat(today)-datetime.date.fromisoformat(r['d'])).days<30}
SIT=[('이사했어요','49-013 42-041 12-031 12-041 12-019 12-090'),('이웃이 시끄러워요','12-033 12-034 12-035 12-036 12-032'),('집이 고장 났어요','12-092 12-091 12-094 12-095 12-097 12-098'),('물이 새요','12-006 49-002 49-003 49-006 49-009'),('요금이 많이 나왔어요','12-008 12-001 12-002 12-007 12-050'),('혼자 살아요','11-095 41-066 49-069 46-069 41-099'),('월급이 밀렸어요','44-025 46-083 44-021 27-008 27-011'),('빚이 걱정이에요','06-039 41-024 26-051 28-070'),('부모님을 돌봐요','06-073 06-078 41-084 41-088 41-050'),('상속이 생겼어요','41-012 41-021 41-023 41-024 41-027'),('사기를 당했어요','26-053 26-054 26-052 50-029'),('배달 일을 해요','46-001 46-002 46-004 46-008')]
BI={r['id'][1:]:r for r in rows};sit=''.join(f'<details name="sit"><summary>{t}</summary><p class="mi">'+''.join(lk(BI[i]) for i in v.split() if ok(BI[i]))+'</p></details>' for t,v in SIT)
DY=[r for r in rows if ok(r) and r['h'] in(11,12,47,48)];k0=datetime.date.fromisoformat(today).toordinal();day=''.join(f'<li>{lk(DY[(k0*37+i*131)%len(DY)])}<span>{E(DY[(k0*37+i*131)%len(DY)]["t"])}</span></li>' for i in range(3))
tower=''.join(f'<section class="fl" aria-label="{f}층 {E(n)}"><h3><b>{f}층</b>{E(n)}</h3><div class="hs">'+''.join(f'<a{" class=nx" if h["no"] in NW else ""} href="/homes/{h["no"]}/">{win(h["no"])}<b>{E(h["n"])}</b><span>{str(cnt[h["no"]])+"곳 열림" if cnt[h["no"]] else "준비 중"}</span></a>' for h in hs)+'</div></section>' for (f,n),hs in sorted(fl.items(),reverse=True))
new=[r for r in rows if r.get('d') and ok(r)];new.sort(key=lambda r:r['d'],reverse=True);nh=[]
for r in new:
    if r['h'] not in nh: nh.append(r['h'])
# 슈퍼 앱 새 상품 안내와 자치단체 패키지 (2026-12-28 대표 지시). 패키지 값은 city/kit 의 값에 부가세를 더한 것. 그쪽 값이 바뀌면 여기도 고친다
NEWP=[('/city/n/','우리 동네 새 앱 12가지','도장 찍기 여행, 읽어 주는 QR, 안부 한 번처럼 동네에서 바로 쓰는 앱입니다. 무료입니다.'),('/adfilm/','광고 영상 100','상품 사진 한 장과 몇 마디로 10초 광고 영상을 만듭니다. 1편은 무료로 받습니다.')]
NT={'/in/baby/':'먹은 때와 잔 때를 적어 두면 다음 때를 알기 쉽습니다.','/in/preg/':'임신 주수를 넣으면 이번 주에 할 일이 나옵니다.','/in/army/':'입대한 날로 남은 날과 휴가를 셉니다.','/in/car/':'주유한 기록으로 연비와 한 달 기름값을 봅니다.','/in/phrase/':'여행지에서 보여 줄 말을 큰 글씨 카드로 만듭니다.','/in/coupon/':'사라지기 전에 쓸 적립금과 쿠폰을 모아 둡니다.'}
newb='<ul class="np">'+''.join(f'<li><a href="{u}">{E(n)}</a><p>{E(t)}</p></li>' for u,n,t in NEWP+[(r['u'],r['n'],NT.get(r['u'],r['t'])) for r in [next(q for q in new if q['h']==x) for x in nh[:4]]])+'</ul>'
PK=[('민원 업무 키트','되풀이되는 민원 답변에 시간을 많이 쓰는 곳에 맞습니다.','민원실, 총무, 기획, 의회, 계약 앱 50개와 서식 20종','1년 2,090,000원','/city/kit/#apps','#F2542D'),('돌봄과 안전 키트','어르신 돌봄과 현장 안전을 함께 챙기는 부서에 맞습니다.','복지, 안전과 건설, 교통과 환경 앱 30개, 돌봄 안내 화면, 안전 점검 서식','1년 2,090,000원','/city/kit/#apps','#14b596'),('지역 살림 키트','축제, 농사, 동네 가게를 살리려는 부서에 맞습니다.','홍보와 관광, 농정과 경제 앱 20개, 가게와 창업에 쓰는 앱 51개','1년 2,090,000원','/city/kit/#apps','#e0a100'),('모두 담은 앱 키트','부서마다 따로 사지 않고 한 번에 열고 싶은 곳에 맞습니다.','부서 앱 100개, 바로앱 213개, 나라별 앱 456개. 서식은 따로입니다.','1년 5,390,000원','/city/kit/#apps','#2f6fb5'),('우리 지역 전용 홈페이지 키트','우리 지역 이름으로 된 주민 앱 홈페이지가 필요한 곳에 맞습니다.','자치단체 이름 첫 화면, 맞춤 앱 10개, 주민 앱 100개, 부서 앱 100개, 12개월 동안 고침','11,000,000원부터','/city/kit/#kits','#142330')]
_k=open(G+'city/kit/index.html',encoding='utf-8').read();assert all(x in _k for x in('1,900,000원','4,900,000원','11,000,000원')),'city/kit 값이 바뀜: PK 를 고칠 것'
pkb='<ul class="pk">'+''.join(f'<li style="--c:{c}"><a href="{u}"><b>{n}</b><span>{w}</span><small>{d}</small><strong>{v}</strong></a></li>' for n,w,d,v,u,c in PK)+'</ul>'
CUS=json.load(open(G+'ops/custom/d.json',encoding='utf-8'))
cusb='<section class="cu" id="custom"><div class="w"><h2>각 기관에 맞게 맞춤 앱을 개발해 드립니다</h2><p>자치단체, 공공기관, 단체, 협회, 학교에서 가장 불편하고 번거롭던 행정 일을 지팍스(GIPAX)가 자동화해 드립니다.</p><p><a class="b" href="/custom/">자세히 보고 제안서 받기</a></p><div class="cg"><div><h3>누릴 수 있는 장점 10가지</h3><ol>'+''.join(f'<li>{E(a)}</li>' for a,_ in CUS['good'])+'</ol></div>'+''.join(f'<div><h3>{k} 사례 10가지</h3><ul>'+''.join(f'<li><a href="{c[4]}">{E(c[1])}</a></li>' for c in CUS['case'] if c[0]==k)+'</ul></div>' for k in('행정 효율화','사무 혁신'))+'</div></div></section>'
MK=lambda i:f'<i class="m" style="--x:{(i-1)%15};--y:{(i-1)//15}"></i>'
reps=''.join(f'<div class="rg" data-g="{g}"><h3 data-t="c{g}">{t}</h3><ul class="rp">'+''.join(f'<li data-i="{i}"><a href="{E(h[3].replace("https://www.gipax.kr/","/"))}">{MK(i)}<span class="notranslate" translate="no">{E(h[0])}</span><b class="notranslate" translate="no" lang="en">{E(h[1])}</b><em>{E(h[2])}</em></a></li>' for i,h in enumerate(H2,1) if h[4]==g)+'</ul></div>' for g,t in enumerate(SEC))
gbtn='<div class="gb" role="group" aria-label="갈래 고르기"><button type="button" data-g="-1" aria-pressed="true" data-t="7">모두 200</button>'+''.join(f'<button type="button" data-g="{g}" aria-pressed="false"><span data-t="c{g}">{t}</span> {sum(h[4]==g for h in H2)}</button>' for g,t in enumerate(SEC))+'</div>'
APPN=F(sum(len(g[2]) for g in json.load(open(G+'global/all-apps.json',encoding='utf-8'))['g']))  # 열린 앱 수
exec(open(B+'/appand.py',encoding='utf-8').read())  # 앱앤드앱 연동표
ex=[r for r in rows if ok(r) and ok(rows[r['x']]) and ok(rows[r['o']])];ex=[next(r for r in ex if r['h']==k) for k in(41,46,50)]
page('',f'GIP-슈퍼 앱 | 한국 앱 5,000개를 한 집에',f'한국 앱 5,000개를 한 집에 다 모읍니다. 지금 앱 {APPN}개가 열려 있고 이름으로 바로 찾습니다.',
f'''<section class="hero"><div class="w"><div><div class="un"><b>대한민국, 유엔 전자정부 평가 194개국 가운데 1위</b><p>2026년 평가에서 194개국 가운데 1위에 올랐습니다. <a href="https://www.un.org/sustainabledevelopment/blog/2026/11/e-government-survey-2026-press-release/" target="_blank" rel="noopener">유엔 발표 보기</a></p></div><h1 data-t="0">한국 앱 5,000개를<br>한 집에 다 모읍니다</h1><p>필요한 일을 넣으면 맞는 홈이 나옵니다. 지금 바로 쓰는 <strong>앱 {APPN}개</strong>와 대표 홈 200곳이 열려 있습니다. 홈은 500곳까지만 엄선해 엽니다.</p>{search}</div><img class="mk" src="/homes/mark.svg" alt="GIP-슈퍼 앱 마크" width="380" height="370"></div></section>
<section class="w s" id="mine" hidden><h2>내가 쓰던 홈</h2><div id="mz"></div><p><button class="b o" id="mx" type="button">목록 지우기</button></p><p class="sm">이 기기에만 남습니다. 함께 쓰는 기기라면 지워 주세요.</p></section>
<section class="w s" id="rep"><h2 data-t="5">대표 홈 {len(rep)}곳</h2><p data-t="6">마크가 있는 큰 홈입니다. 누르면 바로 열립니다.</p>{gbtn}{reps}</section>
{XSEC}
<section class="w s si"><div><h2>지금 어떤 상황인가요</h2><p>상황을 누르면 먼저 볼 홈이 나옵니다.</p><div class="sg">{sit}</div></div><div class="dy"><h2>오늘의 홈 세 곳</h2><ul>{day}</ul></div></section>
<section class="w s" id="write"><h2>무료로 쓰는 서식 20종</h2><p>빈칸만 채우면 글이 완성되고, 빠진 곳을 짚어 줍니다.</p><p class="mi"><a href="/forms/write/loan/">차용증</a><a href="/forms/write/demand/">내용증명: 돈을 달라는 글</a><a href="/forms/write/deposit/">내용증명: 보증금을 돌려 달라는 글</a><a href="/forms/write/moveout/">집 계약을 끝내겠다는 통보</a><a href="/forms/write/quote/">견적서</a><a href="/forms/write/statement/">거래명세서</a><a href="/forms/write/invoice/">대금 청구서</a><a href="/forms/write/receipt/">돈 받은 확인서</a><a href="/forms/write/proxy/">위임장</a><a href="/forms/write/settle/">합의서</a><a href="/forms/write/usedsale/">중고 물건 매매 계약서</a><a href="/forms/write/interior/">집수리 공사 계약서</a><a href="/forms/write/freelance/">외주 계약서</a><a href="/forms/write/partner/">동업 계약서</a><a href="/forms/write/resign/">사직서</a><a href="/forms/write/cert/">재직·경력증명서</a><a href="/forms/write/incident/">경위서</a><a href="/forms/write/minutes/">회의록</a><a href="/forms/write/privacy/">개인정보 수집 동의서</a><a href="/forms/write/nda/">비밀 지킴 서약서</a></p></section>
<section class="w s" id="city"><h2>우리 동네 앱: 자치단체 243곳</h2><p>시, 군, 구를 고르면 그 지역에 맞는 앱 10개와 민원 글이 열립니다.</p><p class="mi"><a href="/city/">우리 동네 고르기</a><a href="/city/r/">주민 앱 100</a><a href="/city/g/">부서 앱 100</a><a href="/city/r/minwon-letter/">민원 글 만들기</a><a href="/city/r/parking-report/">불법 주정차 신고 준비</a><a href="/city/g/due-calc/">민원 처리기한 계산</a></p></section>
{cusb}
<section class="w s" id="world"><h2>24개국에서 필요한 앱 456개</h2><p>나라마다 19개씩입니다. 한국어로 읽고, 그 나라 말로 된 글을 만들어 보냅니다.</p><p class="mi"><a href="/local/kr/apps/">한국 19개</a><a href="/local/jp/apps/?l=ko">일본 19개</a><a href="/local/cn/apps/?l=ko">중국 19개</a><a href="/local/tw/apps/?l=ko">대만 19개</a><a href="/local/hk/apps/?l=ko">홍콩 19개</a><a href="/local/vn/apps/?l=ko">베트남 19개</a><a href="/local/th/apps/?l=ko">태국 19개</a><a href="/local/id/apps/?l=ko">인도네시아 19개</a><a href="/local/sg/apps/?l=ko">싱가포르 19개</a><a href="/local/in/apps/?l=ko">인도 19개</a><a href="/local/ae/apps/?l=ko">아랍에미리트 19개</a><a href="/local/sa/apps/?l=ko">사우디아라비아 19개</a><a href="/local/us/apps/?l=ko">미국 19개</a><a href="/local/ca/apps/?l=ko">캐나다 19개</a><a href="/local/mx/apps/?l=ko">멕시코 19개</a><a href="/local/br/apps/?l=ko">브라질 19개</a><a href="/local/gb/apps/?l=ko">영국 19개</a><a href="/local/de/apps/?l=ko">독일 19개</a><a href="/local/fr/apps/?l=ko">프랑스 19개</a><a href="/local/it/apps/?l=ko">이탈리아 19개</a><a href="/local/es/apps/?l=ko">스페인 19개</a><a href="/local/ch/apps/?l=ko">스위스 19개</a><a href="/local/au/apps/?l=ko">호주 19개</a><a href="/local/za/apps/?l=ko">남아공 19개</a></p></section>
<section class="tw" id="halls"><div class="w"><h2>창 하나가 홈 한 곳입니다</h2><p>관을 누르면 홈 100곳과 연동표가 나옵니다.</p><p class="ky"><span style="--c:#14b596">열린 홈</span><span style="--c:#F2542D">새로 연 관</span><span style="--c:#33495a">준비 중</span></p><div class="bd">{tower}</div></div></section>
<section class="w s nn" id="new"><div><h2>슈퍼 앱 새 상품 안내</h2><p>이번에 새로 연 앱과 상품입니다. 누르면 설치 없이 바로 열립니다.</p>{newb}</div><div><h2>자치단체 패키지 상품 모음</h2><p>주민 앱 100개는 243곳 모두 무료입니다. 부서 일까지 덜고 싶을 때 아래에서 고르세요.</p>{pkb}<p class="sm">부가세를 넣은 값입니다. 전용 홈페이지는 서버 이용료, 도메인 등록비, 웹 접근성 인증 심사비가 따로 듭니다. 문의 <a href="tel:027833114">02-783-3114</a></p></div></section>
<section class="lkb"><div class="w s"><h2>홈에서 홈으로 이어집니다</h2><p>일 하나를 끝내면 다음에 할 일이 생깁니다. 홈마다 이어서 볼 홈을 정해 두었습니다.</p><ol class="ch">{''.join(f'<li>{lk(r)}{lk(rows[r["x"]])}{lk(rows[r["o"]])}</li>' for r in ex)}</ol><p class="bt"><a class="b" href="/homes/link/">50개 관 연동표 보기</a><a class="b o" href="/homes/link/homes5000.csv" download>홈 연동표 내려받기</a></p></div></section>''')
for h in halls:
    x=h['no'];rs=rows[(x-1)*100:x*100];th=[]
    for r in rs:
        if r['t'] not in th: th.append(r['t'])
    n=cnt[x]
    def tr(r):
        s=ok(r)
        return f'<tr id="n{P(r)}"{"" if s else " class=w8"}><th scope="row"><i>{P(r)}</i>{lk(r)}{"" if s else "<em>준비 중</em>"}</th><td data-l="같은 주제">{lk(rows[r["x"]])}</td><td data-l="다른 관">{lk(rows[r["o"]])}<small><a href="/homes/{rows[r["o"]]["h"]}/">{E(name[rows[r["o"]]["h"]])}</a></small></td><td data-l="대표 홈">{ext(r["a"])}</td></tr>'
    body=f'''<section class="hh"><div class="w"><div><p><a href="/homes/#halls">{h["f"]}층 {E(h["fn"])}</a></p><h1>{E(h["n"])}</h1><p>홈 100곳 가운데 <strong>{n}곳</strong>이 열려 있습니다. {E(h["why"])}.</p><p class="to">이어지는 관 {''.join(f'<a href="/homes/{t}/">{E(name[t])}</a>' for t in h["to"])}</p></div>{win(x)}</div></section>
<div class="w s"><div class="ct"><label><input type="checkbox" id="only"> 열린 홈만 보기</label><nav aria-label="주제">{''.join(f'<a href="#t{i+1}">{E(t)}</a>' for i,t in enumerate(th))}</nav></div>'''
    for i,t in enumerate(th):
        body+=f'<section class="th" id="t{i+1}"><h2>{E(t)}</h2><table><thead><tr><th scope="col">홈</th><th scope="col">같은 주제의 다음 홈</th><th scope="col">다른 관의 홈</th><th scope="col">함께 쓰는 대표 홈</th></tr></thead><tbody>'+''.join(tr(r) for r in rs if r['t']==t)+'</tbody></table></section>'
    pv,nxt=(x-2)%50+1,x%50+1
    body+=f'<p class="pn"><a class="b o" href="/homes/{pv}/">이전 관 {E(name[pv])}</a><a class="b" href="/homes/{nxt}/">다음 관 {E(name[nxt])}</a></p></div>'
    page(f'{x}/',f'{h["n"]} 홈 100곳과 연동표 | GIP-슈퍼 앱',f'{h["n"]} 홈 100곳의 이름과 이어지는 홈을 한 표로 봅니다. 지금 {n}곳이 열려 있습니다.',body)
M={}
for r in rows: k=(r['h'],rows[r['o']]['h']);M[k]=M.get(k,0)+1
mx=''.join(f'<tr><th scope="row"><a href="/homes/{h["no"]}/"><i>{h["no"]}</i>{E(h["n"])}</a></th>'+''.join((f'<td class="v" style="--a:{min(100,M[(h["no"],k)]+14)}%" title="{E(h["n"])}에서 {E(name[k])}(으)로 {M[(h["no"],k)]}곳">{M[(h["no"],k)]}</td>' if (h['no'],k) in M else '<td class="me"></td>' if k==h['no'] else '<td></td>') for k in name)+'</tr>' for h in halls)
page('link/','50개 관 연동표 | GIP-슈퍼 앱','50개 관이 서로 몇 곳씩 이어지는지 보여 주는 표와, 관마다 홈 100곳의 연동표 50장입니다.',f'''<section class="hh"><div class="w"><div><h1>홈앤드홈 연동표</h1><p>관마다 홈 100곳이 어느 관으로 이어지는지 셌습니다. 관 이름을 누르면 홈 하나하나의 연동표가 나옵니다.</p><p class="bt"><a class="b y" href="/homes/link/app/">앱앤드앱 방사형 연동표 {WN}장</a><a class="b o" href="/homes/link/homes5000.csv" download>홈 연동표 내려받기</a></p></div></div></section>
<div class="w s"><h2>관마다 가장 많이 이어지는 곳</h2><ul class="ll">{''.join(f'<li><a href="/homes/{h["no"]}/"><i>{h["no"]}</i>{E(h["n"])}</a><span>{"".join(f"<a href=/homes/{t}/>{E(name[t])} <b>{v}</b></a>" for v,t in sorted(((v,k[1]) for k,v in M.items() if k[0]==h["no"]),reverse=True)[:3])}</span></li>' for h in halls)}</ul>
<h2>50 × 50 전체 표</h2><p>왼쪽 관의 홈 100곳이 위쪽 번호의 관으로 몇 곳씩 가는지 적었습니다.</p><div class="sc" tabindex="0" role="region" aria-label="50개 관 전체 연동표"><table class="mx"><thead><tr><th scope="col">관</th>{''.join(f'<th scope="col" title="{E(name[k])}">{k}</th>' for k in name)}</tr></thead><tbody>{mx}</tbody></table></div></div>''',False)
with open(O+'link/homes5000.csv','w',newline='',encoding='utf-8-sig') as f:
    c=csv.writer(f);c.writerow(['번호','층','관','주제','홈','상태','주소','같은 주제의 다음 홈','다른 관','다른 관의 홈','함께 쓰는 대표 홈'])
    ab=lambda u:'https://www.gipax.kr'+u if u and u.startswith('/') else (u or '')
    hm={h['no']:h for h in halls}
    for r in rows: o=rows[r['o']];c.writerow([r['id'][1:],f"{hm[r['h']]['f']}층 {hm[r['h']]['fn']}",f"{r['h']}관 {name[r['h']]}",r['t'],r['n'],'열림' if ok(r) else '준비 중',ab(r.get('u')) if ok(r) else '',rows[r['x']]['n'],f"{o['h']}관 {name[o['h']]}",o['n'],r['a'][0]])
seen={re.sub(r'^https?://(www\.)?(gipax\.kr)?','',r['u']).rstrip('/') for r in rows if ok(r)}
S=[[r['n'],r['h'],r['u'] if ok(r) else 0,r['t'],int(P(r))] for r in rows]+[[a[3],0,a[0],a[1],0] for a in rep if re.sub(r'^https?://(www\.)?(gipax\.kr)?','',a[0]).rstrip('/') not in seen]
_u={l.split('|')[0]:(lambda v:v[1:-1]+v[-1].split(';'))(l.rstrip('\n').split('|')) for l in open(B+'/tr/ui.txt',encoding='utf-8')};_d={k:open(B+f'/tr/d/{k}.txt',encoding='utf-8').read().strip().split('\n') for k in _u if k!='en'};_d['en']=[l.rstrip('\n').split('|')[1] for l in open(B+'/tr/en200.txt',encoding='utf-8')];assert len(_u)==14 and all(len(v)==25 for v in _u.values()) and all(len(v)==200 for v in _d.values())
os.makedirs(O+'tr',exist_ok=True)
for k in _u: json.dump(dict(u=_u[k],d=_d[k]),open(O+f'tr/{k}.json','w'),ensure_ascii=False,separators=(',',':'))
json.dump(dict(h=[name[k] for k in name],r=S),open(O+'list.json','w'),ensure_ascii=False,separators=(',',':'))
json.dump(dict(at=today,open=N,total=len(rows),halls=cnt,bad=[b[0] for b in bad]),open(B+'/status.json','w'),ensure_ascii=False)
print('열린 홈',N,'/',len(rows),'대표',len(rep),'검색',len(S),'끊긴 주소',len(bad))
import subprocess;subprocess.run(['python3',__import__('os').path.join(__import__('os').path.dirname(__import__('os').path.dirname(__import__('os').path.abspath(__file__))),'marks12','apply.py')])  # 대표가 정한 마크와 색
sys.exit(1 if bad else 0)
