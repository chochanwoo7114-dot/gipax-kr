// 셈 시험: node ops/hanpan/test.js . 모든 판이 풀리는지, 윷이 끝나는지, 움직이는 게임이 멈추지 않는지 본다
const fs=require('fs'),path=require('path');process.chdir(__dirname);global.HP=require('./g.js');const src=f=>fs.readFileSync(f+'.js','utf8').replace('/*W*/',fs.readFileSync('words.txt','utf8').trim().split('\n').join('|'));let bad=0;const no=(...a)=>{bad++;console.log('틀림',...a)};
global.window={devicePixelRatio:1};const ctx=new Proxy({},{get:(t,k)=>k in t?t[k]:()=>{},set:(t,k,v)=>(t[k]=v,true)});const el=()=>({style:{setProperty(){}},classList:{add(){},remove(){}},setAttribute(){},appendChild(){},addEventListener(){},getContext:()=>ctx,querySelector:()=>el(),querySelectorAll:()=>[],set innerHTML(v){},get offsetWidth(){return 1}});global.document={createElement:el,addEventListener(){},removeEventListener(){}};HP.loop=()=>()=>{};
for(const f of ['bojagi','changsal','jangdok','deungbul','yut','doltap','jinggeom','yeon','bunsik','jamo'])eval(src(f));
const SD=(id,s)=>HP.rng(s*31+id.length*977+id.charCodeAt(0));
for(const id of ['bojagi','changsal','jangdok','deungbul'])for(let k=0;k<800;k++){const P=HP.D[id].make(SD(id,20261230+k));if(!P){no(id,k);continue}if(id==='bojagi'&&HP.D[id].count(P.C,2)!==1)no(id,k);if(id==='jangdok'&&HP.D[id].count(P.Q,new Array(16).fill(0),2)!==1)no(id,k);if(id==='changsal'&&HP.D[id].solve(P.R,P.C).some((v,i)=>v!==P.g[i]))no(id,k);if(id==='deungbul'){const m=HP.D[id].dec(HP.D[id].enc(P.m));if(!m||HP.D[id].solve(m).length!==P.o.length)no(id,k)}}
if(HP.D.deungbul.dec('zz')||HP.D.deungbul.dec('5'.repeat(32))||HP.D.deungbul.dec(null))no('깨진 주소');
// 자모: 풀어서 다시 모으면 같은 낱말
for(const [w,h] of HP.D.jamo.WD){if(HP.D.jamo.join(HP.D.jamo.un(w))!==w)no('jamo',w);if(!h||h.includes(w))no('풀이',w)}
// 윷: 컴퓨터끼리 3,000판. 끝나는지, 자리값이 맞는지
const Y=HP.D.yut.M;let len=[],w0=0,cnt={};for(let k=0;k<3000;k++){const r=HP.rng(k+5),S=Y.fresh();let w=k%2,n=0;for(;n<600;n++){const L=[];let x;const th=()=>{do{x=Y.roll(r);cnt[x]=(cnt[x]||0)+1;L.push(x)}while(x>3)};th();let b;while(L.length&&(b=Y.pick(S,w,L))){L.splice(b.li,1);if(Y.apply(S,w,b.m))th();for(const p of S.flat()){if(!p.o&&p.i>=0&&Y.node(p)==null)no('윷 자리',k)}if(Y.won(S,w))break}if(Y.won(S,w)){if(!w)w0++;break}w=1-w}if(n>=600)no('윷이 안 끝남',k);len.push(n)}
console.log('윷 평균 차례',(len.reduce((a,b)=>a+b)/len.length).toFixed(1),'가장 긴',Math.max(...len),'먼저 이긴 비율',(w0/3000).toFixed(2),Object.entries(cnt).map(([a,b])=>a+':'+(b/Object.values(cnt).reduce((x,y)=>x+y)*100).toFixed(0)+'%').join(' '));
// 움직이는 게임: 잘하는 손과 아무렇게나 하는 손
const run=(id,seed,play)=>{let o=null;const a={el:el(),x:el(),rng:SD(id,seed),seed,say(){},snd(){},time:()=>1,reset(){},done:z=>o=z};const g=HP.D[id].start(a);let i=0;for(;i<60*400&&!g.over;i++){play(g,i);g.step(1/60)}return{o,i}};
const st=(n,L)=>{const v=L.map(x=>x.o?x.o.v:null).filter(x=>x!=null).sort((a,b)=>a-b);console.log(n,'가운데',v[v.length>>1],'낮은',v[0],'높은',v[v.length-1],'안 끝남',L.length-v.length);return v};
const J=[...Array(60)].map((_,i)=>20261230+i),R=Math.random;
st('돌탑 잘',J.map(s=>run('doltap',s,g=>g.near()<14&&g.drop())));st('돌탑 막',J.map(s=>run('doltap',s,(g,i)=>i%50==0&&g.drop())));
const near=e=>J.map(s=>run('jinggeom',s,(g,i)=>{if(!g.busy()&&i%25==0)g.jump(g.gap()*(1+(R()-.5)*e))}));const v=st('징검 아주 잘',near(.02));if(v[v.length>>1]<12)no('징검다리가 너무 어려움');st('징검 보통',near(.2));
st('연 잘',J.map(s=>run('yeon',s,g=>{const q=g.st();g.set(q.y+q.v*.22>q.c)})));st('연 막',J.map(s=>run('yeon',s,(g,i)=>g.set(i%40<18))));
st('분식 잘(0.6초에 하나)',J.map(s=>run('bunsik',s,(g,i)=>i%36==0&&g.tap(g.want()))));st('분식 막',J.map(s=>run('bunsik',s,(g,i)=>i%30==0&&g.tap(i/30%9|0))));
console.log('틀림 '+bad);process.exit(bad?1:0);
