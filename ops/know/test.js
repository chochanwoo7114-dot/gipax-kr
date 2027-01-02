// 틀림 0이어야 올린다
const fs=require('fs'),vm=require('vm'),p=__dirname+'/';let bad=0;const ok=(c,m)=>{if(!c){bad++;console.log('틀림',m)}};
const load=f=>{const m={exports:{}};const el={addEventListener(){},append(){},querySelectorAll:()=>[],value:'',style:{},textContent:''};vm.runInNewContext(fs.readFileSync(p+f,'utf8'),{module:m,document:{getElementById:()=>el,createElement:()=>({append(){}})},localStorage:{getItem:()=>null,setItem(){}},console});return m.exports};
const d=load('detail.js'),c=t=>d.look(t).filter(x=>x[1]).map(x=>x[0]);
ok(c('').length===0,'빈 글');
ok(c('목이 아픈 분께 맞습니다. 허리가 불편하시면 맞지 않습니다. 가로 30cm, 500g. 면 소재. 구성품: 베개 1개. 세탁은 찬물로. 배송 2일. 반품은 7일 안. 제조사 가나, 고객센터 02-000. 시험 성적서 있음').length===10,'모두 든 글');
ok(c('접이식 받침대. 알루미늄 소재입니다. 내일 도착합니다.').length===2,'예시 두 가지: '+c('접이식 받침대. 알루미늄 소재입니다. 내일 도착합니다.'));
ok(!c('고급스럽고 세련된 디자인. 모두가 좋아합니다').length,'꾸미는 말만 있는 글: '+c('고급스럽고 세련된 디자인. 모두가 좋아합니다'));
ok(Object.keys(d.M).length===5&&d.M['쿠팡']===780,'너비');
const k=load('know.js');const r=k.plan(k.DM);ok(r.s.length===5&&!r.g.length,'기본 계획 '+r.g);
ok(k.plan({w:'주식 종목 고르기',h:'5'}).g.length===1,'투자 경고');ok(k.plan({w:'부가세 정리'}).g.length===1,'세무 경고');ok(k.plan({w:'빵 굽기',h:'0'}).m===0,'시간 0');
ok(k.plan({w:'빵',h:'3'}).cap===4,'한 달 건수 '+k.plan({w:'빵',h:'3'}).cap);ok(!/NaN|undefined/.test(JSON.stringify(k.plan({}))),'빈 값');ok(!/NaN/.test(JSON.stringify(k.plan({y:'가',h:'나'}))),'글자 넣기');
ok(k.plan({w:'약속 잡기'}).g.length===0,'낱말 속 약: '+k.plan({w:'약속 잡기'}).g);
console.log('틀림',bad);process.exit(bad?1:0);
