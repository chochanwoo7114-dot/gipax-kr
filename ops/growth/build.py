#!/usr/bin/env python3
"""GIP 모멘텀 — 중소기업 지원 백화점·5단 원형 시너지 로드맵·유니콘 성장 지원(투자 준비)·감사 물풍선 페이지 생성 → gipax.kr/growth/
상품 출처: baroapp-kr/ops/growth24/products.py(각 홈 공개 가격) + gipax-kr/pay/products.js(결제 센터) + ops/marketing30/profiles.py(무료 상품)."""
import os, sys, json, html, math, re, subprocess
HERE = os.path.dirname(os.path.abspath(__file__)); GX = os.path.dirname(os.path.dirname(HERE)); ROOT = os.path.dirname(GX)
E = html.escape
CSS = open(os.path.join(HERE, 'style.css'), encoding='utf-8').read()
sh = open(f'{ROOT}/baroapp-kr/shared/gip-shared.js', encoding='utf-8').read(); j = sh.index('var FAM = '); FAM = json.loads(sh[j + 10:sh.index('];', j) + 1])
src = open(f'{ROOT}/baroapp-kr/ops/growth24/products.py', encoding='utf-8').read(); i = src.index('P = ['); ns = {}; exec(src[:src.index('\n]\n', i) + 3], ns); P = ns['P']
sys.path.insert(0, f'{ROOT}/baroapp-kr/ops/marketing30'); from profiles import H30
PAY = json.loads(subprocess.check_output(['node', '-e', "global.window={};require(process.argv[1]);console.log(JSON.stringify(window.GIPAX_PAY.groups))", f'{GX}/pay/products.js']))
MAP = {'GIP 지주': 0, '인텔코어': 1, '큐렌즈': 2, 'ALL-ACCESS': 3, '뉴스엔진': 4, '마이이북스토어': 5, '바로앱': 6, '키즈머니': 8, '보조24': 9,
       '정책자금': 10, '나홀로사장': 11, '비즈오토': 12, 'GIP-AITX': 13, '에이전트빌드': 14, '콘텐츠팩토리': 15, '크리에이터스쿨': 16, 'K-메디투어': 17,
       '삶의 신호': 18, '뷰티수출관': 19, '다국어 영상': 20, '맡김AI': 21, 'GIP 보안관': 22, 'AI 웹스튜디오': 23}
PAYMAP = {'law': 25, 'tax': 26, 'insa': 27, 'baddon': 28, 'jodal': 29, 'safety': 31, 'mtg': 21, 'margin': 7, 'ceo': 13, 'together': 32, 'stock': 33, 'halfday': 34, 'export': 35, 'review': 36, 'ieum': 37, 'ceoclass': 38}
STAGES = [('1단 무료로 시작', '써 보고 믿게 되는 단계 — 무료 상품', '#0E7C66'),
          ('2단 첫 구매', '당장 필요한 문제 하나를 작은 금액으로 해결', '#1F4FD1'),
          ('3단 반복 이용', '이용권·구독으로 매달 일이 줄어드는 단계', '#6D28D9'),
          ('4단 성장 구축', '자동화·홈페이지·상담원 등 회사 체계를 세우는 단계', '#B4400A'),
          ('5단 도약', '해외·IR·투자 준비로 다음 단계를 여는 단계', '#C9A227')]
LEAP = re.compile(r'IR|투자|수출|해외|다국어|유니콘|M&A|승계|글로벌|더빙|보도자료')
REP = re.compile(r'구독|이용권|월 |멤버십|PASS|패스|회원')
def clean(t): return re.sub(r'\s*\((신상품)\)', '', str(t)).strip()
def stage(name, kind, price):
    if LEAP.search(name): return 4
    if REP.search(name) or '구독' in kind: return 2
    if price >= 50000 or kind in ('B2B고가', 'B2B중가'): return 3
    return 1
won = lambda n: format(int(n), ',') + '원'
cells = {k: [[] for _ in range(5)] for k in range(len(FAM))}
for h in H30:
    if h[1] < len(FAM): cells[h[1]][0].append((clean(h[6]), '무료', FAM[h[1]][0]))
# 2026-12-19: 핀게임 자리(7)는 남는장사, 32~38은 신규 7곳 — 무료 상품
FREE_NEW = {7: '납품대금 연동 계산·고정비 진단', 32: '묶음 견적 요청서 만들기', 33: '재고 보유 비용 계산', 34: '임원 연봉과 반나절 비교', 35: '수출 준비도 1분 진단', 36: '리뷰 답글 초안 만들기', 37: '승계 준비 진단 10문항', 38: '내 고민 4주 수업표'}
for k, t in FREE_NEW.items():
    if k < len(FAM): cells[k][0] = [(t, '무료', FAM[k][0])]
