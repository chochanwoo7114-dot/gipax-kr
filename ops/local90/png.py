import re,glob,os,sys
from playwright.sync_api import sync_playwright
O=os.path.abspath(os.path.dirname(os.path.abspath(__file__))+'/../../local')
with sync_playwright() as p:
    b=p.chromium.launch();a=b.new_page()
    for f in sorted(glob.glob(O+'/??/*/t.js')):
        d=os.path.dirname(f);s=open(d+'/icon.svg').read();t=open(d+'/index.html').read();k,pp=re.search(r'--k:(#\w+);--p:(#\w+)',t).groups()
        for z in(192,512):
            a.set_viewport_size(dict(width=z,height=z));a.set_content(f'<style>body{{margin:0}}svg{{display:block;width:{z}px;height:{z}px}}</style>'+s);a.screenshot(path=f'{d}/icon-{z}.png')
        n=re.search(r'<span data-t="name">(.*?)</span>',t)[1];h=re.search(r'<h1 data-t="h1">(.*?)</h1>',t)[1]
        a.set_viewport_size(dict(width=1200,height=630));a.set_content(f'<style>body{{margin:0;background:{k};color:#fff;font-family:"Noto Sans CJK SC","Noto Sans",sans-serif;width:1200px;height:630px;display:grid;grid-template-columns:330px 1fr;align-items:center;gap:20px}}svg{{width:300px;margin-left:40px}}h1{{font-size:58px;line-height:1.18;margin:0 60px 20px 0;font-weight:900}}p{{font-size:36px;margin:0}}</style>{s}<div><h1>{h}</h1><p>{n}</p></div>');a.screenshot(path=d+'/og.png')
