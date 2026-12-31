"""original-pro.png 의 네이비, 파랑, 하늘 세 색을 따로 떼어 선으로 옮긴다. 결과는 pro.json"""
import numpy as np,vtracer,re,json
from PIL import Image
im=Image.open('original-pro.png').convert('RGBA');bg=Image.new('RGBA',im.size,'white');bg.alpha_composite(im);bg=bg.convert('RGB').resize((4096,4096),3);a=np.array(bg).astype(int)
P={'n':(11,26,44),'b':(36,95,230),'c':(17,161,228),'w':(255,255,255)};K=list(P);q=np.stack([np.abs(a-P[k]).sum(2) for k in K]).argmin(0)
# 가장자리의 섞인 색이 다른 색 조각으로 남지 않게 작은 조각은 버린다
out={}
for i,k in enumerate(K[:3]):
    for part,(y0,y1) in {'m':(0,2860),'w':(2860,4096)}.items():
        z=np.full(q.shape,255,np.uint8);z[y0:y1][q[y0:y1]==i]=0
        if (z==0).sum()<9000:continue
        z=z if part=='w' else z
        Image.fromarray(z).convert('RGB').save('/tmp/z.png')
        c=vtracer.Config(clustering='binary',mode='spline',filter_speckle=60,corner_threshold=50,length_threshold=8.0,path_precision=0)
        vtracer.convert_file('/tmp/z.png','/tmp/z.svg',c);s=open('/tmp/z.svg').read();L=re.findall(r'<path[^>]*>',s);r=[]
        for p in L:
            t=re.search(r'translate\(([-\d.]+)[ ,]+([-\d.]+)\)',p);r.append([re.search(r' d="([^"]+)"',p).group(1),t.groups() if t else ('0','0'),re.search(r'fill="([^"]+)"',p).group(1)])
        out[k+part]=r;print(k,part,[(len(x[0]),x[2]) for x in r])
json.dump(out,open('pro.json','w'))
