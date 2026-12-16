import html
"""한류지금(K-콘텐츠) 자동 수집 v2
- 소식: 구글 뉴스 RSS, 분야별 한국어·영어 제목
- 영상: 유튜브 공식 채널 RSS(키 없이) + YT_API_KEY 가 있으면 분야별 팬 영상 검색(하루 2회)
- 팬 이야기: 해외 팬 커뮤니티(레딧) 주간 인기 글 제목
제목·출처·날짜·원문 링크(영상은 영상 번호)만 저장한다. 본문·사진은 가져오지 않는다(저작권·초상권).
결과: kwave/data/kfeed.json"""
import datetime as dt, email.utils, urllib.error, json, os, re, urllib.parse, urllib.request, xml.etree.ElementTree as ET

KST = dt.timezone(dt.timedelta(hours=9))
NOW = dt.datetime.now(dt.timezone.utc)
UA = {"User-Agent": "Mozilla/5.0 (compatible; GIP-kwave/2.0; +https://www.gipax.kr/kwave/)"}
PER = 8

# 분야: (한국어 뉴스 검색어, 영어 뉴스 검색어, 유튜브 팬 영상 검색어, 팬 커뮤니티)
CATS = {
    "kpop":     ("K팝", "K-pop", "kpop dance cover", ["kpop"]),
    "drama":    ("K드라마", "K-drama", "kdrama reaction", ["KDRAMA"]),
    "music":    ("국악 OR 한국 인디 음악 OR 드라마 OST", "Korean OST OR Korean indie music OR gugak", "korean ost piano cover", ["kindie"]),
    "food":     ("K푸드", "Korean food", "korean food recipe", ["KoreanFood"]),
    "beauty":   ("K뷰티", "K-beauty", "korean skincare routine", ["KoreanBeauty", "AsianBeauty"]),
    "medical":  ("의료관광 외국인 환자", "Korea medical tourism", "medical trip to korea experience", []),
    "culture":  ("한류 OR 한글 문화", "Hallyu Korean culture", "korean culture explained", ["korea"]),
    "travel":   ("외국인 관광객 한국 여행", "Korea travel tourists", "seoul travel vlog", ["koreatravel"]),
    "webtoon":  ("K웹툰", "Korean webtoon", "webtoon recommendation korean", ["webtoons"]),
    "film":     ("한국 영화 해외", "Korean film", "korean movie review", ["koreanfilm"]),
    "variety":  ("한국 예능 해외", "Korean variety show", "korean variety show reaction", ["kvariety"]),
    "fashion":  ("K패션", "Korean fashion", "korean fashion haul", ["kfashion"]),
    "game":     ("K게임 OR 한국 e스포츠", "Korean game esports", "korean esports highlights", []),
    "language": ("한국어 배우는 외국인", "learn Korean language", "learn korean beginner", ["Korean"]),
    "books":    ("한국 문학 번역", "Korean literature translated", "korean book recommendation", ["koreanliterature"]),
    "art":      ("한국 미술 OR 한국 공예 해외", "Korean art craft design", "korean traditional craft", []),
    "tech":     ("K반도체 OR 한국 AI 기술 해외", "Korean tech semiconductor AI", "korean technology innovation", ["korea"]),
    "sports":   ("한국 스포츠 해외 진출", "Korean sports athletes", "korean athlete highlights", []),
    "heritage": ("한복 OR 국가유산 OR 고궁", "Korean heritage hanbok palace", "hanbok palace seoul", ["korea"]),
    "drinks":   ("막걸리 OR 전통주 해외", "Korean makgeolli soju traditional liquor", "korean makgeolli tasting", []),
    "character":("K캐릭터 OR 한국 애니메이션", "Korean character animation", "korean animation character", []),
    "study":    ("외국인 유학생 한국", "study in Korea international students", "study in korea vlog", ["korea"]),
    "design":   ("K디자인 OR 한국 건축", "Korean design architecture", "korean architecture design", []),
    "startup":  ("한국 스타트업 해외 진출", "Korean startup", "korean startup founder", []),
}

