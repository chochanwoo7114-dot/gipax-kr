"""상품 그림 부품이 없는 상품 화면에 한 줄 넣고, 위쪽 상품 칸의 자리 높이를 맞춘다. python3 ops/pimg/tag.py"""
import re,os,subprocess
R=os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))));W=os.path.dirname(R);T='<script src="https://baroapp.kr/shared/gip-art.js?v=1" defer></script>';a=h=0
for r in [R,W+'/baroapp-kr',W+'/intelcore-kr',W+'/matgimai-com']+[W+'/ext/'+x for x in (sorted(os.listdir(W+'/ext')) if os.path.isdir(W+'/ext') else [])]:
    for f in subprocess.run(['git','ls-files','-co','--exclude-standard','-z','*.html'],cwd=r,capture_output=True,text=True).stdout.split('\0'):
        p=r+'/'+f
        if not f or not os.path.isfile(p) or re.match(r'(ops|pay|lib|node_modules)/',f):continue
        try:s=o=open(p,encoding='utf8',newline='').read()
        except UnicodeDecodeError:continue
        if 'id="gip-find"' in s:s=s.replace('display:block;height:374px','display:block;height:632px').replace(':not([data-at]){height:442px}',':not([data-at]){height:563px}')
        if re.search(r'href="[^"]*/pay/(index\.html)?(\?[^"#]*)?#[A-Z][A-Z0-9]*-',s) and not re.search(r'gip-shared\.js|gip-desk200\.js|gip-art\.js|gcart\.js',s) and '</body>' in s:i=s.rindex('</body>');s=s[:i]+T+s[i:];a+=1
        if s!=o:open(p,'w',encoding='utf8',newline='').write(s);h+=1
print('부품 넣은 화면',a,'고친 화면',h)
