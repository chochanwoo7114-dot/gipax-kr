"""값으로 고르는 앱 아래의 패키지 박스 아홉 개(2027-01-02 대표 지시: 500만, 1,000만, 2,000만, 3,000만, 5,000만, 1억, 2억, 3억, 5억 원 이상. 박스마다 대표 패키지 5개, 누르면 그 값의 패키지를 모두 안내).
새 상품이 아니라 패키지관(ops/package/data.py)과 100개국 패키지(ops/package/w)의 자료를 그대로 읽는다. 4억 원 크기는 100개국 패키지 화면에만 있다.
펼친 내용은 total/pk.json, total/pk-en.json 에서 누를 때 읽는다. 대표 패키지를 바꾸려면 TOP 을 고친다."""
import importlib.util,json,os
A=os.path.dirname(os.path.abspath(__file__));R=os.path.dirname(os.path.dirname(A))
def _m(n,p):
    s=importlib.util.spec_from_file_location(n,R+p);m=importlib.util.module_from_spec(s);s.loader.exec_module(m);return m
D=_m('pkdata','/ops/package/data.py');W=_m('pkwdata','/ops/package/w/data.py')
TI=[5,10,20,30,50,100,200,300,500]  # 백만 원
ko=lambda t:f'{t//100}억 원' if t>=100 else f'{t*100:,}만 원'
# 대표 다섯: 코드만 쓰면 국내 패키지, '갈래/번호' 는 100개국 패키지
TOP={5:'CITY SME GOV UNIV ASSN',10:'CITY SME MFG UNIV MED',20:'CITY UNIV SME ASSN BLD',30:'CITY UNIV ASSN MFG KGD',50:'CITY SME UNIV GOV/1 CITY/1',100:'CITY ASSN SME GOV/1 GOV-HE/1',200:'GOV/1 CITY/1 GOV-HE/1 UNIV/1 CITY-TA/1',300:'GOV/2 CITY/2 GOV-FI/1 PUB/1 GOV-SA/1',500:'GOV/3 CITY/3 GOV-ED/1 IND/1 ASSN/1'}
SAY={5:('한 부서가 작게 시작합니다.','One department starts small.'),10:('한 부서나 한 분야를 제대로 바꿉니다.','One field done properly.'),20:('기관 이름의 홈페이지나 전 직원 교육까지 갑니다.','Specialist apps in your language.'),30:('교육, 상담, 점검을 한 번에 맡깁니다.','Your own local website comes with it.'),50:('국내 기관의 한 해 사업과 해외 첫 사무실입니다.','A yearly programme, or the first office abroad.'),100:('국내는 산하 기관까지, 해외는 세 사무실까지입니다.','Two countries together, or three offices.'),200:('해외 기관 열 곳까지 네 가지 일을 바꿉니다.','Four jobs in up to ten offices.'),300:('해외 기관 스무 곳까지 여섯 가지 일을 바꿉니다.','Six jobs in up to twenty offices.'),500:('해외 기관 쉰 곳까지 열 가지 일을 바꿉니다.','Ten jobs in up to fifty offices.')}
LS={x[0]:x for x in W.LS};GN={x[0]:x for x in D.G+D.IND}
def dom(t):return [x for x in D.G+D.IND if (x[0],t) in D.P]
def box(t,k):
    """박스에 보일 다섯 줄 [이름, 주소]"""
    o=[]
    if k:
        if t in D.TIER:return [(D.W[c][1],f'/package/en/#PKG-WORLD-{t}') for c in D.WP[t][2].split()][:5] if t<50 else [(D.WP[t][1],f'/package/en/#PKG-WORLD-{t}')]+_o(t,1)[:4]
        return _o(t,1)
    for c in TOP[t].split():
        if '/' in c:o+=_o(t,0,[c])
        else:o.append((f'{GN[c][1]}: {D.P[c,t][0]}',f'/package/#PKG-{c}-{t}'))
    return o
def _o(t,k=0,L=None):
    r=[]
    for c in L or [x for x in (TOP[t].split() if t>100 else 'GOV/1 CITY/1 GOV-HE/1 UNIV/1'.split()) if '/' in x]:
        g,i=c.split('/');y=W.G[g][int(i)-1];r.append((f'{LS[g][2] if k else "해외 "+LS[g][1]}: {y[2] if k else y[0]}',f'/package/world/{"en/" if k else ""}#all/{g}/{i}/{t}'))
    return r
def num(t,k):return (1 if k and t in D.TIER else 0 if k else len(dom(t))+(t in D.TIER))+(len(LS)*10 if t>=50 else 0)
def data(k):
    o={'w':[[x[0],x[2] if k else x[1],[y[2] if k else y[0] for y in W.G[x[0]]]] for x in W.LS],'t':{}}
    for t in TI:
        d=[] if k else [[GN[x[0]][1],D.P[x[0],t][0],D.P[x[0],t][1],[D.C[c][0] for c in D.P[x[0],t][2].split()],f'/package/#PKG-{x[0]}-{t}'] for x in dom(t)]
        if t in D.TIER:n=D.WP[t];d.append(['Overseas' if k else '100개국',n[1 if k else 0],D.WSAY[t][1 if k else 0],[D.W[c][1 if k else 0] for c in n[2].split()],f'/package/{"en/" if k else ""}#PKG-WORLD-{t}'])
        o['t'][t]=[d,list(W.SZ[t]) if t>=50 else 0]
    return o
def write():
    for k,f in((0,'pk.json'),(1,'pk-en.json')):open(f'{R}/total/{f}','w',encoding='utf8').write(json.dumps(data(k),ensure_ascii=False,separators=(',',':')))
for t in TI:
    for k in(0,1):assert len(box(t,k))>=(5 if not k else 2),(t,k,box(t,k))
if __name__=='__main__':
    for t in TI:print(ko(t),num(t,0),num(t,1),box(t,0),box(t,1),sep='\n  ')
