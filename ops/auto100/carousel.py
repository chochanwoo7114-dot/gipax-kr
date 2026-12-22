# 사진 캐러셀(영상 없이) 생성기 — 1080x1350, 표지→정보 4장→보내기·링크
import json,sys
from PIL import Image, ImageDraw, ImageFont
B="/usr/share/fonts/opentype/noto/NotoSansCJK-Bold.ttc"; R="/usr/share/fonts/opentype/noto/NotoSansCJK-Regular.ttc"
F=lambda p,s: ImageFont.truetype(p,s,index=1)
def wrap(d,t,f,w):
    out=[]
    for para in t.split("\n"):
        line=""
        for wd in para.split(" "):
            cand=(line+" "+wd).strip()
            if line and d.textlength(cand,font=f)>w: out.append(line); line=wd
            else: line=cand
        out.append(line)
    return out
def make(spec,outdir):
    c=tuple(spec["color"]); n=len(spec["slides"])
    for i,s in enumerate(spec["slides"],1):
        im=Image.new("RGB",(1080,1350),(250,248,244) if i not in (1,n) else c); d=ImageDraw.Draw(im)
        fg=(25,25,30) if i not in (1,n) else (255,255,255)
        d.text((80,70),f"{spec['brand']}  {i}/{n}",font=F(B,30),fill=fg if i in(1,n) else c)
        y=420 if i in (1,n) else 380
        if i not in (1,n):
            d.text((80,y-20),s.get("no",""),font=F(B,120),fill=c); y+=150
        for ln in wrap(d,s["h"],F(B,78),920): d.text((80,y),ln,font=F(B,78),fill=fg); y+=100
        y+=30
        for ln in wrap(d,s.get("b",""),F(R,42),920): d.text((80,y),ln,font=F(R,42),fill=fg); y+=62
        d.text((80,1260),spec["foot"],font=F(R,26),fill=fg if i in(1,n) else (120,120,125))
        im.save(f"{outdir}/{i:02d}.jpg",quality=88)
if __name__=="__main__": make(json.load(open(sys.argv[1])),sys.argv[2])
