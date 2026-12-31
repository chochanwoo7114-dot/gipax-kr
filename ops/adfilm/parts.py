"""광고 영상 홈 두 화면이 함께 쓰는 부품: AD FILM 로고 머리글, 24개국 국기 번역, 200홈 십자 연결표, 색, CI 소개, 누구에게 좋은가.
쓰는 법: python3 ops/adfilm/parts.py (adfilm/index.html 과 link.css 고치기) → python3 ops/adfilm/page.py (쇼츠 화면) → top100/apply.py"""
import re,os
R=os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))));rd=lambda p:open(R+'/'+p,encoding='utf8').read()
G=rd('global/index.html');FB=re.search(r'<nav class="fb.*?</nav>',rd('minwon/index.html'),re.S)[0]
i=G.find('<div class="bw"><div id="bd">');BD=G[i:G.find('</section></div></div>',i)+len('</section></div></div>')];assert BD.count('data-i=')==200
DL=re.search(r'<datalist id="xl">.*?</datalist>',G,re.S)[0];XD=G[G.find('<dialog id="xd"'):];XD=XD[:XD.find('</dialog>')+9]
LINK=f'''<!--af-link--><section class="lkx" id="link" aria-labelledby="hl"><div class="w"><h2 id="hl">GIPAX ORBIT 200개 홈에서 여러분의 불편을 도와드립니다</h2><p>칸을 누르면 그 홈과 함께 쓰는 위, 아래, 왼쪽, 오른쪽 홈이 십자로 열리고 상품과 값도 나옵니다.</p><label class="xq" for="xq">홈 이름으로 찾기<input id="xq" type="search" list="xl" autocomplete="off" placeholder="예: 보조24"></label><datalist id="xl"></datalist><p id="xs" role="status"></p>{BD}</div></section>{XD}<!--/af-link-->'''
LOGO='<a class="lg" href="/adfilm/"><img src="/adfilm/ci/logo.svg" width="237" height="64" alt="AD FILM 광고 영상 100"></a>'
SCR='<script src="https://baroapp.kr/shared/gip-tr.js?v=1" defer></script><script src="/where/flag.js?v=3" defer></script><script src="/global/cross.js?v=1" defer></script><script>document.getElementById("xq").addEventListener("focus",()=>{const l=document.getElementById("xl");if(!l.firstChild)document.querySelectorAll("#bd b").forEach(b=>l.append(new Option("",b.textContent)))},{once:true})</script>'
CSS='<link rel="stylesheet" href="/adfilm/link.css?v=2">'
COL=[('#211826','#0b1e31'),('#5b2148','#0f2f4c'),('#ece6ec','#e9eff4'),('#ffb35c','#ff8a5c'),('#7b7083','#6a7887'),('#d9d0da','#cfd8e0'),('#f8f5f8','#f3f6f9'),('#3b2b42','#1c3a57'),('#d1005a','#c8370a')]
def color(s):
    for a,b in COL:s=s.replace(a,b)
    return s
