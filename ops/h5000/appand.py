"""앱앤드앱 연동표 (2026-12-29 대표 지시). build.py 가 불러 쓴다. 열린 앱(global/all-apps.json)을 100개씩 나눠 방사형 표를 만들고, 앱마다 위, 아래, 왼쪽, 오른쪽으로 갈 앱을 정한다.
위와 아래는 같은 분야에서 하는 일이 가장 가까운 앱, 왼쪽과 오른쪽은 다른 분야에서 가장 가까운 앱이다. 이름과 설명의 글자 두 개씩을 견줘 정한다. 외국어 앱은 왼쪽과 오른쪽이 다른 나라의 다른 나라에 있는 같은 앱이다."""
import math
_MIN=.22;_ANYU=['/in/once/','/in/scan/','/city/r/call-note/','https://baroapp.kr/apps/priority/','https://baroapp.kr/apps/dday/','https://baroapp.kr/apps/textdiff/','/city/r/benefit-find/']
_A=json.load(open(G+'global/all-apps.json',encoding='utf-8'))['g'];_G=[g[0] for g in _A]
_ord=['회사 실무','공장','제조 공장','건설 현장','금융과 돈 걱정','게임','관공서 업무','혁신 명령판','혁신 행정 간소화','혁신 행정 일원화','혁신 위기 대응','혁신 복지 혜택','혁신 생활 불편','혁신 시간과 경비','혁신 공기업','혁신 협회와 조합','대학생','대학 행정','혁신 대학 업무','도서관','집안일','새로 만든 앱','생활 안내','불편 해소','집과 이웃','우리 동네','회사와 가게','장사와 일','돈 공부','사진과 영상','AI와 글','생활','회사 AI','기관 거래','외국어']
assert sorted(_ord)==sorted(_G),'앱 분야가 바뀜: appand.py 의 _ord 를 고칠 것'
AP=[(x[0],x[1],x[2],_G.index(c)) for c in _ord for x in _A[_G.index(c)][2]];AN=len(AP);FO=_G.index('외국어')
_KN=dict(kr='한국',jp='일본',vn='베트남',id='인도네시아',th='태국',sg='싱가포르',tw='대만',hk='홍콩',au='호주',gb='영국',de='독일',fr='프랑스',it='이탈리아',es='스페인',ch='스위스',ca='캐나다',br='브라질',mx='멕시코',ae='아랍에미리트',sa='사우디아라비아',za='남아공',us='미국',cn='중국',**{'in':'인도'})
# 외국어 앱은 한국어 이름과 한국어 화면(?l=ko)으로 보인다
_T={};_m={b:k for k,b in re.findall(r"\('(\w+)','([\w-]+)','",open(G+'ops/local24/build.py',encoding='utf-8').read())};_K={}
for l in open(G+'ops/local24/t/ko.txt',encoding='utf-8'):
    l=l.rstrip('\n')
    if l[:1]=='#': _s=l[1:].strip()
    elif '=' in l: k,v=l.split('=',1);_T[_s+'.'+k]=v
import glob
_q=r"\[\s*'((?:[^'\\]|\\.)*)'\s*,\s*'((?:[^'\\]|\\.)*)'\s*\]"
for f in glob.glob(G+'ops/local90/*.js'):
    for x in re.finditer(r"A\('([\w-]+)',\s*'(?:[^'\\]|\\.)*',\s*"+_q+r",\s*"+_q+r",\s*"+_q,open(f,encoding='utf-8').read()): _K[os.path.basename(f)[:2]+'/'+x[1]]=(x[3],x[7])
def _ko(a):
    c,g=a[2].strip('/').split('/')[1:3];n,d=_K.get(c+'/'+g) or (_T[_m[g]+'.name'],_T[_m[g]+'.h1']);return (_KN[c]+' '+n.replace("\\'","'"),d.replace("\\'","'"),a[2]+'?l=ko',a[3])
