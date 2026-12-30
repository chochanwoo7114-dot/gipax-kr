const fs=require('fs'),p=__dirname;let bad=0,n=0,long=0;const seen=new Set();
for(const l of fs.readFileSync(p+'/pan.txt','utf8').split('\n')){if(!l.trim()||l[0]=='#')continue;n++;const a=l.split('|');
 const f=m=>{bad++;console.log(m,l.slice(0,60))};
 if(a.length!=5)f('칸 수');if(new Set(a.slice(1,4)).size!=3)f('같은 보기');if(seen.has(a[0]))f('같은 상황');seen.add(a[0]);
 if(!/[?]$/.test(a[0]))f('물음표');if(a[4].length<20||a[4].length>120)f('풀이 길이 '+a[4].length);if(/최고 수익|보장합니다|무조건 됩니다/.test(l))f('금지 말');
 if(a[1].length>a[2].length&&a[1].length>a[3].length)long++}
console.log('판',n,'틀림',bad,'맞는 답이 가장 긴 판',long);process.exit(bad||n!=100?1:0)
