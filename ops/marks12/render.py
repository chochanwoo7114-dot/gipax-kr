# 마크 파일 만들기: python3 ops/marks12/render.py
import sys,os,io,base64
sys.path.insert(0,os.path.dirname(__file__));from marks import M
from playwright.sync_api import sync_playwright
from PIL import Image
R=os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
with sync_playwright() as p:
    b=p.chromium.launch();g=b.new_page(viewport=dict(width=1024,height=1024))
    for s,v in M.items():
        open(f'{R}/{s}/mark.svg','w').write(v)
        g.set_content(f'<body style="margin:0;background:#fff;display:grid;place-items:center;height:1024px"><img style="width:820px" src="data:image/svg+xml;base64,{base64.b64encode(v.encode()).decode()}">');g.wait_for_timeout(80)
        im=Image.open(io.BytesIO(g.screenshot())).convert('RGB')
        for z in(512,192): im.resize((z,z),Image.LANCZOS).quantize(200).save(f'{R}/{s}/icon-{z}.png')
        os.makedirs('/home/claude/plan/out/marks12',exist_ok=True);im.save(f'/home/claude/plan/out/marks12/{list(M).index(s)+1:02d}_{s}.png')