# 키 없이 받는 공식 채널(방송사·공공기관). 핸들이 안 풀리면 건너뜀.
CHANNELS = [
    ("KBSWorldTV", "drama"), ("arirangworld", "culture"), 
("MBCkpop", "kpop"), ("KBSKpop", "kpop"), ("SBSKPOP", "kpop"),
    ("MnetKpop", "kpop"), ("kbsdrama", "drama"),
]


def get(url, timeout=30):
    return urllib.request.urlopen(urllib.request.Request(url, headers=UA), timeout=timeout).read()


def day(s):
    try:
        return email.utils.parsedate_to_datetime(s).astimezone(dt.timezone.utc).strftime("%Y-%m-%d")
    except Exception:
        return (s or "")[:10]


def news(q, lang):
    hl, gl, ceid = ("ko", "KR", "KR:ko") if lang == "ko" else ("en-US", "US", "US:en")
    url = "https://news.google.com/rss/search?" + urllib.parse.urlencode({"q": q + " when:7d", "hl": hl, "gl": gl, "ceid": ceid})
    out, seen = [], set()
    for it in ET.fromstring(get(url)).iter("item"):
        title = (it.findtext("title") or "").strip()
        src = (it.findtext("source") or "").strip()
        if src and title.endswith(" - " + src):
            title = title[: -len(" - " + src)]
        link = (it.findtext("link") or "").strip()
        k = title[:40]
        if not title or not link.startswith("https://") or k in seen:
            continue
        seen.add(k)
        out.append({"t": re.sub(r"\s+", " ", title)[:140], "s": src[:40], "d": day(it.findtext("pubDate")), "u": link})
        if len(out) >= PER:
            break
    return out


YT = "{http://www.youtube.com/xml/schemas/2015}"
AT = "{http://www.w3.org/2005/Atom}"


def channel_id(handle):
    html = get(f"https://www.youtube.com/@{handle}").decode("utf-8", "ignore")
    for pat in (r'"externalId":"(UC[\w-]{22})"', r'itemprop="identifier" content="(UC[\w-]{22})"', r'channel_id=(UC[\w-]{22})'):
        m = re.search(pat, html)
        if m:
            return m.group(1)
    return None


def official_videos():
    vids = {}
    for handle, cat in CHANNELS:
        try:
            cid = channel_id(handle)
            if not cid:
                print(f"채널 {handle}: 번호 못 찾음"); continue
            root = ET.fromstring(get(f"https://www.youtube.com/feeds/videos.xml?channel_id={cid}"))
            name = root.findtext(AT + "title") or handle
            n = 0
            for e in root.iter(AT + "entry"):
                vid = e.findtext(YT + "videoId")
                pub = e.findtext(AT + "published") or ""
                if not vid or (pub and NOW - dt.datetime.fromisoformat(pub.replace("Z", "+00:00")) > dt.timedelta(days=10)):
                    continue
                vids.setdefault(cat, []).append({"t": (e.findtext(AT + "title") or "")[:140], "c": name[:40], "v": vid, "d": pub[:10], "o": 1})
                n += 1
                if n >= 4:
                    break
            print(f"채널 {handle}: {n}개")
        except Exception as ex:
            print(f"채널 {handle}: 실패 {type(ex).__name__}")
    return vids


