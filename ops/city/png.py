import re,glob,os
from playwright.sync_api import sync_playwright
O=os.path.abspath(os.path.dirname(os.path.abspath(__file__))+'/../../city')
with sync_playwright() as p:
    b=p.chromium.launch();a=b.new_page()
    for f in sorted(glob.glob(O+'/[rgn]/*/icon.svg')):
        s=open(f).read()
        for z in(192,512):
            a.set_viewport_size(dict(width=z,height=z));a.set_content(f'<style>body{{margin:0}}svg{{display:block;width:{z}px;height:{z}px}}</style>'+s);a.screenshot(path=f'{os.path.dirname(f)}/icon-{z}.png')
    a.set_viewport_size(dict(width=1200,height=630));a.set_content('<style>body{margin:0;background:#fff;font-family:"Noto Sans CJK KR",sans-serif}div{margin:40px;width:1120px;height:550px;box-sizing:border-box;background:#00613a;color:#fff;border-radius:40px;outline:6px solid #fff;outline-offset:-24px;padding:90px 80px}h1{font-size:84px;line-height:1.2;margin:0 0 30px}p{font-size:40px;margin:0}</style><div><h1>우리 동네를 고르면<br>필요한 앱이 열립니다</h1><p>243개 자치단체 주민과 부서를 위한 앱 200개</p></div>');a.screenshot(path=O+'/og.png')