# 서로사줘·고정비 절감·공동구매·재고 처분은 성과 수수료형(결제 상품 아님)
for k, t, lab in [(7, '서로사줘 거래 연결', '성사 금액의 3%'), (7, '고정비 절감 대행', '절감액의 30%·12개월'), (32, '공동구매 묶음 견적', '회원 수수료 0원'), (33, '기업 간 재고 처분', '판매 금액의 8%')]:
    if k < len(FAM): cells[k][1].append((t, lab, FAM[k][0]))
for home, name, kind, bill, price, label, memo in P:
    k = MAP.get(home)
    if k is None: continue
    cells[k][stage(name, kind, price)].append((clean(name), clean(label).split('(')[0].strip() or won(price), FAM[k][0]))
for g in PAY:
    k = PAYMAP.get(g['id'])
    if k is None: continue
    for it in g['items']:
        if g['id'] == 'mtg' and '충전권' in it['name']: continue
        cells[k][stage(it['name'], '', it['price'])].append((it['name'], won(it['price']) + ' 결제', 'https://www.gipax.kr/pay/#' + it['id']))
TOTAL = sum(len(c) for v in cells.values() for c in v[1:]); FREE = sum(len(v[0]) for v in cells.values())
# ── 5단 원형 시너지 로드맵(SVG): 가운데 GIP, 바깥으로 1~5단, N개 부채꼴 = N개 홈
C, R0, RW = 450, 78, 62; N = len(FAM)
def arc(r1, r2, a1, a2):
    p = lambda r, a: (C + r * math.cos(a), C + r * math.sin(a))
    x1, y1 = p(r2, a1); x2, y2 = p(r2, a2); x3, y3 = p(r1, a2); x4, y4 = p(r1, a1)
    return f'M{x1:.1f},{y1:.1f}A{r2},{r2} 0 0 1 {x2:.1f},{y2:.1f}L{x3:.1f},{y3:.1f}A{r1},{r1} 0 0 0 {x4:.1f},{y4:.1f}Z'
svg = []
for k, m in enumerate(FAM):
    a1 = -math.pi / 2 + 2 * math.pi * k / N + .006; a2 = -math.pi / 2 + 2 * math.pi * (k + 1) / N - .006
    for s in range(5):
        n = len(cells[k][s]); col = STAGES[s][2]; op = .18 if n == 0 else min(1, .45 + n * .14)
        svg.append(f'<path d="{arc(R0 + s * RW + 2, R0 + (s + 1) * RW, a1, a2)}" fill="{col}" fill-opacity="{op:.2f}" class="cell" data-k="{k}" data-s="{s}"><title>{E(m[3])} · {STAGES[s][0]} {n}개</title></path>')
    am = (a1 + a2) / 2; rl = R0 + 5 * RW + 10; x, y = C + rl * math.cos(am), C + rl * math.sin(am); deg = math.degrees(am)
    flip = 90 < (deg % 360) < 270
    svg.append(f'<text x="{x:.1f}" y="{y:.1f}" class="lb" transform="rotate({deg + (180 if flip else 0):.1f} {x:.1f} {y:.1f})" text-anchor="{"end" if flip else "start"}" dominant-baseline="middle" data-k="{k}">{E(m[3])}</text>')
for s in range(5):
    r = R0 + s * RW + RW / 2
    svg.append(f'<text x="{C}" y="{C - r + 4:.0f}" class="sl">{s + 1}단</text>')
svg.append(f'<circle cx="{C}" cy="{C}" r="{R0 - 4}" fill="#0B192C"/><text x="{C}" y="{C - 6}" class="ct">GIP</text><text x="{C}" y="{C + 16}" class="ct2">39개 홈</text>')
SVG = f'<svg viewBox="-70 -40 1040 980" role="img" aria-label="39개 홈 상품 5단 원형 시너지 로드맵" id="rmap">{"".join(svg)}</svg>'
DATA = json.dumps({'fam': [[m[3], m[0]] for m in FAM], 'st': [s[0] for s in STAGES], 'cells': {k: v for k, v in cells.items()}}, ensure_ascii=False)

WHY = [('찾아다니는 시간이 사라집니다', '세무·노무·법률·안전·자금·마케팅을 따로 찾지 않아도 39개 홈이 한 창구로 이어집니다.'),
       ('작은 회사에 맞춘 크기', '큰 회사용 솔루션이 아니라 직원 몇 명인 회사가 오늘 바로 쓰는 도구와 서식입니다.'),
       ('무료로 먼저 써 봅니다', '홈마다 무료 상품이 있어 결과를 먼저 확인하고, 필요할 때만 결제합니다.'),
       ('한 번 입력, 여러 홈에서 이어서', '한 홈의 결과가 다음 홈의 출발점이 되도록 길을 이어 두었습니다.'),
       ('법의 선을 지킵니다', '노무 대리·세무 대리·법률 사무·채권추심·투자 중개는 하지 않고, 스스로 할 수 있게 돕습니다.')]
ONE = [('창구 하나', '안내 데스크 전화 02-783-3114 하나로 39개 홈 문의'), ('결제 하나', '결제 센터 한 곳에서 모든 홈 상품 결제·영수증'),
       ('기록 하나', '진단·점검 결과를 내 기기에 남기고 다음 홈에서 이어서'), ('길 하나', '무료 → 첫 구매 → 반복 이용 → 성장 → 도약, 5단 성장 길'),
       ('약속 하나', '지어낸 숫자·후기 없이, 근거와 기준일을 함께')]
