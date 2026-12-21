# 사용: mkdir dosa_work && cp lifesignal/mark.png dosa_work/ && python3 ops/lifesignal/dosa_extract.py(→dosa_work/dosa.json) && python3 ops/lifesignal/dosa_render.py 0 5 7 (도사 번호-1) → dosa_work/out/dNN_이름.mp4·dNN.jpg
import asyncio,json,sys,os,subprocess,html
from playwright.async_api import async_playwright
D=json.load(open('./dosa_work/dosa.json'))
W,H,FPS,DUR=540,960,24,8.0
# 2026-12-21 개선: 자막이 나오는 동안만 입이 움직이고 문장 사이엔 멈춤(말하는 구간 맞추기). 단위 초
TALK=[(1.5,3.4),(3.8,6.0),(6.3,7.6)]
# 주간 인사(선택): ./dosa_work/greet.json = {"week":"12/14~12/20","3":"인사 한 줄",...} — 없으면 기본 인사
G=json.load(open('./dosa_work/greet.json',encoding='utf-8')) if os.path.exists('./dosa_work/greet.json') else {}
def page(x):
    e=html.escape
    line1=G.get(str(x['i'])) or f"안녕하세요, {x['name']}입니다."
    line2=x['desc']
    line3="당신의 운명을 삶의 신호에서 확인하세요."
    return f"""<!doctype html><html lang=ko><meta charset=utf-8><style>
*{{box-sizing:border-box;margin:0}}html,body{{width:{W}px;height:{H}px;overflow:hidden}}
body{{background:radial-gradient(700px 520px at 50% 28%,#7a1621,#3d0b12 70%);font-family:'Noto Sans CJK KR','Noto Sans CJK SC',sans-serif;color:#fbeee2;position:relative}}
.fr{{position:absolute;inset:14px;border:2px solid #e9b94999;border-radius:26px}}
.top{{position:absolute;top:34px;left:0;right:0;text-align:center;font-size:20px;letter-spacing:.08em;color:#e9b949;font-weight:700}}
.top img{{width:34px;height:34px;vertical-align:middle;margin-right:8px;border-radius:8px;background:#fbf6ec}}
.no{{position:absolute;top:74px;left:0;right:0;text-align:center;font-size:15px;color:#f3d9b0;opacity:.85}}
.av{{position:absolute;top:112px;left:50%;width:380px;height:380px;margin-left:-190px;border-radius:50%;background:#fbf3e6;border:6px solid #e9b949;overflow:hidden;box-shadow:0 18px 40px #0008;animation:zin 1.2s ease-out both}}
.av svg{{width:100%;height:100%;display:block}}
@keyframes zin{{from{{transform:scale(.82);opacity:0}}to{{transform:scale(1);opacity:1}}}}
.talking .mouth{{animation:talk .2s infinite alternate;transform-box:fill-box;transform-origin:center}}@keyframes talk{{to{{transform:scaleY(2.8)}}}}
.nm{{position:absolute;top:512px;left:0;right:0;text-align:center;font-family:'Noto Serif CJK KR','Noto Serif CJK SC',serif;font-weight:900;font-size:52px;color:#ffe08a;text-shadow:0 3px 12px #000a;animation:up .8s .5s ease-out both}}
.rl{{position:absolute;top:586px;left:0;right:0;text-align:center;font-size:21px;color:#fbeee2;animation:up .8s .8s ease-out both}}
.rl b{{color:#e9b949}}
@keyframes up{{from{{transform:translateY(16px);opacity:0}}to{{transform:none;opacity:1}}}}
.sub{{position:absolute;left:34px;right:34px;top:640px;height:210px;background:#0009;border:1px solid #e9b94966;border-radius:18px;padding:18px 20px;font-size:23px;line-height:1.5;word-break:keep-all;text-align:center;display:flex;align-items:center;justify-content:center}}
.s{{position:absolute;left:20px;right:20px;opacity:0}}
.s1{{animation:sh 2.2s 1.4s both}}.s2{{animation:sh 2.6s 3.6s both}}.s3{{animation:sh2 1.9s 6.1s both;color:#ffe08a;font-weight:700}}
@keyframes sh{{0%{{opacity:0}}10%,88%{{opacity:1}}100%{{opacity:0}}}}@keyframes sh2{{0%{{opacity:0}}15%,100%{{opacity:1}}}}
.ft{{position:absolute;bottom:40px;left:0;right:0;text-align:center;font-size:17px;color:#e9b949;letter-spacing:.04em}}
.ai{{position:absolute;bottom:20px;left:0;right:0;text-align:center;font-size:12px;color:#fbeee299}}
</style><body><div class=fr></div>
<div class=top><img src="mark.png" alt="">삶의 신호 · LIFE SIGNAL</div>
<div class=no>도사 30인 · {x['i']+1:02d}번 · {e(x['cat'])}{(' · 이번 주 '+e(G['week'])) if G.get('week') and str(x['i']) in G else ''}</div>
<div class="av">{x['svg']}</div>
<div class=nm>{e(x['name'])}</div>
<div class=rl><b>{e(x['role'])}</b> · {e(x['yrs'])}</div>
<div class=sub><div class="s s1">{e(line1)}</div><div class="s s2">{e(line2)}</div><div class="s s3">{e(line3)}</div></div>
<div class=ft>www.gipax.kr/lifesignal</div><div class=ai>가상 캐릭터 · AI 생성 참고용 콘텐츠</div>
</body></html>"""
async def one(b,x):
    f=f'./dosa_work/p{x["i"]:02d}.html'; open(f,'w',encoding='utf-8').write(page(x))
    pg=await b.new_page(viewport={'width':W,'height':H}); await pg.goto('file://'+os.path.abspath(f)); await pg.wait_for_timeout(300)
    await pg.evaluate("document.getAnimations().forEach(a=>a.pause())")
    out=f'./dosa_work/f{x["i"]:02d}'; os.makedirs(out,exist_ok=True)
    n=int(DUR*FPS)
    for k in range(n):
        t=k*1000/FPS
        on='true' if any(a*1000<=t<b*1000 for a,b in TALK) else 'false'
        await pg.evaluate(f"document.querySelector('.av').classList.toggle('talking',{on});document.getAnimations().forEach(a=>{{a.pause();a.currentTime={t}}})")
        await pg.screenshot(path=f'{out}/{k:04d}.jpg',type='jpeg',quality=88)
    await pg.close()
    num=x['i']+1; nm=x['name'].replace(' ','')
    os.makedirs('./dosa_work/out',exist_ok=True)
    mp4=f'./dosa_work/out/d{num:02d}_{nm}.mp4'
    subprocess.run(['ffmpeg','-y','-loglevel','error','-framerate',str(FPS),'-i',f'{out}/%04d.jpg','-c:v','libx264','-preset','veryfast','-crf','27','-pix_fmt','yuv420p','-movflags','+faststart',mp4],check=True)
    subprocess.run(['cp',f'{out}/0100.jpg',f'./dosa_work/out/d{num:02d}.jpg'])
    subprocess.run(['rm','-rf',out])
    return mp4
async def main():
    ids=[int(a) for a in sys.argv[1:]] or list(range(30))
    async with async_playwright() as p:
        b=await p.chromium.launch()
        for i in ids:
            m=await one(b,D[i]); print(m,os.path.getsize(m)//1024,'KB',flush=True)
        await b.close()
asyncio.run(main())