def fan_videos(key):
    """유튜브 Data API 검색(무료 할당량 안). 분야당 100단위 × 16 = 1,600단위/회."""
    vids = {}
    after = (NOW - dt.timedelta(days=7)).strftime("%Y-%m-%dT%H:%M:%SZ")
    for cat, (_, _, q, _) in CATS.items():
        try:
            url = "https://www.googleapis.com/youtube/v3/search?" + urllib.parse.urlencode({
                "part": "snippet", "q": q, "type": "video", "maxResults": 8, "order": "viewCount",
                "publishedAfter": after, "videoEmbeddable": "true", "safeSearch": "strict",
                "relevanceLanguage": "en", "key": key})
            items = json.loads(get(url)).get("items", [])
            print(f"팬 영상 {cat}: {len(items)}개")
            for it in items:
                s = it["snippet"]
                vids.setdefault(cat, []).append({"t": html.unescape(s["title"])[:140], "c": s["channelTitle"][:40], "v": it["id"]["videoId"], "d": s["publishedAt"][:10]})
        except urllib.error.HTTPError as ex:
            try:
                err = json.loads(ex.read()).get("error", {})
                why = (err.get("errors") or [{}])[0].get("reason", "") + " / " + err.get("message", "")[:120]
            except Exception:
                why = ""
            print(f"팬 영상 {cat}: 실패 {ex.code} {why}")
            if ex.code in (400, 403):
                break
        except Exception as ex:
            print(f"팬 영상 {cat}: 실패 {type(ex).__name__}")
    return vids


def shorts_videos(key):
    """분야별 쇼츠(60초 안팎 세로 영상) 3개 — 유튜브 Data API, videoDuration=short."""
    out = {}
    after = (NOW - dt.timedelta(days=14)).strftime("%Y-%m-%dT%H:%M:%SZ")
    for cat, (_, _, q, _) in CATS.items():
        try:
            url = "https://www.googleapis.com/youtube/v3/search?" + urllib.parse.urlencode({
                "part": "snippet", "q": q + " #shorts", "type": "video", "maxResults": 6, "order": "viewCount",
                "videoDuration": "short", "publishedAfter": after, "videoEmbeddable": "true", "safeSearch": "strict", "key": key})
            items = json.loads(get(url)).get("items", [])
            for it in items[:3]:
                sn = it["snippet"]
                out.setdefault(cat, []).append({"t": html.unescape(sn["title"])[:140], "c": sn["channelTitle"][:40], "v": it["id"]["videoId"], "d": sn["publishedAt"][:10]})
            print(f"쇼츠 {cat}: {len(out.get(cat, []))}개")
        except urllib.error.HTTPError as ex:
            print(f"쇼츠 {cat}: 실패 {ex.code}")
            if ex.code in (400, 403):
                break
        except Exception as ex:
            print(f"쇼츠 {cat}: 실패 {type(ex).__name__}")
    return out


def etoday_kculture(old=None, last=0):
    """경제투데이(e-today.kr) 엔터/K-컬쳐 기사. 공개 목록은 섹션 필터가 안 먹어서,
    새로 올라온 기사 번호(idxno)를 차례로 열어 본문 메타(article:section)가 '엔터 / K-컬쳐'인 것만 고릅니다.
    처음엔 최근 700건, 다음부터는 지난번 이후 새 기사만 확인합니다. 자사 매체."""
    from concurrent.futures import ThreadPoolExecutor
    strip = lambda t: html.unescape(re.sub(r"<[^>]+>", "", t or "")).strip()
    try:
        rss = get("https://www.e-today.kr/rss/allArticle.xml").decode("utf-8", "replace")
        ids = [int(x) for x in re.findall(r"idxno=(\d+)", rss)]
        # RSS가 늦게 갱신될 때가 있어 기사 목록 페이지의 최신 번호도 함께 본다(2026-12-16)
        for lst in ("https://www.e-today.kr/news/articleList.html?view_type=sm",
                    "https://www.e-today.kr/news/articleList.html?sc_section_code=S1N63&view_type=sm"):
            try:
                ids += [int(x) for x in re.findall(r"idxno=(\d+)", get(lst, timeout=20).decode("utf-8", "replace"))]
            except Exception as ex:
                print(f"경제투데이 목록: 실패 {type(ex).__name__}")
        top = max(ids)
    except Exception as ex:
        print(f"경제투데이 RSS: 실패 {type(ex).__name__}")
        return (old or []), last
    start = max(last + 1, top - 700)
    def one(i):
        u = f"https://www.e-today.kr/news/articleView.html?idxno={i}"
        try:
            pg = get(u, timeout=15).decode("utf-8", "replace")
        except Exception:
            return None
        meta = lambda prop: (re.search(r'property="%s"\s+content="([^"]*)"' % prop, pg) or re.search(r'content="([^"]*)"\s+property="%s"' % prop, pg))
        sec = meta("article:section")
        if not sec or "K-컬" not in sec.group(1):
            return None
        t, d, im = meta("og:title"), meta("og:description"), meta("og:image")
        pub = meta("article:published_time")
        title = strip(t.group(1) if t else "")
        title = re.sub(r"\s*-\s*경제투데이\s*$", "", title)
        return {"t": title[:140], "s": strip(d.group(1) if d else "")[:180], "u": u,
                "img": im.group(1) if im and im.group(1).startswith("https://") else "",
                "d": (pub.group(1).replace("T", " ")[:16] if pub else ""), "keep": 1}
    with ThreadPoolExecutor(8) as ex:
        found = [x for x in ex.map(one, range(top, start - 1, -1)) if x]
    seen, out = set(), []
    for x in sorted(found + (old or []), key=lambda z: z.get("d", ""), reverse=True):
        if x["u"] not in seen:
            seen.add(x["u"]); out.append(x)
    print(f"경제투데이 K-컬쳐: 새로 {len(found)}건, 보관 {len(out[:16])}건 (번호 {start}~{top} 확인)")
    return out[:16], top

