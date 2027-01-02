"""강점 100가지 부품(2027-01-02 대표 지시). 글은 gain.txt, 움직임과 모양은 gain.js. 패키지관, 150개국 패키지, GIPAX ORBIT 이 함께 쓴다.
고른 패키지에 들어 있는 것에서 나오는 강점에만 '이 패키지에 있음'을 붙인다. 부품을 더하면 TAG 에도 적는다(없으면 멈춘다)."""
import os,json,hashlib
O=os.path.dirname(os.path.abspath(__file__));R=os.path.dirname(os.path.dirname(os.path.dirname(O)))
TAG={k:v for v,l in {
'app form edu care':'kit1 kit3','app':'appkit mweb mapp web uadm ufull udept m100 m1000 mall w1 wf wp a1 a2 a10 a20','edu':'edu g13 g58c g68 p58c p58a p68 p168 u500 u500a talk mceo g13i p13i uai staff','lang':'lang lang2 ulang dub buyer show mail match exm l1 l2 l4',
'chat':'chat bot obot agent v1 v2 c1 c2','news':'news book story pr ir earn intro sh10 sh15 sh20 sh60 sh90 mkt','check':'s1 s2 s3 k1 k2','guide':'fore shop old life par ufor uroom mfund qna','form':'part psafe mform mhr uform care','tool':'ear proof red cut wait spare drift due craft supply','':'domain site rv','app lang chat':'wa wa2'}.items() for k in l.split()}
for k in 'g13 g58c g68 g13i'.split():TAG[k]='edu form'
TAG.update(kit1='app form',kit3='app form chat check edu',uadm='app form edu',ufull='app edu',uai='edu app',ufor='guide lang',fore='guide lang',buyer='lang news',show='lang news',intro='news lang')
TH=dict(T=('시간 절약','Time saved'),C=('경비 절감','Lower costs'),I=('행정 혁신','Better administration'),P=('국민 편의 증대','Easier for citizens'),S=('신뢰와 시너지 확장','Trust and synergy'))
TC=dict(I=('일하는 방식 혁신','Better ways of working'),P=('고객과 직원 편의','Easier for customers and staff'))
SRC=dict(app=('앱과 전용 화면','apps and own screens'),form=('서식','forms'),edu=('교육','training'),chat=('AI 상담','AI answers'),check=('정기 점검','regular checks'),guide=('안내관','guide pages'),lang=('외국어 자료','language material'),news=('소개와 기념 자료','company material'),tool=('판단 도구','decision tools'),plan=('일하는 방식','how we work'))
def data(i):
    D={};k=None
    for l in open(O+'/gain.txt',encoding='utf8').read().splitlines():
        if not l or l[0]=='#':continue
        if l[0]=='@':k=l[1:].split('|');D.setdefault(k[0],{})[k[1]]=[];continue
        x=l.split('|');D[k[0]][k[1]].append([x[0],x[1+2*i],x[2+2*i]])
    assert all(len(v)==10 for d in D.values() for v in d.values()) and sum(len(d) for d in D.values())==10
    return dict(d=D,h={w:{k:(TC.get(k,v) if w=='C' else v)[i] for k,v in TH.items()} for w in 'GC'},s={k:v[i] for k,v in SRC.items()})
def write():
    for i,l in enumerate(('ko','en')):open(f'{R}/package/gain-{l}.json','w',encoding='utf8').write(json.dumps(data(i),ensure_ascii=False,separators=(',',':')))
    js=open(O+'/gain.js',encoding='utf8').read();v=hashlib.md5((js+open(O+'/gain.txt',encoding='utf8').read()).encode()).hexdigest()[:6];open(R+'/package/gain.js','w',encoding='utf8').write(js.replace('/*V*/',v));return v
def tags(codes):return ' '.join(sorted({t for c in codes for t in TAG[c].split()}|{'plan'}))
if __name__=='__main__':print(write())