MOD = [('무료로 시작', '39개 홈의 무료 상품으로 회사의 현재를 진단합니다.', '신뢰'), ('첫 구매', '가장 급한 문제 하나를 작은 금액으로 해결합니다.', '해결'),
       ('반복 이용', '이용권·구독으로 매달 반복되는 일을 덜어 냅니다.', '시간'), ('성장 구축', '자동화·홈페이지·상담원·보안으로 회사 체계를 세웁니다.', '체계'),
       ('도약', '해외 판로·IR 자료·투자 준비로 다음 무대를 엽니다.', '확장')]
FLY = [('CEO의 성과', '한 회사가 시간을 아끼고 매출 길을 넓힙니다.'), ('동의받은 사례', '그 경험을 동의받아 실제 사례로 소개합니다.'),
       ('새로운 CEO', '사례를 본 다른 CEO가 무료 상품으로 시작합니다.'), ('39개 홈 개선', '이용 의견과 물풍선 응원으로 무료 상품이 더 좋아집니다.')]
PROM = ['지어낸 숫자·후기·이용자 수를 쓰지 않습니다', '투자 권유·수익 약속을 하지 않습니다', '전문 자격이 필요한 일은 전문가에게 연결합니다',
        '가격과 포함 내용을 결제 전에 모두 공개합니다', '무료 상품은 결제 없이 끝까지 쓸 수 있게 둡니다', '받은 의견과 응원은 무료 상품 개선에 먼저 씁니다']
Q = [('팀', ['창업자(대표)가 이 일에 전업으로 매달리고 있다', '핵심 역할(제품·영업·운영)을 맡을 사람이 정해져 있다', '지분 구조와 공동 창업자 약정이 문서로 있다', '외부 자문·멘토가 1명 이상 있다']),
     ('시장·고객', ['돈을 내는 고객이 누구인지 한 문장으로 말할 수 있다', '시장 규모를 공식 통계로 설명할 수 있다', '경쟁 서비스와 다른 점을 3가지 말할 수 있다', '실제 고객 인터뷰·사용 기록이 있다']),
     ('지표·매출', ['매출 또는 사용자 지표를 매달 기록하고 있다', '고객 한 명을 데려오는 비용을 알고 있다', '재구매·재방문 비율을 알고 있다', '최근 6개월 지표가 늘고 있다']),
     ('재무·법무', ['법인 또는 사업자 등록과 4대 보험·세금 신고가 정리돼 있다', '재무제표(또는 장부)를 바로 보여 줄 수 있다', '지식재산권(상표·특허·저작권) 정리가 돼 있다', '주요 계약서가 문서로 보관돼 있다']),
     ('IR 자료', ['10장 안팎의 IR 자료(문제·해결·시장·사업 모델·팀·자금 계획)가 있다', '필요 자금과 쓰임새를 숫자로 설명할 수 있다', '3년 매출 계획의 가정을 설명할 수 있다', '3분 안에 회사를 소개할 수 있다'])]
FUND = [('자기 자금·매출', '창업자 자금과 첫 매출로 버팁니다. 지출을 줄이고 무료 도구로 시작합니다.', '세무도움 · 인사도움 · 일손덜기'),
        ('정책자금·보증', '중소벤처기업진흥공단 정책자금, 신용·기술보증기금 보증을 확인합니다.', '정책자금 · 보조24'),
        ('창업 지원·TIPS', '창업 지원 사업과 민간 투자 연계형 기술창업 지원(TIPS)을 준비합니다.', 'AI 창업스쿨 · 유니콘패스'),
        ('엔젤·크라우드펀딩', '엔젤 투자, 금융위원회에 등록된 온라인소액투자중개업자를 통한 크라우드펀딩을 검토합니다.', '뉴스엔진 IR · 콘텐츠방앗간'),
        ('벤처캐피털', '시드·시리즈 투자를 위해 지표와 IR 자료를 갖추고 회사가 직접 투자사와 만납니다.', '유니콘패스 · 뉴스엔진'),
        ('성장·회수', '해외 확장, 전략적 제휴, 인수합병·상장 같은 다음 단계를 준비합니다.', '뷰티수출관 · 다국어 영상 · 일손덜기 M&A')]
IR = ['문제 — 고객이 겪는 문제를 한 장으로', '해결 — 우리 제품이 푸는 방식', '시장 — 공식 통계로 본 시장 규모', '고객·지표 — 실제 기록된 숫자만',
      '사업 모델 — 누가 얼마를 왜 내는가', '경쟁 — 다른 점 3가지', '팀 — 맡은 역할과 경력', '자금 계획 — 필요 금액과 쓰임새', '로드맵 — 12~18개월 목표', '위험과 대응 — 솔직하게']
