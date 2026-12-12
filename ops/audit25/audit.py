"""GIP 패밀리 25곳 실사이트 30가지 검증 — GitHub Actions에서 실행.
결과: ops/audit25/report.md, report.json
"""
import json, os, re, signal, time, urllib.request, urllib.parse, datetime as dt
from playwright.sync_api import sync_playwright

SITES = [
    ("GIP 지주", "https://globalinvestpartner.com/", "finance"),
    ("인텔코어", "https://intelcore.kr/", "finance"),
    ("큐렌즈", "https://intelcore.kr/qlens", "finance"),
    ("ALL-ACCESS(예약)", "https://chochanwoo7114-dot.github.io/gip-reserve/?p=ALL-ACCESS", "finance"),
    ("뉴스엔진", "https://newsengineai.com/", ""),
    ("마이이북스토어(예약)", "https://chochanwoo7114-dot.github.io/gip-reserve/?p=%EB%A7%88%EC%9D%B4%EC%9D%B4%EB%B6%81%EC%8A%A4%ED%86%A0%EC%96%B4", ""),
    ("바로앱", "https://baroapp.kr/", ""),
    ("핀게임", "https://www.fingame.kr/", "finance"),
    ("용돈학교", "https://kidsmoneyai.com/", "finance"),
    ("보조24", "https://bojo24.co.kr/", ""),
    ("정책자금", "https://policyfund.co.kr/", ""),
    ("나홀로사장", "https://intelcore.kr/solo/", ""),
    ("비즈오토", "https://bizauto.co.kr/", ""),
    ("GIP-AITX", "https://www.gipax.kr/", ""),
    ("에이전트빌드", "https://www.gipax.kr/agentbuild", ""),
    ("콘텐츠팩토리", "https://www.gipax.kr/content", ""),
    ("크리에이터스쿨", "https://www.gipax.kr/creator", ""),
    ("K-메디투어", "https://www.gipax.kr/meditour", ""),
    ("삶의 신호", "https://www.gipax.kr/lifesignal/", ""),
    ("뷰티수출관", "https://www.gipax.kr/kbeauty", ""),
    ("다국어 영상", "https://www.gipax.kr/dub", ""),
    ("맡김AI", "https://matgimai.com/", ""),
    ("GIP 보안관", "https://gipguard.kr/", ""),
    ("인생 한 권", "https://www.gipax.kr/onelifebook", ""),
    ("한류지금", "https://www.gipax.kr/kwave/", ""),
]
UA = {"User-Agent": "Mozilla/5.0 (GIP audit bot)"}
BAD = ["수익 보장", "원금 보장", "수익률 보장", "무조건 수익", "100% 수익", "확정 수익"]


def head_ok(url):
    for m in ("HEAD", "GET"):
        try:
            r = urllib.request.urlopen(urllib.request.Request(url, headers=UA, method=m), timeout=15)
            return r.status < 400
        except urllib.error.HTTPError as e:
            if m == "GET":
                return e.code < 400
        except Exception:
            if m == "GET":
                return False
    return False