def fan_talk():
    talk = {}
    for cat, (_, _, _, subs) in CATS.items():
        for sub in subs:
            try:
                d = json.loads(get(f"https://www.reddit.com/r/{sub}/top.json?t=week&limit=15"))
                n = 0
                for ch in d["data"]["children"]:
                    p = ch["data"]
                    if p.get("over_18") or p.get("stickied") or p.get("spoiler"):
                        continue
                    talk.setdefault(cat, []).append({"t": p["title"][:160], "s": "r/" + sub, "u": "https://www.reddit.com" + p["permalink"],
                                                     "d": dt.datetime.fromtimestamp(p["created_utc"], dt.timezone.utc).strftime("%Y-%m-%d")})
                    n += 1
                    if n >= 5:
                        break
                print(f"팬 이야기 r/{sub}: {n}개")
            except Exception as ex:
                print(f"팬 이야기 r/{sub}: 실패 {type(ex).__name__}")
    return talk


TAGS = {"kpop": ["kpop"], "drama": ["kdrama"], "food": ["koreanfood"], "beauty": ["kbeauty"], "culture": ["korea", "hangul"],
        "travel": ["seoul", "koreatravel"], "webtoon": ["webtoon"], "film": ["koreanfilm", "koreancinema"], "fashion": ["kfashion"],
        "language": ["learnkorean", "koreanlanguage"], "books": ["koreanliterature"], "music": ["koreanmusic"], "heritage": ["hanbok"], "study": ["studyinkorea"], "drinks": ["makgeolli"]}


SPAM = re.compile(r"sponsor|exhibitor|giveaway|discount|promo|coupon|buy now|shop now|for sale|onlyfans|crypto|nft|casino|bet", re.I)


def plain(h):
    h = re.sub(r"<br ?/?>|</p>", " ", h or "")
    h = re.sub(r"<[^>]+>", "", h)
    for a, b in (("&amp;", "&"), ("&lt;", "<"), ("&gt;", ">"), ("&quot;", '"'), ("&#39;", "'")):
        h = h.replace(a, b)
    return re.sub(r"\s+", " ", h).strip()


