"""150개국 국기를 한 장으로 모은다(flag-icons, MIT). FL=flag-icons/flags/4x3 폴더. 나라를 더할 때만 돌린다.
  FL=/tmp/fl/node_modules/flag-icons/flags/4x3 python3 ops/total/flags.py"""
import os,world,html
from playwright.sync_api import sync_playwright
from PIL import Image
F=os.environ['FL'];K=world.ORDER
h='<body style="margin:0;width:960px;display:grid;grid-template-columns:repeat(10,96px)">'+''.join(f'<img style="width:96px;height:72px;display:block" src="file://{F}/{k}.svg">' for k in K)
open('/tmp/flags.html','w').write(h)
with sync_playwright() as p:
    b=p.chromium.launch();g=b.new_page(viewport=dict(width=960,height=1080));g.goto('file:///tmp/flags.html');g.wait_for_timeout(800);assert g.evaluate("[...document.images].every(i=>i.naturalWidth)");g.screenshot(path='/tmp/flags.png');b.close()
o=world.R+'/total/p/flags.webp';Image.open('/tmp/flags.png').convert('RGB').save(o,quality=82,method=6);print(os.path.getsize(o)//1024,'KB')