JS = r"""() => {
 const q=s=>document.querySelector(s), qa=s=>[...document.querySelectorAll(s)];
 const meta=n=>{const e=q(`meta[name="${n}"],meta[property="${n}"]`);return e?e.content||'':''};
 const txt=(()=>{if(!document.body)return '';const w=document.createTreeWalker(document.body,NodeFilter.SHOW_TEXT,{acceptNode:n=>/^(SCRIPT|STYLE|NOSCRIPT|TEMPLATE)$/.test(n.parentNode.nodeName)?2:1});let t='',n;while((n=w.nextNode()))t+=n.nodeValue+' ';return t.replace(/\s+/g,' ')})();
 const imgs=qa('img');
 const ext=qa('a[target=_blank]');
 const nameless=qa('a[href],button').filter(e=>{const r=e.getBoundingClientRect();if(!r.width||!r.height)return false;return !(e.textContent||'').trim()&&!e.getAttribute('aria-label')&&!e.getAttribute('title')&&!e.querySelector('img[alt]:not([alt=""]),svg[aria-label],[aria-label]')});
 const hashes=qa('a[href^="#"]').map(a=>a.getAttribute('href')).filter(h=>h.length>1&&!/^#!/.test(h));
 const missingHash=[...new Set(hashes)].filter(h=>{try{return !document.getElementById(decodeURIComponent(h.slice(1)))&&!document.querySelector(`[name="${h.slice(1)}"]`)}catch(e){return false}});
 const inputs=qa('input:not([type=hidden]):not([type=submit]):not([type=button]),select,textarea').filter(i=>{const r=i.getBoundingClientRect();return r.width>0});
 const unlabeled=inputs.filter(i=>!(i.labels&&i.labels.length)&&!i.getAttribute('aria-label')&&!i.getAttribute('aria-labelledby')&&!i.getAttribute('title'));
 const links=[...new Set(qa('a[href]').map(a=>a.href).filter(h=>/^https?:/.test(h)))];
 return {lang:document.documentElement.lang, title:document.title, desc:meta('description'), canon:(q('link[rel=canonical]')||{}).href||'',
  ogt:meta('og:title'), ogi:meta('og:image'), icon:!!q('link[rel~=icon],link[rel=apple-touch-icon]'), vp:!!q('meta[name=viewport]'),
  h1:qa('h1').length, noalt:imgs.filter(i=>!i.hasAttribute('alt')).length, broken:imgs.filter(i=>i.complete&&i.currentSrc&&i.naturalWidth===0&&getComputedStyle(i).display!=='none').map(i=>i.currentSrc.slice(0,90)),
  noopener:ext.filter(a=>!/noopener|noreferrer/.test(a.rel)).length, nameless:nameless.length, missingHash,
  tel:/02-783-3114|027833114|\+82-2-783-3114/.test(txt+document.documentElement.innerHTML), biz:/국회일보사|868-15-02223|지팍스|GIPAX/i.test(txt),
  privacy:/개인정보|privacy/i.test(txt), ld:qa('script[type="application/ld+json"]').length, banners:qa('section.gbw-row, #gip-banners-mobile').length,
  noindex:/noindex/i.test(meta('robots')), unlabeled:unlabeled.length, text:txt.slice(0,200000), links,
  over: document.documentElement.scrollWidth-window.innerWidth, mixed:[...document.querySelectorAll('[src^="http:"],link[href^="http:"]')].length }
}"""


