"""사람 셋이 한 방에서 치는 것처럼 연주한다. python3 play.py 곡.json 나갈폴더  → 곡.wav 곡.m4a 곡.mid 곡.check.json
곡.json 의 tune = {"A":[[박,음,길이]…],"A_end":[…],"B":[…],"S":[…],"chA":[[ [뿌리,종류],… ]×8],"chB":[…]}  다장조 기준, 음은 미디 번호. 가락은 곡마다 새로 짓는다.
소리: 피아노 Salamander Grand Piano V3(Alexander Holm, CC BY 3.0), 베이스·기타·드럼 MuseScore_General(MIT)."""
import json,sys,os,random,subprocess,re,glob
import numpy as np,soundfile as sf,mido
from numba import njit
from scipy.signal import fftconvolve,butter,sosfilt,resample_poly
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)));from human100 import M
SR=48000;SP='/home/claude/smp/node_modules/@audio-samples/';SF='/usr/share/sounds/sf2/MuseScore_General_Full.sf2'
V={'maj9':[4,7,11,14],'m9':[3,7,10,14],'13':[4,10,14,21],'7b9':[4,10,13,19],'m7':[3,7,10,14],'6/9':[4,7,9,14],'m7b5':[3,6,10,12]}
T={'maj9':[0,4,7,11],'m9':[0,3,7,10],'13':[0,4,7,10],'7b9':[0,4,7,10],'m7':[0,3,7,10],'6/9':[0,4,7,9],'m7b5':[0,3,6,10]}
LEAD={'cafe':24,'night':26,'rain':24,'walk':26,'dawn':24}
def setup():
    if not os.path.exists(SF):subprocess.run('apt-get update -qq; apt-get install -y -qq musescore-general-soundfont-lossless fluidsynth',shell=True,check=True)
    if not os.path.isdir(SP+'piano-velocity8'):
        os.makedirs('/home/claude/smp',exist_ok=True);subprocess.run('npm init -y >/dev/null; npm i --no-audit --no-fund '+' '.join(f'@audio-samples/piano-velocity{v}' for v in LAY)+' @audio-samples/piano-pedals @audio-samples/piano-release @audio-samples/piano-harmonics',shell=True,check=True,cwd='/home/claude/smp')
