import subprocess,json,math,itertools
js='''require('./e.js');const fs=require('fs');const o={};for(const f of ['rcon','coatday','tilejoint','elecwork','pipeway','machcut','weldfab','moldshot','platecoat','bendpress']){TL.length=0;eval(fs.readFileSync('./'+f+'.js','utf8'));for(const t of TL){const r=TU.run(t,TU.def(t,'2026-12-30'));o[t.id]=[r.h,Object.fromEntries(r.r||[]),r.t||[]]}}console.log(JSON.stringify(o))'''
o=json.loads(subprocess.run(['node','-e',js],capture_output=True,text=True,cwd=''+__import__('os').path.dirname(__import__('os').path.abspath(__file__))+'').stdout)
import re
def num(s):return float(re.search(r'-?[\d,]+(\.\d+)?',s)[0].replace(',',''))
C=[];ck=lambda n,got,exp,tol=.02:C.append((n,num(got) if isinstance(got,str) else got,round(exp,3),abs((num(got) if isinstance(got,str) else got)-exp)<=max(abs(exp)*tol,.06)))
# 독립 셈
from math import *
L=[3450]*16+[1640]*28+[2280]*24+[5120]*6
ck('barcut 무게',o['barcut'][1]['쓰는 무게'],26*8*.995)
T,H=21,78;g=log(H/100)+17.27*T/(237.7+T);ck('dew',o['dewgo'][1]['이슬점'],237.7*g/(17.27-g),.03)
ck('cans',o['cans'][1]['필요한 무게'],180*1.0/.95/.85*1.3)
Q=180/60000;D=.0529;ck('pump hf',o['pumphead'][1]['관에서 잃는 높이'],10.67*84*Q**1.852/(100**1.852*D**4.8704))
f=.0
ck('pump kW',o['pumphead'][1]['펌프 축에 드는 힘'],9.80665*Q*num(o['pumphead'][0])/.55)
# 얼기: 시간 적분
di,de=27.6e-3,34e-3;t=.025;R=log((de/2+t)/(de/2))/(2*pi*.036)+1/(12*2*pi*(de/2+t));A=pi*di*di/4;m=A*1000*4186+2.43*470;Tw=10.;s=0
while Tw>0:Tw-=(Tw+12)/R/m;s+=1
ck('freeze',o['freeze'][0],s/3600,.03)
# 결로: 25mm
b=.0605/2+.025;R=log(b/(.0605/2))/(2*pi*.036)+1/(8*2*pi*b);q=23/R;ck('sweat',o['sweat'][2][4][1],30-q/(8*2*pi*b))
ro=lambda x:{10:999.70,80:971.80}[x];ck('exptank',o['exptank'][1]['늘어나는 물'],400*(ro(10)/ro(80)-1));ck('exptank V',o['exptank'][1]['필요한 크기'],400*(ro(10)/ro(80)-1)/(1-201.325/371.325))
ck('airtest',o['airtest'][1]['새지 않았다면 나올 압력'],601.325*285.15/295.15-101.325)
# 공구 수명 수치 최소
n=log(240/180)/log(42/14);CC=180*42**n;best=min((( (3.2*180/V)*700+(3.2*180/V)/((CC/V)**(1/n))*(6500+2800)),V) for V in [x/10 for x in range(1000,4000)]);ck('toollife V',o['toollife'][0],best[1],.01);ck('toollife 원',o['toollife'][1]['그때 개당'],best[0])
CET=.16+.142+.005+.00125;ck('preheat',90,697*CET+160*tanh(30/35)+62*5**.35+(53*CET-32)*1.2-328,.06)
w=[3200,2600,3500,2800,4000,1100,900,6400,2100];bb=1e9
for a in itertools.product(range(3),repeat=9):
    S=[0]*3
    for x,k in zip(w,a):S[k]+=x
    bb=min(bb,max(S)-min(S))
ck('phase 최적',o['phase'][0],bb/(sum(w)/3)*100)
ck('plate',o['platetime'][0],8e-4*7.14/(65.38/(2*96485)*.025*.9)/60)
K=1000
lo,hi=1,1000
for _ in range(99):
    x=(lo+hi)/2
    if 1+x+x*x<K:lo=x
    else:hi=x
ck('rinse2',o['rinse'][2][2][1],3*lo);ck('rinse1',o['rinse'][2][1][1],3*999)
ck('coil',o['coil'][0],sum(2*pi*(254+1.2*(i+.5)) for i in range(int(296/1.2)))/1000*.97)
ck('flat',o['flat'][0],(50-4)+(120-8)+(50-4)+2*(pi/2)*(2+.325*2))
ck('tonnage',o['tonnage'][0].split('에 ')[1],1.42*410*9*2000/24/9806.65,.02)
ck('cooling',o['cooling'][0],2.8**2/(pi**2*.09)*log(4/pi*(240-60)/(90-60)))
ck('order n',o['order'][0],8)
ck('vdrop',o['vdrop'][1]['떨어지는 전압'],42*65*.0178/10)
ck('pull',o['pull'][1]['견디는 힘'],70*285/9.80665)
ck('pf',o['pf'][0],80*(tan(acos(.78))-tan(acos(.95))))
ck('fall',o['bathfall'][0],hypot(1600,1200)/50)
ck('offset',o['offset'][1]['가운데에서 가운데까지'],hypot(380,220)*sqrt(2))
ck('expand',o['expand'][0],11.7e-6*24000*65)
ck('blank',o['blankd'][0],sqrt(2500+200*74))
ck('grout',o['grout'][1]['1㎡에'],(1/.303**2)*0+ (2*300*3*8*1.7)/(300*300)*1,.05)
for c in C:print('OK ' if c[3] else 'XX ',c[0],c[1],c[2])
