import re,os,html,sys,io
from PIL import Image
from playwright.sync_api import sync_playwright
import build as B
O=B.O
def q(b,f): Image.open(io.BytesIO(b)).convert('RGB').quantize(32).save(f)
with sync_playwright() as p:
    b=p.chromium.launch();a=b.new_page()
    for c in list(B.C)+['kr']:
        ds=[O+c+'/'+s for _,s,_ in B.APPS] if c!='kr' else []
        for d in ds:
            s=open(d+'/icon.svg').read()
            for z in(192,512):
                a.set_viewport_size(dict(width=z,height=z));a.set_content(f'<style>body{{margin:0}}svg{{display:block;width:{z}px;height:{z}px}}</style>'+s);q(a.screenshot(),f'{d}/icon-{z}.png')
        t=open(O+c+'/apps/index.html').read();k=re.search(r'--k:(#\w+)',t)[1];h=re.search(r'<h1[^>]*>(.*?)</h1>',t)[1];n=re.search(r'<title>(.*?)</title>',t)[1]
        a.set_viewport_size(dict(width=1200,height=630));a.set_content(f'<html dir="{"rtl" if c in("ae","sa") else "ltr"}"><style>body{{margin:0;background:{k};color:#fff;font-family:"Noto Sans CJK KR","Noto Sans","Noto Sans Thai","Noto Sans Arabic",sans-serif;width:1200px;height:630px;display:grid;grid-template-columns:330px 1fr;align-items:center;gap:20px}}svg{{width:280px;margin:0 40px}}h1{{font-size:58px;line-height:1.25;margin:0 60px 20px;font-weight:900}}p{{font-size:32px;margin:0 60px}}</style>{open(O+c+"/icon.svg").read()}<div><h1>{h}</h1><p>{n}</p></div>');q(a.screenshot(),O+c+'/og.png')