def css():
    s=rd('minwon/s.css');o='/* 국기 줄과 200홈 십자 연결표 모양(ops/adfilm/parts.py 가 만든다) */\n.fb,.lkx,#xd{--k:#0f2f4c;--l:#c3d3e0;--y:#ff8a5c;--r:#b8380e;--g:#0f2f4c}\n'
    want=lambda q:re.search(r'^(\.fb|\.fl$|\.xd|\.xg|#x[rtehp]|#bd|\.x$|html\[class\*=translated\] #)',q.strip())
    def part(t,med=''):
        r=''
        for m in re.finditer(r'([^{}]+)\{([^{}]*)\}',t):
            q=[x.strip() for x in m[1].split(',') if want(x) and '.mx' not in x]
            if q:r+=','.join('.fb .fl' if x=='.fl' else x for x in q)+'{'+m[2].replace('"IBM Plex Sans KR"','"Noto Sans KR"').replace('#a6c9cb','#c3d3e0').replace('#007a6c','#b8380e')+'}'
        return r
    j=0;base='';meds=[]
    s=re.sub(r'/\*.*?\*/','',s,flags=re.S)
    while j<len(s):
        k=s.find('@media',j)
        if k<0:base+=s[j:];break
        base+=s[j:k];a=s.index('{',k);d=1;e=a+1
        while d:d+={'{':1,'}':-1}.get(s[e],0);e+=1
        meds.append((s[k:a],s[a+1:e-1]));j=e
    o+=part(base)
    o+='.fb .fl{gap:0;flex:none}.lg img{width:196px;height:auto}.lkx h2{margin-bottom:8px}.lkx .xq{max-width:520px;margin:18px 0 24px}#xd{border:0;color:#0f2f4c}#xd::backdrop{background:rgba(11,30,49,.72)}#xd .btn{font:700 17px/1.3 "Noto Sans KR",sans-serif;display:inline-flex;align-items:center;min-height:48px;padding:10px 20px;background:#0f2f4c;color:#fff;border:2px solid #0f2f4c;text-decoration:none;cursor:pointer}#xd .btn.l{background:#fff;color:#0f2f4c}#xd>.btn{display:flex;margin-left:auto}#bd h3{font-family:"Noto Sans KR",sans-serif;background:var(--k);font-size:14px!important;letter-spacing:-.06em}#bd b{line-height:1.25}\n'
    for h,b in meds:
        r=part(b)
        if r and 'print' not in h:o+=h+'{'+r+'}\n'
    o+='''.who{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:36px;margin-top:26px}.who article{display:flex;flex-direction:column}.who img{width:100%;height:auto;aspect-ratio:5/4;object-fit:cover;border-radius:6px;margin-bottom:16px}.who h3{font-size:25px;line-height:1.35}.who .go{margin-top:auto;display:flex;flex-wrap:wrap;gap:8px;padding-top:12px}.wk{margin:18px 0 0;padding:0;list-style:none;display:grid;grid-template-columns:repeat(7,minmax(0,1fr));border-top:3px solid #0f2f4c}.wk li{padding:14px 12px 4px 0;font-size:16px;line-height:1.5}.wk b{display:block;font-size:18px;margin-bottom:2px}.ci{display:grid;grid-template-columns:minmax(0,5fr) minmax(0,6fr);gap:30px 60px;align-items:center}.ci .bx{background:#0f2f4c;padding:clamp(36px,6vw,84px) clamp(24px,4vw,60px);border-radius:6px}.ci .bx img{display:block;width:100%;height:auto}.ci dl{margin:16px 0 0}.ci dt{font-weight:700;font-size:19px;margin-top:14px}.ci dd{margin:2px 0 0;max-width:42em}.sw{display:flex;gap:24px;margin-top:18px;flex-wrap:wrap}.sw span{display:flex;align-items:center;gap:10px;font-weight:700}.sw i{width:44px;height:44px;border-radius:50%}
@media(max-width:900px){.who,.ci{grid-template-columns:1fr}.who img{aspect-ratio:16/10}.wk{grid-template-columns:1fr}.wk li{display:grid;grid-template-columns:78px 1fr;border-bottom:1.5px solid #cfd8e0;padding:10px 0}}@media print{.fb,.lkx,#xd{display:none!important}}
'''
    open(R+'/adfilm/link.css','w',encoding='utf8').write(o);return len(o)
