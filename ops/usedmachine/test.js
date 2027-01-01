// 세계 매물 줄 세우기 셈 시험: node ops/usedmachine/test.js
const U=require('../../usedmachine/world.js');let bad=0,n=0;const ok=(a,m)=>{n++;if(!a){bad++;console.log('틀림',m)}};const near=(a,b)=>Math.abs(a-b)<1;
const o={fx:{USD:1300,EUR:1500,JPY:900,CNY:190},fee:10,ship:1e6,duty:8,dom:5e5,safe:2e5,spare:0,vat:true,val:3e7,sf:0,goal:10};
let c=U.cost({p:10000,c:'USD'},o); // 손셈: 1430만+100만=1530만, 관세 122.4만, +70만 = 1722.4만
ok(near(c.all,17224000),'들여온 값 '+c.all);ok(near(c.vat,1652400),'부가세');ok(near(c.left,12776000),'남는 돈');
ok(near(U.cost({p:10000,c:'USD'},{...o,vat:false}).all,18876400),'부가세 못 돌려받음');
ok(near(U.cost({p:1e6,c:'JPY'},{...o,fee:0,ship:0,duty:0,dom:0,safe:0}).all,9e6),'엔 100단위');
ok(near(U.cost({p:1e7,c:'KRW'},o).all,1.15e7),'국내 매물에는 관세 없음');
for(let i=0;i<3000;i++){const R=Math.random,q={...o,fee:R()*20,ship:R()*5e6,duty:R()*13,dom:R()*4e6,safe:R()*2e6,spare:R()*10,vat:R()<.5,val:2e7+R()*5e7,sf:R()*10,goal:R()*20};const k=['USD','EUR','JPY','CNY','KRW'][i%5];const m=U.cost({p:1,c:k},q).max;if(m>0){const b=U.cost({p:m,c:k},q);ok(Math.abs(b.left-q.val*q.goal/100)<2,'거꾸로 셈 '+k)}}
let p=U.parse('이름 | 값 | 통화\n|---|---|\n| A 선반 | $24,000 | USD | 2018 | 미국 | https://a.b/c |\nB | 1,850,000 | 엔\nC\t300\tEUR\t2011년\t독일\thttps://x.y\n값없음 | 문의 | USD\nD | 500');
ok(p.rows.length===3,'세 줄 '+p.rows.length);ok(p.bad.length===2,'못 읽음 '+p.bad.length);ok(p.rows[0].p===24000&&p.rows[0].u==='https://a.b/c'&&p.rows[0].y===2018,'첫 줄');ok(p.rows[1].c==='JPY','엔');ok(p.rows[2].y===2011,'탭');
ok(U.kind('유압 프레스 200톤')==='cert'&&U.kind('CNC 선반')==='self'&&U.kind('책상')===''&&U.kind('pressure gauge')==='','기계 종류');
let r=U.rank(p.rows,o);ok(r.every((x,i)=>!i||r[i-1].c.left>=x.c.left),'차례');ok(r.find(x=>x.r.n==='B').v!=='ok','주소 없으면 통과 못 함');
console.log('시험',n,'틀림',bad);process.exit(bad?1:0);
