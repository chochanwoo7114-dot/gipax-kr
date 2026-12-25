"""자동 업데이트. 승인된 규칙(rules.json)을 20 → 200 → 1,000 → 전체 화면 순서로 넓힌다.
하루에 한 단계만 간다. 단계마다 바꾸기 전과 뒤를 브라우저로 견주어 새 오류가 있으면 그 단계를 되돌리고 멈춘다.
규칙: {id, name, re 찾을 글(정규식), to 바꿀 글, web 화면 범위, src 만드는 프로그램 범위, by 승인 근거, on 날짜}
쓰는 법: python3 ops/autoup/autoup.py [--dry]
가격, 사업자 정보, 법적 고지, 개인정보 문구는 이 도구로 바꾸지 않는다(BAN 에 걸리면 멈춘다)."""
import os,re,sys,json,glob,datetime,subprocess,time
H=os.path.dirname(os.path.abspath(__file__));R=os.path.abspath(H+'/../..');RING=[20,200,1000,10**9];BAN=re.compile(r'\d[\d,]*\s*원|사업자|환불|개인정보|약관|보증금|KRW|₩')
rd=lambda p:open(p,encoding='utf8',newline='').read()
def files(gs):
    o=[]
    for g in gs:o+=glob.glob(R+'/'+g,recursive=True)
    return sorted({f for f in o if os.path.isfile(f) and '/.git/' not in f and '/ops/autoup/' not in f and '/__pycache__/' not in f})
def look(fs):
    """화면마다 (오류 수, 가로 넘침, 제목 유무). 바깥 주소는 막는다"""
    from playwright.sync_api import sync_playwright
    sv=subprocess.Popen([sys.executable,'-m','http.server','8191','-d',R],stdout=-3,stderr=-3);time.sleep(1);o={}
    try:
        with sync_playwright() as p:
            c=p.chromium.launch().new_context(viewport=dict(width=390,height=844),service_workers='block');c.route('**/*',lambda r:r.continue_() if '127.0.0.1' in r.request.url else r.abort())
            for f in fs:
                g=c.new_page();er=[];g.on('pageerror',lambda e:er.append(str(e)))
                try:g.goto('http://127.0.0.1:8191/'+os.path.relpath(f,R),wait_until='domcontentloaded',timeout=20000);g.wait_for_timeout(150);o[f]=(len(er),max(0,g.evaluate('document.documentElement.scrollWidth-innerWidth')),bool(g.title()))
                except Exception as x:o[f]=(99,0,False)
                g.close()
    finally:sv.kill()
    return o
def step(r,st,dry):
    if not r.get('by') or BAN.search(r['to']) or BAN.search(r['re']):st['s']='멈춤';st['why']='승인 근거가 없거나 손대면 안 되는 글';return
    rx=re.compile(r['re']);todo=[f for f in files(r['web']) if rx.search(rd(f))]
    if 'b' not in st:st['b']=len(todo)
    if not todo:st.update(s='끝남',a=st['b']);return
    if st.get('s')=='멈춤':return
    n=RING[min(st.get('ring',0),3)];k=max(1,len(todo)//min(n,len(todo)));pick=todo[::k][:n] if n<len(todo) else todo
    if dry:print(r['id'],'바꿀 화면',len(pick),'/',len(todo));return
    see=pick[::max(1,len(pick)//40)][:40];before=look(see);old={f:rd(f) for f in pick}
    for f in pick:open(f,'w',encoding='utf8',newline='').write(rx.sub(r['to'],old[f]))
    after=look(see);bad=[os.path.relpath(f,R) for f in see if after[f][0]>before[f][0] or after[f][1]>before[f][1] or before[f][2] and not after[f][2]]
    if bad:
        for f,t in old.items():open(f,'w',encoding='utf8',newline='').write(t)
        st.update(s='멈춤',why='새 오류: '+', '.join(bad[:5]));return
    if not st.get('src'):
        for f in files(r.get('src',[])):
            t=rd(f)
            if rx.search(t):open(f,'w',encoding='utf8',newline='').write(rx.sub(r['to'],t))
        st['src']=1
    left=len(todo)-len(pick);st.update(a=st['b']-left,ring=st.get('ring',0)+1,s='끝남' if not left else f'{st.get("ring",0)+1}단계 통과',seen=len(see),on=str(datetime.date.today()))
def main():
    dry='--dry' in sys.argv;P=H+'/state.json';S=json.load(open(P)) if os.path.exists(P) else {}
    for r in json.load(open(H+'/rules.json')):
        st=S.setdefault(r['id'],{});st['n']=r['name']
        if st.get('s')=='끝남' and not dry:
            if not any(re.search(r['re'],rd(f)) for f in files(r['web'])):continue
            st['b']=st['b']+sum(1 for f in files(r['web']) if re.search(r['re'],rd(f)))  # 나중에 생긴 화면
        step(r,st,dry)
        if not dry:print(r['id'],st)
    if not dry:json.dump(S,open(P,'w'),ensure_ascii=False,indent=1)
if __name__=='__main__':main()