CI='''<!--af-ci--><section id="ci"><div class="w ci"><div class="bx"><img src="/adfilm/ci/logo-w.svg" width="725" height="196" alt="AD FILM VIDEO ADVERTISING" loading="lazy"></div><div><h2>담고, 누르게 하고, 덜어 냅니다</h2><p>AD FILM은 지팍스 오르빗이 만드는 광고 영상의 이름입니다. 마크에는 꼭 필요한 두 가지, 화면 틀과 재생 단추만 남겼습니다.</p><dl><dt>네 귀퉁이는 카메라 틀입니다</dt><dd>누구에게 무엇을 보여 줄지 먼저 정하고, 그 안에 상품을 담습니다.</dd><dt>가운데 삼각형은 재생입니다</dt><dd>본 사람이 다음에 할 일이 분명한 광고를 만듭니다.</dd><dt>군더더기가 없습니다</dt><dd>첫 3초 안에 무슨 상품인지 알 수 있게 말을 줄입니다.</dd></dl><p class="sw"><span><i style="background:#0f2f4c"></i>네이비, 믿음</span><span><i style="background:#f15a29"></i>오렌지, 눈길</span></p></div></div></section><!--/af-ci-->'''
def who(v,shorts):
    see=lambda n,t:f'<button class="b" type="button" data-see="{n}">{t}</button>' if shorts else f'<a class="b" href="/adfilm/shorts/?see={n}#mk">{t}</a>'
    return f'''<!--af-who--><section id="who" class="no" data-no-art><div class="w"><h2>광고 담당자가 따로 없는 곳을 위해 만들었습니다</h2><div class="who">
<article><img src="/adfilm/shorts/demo/01b.webp?v=2" width="468" height="832" alt="" loading="lazy"><h3>작은 가게와 소상공인</h3><p>손님 응대하느라 찍을 틈이 없다면, 메뉴나 물건 사진 한 장부터 시작하세요. 가게 이름과 주소까지 15초 안에 담습니다.</p><p><b>먼저 1편, {v('SHT-1')}</b></p><div class="go">{see(1,'카페 견본 보기')}<a class="b p" href="/pay/#SHT-1">1편 맡기기</a></div></article>
<article><img src="/adfilm/shorts/demo/09b.webp?v=2" width="468" height="832" alt="" loading="lazy"><h3>쿠팡과 스마트스토어 판매자</h3><p>상품 페이지에 이미 있는 사진으로 만듭니다. 첫 문장이 다른 3편을 올려 보고, 어느 말에 손님이 들어오는지 견주세요.</p><p><b>3편 견주기, {v('SHT-3')}</b></p><div class="go">{see(9,'택배 견본 보기')}<a class="b p" href="/pay/#SHT-3">3편 맡기기</a></div></article>
<article><img src="/adfilm/shorts/demo/05b.webp?v=2" width="468" height="832" alt="" loading="lazy"><h3>제품을 만드는 중소기업</h3><p>카탈로그 사진으로 제품 5가지까지 돌아가며 만듭니다. 홍보 담당자가 없어도 올릴 글과 올릴 날이 정해져 옵니다.</p><p><b>월 10편, {v('SHT-M10')}</b></p><div class="go">{see(5,'공장 견본 보기')}<a class="b p" href="/pay/#SHT-M10">월 10편 맡기기</a></div></article></div>
<h3 style="margin-top:44px;font-size:25px">온라인 판매자의 첫 이레</h3><p>광고비를 쓰기 전에, 쇼츠로 어떤 말이 통하는지부터 알아보는 순서입니다.</p><ol class="wk"><li><b>첫날</b>잘 팔리는 상품 하나만 고르기</li><li><b>둘째 날</b>후기에서 손님이 쓴 말 세 가지 적기</li><li><b>셋째 날</b>불편 먼저 말하는 편 올리기</li><li><b>넷째 날</b>물음으로 시작하는 편 올리기</li><li><b>다섯째 날</b>값 먼저 말하는 편 올리기</li><li><b>여섯째 날</b>댓글과 상품 페이지 방문 견주기</li><li><b>이렛날</b>가장 나은 구조로 두 편 더</li></ol><p class="hint" style="margin-top:14px">부가세 별도입니다. 쿠팡이나 네이버와 제휴한 서비스가 아닙니다. 상품 페이지나 광고에 영상을 넣을 때는 판매자 화면에서 지금 받는 크기와 길이를 먼저 확인하세요. 파트너스 링크로 알릴 때는 대가를 받는다는 말을 영상과 글에 함께 적어야 합니다.</p></div></section><!--/af-who-->'''
def strip(s):
    for k in('ci','who','link'):s=re.sub(rf'<!--af-{k}-->.*?<!--/af-{k}-->','',s,flags=re.S)
    return s
