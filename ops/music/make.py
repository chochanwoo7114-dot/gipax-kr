"""AI 음원 한 곡을 짓고 소리로 만든다. 새 전자음이 아니라 녹음한 악기 소리(FluidR3 GM, MIT)를 쓴다.
  python3 ops/music/make.py 곡.json 나갈폴더      → 곡.mid 곡.wav 곡.m4a 곡.check.json
곡.json = {"id":"2026-12-26","t":"제목","seed":숫자,"key":0~11,"bpm":66~96,"mood":"night|cafe|rain|walk|dawn","seedmel":[[박,음도,길이]…]}
seedmel 은 사람이 지은 주선율(0=으뜸음, 온음계 도수). 있으면 그 선율을 주제로 쓴다. 없으면 AI가 짓고 '사람이 지은 부분 없음'으로 적는다.
필요: apt install fluidsynth fluid-soundfont-gm, pip install mido numpy, ffmpeg"""
import json,sys,os,random,subprocess,math
import mido
SF='/usr/share/sounds/sf2/FluidR3_GM.sf2'
MOOD={'night':dict(lead=11,sw=.62,ch=[0,48],drum=1),'cafe':dict(lead=24,sw=.64,ch=[0,None],drum=1),'rain':dict(lead=0,sw=.58,ch=[0,48],drum=0),'walk':dict(lead=73,sw=.64,ch=[24,None],drum=1),'dawn':dict(lead=0,sw=.56,ch=[0,49],drum=0)}
# 화음: (뿌리 음도 반음, 종류) 한 마디에 하나나 둘
A=[[(2,'m9'),(7,'13')],[(0,'maj9')],[(9,'m9'),(2,'7b9')],[(7,'13')]]
P={'a1':[[(0,'maj9')],[(9,'m9')],[(2,'m9')],[(7,'13')],[(4,'m7')],[(9,'7b9')],[(2,'m9'),(7,'13')],[(0,'maj9')]],
'a2':[[(0,'maj9')],[(4,'m7'),(9,'7b9')],[(5,'maj9')],[(5,'m9'),(10,'13')],[(4,'m7')],[(9,'7b9')],[(2,'m9'),(7,'13')],[(0,'6/9')]],
'b1':[[(5,'maj9')],[(5,'m9'),(10,'13')],[(4,'m7')],[(9,'m9')],[(2,'m9')],[(11,'m7b5'),(4,'7b9')],[(9,'m9'),(2,'13')],[(7,'13')]],
'b2':[[(9,'m9')],[(2,'13')],[(7,'maj9')],[(4,'m7')],[(5,'maj9')],[(5,'m9')],[(4,'m7'),(9,'7b9')],[(2,'m9'),(7,'13')]]}
V={'maj9':[4,7,11,14],'m9':[3,7,10,14],'13':[4,10,14,21],'7b9':[4,10,13,19],'m7':[3,7,10,12],'6/9':[4,7,9,14],'m7b5':[3,6,10,15]}
T={'maj9':[0,4,7,11,14],'m9':[0,3,7,10,14],'13':[0,4,9,10,14],'7b9':[0,4,7,10],'m7':[0,3,7,10],'6/9':[0,4,7,9,14],'m7b5':[0,3,6,10]}
MAJ=[0,2,4,5,7,9,11]
def song(S):
    R=random.Random(S['seed']);M=MOOD[S['mood']];K=S['key'];TPB=480;bpm=S['bpm'];ev=[]   # ev=(tick,chan,note,vel,dur)
    sw=M['sw']
    def tk(bar,beat):
        w=int(beat);f=beat-w
        if abs(f-.5)<.01:f=sw
        return int((bar*4+w+f)*TPB)
    def put(ch,bar,beat,n,v,d,late=0,j=9):ev.append((max(0,tk(bar,beat)+late+R.randint(-j,j)),ch,n,max(12,min(112,int(v+R.gauss(0,3.5)))),max(60,int(d*TPB))))
    form=[('in','a1',4),('A','a1',8),('A2','a2',8),('B',R.choice(['b1','b2']),8),('S',R.choice(['a1','a2']),8),('A4','a2',8),('out','a1',4)]
    # 주제: 두 마디 동기 두 개
    def motif():
        rh=R.choice([[(0,1.5),(1.5,.5),(2,1),(3,1)],[(.5,.5),(1,1),(2,.5),(2.5,1.5)],[(0,1),(1,.5),(1.5,1.5),(3,1)],[(1,1),(2,.5),(2.5,.5),(3,1)],[(0,2),(2.5,.5),(3,1)]])
        x=R.choice([4,2,6]);o=[]
        for b,d in rh:o.append((b,x,d));x+=R.choice([-2,-1,-1,1,1,2]);x=max(0,min(9,x))
        return o
    hum=S.get('seedmel')
    if hum:
        th=[[(b-4*i,d,l) for b,d,l in hum if 4*i<=b<4*i+4] for i in range(max(1,int(max(b for b,_,_ in hum)//4)+1))]
    else:th=[motif(),motif()]
    base=60+K if K<7 else 48+K
    def deg(d):return base+12+12*(d//7)+MAJ[d%7]
    pcs=lambda c:{(K+c[0]+x)%12 for x in T[c[1]]}
    def snap(n,c):
        s=pcs(c);return min(range(n-2,n+3),key=lambda q:(q%12 not in s,abs(q-n)))
    bar=0;lastv=[64,67,71,74];mel=0;prev=base+16
    for name,pg,L in form:
        lv={'in':-16,'A':-4,'A2':0,'B':5,'A3':3,'S':2,'S2':7,'B2':8,'A4':0,'out':-14}[name]
        for i in range(L):
            C=P[pg][i] if name!='out' else [[(2,'m9'),(7,'13')],[(0,'maj9')],[(5,'maj9'),(5,'m9')],[(0,'6/9')]][i]
            end=name=='out' and i==3;step=4/len(C)
            for q,(r,t) in enumerate(C):
                b0=q*step;root=36+(K+r)%12;root=root+12 if root<40 else root
                # 화음: 가까운 자리로 옮긴다
                raw=[(K+r+x)%12 for x in V[t]];best=None
                for inv in range(4):
                    for o in(52,56,60):
                        ns=[];n=o
                        for pc in raw[inv:]+raw[:inv]:
                            while n%12!=pc:n+=1
                            ns.append(n);n+=1
                        if ns[-1]>79:continue
                        c=sum(abs(a-z) for a,z in zip(ns,lastv))+abs(sum(ns)/4-65)*1.5
                        if best is None or c<best[0]:best=(c,ns)
                vo=best[1];lastv=vo
                if end:
                    for z,n in enumerate(vo):put(1,bar,z*.14,n,50,6,j=2)
                    put(1,bar,.8,vo[-1]+12 if vo[-1]<78 else vo[-1],44,5);put(2,bar,0,root,62,6);continue
                hits=R.choice([[(0,1.8)],[(0,.9),(1.5,1.9)],[(.5,1.2),(2.5,1.1)],[(0,1.3),(2.5,.9)]]) if step==4 else R.choice([[(0,1.6)],[(0,.6),(1.5,.5)],[(.5,1.2)]])
                if name in('in','out'):hits=[(0,step*.95)]
                for b,d in hits:
                    for z,n in enumerate(vo):put(1,bar,b0+b,n,47+lv*.55+(3 if z==3 else 0),d,late=z*7)
                if M['ch'][1] and name in('B','A3','S2','B2','A4'):
                    for n in vo[:3]:put(3,bar,b0,n,30+lv*.5,step,j=3)
                # 베이스
                if name=='in':
                    put(2,bar,b0,root,50,step*.9)
                elif name in('S','S2','B2') and M['drum']:
                    w=[root]+[root+x for x in R.sample(T[t][1:4],min(3,len(T[t])-1))]
                    for z in range(int(step)):
                        n=w[z%len(w)];n=n-12 if n>55 else n
                        if z==step-1:n=root+R.choice([-1,1,7,-5])
                        put(2,bar,b0+z,max(28,n),62+lv*.4,.92)
                else:
                    put(2,bar,b0,root,60+lv*.4,step*.55);
                    if step==4:put(2,bar,2.5 if R.random()<.5 else 2,root+(7 if root<48 else -5),54+lv*.4,1.3)
            # 드럼: 솔 소리에 가까운 작은 소리
            if M['drum'] and name not in('in','out'):
                for b in(0,1,1.5,2,3,3.5):put(9,bar,b,51 if name in('S','S2','B2') else 42,(34 if b in(1,3) else 27)+lv*.3,.2,j=6)
                for b in(1,3):put(9,bar,b,44,34,.1);put(9,bar,b,37 if i%8!=7 else 38,20+lv*.3,.1)
                put(9,bar,0,35,30,.1)
                if i==7:
                    for b in(3,3.5):put(9,bar,b,38,26,.1)
            # 선율
            if name in('A','A2','A3','A4','B','B2'):
                if name[0]=='A':
                    m=th[(i//1)%len(th)];sh={0:0,1:0,2:1,3:1,4:2,5:-1,6:0,7:0}[i]
                    if i==7:m=[(0,0 if name in('A2','A4') else 4,2.5)];sh=0
                else:
                    m=[(b,x,d) for b,x,d in th[(i+1)%len(th)]] if i%2==0 else [(0,R.choice([5,7,8]),1.5),(2,R.choice([4,6]),1.6)];sh=3 if i<4 else 1
                    if i==7:m=[(0,4,3)];sh=0
                for z,(b,x,d) in enumerate(m):
                    c=C[min(len(C)-1,int(b//step))];n=deg(x+sh)
                    while n>base+27:n-=12
                    if b in(0,2) or d>=1:n=snap(n,c)
                    if abs(n-prev)>9:n+=12 if n<prev else -12
                    if n<base+7:n+=12
                    put(0,bar,b,n,70+lv+(4 if b in(0,2) else 0),d*.93,late=14);prev=n
                    if name in('A3','A4','B2') and d>=1.5 and R.random()<.35 and z<len(m)-1:put(0,bar,b+d-.5,n+R.choice([1,2]),52+lv,.3)
            if name in('S','S2'):
                if i%4!=3 or R.random()<.4:
                    b=R.choice([0,.5,1]);n=prev
                    while b<3.6:
                        c=C[min(len(C)-1,int(b//step))];d=R.choice([.5,.5,.5,1,1,1.5]);goal=base+19
                        up=1 if n<goal-4 else -1 if n>goal+7 else R.choice([1,1,-1,-1])
                        sc=sorted({(K+x)%12 for x in MAJ}|pcs(c));q=n+up
                        while q%12 not in sc:q+=up
                        if b==int(b):q=snap(q,c)
                        if R.random()<.12:q=snap(q+up*4,c)
                        n=q;put(0,bar,b,n,64+lv+(5 if b!=int(b) else 0),d*.9,late=12);b+=d
                        if R.random()<.16:b+=.5
                    prev=n
                else:put(0,bar,0,snap(prev,C[0]),60+lv,2.4)
            bar+=1
    mf=mido.MidiFile(ticks_per_beat=TPB);tr=mido.MidiTrack();mf.tracks.append(tr)
    tr.append(mido.MetaMessage('set_tempo',tempo=mido.bpm2tempo(bpm),time=0));tr.append(mido.MetaMessage('track_name',name=S['id'],time=0))
    pr={0:M['lead'],1:M['ch'][0],2:32,3:M['ch'][1] or 48};vol={0:104,1:84,2:96,3:44,9:66};pan={0:70,1:50,2:64,3:84,9:78};rv={0:58,1:46,2:14,3:80,9:34}
    q=[]
    for c in(0,1,2,3,9):
        if c!=9:tr.append(mido.Message('program_change',channel=c,program=pr[c]))
        else:tr.append(mido.Message('program_change',channel=9,program=40))
        for cc,v in((7,vol[c]),(10,pan[c]),(91,rv[c]),(93,0)):tr.append(mido.Message('control_change',channel=c,control=cc,value=v))
    for t,c,n,v,d in ev:q+=[(t,1,c,n,v),(t+d,0,c,n,0)]
    # 잔향 발판: 마디마다 새로 밟는다
    for b in range(bar):q+=[(tk(b,0)+30,2,1,64,90),(tk(b,3)+400,2,1,64,0)]
    # 끝에서 조금 느리게
    q.sort(key=lambda x:(x[0],x[1]));now=0;slow=[(tk(bar-2,z),bpm*(1-.045*(z+1))) for z in range(4)]+[(tk(bar-1,0),bpm*.72)]
    for t,k,c,n,v in q:
        while slow and slow[0][0]<=t:
            s=slow.pop(0);tr.append(mido.MetaMessage('set_tempo',tempo=mido.bpm2tempo(s[1]),time=max(0,s[0]-now)));now=max(now,s[0])
        dt=max(0,t-now);now=max(now,t)
        tr.append(mido.Message('control_change',channel=c,control=n,value=v,time=dt) if k==2 else mido.Message('note_on' if k else 'note_off',channel=c,note=n,velocity=v,time=dt))
    return mf,sorted(x for x in ev if x[1]==0)
def main(p,out):
    S=json.load(open(p,encoding='utf8'));os.makedirs(out,exist_ok=True);f=f"{out}/{S['id']}";mf,mel=song(S);mf.save(f+'.mid')
    r=lambda *a:subprocess.run(a,check=True,capture_output=True,text=True)
    r('fluidsynth','-ni','-g','0.7','-r','48000','-o','synth.reverb.room-size=0.62','-o','synth.reverb.damp=0.35','-o','synth.reverb.width=0.9','-o','synth.reverb.level=0.55','-o','synth.chorus.active=0','-O','float','-T','wav','-F',f+'.raw.wav',SF,f+'.mid')
    af='highpass=f=32,equalizer=f=260:t=q:w=1:g=-1.6,equalizer=f=3200:t=q:w=1.2:g=-1.2,equalizer=f=9500:t=h:w=.7:g=1.2,acompressor=threshold=-20dB:ratio=2:attack=25:release=220:makeup=2,silenceremove=start_periods=1:start_threshold=-55dB'
    r('ffmpeg','-y','-i',f+'.raw.wav','-af',af+',loudnorm=I=-15:TP=-1.5:LRA=9','-ar','48000',f+'.wav')
    dur=float(r('ffprobe','-v','error','-show_entries','format=duration','-of','csv=p=0',f+'.wav').stdout)
    r('ffmpeg','-y','-i',f+'.wav','-af',f'afade=t=out:st={dur-3:.2f}:d=3','-c:a','aac','-b:a','112k','-movflags','+faststart','-metadata','title='+S['t'],'-metadata','artist=GIP AI MUSIC','-metadata','comment=AI-assisted music',f+'.m4a');os.remove(f+'.raw.wav')
    e=subprocess.run(['ffmpeg','-i',f+'.wav','-af','ebur128=peak=true,silencedetect=n=-50dB:d=2','-f','null','-'],capture_output=True,text=True).stderr
    g=lambda k:float([x for x in e.split('\n') if k in x][-1].split()[1]);n=[x[2] for x in mel]
    ck={'길이':[round(dur,1),100<=dur<=260],'크기':[g('I:'),-17<=g('I:')<=-13],'최고점':[g('Peak:'),g('Peak:')<=-1],'빈 소리':[e.count('silence_start'),e.count('silence_start')<=1],'선율 음 수':[len(n),80<=len(n)<=400],'음 넓이':[max(n)-min(n),10<=max(n)-min(n)<=30],'같은 음 되풀이':[max(len(list(k)) for _,k in __import__('itertools').groupby(n)),max(len(list(k)) for _,k in __import__('itertools').groupby(n))<=5]}
    json.dump(ck,open(f+'.check.json','w'),ensure_ascii=False);print(S['id'],S['t'],ck);bad=[k for k,v in ck.items() if not v[1]]
    if bad:sys.exit('통과하지 못함: '+', '.join(bad))
if __name__=='__main__':main(*sys.argv[1:3])
