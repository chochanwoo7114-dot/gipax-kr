"""떠 있는 단추(장바구니, 위아래 이동, 고객 상담, GIP 패널, 왼쪽 목차)가 서로 겹치지 않게 한다.
단추가 든 화면마다 dock.js 를 넣는다. 다시 돌려도 같다. python3 ops/dock/apply.py"""
import os,re,subprocess
A=os.path.dirname(os.path.abspath(__file__));H=os.path.dirname(os.path.dirname(os.path.dirname(A)))
J='<script id="gip-dock">'+open(A+'/dock.js',encoding='utf8').read().strip()+'</script>'
C='<style id="gip-gap">:is(#gip-bubble,#gip-syn5,#gip-watch,#gip-solo,#gip-intake,#gip-ai100,#gip-desk,#gip-pricebox,#gip-legal,#gip-jobs,#gip-fam,#gip-lead,#gip-ceo,#gip-bdy,#gip-ai1){margin-top:57px!important;margin-bottom:57px!important}</style><script id="gip-gapjs">'+open(A+'/gap.js',encoding='utf8').read().strip()+'</script>'
GP=set(open(A+'/gap_pages.txt',encoding='utf8').read().split('\n'))
CM=re.compile(r'id="gip-(bubble|syn5|watch|solo|intake|ai100|desk|pricebox|legal|jobs|fam|lead)"|gip-shared\.js|gip-gapjs')
n=0
for r in('gipax-kr','intelcore-kr','matgimai-com','baroapp-kr','ext','bizauto-co-kr','bojo24','ceo100portal-com','globalinvestpartner-com','kidsmoneyai-kr','newsengineai-com','policyfund-co-kr','gipguard-kr','gip-reserve','stockdojo'):
    if not os.path.isdir(f'{H}/{r}'):continue
    for d,ds,fs in os.walk(f'{H}/{r}'):
        ds[:]=[x for x in ds if x not in('.git','node_modules')]
        for f in fs:
            if not f.endswith('.html'):continue
            p=d+'/'+f;s=open(p,encoding='utf8',errors='surrogateescape',newline='').read()
            k='id="gcart-js"' in s or 'id="csd-js"' in s or 'id="gbr"' in s or 'ucxbar' in s or 'ucx.js' in s or 'cax.js' in s or 'gip-shared.js' in s or '.fab{position:fixed' in s;q=bool(CM.search(s)) or os.path.relpath(p,H).replace('ext/','') in GP
            if not k and not q:continue
            z=re.sub(r'<script id="gip-dock">.*?</script>\n?|<style id="gip-gap">.*?</style><script id="gip-gapjs">.*?</script>\n?','',s,flags=re.S);i=z.rfind('</body>')
            if i<0:continue
            z=z[:i]+(J+'\n' if k else '')+(C+'\n' if q else '')+z[i:]
            if z!=s:open(p,'w',encoding='utf8',errors='surrogateescape',newline='').write(z);n+=1;print(os.path.relpath(p,H))
print('고친 화면',n)
