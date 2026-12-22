import os,subprocess,sys
from PIL import Image,ImageDraw,ImageFont
sys.path.insert(0,'.');from campw import C
FB='/usr/share/fonts/opentype/noto/NotoSansCJK-Black.ttc';FR='/usr/share/fonts/opentype/noto/NotoSansCJK-Bold.ttc'
OUT='/home/claude/gipax-kr/img/sns/sapp';os.makedirs(OUT,exist_ok=True)
EMO={'🔥':'','💰':'','📸':'','🎤':'','📅':'','🤝':''}
def clean(t):
  for k in EMO:t=t.replace(k,'').strip()
  return t
def F(p,s):return ImageFont.truetype(p,s,index=0 if 'Black' in p else 1)  # KR? check
def font(p,s):
  for i in range(10):
    try:
      f=ImageFont.truetype(p,s,index=i)
      if 'KR' in f.getname()[0] or 'Korean' in f.getname()[0]:return f
    except Exception:break
  return ImageFont.truetype(p,s)
def wrap(d,txt,f,maxw):
  out=[]
  for para in txt.split('\n'):
    line=''
    toks=para.split(' ') if ' ' in para and not any('\u3040'<=c<='\u9fff' for c in para) else list(para)
    sep=' ' if len(toks)>1 and len(toks[0])>1 else ''
    for ch in toks:
      ch=(sep+ch) if (line and sep) else ch
      if d.textlength(line+ch,font=f)>maxw and line:out.append(line);line=ch.strip()
      else:line+=ch
    out.append(line)
  return out
def bg(W,H):
  im=Image.new('RGB',(W,H),'#0b3d2e');d=ImageDraw.Draw(im)
  for y in range(H):
    t=y/H;d.line([(0,y),(W,y)],fill=(int(11+9*t),int(61+22*t),int(46+(45-46)*t)))
  return im,ImageDraw.Draw(im)
def mark(d,W,H):
  fm=font(FB,34);tw=d.textlength('GIP Super App',font=fm);d.rounded_rectangle([60,60,100+tw,130],18,fill='#fbbf24');d.text((80+tw/2,95),'GIP Super App',font=fm,fill='#0b3d2e',anchor='mm')
  d.text((W/2,H-110),'www.gipax.kr/app',font=font(FB,48),fill='#fbbf24',anchor='mm')
  d.text((W/2,H-55),'GIP-QUANTUM · Assembly Daily News · Seoul',font=font(FR,30),fill='#d1fae5',anchor='mm')
def thumb(hook,W,H,path):
  im,d=bg(W,H);mark(d,W,H)
  f=font(FB,120 if H>1500 else 96);ls=wrap(d,hook,f,W-140);lh=f.size*1.25;y0=H/2-len(ls)*lh/2
  for i,l in enumerate(ls):d.text((W/2,y0+i*lh),l,font=f,fill='#ffffff' if i<len(ls)-1 else '#fbbf24',anchor='mm')
  im.save(path,quality=92)
def scene(t,b,W,H,path,k):
  im,d=bg(W,H);mark(d,W,H)
  ft=104
  while d.textlength(clean(t),font=font(FB,ft))>W-120 and ft>56:ft-=4
  d.text((W/2,H*0.36),clean(t),font=font(FB,ft),fill='#fbbf24',anchor='mm')
  f=font(FR,66);ls=wrap(d,b,f,W-160)
  for i,l in enumerate(ls):d.text((W/2,H*0.50+i*96),l,font=f,fill='#ffffff',anchor='mm')
  d.text((W/2,H*0.78),'●'*k+'○'*(3-k),font=font(FR,40),fill='#d1fae5',anchor='mm')
  im.save(path)
for s,hook,sc,url,cap,tags,endt,_ in C:
  W,H=1080,1920;tmp=f'/tmp/mk_{s}';os.makedirs(tmp,exist_ok=True)
  thumb(hook,W,H,f'{tmp}/0.png');thumb(hook,1080,1350,f'{OUT}/{s}-ig.jpg');thumb(hook,1080,1920,f'{OUT}/{s}-cover.jpg')
  for i,(t,b) in enumerate(sc,1):scene(t,b,W,H,f'{tmp}/{i}.png',i)
  # 엔딩
  im,d=bg(W,H);mark(d,W,H);d.text((W/2,H*0.40),endt,font=font(FB,80),fill='#fff',anchor='mm');d.text((W/2,H*0.52),url.replace('https://',''),font=font(FB,58),fill='#fbbf24',anchor='mm');d.text((W/2,H*0.62),'thedailymoney.com',font=font(FR,44),fill='#d1fae5',anchor='mm');im.save(f'{tmp}/4.png')
  dur=[2.5,4,4,4,3.5];inp=[];
  for i,dd in enumerate(dur):inp+=['-loop','1','-t',str(dd),'-i',f'{tmp}/{i}.png']
  fc='';prev='0:v';off=0
  for i in range(1,5):
    off+=dur[i-1]-0.5;o=f'v{i}';fc+=f'[{prev}][{i}:v]xfade=transition=fade:duration=0.5:offset={off}[{o}];';prev=o
  fc+=f'[{prev}]format=yuv420p[vo]'
  total=sum(dur)-0.5*4
  subprocess.run(['ffmpeg','-y','-loglevel','error',*inp,'-f','lavfi','-t',str(total),'-i','anullsrc=r=44100:cl=stereo','-filter_complex',fc,'-map','[vo]','-map','5:a','-c:v','libx264','-preset','veryfast','-crf','23','-r','30','-c:a','aac','-shortest','-movflags','+faststart',f'{OUT}/{s}.mp4'],check=True)
  print(s,total)
