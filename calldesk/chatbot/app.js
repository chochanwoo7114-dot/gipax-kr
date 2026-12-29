(()=>{'use strict';
const $=i=>document.getElementById(i),B=window.GIPBOT,K=window.GIPPACK,el=(t,c,x)=>{const e=document.createElement(t);if(c)e.className=c;if(x!=null)e.textContent=x;return e},BF=['name','tel','time','off','addr','park'],KO={name:'이름',tel:'전화',time:'시간',off:'휴무',addr:'주소',park:'주차'};
let kind='shop',qa=[],bot=null,tm;
const D={name:'우리 가게',tel:'02-000-0000',time:'평일 오전 10시부터 오후 6시까지',off:'토요일과 일요일',addr:'서울 ○○구 ○○로 1',park:'가게 앞에 두 대까지 댈 수 있습니다.'};
const val=k=>$('b-'+k).value.trim()||D[k],sub=s=>s.replace(/\{(이름|전화|시간|휴무|주소|주차)\}/g,(_,k)=>val(BF.find(x=>KO[x]===k)));
const data=()=>({name:val('name'),color:K.P[kind][1],hello:sub(K.P[kind][2]),tel:val('tel'),qa:qa.map(x=>[x[0],x[1],sub(x[2])]).filter(x=>x[0]&&x[2]),stop:K.stop[kind]||[]});
function draw(){const h=el('div');h.style.height='100%';$('pv').replaceChildren(h);B.mount(h,data(),{inline:1});left()}
function left(){const n=qa.reduce((s,x)=>s+(x[2].match(/\[[^\]]+\]/g)||[]).length,0);$('lf').textContent=`질문 ${qa.length}개. ${n?`[ ] 로 표시한 ${n}곳을 우리 가게 값으로 바꾸세요.`:'채울 곳을 모두 채웠습니다.'}`}
const later=()=>{clearTimeout(tm);tm=setTimeout(draw,400)};
function row(x,open){const d=el('details'),s=el('summary','',x[0]||'새 질문'),a=el('label','','묻는 말'),i=el('input'),b=el('label','','비슷한 말(쉼표로 나누기)'),j=el('input'),c=el('label','','답'),t=el('textarea'),r=el('button','x','이 질문 빼기');d.open=!!open;i.value=x[0];j.value=x[1];t.value=x[2];t.rows=3;i.maxLength=80;j.maxLength=160;t.maxLength=500;i.oninput=()=>{x[0]=i.value;s.textContent=i.value||'새 질문';later()};j.oninput=()=>{x[1]=j.value;later()};t.oninput=()=>{x[2]=t.value;s.classList.toggle('need',/\[[^\]]+\]/.test(x[2]));later()};s.classList.toggle('need',/\[[^\]]+\]/.test(x[2]));r.type='button';r.onclick=()=>{qa.splice(qa.indexOf(x),1);d.remove();draw()};a.append(i);b.append(j);c.append(t);d.append(s,a,b,c,r);return d}
function load(k){kind=k;qa=(K.P[k][3]+'\n'+K.common).split('\n').map(l=>l.split('|'));$('ql').replaceChildren(...qa.map(x=>row(x)));document.querySelectorAll('#kd button').forEach(b=>b.setAttribute('aria-pressed',b.dataset.k===k));draw();cnt()}
document.querySelectorAll('#kd button').forEach(b=>b.onclick=()=>load(b.dataset.k));
BF.forEach(k=>$('b-'+k).addEventListener('input',later));
$('ad').onclick=()=>{const x=['','',''];qa.unshift(x);const r=row(x,1);$('ql').prepend(r);r.querySelector('input').focus();left()};
$('cs').onclick=()=>{const q=s=>'"'+String(s).replace(/^([=+\-@])/,"'$1").replace(/"/g,'""')+'"',b=new Blob(['\ufeff'+[['묻는 말','비슷한 말','답'],...data().qa].map(r=>r.map(q).join(',')).join('\r\n')],{type:'text/csv'}),a=el('a');a.href=URL.createObjectURL(b);a.download='질문과_답.csv';a.click()};
// 같은 질문 찾기
const EX={shop:'배송 언제 와요?\n주문했는데 언제 도착하나요\n환불 언제 되나요\n사이즈 교환하고 싶어요\n택배 어디쯤 왔나요?\n배송 얼마나 걸려요\n재입고 언제 되나요\n오늘 주문하면 언제 출고돼요?\n반품할게요\n배송비 얼마예요\n주소 잘못 적었어요\n취소하고 싶어요',hosp:'예약하고 싶어요\n토요일에도 하나요?\n주차 되나요\n점심시간이 몇 시예요\n실비 서류 떼 주시나요\n예약 바꿀 수 있어요?\n일요일 진료하나요\n처음 가는데 뭐 가져가요?\n주차장 있어요?\n오늘 예약 되나요'};
function cnt(){const t=$('pt').value.trim()||(EX[kind]||EX.shop),L=t.split('\n').map(x=>x.replace(/^\s*\d+[.)]\s*/,'').trim()).filter(Boolean).slice(0,2000),r=B.count(L,qa),n=L.length-r.non.length,m=Math.max(1,+$('mn').value||2);$('ex').hidden=!!$('pt').value.trim();$('cr').replaceChildren(...r.hit.slice(0,8).map(([i,a])=>{const l=el('li'),b=el('b','',qa[i][0]),w=el('span','bar'),s=el('span','','' );w.style.width=Math.round(a.length/r.hit[0][1].length*100)+'%';l.append(b,el('em','',a.length+'번'),w);return l}));$('cs2').textContent=`질문 ${L.length}개 가운데 ${n}개는 이미 있는 답으로 끝납니다. 하나에 ${m}분씩이면 ${n*m}분입니다.${r.non.length?` 나머지 ${r.non.length}개는 사람이 답하거나 새 답을 더해야 합니다.`:''}`}
$('pt').addEventListener('input',cnt);$('mn').addEventListener('input',cnt);
load(new URLSearchParams(location.search).get('k')in K.P?new URLSearchParams(location.search).get('k'):'shop');
})();
