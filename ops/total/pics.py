"""대표 홈에 쓰는 그림을 가볍게 만든다: 인사 사진 24장, 표지, 홈 30곳 마크. 책이나 홈 30곳이 바뀌면 다시 돌린다. python3 ops/total/pics.py"""
import os,sys;sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
import more,glob
from PIL import Image
R=more.R;O=R+'/total/p';os.makedirs(O,exist_ok=True)
for f in glob.glob(R+'/global/v/*.jpg'):Image.open(f).convert('RGB').resize((384,400),Image.LANCZOS).save(O+'/v-'+os.path.basename(f)[:-4]+'.webp',quality=72,method=6)
for b in more.books():
    if b[4]:Image.open(R+b[4]).convert('RGB').resize((364,543),Image.LANCZOS).save(O+'/b-'+b[4].split('cover-')[1][:-4]+'.webp',quality=76,method=6)
m=Image.open(R+'/200/marks.webp').convert('RGBA');z=Image.new('RGBA',(960,288))
for i,h in enumerate(more.homes()):
    k=h[2]-1;z.paste(m.crop((k%15*96,k//15*96,k%15*96+96,k//15*96+96)),(i%10*96,i//10*96))
z.save(O+'/marks30.webp',quality=82,method=6)