LAY=[2,4,5,6,7,8,9,10,11,12,13]
NM={'C':0,'C#':1,'D':2,'D#':3,'E':4,'F':5,'F#':6,'G':7,'G#':8,'A':9,'A#':10,'B':11}
_c={}
def wav(p):
    if p not in _c:
        x,s=sf.read(p,dtype='float32',always_2d=True);x=x if x.shape[1]==2 else np.repeat(x,2,1)
        if s!=SR:x=resample_poly(x,SR//np.gcd(SR,s),s//np.gcd(SR,s)).astype('float32')
        _c[p]=x
    return _c[p]
def keyof(f):
    m=re.search(r'([A-G]#?)(\d)',os.path.basename(f));return NM[m[1]]+12*(int(m[2])+1)
@njit(cache=True)
def mix(out,x,p0,ratio,start,gl,gr,hold,tau,tmax):
    n=len(x)-3;N=len(out);e=1.0;k=np.exp(-1/(tau*48000.0));i=0
    while True:
        p=p0+i*ratio;j=int(p);o=start+i
        if j>=n or o>=N or i>tmax:break
        if i>hold:
            e*=k
            if e<1e-4:break
        a=e*min(1.0,i/24.0)
        f=p-j
        if o>=0:
            for c in range(2):
                y0,y1,y2,y3=x[j,c],x[j+1,c],x[j+2,c],x[j+3,c]
                q=y1+.5*f*(y2-y0+f*(2*y0-5*y1+4*y2-y3+f*(3*(y1-y2)+y3-y0)))
                out[o,c]+=a*q*(gl if c==0 else gr)
        i+=1
def pink(R,n,a=.86):
    x=0;o=[]
    for _ in range(n):x=a*x+R.gauss(0,(1-a*a)**.5);o.append(x)
    return o
def make(S,out):
    used=set();U=lambda *k:used.update(k)
    R=random.Random(S['seed']);tn=S['tune'];K=S['key'];sh=K if K<=2 else K-12;mood=S['mood'];bpm=S['bpm']
    key=lambda n:n+sh
    # ── 곡의 짜임: (이름, 가락, 화음, 마디 수, 크기, 가락 악기)
    form=[('in','I','chA',4,-9,'p'),('A1','A','chA',8,-4,'p'),('A2','A','chA',8,0,'p'),('B','B','chB',8,5,'g'),('A3','A','chA',8,1,'t'),('S','S','chA',8,6,'p'),('BS',None,'chA',4,-5,'b'),('A4','A','chA',8,4,'p'),('tag','T','T',6,-6,'p')]
    U(47,81,89)
    bars=[];sec={}
    b0=0
    for f in form:sec[f[0]]=b0;b0+=f[3]
    NB=b0
    # ── 빠르기: 박마다 길이
    pk=pink(R,NB*4,.9);sw={};bl=[]
    for name,_,_,L,_,_ in form:
        sw[name]={'in':.56,'S':.645,'B':.6,'BS':.62,'tag':.58}.get(name,.61+R.uniform(-.015,.02))
        for i in range(L*4):
            k=len(bl);d=60/bpm*(1+.011*pk[k])
            if name=='S':d*=.982;U(23)
            if name=='in':d*=1.05+.07*np.sin(i/16*np.pi*2+1)+(.12 if i in(7,15) else 0);U(25)
            if i%16 in(14,15):d*=1.018;U(22)
            if i==L*4-1 and name!='tag':d*=1.045;U(28)
            if name=='tag' and i>=8:d*=1+.028*(i-7);U(26)
            bl.append(d)
    U(21,24,29)
    st=.9;U(30)                      # 첫 음 앞 고요
    bt=[st]
    for d in bl:bt.append(bt[-1]+d)
    hb=(NB-1)*4                      # 마지막 화음
    for i in range(hb,len(bt)):bt[i]+=.42
    U(27)
    def nm(bar):
        for f in reversed(form):
            if bar>=sec[f[0]]:return f[0]
    def tm(b):
        b=max(0,b);w=int(b+1e-6);f=b-w;w=min(w,len(bl)-1);s=sw[nm(w//4)]
        if abs(f-.5)<.02:f=s
        elif abs(f-.25)<.02:f=s*.52
        elif abs(f-.75)<.02:f=s+(1-s)*.5
        return bt[w]+f*(bt[w+1]-bt[w])
    # ── 연주자마다 다른 몸의 버릇: 앞 음에서 이어지는 어긋남
    ar={k:0. for k in'lcbdg'};mu={'l':.021,'c':.012,'b':-.007,'d':0.,'g':.016};sd={'l':.0085,'c':.007,'b':.0055,'d':.0035,'g':.008}
    def off(w,b):
        ar[w]=.72*ar[w]+R.gauss(0,.69*sd[w]);x=mu[w]+ar[w]
        if b%4==0 and int(b//4) in sec.values():x*=.25;U(36)
        U(35,{'l':31,'c':34,'b':32,'d':33,'g':31}[w]);return x
    P=[];BA=[];GT=[];DR=[];cc=[]        # (초, 음, 세기, 길이초)
    # ── 화음 표
    def ch_at(bar):
        for n,_,c,L,_,_ in form:
            if sec[n]<=bar<sec[n]+L:
                i=bar-sec[n]
                if n=='tag':return [[[2,'m9'],[7,'13']],[[4,'m7'],[9,'7b9']],[[2,'m9'],[7,'13']],[[4,'m7'],[9,'7b9']],[[2,'m9'],[1,'maj9']],[[0,'6/9']]][i]
                if n=='in':return tn['chA'][4+i]
                C=[list(x) for x in tn[c][i]]
                if n=='A2' and i==3 and C[-1][1]=='13' and len(C)==1:C=[C[0],[1,'13']];U(14)     # 반음 위에서 내려오는 화음
                if n in('A4','S') and i==1 and len(C)==1:C=[C[0],[3,'13']];U(15)                 # 다음 화음으로 미끄러지는 화음
                if n in('A1','A2','A3') and i==7:C=[[0,'maj9'],[2,'m9'],[7,'13']] if n!='A2' else [[0,'maj9'],[0,'13']];
                if [5,'m9'] in C or [10,'13'] in C:U(20)
                return C
    CH=[]
    for b in range(NB):
        C=ch_at(b);w=[4] if len(C)==1 else [2,2] if len(C)==2 else [2,1,1];z=b*4
        for c,l in zip(C,w):CH.append((z,l,c));z+=l
    U(13)
    def chord(b):
        for z,l,c in CH:
            if z<=b+1e-6<z+l:return z,l,c
        return CH[-1]
    # ── 가락
    def phrases(m):                  # 쉼표로 나눈 가락 묶음
        o=[[m[0]]]
        for x in m[1:]:
            if x[0]-(o[-1][-1][0]+o[-1][-1][2])>=.5:o.append([])
            o[-1].append(x)
        return o
    mel=[]                            # (박, 음, 길이, 악기, 절)
    def add(n,src,who,b0,cut=(0,99)):
        for b,p,l in src:
            if cut[0]<=b<cut[1]:mel.append([b0*4+b,key(p),l,who(b) if callable(who) else who,n])
    A=tn['A'];E2=tn['A_end'];top=max(p for _,p,_ in tn['B'])
    U(1,2)
    add('in',[x for x in A if x[0]>=16],'p',sec['in'],(16,32));
    for m in mel:m[0]-=16
    for n in('A1','A2','A3','A4'):
        src=[x for x in A if x[0]<28]+(E2 if n in('A2','A4') else [x for x in A if x[0]>=28])
        if n in('A2','A4'):          # 되풀이는 조금만 바꾼다
            s2=[];U(5)
            for i,(b,p,l) in enumerate(src):
                if l>=1.5 and i%3==0 and i+1<len(src) and src[i+1][1]!=p and b<26:
                    q=src[i+1][1];mid=(p+q)//2;s2+=[(b,p,l-.5),(b+l-.5,mid if mid%12 in(0,2,4,5,7,9,11) else mid+1,.5)]
                else:s2.append((b,p,l))
            src=s2
        w='p' if n!='A3' else (lambda b:'g' if b<14 else 'p')
        if n=='A3':U(82)
        add(n,src,w,sec[n])
    add('B',tn['B'],'g',sec['B']);add('S',tn['S'],'p',sec['S'])
    for i in range(3):               # 끝맺음 세 번
        q=[(0,76,1.5),(1.5,74,.5),(2,71,1.5)] if i<2 else [(0,76,1.5),(1.5,74,.5),(2,72,1.5)]
        add('tag',[(b+i*8,p-(2 if i==1 else 0) if i<2 else p,l) for b,p,l in q],'p' if i!=1 else 'g',sec['tag'])
    U(90,10)
    for b,p,l in tn.get('pick',[]):  # 첫 박보다 먼저 들어오는 음
        for n in('A1','A2','A4','A3'):mel.append([sec[n]*4+b,key(p),l,'p' if n!='A3' else 'g',n]);U(4)
    mel.sort(key=lambda x:x[0]);z=[]
    for m in mel:
        while z and z[-1][0]+.05>m[0]:z.pop()
        if z and z[-1][0]+z[-1][2]>m[0]:z[-1][2]=m[0]-z[-1][0]
        z.append(m)
    mel=z;hi=max(m[1] for m in mel);assert sum(m[1]==hi for m in mel)<=2,'가장 높은 음이 여러 번 나온다';U(6)
    ph=phrases([(m[0],m[1],m[2],i) for i,m in enumerate(mel)]);U(3)
    lv={f[0]:f[4] for f in form};busy=[];last=None
    for g in ph:
        n=len(g);pkx=max(range(n),key=lambda i:g[i][1])
        for i,(b,p,l,ix) in enumerate(g):
            who=mel[ix][3];sn=mel[ix][4];w='l' if who=='p' else 'g';t=tm(b)+off(w,b);arc=-6*((i-pkx)/max(n,3))**2*2.2;U(41)
            v=60+lv[sn]+arc+(p-key(72))*.55+R.gauss(0,2.6);U(42)
            if b%1>.3:v+=2.5;U(43)
            if last and last[0]==p:v+=R.choice([-7,6]);U(46)
            if i==n-1:v-=5
            if p==hi:v+=7;U(49)
            if sn=='tag':v-=4+3*((b-sec['tag']*4)//8);U(50)
            if abs(b%1-1/3)<.05 or abs(b%1-2/3)<.05:U(40)
            if i and i<n-1 and l<=.5 and g[i-1][2]<=.5:t-=.004*min(3,i%4);U(39)
            nx=g[i+1] if i+1<n else None;t1=tm(b+l)
            if nx and R.random()<.8:d=t1-t+.045;U(57)       # 이웃 음과 겹쳐 잇는다
            else:d=(t1-t)*(.6 if l<=.5 else .92)
            U(56)
            busy.append((b,b+l))
            if nx and i and abs(nx[1]-p)>=5 and (nx[1]-p)*(g[i+2][1]-nx[1] if i+2<n else -1)<0:U(7)
            if l>=1 and i and R.random()<.28 and sn not in('in',):   # 앞꾸밈음
                q=p-1 if R.random()<.6 else p+2;(P if who=='p' else GT).append((t-.062-R.random()*.02,q,v-16,.07));U(8)
            if sn in('S','A4') and l<=.5 and i%4==2 and R.random()<.6:v-=20;U(48)
            if who=='p':P.append((t,p,v,d))
            else:
                GT.append((t,p,v+10,d,'v' if l>=1 else ''));
                if last and abs(p-last[0])>=4 and R.random()<.45:DR.append((t-.075,'f',R.randint(26,40)));U(69)
            last=(p,b)
        z,cl,c=chord(g[-1][0]);
        if (g[-1][1]-sh-c[0])%12 not in T[c[1]]:U(9)
    for i in range(1,len(mel)):
        z,_,c=chord(mel[i-1][0])
        if (mel[i-1][1]-sh-c[0])%12 not in T[c[1]] and abs(mel[i][1]-mel[i-1][1])<=2:U(9)
    isbusy=lambda a,b:sum(max(0,min(b,y)-max(a,x)) for x,y in busy)/(b-a)
    melT=[(tm(b),tm(b+l)+.05,p) for b,p,l,_,_ in mel]
    def clean(ns,t,d):               # 가락과 반음으로 부딪히는 화음 음, 낮은 자리에서 뭉치는 음은 뺀다
        o=[n for n in ns if not any(abs(n-p) in(1,13) and min(t+d,b)-max(t,a)>.1 for a,b,p in melT)]
        return [n for i,n in enumerate(o) if not(i+1<len(o) and sorted(o)[min(i+1,len(o)-1)]-n==1 and n<54)] or ns[:1]
    # ── 왼손 화음과 발판
    lastv=[50,55,59,62];pat=None;ped=[]
    def voice(c,lo,hi_,wide=False,m=4):
        nonlocal lastv
        raw=[(K+c[0]+x)%12 for x in V[c[1]]];best=None
        for inv in range(4):
            for o in range(lo,lo+8,2):
                ns=[];n=o
                for pc in raw[inv:]+raw[:inv]:
                    while n%12!=pc:n+=1
                    ns.append(n);n+=1
                if wide:ns=sorted([ns[0],ns[2],ns[3],ns[1]+12])
                if ns[-1]>hi_ or min(b-a for a,b in zip(ns,ns[1:]))<1:continue
                cost=sum(abs(a-b) for a,b in zip(ns,lastv))+(4 if ns[1]-ns[0]==1 and ns[0]<52 else 0)+abs(sum(ns)/4-(lo+hi_)/2)*.6
                if best is None or cost<best[0]:best=(cost,ns)
        if not best:return voice(c,lo,hi_+5,False,m) if wide or hi_<75 else lastv
        lastv=best[1];U(11,12);return best[1][:]
    for z,l,c in CH:
        bar=int(z//4);sn=nm(bar);lead=[m[3] for m in mel if z<=m[0]<z+l];gl='g' in lead or sn=='B';base=43+lv[sn]*.7
        ml=min([m[1] for m in mel if z-.5<=m[0]<z+l and m[3]=='p']+[74])
        end=bar==NB-1
        if sn=='in' or end:
            vo=voice(c,47,max(62,ml-1),True) if end else voice(c,47,max(60,ml-1));U(16)
            t=tm(z)+off('c',z);hold=tm(z+l)-t if not end else 9
            root=36+(K+c[0])%12;vo=clean(vo,t,hold)
            if end:
                P.append((t-.03,root,40,hold))
                for i,n in enumerate(vo+[vo[-1]+7 if (vo[-1]+7-K)%12 in(0,2,4,7,9) else vo[-1]+5]):P.append((t+.06+.115*i+.012*i*i,n,39-i*1.3,hold));U(19)
            else:
                P.append((t-.02,root,base-3,hold))
                for i,n in enumerate(vo):P.append((t+.05*i+R.random()*.02,n,base-6+(4 if i==3 else 0),hold))
            ped.append((z,z+l,1.));continue
        vo=voice(c,50 if gl else 47,70 if gl else max(59,min(64,ml-1)),gl and R.random()<.35)
        if gl:U(16,87)
        bz=isbusy(z,z+l)
        cand=[[(0,l*.9)],[(0,.8),(1.5,l-1.6)] if l>2 else [(0,1.4)],[(.5,l-.9)],[(0,.45),(l-.5,.5)],[(1.5,l-1.6)] if l>2 else [(.5,.9)]]
        if sn=='S':cand=[[(.5,.5)],[(1.5,.5)] if l>2 else [(.5,.4)],[(l-.5,.5)],[(0,.5)],[]];U(84)
        elif bz>.75 and not gl:cand=[[(0,l*.9)],[(.5,l-.9)],[(l-.5,.5)]];U(83)
        if sn=='BS':cand=[[(0,.4)],[]]
        q=R.choice([x for x in cand if x!=pat] or cand);pat=q;U(79,88)
        for b,d in q:
            if l==1 and b>=1:continue
            t=tm(z+b)+off('c',z+b);U(38);v=base+R.gauss(0,3)+(2 if gl else 0);ns=vo[:]
            if R.random()<.22:ns=[vo[0],vo[-1]] if R.random()<.5 else vo[1:3];U(18)
            if b and l>=3 and R.random()<.3:   # 한 음만 움직인다
                j=len(ns)-1;m=ns[j]-(1 if (ns[j]-1-K)%12 in(0,2,4,5,7,9,11) else 2);ns[j]=m if m not in ns else ns[j];U(17)
            d1=max(.12,tm(z+b+max(.3,d))-t);ns=clean(ns,t,d1)
            for i,n in enumerate(ns):P.append((t+i*R.uniform(.003,.011),n,v+(5 if i==len(ns)-1 else -4 if 0<i else 0),d1*R.uniform(.92,1.03)));U(37,44,45)
        if sn not in('S','BS'):ped.append((z,z+l,1. if R.random()<.6 else .45))
        elif R.random()<.4:ped.append((z,z+l*.6,.45))
    U(54,55)
    # ── 베이스
    BAprev=None;q=len(CH)
    for i,(z,l,c) in enumerate(CH):
        bar=int(z//4);sn=nm(bar);root=28+(K+c[0]-4)%12;root+=12 if root<30 else 0
        nx=CH[i+1][2] if i+1<q else c;nr=28+(K+nx[0]-4)%12;nr+=12 if nr<30 else 0
        v=74+lv[sn]
        def bs(b,n,d,v,k=''):t=tm(b)+off('b',b);BA.append((t,n,v+R.gauss(0,3),max(.09,(tm(b+d)-t)*R.uniform(.9,.99)),k))
        if sn=='in' or (sn=='A1' and bar-sec['A1']<0):continue
        if bar==NB-1:bs(z,root,8,58,'s' if root>31 else '');continue
        if sn=='BS':continue
        if sn in('S','A4') and not (sn=='A4' and bar-sec['A4']>=4):
            tn_=[root]+[root+x for x in T[c[1]][1:]];w=[root]
            for k in range(1,int(l)):
                if k==int(l)-1:n=nr+(R.choice([-1,1]) if nr!=root else 7);U(62)
                else:n=min(tn_[1:],key=lambda x:abs(x-(w[-1]+(3 if k==1 else 2)))+R.random()*3)
                if abs(n-w[-1])>9:n+=12 if n<w[-1] else -12
                w.append(max(28,n))
            for k,n in enumerate(w):
                bs(z+k,n,.95,v+(2 if k%2 else 0),'s' if k==0 and BAprev and 2<abs(BAprev-n)<8 and R.random()<.2 else '');BAprev=n
                if R.random()<.14:t=tm(z+k+.5)+off('b',z+k+.5);BA.append((t,n if R.random()<.5 else n+7,44,.05,'x'));U(64)
            U(61)
        else:
            if l>=3:
                r=R.random()
                if r<.3:bs(z,root,3.7,v);U(65)
                elif r<.75:bs(z,root,1.9,v);bs(z+2,root+7 if root<36 else root-5,1.7,v-5)
                else:bs(z,root,1.4,v);bs(z+2,root+7 if root<36 else root-5,1.3,v-6);bs(z+3.5,nr+(1 if nr<=root else -1),.45,v-9);U(62)
            else:bs(z,root,l*.95,v,'s' if BAprev and 2<abs(BAprev-root)<8 and R.random()<.25 else '')
            BAprev=root
    # 베이스 혼자 노래하기: 주제를 낮게
    b0=sec['BS']*4;src=[x for x in A if x[0]<14];lo=min(p for _,p,_ in src)
    s0=next(o for o in range(-60,0,12) if key(lo)+o>=31)
    for i,(b,p,l) in enumerate(src):
        t=tm(b0+b)+off('b',b0+b)+.01;n=key(p)+s0;n-=12 if n>55 else 0;BA.append((t,n,80+R.gauss(0,4)+(3 if b%1 else 0),(tm(b0+b+l)-tm(b0+b))*.93,'s' if i and abs(p-src[i-1][1])>=3 and i%2 else 'v' if l>=1.5 else ''))
    U(85,63)
    # ── 기타: 피아노가 가락을 칠 때는 빈자리에서만 대답하고, 가끔 훑는다
    dn=True
    for z,l,c in CH:
        bar=int(z//4);sn=nm(bar)
        if sn in('in','A1','B','BS') or bar>=NB-2:continue
        if 'g' in [m[3] for m in mel if z<=m[0]<z+l]:continue
        gap=1-isbusy(z+l-1.5,z+l)
        if sn in('S','A4','A2') and R.random()<(.62 if sn=='A4' else .45):
            keep=lastv[:];vo=voice(c,55,72);lastv=keep;b=R.choice([0,1,1.5]) if l>2 else R.choice([0,.5]);t=tm(z+b)+off('g',z+b);sp=R.uniform(.006,.021);vo=clean(vo,t,tm(z+l)-t);ns=vo if dn else vo[::-1]
            for i,n in enumerate(ns):GT.append((t+i*sp,n,38+lv[sn]*.6+R.gauss(0,2.5)-i*.8,(tm(z+l)-t)*R.uniform(.35,.8),''))
            dn=not dn;U(66,67)
        elif gap>.8 and l>=2 and sn!='S':
            tt=sorted({n for n in range(key(67),key(80)) if (n-K-c[0])%12 in [x%12 for x in V[c[1]]]})
            if len(tt)>2:
                j=R.randrange(len(tt)-2);w=[tt[j+2],tt[j+1],tt[j]] if R.random()<.6 else [tt[j],tt[j+1],tt[j+2]]
                if len(clean(w,tm(z+l-1.5),tm(z+l)-tm(z+l-1.5)+.3))<3:continue
                for b,n,d in zip((l-1.5,l-1,l-.5),w,(.5,.5,.9)):t=tm(z+b)+off('g',z+b);GT.append((t,n,47+lv[sn]*.6+R.gauss(0,3),(tm(z+b+d)-t),'v' if d>.8 else ''))
                U(70)
    # ── 드럼: 솔
    prev=None;stop=sec['S']*4-1;swl=[]
    for bar in range(NB):
        sn=nm(bar);i=bar-sec[sn];z=bar*4;lvv=lv[sn]
        def dr(b,n,v,j=0):t=tm(b)+off('d',b)+j;DR.append((t,n,max(8,v+R.gauss(0,2.6))))
        if sn=='in' or (sn=='A1' and i<4) or sn=='BS' and i<3:U(78);continue
        if bar==NB-1:dr(z,49,34);U(80);continue
        swl.append((z,1. if sn not in('S',) else .55))
        ride=sn in('S','A4','B')
        for tr in range(9):
            pt=tuple(sorted({0,1,2,3}|({1.5} if R.random()<.72 else set())|({3.5} if R.random()<.72 else set())|({.5} if R.random()<.1 else set())))
            sr=tuple(b for b in(.5,1.5,2.5,3,3.5) if R.random()<.17)
            if (pt,sr)!=prev:break
        prev=(pt,sr)
        for b in pt:
            if z+b==stop:continue
            dr(z+b,51 if ride else 42,(36 if ride else 25)+lvv*.7+{0:0,1:5,2:-1,3:4}.get(b,-9));U(72)
        for b in(1,3):
            if z+b!=stop:dr(z+b,44,33+lvv*.4);U(73)
        for b in(0,2) if sn in('S','A4') else (0,):dr(z+b,35,27+lvv*.4);U(74)
        for b in sr:dr(z+b,38,17+lvv*.5);U(75)
        if i%8==7 and z+3!=stop:
            f=R.choice([[(2.5,38),(3,38),(3.5,38)],[(3,38),(3.33,38),(3.67,45)],[(2,38),(3,45),(3.5,41)],[(3.5,38)]])
            for k,(b,n) in enumerate(f):dr(z+b,n,30+k*4+lvv*.5)
            U(76)
        if i==0 and sn in('B','S','A4','A3'):dr(z,49 if sn!='A3' else 51,38+lvv*.6);U(77)
    # 모두 한 번 멈춤: 즉흥 앞 한 박
    ts,te=tm(stop)-.03,tm(stop+1)-.05
    BA=[(t,n,v,min(d,ts-t) if t<ts<t+d else d,k) for t,n,v,d,k in BA if not ts<=t<te];DR=[x for x in DR if not ts<=x[0]<te];pk2={m[0] for m in mel}
    P=[(t,n,v,min(d,ts-t+.02) if t<ts<t+d and n<key(60) else d) for t,n,v,d in P if not(ts<=t<te and n<key(58))];U(86)
    if tn.get('S'):pass
    # ═════ 소리 내기 ═════
    TL=bt[-1]+9.5;N=int(TL*SR);pn=np.zeros((N,2),'float32')
    fl={v:{keyof(f):f for f in glob.glob(f'{SP}piano-velocity{v}/**/*.ogg',recursive=True)} for v in LAY}
    rel={int(re.search(r'rel(\d+)',f)[1]):f for f in glob.glob(SP+'piano-release/**/*.ogg',recursive=True)}
    har={keyof(f):f for f in glob.glob(SP+'piano-harmonics/**/*.ogg',recursive=True)}
    pdD=sorted(glob.glob(SP+'piano-pedals/**/pedalD*.ogg',recursive=True));pdU=sorted(glob.glob(SP+'piano-pedals/**/pedalU*.ogg',recursive=True))
    pt=[(tm(a)+.075+R.random()*.03,tm(b)+.035+R.random()*.02,q) for a,b,q in ped]
    for a,b,q in pt:
        for f,t,g in((R.choice(pdD),a,.42),(R.choice(pdU),b,.36)):x=wav(f);mix(pn,x,0.,1.,int(t*SR),g*q,g*q,10**9,1.,10**9)
    U(52)
    P=[(max(.2,t),int(n),float(np.clip(v,16,100)),d) for t,n,v,d in P];P.sort();lastn={}
    for i,(t,n,v,d) in enumerate(P):
        l=v/8;lay=min(LAY,key=lambda x:abs(x-l-.5));ks=sorted(fl[lay],key=lambda k:abs(k-n));k=ks[1] if lastn.get(n)==ks[0] and abs(ks[1]-n)<=2 else ks[0];lastn[n]=k
        e=t+d;tau=.075+.09*(1-min(1,max(0,(n-36)/48)));
        for a,b,q in pt:
            if a<=e<b and t<b:
                if q>.9:e=b
                else:tau=.55
        off_=int((e-t)*SR);x=wav(fl[lay][k]);g=10**((v-(lay*8-4))*.045/2)*.9;pan=(n-62)/90;c=R.gauss(0,1.7)
        s0=0
        mix(pn,x,float(s0),2**((n-k)/12+c/1200),int(t*SR),g*(1-pan*.35),g*(1+pan*.35),off_,tau if n<89 else 3.,10**9)
        if n-20 in rel and n<89:
            r=wav(rel[n-20]);gg=.55*min(1,.35+v/100)*np.exp(-(e-t)/3.5);mix(pn,r,0.,1.,int(e*SR),gg,gg,10**9,1.,10**9)
        if n<60 and any(a<=t+.1<b and q>.9 for a,b,q in pt):
            hk=min(har,key=lambda k:abs(k-n));
            if abs(hk-n)<=3:h=wav(har[hk]);gg=.10*v/60;mix(pn,h,0.,2**((n-hk)/12),int((t+.05)*SR),gg,gg,int((e-t)*SR),.4,10**9);U(58)
    U(51,53,59,60)
    # 나머지 악기: 악기마다 따로 녹음하듯 낸다
    def fs(evs,prog,name,ch=0):
        mf=mido.MidiFile(ticks_per_beat=960);tr=mido.MidiTrack();mf.tracks.append(tr);tr.append(mido.MetaMessage('set_tempo',tempo=500000,time=0));tr.append(mido.Message('program_change',channel=ch,program=prog,time=0))
        tr.append(mido.Message('control_change',channel=ch,control=7,value=110,time=0));q=sorted(evs,key=lambda x:(x[0],x[1]));now=0
        for t,_,m in q:k=max(now,int(t*1920));tr.append(m.copy(time=k-now,channel=ch));now=k
        tr.append(mido.Message('control_change',channel=ch,control=7,value=110,time=max(0,int((TL-1)*1920)-now)));p=f'{out}/_{name}';mf.save(p+'.mid')
        subprocess.run(['fluidsynth','-ni','-g','0.8','-r',str(SR),'-R','0','-C','0','-O','float','-T','wav','-F',p+'.wav',SF,p+'.mid'],check=True,capture_output=True)
        x,_=sf.read(p+'.wav',dtype='float32',always_2d=True);os.remove(p+'.wav');os.remove(p+'.mid');y=np.zeros((N,2),'float32');n=min(N,len(x));y[:n]=x[:n];return y
    MM=mido.Message
    def notes(L,vib):
        o=[];L=sorted(L,key=lambda x:x[0]);c=0
        for i,x in enumerate(L):
            t,n,v,d=x[:4];k=x[4] if len(x)>4 else '';v=int(np.clip(v,8,112));t=max(.2,t)
            o+=[(t,2,MM('note_on',note=int(n),velocity=v)),(t+max(.04,d),0,MM('note_off',note=int(n)))]
            cents=R.gauss(0,2.2);pb=lambda c:MM('pitchwheel',pitch=int(np.clip(c/200*8192,-8192,8191)))
            if k=='s':
                for j in range(9):o.append((t-.002+j*.011,1,pb(-190*(1-j/8)**1.4+cents)))
            elif vib or i%3==0:o.append((t-.003,1,pb(cents)))
            if k=='v':
                f=R.uniform(4.6,5.5);U(68 if vib else 63)
                for j in range(int(max(0,d-.32)/.02)):o.append((t+.3+j*.02,1,pb(cents+min(1,j/22)*9*np.sin(j*.02*f*6.283))))
        return o
    bas=fs(notes(BA,False),32,'b');gtr=fs(notes(GT,True),LEAD[mood],'g')
    drm=fs([(max(.1,t),2,MM('note_on',note=n,velocity=int(np.clip(v,6,100)))) for t,n,v in DR if n!='f']+[(max(.1,t)+.3,0,MM('note_off',note=n)) for t,n,v in DR if n!='f'],40,'d',9)
    frt=fs([y for t,n,v in DR if n=='f' for y in((t,2,MM('note_on',note=R.randint(60,72),velocity=v)),(t+.12,0,MM('note_off',note=60)))],120,'f')
    # 솔로 북을 젓는 소리
    rg=np.random.default_rng(S['seed']);ns=rg.standard_normal(N).astype('float32');ns=sosfilt(butter(2,[1800,7200],'band',fs=SR,output='sos'),ns);env=np.zeros(N,'float32')
    for z,g in swl:
        for h in(0,2):
            a,m_,b=(int(tm(z+h+x)*SR) for x in(0,1,2));
            if z+h+1>=stop and z+h<=stop:b=int(ts*SR)
            for p,q,pw in((a,m_,1.),(m_,b,.72)):
                if q>p:u=np.linspace(0,1,q-p);env[p:q]=np.maximum(env[p:q],g*pw*(.35+.65*np.sin(np.pi*u)**1.3*(1-.3*u)))
    env=sosfilt(butter(1,18,'low',fs=SR,output='sos'),env);swh=(ns*env)[:,None]*np.array([.9,1.05],'float32')*.0125;U(71)
    # ── 한 방에 앉히기
    def eq(x,hp=None,lp=None,cut=None):
        if hp:x=sosfilt(butter(2,hp,'high',fs=SR,output='sos'),x,axis=0)
        if lp:x=sosfilt(butter(1,lp,'low',fs=SR,output='sos'),x,axis=0)
        if cut:f,g=cut;x=x-(1-10**(g/20))*sosfilt(butter(1,[f/1.4,f*1.4],'band',fs=SR,output='sos'),x,axis=0)
        return x.astype('float32')
    rms=lambda x:np.sqrt(np.mean(x[np.abs(x).max(1)>1e-4]**2)+1e-12);db=lambda d:10**(d/20)
    st_={'p':(eq(pn,45,None,(280,-2.5)),0,-20.),'b':(eq(bas,34,3800,(190,-2)),.04,-22.),'g':(eq(gtr+frt*.35,95,8500,(330,-2)),.3,-24.5),'d':(eq(drm+swh*(rms(drm)/.02 if rms(drm)>0 else 1),50,11500),-.26,-31.)}
    U(98,93)
    ln=int(1.35*SR);tt=np.arange(ln)/SR;ir=rg.standard_normal((ln,2))*np.exp(-6.9*tt/1.15)[:,None];lo_=sosfilt(butter(1,2600,'low',fs=SR,output='sos'),ir,axis=0);w=np.exp(-tt/.16)[:,None];ir=ir*w*.6+lo_*(1-w*.5)
    ir=sosfilt(butter(2,170,'high',fs=SR,output='sos'),ir,axis=0);ir[:int(.011*SR)]=0
    for ms,g in((7,.5),(11,.42),(17,.36),(23,.3),(31,.24)):ir[int(ms*48),0]+=g*7;ir[int((ms+1.7)*48),1]+=g*7
    ir/=np.sqrt((ir**2).sum(0));dry=np.zeros((N,2));wet=np.zeros((N,2));near=np.zeros((N,2))
    for k,(x,pan,lvl) in st_.items():
        x=x*(db(lvl)/rms(x));x=x+(x.mean(1,keepdims=True)-x)*.3 if k=='p' else x;x=np.stack([x[:,0]*(1-pan*.75),x[:,1]*(1+pan*.75)],1);sd_={'p':.20,'b':.09,'g':.27,'d':.30}[k];pre={'p':0,'b':140,'g':420,'d':800}[k]
        dry+=x;near+=np.roll(x.mean(1),300)[:,None]*.05;wet+=np.roll(x,pre,0)*sd_*2.1
    U(92,94)
    dry+=sosfilt(butter(1,[1700,7000],'band',fs=SR,output='sos'),dry,axis=0)*.32
    y=dry+sosfilt(butter(1,2800,'low',fs=SR,output='sos'),near,axis=0)
    for c in(0,1):y[:,c]+=fftconvolve(wet[:,c],ir[:,c])[:N]
    U(91)
    rm=np.cumsum(rg.standard_normal((N,2)),0);rm=sosfilt(butter(2,[70,900],'band',fs=SR,output='sos'),rm,axis=0);rm+=sosfilt(butter(1,5000,'low',fs=SR,output='sos'),rg.standard_normal((N,2)),axis=0)*rm.std()*.25;fe=np.minimum(1,np.arange(N)/SR/.7);y+=rm/rm.std()*db(-69)*fe[:,None];U(95)
    pkv=np.abs(y).max();y=y/pkv;y=np.tanh(y*1.35)/np.tanh(1.35);U(96)
    n_=np.arange(N);wob=(np.sin(n_/SR*2*np.pi*.55)*.00022/(2*np.pi*.55)+np.sin(n_/SR*2*np.pi*4.7+1)*.00006/(2*np.pi*4.7))*SR;y=np.stack([np.interp(n_+wob,n_,y[:,c]) for c in(0,1)],1);U(97)
    # 끝: 울림이 저절로 사라진 자리에서 자른다
    e=np.sqrt(np.convolve((y**2).mean(1),np.ones(9600)/9600,'same'));le=np.where(e>e.max()*db(-52))[0][-1];cut=min(N,max(le,int((bt[hb]+5)*SR))+int(.8*SR));y=y[:cut];f=int(1.6*SR);y[-f:]*=(np.cos(np.linspace(0,np.pi,f))*.5+.5)[:,None];U(100)
    base=f"{out}/{S['id']}";sf.write(base+'.raw.wav',y.astype('float32')*.7,SR,subtype='FLOAT')
    r=lambda *a:subprocess.run(a,check=True,capture_output=True,text=True)
    lu=subprocess.run(['ffmpeg','-i',base+'.raw.wav','-af','ebur128=peak=true','-f','null','-'],capture_output=True,text=True).stderr;I=float([x for x in lu.split('\n') if 'I:' in x][-1].split()[1])
    r('ffmpeg','-y','-i',base+'.raw.wav','-af',f'volume={-16-I:.2f}dB,alimiter=limit=0.82:attack=4:release=90:level=false','-ar','48000','-c:a','pcm_s24le',base+'.wav');U(99);os.remove(base+'.raw.wav')
    r('ffmpeg','-y','-i',base+'.wav','-c:a','aac','-b:a','160k','-movflags','+faststart','-metadata','title='+S['t'],'-metadata','artist=GIP AI MUSIC','-metadata','comment=AI-assisted music. Piano: Salamander Grand Piano V3 by Alexander Holm, CC BY 3.0',base+'.m4a')
    # 악보
    mf=mido.MidiFile(ticks_per_beat=960);q=[]
    for ch,L,pr in((0,P,0),(1,BA,32),(2,GT,LEAD[mood]),(9,[(t,n,v,.2) for t,n,v in DR if n!='f'],40)):
        tr=mido.MidiTrack();mf.tracks.append(tr);tr.append(MM('program_change',channel=ch,program=pr));ev=[]
        for x in L:ev+=[(max(0,x[0]),1,int(x[1]),int(np.clip(x[2],1,120))),(max(0,x[0])+x[3],0,int(x[1]),0)]
        now=0
        for t,k,n,v in sorted(ev):a=max(now,int(t*1920));tr.append(MM('note_on' if k else 'note_off',channel=ch,note=n,velocity=v,time=a-now));now=a
    mf.save(base+'.mid')
    e=subprocess.run(['ffmpeg','-i',base+'.wav','-af','ebur128=peak=true,silencedetect=n=-58dB:d=2.5','-f','null','-'],capture_output=True,text=True).stderr
    g=lambda k:float([x for x in e.split('\n') if k in x][-1].split()[1]);nn=[m[1] for m in mel];dur=len(y)/SR;miss=[f'{i} {M[i-1]}' for i in range(1,101) if i not in used]
    rep=max(len(list(k)) for _,k in __import__('itertools').groupby(nn))
    ck={'길이':[round(dur,1),120<=dur<=290],'크기':[g('I:'),-17.5<=g('I:')<=-14],'최고점':[g('Peak:'),g('Peak:')<=-1],'빈 소리':[e.count('silence_start'),e.count('silence_start')<=1],'크고 작은 차이':[g('LRA:'),3<=g('LRA:')<=16],'음 넓이':[max(nn)-min(nn),10<=max(nn)-min(nn)<=30],'같은 음 되풀이':[rep,rep<=4],'사람처럼 100가지':[100-len(miss),not miss]}
    json.dump(ck,open(base+'.check.json','w'),ensure_ascii=False);print(S['id'],S['t'],ck);miss and print('쓰지 않은 것',miss)
    return st_,[k for k,v in ck.items() if not v[1]]
if __name__=='__main__':
    setup();os.makedirs(sys.argv[2],exist_ok=True);_,bad=make(json.load(open(sys.argv[1],encoding='utf8')),sys.argv[2])
    if bad:sys.exit('통과하지 못함: '+', '.join(bad))