ORG = [('K-Startup 창업지원포털', 'https://www.k-startup.go.kr/'), ('TIPS(민간투자주도형 기술창업지원)', 'https://www.jointips.or.kr/'),
       ('한국벤처투자', 'https://www.kvic.or.kr/'), ('중소벤처기업진흥공단', 'https://www.kosmes.or.kr/'), ('기술보증기금', 'https://www.kibo.or.kr/'),
       ('신용보증기금', 'https://www.kodit.co.kr/'), ('크라우드넷(크라우드펀딩 공시)', 'https://www.crowdnet.or.kr/')]
BAL = [('BAL-1', 1, 1000, '감사 카드 + GIP 39개 홈 무료 상품 지도'), ('BAL-5', 5, 5000, '+ 2027 작은 회사 1년 달력(세무·노무·안전)'),
       ('BAL-10', 10, 10000, '+ 투자 준비 IR 10장 템플릿'), ('BAL-30', 30, 30000, '+ CEO 4대 점검표 묶음(안전·노무·세무·보안)'),
       ('BAL-100', 100, 100000, '+ 회사 맞춤 5단 성장 진단 리포트 1회')]

why = ''.join(f'<li><b>{E(a)}</b><span>{E(b)}</span></li>' for a, b in WHY)
one = ''.join(f'<li><b>{E(a)}</b><span>{E(b)}</span></li>' for a, b in ONE)
legend = ''.join(f'<li><i style="background:{c}"></i><b>{E(t)}</b><span>{E(d)}</span></li>' for t, d, c in STAGES)
mod = ''.join(f'<li><em>{n + 1}단</em><b>{E(a)}</b><span>{E(b)}</span><small>{E(c)}</small></li>' for n, (a, b, c) in enumerate(MOD))
fly = ''.join(f'<li><b>{E(a)}</b><span>{E(b)}</span></li>' for a, b in FLY)
prom = ''.join(f'<li>{E(p)}</li>' for p in PROM)
qn = 0; qs = ''
for area, items in Q:
    qs += f'<fieldset class="qa"><legend>{E(area)}</legend>'
    for t in items:
        qs += f'<label class="qi"><input type="checkbox" class="q" data-a="{E(area)}"> {E(t)}</label>'; qn += 1
    qs += '</fieldset>'
fund = ''.join(f'<li><em>{n + 1}</em><b>{E(a)}</b><span>{E(b)}</span><small>GIP에서 돕는 곳: {E(c)}</small></li>' for n, (a, b, c) in enumerate(FUND))
ir = ''.join(f'<li><label><input type="checkbox" class="ir"> {E(t)}</label></li>' for t in IR)
org = ''.join(f'<li><a href="{u}" rel="noopener" target="_blank">{E(n)}</a></li>' for n, u in ORG)
BUND = [('ALL-CEO3', '올인원 3종', '인사·세무·안전', 179000, 250690), ('ALL-CEO6', '올인원 5종', '인사·세무·법률·받을돈·안전', 349000, 488590), ('ALL-CEOPRO', '올인원 PRO', '5종 + 조달도움', 549000, 807590)]
bund = ''.join(f'<a class="bl" style="border-color:#0B192C;color:#0B192C" href="https://www.gipax.kr/pay/#{i}"><b>{E(n)}</b><span class="gift">{E(d)} 1년</span><small>{won(p)}</small><span class="gift">따로 사면 {won(o)}</span></a>' for i, n, d, p, o in BUND)
bal = ''.join(f'<a class="bl" href="https://www.gipax.kr/pay/#{i}"><span class="bb">💧×{n}</span><b>물풍선 {n}개</b><small>{won(p)}</small><span class="gift">🎁 {E(g)}</span></a>' for i, n, p, g in BAL)

