"""떠 있는 단추(장바구니, 위아래 이동, 고객 상담, GIP 패널, 왼쪽 목차)가 서로 겹치지 않게 한다.
단추가 든 화면마다 dock.js 를 넣는다. 다시 돌려도 같다. python3 ops/dock/apply.py"""
import os,re,subprocess
A=os.path.dirname(os.path.abspath(__file__));H=os.path.dirname(os.path.dirname(os.path.dirname(A)))
J='<script id="gip-dock">'+open(A+'/dock.js',encoding='utf8').read().strip()+'</script>'
n=0
for r in('gipax-kr','intelcore-kr','matgimai-com','baroapp-kr','ext'):
    if not os.path.isdir(f'{H}/{r}'):continue
    for d,ds,fs in os.walk(f'{H}/{r}'):
        ds[:]=[x for x in ds if x not in('.git','node_modules')]
        for f in fs:
            if not f.endswith('.html'):continue
            p=d+'/'+f;s=open(p,encoding='utf8',errors='surrogateescape',newline='').read()
            if 'id="gcart-js"' not in s and not('id="csd-js"' in s and 'gip-qm' in s):continue
            z=re.sub(r'<script id="gip-dock">.*?</script>\n?','',s,flags=re.S);i=z.rfind('</body>')
            if i<0:continue
            z=z[:i]+J+'\n'+z[i:]
            if z!=s:open(p,'w',encoding='utf8',errors='surrogateescape',newline='').write(z);n+=1;print(os.path.relpath(p,H))
print('고친 화면',n)
