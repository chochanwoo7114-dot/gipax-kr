import asyncio,json
from playwright.async_api import async_playwright
async def main():
  async with async_playwright() as p:
    b=await p.chromium.launch(); pg=await b.new_page(viewport={'width':1280,'height':900})
    await pg.route('**/*',lambda r: r.continue_() if r.request.url.startswith('http://127.0.0.1') else r.abort())
    await pg.goto('http://127.0.0.1:8765/lifesignal/index.html'); await pg.wait_for_timeout(2000)
    d=await pg.evaluate("""(()=>{const M=window.LS_M;return M.map((m,i)=>{const c=document.querySelector('#mGrid [data-mi="'+i+'"] svg');return {i,name:m[0],role:m[1],cat:m[2],yrs:m[3],desc:m[4],tone:m[5],svg:c?c.outerHTML:''}})})()""")
    json.dump(d,open('dosa_work/dosa.json','w'),ensure_ascii=False)
    print(len(d),sum(1 for x in d if x['svg']), [x['name'] for x in d])
    await b.close()
asyncio.run(main())
