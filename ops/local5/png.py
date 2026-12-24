import re,html
from playwright.sync_api import sync_playwright
O='/home/claude/gipax-kr/local/'
with sync_playwright() as p:
    b=p.chromium.launch()
    for c in('us','cn','jp','in','id'):
        s=open(O+c+'/icon.svg').read();t=open(O+c+'/index.html').read();k,pp,pk=re.search(r'--k:(#\w+);--p:(#\w+);--pk:(#\w+)',t).groups()
        for z in(192,512):
            g=b.new_page(viewport=dict(width=z,height=z));g.set_content(f'<style>body{{margin:0}}svg{{display:block;width:{z}px;height:{z}px}}</style>'+s);g.screenshot(path=f'{O}{c}/icon-{z}.png');g.close()
        n=re.search(r'<span data-t="name">(.*?)</span>',t)[1];h=re.search(r'<h1 data-t="h1">(.*?)</h1>',t)[1]
        g=b.new_page(viewport=dict(width=1200,height=630));g.set_content(f'<style>body{{margin:0;background:{k};color:#fff;font-family:"Noto Sans CJK SC","Noto Sans",sans-serif;width:1200px;height:630px;display:grid;grid-template-columns:330px 1fr;align-items:center;gap:20px}}svg{{width:300px;margin-left:40px}}h1{{font-size:62px;line-height:1.18;margin:0 60px 20px 0;font-weight:900}}p{{font-size:36px;color:{pp};margin:0;filter:brightness(1.3)}}</style>{s}<div><h1>{h}</h1><p>{n}</p></div>');g.screenshot(path=O+c+'/og.png');g.close()
