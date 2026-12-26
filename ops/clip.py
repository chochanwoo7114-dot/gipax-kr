# 상품 쇼츠를 홈에 넣는 칸. 폴더에 clip.mp4, clip.webp, clip.vtt 가 있으면 됩니다. 영상은 누를 때만 내려받습니다.
import re
CSS='.clip{display:grid;grid-template-columns:270px minmax(0,1fr);gap:24px 56px;align-items:center;margin-top:26px}.clip video{display:block;width:100%;height:auto;aspect-ratio:9/16;background:#111;border-radius:10px}.clip ol{list-style:none;margin:0;padding:0;font-size:19px;line-height:1.55}.clip li{padding:11px 0;border-top:1px solid currentColor}@media(max-width:760px){.clip{grid-template-columns:minmax(0,1fr)}.clip video{width:min(270px,100%);margin:auto}}'
def clip(home,title):
    s=open(f'{home}/clip.vtt').read().split('\n\n')[1:]
    L=[' '.join(x.strip().split('\n')[2:]) for x in s if '-->' in x]
    return f'<style>{CSS}</style><h2>{title}</h2><div class="clip"><video controls playsinline preload="none" poster="clip.webp" width="1080" height="1920" aria-label="{title}"><source src="clip.mp4" type="video/mp4"><track kind="captions" srclang="ko" label="한국어" src="clip.vtt"></video><div><ol>'+''.join(f'<li>{x}</li>' for x in L)+'</ol><p style="margin-top:14px">화면은 실제로 찍은 것이고, 목소리는 AI가 읽었습니다.</p></div></div>'
