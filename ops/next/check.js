// node ops/next/check.js — 이어서 쓸 상품의 코드·가격·온라인 판매 여부를 가격표와 맞춰 봅니다.
const fs=require('fs');global.window={};require('../../pay/products.js');const G=window.GIPAX_PAY;
const s=fs.readFileSync(__dirname+'/../../pay/gpx-next.js','utf8'),P=eval('('+s.match(/var P=(\{[\s\S]*?\n  \});/)[1]+')'),conf=fs.readFileSync(__dirname+'/../../pay/worker/confirm.js','utf8');
let bad=0;const say=t=>{bad++;console.log('고칠 것:',t)};
for(const [id,x] of Object.entries(P)){const g=G.groups.find(g=>g.items.some(i=>i.id===id));if(!g){say(id+' 상품 없음');continue}
 const i=g.items.find(i=>i.id===id);if(i.price!==x[1])say(`${id} 가격 ${x[1]} ≠ ${i.price}`);if(!G.online.includes(g.id))say(id+' 온라인 판매 묶음이 아님');
 if(!new RegExp(`'${id}': ${i.price}\\b`).test(conf))say(id+' 승인 서버 가격 없음');if(!fs.existsSync(__dirname+'/../..'+x[2]+'index.html'))say(id+' 홈 없음 '+x[2]);}
const use=[...s.matchAll(/:'([A-Z0-9-]+)'/g)].map(m=>m[1]).filter(v=>!P[v]);if(use.length)say('표에 없는 코드 '+use);
// 할인 쿠폰을 쓰는 상품: 화면과 승인 서버가 같은지, 없는 코드가 없는지
const all=new Map(G.groups.flatMap(g=>g.items).map(i=>[i.id,i.price])),cs=eval(conf.match(/COUPON_OK = new Set\((\[.*?\])\)/)[1]);
if(cs.join()!==G.couponOk.join())say('쿠폰 상품 목록이 화면과 승인 서버에서 다름');for(const c of G.couponOk)if(!all.has(c))say('쿠폰 목록에 없는 상품 '+c);
for(const c of G.couponOk)if(/-TENK$|PLAN$/.test(c))say('맞춤 상품이 쿠폰 목록에 있음 '+c);
// 작은 홈 상품: 화면에 적힌 가격과 결제 코드 가격
const H=(require('../../pay/gpx-home.js'),window.GPXHOME),R=__dirname+'/../../';global.self=window;require('../../relief/data.js');const D=window.RELIEF,TG=Object.fromEntries(D.t.map(t=>[t.id,t.g]));let n=0;
for(const h of D.h)D.price[TG[h[2]]].forEach((v,i)=>{const id='RLF-H'+H.p3(h[0])+'-P'+H.p2(i+1);const w=i==1&&D.low.includes(h[0]);if(H.price(id)!==(w?4000:Math.round(v*1.1)))say(id+' 가격 다름');const pg=w&&fs.readFileSync(R+'relief/h-'+h[0]+'/index.html','utf8');if(w&&!pg.includes('4,000원(부가세 포함)'))say(id+' 화면 값 다름');if(v)n++});
for(let h=1;h<=1000;h++){const x=fs.readFileSync(R+'teum/'+h+'/index.html','utf8'),sc=H.p2(Math.ceil(h/100)),t=H.p3(Math.ceil(h/10)),a='TEUM-H'+H.p4(h);
 for(let g=2;g<17;g++){const m=x.match(new RegExp('data-gp="'+g+'"[^>]*>.*?<em>(.*?)</em>')),v=m?+m[1].replace(/\D/g,''):0,id=g<12?a+'-P'+H.p2(g):g==12?'TEUM-T'+t+'-P':g==13?a+'-A':g==14?'TEUM-T'+t+'-K120':'TEUM-S'+sc+(g==15?'-Y':'-M');
  if(!m&&g>14)continue;if(H.price(id)!==(m&&m[1].includes('부가세 포함')?v:Math.round(v*1.1)))say(id+' 가격 다름');if(v&&(g<12||g==13))n++}}
for(const i of (G.groups.find(g=>g.id=='teum')||{items:[]}).items)if(H.price(i.id)!==i.price)say(i.id+' 가격표와 다름');
if(H.on&&!H.bank&&!(G.clientKey&&G.confirmUrl))say('결제 키나 승인 서버 주소가 없는데 gpx-home.js 가 켜져 있음');
console.log(`작은 홈 상품 ${n}개 가격 확인`);
// 1,000원~5,000원 상품 500개: 목록과 결제 값, 고객 화면(/coin/)
const LO=JSON.parse(fs.readFileSync(R+'ops/low500/list.json','utf8')),cn=fs.readFileSync(R+'coin/index.html','utf8'),lc={};
for(const x of LO){lc[x[0]]=(lc[x[0]]||0)+1;const i=H.item(x[1]);if(!i||i.price!==x[0]||!i.low)say(x[1]+' 저가 상품 값 다름');if(!cn.includes(`href="${x[4]}"`))say(x[1]+' /coin/ 에 없음')}
if(Object.keys(lc).join()!=='1000,2000,3000,4000,5000'||Object.values(lc).some(v=>v!==100))say('저가 상품이 값마다 100개가 아님');
// 200홈(/200/)에 적힌 값이 결제 센터와 같은지. 다르면 matgimai-com/ops/banner/p200.py 를 다시 돌린다
for(const x of JSON.parse(fs.readFileSync(R+'200/find.json','utf8')).p)if(x[5].startsWith('/pay/#')&&all.get(x[0])!==x[3])say('200홈 값 다름 '+x[0]);
// 온라인에도 상담에도 없는 묶음
const c=[...G.consultTiers.B,...G.consultTiers.C,...(G.consultTiers.D||[])],no=G.groups.filter(g=>!G.online.includes(g.id)&&!G.afterOpen.includes(g.id)&&!c.includes(g.id));
console.log(`상품 ${Object.keys(P).length}개 확인, 고칠 것 ${bad}개. 판매 길이 정해지지 않은 묶음 ${no.length}개: ${no.map(g=>g.id).join(', ')}`);process.exit(bad?1:0);