AP=[_ko(a) if a[3]==FO else a for a in AP]
_SW=set('그리기 고르기 맡기기 맡기는 나누기 찾기 쓰기 적기 준비 신청 확인 정리 기록 점검 비교 안내 순서 방법 어림 받기 보기 안에 다시 바로 한눈에 어떻게 얼마나 얼마 있는지 없는 있는 하는 합니다 됩니다 봅니다 돌아오는 때 알기 어려움 부족 모름 못함 글 부탁'.split())
def _tk(a):
    s=re.sub(r'(분야, )?해소 방법 10가지와 바로 쓰는 도구|다풀어|만들기|계산기?|\(.*?\)',' ',a[0]+' '+a[0]+' '+a[1]).lower();v={}
    for w in re.findall(r'[0-9a-z\uac00-\ud7a3]+',s):
        if w in _SW: continue
        m=max(1,len(w)-1)
        for i in range(m): k=w[i:i+2];v[k]=v.get(k,0)+(.35 if i and i==m-1 else 1)  # 끝 두 글자는 조사와 어미가 많아 덜 센다
    return v
_V=[_tk(a) for a in AP];_df={}
for v in _V:
    for k in v: _df[k]=_df.get(k,0)+1
_P={}
for i,v in enumerate(_V):
    v={k:(1+math.log(max(n,.4)))*math.log(AN/_df[k]) for k,n in v.items() if 1<_df[k]<AN*.06};z=math.sqrt(sum(x*x for x in v.values())) or 1;_V[i]={k:x/z for k,x in v.items()}
    for k,x in _V[i].items(): _P.setdefault(k,[]).append((i,x))
_sl=lambda u:u.split('?')[0].strip('/').split('/')[-1];_by={}
for i,a in enumerate(AP):
    if a[3]==FO: _by.setdefault(_sl(a[2]),[]).append(i)
# 다른 분야에 가까운 앱이 없으면 어떤 일에나 이어 쓰는 앱으로 보낸다
_an=lambda u:next(i for i,a in enumerate(AP) if a[2]==u)
_ANY=[_an(u) for u in _ANYU]
LK=[];_in=[0]*AN
for i,a in enumerate(AP):
    s={}
    for k,x in _V[i].items():
        for j,y in _P[k]: s[j]=s.get(j,0)+x*y
    s.pop(i,None);o=sorted(((round(v-.012*min(_in[j],12),5),-j) for j,v in s.items() if AP[j][0]!=a[0] and AP[j][3]!=FO or a[3]==FO),reverse=True)
    if a[3]==FO:
        ct=a[2].split('/')[2];sm=[j for j in range(AN) if AP[j][3]==FO and AP[j][2].split('/')[2]==ct];p=sm.index(i);ud=[sm[p-1],sm[(p+1)%len(sm)]];t=_by[_sl(a[2])];q=t.index(i);lr=list(dict.fromkeys(j for j in(t[q-1],t[(q+1)%len(t)]) if j!=i));lr+=[sm[(p+k)%len(sm)] for k in(2,3)][:2-len(lr)]  # 한 나라에만 있는 앱은 같은 나라의 다른 앱으로
    else:
        ud=[-j for v,j in o if AP[-j][3]==a[3]][:2];lr=[]
        for v,j in o:
            if v>=_MIN and AP[-j][3] not in(a[3],FO) and AP[-j][3] not in[AP[x][3] for x in lr]: lr.append(-j)
            if len(lr)==2: break
        base=[j for j in range(AN) if AP[j][3]==a[3] and j!=i]
        while len(ud)<2: ud.append(next(j for j in base if j not in ud and abs(j-i)<=3))
        k=i
        while len(lr)<2:
            j=_ANY[k%len(_ANY)];k+=1
            if AP[j][3]!=a[3] and j not in lr: lr.append(j)
    assert len({i,*ud,*lr})==5,(a,ud,lr)
    LK.append(ud+lr)
    for j in LK[-1]: _in[j]+=1
_kn=lambda i:_KN[AP[i][2].split('/')[2]]
os.makedirs(O+'link/app',exist_ok=True);WN=math.ceil(AN/100)
def wname(w):
    c={}
    for a in AP[w*100:w*100+100]: c[_G[a[3]]]=c.get(_G[a[3]],0)+1
    if len(c)==1:
        k=next(iter(c));s=[j for j in range(WN) if {a[3] for a in AP[j*100:j*100+100]}=={_G.index(k)}];return k+(f' {s.index(w)+1}' if len(s)>1 else '')
    return ', '.join(sorted(c,key=c.get,reverse=True)[:3])
