// 모든 상품에 광고 구조 적용: 상품마다 광고 글 세 편(불편 먼저, 값 먼저, 돌아가며 한 가지)을 만든다. 쓰는 법: node ops/adfilm/allads.mjs [엑셀용 csv 경로]
// 나오는 것: adfilm/shorts/our.json(상품마다 손님의 불편 한 문장). 상품이나 값을 바꾼 뒤 다시 돌린다
import fs from 'fs';import path from 'path';import {createRequire} from 'module';const rq=createRequire(import.meta.url),R=path.resolve(path.dirname(new URL(import.meta.url).pathname),'../..');
globalThis.window={};rq(R+'/pay/products.js');const G=globalThis.window.GIPAX_PAY.groups;delete globalThis.window;const C=rq(R+'/adfilm/shorts/copy.js');
const pain={};for(const l of fs.readFileSync(R+'/ops/ladder/plan.py','utf8').matchAll(/^(?:RAW=''')?(\w+)\|(\w+)\|([^|\n]+)\|([^\n]+)$/gm))pain[l[2]]=l[3];
const say={};G.forEach(g=>g.items.forEach(i=>{if(pain[g.id])say[i.id]=pain[g.id]}));
const P=JSON.parse(fs.readFileSync(R+'/200/find.json','utf8')).p.filter(p=>p[3]>0),q=s=>'"'+String(s).replace(/^([=+\-@])/,"'$1").replace(/"/g,'""')+'"',rows=[['상품 코드','상품','값','광고 구조','제목','올릴 글','쇼츠 만들기 주소']],bad=[];let n=0;
P.forEach((p,i)=>{const o={name:p[1],cat:9,kind:'서비스',pts:C.points(p[2]),price:p[3].toLocaleString('ko-KR')+'원',cta:'자세히 보기',brand:'지팍스 https://www.gipax.kr'+(p[5]||'/pay/#'+p[0]).replace('https://www.gipax.kr',''),say:say[p[0]]||''};if(!o.pts.length)o.pts=[String(p[2]).split(/[.(]/)[0].slice(0,40)];
const L=[[say[p[0]]?0:1,say[p[0]]?0:i%5],[3,i%4],[[2,5,7,9,6][i%5],(i>>2)%5]];L.forEach(([s,v])=>{const x=C.script(o,s,v);if(/undefined|\{\w|최고|1위|무조건|수익 보장/.test(x.title+x.text))bad.push([p[0],x.title]);rows.push([p[0],p[1],p[3],x.type,x.title,x.text,'https://www.gipax.kr/adfilm/shorts/?p='+p[0]]);n++})});
fs.writeFileSync(R+'/adfilm/shorts/our.json',JSON.stringify(say));if(process.argv[2])fs.writeFileSync(process.argv[2],'\ufeff'+rows.map(r=>r.map(q).join(',')).join('\r\n'));console.log('상품',P.length,'광고 글',n,'불편 문장이 있는 상품',Object.keys(say).length,'살펴볼 것',bad.length,bad.slice(0,5));
