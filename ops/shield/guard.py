#!/usr/bin/env python3
"""홈과 앱 전체 방어(2027-01-03 대표 지시: 해킹 방지 프로그램으로 늘 방어). 저장소를 모두 받아(../ 또는 인자 폴더) 세 가지를 본다. 세 시간마다 shield.yml 이 돌린다.
1 모르는 곳의 프로그램, 창, 보내기, 옮겨 가기가 화면에 심겼나(hosts.txt 에 없는 곳)와 숨긴 코드  2 실제로 열리는 화면이 저장소와 같은가(홈 첫 화면 모두와 그때그때 고른 120장)  3 도메인의 보안 인증서가 곧 끝나나
python3 ops/shield/guard.py [저장소들이 든 폴더] [--live]"""
import os,re,sys,subprocess,random,hashlib,time,urllib.request,urllib.parse,ssl,socket,datetime
H=os.path.dirname(os.path.abspath(__file__));HOST={l.split('|')[0] for l in open(H+'/hosts.txt',encoding='utf8') if l.strip() and l[0]!='#'}
RX=[('프로그램',r'<script[^>]+?src\s*=\s*["\']?\s*(?:https?:)?//([^/"\'\s>?#:]+)'),('프로그램',r'\.src\s*=\s*["\'`](?:https?:)?//([^/"\'`\s?#:]+)'),('창',r'<(?:iframe|embed|object)[^>]+?(?:src|data)\s*=\s*["\']?(?:https?:)?//([^/"\'\s>?#:]+)'),('보내기',r'<form[^>]+?action\s*=\s*["\']?(?:https?:)?//([^/"\'\s>?#:]+)'),('보내기',r'(?:fetch|sendBeacon|WebSocket|EventSource|importScripts|import)\s*\(\s*["\'`](?:https?:|wss?:)?//([^/"\'`\s?#:]+)'),('옮겨 가기',r'http-equiv\s*=\s*["\']?refresh[^>]+?url\s*=\s*["\']?(?:https?:)?//([^/"\'\s>?#:]+)')]
HID=[('숨긴 코드',r'(?:eval|Function)\s*\(\s*(?:atob|unescape|decodeURIComponent|String\.fromCharCode)'),('숨긴 코드',r'document\.write\s*\(\s*(?:atob|unescape|String\.fromCharCode)'),('숨긴 코드',r'fromCharCode\(\s*(?:0x[\da-f]+|\d+)(?:\s*,\s*(?:0x[\da-f]+|\d+)){15}'),('숨긴 코드',r'(?:\\x[\da-f]{2}){40}'),('채굴 프로그램',r'coinhive|cryptonight|coin-hive|webminerpool'),('도박이나 가짜 약 글',r'(?:먹튀검증|카지노사이트|토토사이트|비아그라 ?구매)')]
def find(t):
    """글 하나에서 모르는 곳과 숨긴 코드를 찾는다. 올리기 전 문도 이것을 쓴다"""
    o=[]
    for k,r in RX:
        for h in re.findall(r,t,re.I):
            h=h.lower().rstrip('.')
            if h not in HOST and not re.search(r'[$+{]',h):o.append(f'{k} {h}')
    return sorted(set(o+[k for k,r in HID if re.search(r,t,re.I)]))
def main():
    B=os.path.abspath(next((a for a in sys.argv[1:] if a[0]!='-'),H+'/../../..'));bad=[];n=0;pool=[];ho=[]
    rs=[r for r in sorted(os.listdir(B)) if os.path.isdir(f'{B}/{r}/.git')]
    for r in rs:
        p=f'{B}/{r}';L=[f for f in subprocess.run(['git','-C',p,'ls-files','-z'],capture_output=True,text=True).stdout.split('\0') if f.endswith(('.html','.htm','.js','.mjs','.svg')) and not f.startswith(('ops/','.')) and os.path.isfile(p+'/'+f)]
        for f in L:
            n+=1
            for x in find(open(p+'/'+f,encoding='utf8',errors='ignore').read()):bad.append(f'{x}: {r}/{f}')
        c=p+'/CNAME'
        if os.path.isfile(c):
            d=open(c).read().strip();ho.append((d,r));pool+=[(d,r,f) for f in L if f.endswith(('.html','.js')) and not re.search(r'[^\w./-]',f)]
    print('저장소',len(rs),'화면과 프로그램',n,'틀림',len(bad))
    if '--live' in sys.argv:
        h=lambda b:hashlib.sha256(b).hexdigest()
        def get(u):
            for i in range(3):
                try:return urllib.request.urlopen(urllib.request.Request(u,headers={'User-Agent':'gip-shield','Cache-Control':'no-cache'}),timeout=25).read()
                except Exception as e:x=e;time.sleep(3)
            raise x
        T=[(d,r,'index.html') for d,r in ho if os.path.isfile(f'{B}/{r}/index.html')]+random.sample(pool,min(120,len(pool)))
        def see(T):
            o=[]
            for d,r,f in T:
                try:
                    if h(get(f'https://{d}/{f}?s={int(time.time())}'))!=h(open(f'{B}/{r}/{f}','rb').read()):o.append((d,r,f,'저장소와 다른 화면이 열린다'))
                except Exception as e:o.append((d,r,f,'열리지 않는다 '+str(e)[:60]))
            return o
        w=see(T)
        if w:  # 방금 올려 아직 퍼지지 않은 것일 수 있다
            time.sleep(0 if '--now' in sys.argv else 780)
            for r in {x[1] for x in w}:subprocess.run(['git','-C',f'{B}/{r}','pull','-q'])
            w=see([x[:3] for x in w])
        bad+=[f'{m}: https://{d}/{f}' for d,r,f,m in w]
        for d,_ in ho:
            try:
                with ssl.create_default_context().wrap_socket(socket.create_connection((d,443),15),server_hostname=d) as s:left=(datetime.datetime.strptime(s.getpeercert()['notAfter'],'%b %d %H:%M:%S %Y %Z')-datetime.datetime.utcnow()).days
                if left<10:bad.append(f'보안 인증서가 {left}일 뒤 끝난다 {d}')
            except Exception as e:bad.append(f'보안 연결이 되지 않는다 {d} {str(e)[:60]}')
        print('실제로 연 화면',len(T),'도메인',len(ho))
    # 까닭을 알고 고치기를 기다리는 것. 적은 날이 지나면 다시 틀림으로 센다 (known.txt: 도메인|날짜|까닭)
    for l in open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'known.txt'),encoding='utf8'):
        r=l.strip().split('|')
        if len(r)==3 and time.strftime('%Y-%m-%d')<=r[1]:
            k=[x for x in bad if r[0] in re.split(r'[ /]',x)];bad=[x for x in bad if x not in k];[print('알고 있음',r[2],x) for x in k]
    print('틀림',len(bad));[print('-',x) for x in bad[:60]];sys.exit(bool(bad))
if __name__=='__main__':main()
