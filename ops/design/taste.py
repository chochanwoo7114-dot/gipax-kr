#!/usr/bin/env python3
"""디자인 버릇 검사. python3 ops/design/taste.py /주소/ ... | --homes(열린 홈 모두, 많은 순서로). 기준은 TASTE.md. 고치지는 않는다."""
import re,sys,os,json,collections,colorsys
R=os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))));os.chdir(R)
def css(s):
    s=re.sub(r'<style id="gip-q">.*?</style>','',s,flags=re.S);c=' '.join(re.findall(r'<style[^>]*>(.*?)</style>',s,re.S))+' '+' '.join(re.findall(r'style="([^"]*)"',s))
    for h in re.findall(r'<link[^>]+href="(/[^"?]+\.css)',s):
        if os.path.isfile(h[1:]):c+=open(h[1:],encoding='utf8',errors='replace').read()
    return c
def hue(h):
    h=h.lstrip('#');h=''.join(x*2 for x in h) if len(h)==3 else h[:6]
    r,g,b=(int(h[i:i+2],16)/255 for i in(0,2,4));return colorsys.rgb_to_hls(r,g,b)
def purple(h):
    try:a,l,s=hue(h);return .70<a<.83 and s>.45 and .25<l<.8
    except Exception:return False
def look(p):
    s=open(p,encoding='utf8',errors='replace').read();c=css(s);b=re.sub(r'<(script|style|svg)\b.*?</\1>','',s,flags=re.S);o=[]
    def no(k,m):o.append((k,m))
    for g in re.findall(r'(?:linear|radial)-gradient\([^;{}]*\)',c):
        if sum(map(purple,re.findall(r'#[0-9a-fA-F]{3,6}\b',g))):no('13 보라색 번짐',g[:60]);break
    if re.search(r'background-clip:\s*text',c):no('13 글자에 색 번짐','')
    if len(re.findall(r'backdrop-filter:\s*blur',c))>1:no('13 유리처럼 흐린 상자','')
    m=re.search(r'body\{[^}]*?background(?:-color)?:\s*(#[0-9a-fA-F]{3,6})',c)
    if m:
        a,l,z=hue(m[1])
        if .07<a<.17 and .9<l<.985 and z>.2 and re.search(r'serif KR|Batang|Myeongjo|Playfair|Garamond',c,re.I):no('14 크림 바탕과 명조',m[1])
    n=len(re.findall(r'text-transform:\s*uppercase',c))
    if n and re.search(r'letter-spacing:\s*\.?0?\.?[1-9]',c):no('15 벌린 영어 대문자 꼬리표',f'{n}곳')
    x=re.findall(r'>\s*0([1-9])\s*[.<]',b)
    if len(x)>=3 and x[:3]==['1','2','3'] and '<ol' not in b:no('15 01, 02, 03 꼬리표','순서인지 확인')
    k=len(re.findall(r'(?:→|›|»)\s*</(?:a|button)>',b))
    if k>=3:no('15 링크마다 화살표',f'{k}곳')
    r=collections.Counter(re.findall(r'border-radius:\s*(\d+)px',c));h=len(re.findall(r'box-shadow:\s*0 \d+px \d+px',c))
    if r and max(r.values())>=8 and int(r.most_common(1)[0][0])>=10 and h>=3:no('16 똑같이 둥근 상자와 그림자',f'{r.most_common(1)[0][0]}px {r.most_common(1)[0][1]}번')
    if re.search(r'transition:\s*all',c):no('기본 transition: all','')
    if re.search(r'outline:\s*(?:none|0)\b',re.sub(r'#[\w-]+\{[^}]*\}|\[tabindex="?-1"?\][^}]*\}','',c)) and ':focus-visible' not in c:no('기본 초점 테두리를 지움','')
    e=re.findall(r'[\U0001F300-\U0001FAFF]',b)
    if len(e)>=5:no('기본 그림 글자를 아이콘으로 씀',f'{len(e)}개')
    w=[z.strip() for z in re.findall(r'<button[^>]*>([^<]{1,12})</button>',b)];v=[z for z in w if z in('확인','제출','클릭','바로가기','더보기')]
    if v:no('11 무슨 일이 일어나는지 모르는 단추',', '.join(sorted(set(v))))
    return o
if __name__=='__main__':
    a=sys.argv[1:]
    if a==['--homes']:
        P=sorted({d+'/index.html' for d in os.listdir('.') if os.path.isfile(d+'/index.html') and d not in('ops','tower','pay')});T=collections.Counter();Z=[]
        for p in P:
            o=look(p);Z.append((len(o),p,[k for k,_ in o]))
            for k in {k for k,_ in o}:T[k]+=1
        print('홈',len(P),'걸린 것 없는 홈',sum(not z[0] for z in Z));[print(f'{n:4}  {k}') for k,n in T.most_common()];[print(n,p,k) for n,p,k in sorted(Z,reverse=True)[:12]]
    else:
        n=0
        for u in a:
            p=u.strip('/');p=p if p.endswith('.html') else (p+'/index.html').lstrip('/');o=look(p);n+=len(o);print(p,'걸린 것',len(o));[print('   ',k,m) for k,m in o]
        sys.exit(n>0)
