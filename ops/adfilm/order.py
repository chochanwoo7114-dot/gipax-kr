"""주문받은 쇼츠 만들기. python3 ops/adfilm/order.py 주문.json 나올폴더 [몇 편만]
주문.json: {n:30, start:"2027-01-05", structure:-1, items:[{photo:"사진.jpg", cat:1, name:"", pts:["","",""], price:"", cta:"", brand:""}, ...]}  제품이 여럿이면 편수를 고르게 나눈다.
손님 자료와 결과물은 저장소에 두지 않는다. 화면(adfilm/shorts)과 같은 그림을 쓰고, 소리는 aac 로 바꿔 드린다"""
import sys,os,json,base64,subprocess,threading,http.server,functools,datetime
from playwright.sync_api import sync_playwright
R=os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))));src,out=sys.argv[1:3];cap=int(sys.argv[3]) if len(sys.argv)>3 else 999
o=json.load(open(src,encoding='utf8'));os.makedirs(out,exist_ok=True);n=o['n'];I=o['items'];assert n in(1,3,10,20,30) and 1<=len(I)<=5
class Q(http.server.SimpleHTTPRequestHandler):
    def log_message(self,*a):pass
S=http.server.ThreadingHTTPServer(('127.0.0.1',0),functools.partial(Q,directory=R));threading.Thread(target=S.serve_forever,daemon=True).start()
rows=[];done=0
with sync_playwright() as p:
    b=p.chromium.launch();g=b.new_page(viewport=dict(width=1280,height=900));day=0;days=None
    for k,x in enumerate(I):
        m=n//len(I)+(k<n%len(I));g.goto(f'http://127.0.0.1:{S.server_port}/adfilm/shorts/');g.wait_for_function('window.SHM&&document.fonts.status==="loaded"');ph=os.path.join(os.path.dirname(os.path.abspath(src)),x['photo'])
        g.set_input_files('#ph',ph);g.wait_for_timeout(900)
        g.evaluate("""([x,s,n,st])=>{document.getElementById('ct').value=x.cat;SHM.set({nm:x.name,p1:x.pts[0]||'',p2:x.pts[1]||'',p3:x.pts[2]||'',pc:x.price||'',ca:x.cta||'',bdn:x.brand||'',sd:s});document.getElementById('sk').value=st??-1;document.querySelector('[name=n][value="'+(n<=10&&n!==1?(n===3?10:n):n)+'"]').checked=true;SHM.build()}""",[x,o['start'],n,o.get('structure',-1)])
        if days is None:days=g.evaluate("SHM.plan().map(p=>{const d=p.d;return d.getFullYear()+'-'+String(d.getMonth()+1).padStart(2,'0')+'-'+String(d.getDate()).padStart(2,'0')})")
        for i in range(m):
            t=g.evaluate("i=>{const p=SHM.plan()[i];return[p.type,p.title,p.text]}",i);d=days[day];day+=1;f=f"{day:02d}_{d}.mp4";rows.append([day,d,f,*t,'','',''])
            if done>=cap:continue
            v=g.evaluate("""async i=>{const b=await SHM.render(SHM.plan()[i]),u=new Uint8Array(await b.arrayBuffer());let s='';for(let i=0;i<u.length;i+=8192)s+=String.fromCharCode(...u.subarray(i,i+8192));return btoa(s)}""",i);t0=os.path.join(out,'_'+f);open(t0,'wb').write(base64.b64decode(v))
            subprocess.run(['ffmpeg','-v','error','-y','-i',t0,'-c:v','copy','-c:a','aac','-b:a','160k','-movflags','+faststart',os.path.join(out,f)],check=True);os.remove(t0)
            q=json.loads(subprocess.check_output(['ffprobe','-v','error','-show_streams','-of','json',os.path.join(out,f)]))['streams'];assert {s['codec_name'] for s in q}=={'h264','aac'} and (q[0]['width'],q[0]['height'])==(1080,1920) and abs(float(q[0]['duration'])-15)<.1,(f,q)
            done+=1;print(f,flush=True)
import csv
with open(os.path.join(out,'게시표.csv'),'w',encoding='utf-8-sig',newline='') as h:csv.writer(h).writerows([['편','올릴 날','파일','광고 구조','제목','올릴 글','올린 곳','본 사람','문의'],*rows])
print('만든 영상',done,'게시표',len(rows))
