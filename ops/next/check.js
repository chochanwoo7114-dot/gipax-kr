// node ops/next/check.js — 이어서 쓸 상품의 코드·가격·온라인 판매 여부를 가격표와 맞춰 봅니다.
const fs=require('fs');global.window={};require('../../pay/products.js');const G=window.GIPAX_PAY;
const s=fs.readFileSync(__dirname+'/../../pay/gpx-next.js','utf8'),P=eval('('+s.match(/var P=(\{[\s\S]*?\n  \});/)[1]+')'),conf=fs.readFileSync(__dirname+'/../../pay/worker/confirm.js','utf8');
let bad=0;const say=t=>{bad++;console.log('고칠 것:',t)};
for(const [id,x] of Object.entries(P)){const g=G.groups.find(g=>g.items.some(i=>i.id===id));if(!g){say(id+' 상품 없음');continue}
 const i=g.items.find(i=>i.id===id);if(i.price!==x[1])say(`${id} 가격 ${x[1]} ≠ ${i.price}`);if(!G.online.includes(g.id))say(id+' 온라인 판매 묶음이 아님');
 if(!new RegExp(`'${id}': ${i.price}\\b`).test(conf))say(id+' 승인 서버 가격 없음');if(!fs.existsSync(__dirname+'/../..'+x[2]+'index.html'))say(id+' 홈 없음 '+x[2]);}
const use=[...s.matchAll(/:'([A-Z0-9-]+)'/g)].map(m=>m[1]).filter(v=>!P[v]);if(use.length)say('표에 없는 코드 '+use);
// 온라인에도 상담에도 없는 묶음
const c=[...G.consultTiers.B,...G.consultTiers.C],no=G.groups.filter(g=>!G.online.includes(g.id)&&!c.includes(g.id));
console.log(`상품 ${Object.keys(P).length}개 확인, 고칠 것 ${bad}개. 판매 길이 정해지지 않은 묶음 ${no.length}개: ${no.map(g=>g.id).join(', ')}`);process.exit(bad?1:0);
