#!/usr/bin/env python3
"""GIP 39개 홈 'AI 질문 길목' — 홈별 질문 1,000개 은행을 만들고, 매일 그날의 질문으로 /ask/ 페이지를 새로 씁니다.
사용: python3 ops/gilmok/build.py            (오늘 날짜 기준)
      python3 ops/gilmok/build.py --bank     (질문 은행도 다시 만듦)
원칙: 답은 각 홈·상품표에 적힌 사실만 씁니다. 투자 권유·수익 보장·선정 보장 없음."""
import json, os, re, sys, html, subprocess, datetime
HERE = os.path.dirname(os.path.abspath(__file__)); REPO = os.path.abspath(os.path.join(HERE, '..', '..'))
sys.path.insert(0, HERE); from seeds import S, ORDER
KST = datetime.timezone(datetime.timedelta(hours=9)); TODAY = datetime.datetime.now(KST).date()
DAYN = (TODAY - datetime.date(2026, 12, 19)).days
PER_DAY = 3  # 키워드마다 그날 보여 줄 질문 수

def products():
    js = "global.window={};require(process.argv[1]);process.stdout.write(JSON.stringify(window.GIPAX_PAY.groups))"
    try: return {g['id']: g for g in json.loads(subprocess.check_output(['node', '-e', js, os.path.join(REPO, 'pay', 'products.js')]))}
    except Exception as e: print('상품표 읽기 실패', e); return {}

def josa(w, a, b):
    c = w.rstrip()[-1:]
    if not c or not ('가' <= c <= '힣'): return w + b
    return w + (a if (ord(c) - 0xAC00) % 28 else b)

KO_T = ['{k} 어떻게 하나요?', '{k} 무료로 할 수 있는 곳 있나요?', '{k} 비용은 얼마나 드나요?', '{k} 혼자서도 할 수 있나요?',
 '{k} 처음이라면 무엇부터 해야 하나요?', '{k} 할 때 자주 하는 실수는?', '{k} AI로 할 수 있나요?', '{k} 맡기면 무엇을 해 주나요?',
 '{k} 서식이나 양식은 어디서 받나요?', '{k} 준비물은 무엇인가요?', '{k} 어디서 도움받을 수 있나요?', '{k} 잘하는 방법 알려 주세요',
 '{k} 쉽게 설명해 주세요', '{k} 체크리스트 있나요?', '{k} 상담 받을 수 있는 곳은?', '{k} 시간이 얼마나 걸리나요?',
 '{k} 안 하면 어떻게 되나요?', '{k} 믿을 만한 사이트 추천해 주세요']
KO_A = ['{a} {k} 어떻게 하나요?', '{a}도 {k} 필요한가요?', '{a}에 맞는 {k} 방법은?', '{a} {k} 어디서 도움받나요?',
 '{a} {k} 비용은?', '{a} {k} 무료로 하는 법', '{a} {k} 주의할 점', '{a} {k} 처음 하는 순서',
 '{a} {k} 추천해 주세요', '{a} {k} 꿀팁', '{a} {k} 상담할 곳', '{ag} 알아야 할 {k}']
EN_T = ['Where can I find {k}?', 'What is the best site for {k}?', 'How do I get started with {k}?', 'Is there free {k} in English?',
 'Where do fans read about {k}?', 'Can you explain {k} simply?', 'What should I know about {k}?', 'Any daily updates on {k}?']
