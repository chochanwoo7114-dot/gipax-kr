"""한류지금 홈페이지 30항목 검증 — 모두 통과해야 'CLAUDE OK'.
사용: python3 kwave/ops/verify30.py  (저장소 루트에서, 공용 레이어는 옆 baroapp-kr 저장소로 대체)"""
import json, os, re, subprocess, sys
from playwright.sync_api import sync_playwright

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))  # kwave/
BA = os.environ.get("BAROAPP", "/home/claude/baroapp-kr")
URL = "file://" + ROOT + "/index.html"
html = open(ROOT + "/index.html", encoding="utf-8").read()
js = open(ROOT + "/welcome.js", encoding="utf-8").read()
R = []


def ok(n, name, cond, note=""):
    R.append((n, name, bool(cond), note))


def probe(p):
    o = subprocess.run(["ffprobe", "-v", "error", "-show_entries", "stream=codec_type:format=duration", "-of", "json", p], capture_output=True, text=True).stdout
    d = json.loads(o)
    return [s["codec_type"] for s in d.get("streams", [])], float(d.get("format", {}).get("duration", 0))


def loud(p):
    e = subprocess.run(["ffmpeg", "-hide_banner", "-i", p, "-af", "volumedetect", "-f", "null", "-"], capture_output=True, text=True).stderr
    m = re.search(r"mean_volume: (-?[\d.]+)", e)
    return float(m.group(1)) if m else -99


def route(r):
    u = r.request.url
    if u.startswith("file:"):
        return r.continue_()
    if "baroapp.kr/" in u:
        path = BA + "/" + u.split("baroapp.kr/", 1)[1].split("?")[0]
        if os.path.isfile(path):
            return r.fulfill(path=path)
    return r.abort()


# --- 정적 검사 ---
ok(1, "문서 형식·언어 선언", html.lstrip().lower().startswith("<!doctype html") and '<html lang="ko"' in html)
t = re.search(r"<title>(.*?)</title>", html, re.S)
ok(2, "제목(title) 있음", t and 10 <= len(t.group(1)) <= 110, t and len(t.group(1)))
ok(3, "설명(meta description)", re.search(r'<meta name="description" content="[^"]{40,}', html))
ok(4, "대표 주소(canonical)", 'rel="canonical"' in html)
ok(5, "공유 미리보기(og:title·og:image)", 'property="og:title"' in html and 'property="og:image"' in html)
ok(6, "파비콘·홈 화면 아이콘 파일", all(os.path.isfile(ROOT + "/brand/" + f) for f in ("hallyu-icon-192.png", "hallyu-icon-180.png")))
ld = re.findall(r'<script type="application/ld\+json">(.*?)</script>', html, re.S)
try:
    [json.loads(x) for x in ld]; ldok = bool(ld)
except Exception:
    ldok = False
ok(7, "구조화 데이터(JSON-LD) 문법", ldok, len(ld))
vids = [ROOT + "/v/kw%02d.mp4" % i for i in range(1, 13)]
ok(8, "환영 영상 12개 파일", all(os.path.isfile(v) for v in vids))
pr = [probe(v) for v in vids]
ok(9, "12개 영상 모두 화면+음성 포함", all(set(s) >= {"video", "audio"} for s, _ in pr))
ok(10, "영상 길이 12~15초", all(12 <= d <= 15 for _, d in pr), [round(d, 1) for _, d in pr])
lv = [loud(v) for v in vids]
ok(11, "음량 고르게(평균 -26~-14dB)", all(-26 <= x <= -14 for x in lv), lv)
ok(12, "포스터·썸네일 24장", all(os.path.isfile(ROOT + "/v/%s%02d.jpg" % (k, i)) for k in ("kw", "t") for i in range(1, 13)))
ok(13, "파일 크기(영상당 5MB 이하)", all(os.path.getsize(v) < 5e6 for v in vids))
sec = [f for f in (html, js) if re.search(r"AIza[0-9A-Za-z_\-]{35}|ghp_[0-9A-Za-z]{30,}|sk-[A-Za-z0-9]{20,}", f)]
ok(14, "비밀 키·토큰 노출 없음", not sec)
ok(15, "음성 사용 설정(HAS_VOICE)", "var HAS_VOICE = true" in js)
ok(16, "투자 권유·수익 보장 문구 없음", not re.search(r"수익 보장|원금 보장|무조건 오른|매수 추천", html))