WNM=[wname(w) for w in range(WN)];_js=json.dumps(dict(g=_G,k=_KN,w=WNM,a=[[a[0],a[1],a[2],a[3]]+LK[i] for i,a in enumerate(AP)]),ensure_ascii=False,separators=(',',':'));open(O+'link/app/apps.json','w',encoding='utf-8').write(_js)
def wheel(w,big=True):
    n=len(AP[w*100:w*100+100]);R=300;pt=lambda k,r:(560+r*math.cos(2*math.pi*k/n-math.pi/2),560+r*math.sin(2*math.pi*k/n-math.pi/2));d='';lo=w*100
    for k in range(n):
        for j in LK[lo+k]:
            if lo<=j<lo+n and (j>lo+k or lo+k not in LK[j]): x,y=pt(k,R-12);X,Y=pt(j-lo,R-12);q=.1+.55*(math.hypot(X-x,Y-y)<240);d+=f'M{x:.0f} {y:.0f}Q{560+(x+X-1120)/2*q:.0f} {560+(y+Y-1120)/2*q:.0f} {X:.0f} {Y:.0f}'
    if not big: return f'<svg viewBox="240 240 640 640" aria-hidden="true"><path d="{d}"/><circle cx="560" cy="560" r="{R}"/></svg>'
    t=''
    for k in range(n):
        a=AP[lo+k];g=360*k/n-90;f=90<(g%360)<270;x,y=pt(k,R);nm=a[0] if len(a[0])<=15 else a[0][:14].rstrip()+'…'
        t+=f'<a href="{E(a[2])}" data-i="{lo+k}" tabindex="-1"><circle cx="{x:.1f}" cy="{y:.1f}" r="7"/><text transform="translate({x:.1f} {y:.1f}) rotate({g+180 if f else g:.1f})" x="{-14 if f else 14}" dy=".35em" text-anchor="{"end" if f else "start"}">{E(nm)}</text></a>'
    return f'<svg id="wl" viewBox="0 0 1120 1120" role="img" aria-label="앱 {n}개를 둥글게 놓고 이어지는 앱끼리 선으로 이은 그림. 같은 내용이 아래 표에 있습니다."><path class="ln" d="{d}"/><path class="hi" d=""/>{t}</svg>'
