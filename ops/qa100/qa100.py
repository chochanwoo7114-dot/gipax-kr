"""GIP 100가지 검증 시스템 — 사용: python3 qa100.py <repo폴더> <경로...>  (예: gipax-kr duty100/ app/)
100개 항목 전부 통과(100/100)해야 '출고 가능'. 결과는 qa100_result.json 에 저장."""
import sys,re,json,os,threading,http.server,functools,socketserver,html
from html.parser import HTMLParser
from playwright.sync_api import sync_playwright
HOSTS={'www.gipax.kr':'gipax-kr','baroapp.kr':'baroapp-kr','bizauto.co.kr':'bizauto-co-kr','bojo24.co.kr':'bojo24','ceo100portal.kr':'ceo100portal-com','gipguard.kr':'gipguard-kr','globalinvestpartner.com':'globalinvestpartner-com','intelcore.kr':'intelcore-kr','kidsmoneyai.com':'kidsmoneyai-kr','matgimai.com':'matgimai-com','newsengineai.com':'newsengineai-com','policyfund.co.kr':'policyfund-co-kr'}
from urllib.parse import urlparse
def split(u):
  p=urlparse(u);repo=HOSTS.get(p.netloc);path=p.path.lstrip('/')
  if path and not path.endswith('/') and '.' not in path.split('/')[-1]:
    path=path+'.html' if os.path.exists(f'/home/claude/{repo}/{path}.html') else path+'/'
  return repo,path
URLS=sys.argv[1:]
class P(HTMLParser):
  def __init__(s):super().__init__();s.tags=[];s.data=[]
  def handle_starttag(s,t,a):s.tags.append((t,dict(a)))
  def handle_data(s,d):s.data.append(d)
FORBID=['수익 보장','수익을 보장합니다','원금 보장','100% 선정','선정을 보장합니다','선정 보장해','무조건 선정','무조건 수익','최저가 보장','대출 알선합니다','대출을 알선해 드','무료 미끼','lorem','TODO','FIXME','무엇이 바뀌었나','점검 결과:','{{','}}']
SECRET=[r'(live|test)_sk_[A-Za-z0-9]{6,}',r'api[_-]?key\s*[:=]\s*["\'][A-Za-z0-9]{16,}',r'AKIA[0-9A-Z]{16}']
class Q(http.server.SimpleHTTPRequestHandler):
  def log_message(s,*a):pass
SRV={}
def serve(repo):
  if repo not in SRV:
    srv=socketserver.ThreadingTCPServer(('127.0.0.1',0),functools.partial(Q,directory='/home/claude/'+repo));srv.daemon_threads=True
    threading.Thread(target=srv.serve_forever,daemon=True).start();SRV[repo]=srv.server_address[1]
  return SRV[repo]