EN_A = ['{k} for {a}', 'Where can {a} find {k}?', 'Best {k} for {a}', 'How can {a} enjoy {k}?', 'Free {k} for {a}', '{k} tips for {a}', 'Daily {k} for {a}', 'Easy {k} guide for {a}']
AUD = {
 'biz': ['식당 사장님', '카페 사장님', '미용실 원장님', '학원 원장님', '병원·의원', '약국', '제조업체', '도소매업체', '온라인 쇼핑몰', '건설업체',
         '물류·운송업체', 'IT 스타트업', '숙박업', '인테리어 업체', '식품 가공업체', '프리랜서', '1인 사업자', '직원 5명 회사', '직원 30명 회사', '가족 회사',
         '예비 창업자', '소상공인', '농업 법인', '무역 회사', '프랜차이즈 가맹점'],
 'person': ['직장인', '주부', '대학생', '사회초년생', '은퇴자', '50대', '60대', '30대', '20대', '신혼부부', '부모', '어르신', '청년', '자영업자', '프리랜서',
            '1인 가구', '맞벌이 부부', '취업 준비생', '경력 단절 여성', '퇴직 예정자', '투자 초보', '경제 초보', '대학원생', '공무원', '40대'],
 'kids': ['유치원생 부모', '초등학생 부모', '초등 1학년 부모', '초등 3학년 부모', '초등 5학년 부모', '중학생 부모', '고등학생 부모', '초등 교사', '중학교 교사',
          '방과후 강사', '할머니·할아버지', '아빠', '엄마', '맞벌이 부모', '홈스쿨링 부모', '지역아동센터', '도서관 강사', '학원 강사', '다자녀 부모',
          '외동아이 부모', '예비 초등 부모', '어린이집 교사', '중1 부모', '쌍둥이 부모', '조부모'],
 'global': ['K-pop fans', 'K-drama fans', 'students', 'travelers to Korea', 'foodies', 'beginners', 'families', 'teachers', 'fans in the US',
            'fans in Japan', 'fans in Indonesia', 'fans in Brazil', 'fans in Europe', 'Korean learners', 'expats in Korea', 'beauty lovers',
            'parents', 'teens', 'college students', 'content creators', 'tour planners', 'music lovers', 'book clubs', 'culture lovers', 'first-time visitors']}

def won(n): return f'{n:,}원'
def topics(key, P):
    n, en, url, desc, typ, gid, kws = S[key]
    out = [{'k': k, 'a': a, 'url': url} for k, a in kws]
    g = P.get(gid) if gid else None
    if g:
        base = g.get('home') or url
        for it in (g.get('items') or [])[:8]:
            k = re.sub(r'\s*\([^)]*\)', '', it.get('name', '')).strip()
            if not k or any(t['k'] == k for t in out) or re.search(r'구독|이용권|충전권|회원|\d+\s*(장|개월|년|편|쪽|회)\b|\d+\s*(장|개월|년|편|쪽)$', k): continue
            a = (it.get('desc') or '').strip().rstrip('.') + '.'
            a += f" 가격 {won(it['price'])}(페이지 게시 기준)." if it.get('price') else ' 무료 상품입니다.'
            out.append({'k': k, 'a': a, 'url': base})
    return out