def fediverse():
    """마스토돈 공개 태그 글(키 없이). 민감·스포일러·답글 제외, 앞부분 140자만."""
    talk = {}
    since = NOW - dt.timedelta(days=14)
    for cat, tags in TAGS.items():
        for tag in tags:
            try:
                n = 0
                for p in json.loads(get(f"https://mastodon.social/api/v1/timelines/tag/{tag}?limit=40")):
                    if p.get("sensitive") or p.get("spoiler_text") or p.get("in_reply_to_id") or p.get("reblog"):
                        continue
                    if dt.datetime.fromisoformat(p["created_at"].replace("Z", "+00:00")) < since:
                        continue
                    t = plain(p.get("content"))
                    if p.get("language") not in ("en", "ko", None) or t.count("#") > 6 or SPAM.search(t):
                        continue
                    if len(t) < 25:
                        continue
                    talk.setdefault(cat, []).append({"t": t[:140] + ("…" if len(t) > 140 else ""), "s": "#" + tag,
                                                     "u": p.get("url") or p.get("uri"), "d": p["created_at"][:10],
                                                     "r": (p.get("favourites_count") or 0) + 2 * (p.get("reblogs_count") or 0)})
                    n += 1
                print(f"팬 이야기 #{tag}: {n}개")
            except Exception as ex:
                print(f"팬 이야기 #{tag}: 실패 {type(ex).__name__}")
    for c in talk:
        talk[c] = sorted(talk[c], key=lambda x: -x["r"])[:8]
        for x in talk[c]:
            del x["r"]
    return talk


def main():
    path = "kwave/data/kfeed.json"
    try:
        old = json.load(open(path, encoding="utf-8"))
    except Exception:
        old = {}
    data = {"updated": dt.datetime.now(KST).strftime("%Y-%m-%d %H:%M KST"), "cats": {}, "videos": {}, "shorts": {}, "fans": {}}
    for key, (qko, qen, _, _) in CATS.items():
        data["cats"][key] = {}
        for lang, q in (("ko", qko), ("en", qen)):
            try:
                data["cats"][key][lang] = news(q, lang)
            except Exception as e:
                print(f"{key}/{lang}: 실패 {type(e).__name__}")
                data["cats"][key][lang] = old.get("cats", {}).get(key, {}).get(lang, [])

    vids = official_videos()
    key = os.environ.get("YT_API_KEY", "").strip()
    print("유튜브 키:", "있음" if key else "없음")
    if key and (NOW.hour < 6 or 12 <= NOW.hour < 18 or os.environ.get("GITHUB_EVENT_NAME") == "workflow_dispatch"):
        for c, lst in fan_videos(key).items():
            vids.setdefault(c, []).extend(lst)
        data["shorts"] = shorts_videos(key)
    elif key:  # 할당량 아끼기: 검색은 하루 2회, 나머지 회차는 지난 결과 유지
        for c, lst in old.get("videos", {}).items():
            vids.setdefault(c, []).extend([x for x in lst if not x.get("o")])
    for c, lst in old.get("videos", {}).items():  # 유튜브가 일시 차단하면 직전 영상 유지(0개로 덮지 않음)
        if not vids.get(c):
            vids[c] = list(lst)
    for c in vids:
        seen, keep = set(), []
        for x in vids[c]:
            if x["v"] not in seen:
                seen.add(x["v"]); keep.append(x)
        data["videos"][c] = keep[:10]
    for c, lst in old.get("shorts", {}).items():  # 검색 안 한 회차·실패 시 직전 쇼츠 유지
        if not data["shorts"].get(c):
            data["shorts"][c] = lst
    fans = fan_talk()
    for c, lst in fediverse().items():
        fans.setdefault(c, []).extend(lst)
    data["fans"] = fans or old.get("fans", {})
    try:
        et, etl = etoday_kculture([x for x in old.get("etoday", []) if x.get("keep")], old.get("etoday_last", 0))
    except Exception as ex:
        print(f"경제투데이: 실패 {type(ex).__name__}"); et, etl = [x for x in old.get("etoday", []) if x.get("keep")], old.get("etoday_last", 0)
    data["etoday"] = et
    data["etoday_last"] = etl

    n = sum(len(v) for c in data["cats"].values() for v in c.values())
    nv = sum(len(v) for v in data["videos"].values())
    nf = sum(len(v) for v in data["fans"].values())
    print(f"소식 {n}개, 영상 {nv}개, 팬 이야기 {nf}개")
    if n == 0:
        raise SystemExit("소식을 하나도 못 모음 — 기존 파일 유지")
    json.dump(data, open(path, "w", encoding="utf-8"), ensure_ascii=False, indent=0)


if __name__ == "__main__":
    main()
