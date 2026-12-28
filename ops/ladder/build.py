"""상품 516개를 여섯 걸음(무료, 1만 원, 직접, 맞춤, 계속, 맡김)에 놓고 pay/gpx-ladder.js 의 자료와 fix/ 화면을 만든다.
쓰는 법: python3 ops/ladder/build.py [--list]"""
import json,subprocess,os,re,sys
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)));from plan import *
ROOT=os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
G=json.loads(subprocess.check_output(['node','-e',"global.window={};require('%s/pay/products.js');process.stdout.write(JSON.stringify(window.GIPAX_PAY))"%ROOT]))
STEP=['무료로 해 보기','1만 원으로 내 상황 보기','파일 받아 직접 끝내기','내 일에 맞춰 받기','계속 챙겨 받기','통째로 맡기기']
FIXED={k:n for n,v in {2:'AUC-SEARCH AUC-RIGHTS NPL-MAP BJ-COMPARE INSA-MW2027 SAFE-PPE',3:'SK-PRICE SK-BUNDLE TG-RFQ RV-PROFILE CASH-REPORT EWA-RULE TS-SCRIPT EQ-RULE SA-TEST SA-FUND',4:'DEBT-BRIEF TXP-SEAT FUEL-MONTH LAW-PASS-7D LAW-PASS-1Y LAW-SUB LAW-PASS-1YG LAW-SUB-G SK-MONTH RND-ADD ALL-CEOPRO ALL-CEO6 ALL-CEO3',5:'TG-AUDIT TG-MONTH TG-YEAR HD-MONTH RV-YEAR IE-HEIR IE-CARE EX-MONTH CF-MONTH CF-SHORTS HD-BOARD HD-Q3'}.items() for k in v.split()}
def step(g,x):
    i,n,d,p=x['id'],x['name'],x['desc'],x['price'];t=n+' '+d
    if i.endswith('-TENK'):return 1
    if i in FIXED:return FIXED[i]
    if i.endswith('-Y1'):return 4   # 1년 챙김장(2026-12-29)
    if i.startswith('BIG-'):return 2 if p<300000 else 5
    if re.search(r'구독|월 이용권|이용권|월 회원|년 회원|월 관리|월 점검권|월 알림권|월 작성권|월 대본권|월 보고권|월 정산|수강권|충전|1개월|12개월|\b1년\b|연간|유지보수|패밀리 패스|월 명세서|월 자문',n) and not re.search(r'키트|보고서|점검표|계획표|실행표',n):return 5 if p>=500000 and not re.search('이용권',n) else 4
    if g in('law',) :return 2
    if p>=300000:return 5
    if re.search(r'리포트|보고서|맞춤|실행표|계획표|순서표|대행|작성|첨삭|진단|설정|진행|초안|정리|비교표|제작|구축|점검|분석|조사|코칭|교육 1회|특강|디자인|지원|의견서|준비 자료|표준화|설계|준비 변환|다듬기|안내문',n) and not re.search(r'키트|묶음|교재|가이드|문안|책자|강의|서식|엑셀|안내서|노트|세트',n):return 3
    return 2
def main():
    ids=[g['id'] for g in G['groups']];assert sorted(ids)==sorted([r[1] for r in R]+['balloon']),set(ids)^set(r[1] for r in R)
    assert set(NEXT)==set(r[1] for r in R) and all(v in NEXT for v in NEXT.values())
    M={g['id']:g for g in G['groups']};S={x['id']:step(g['id'],x) for g in G['groups'] for x in g['items']}
    if '--list' in sys.argv:
        for k in range(1,6):print('\n##',k,STEP[k]);print(' ; '.join(f"{x['name']}({x['price']//1000})" for g in G['groups'] for x in g['items'] if S[x['id']]==k and k!=1)[:14000])
        return
    return M,S