# --- 화면 검사 ---
with sync_playwright() as p:
    b = p.chromium.launch()
    res = {}
    for w, h, n in ((1280, 900, "d"), (390, 844, "m")):
        pg = b.new_page(viewport={"width": w, "height": h})
        errs = []
        pg.on("pageerror", lambda e: errs.append(str(e)))
        pg.route("**/*", route)
        pg.goto(URL, wait_until="load")
        pg.wait_for_timeout(2500)
        res[n] = pg.evaluate("""()=>{
          const q=s=>document.querySelector(s), qa=s=>[...document.querySelectorAll(s)];
          const noName=qa('button,a[href]').filter(e=>e.offsetParent!==null&&!(e.getAttribute('aria-label')||e.innerText.trim()||e.title||(e.querySelector('img[alt]:not([alt=""])'))));
          return {ov:document.documentElement.scrollWidth>innerWidth,
            flags:qa('.fl-row button').length, vsay:qa('#kwVoice [data-say]').length, vtr:qa('#kwVoice [data-tr]').length, flagLbl:qa('.fl-row button').every(b=>b.innerText.trim().length>1),
            rail:qa('#kwRail button').length, first:(q('#kwVid').currentSrc||'').split('/').pop().split('?')[0],
            pp:!!q('#kwPP[aria-label]'), mute:!!q('#kwMute'), snd:!!q('#kwSnd'),
            mark:(q('.bmark img')||{}).naturalWidth||0, kon:!!q('.kon')&&!!q('.kon2'),
            mascot:!!q('.kw-mascot svg[role=img][aria-label]'),
            imgAlt:qa('img').every(i=>i.hasAttribute('alt')),
            noName:noName.length, blank:qa('a[target=_blank]').every(a=>/noopener/.test(a.rel)),
            fam:qa('section.gbw-row li').length, famHallyu:!!q('section.gbw-row a[href*="kwave"]'),
            h1:qa('h1').length, sticky:getComputedStyle(q('header.top')).position}
        }""")
        res[n]["errs"] = [e for e in errs if "kfeed" not in e]
        if n == "d":
            pg.click("#kwBrandBtn"); pg.wait_for_timeout(200)
            res["dlgOpen"] = pg.evaluate("document.getElementById('kwBrand').open")
            pg.click("#kwBrandX"); pg.wait_for_timeout(200)
            res["dlgClose"] = not pg.evaluate("document.getElementById('kwBrand').open")
            pg.click("#kwRail button:nth-child(10)"); pg.wait_for_timeout(300)
            res["railJump"] = pg.evaluate("document.getElementById('kwVid').currentSrc.includes('kw10')")
            pg.screenshot(path=ROOT + "/ops/verify30_1280.png")
        else:
            pg.screenshot(path=ROOT + "/ops/verify30_390.png")
    b.close()
d, m = res["d"], res["m"]
ok(17, "스크립트 오류 없음(1280·390)", not d["errs"] and not m["errs"], d["errs"][:1] + m["errs"][:1])
ok(18, "가로 넘침 없음(1280)", not d["ov"])
ok(19, "가로 넘침 없음(390 휴대폰)", not m["ov"])
ok(20, "국기 13개·찾기 창 밑 12개국 번역·목소리 안내", d["flags"] == 13 and d["flagLbl"] and d["vsay"] == 12 and d["vtr"] == 12 and all(os.path.isfile(ROOT + "/voice/kw%02d.mp3" % i) for i in range(1, 13)))
ok(21, "영상 목록 12개", d["rail"] == 12)
ok(22, "첫 화면 영어 인사 영상(kw01)", d["first"] == "kw01.mp4", d["first"])
ok(23, "멈춤·소리 버튼", d["pp"] and d["mute"] and d["snd"])
ok(24, "한류지금 마크 표시", d["mark"] > 0)
ok(25, "KOREA ON.net 표기(상단·제목)", d["kon"])
ok(26, "마크 이야기 창 열기·닫기", res["dlgOpen"] and res["dlgClose"])
ok(27, "얼굴 목록 누르면 해당 영상 재생", res["railJump"])
ok(28, "이미지 대체 문구·버튼 이름(접근성)", d["imgAlt"] and d["noName"] == 0 and d["mascot"], d["noName"])
ok(29, "새 창 링크 보안(noopener)", d["blank"])
ok(30, "GIP 패밀리 25곳 안내 박스·한류지금 칸", d["fam"] == 25 and d["famHallyu"], d["fam"])

passed = sum(1 for r in R if r[2])
lines = ["# 한류지금 홈페이지 30항목 검증", "", "| # | 항목 | 결과 | 참고 |", "|---|---|---|---|"]
for n, name, g, note in R:
    lines.append(f"| {n} | {name} | {'통과' if g else '실패'} | {note if note != '' else ''} |")
lines += ["", f"**결과: {passed} / 30 통과** — " + ("✅ CLAUDE OK" if passed == 30 else "❌ 보완 필요")]
open(ROOT + "/ops/verify30_report.md", "w", encoding="utf-8").write("\n".join(lines))
print("\n".join(lines))
sys.exit(0 if passed == 30 else 1)