out={}
with sync_playwright() as pw:
 b=pw.chromium.launch()
 for url in URLS:
  try:
   repo,path=split(url)
   if not repo:print(url,'저장소 없음');continue
   ROOT='/home/claude/'+repo;port=serve(repo)
   sm=os.path.join(ROOT,'sitemap.xml');sitemap=open(sm).read() if os.path.exists(sm) else ''
   f=os.path.join(ROOT,path,'index.html') if (path=='' or path.endswith('/')) else os.path.join(ROOT,path)
   src=open(f,encoding='utf-8').read();p=P();p.feed(src);T=p.tags
   def tags(n):return [a for t,a in T if t==n]
   def meta(k,v):return next((a.get('content','') for a in tags('meta') if a.get(k)==v),None)
   R=[]
   def ck(cat,name,ok):R.append((cat,name,bool(ok)))
   title=re.search(r'<title>(.*?)</title>',src,re.S);title=html.unescape(title.group(1)) if title else ''
   desc=meta('name','description') or ''
   canon=next((a.get('href') for a in tags('link') if a.get('rel')=='canonical'),'')
   # A 기본 구조 10
   ck('A','doctype',src.lstrip().lower().startswith('<!doctype html'));ck('A','lang=ko',re.search(r'<html[^>]*lang="(ko|zh-Hans|zh-Hant|en|ja|hi|de|fr|it|es|vi|id|th|pt-BR|ar)',src))
   ck('A','charset utf-8',re.search(r'charset="?utf-8',src,re.I));ck('A','viewport',meta('name','viewport'))
   ck('A','title 있음',title);ck('A','title 길이 10~80',10<=len(title)<=80);ck('A','description',desc);ck('A','description 길이 40~180',40<=len(desc)<=180)
   ck('A','canonical',canon);ck('A','h1 1개',len(tags('h1'))==1)
   # B 검색·공유 10
   for k in ['og:title','og:description','og:url','og:type']:ck('B',k,meta('property',k))
   ck('B','twitter:card',meta('name','twitter:card'))
   lds=re.findall(r'<script type="application/ld\+json">(.*?)</script>',src,re.S);ck('B','구조화 데이터',lds)
   def okj(s):
     try:json.loads(s);return True
     except Exception:return False
   ck('B','구조화 데이터 문법',lds and all(okj(x) for x in lds))
   ck('B','canonical=경로',urlparse(canon).netloc.replace('www.','')==urlparse(url).netloc.replace('www.','') and urlparse(canon).path.rstrip('/').replace('.html','')==urlparse(url).path.rstrip('/').replace('.html',''))
   ck('B','사이트맵 등록',(canon.rstrip('/') in sitemap) or (url.rstrip('/') in sitemap));ck('B','noindex 없음','noindex' not in (meta('name','robots') or ''))
   # 동적
   res={}
   for w in (390,1280):
     pg=b.new_page(viewport={'width':w,'height':900});errs=[];cons=[];bad=[]
     pg.on('pageerror',lambda e:errs.append(str(e)));pg.on('console',lambda m:cons.append(m.text) if m.type=='error' and 'Failed to load resource' not in m.text else None);pg.on('requestfailed',lambda r:bad.append(r.url) if '127.0.0.1' in r.url else None)
     pg.on('response',lambda r:bad.append(r.url) if r.status>=400 and '127.0.0.1' in r.url else None)
     pg.route('**/*',lambda r:r.continue_() if '127.0.0.1' in r.request.url else r.abort())
     pg.goto(f'http://127.0.0.1:{port}/{path}',wait_until='load');pg.wait_for_timeout(600)
     d=pg.evaluate("""()=>{const q=s=>[...document.querySelectorAll(s)];const vis=e=>e.offsetParent!==null;
      const fs=parseFloat(getComputedStyle(document.body).fontSize);
      const btn=q('button,a.btn,.chip').filter(vis);const small=btn.filter(e=>e.getBoundingClientRect().height<32).length;
      const wide=q('body *').filter(e=>e.getBoundingClientRect().right>innerWidth+1&&getComputedStyle(e).position!=='fixed').length;
      const imgs=q('img');const lab=q('input,select,textarea').filter(e=>e.type!=='hidden'&&!(e.id&&document.querySelector('label[for="'+e.id+'"]'))&&!e.closest('label')&&!e.getAttribute('aria-label')).length;
      const hs=q('h1,h2,h3,h4').map(h=>+h.tagName[1]);let skip=false;for(let i=1;i<hs.length;i++)if(hs[i]-hs[i-1]>1)skip=true;
      const ids=q('[id]').map(e=>e.id);const dup=ids.length-new Set(ids).size;
      const t=document.body.innerText;
      const nav=performance.getEntriesByType('navigation')[0]||{};
      return {sw:document.documentElement.scrollWidth,fs,small,btnN:btn.length,wide,imgAlt:imgs.every(i=>i.hasAttribute('alt')),lab,skip,dup,
       emptyLink:q('a').filter(a=>!(a.innerText||a.textContent||'').trim()&&!a.getAttribute('aria-label')&&!a.querySelector('img')).length,
       emptyBtn:q('button').filter(x=>!(x.innerText||x.textContent||'').trim()&&!x.getAttribute('aria-label')).length,
       tabpos:q('[tabindex]').filter(e=>+e.getAttribute('tabindex')>0).length,
       live:q('[aria-live]').length,main:!!document.querySelector('main'),header:!!document.querySelector('header'),footer:!!document.querySelector('footer'),
       nan:/NaN|undefined|\\[object Object\\]/.test(t),dcl:(nav.domContentLoadedEventEnd||0),load:(nav.loadEventEnd||0),
       anchors:q('a[href^="#"]').map(a=>a.getAttribute('href')).filter(h=>h.length>1&&!document.querySelector(h)).length,
       blank:q('a[target=_blank]').filter(a=>!(a.rel||'').includes('noopener')).length,
       free:!!document.getElementById('free'),tools:q('#free .tool').length,outs:q('.out,output,[aria-live],.result').map(o=>o.innerText.trim().length>0),
       price:!!document.getElementById('price'),rows:q('#price tbody tr').map(r=>r.children.length===3&&r.children[1].innerText.trim().length>0),
       tel:q('a[href^="tel:"]').length,chips:q('[data-f]').length,listN:q('#hl li').length,toApp:q('a[href*="/app/"]').length,ctlN:q('input:not([type=hidden]),select,textarea').filter(vis).length,outN:q('.out,output,[aria-live],.result').length,cards:q('main li,main .card,main article,.card,.tool').length,cta:q('a.btn,a.cta,button.btn,.btn').length,foot:(document.querySelector('footer')||{}).innerText||'',family:q('a[href*="globalinvestpartner"],a[href*="gipax.kr"],a[href*="/app/"]').length}}""")
     # 무료 상품 작동: 첫 select/checkbox/input 조작 후 출력 변화
     changed=pg.evaluate("""()=>{const S='.out,output,[aria-live],.result';const b0=document.body.innerText;const o=[...document.querySelectorAll(S)].map(x=>x.innerHTML);
       document.querySelectorAll('main select, #free select').forEach(s=>{if(s.options.length>1){s.selectedIndex=s.options.length-1;s.dispatchEvent(new Event('change',{bubbles:true}))}});
       document.querySelectorAll('main input[type=checkbox]').forEach(c=>{c.checked=!c.checked;c.dispatchEvent(new Event('change',{bubbles:true}))});
       document.querySelectorAll('main input[type=number],main input[type=range]').forEach(i=>{i.value=(+i.value||0)+7;i.dispatchEvent(new Event('input',{bubbles:true}))});
       const n=[...document.querySelectorAll(S)].map(x=>x.innerHTML);return {ch:n.filter((x,i)=>x!==o[i]).length,body:document.body.innerText!==b0,nan:n.some(x=>/NaN|undefined/.test(x))}}""")
     chipok=pg.evaluate("""()=>{const c=document.querySelector('[data-f]:not([data-f=all])');if(!c)return true;c.click();const v=[...document.querySelectorAll('#hl li')].filter(l=>!l.hidden).length;return v>0&&v<document.querySelectorAll('#hl li').length}""")
     d.update(errs=errs,cons=cons,bad=bad,changed=changed,chipok=chipok);res[w]=d;pg.close()
   m,D=res[390],res[1280]
   # C 모바일 10
   ck('C','390 가로 넘침 없음',m['sw']<=390);ck('C','1280 가로 넘침 없음',D['sw']<=1280);ck('C','본문 글자 14px 이상',m['fs']>=14)
   ck('C','작은 버튼 10% 이하',m['small']<=max(1,m['btnN']*0.1));ck('C','화면 밖 요소 없음',m['wide']==0);ck('C','확대 막지 않음','user-scalable=no' not in (meta('name','viewport') or ''))
   ck('C','header',m['header']);ck('C','main',m['main']);ck('C','footer',m['footer']);ck('C','모바일 오류 없음',not m['errs'])
   # D 접근성 10
   ck('D','이미지 alt',m['imgAlt']);ck('D','버튼 이름',m['emptyBtn']==0);ck('D','입력칸 라벨',m['lab']==0);ck('D','제목 순서',not m['skip'])
   ck('D','빈 링크 없음',m['emptyLink']==0);ck('D','결과 알림(aria-live)',m['live']>=1 or not m['free']);ck('D','tabindex 양수 없음',m['tabpos']==0)
   ck('D','id 중복 없음',m['dup']==0);ck('D','버튼·링크 있음',m['btnN']>0);ck('D','html lang',re.search(r'lang="ko',src))
   # E 성능 10
   ck('E','HTML 300KB 이하',len(src.encode())<300_000);ext=[a for a in tags('script') if a.get('src','').startswith('http')];ck('E','외부 스크립트 3개 이하',len(ext)<=3)
   css=[a for a in tags('link') if a.get('rel')=='stylesheet' and a.get('href','').startswith('http')];ck('E','외부 CSS 2개 이하',len(css)<=2)
   ck('E','외부 스크립트 defer/async',all(('defer' in a or 'async' in a) for a in ext));inl=sum(len(x) for x in re.findall(r'<script>(.*?)</script>',src,re.S));ck('E','인라인 JS 150KB 이하',inl<150_000)
   ck('E','DOM 준비 2초 이내',D['dcl']<2000);ck('E','로드 3초 이내',D['load']<3000);ck('E','깨진 파일 없음',not D['bad'] and not m['bad']);ck('E','콘솔 오류 없음',not D['cons'] and not m['cons']);ck('E','PC 오류 없음',not D['errs'])
   # F 보안·개인정보 10
   ck('F','http:// 자원 없음',not re.search(r'(src|href)="http://',src));ck('F','비밀 키 없음',not any(re.search(x,src) for x in SECRET))
   ck('F','새 창 링크 noopener',m['blank']==0);ck('F','외부로 폼 전송 없음',not any(a.get('action','').startswith('http') for a in tags('form')))
   ck('F','eval 사용 없음','eval(' not in src);ck('F','iframe 없음 또는 자사',all('gipax' in a.get('src','') or a.get('src','').startswith('/') for a in tags('iframe')))
   ck('F','개인정보 안내',re.search(r'어디에도 보내지|이 기기에만|개인정보',src));ck('F','추적 스크립트 없음',not re.search(r'facebook\.net|hotjar|doubleclick',src))
   ck('F','비밀번호 입력칸 없음',not any(a.get('type')=='password' for a in tags('input')));ck('F','document.write 없음','document.write' not in src)
   # G 정직·표현 15
   txt=html.unescape(re.sub(r'<script.*?</script>|<style.*?</style>|<[^>]+>',' ',src,flags=re.S))
   def bad_use(k):
     for mm in re.finditer(re.escape(k),txt):
       tail=txt[mm.end():mm.end()+25]
       if not re.search(r'\?|아닙|않|없|금지|불가|안 됩|안됩|드리지',tail):return True
     return False
   for k in FORBID[:13]:ck('G','금지 표현 없음: '+k,not bad_use(k))
   ck('G','상담 번호 표기','02-783-3114' in txt);ck('G','운영 주체 표기',re.search(r'GIP|국회일보사|지팍스',txt))
   # H 무료 상품 10 (공통 기준)
   ctl=m['ctlN']
   ck('H','무료 상품 표기','무료' in txt);ck('H','직접 써 볼 도구(입력·선택) 있음',ctl>=1);ck('H','결과 칸 있음',m['outN']>=1)
   ck('H','처음부터 결과 표시',m['outN']>=1 and all(m['outs']));ck('H','조작하면 결과 바뀜',m['changed']['ch']>=1 or m['changed']['body'])
   ck('H','조작 후 NaN 없음',not m['changed']['nan']);ck('H','화면에 NaN 없음',not m['nan'])
   ck('H','숫자칸 최솟값',all(a.get('min') is not None for a in tags('input') if a.get('type')=='number'));ck('H','묶음 필터 작동',m['chipok']);ck('H','목록·카드 표시',m['cards']>=3)
   # I 판매·안내 10 (공통 기준)
   ck('I','가격·요금 안내',re.search(r'\d[\d,]*\s*원|무료|요금|이용권',txt));ck('I','요금 표 형식',(not m['price']) or (m['rows'] and all(m['rows'])))
   ck('I','신청·결제·상담 안내',re.search(r'신청|결제|상담|문의|예약',txt));ck('I','전화 링크',m['tel']>=1);ck('I','내부 앵커 정상',m['anchors']==0)
   ck('I','FAQ',re.search(r'자주 묻는 질문|FAQ|궁금',txt));ck('I','면책·출처 안내',re.search(r'확인하세요|보장하지 않|자문이 아닙니다|참고용|일반 정보|기준일|출처',txt))
   ck('I','CTA 버튼',m['cta']>=1);ck('I','푸터 연락처',re.search(r'<footer.*?02-783-',src,re.S) or ('02-783-' in (m['foot'] or '')));ck('I','운영 주체 링크',m['family']>=1)
   # J 앱 연결 5
   ck('J','슈퍼앱 링크',m['toApp']>=1);ck('J','공통 스크립트',re.search(r'gip-shared\.js',src));ck('J','설치 정보(manifest)',any(a.get('rel')=='manifest' for a in tags('link')))
   ck('J','theme-color',meta('name','theme-color'));ck('J','아이콘',any('icon' in (a.get('rel') or '') for a in tags('link')))
   sc=sum(1 for r in R if r[2]);out[url]={'score':sc,'total':len(R),'fails':[f'{c} {n}' for c,n,o in R if not o]}
   print(f'{url}: {sc}/{len(R)}',('출고 가능' if sc==len(R) else '보완 필요 → '+'; '.join(out[url]['fails'])))
  except Exception as ex:
   print(url,"검사 오류",str(ex)[:150]);out[url]={"score":0,"total":100,"fails":["검사 오류"]}
 b.close()
import datetime
P='/home/claude/work/qa100/qa100_result.json'
old=json.load(open(P)) if os.path.exists(P) else {}
for k,v in out.items():v['date']=datetime.date.today().isoformat();old[k]=v
json.dump(old,open(P,'w'),ensure_ascii=False,indent=1)
