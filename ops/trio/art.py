"""마크와 공유 그림. python3 ops/trio/art.py"""
from playwright.sync_api import sync_playwright;import os
R=os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
M={'visit':'<svg viewBox="0 0 96 96"><rect width="96" height="96" rx="18" fill="#ffd60a"/><path d="M18 46 48 20l30 26v32H18z" fill="#1f3c88"/><path d="M62 50a15 15 0 1 1-6-9" fill="none" stroke="#fff" stroke-width="7" stroke-linecap="round"/><path d="m51 34 11 7-9 9z" fill="#fff"/></svg>',
'perks':'<svg viewBox="0 0 96 96"><rect width="96" height="96" rx="18" fill="#0e5a54"/><g fill="#fff"><rect x="14" y="14" width="31" height="31" rx="3"/><rect x="51" y="14" width="31" height="31" rx="3" opacity=".45"/><rect x="14" y="51" width="31" height="31" rx="3" opacity=".45"/></g><rect x="49" y="49" width="35" height="37" rx="3" fill="#ff7a1a"/><path d="M59 66a7.5 7.5 0 0 0 15 0" fill="none" stroke="#fff" stroke-width="5" stroke-linecap="round"/></svg>',
'desk':'<svg viewBox="0 0 96 96"><rect width="96" height="96" rx="18" fill="#4a1942"/><path d="M20 16h44l14 14v50H20z" fill="#fff"/><path d="M30 34h26M30 46h36" stroke="#4a1942" stroke-width="5"/><circle cx="60" cy="65" r="15" fill="none" stroke="#e2122f" stroke-width="5"/><path d="m53 65 5 6 10-11" fill="none" stroke="#e2122f" stroke-width="5"/></svg>'}
M['desk/notice']=M['desk/group']=M['desk/group/100']=M['desk/group/cases']=M['desk']
M['proof']='<svg viewBox="0 0 96 96"><rect width="96" height="96" rx="18" fill="#1f3a5f"/><path d="M22 14h42l12 12v56H22z" fill="#fff"/><path d="M32 32h22M32 46h32M32 60h16" stroke="#1f3a5f" stroke-width="5"/><path d="M46 68c-3-13 26-18 28-5s-24 17-28 5z" fill="none" stroke="#e2322f" stroke-width="6"/></svg>'
M['ten']='<svg viewBox="0 0 96 96"><rect width="96" height="96" rx="18" fill="#0b5d43"/><path d="M22 24h12v48H22z" fill="#fff"/><circle cx="61" cy="48" r="19" fill="none" stroke="#fff" stroke-width="11"/><path d="m52 48 7 8 20-24" fill="none" stroke="#ffd23f" stroke-width="9"/></svg>'
M['seniorpro/talk']='<svg viewBox="0 0 96 96"><rect width="96" height="96" rx="18" fill="#17332c"/><path d="M16 28h30v10l8 6-12 8 8 6-4 4v6H16z" fill="#ff9f1c"/><path d="M52 28h28v40H52v-6l4-4-8-6 12-8-8-6z" fill="#fff"/></svg>'
T={'proof':('틀린곳','보내기 전에<br>틀린 곳부터 찾으세요','#eef1f4','#1b2430','Hahmlet',700),'ten':('끝난 일 값만 내는 AI','AI를 사지 말고<br>끝난 일을 받으세요','#e6f0ea','#10261f','Do Hyeon',400),'desk/group/cases':('실수 막기 사례','실수를 막는 20가지와<br>외국 사례 100','#e9eaee','#22102a','Nanum Myeongjo',800),'desk/group/100':('단체 서비스 100','회원사가 바로 쓰는<br>무료 서비스 백 가지','#e9eaee','#22102a','Nanum Myeongjo',800),'desk/group':('회원사 나눔글','명단을 주지 않고<br>회원사에 전하는 글','#e9eaee','#22102a','Nanum Myeongjo',800),'seniorpro/talk':('경력 이음 바로 이야기','둘 다 좋다고 하면<br>바로 이야기합니다','#d5e3dc','#17332c','Gowun Batang',700),'desk/notice':('담당자 알림','읽은 분 수만큼만 내는<br>회사 알림 한 장','#e9eaee','#22102a','Nanum Myeongjo',800),'visit':('다음방문','고친 집을 기억하면<br>먼저 전화할 수 있습니다','#ffd60a','#10162b','Do Hyeon',400),'perks':('복지한칸','직원이 힘든 날<br>여는 서랍 24칸','#e6f0fa','#0d2b2a','Hahmlet',700),'desk':('담당자책상','이번 주 할 일이<br>책상 위에 놓입니다','#e9eaee','#22102a','Nanum Myeongjo',800)}
try:
    import sys;sys.path.insert(0,'/tmp');from fcss import CSS
except Exception:CSS={}
if 1:0
with sync_playwright() as p:
    b=p.chromium.launch()
    import sys as y
    for k,s in M.items():
        if y.argv[1:] and k not in y.argv[1:]:continue
        g=b.new_page(viewport=dict(width=512,height=512));g.set_content(f'<body style="margin:0;background:transparent">{s.replace("<svg","<svg width=512 height=512")}');g.screenshot(path=f'{R}/{k}/mark.png',omit_background=True)
        n,t,c,i,f,w=T[k];g=b.new_page(viewport=dict(width=1200,height=630));fc=CSS.get(k.split('/')[0],'')
        g.set_content(f'<style>{fc}body{{margin:0;width:1200px;height:630px;background:{c};color:{i};font-family:"{f}","Noto Sans CJK KR",sans-serif;font-weight:{w};box-sizing:border-box;padding:70px 80px;display:flex;flex-direction:column;justify-content:space-between}}div{{display:flex;align-items:center;gap:22px;font-size:46px}}h1{{font-size:88px;line-height:1.18;margin:0;word-break:keep-all;font-weight:inherit;letter-spacing:-.02em}}</style><div>{s.replace("<svg","<svg width=96 height=96")}{n}</div><h1>{t}</h1><div style="font-size:30px">gipax.kr/{k}</div>');g.wait_for_timeout(500);g.screenshot(path=f'{R}/{k}/og.png')