def V():
    import json,subprocess
    P=json.loads(subprocess.check_output(['node','-e',"global.window={};require('%s/pay/products.js');const o={};window.GIPAX_PAY.groups.forEach(g=>g.items.forEach(i=>o[i.id]=i.price));process.stdout.write(JSON.stringify(o))"%R]));return lambda k:f'{round(P[k]/1.1):,}원'
if __name__=='__main__':
    print('link.css',css());f='adfilm/index.html';s=color(strip(rd(f)))
    s=re.sub(r'<nav class="fb.*?</nav>','',s,flags=re.S);s=re.sub(r'<div class="hero"[^>]*>',lambda m:FB+'<div class="hero" data-no-art>',s,count=1)
    s=re.sub(r'<header class="top"><a .*?</a>','<header class="top">'+LOGO,s,count=1,flags=re.S)
    s=s.replace('<a href="#who">누구에게 좋은가</a>','');s=s.replace('<a href="#offer">제안 글 만들기</a><a href="#ask">맡기기</a></nav>','<a href="#who">누구에게 좋은가</a><a href="#offer">제안 글 만들기</a><a href="#ask">맡기기</a></nav>')
    s=re.sub(r'(mark|og)\.png\?v=\d',r'\1.png?v=3',s)
    if CSS not in s:s=s.replace('<style>',CSS+'<style>',1)
    s=s.replace(SCR,'');s=re.sub(r'<script src="https://baroapp.kr/shared/gip-tr.js.*?(?=<script src="/adfilm/engine)','',s,flags=re.S)
    if 1:s=s.replace('<script src="/adfilm/engine.js',SCR+'<script src="/adfilm/engine.js',1)
    k=s.index('<section class="of" id="offer">');s=s[:k]+who(V(),False)+s[k:]
    k=s.index('</main>');s=s[:k]+CI+LINK+s[k:]
    # 무료는 1편(2026-12-29 대표 결정)
    D='상품 사진과 몇 마디만 넣으면 10초 광고 영상이 움직입니다. 광고 틀 100개, 24개국 문구. 미리 보기는 모두 되고 영상 1편은 무료로 받습니다.'
    s=s.replace('상품 사진과 몇 마디만 넣으면 10초 광고 영상이 만들어집니다. 광고 틀 100개, 24개국 문구, 세로·정사각·가로. 가입 없이 무료입니다.',D)
    s=s.replace('소리까지 든 10초 광고가 바로 움직입니다. 가입도 돈도 들지 않고, 사진은 이 기기 밖으로 나가지 않습니다.','소리까지 든 10초 광고가 바로 움직입니다. 100가지를 모두 미리 보고 1편은 무료로 받습니다. 사진은 이 기기 밖으로 나가지 않습니다.')
    s=s.replace('<button class="b o" id="rt" type="button">움직임 10가지 한꺼번에 만들기</button>','<a class="b" id="rt" href="/pay/#SHT-M10">10편 맡기기</a>').replace('id="rc" type="button">영상 파일로 받기<','id="rc" type="button">1편 무료로 받기<')
    s=s.replace('위 도구는 계속 무료입니다. 사람 손이 필요한 일만 따로 받습니다.','미리 보기는 모두 무료이고 영상 1편도 무료로 받습니다. 더 필요하면 맡기세요.').replace('<th>스스로 만들기</th><td>광고 틀 100개, 24개국 견본 문구, 소리, 세 가지 화면 모양</td>','<th>스스로 만들기</th><td>광고 틀 100개 미리 보기, 24개국 견본 문구, 영상 1편 받기</td>')
    s=re.sub(r'/adfilm/app\.js\?v=\d','/adfilm/app.js?v=5',s)
    open(R+'/'+f,'w',encoding='utf8').write(s);print(f,len(s))
