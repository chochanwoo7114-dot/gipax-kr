import zlib
s='';R=[]
for l in (open('l1.txt').read()+open('l2.txt').read()).split('\n'):
    if not l: continue
    if l[0]=='#': s=l[1:];continue
    n,a,p=l.split('|');R.append([n[1:] if n[0]=='=' else n+s,a,p])
def h(t):
    x=5381
    for c in t: x=(x*33+ord(c))&0xffffffff
    return x
if __name__=='__main__':
    print(len(R));print([h(''.join(r[0]+r[2] for r in R[i:i+10]))%100000 for i in range(0,len(R),10)])