def run():
    out = []
    with sync_playwright() as p:
        b = p.chromium.launch()
        for name, url, kind in SITES:
            res = {"name": name, "url": url, "checks": {}, "notes": {}}
            ck = res["checks"]
            def _to(*a):
                raise TimeoutError("site timeout 150s")
            signal.signal(signal.SIGALRM, _to); signal.alarm(150)
            print("start", name, flush=True)
            try:
                for w in (1280, 390):
                    ctx = b.new_context(viewport={"width": w, "height": 900}, user_agent=UA["User-Agent"] + (" Mobile" if w == 390 else ""))
                    pg = ctx.new_page(); pg.set_default_timeout(30000); errs = []; req_bytes = [0]; http_reqs = []
                    pg.on("console", lambda m: errs.append(m.text[:160]) if m.type == "error" else None)
                    pg.on("pageerror", lambda e: errs.append("JS: " + str(e)[:160]))
                    pg.on("response", lambda r: (req_bytes.__setitem__(0, req_bytes[0] + int(r.headers.get("content-length", "0") or 0))))
                    pg.on("request", lambda r: http_reqs.append(r.url) if r.url.startswith("http:") else None)
                    t0 = time.time()
                    resp = pg.goto(url, wait_until="domcontentloaded", timeout=45000)
                    dcl = time.time() - t0
                    pg.wait_for_timeout(3500)
                    d = pg.evaluate(JS)
                    if w == 1280:
                        D = d; res["status"] = resp.status if resp else 0; res["dcl"] = round(dcl, 2); res["bytes"] = req_bytes[0]
                        res["errs1280"] = [e for e in errs if "favicon" not in e][:6]; res["http"] = http_reqs[:5]
                        res["final"] = pg.url
                    else:
                        res["errs390"] = [e for e in errs if "favicon" not in e][:6]; res["over390"] = d["over"]; res["banners390"] = d["banners"]
                    ctx.close()
                # 링크 상태(같은 사이트 + 패밀리, 최대 40개)
                host = urllib.parse.urlparse(res.get("final", url)).netloc
                cand = [l for l in D["links"] if "mailto:" not in l][:60]
                internal = [l for l in cand if urllib.parse.urlparse(l).netloc == host][:25]
                fam = [l for l in cand if urllib.parse.urlparse(l).netloc != host and any(x in l for x in ("gipax.kr", "baroapp.kr", "intelcore.kr", "bizauto", "bojo24", "policyfund", "kidsmoneyai", "newsengineai", "matgimai", "fingame", "gipguard", "globalinvestpartner", "gip-reserve"))][:15]
                dead = [l for l in dict.fromkeys(internal + fam) if not head_ok(l.split("#")[0])]
                ogi_ok = bool(D["ogi"]) and head_ok(D["ogi"])
                bad = [w for w in BAD if any(not re.search(r"(않|아님|아닙|없|금지|불가|말라|하지 않|사기|주의|조심|피싱|리딩방)", D["text"][m.start():m.end() + 40]) and not re.search(r"(금지|아님|않|사기|주의|‘|')", D["text"][max(0, m.start() - 15):m.start()]) for m in re.finditer(re.escape(w), D["text"]))]
                C = [
                    ("HTTP 200", res["status"] == 200),
                    ("https·혼합 콘텐츠 없음", res["final"].startswith("https://") and not res["http"] and D["mixed"] == 0),
                    ("html lang", bool(D["lang"])),
                    ("제목 10~70자", 10 <= len(D["title"]) <= 70),
                    ("설명 50~160자", 50 <= len(D["desc"]) <= 160),
                    ("canonical", bool(D["canon"])),
                    ("og:title·og:image", bool(D["ogt"] and D["ogi"])),
                    ("og:image 열림", ogi_ok),
                    ("아이콘", D["icon"]),
                    ("viewport", D["vp"]),
                    ("h1 정확히 1개", D["h1"] == 1),
                    ("이미지 alt", D["noalt"] == 0),
                    ("깨진 이미지 0", not D["broken"]),
                    ("콘솔 오류 0 (PC)", not res["errs1280"]),
                    ("콘솔 오류 0 (휴대폰)", not res["errs390"]),
                    ("가로 넘침 없음 (PC)", D["over"] <= 1),
                    ("가로 넘침 없음 (휴대폰)", res["over390"] <= 1),
                    ("끊긴 링크 0", not dead),
                    ("# 링크 대상 있음", not D["missingHash"]),
                    ("새 창 링크 noopener", D["noopener"] == 0),
                    ("버튼·링크 이름", D["nameless"] == 0),
                    ("대표 전화 02-783-3114", D["tel"]),
                    ("사업자 정보", D["biz"]),
                    ("개인정보 안내", D["privacy"]),
                    ("금지 표현 없음", not bad),
                    ("패밀리 배너", D["banners"] >= 1 and res["banners390"] >= 1),
                    ("구조화 데이터", D["ld"] >= 1),
                    ("첫 화면 5초 이내", res["dcl"] < 5),
                    ("검색 노출 허용", not D["noindex"]),
                    ("입력칸 이름표", D["unlabeled"] == 0),
                ]
                for k, v in C:
                    ck[k] = bool(v)
                res["notes"] = {"dead": dead[:8], "missingHash": D["missingHash"][:8], "broken": D["broken"][:5], "bad": bad, "errs1280": res["errs1280"], "errs390": res["errs390"],
                                "noalt": D["noalt"], "nameless": D["nameless"], "unlabeled": D["unlabeled"], "h1": D["h1"], "title": D["title"], "desclen": len(D["desc"]), "over390": res["over390"]}
            except Exception as e:
                res["error"] = str(e)[:300]
            signal.alarm(0)
            res["score"] = sum(ck.values())
            out.append(res)
            print(name, res.get("score"), "/30", flush=True)
        b.close()
    os.makedirs("ops/audit25", exist_ok=True)
    json.dump(out, open("ops/audit25/report.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    now = (dt.datetime.utcnow() + dt.timedelta(hours=9)).strftime("%Y-%m-%d %H:%M KST")
    L = [f"# GIP 패밀리 25곳 30가지 검증 — {now}", "", "| 사이트 | 점수 | 실패 항목 |", "|---|---|---|"]
    for r in out:
        fails = [k for k, v in r["checks"].items() if not v]
        L.append(f"| [{r['name']}]({r['url']}) | {r.get('score',0)}/30 | {', '.join(fails) or ('오류: ' + r.get('error','')) if r.get('error') else ', '.join(fails) or '—'} |")
    tot = sum(r.get("score", 0) for r in out)
    L += ["", f"**합계 {tot} / {30*len(out)} ({tot*100//(30*len(out))}%)**", "", "## 세부 메모"]
    for r in out:
        n = {k: v for k, v in r.get("notes", {}).items() if v not in ([], 0, "", None)}
        L.append(f"- **{r['name']}**: " + json.dumps(n, ensure_ascii=False)[:900])
    open("ops/audit25/report.md", "w", encoding="utf-8").write("\n".join(L) + "\n")


if __name__ == "__main__":
    run()