BUNDLE=dict(people=('첫출근날 한 벌','/bigday/hire/'),start=('가게여는날 한 벌','/bigday/open/'),cash=('월급날 한 벌','/bigday/payday/'),duty=('점검나오는날 한 벌','/bigday/check/'),house=('이사하는날 한 벌','/bigday/move/'),parent=('퇴원하는날 한 벌','/bigday/home/'),out=('첫수출날 한 벌','/bigday/ship/'),boss=('물려주는날 한 벌','/bigday/pass/'),cost=('납품하는날 한 벌','/bigday/deliver/'))
import html
E=lambda x:html.escape(str(x),quote=True);W=lambda n:f'{n:,}원'
def loc(u):return u.replace('https://www.gipax.kr','')
def write():
    M,S=main();ON=set(G['online']);CN=dict(CAT);D={};rows=[]
    for c,g,pain,help_ in R:
        x=M[g];fr=(x.get('free') or [{}])[0];D[g]=[c,pain,help_,loc(fr.get('link') or x['home']),fr.get('name') or '무료 도구 열기',NEXT[g]]
    js=open(ROOT+'/ops/ladder/ui.js',encoding='utf8').read().replace('__D__',json.dumps(dict(c=CAT,g=D,s={i:v for i,v in S.items() if not i.startswith('BAL')},t=STEP),ensure_ascii=False,separators=(',',':')))
    open(ROOT+'/pay/gpx-ladder.js','w',encoding='utf8').write(js)
    nav='';sec=''
    for c,cn in CAT:
        nav+=f'<li><a href="#m-{c}">{cn}</a></li>';h=''
        for cc,g,pain,help_ in R:
            if cc!=c:continue
            x=M[g];it=sorted(x['items'],key=lambda y:y['price']);on=g in ON;st=f'<li class="s0"><span>무료로 해 보기</span><a href="{E(D[g][3])}">{E(D[g][4])}</a><b>0원</b></li>'
            for k in range(1,6):
                L=[y for y in it if S[y['id']]==k]
                if not L:continue
                a=L[0];nm='내 상황에 맞춘 점검표' if k==1 else a['name'];u='/pay/#'+a['id'] if on else loc(x['home'])
                st+=f'<li class="s{k}"><span>{STEP[k]}</span><a href="{E(u)}">{E(nm)}</a><b>{W(a["price"])}{"부터" if len(L)>1 else ""}</b></li>'
            nx=next(r for r in R if r[1]==NEXT[g])
            h+=f'<details id="{g}" data-k="{E(pain+help_+x["brand"]+" ".join(y["name"] for y in it))}"><summary>{E(pain)}</summary><div class="in"><p>{E(help_)}.</p><ol class="st">{st}</ol><p class="ln"><a href="{"/pay/#"+it[0]["id"] if on else E(loc(x["home"]))}">{"상품 "+str(len(it))+"개 모두 보기" if on else "상담으로 값과 범위 정하기"}</a><a href="#{NEXT[g]}">다음에 겪는 일: {E(nx[2])}</a></p></div></details>'
        b=BUNDLE.get(c);h+=f'<p class="bd">날짜가 정해졌다면 <a href="{b[1]}">{b[0]}</a>로 한 번에 준비합니다.</p>' if b else ''
        sec+=f'<section id="m-{c}"><h2>{cn}</h2><div>{h}</div></section>'
    t=open(ROOT+'/ops/ladder/fix.html',encoding='utf8').read()
    os.makedirs(ROOT+'/fix',exist_ok=True);open(ROOT+'/fix/index.html','w',encoding='utf8').write(t.replace('__N__',str(len(R))).replace('__NAV__',nav).replace('__SEC__',sec))
    f=ROOT+'/sitemap.xml';s=open(f,encoding='utf8').read()
    if '<loc>https://www.gipax.kr/fix/</loc>' not in s:open(f,'w',encoding='utf8').write(s.replace('</urlset>','<url><loc>https://www.gipax.kr/fix/</loc></url>\n</urlset>'))
    import collections;print(len(R),'묶음',len(S),'상품',collections.Counter(S.values()))
if __name__=='__main__':main() if '--list' in sys.argv else write()
