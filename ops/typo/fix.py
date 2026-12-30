"""화면 글의 조사와 띄어쓰기 오류를 고친다(회비을 → 회비를). 만드는 프로그램이 다시 만든 뒤에도 돌리면 된다. 새 오류는 words.txt 에 한 줄(틀린 말 탭 맞는 말).
python3 ops/typo/fix.py"""
import os,re
A=os.path.dirname(os.path.abspath(__file__));H=os.path.dirname(os.path.dirname(os.path.dirname(A)));HERE=os.path.dirname(os.path.dirname(A))
W=dict(l.rstrip('\n').split('\t') for l in open(A+'/words.txt',encoding='utf8') if '\t' in l);R=re.compile('(?<![가-힣])('+'|'.join(sorted(map(re.escape,W),key=len,reverse=True))+')(?![가-힣])')
fin=lambda c:(ord(c)-0xac00)%28
def fix(s):
    s=R.sub(lambda m:W[m[1]],s)
    s=re.sub(r'([가-힣])(</[a-z]+>|[」』’”)]*)?(을\(를\)|은\(는\)|이\(가\)|와\(과\)|과\(와\))(?=[ .,<])',lambda m:m[1]+(m[2] or '')+({'을':'을','은':'은','이':'이','와':'과','과':'과'} if fin(m[1]) else {'을':'를','은':'는','이':'가','와':'와','과':'와'})[m[3][0]],s)
    return re.sub(r'([가-힣)])(</(?:strong|b|a|em)>) (을|를|은|는|에서|으로|입니다)(?=[ .])',r'\1\2\3',s)
def roots():
    d=[HERE]+[H+'/'+r for r in('intelcore-kr','matgimai-com','baroapp-kr')]
    d+=[H+'/ext/'+x for x in os.listdir(H+'/ext')] if os.path.isdir(H+'/ext') else [H+'/'+x for x in('bizauto-co-kr','bojo24','ceo100portal-com','globalinvestpartner-com','kidsmoneyai-kr','newsengineai-com','policyfund-co-kr','gipguard-kr','gip-reserve','stockdojo')]
    return [x for x in d if os.path.isdir(x)]
def main():
    n=0
    for r in roots():
        for d,ds,fs in os.walk(r):
            ds[:]=[x for x in ds if x not in('.git','node_modules','vendor','ops') and not x.startswith('.')]
            for f in fs:
                if not f.endswith(('.html','.js','.json')) or os.path.getsize(d+'/'+f)>6e6:continue
                p=d+'/'+f;s=open(p,encoding='utf8',errors='surrogateescape',newline='').read();z=fix(s)
                if z!=s:open(p,'w',encoding='utf8',errors='surrogateescape',newline='').write(z);n+=1
    print('조사와 띄어쓰기를 고친 파일',n)
if __name__=='__main__':main()
