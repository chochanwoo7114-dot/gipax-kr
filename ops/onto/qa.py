#!/usr/bin/env python3
"""홈마다 첫 문장, 화면 설명, 묻고 답하기를 넣는다(AI 답에 바르게 나오게, 2026-12-31 대표 지시).
글은 ops/onto/qa/홈.txt 한 파일이 홈 하나다. L 첫 문장, D 화면 설명, A 이 글 앞에 넣는다, P 첫 문장을 넣을 자리(없으면 h1 바로 뒤, <로 시작하면 그 글 바로 앞), H 제목, Q 물음|답(3~5개), S 출처와 확인한 날.
화면에 보이는 글과 검색용 표시가 같은 글이다. 숨긴 글은 넣지 않는다. 확인한 것만 적는다. 여러 번 돌려도 결과가 같다.
쓰는 법: python3 ops/onto/qa.py [--only 홈 홈]   홈 화면을 다시 만든 뒤, ops/geo/org.py 앞에 돌린다."""
import os,re,sys,json,html,glob
D=os.path.dirname(os.path.abspath(__file__));R=os.path.dirname(os.path.dirname(D));E=html.escape;W='https://www.gipax.kr'
only=sys.argv[sys.argv.index('--only')+1:] if '--only' in sys.argv else None
CSS='<style>.oqa{scroll-margin-top:90px;background:#fff;color:#14213d;padding:57px 20px;margin:0;word-break:keep-all;overflow-wrap:break-word;text-align:left}.oqa>div{width:100%;max-width:1120px;margin:0 auto}.oqa h2{font-size:clamp(26px,3vw,38px);line-height:1.3;letter-spacing:-.03em;margin:0 0 22px;color:inherit}.oqa .oq{padding:20px 0;margin:0;border-top:1px solid #b9c0ca}.oqa h3{font-size:20px;line-height:1.5;margin:0 0 6px;color:inherit}.oqa p{font-size:18px;line-height:1.75;margin:0;max-width:46em;color:inherit}.oqa .os{font-size:16px;color:#3c4a5e;padding-top:20px;border-top:1px solid #b9c0ca}.oqa a{color:inherit;text-decoration:underline;text-underline-offset:4px}.oql{font-weight:600}@media print{.oqa{display:none}}</style>'
LINK=lambda t:re.sub(r'\[([^\]]+)\]\((https://[^)\s]+)\)',lambda m:f'<a href="{m[2]}" rel="noopener">{m[1]}</a>',E(t))
BAD=re.compile(r'최초|최고의|유일|1위|100%|보장합니다|무조건')
n=0
for f in sorted(glob.glob(D+'/qa/*.txt')):
    k=os.path.basename(f)[:-4]
    if only and k not in only:continue
    x={};Q=[]
    for l in open(f,encoding='utf8'):
        l=l.rstrip('\n')
        if not l or l[0]=='#':continue
        c,t=l.split('|',1)
        if c=='Q':Q.append(t.split('|'))
        else:x[c]=t
    assert 3<=len(Q)<=5 and all(len(q)==2 for q in Q) and all(c in x for c in 'LDAHS'),k
    assert not BAD.search(''.join(x.values())+str(Q)),k
    assert 50<=len(x['D'])<=160,(k,len(x['D']))
    p=f'{R}/{k}/index.html';o=s=open(p,encoding='utf8',newline='').read()
    s=re.sub(r'(?s)<!--oqa-->.*?<!--/oqa-->','',s)
    d=html.unescape(re.search(r'<meta name="description" content="([^"]*)"',s)[1])
    for a in('name="description"','property="og:description"','name="twitter:description"'):s=re.sub(rf'(<meta {a} content=")[^"]*"',lambda m:m[1]+E(x['D'])+'"',s)
    s=s.replace('"description": '+json.dumps(d,ensure_ascii=False),'"description": '+json.dumps(x['D'],ensure_ascii=False)).replace('"description":'+json.dumps(d,ensure_ascii=False),'"description":'+json.dumps(x['D'],ensure_ascii=False))
    lead=f'<!--oqa--><p class="oql">{E(x["L"])}</p><!--/oqa-->'
    i=s.index('</h1>')+5
    if x.get('P')=='.hero .w':i=s.index('</label>',i)+8
    elif x.get('P','').startswith('<'):assert s.count(x['P'])==1,k;i=s.index(x['P'])
    s=s[:i]+lead+s[i:]
    ld={'@context':'https://schema.org','@type':'FAQPage','@id':f'{W}/{k}/#oqa','inLanguage':'ko','mainEntity':[{'@type':'Question','name':q,'acceptedAnswer':{'@type':'Answer','text':a}} for q,a in Q]}
    # 이미 있는 묻고 답하기 표시와 겹치지 않게, 있으면 표시는 하나만 둔다
    other='FAQPage' in ''.join(re.findall(r'(?s)<script[^>]*ld\+json(?![^>]*data-read)[^>]*>(.*?)</script>',s))
    sec=f'<!--oqa-->{CSS}<section class="oqa" id="qa" aria-labelledby="oqa-h"><div><h2 id="oqa-h">{E(x["H"])}</h2>'+''.join(f'<div class="oq"><h3>{E(q)}</h3><p>{E(a)}</p></div>' for q,a in Q)+f'<p class="os">{LINK(x["S"])}</p></div></section>'+('' if other else '<script type="application/ld+json" data-qa>'+json.dumps(ld,ensure_ascii=False,separators=(',',':')).replace('</','<\\/')+'</script>')+'<!--/oqa-->'
    i=s.rindex(x['A']);s=s[:i]+sec+s[i:]
    if s!=o:open(p,'w',encoding='utf8',newline='').write(s);n+=1
print('묻고 답하기를 넣은 홈',n)