def cell(p,j,lab): a=AP[j];return f'<a class="{p}" href="{E(a[2])}" data-i="{j}"><small>{lab}</small><b>{E(a[0])}</b></a>'
LB=lambda i:('같은 나라','같은 나라')+tuple('같은 나라' if _kn(j)==_kn(i) else '같은 앱, '+_kn(j) for j in LK[i][2:]) if AP[i][3]==FO else ('같은 분야','같은 분야')+tuple(_G[AP[j][3]] for j in LK[i][2:])
def cross(i): a=AP[i];l=LK[i];b=LB(i);return f'<div class="xc" id="xc" data-i="{i}">{cell("u",l[0],b[0])}{cell("l",l[2],b[2])}<div class="c"><small>{E(_kn(i) if a[3]==FO else _G[a[3]])}</small><b>{E(a[0])}</b><p>{E(a[1])}</p><a class="b y" href="{E(a[2])}">이 앱 열기</a></div>{cell("r",l[3],b[3])}{cell("d",l[1],b[1])}</div><p class="xp" id="xp" aria-live="polite">옆에 있는 앱을 누르면 그 앱이 가운데로 옵니다.</p>'
_st=next(i for i,a in enumerate(AP) if a[2]=='https://baroapp.kr/apps/shift/')
XSEC=f'<section class="w s" id="appand"><h2>앱에서 앱으로 이어집니다</h2><p>앱 하나를 쓰고 나면 다음에 필요한 앱이 네 방향에 있습니다. 위와 아래는 같은 분야, 왼쪽과 오른쪽은 다른 분야입니다.</p>{cross(_st)}<p class="bt"><a class="b" href="/homes/link/app/">앱 {F(AN)}개 방사형 연동표 {WN}장 보기</a></p></section><script src="/homes/appand.js?v=2" defer></script>'
page('link/app/',f'앱앤드앱 연동표: 앱 {F(AN)}개를 100개씩 | GIP-슈퍼 앱',f'열려 있는 앱 {F(AN)}개를 100개씩 둥글게 놓은 방사형 연동표 {WN}장과, 앱에서 앱으로 옮겨 다니는 십자 연동표입니다.',f'''<section class="hh"><div class="w"><div><h1>앱앤드앱 연동표</h1><p>열려 있는 앱 {F(AN)}개를 100개씩 둥글게 놓고, 이어 쓰면 좋은 앱끼리 선으로 이었습니다.</p></div></div></section>
<div class="w s"><h2>십자 연동표</h2><p>앱 이름을 넣으면 그 앱이 가운데에 놓입니다.</p><form id="xf" role="search"><label for="xq">어떤 앱에서 시작할까요?</label><div class="go"><input id="xq" type="search" placeholder="예: 이사, 월급, 전기 요금" autocomplete="off"><button>찾기</button></div></form><ul class="xr" id="xr" aria-live="polite"></ul>{cross(_st)}
<h2 class="mt">방사형 연동표 {WN}장</h2><p>한 장에 앱 100개가 들어 있습니다. 마지막 장은 {AN-(WN-1)*100}개입니다.</p><ul class="wg">{''.join(f'<li><a href="/homes/link/app/{w+1}/">{wheel(w,False)}<b>{w+1}. {E(WNM[w])}</b></a></li>' for w in range(WN))}</ul></div><script src="/homes/appand.js?v=2" defer></script>''',False)
for w in range(WN):
    ix=range(w*100,min(AN,w*100+100));n=len(ix);pv,nx=(w-1)%WN,(w+1)%WN;al=lambda j:f'<a href="{E(AP[j][2])}">{E(AP[j][0])}</a>'
    fk=lambda j:f' ({_kn(j)})' if AP[j][3]==FO else ''
    fr=w>=WN-5 and AP[ix[0]][3]==FO
    page(f'link/app/{w+1}/',f'{WNM[w]} 앱 {n}개 방사형 연동표 {w+1} | GIP-슈퍼 앱',f'{WNM[w]} 앱 {n}개를 둥글게 놓고 이어지는 앱끼리 이은 연동표 {w+1}번입니다. 누르면 앱이 바로 열립니다.',f'''<section class="hh"><div class="w"><div><p><a href="/homes/link/app/">앱앤드앱 연동표</a></p><h1>{E(WNM[w])}</h1><p>앱 {n}개를 둥글게 놓은 {WN}장 가운데 {w+1}번째 표입니다. 점이나 이름을 누르면 그 앱이 아래 십자 표의 가운데로 옵니다.</p></div></div></section>
<div class="w s"><div class="wl">{wheel(w)}</div>{cross(ix[0])}
<h2 class="mt">앱 {n}개와 이어지는 앱</h2><div class="th"><table><thead><tr><th scope="col">앱</th><th scope="col">{"같은 나라" if fr else "같은 분야"}</th><th scope="col">{"다른 나라" if fr else "다른 분야"}</th></tr></thead><tbody>{''.join(f'<tr><th scope="row"><i>{i-w*100+1}</i>{al(i)}</th><td data-l="{"같은 나라" if AP[i][3]==FO else "같은 분야"}">{al(LK[i][0])}<br>{al(LK[i][1])}</td><td data-l="{"다른 나라" if AP[i][3]==FO else "다른 분야"}">{al(LK[i][2])}{fk(LK[i][2])}<br>{al(LK[i][3])}{fk(LK[i][3])}</td></tr>' for i in ix)}</tbody></table></div>
<p class="pn"><a class="b o" href="/homes/link/app/{pv+1}/">이전 표 {E(WNM[pv])}</a><a class="b" href="/homes/link/app/{nx+1}/">다음 표 {E(WNM[nx])}</a></p></div><script src="/homes/appand.js?v=2" defer></script>''',False)
print('앱앤드앱',AN,'개',WN,'장')