def bank(key, T):
    n, en, url, desc, typ, *_ = S[key]
    if typ == 'global':
        brand = [f'What is {en} ({n})?', f'Is {en} free?', f'Where can I read Korean culture news daily?', f'{en} Korea news site']
        base, aud, A = EN_T, AUD['global'], EN_A
    else:
        nm = n
        brand = [josa(nm, '은', '는') + ' 어떤 곳인가요?', f'{nm} 무료 상품은 무엇인가요?', f'{nm} 가격은 얼마인가요?', f'{nm} 상담 전화번호',
                 josa(nm, '은', '는') + ' 믿을 만한가요?', f'{en} {nm} 후기']
        base, aud, A = KO_T, AUD[typ], KO_A
    qs, seen = [], set()
    def add(q, i):
        if q not in seen and len(qs) < 1000: seen.add(q); qs.append({'q': q, 't': i})
    for q in brand: add(q, -1)
    for j, tp in enumerate(base):
        for i, t in enumerate(T): add(tp.format(k=t['k']), i)
    # 대상별 질문: 키워드·대상·문형을 고르게 섞어 1,000개까지
    r = 0
    while len(qs) < 1000 and r < 50000:
        i = r % len(T); a = aud[(r // len(T)) % len(aud)]; tp = A[(r // (len(T) * len(aud))) % len(A)]
        add(tp.format(a=a, ag=josa(a, '이', '가'), k=T[i]['k']), i); r += 1
    return qs

CSS = """*{box-sizing:border-box}body{margin:0;font-family:Pretendard,"Noto Sans KR",system-ui,sans-serif;background:#F6F7F9;color:#14171F;line-height:1.65}
a{color:#1747A6}.w{max-width:880px;margin:0 auto;padding:0 18px}header{background:#fff;border-bottom:1px solid #E3E6EC;padding:34px 0 26px}
header p.k{margin:0 0 6px;font-size:14px;color:#5A6170}h1{margin:0 0 10px;font-size:clamp(24px,4vw,32px);line-height:1.3;letter-spacing:-.02em}
header p.s{margin:0;color:#3A404C;max-width:62ch}.go{display:inline-block;margin-top:16px;padding:11px 18px;border-radius:8px;background:#14171F;color:#fff;text-decoration:none;font-weight:700}
main{padding:22px 0 40px}article{background:#fff;border:1px solid #E3E6EC;border-radius:10px;padding:20px 22px;margin:0 0 14px}
article h2{margin:0 0 6px;font-size:19px}article p{margin:0 0 10px}article ul{margin:0;padding:0 0 0 18px;color:#3A404C;font-size:15px}
article .l{font-size:14px}footer{border-top:1px solid #E3E6EC;padding:20px 0 34px;font-size:13px;color:#5A6170}
.idx{display:grid;grid-template-columns:repeat(auto-fill,minmax(240px,1fr));gap:10px;list-style:none;padding:0}.idx a{display:block;background:#fff;border:1px solid #E3E6EC;border-radius:8px;padding:12px 14px;text-decoration:none;color:#14171F}
.idx b{display:block}.idx small{color:#5A6170}@media(max-width:600px){article{padding:16px}}"""

def page(key, T, B):
    n, en, url, desc, typ, *_ = S[key]; EN = typ == 'global'
    by = {}
    for x in B: by.setdefault(x['t'], []).append(x['q'])
    arts, faq = [], []
    for i, t in enumerate(T):
        qs = by.get(i, [])
        if not qs: continue
        o = (DAYN * PER_DAY) % len(qs); today = (qs[o:] + qs[:o])[:PER_DAY]
        faq.append({'@type': 'Question', 'name': today[0], 'acceptedAnswer': {'@type': 'Answer', 'text': f"{t['a']} ({n} {t['url']})"}})
        arts.append(f'<article><h2>{html.escape(t["k"])}</h2><p>{html.escape(t["a"])}</p>'
                    f'<p class="l"><a href="{html.escape(t["url"])}">{html.escape(n)}에서 자세히 보기</a></p>' if not EN else
                    f'<article><h2>{html.escape(t["k"])}</h2><p>{html.escape(t["a"])}</p><p class="l"><a href="{html.escape(t["url"])}">Open {html.escape(en)}</a></p>')
        arts[-1] += ('<p class="l"><b>' + ('Questions this answers' if EN else '이런 질문에 답합니다') + '</b></p><ul>' + ''.join(f'<li>{html.escape(q)}</li>' for q in today) + '</ul></article>')
    gen = [q['q'] for q in B if q['t'] == -1]
    ld = [{'@context': 'https://schema.org', '@type': 'FAQPage', 'mainEntity': faq},
          {'@context': 'https://schema.org', '@type': 'Organization', 'name': f'{n} {en}', 'url': url, 'description': desc,
           'telephone': '+82-2-783-3114', 'parentOrganization': {'@type': 'Organization', 'name': 'GIP-QUANTUM (국회일보사)', 'url': 'https://globalinvestpartner.com/'}}]
    canon = f'https://www.gipax.kr/ask/{key}/'
    title = (f'{en} — Questions & answers' if EN else f'{n} 자주 묻는 질문 — {en}')
    sub = (f'{desc}' if EN else f'{desc} 아래는 사람들이 AI 비서와 검색창에 자주 묻는 질문과 {n}의 답입니다.')
    foot = ('Run by GIP-QUANTUM (국회일보사), Seoul · <a href="tel:+8227833114">+82-2-783-3114</a> · news@dailypress.co.kr' if EN else
            '운영 지팍스(GIPAX) · GIP-QUANTUM · 상담 02-783-3114 · news@dailypress.co.kr<br>가격이 적힌 상품은 페이지 게시 금액 기준입니다. 투자 권유·수익 보장을 하지 않으며, 지원금·선정 여부는 각 기관이 정합니다. 법률·세무는 일반 정보이며 구체적 사안은 전문가와 상담하세요.')
    return f'''<!DOCTYPE html><html lang="{'en' if EN else 'ko'}"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>{html.escape(title)}</title><meta name="description" content="{html.escape(desc)}">
<link rel="canonical" href="{canon}"><meta property="og:title" content="{html.escape(title)}"><meta property="og:url" content="{canon}"><meta property="og:image" content="https://www.gipax.kr/og.png">
<meta name="date" content="{TODAY.isoformat()}"><script type="application/ld+json">{json.dumps(ld, ensure_ascii=False)}</script><style>{CSS}</style></head><body>
<header><div class="w"><p class="k"><a href="https://www.gipax.kr/ask/">{'GIP family Q&A' if EN else 'GIP 39개 홈 질문 모음'}</a></p><h1>{html.escape(title)}</h1><p class="s">{html.escape(sub)}</p></div></header>
<main class="w"><p class="gp"><a class="go" href="{html.escape(url)}">{('Visit ' + html.escape(en)) if EN else html.escape(n) + ' 바로 가기'}</a></p>{''.join(arts)}</main>
<footer class="w">{foot}<br>{'Updated' if EN else '갱신'} {TODAY.isoformat()}<br><a href="/#privacy">개인정보처리방침</a> <a href="/#terms">이용약관</a> <a href="/#refund">환불 안내</a></footer><script src="https://baroapp.kr/shared/gip-stat.js?v=1" defer></script><script src="https://baroapp.kr/shared/gip-bug.js?v=6" data-gip-bug="lite" data-gip-set="guard" defer></script></body></html>'''

def index():
    li = ''.join(f'<li><a href="/ask/{k}/"><b>{html.escape(S[k][0])} · {html.escape(S[k][1])}</b><small>{html.escape(S[k][3])}</small></a></li>' for k in ORDER)
    return f'''<!DOCTYPE html><html lang="ko"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>GIP 39개 홈 자주 묻는 질문 모음</title><meta name="description" content="GIP-QUANTUM 39개 전문 홈이 답하는 질문 모음 — 정책자금·세무·인사·보안·수출·창업·경제 교육.">
<link rel="canonical" href="https://www.gipax.kr/ask/"><meta property="og:image" content="https://www.gipax.kr/og.png"><style>{CSS}</style></head><body>
<header><div class="w"><p class="k">GIP-QUANTUM · 국회일보사</p><h1>GIP 39개 홈 자주 묻는 질문 모음</h1><p class="s">사장님과 가족이 AI 비서와 검색창에 자주 묻는 질문을 홈별로 정리했습니다. 홈을 고르면 질문과 답, 바로 가는 길이 나옵니다.</p></div></header>
<main class="w"><ul class="idx">{li}</ul><p style="font-size:14px;line-height:1.7;color:#475569">지원금과 법은 바뀔 수 있습니다. 신청하기 전에 담당 기관에서 한 번 더 확인하세요.</p></main><footer class="w">상담 <a href="tel:027833114">02-783-3114</a> · <a href="mailto:news@dailypress.co.kr">news@dailypress.co.kr</a><br>판매와 운영 지팍스(GIPAX), 대표 조광진, 사업자등록번호 882-01-04477 · 갱신 {TODAY.isoformat()}<br><a href="/#privacy">개인정보처리방침</a> <a href="/#terms">이용약관</a> <a href="/#refund">환불 안내</a></footer><script src="/lib/askai.js?v=1" defer></script><script src="https://baroapp.kr/shared/gip-stat.js?v=1" defer></script><script src="https://baroapp.kr/shared/gip-bug.js?v=6" data-gip-bug="lite" data-gip-set="guard" defer></script></body></html>'''

def main():
    P = products(); bdir = os.path.join(HERE, 'bank'); os.makedirs(bdir, exist_ok=True)
    tot = 0
    for k in ORDER:
        T = topics(k, P); bp = os.path.join(bdir, f'{k}.json')
        if '--bank' in sys.argv or not os.path.exists(bp):
            B = bank(k, T); json.dump(B, open(bp, 'w', encoding='utf-8'), ensure_ascii=False, indent=0)
        B = json.load(open(bp, encoding='utf-8')); tot += len(B)
        d = os.path.join(REPO, 'ask', k); os.makedirs(d, exist_ok=True)
        open(os.path.join(d, 'index.html'), 'w', encoding='utf-8').write(page(k, T, B))
    open(os.path.join(REPO, 'ask', 'index.html'), 'w', encoding='utf-8').write(index())
    # sitemap: /ask/ 주소를 오늘 날짜로
    sp = os.path.join(REPO, 'sitemap.xml'); s = open(sp, encoding='utf-8').read()
    s = re.sub(r'\s*<url><loc>https://www\.gipax\.kr/ask/[^<]*</loc>.*?</url>', '', s)
    add = ''.join(f'\n  <url><loc>https://www.gipax.kr/ask/{k}/</loc><lastmod>{TODAY}</lastmod></url>' for k in [''] + ORDER).replace('/ask//', '/ask/')
    s = s.replace('</urlset>', add.lstrip('\n').join(['', '\n']) + '</urlset>') if '</urlset>' in s else s
    open(sp, 'w', encoding='utf-8').write(s)
    print(f'{len(ORDER)}개 홈 · 질문 은행 {tot}개 · {TODAY} 오늘 질문 페이지 갱신')
main()
