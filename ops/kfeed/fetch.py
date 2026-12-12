"""한류지금(K-콘텐츠) 자동 수집 — 구글 뉴스 RSS에서 분야별 '제목·출처·날짜·원문 링크'만 모은다.
기사 본문·사진은 가져오지 않는다(저작권). 결과: kwave/data/kfeed.json"""
import datetime as dt, email.utils, json, re, urllib.parse, urllib.request, xml.etree.ElementTree as ET

CATS = {
    "kpop":    ("K팝", "K-pop"),
    "drama":   ("K드라마", "K-drama"),
    "music":   ("국악 OR 한국 인디 음악 OR 드라마 OST", "Korean OST OR Korean indie music OR gugak"),
    "food":    ("K푸드", "Korean food"),
    "beauty":  ("K뷰티", "K-beauty"),
    "medical": ("의료관광 외국인 환자", "Korea medical tourism"),
    "culture": ("한류 OR 한글 문화", "Hallyu Korean culture"),
    "travel":  ("외국인 관광객 한국 여행", "Korea travel tourists"),
}
PER = 8
UA = {"User-Agent": "Mozilla/5.0 (GIP kwave feed)"}


def rss(q, lang):
    hl, gl, ceid = ("ko", "KR", "KR:ko") if lang == "ko" else ("en-US", "US", "US:en")
    url = "https://news.google.com/rss/search?" + urllib.parse.urlencode({"q": q + " when:7d", "hl": hl, "gl": gl, "ceid": ceid})
    raw = urllib.request.urlopen(urllib.request.Request(url, headers=UA), timeout=30).read()
    out = []
    for it in ET.fromstring(raw).iter("item"):
        title = (it.findtext("title") or "").strip()
        src = (it.findtext("source") or "").strip()
        if src and title.endswith(" - " + src):
            title = title[: -len(" - " + src)]
        try:
            date = email.utils.parsedate_to_datetime(it.findtext("pubDate")).astimezone(dt.timezone.utc).strftime("%Y-%m-%d")
        except Exception:
            date = ""
        link = (it.findtext("link") or "").strip()
        if title and link.startswith("https://"):
            out.append({"t": re.sub(r"\s+", " ", title)[:140], "s": src[:40], "d": date, "u": link})
    return out


def main():
    data = {"updated": dt.datetime.now(dt.timezone(dt.timedelta(hours=9))).strftime("%Y-%m-%d %H:%M KST"), "cats": {}}
    fails = 0
    for key, (qko, qen) in CATS.items():
        data["cats"][key] = {}
        for lang, q in (("ko", qko), ("en", qen)):
            try:
                items, seen = [], set()
                for x in rss(q, lang):
                    k = x["t"][:40]
                    if k in seen:
                        continue
                    seen.add(k); items.append(x)
                    if len(items) >= PER:
                        break
                data["cats"][key][lang] = items
            except Exception as e:
                fails += 1
                print(f"{key}/{lang}: 실패 {type(e).__name__}")
                data["cats"][key][lang] = []
    n = sum(len(v) for c in data["cats"].values() for v in c.values())
    print(f"모은 제목 {n}개, 실패 {fails}건")
    if n == 0:
        raise SystemExit("하나도 못 모음 — 기존 파일 유지")
    json.dump(data, open("kwave/data/kfeed.json", "w", encoding="utf-8"), ensure_ascii=False, indent=0)


if __name__ == "__main__":
    main()