H = f'''<!doctype html>
<html lang="ko">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>GIP 모멘텀 — 중소기업 지원 백화점, 39개 홈으로 CEO와 함께 크는 유니콘 성장 지원 | GIP</title>
<meta name="description" content="세무·노무·법률·안전·자금·마케팅·해외까지 중소기업에 필요한 39개 서비스를 한곳에. 5단 성장 로드맵, 투자 준비 진단, 감사 물풍선까지 GIP 39개 홈이 CEO와 함께 성장합니다.">
<meta property="og:type" content="website"><meta property="og:title" content="GIP 모멘텀 — 중소기업 지원 백화점">
<meta property="og:description" content="중소기업에 필요한 39개 서비스를 한곳에서, 무료로 시작해 도약까지.">
<meta property="og:url" content="https://www.gipax.kr/growth/"><meta property="og:image" content="https://baroapp.kr/brand/family/gip.webp"><meta property="og:site_name" content="GIP 지팍스 오르빗">
<meta name="theme-color" content="#0B192C">
<link rel="canonical" href="https://www.gipax.kr/growth/">
<link rel="icon" href="https://baroapp.kr/brand/family/gip.webp">
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=IBM+Plex+Sans+KR:wght@400;500;600;700&display=swap">
<style>{CSS}
.hero{{background:linear-gradient(160deg,#0B192C,#16294A);color:#F8F9FA}}.hero h1{{color:#fff}}html body .hero p.sub{{color:#D3DCEA}}.hero .btn{{background:var(--gold);color:#0B192C}}.hero .btn.line{{background:transparent;color:#fff;border-color:var(--gold)}}
.hero .kick{{display:inline-block;font-weight:700;color:#F3E7C0;margin-bottom:8px}}.hero .w{{display:block}}.hero h1{{max-width:880px}}
.cards{{list-style:none;padding:0;margin:18px 0 0;display:grid;grid-template-columns:repeat(auto-fill,minmax(210px,1fr));gap:10px}}.cards li{{background:#fff;border:1px solid var(--rule);border-top:4px solid var(--gold);border-radius:10px;padding:14px 16px}}.cards b{{display:block;color:#0B192C;margin-bottom:4px}}.cards span{{color:var(--sub);font-size:14.5px;line-height:1.6}}
.one li{{border-top-color:#0B192C}}
.rm{{display:grid;grid-template-columns:minmax(0,1fr) 340px;gap:18px;align-items:start;margin-top:18px}}#rmap{{width:100%;height:auto;background:#fff;border:1px solid var(--rule);border-radius:14px}}
#rmap .cell{{cursor:pointer;stroke:#fff;stroke-width:1}}#rmap .cell:hover,#rmap .cell.on{{stroke:#0B192C;stroke-width:2.5}}#rmap .lb{{font-size:13px;font-weight:600;fill:#0B192C;cursor:pointer}}#rmap .lb.on{{fill:#8A6D0B;font-weight:800}}#rmap .sl{{font-size:12px;fill:#fff;font-weight:700;text-anchor:middle;pointer-events:none}}#rmap .ct{{fill:#F3E7C0;font-size:26px;font-weight:800;text-anchor:middle}}#rmap .ct2{{fill:#fff;font-size:13px;text-anchor:middle}}
.rp{{background:#fff;border:1px solid var(--rule);border-radius:14px;padding:16px;position:sticky;top:70px;max-height:80vh;overflow:auto}}.rp h3{{margin:0 0 4px}}.rp h4{{margin:12px 0 4px;font-size:15px}}.rp ul{{margin:0;padding-left:18px}}.rp li{{font-size:14px;margin:3px 0}}.rp li small{{color:var(--sub)}}
.lg{{list-style:none;padding:0;margin:14px 0 0;display:grid;grid-template-columns:repeat(5,minmax(0,1fr));gap:8px}}.lg li{{background:#fff;border:1px solid var(--rule);border-radius:10px;padding:10px 12px}}.lg i{{display:inline-block;width:12px;height:12px;border-radius:3px;margin-right:6px;vertical-align:-1px}}.lg b{{font-size:14.5px}}.lg span{{display:block;font-size:13px;color:var(--sub);line-height:1.5}}
.mod{{list-style:none;padding:0;margin:18px 0 0;display:grid;grid-template-columns:repeat(5,minmax(0,1fr));gap:10px}}.mod li{{background:#0B192C;color:#fff;border-radius:12px;padding:16px}}.mod em{{font-style:normal;color:var(--gold);font-weight:700}}.mod b{{display:block;font-size:18px;margin:2px 0 6px}}.mod span{{display:block;color:#C9D3E3;font-size:14px;line-height:1.6}}.mod small{{display:inline-block;margin-top:8px;background:var(--gold);color:#0B192C;border-radius:999px;padding:2px 10px;font-weight:700}}
.fly{{list-style:none;padding:0;margin:16px 0 0;display:grid;grid-template-columns:repeat(4,minmax(0,1fr));gap:10px;counter-reset:f}}.fly li{{background:#fff;border:1px solid var(--rule);border-radius:10px;padding:14px;position:relative}}.fly li:not(:last-child)::after{{content:"→";position:absolute;right:-12px;top:40%;color:var(--gold);font-weight:800}}.fly b{{display:block}}.fly span{{font-size:14px;color:var(--sub)}}
.prom{{columns:2;margin:14px 0 0;padding-left:20px}}.prom li{{margin:4px 0}}
.inv{{display:grid;grid-template-columns:minmax(0,1.2fr) minmax(0,1fr);gap:18px;margin-top:16px}}.qa{{border:1px solid var(--rule);border-radius:10px;background:#fff;margin:0 0 10px;padding:10px 14px}}.qa legend{{font-weight:700;padding:0 6px}}.qi{{display:block;font-size:14.5px;margin:5px 0;cursor:pointer}}
.score{{background:#0B192C;color:#fff;border-radius:12px;padding:18px;position:sticky;top:70px}}.score b.big2{{display:block;font-size:30px;color:var(--gold)}}.score p{{color:#D3DCEA}}.score ul{{padding-left:18px;color:#D3DCEA;font-size:14px}}
.fund{{list-style:none;padding:0;margin:16px 0 0;display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:10px}}.fund li{{background:#fff;border:1px solid var(--rule);border-left:5px solid var(--gold);border-radius:10px;padding:14px}}.fund em{{font-style:normal;font-weight:800;color:#8A6D0B}}.fund b{{display:block}}.fund span{{display:block;font-size:14px;color:var(--sub)}}.fund small{{display:block;margin-top:6px;color:#0B192C;font-size:13px}}
.irl{{list-style:none;padding:0;margin:12px 0 0;display:grid;grid-template-columns:1fr 1fr;gap:6px}}.irl li{{background:#fff;border:1px solid var(--rule);border-radius:8px;padding:8px 12px;font-size:14.5px}}
.org{{display:flex;flex-wrap:wrap;gap:8px;list-style:none;padding:0;margin:12px 0 0}}.org a{{display:inline-block;padding:8px 12px;border:1px solid #0B192C;border-radius:999px;text-decoration:none;color:#0B192C;font-size:14px;background:#fff}}
.bal{{background:linear-gradient(160deg,#E0F2FE,#F0F9FF)}}.bls{{display:grid;grid-template-columns:repeat(5,minmax(0,1fr));gap:10px;margin-top:16px}}.bl{{display:flex;flex-direction:column;align-items:center;gap:4px;background:#fff;border:2px solid #0284C7;border-radius:14px;padding:16px 8px;text-decoration:none;color:#0C4A6E}}.bl:hover,.bl:focus-visible{{background:#0284C7;color:#fff}}.bl .bb{{font-size:22px}}.bl small{{font-weight:700}}.bl .gift{{margin-top:6px;font-size:12.5px;line-height:1.45;text-align:center;word-break:keep-all}}
.disc{{background:#FFF8E1;border-left:5px solid var(--gold);padding:12px 16px;border-radius:8px;font-size:14px;color:#3D3A2A;margin-top:16px}}
@media(max-width:980px){{.rm,.inv{{grid-template-columns:1fr}}.rp,.score{{position:static}}.mod{{grid-template-columns:1fr 1fr}}.lg{{grid-template-columns:1fr 1fr}}.fund{{grid-template-columns:1fr 1fr}}.fly{{grid-template-columns:1fr 1fr}}.fly li::after{{display:none}}}}
@media(max-width:560px){{.mod,.lg,.fund,.irl{{grid-template-columns:1fr}}.bls{{grid-template-columns:1fr 1fr}}.prom{{columns:1}}#rmap .lb{{font-size:15px}}}}
</style>
</head>
<body>
<a class="skip" href="#main">본문 바로가기</a>
<header class="top"><div class="w">
<a class="brand" href="#top" aria-label="GIP 모멘텀 처음으로"><img src="https://baroapp.kr/brand/family/gip.webp" alt="" width="38" height="38"><span><b>GIP 모멘텀</b><small>중소기업 지원 백화점</small></span></a>
<nav class="gnb" aria-label="주 메뉴"><a href="#why">왜 백화점인가</a><a href="#road">5단 로드맵</a><a href="#model">성장 모델</a><a href="#invest">유니콘 성장 지원</a><a href="#bundle">올인원 이용권</a><a href="#balloon">감사 물풍선</a><a class="cta" href="#invest">투자 준비 진단</a></nav>
</div></header>
<main id="main">
<section class="hero" id="top"><div class="w">
<span class="kick">GIP 39개 홈 · 중소기업 지원 백화점</span>
<h1>사장님 혼자 다 찾아다니지 마세요.<br>필요한 39가지가 한곳에 있습니다.</h1>
<p class="sub">세금·직원·계약·안전·자금·홍보·해외 진출까지, 작은 회사가 부딪히는 문제마다 따로 업체를 찾던 시간을 없앴습니다. 무료로 먼저 써 보고, 필요한 만큼만, 한 창구에서. 회사가 크는 만큼 GIP 39개 홈이 함께 다음 단계를 엽니다.</p>
<div class="btns"><a class="btn" href="#road">우리 회사 성장 길 보기</a><a class="btn line" href="#invest">투자 준비 진단</a><a class="btn line" href="#balloon">감사 물풍선</a></div>
</div></section>

<section class="s" id="why"><div class="w">
<h2>중소기업에게 지원 백화점이 필요한 이유</h2>
<p class="lead">작은 회사의 대표는 영업도, 세금도, 직원 관리도, 안전도 혼자 챙깁니다. 문제마다 업체를 찾고 비교하고 다시 설명하는 사이 정작 회사를 키울 시간이 사라집니다.</p>
<ul class="cards">{why}</ul>
<h2 style="margin-top:34px">원스톱이라 편한 다섯 가지</h2>
<ul class="cards one">{one}</ul>
</div></section>

<section class="s" id="road"><div class="w">
<h2>39개 홈 상품 5단 원형 시너지 로드맵</h2>
<p class="lead">가운데 GIP에서 바깥으로 갈수록 회사가 한 단계씩 자랍니다. 부채꼴 하나가 홈 하나이고, 칸 색이 진할수록 그 단계 상품이 많습니다. 칸이나 홈 이름을 누르면 오른쪽에 상품이 보입니다. 무료 상품 {FREE}개, 유료 상품 {TOTAL}개.</p>
<ul class="lg">{legend}</ul>
<div class="rm">{SVG}<aside class="rp" id="rp" aria-live="polite"><h3>홈을 골라 보세요</h3><p class="note">회사에 지금 필요한 단계의 칸을 누르면 그 단계에서 쓸 수 있는 상품이 나옵니다.</p></aside></div>
</div></section>

<section class="s" id="model"><div class="w">
<h2>GIP 모멘텀 모델 — CEO와 함께 크는 5단 성장 엔진</h2>
<p class="lead">GIP는 한 번 팔고 끝나는 가게가 아니라, 회사가 자랄수록 다음 단계를 함께 여는 구조로 만들었습니다. 회사의 성장이 곧 GIP의 성장입니다.</p>
<ol class="mod">{mod}</ol>
<h3 style="margin-top:28px">함께 도는 성장 바퀴</h3>
<ol class="fly">{fly}</ol>
<h3 style="margin-top:28px">GIP가 지키는 약속</h3>
<ul class="prom">{prom}</ul>
</div></section>

<section class="s" id="invest"><div class="w">
<h2>유니콘 성장 지원 — 투자 준비 센터</h2>
<p class="lead">투자는 회사가 직접, 준비된 만큼 받습니다. GIP는 그 준비를 돕습니다. 20가지 질문에 답하면 지금 단계와 먼저 채울 부분이 보입니다. 답은 이 기기에만 저장됩니다.</p>
<div class="inv"><div>{qs}</div>
<aside class="score" aria-live="polite"><span>투자 준비도</span><b class="big2" id="sc">0 / {qn}</b><p id="sc-t">질문에 체크해 보세요.</p><ul id="sc-g"></ul></aside></div>
<h3 style="margin-top:30px">자금 단계 지도 — 회사 크기에 맞는 돈</h3>
<ol class="fund">{fund}</ol>
<h3 style="margin-top:30px">IR 자료 10장 체크리스트</h3>
<ul class="irl">{ir}</ul>
<h3 style="margin-top:30px">공식 기관 바로가기</h3>
<ul class="org">{org}</ul>
<div class="btns"><a class="btn" href="mailto:news@dailypress.co.kr?subject=%5BGIP%20%EB%AA%A8%EB%A9%98%ED%85%80%5D%20%ED%88%AC%EC%9E%90%20%EC%A4%80%EB%B9%84%20%EC%83%81%EB%8B%B4">투자 준비 상담 신청</a><a class="btn line" href="https://www.gipax.kr/unicorn/">유니콘패스 보기</a></div>
<p class="disc">GIP·지팍스는 투자중개업자·투자자문업자가 아니며, 특정 투자자를 알선하거나 투자를 권유하지 않습니다. 투자 유치는 회사가 직접 공식 기관·등록된 투자사와 진행하며, 진단 결과는 준비 상태를 스스로 점검하는 참고용입니다. 투자 성공이나 기업가치를 약속하지 않습니다.</p>
</div></section>

<section class="s" id="bundle"><div class="w">
<h2>작은 회사 올인원 이용권 — 한 번 결제로 1년</h2>
<p class="lead">인사·세무·법률·받을돈·안전·조달을 홈마다 따로 결제하지 않아도 됩니다. 자주 함께 쓰는 연간 이용권을 묶었습니다.</p>
<div class="bls" style="grid-template-columns:repeat(3,minmax(0,1fr))">{bund}</div>
<p class="note">각 홈의 업무 대행(노무·세무·법률·추심·투찰·안전관리)은 포함하지 않으며, 스스로 처리하도록 돕는 서식·도구·업데이트 이용권입니다. 부가세 포함.</p>
</div></section>

<section class="s bal" id="balloon"><div class="w">
<h2>💧 감사 물풍선 — 도움이 됐다면 응원 한 방울</h2>
<p class="lead">무료로 쓰신 진단·서식·도구가 회사에 도움이 됐다면, 물풍선으로 고마운 마음을 전해 주세요. 받은 물풍선은 39개 홈의 무료 상품을 더 좋게 만드는 데 먼저 씁니다.</p>
<h3>물풍선 감사 선물 — 단계마다 하나씩 더해집니다</h3><div class="bls">{bal}</div><p class="note">감사 선물은 모두 디지털 자료(PDF)로, 결제 후 입력하신 이메일로 보내 드립니다. 위 단계 선물에는 아래 단계 선물이 모두 함께 들어갑니다. 성장 진단 리포트는 일반 경영 참고 자료이며 세무·노무·법률·투자 자문이 아닙니다.</p>
<p class="disc">물풍선은 기부금이 아니라 응원 결제입니다(부가세 포함, 영수증·세금계산서 발행). 세법상 기부금 공제 대상이 아니며, 결제하지 않아도 모든 무료 상품은 그대로 쓰실 수 있습니다. 물풍선마다 감사 선물을 드립니다. 결제 후 7일 안에 요청하시면 전액 환불해 드립니다. 결제는 지팍스(GIPAX) 결제 센터에서 진행됩니다.</p>
</div></section>
</main>
<footer class="ft"><div class="w">
<b>GIP 모멘텀</b> · GIP(Global Invest Partner) 패밀리 · 판매·운영 지팍스(GIPAX, 대표 조광진, 사업자등록번호 882-01-04477 · 통신판매업 신고번호 제2026-서울강남-07366호)<br>
상담 02-783-3114 · <a href="mailto:news@dailypress.co.kr">news@dailypress.co.kr</a><br>
상품 가격·내용은 각 홈과 결제 센터 게시 기준입니다. 투자 권유가 아니며 수익·투자 성공을 약속하지 않습니다.
</div></footer>
<script>
var D={DATA};
(function(){{
function esc(s){{return String(s).replace(/[&<>"]/g,function(c){{return {{'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;'}}[c]}})}}
var rp=document.getElementById('rp');
function show(k,s){{var f=D.fam[k],c=D.cells[k],h='<h3><a href="'+esc(f[1])+'">'+esc(f[0])+'</a></h3>';
for(var i=0;i<5;i++){{if(s!=null&&s!==i)continue;var L=c[i];h+='<h4>'+esc(D.st[i])+' · '+L.length+'개</h4>'+(L.length?'<ul>'+L.map(function(x){{return '<li><a href="'+esc(x[2])+'">'+esc(x[0])+'</a> <small>'+esc(x[1])+'</small></li>'}}).join('')+'</ul>':'<p class="note">이 단계 상품은 다른 홈에서 이어집니다.</p>')}}
if(s!=null)h+='<p><button type="button" class="btn line" id="rp-all">이 홈 전체 단계 보기</button></p>';
rp.innerHTML=h;var b=document.getElementById('rp-all');if(b)b.onclick=function(){{show(k,null)}};
document.querySelectorAll('#rmap .cell').forEach(function(e){{e.classList.toggle('on',+e.dataset.k===k&&(s==null||+e.dataset.s===s))}});document.querySelectorAll('#rmap .lb').forEach(function(e){{e.classList.toggle('on',+e.dataset.k===k)}})}}
document.querySelectorAll('#rmap .cell').forEach(function(e){{e.addEventListener('click',function(){{show(+e.dataset.k,+e.dataset.s)}})}});
document.querySelectorAll('#rmap .lb').forEach(function(e){{e.addEventListener('click',function(){{show(+e.dataset.k,null)}})}});
var K='gip-growth-q1',Qs=[].slice.call(document.querySelectorAll('.q')),IRs=[].slice.call(document.querySelectorAll('.ir')),st={{}};try{{st=JSON.parse(localStorage.getItem(K))||{{}}}}catch(e){{}}
Qs.forEach(function(q,i){{q.checked=!!(st.q&&st.q[i])}});IRs.forEach(function(q,i){{q.checked=!!(st.ir&&st.ir[i])}});
function calc(){{var n=0,miss={{}};Qs.forEach(function(q){{if(q.checked)n++;else miss[q.dataset.a]=(miss[q.dataset.a]||0)+1}});
document.getElementById('sc').textContent=n+' / '+Qs.length;
var t=n<=7?'지금은 정책자금·보증과 첫 매출에 집중할 때입니다. 정책자금·세무도움·인사도움부터 정리하세요.':n<=13?'창업 지원 사업·TIPS·엔젤 투자를 준비할 단계입니다. 지표 기록과 IR 자료를 갖추세요.':n<=17?'시드·초기 투자 IR을 준비할 수 있는 단계입니다. 빈 항목을 채우고 공식 기관 프로그램을 확인하세요.':'투자사와 만날 기본 준비가 된 상태입니다. 회사가 직접 등록된 투자사·공식 프로그램과 상담하세요.';
document.getElementById('sc-t').textContent=t;
document.getElementById('sc-g').innerHTML=Object.keys(miss).map(function(a){{return '<li>'+esc(a)+' — 빈 항목 '+miss[a]+'개</li>'}}).join('');
try{{localStorage.setItem(K,JSON.stringify({{q:Qs.map(function(q){{return q.checked}}),ir:IRs.map(function(q){{return q.checked}})}}))}}catch(e){{}}}}
Qs.concat(IRs).forEach(function(q){{q.addEventListener('change',calc)}});calc();
}})();
</script>
<script src="https://baroapp.kr/shared/gip-shared.js?v=27" defer></script>
</body>
</html>'''
open(os.path.join(GX, 'growth', 'index.html'), 'w', encoding='utf-8').write(H)
json.dump({FAM[k][3]: {STAGES[s][0]: [x[0] for x in v[s]] for s in range(5)} for k, v in cells.items()}, open(os.path.join(HERE, 'roadmap.json'), 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
print('ok', len(H), 'free', FREE, 'paid', TOTAL, [sum(len(v[s]) for v in cells.values()) for s in range(5)])
