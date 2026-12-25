"""하루 한 곡. python3 ops/music/day.py 날짜 '제목들.json'  (songs.json 에 더하고 소리, 화면, 영상을 만든다)
제목들.json = {"L":{15개 말 제목},"mood":"rain","by":0,"seedmel":[...] (있을 때만)}   by: 0 사람이 지은 부분 없음, 1 주선율을 사람이 지음, 2 노랫말을 사람이 지음, 3 둘 다"""
import json,sys,os,subprocess,random;H=os.path.dirname(os.path.abspath(__file__));sys.path.insert(0,H);from cover import svg
R=os.path.dirname(os.path.dirname(H));p=H+'/songs.json';L=json.load(open(p,encoding='utf8'));d=sys.argv[1];W='/home/claude/mus'
old=next((s for s in L if s['id']==d),None)
if len(sys.argv)>2:
    x=json.load(open(sys.argv[2],encoding='utf8'));assert not old,'그날 곡이 이미 있습니다'
    names={v for s in L for v in s['L'].values()};assert not names&set(x['L'].values()),'이미 쓴 제목입니다'
    r=random.Random(d);last=sorted(L,key=lambda s:s['id'])[-1];keys=[k for k in range(12) if k!=last['key']]
    old={'id':d,'t':x['L']['ko'],'seed':int(d.replace('-','')),'key':r.choice(keys),'bpm':r.randint(66,84),'mood':x['mood'],'by':x.get('by',0),'L':x['L']}
    if x.get('seedmel'):old['seedmel']=x['seedmel']
    L.append(old)
os.makedirs(W,exist_ok=True);json.dump(old,open(f'{W}/{d}.json','w'),ensure_ascii=False)
for t in range(6):
    if subprocess.run([sys.executable,H+'/make.py',f'{W}/{d}.json',W]).returncode==0:break
    old['seed']+=100003;json.dump(old,open(f'{W}/{d}.json','w'),ensure_ascii=False)
else:sys.exit('여섯 번 모두 통과하지 못했습니다')
old['dur']=round(json.load(open(f'{W}/{d}.check.json'))['길이'][0]);os.makedirs(R+'/music',exist_ok=True)
subprocess.run(['cp',f'{W}/{d}.m4a',R+'/music/'],check=True);os.makedirs(H+'/score',exist_ok=True);subprocess.run(['cp',f'{W}/{d}.mid',H+'/score/'],check=True)
json.dump(L,open(p,'w',encoding='utf8'),ensure_ascii=False,indent=0);subprocess.run([sys.executable,H+'/build.py'],check=True)
from playwright.sync_api import sync_playwright
with sync_playwright() as q:
    b=q.chromium.launch();g=b.new_page(viewport=dict(width=1280,height=720),device_scale_factor=1.5);g.set_content('<style>*{margin:0}svg{display:block;width:1280px;height:720px}</style>'+svg(old));g.screenshot(path=f'{W}/{d}.png')
    g=b.new_page(viewport=dict(width=1280,height=720));g.set_content('<style>*{margin:0}svg{display:block;width:1280px;height:720px}</style>'+svg(old));g.screenshot(path=R+'/music/og.jpg',type='jpeg',quality=86);b.close()
subprocess.run(['ffmpeg','-v','error','-y','-loop','1','-framerate','2','-i',f'{W}/{d}.png','-i',f'{W}/{d}.m4a','-c:v','libx264','-tune','stillimage','-crf','20','-r','30','-pix_fmt','yuv420p','-c:a','copy','-shortest','-movflags','+faststart',f'{W}/{d}.mp4'],check=True)
print('끝',f'{W}/{d}.mp4',os.path.getsize(f'{W}/{d}.mp4')//1024,'KB')
