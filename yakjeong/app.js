(()=>{'use strict';
const $=i=>document.getElementById(i),E=s=>String(s).replace(/[&<>"']/g,c=>'&#'+c.charCodeAt(0)+';'),W=n=>Math.round(n).toLocaleString('ko-KR')+'원',KEY='gip-yakjeong',DAY=864e5;
/* r: 빌려 쓰는 물건(표준약관 10% 기준을 견줄 수 있음), n: 회사마다 계산이 달라 물어봐야 하는 것 */
const K={'인터넷·TV':'n','휴대폰·전화':'n','포스':'r','카드단말기':'n','키오스크':'r','테이블오더':'r','서빙로봇':'r','CCTV·보안':'n','정수기·비데':'r','복합기':'r','냉난방·주방 기기':'r','차량':'n','그 밖의 렌탈':'r'};
const WHY={'인터넷·TV':'통신사는 그동안 깎아 준 요금을 기준으로 할인반환금을 매깁니다. 고객센터에 할인반환금, 사은품 반환금, 장비값을 따로 물어보세요.','휴대폰·전화':'남은 기계값과 할인반환금이 섞여 있습니다. 두 금액을 따로 물어보세요.','카드단말기':'밴사나 대리점이 준 지원금을 돌려 달라고 할 수 있습니다. 계약서의 지원금과 약속 건수를 확인하세요.','CCTV·보안':'빌린 장비와 출동 서비스가 한 계약에 묶인 경우가 많습니다. 두 가지를 나누어 물어보세요.','차량':'리스와 장기 렌트는 계산이 다릅니다. 계약서의 중도 해지 표를 먼저 보세요.'};
const D=s=>{const m=/^(\d{4})-(\d\d)-(\d\d)$/.exec(s||'');if(!m)return null;const d=new Date(+m[1],m[2]-1,+m[3]);return d.getMonth()===m[2]-1&&+m[1]>1999&&+m[1]<2100?d:null};
const Z=n=>String(n).padStart(2,'0'),I=d=>`${d.getFullYear()}-${Z(d.getMonth()+1)}-${Z(d.getDate())}`,H=d=>`${d.getFullYear()}년 ${d.getMonth()+1}월 ${d.getDate()}일`;
const add=(d,n)=>{const x=new Date(d.getFullYear(),d.getMonth()+n,1),l=new Date(x.getFullYear(),x.getMonth()+1,0).getDate();x.setDate(Math.min(d.getDate(),l));return x};
const gap=(a,b)=>Math.round((Date.UTC(b.getFullYear(),b.getMonth(),b.getDate())-Date.UTC(a.getFullYear(),a.getMonth(),a.getDate()))/DAY);
const T=()=>{const n=new Date();return new Date(n.getFullYear(),n.getMonth(),n.getDate())};
const num=i=>{const v=$(i).value.replace(/[^\d]/g,'');return v?Math.min(+v,1e10):0};
const ends=c=>add(D(c.s),c.t),left=c=>gap(T(),ends(c));
/* 남은 임대료 = 월 임대료 × 남은 날 ÷ 30. 1년 넘는 계약은 그 10%, 1년 이하는 남은 임대료 30%와 전체 임대료 10% 가운데 적은 쪽 */
const base=c=>{const d=Math.max(0,Math.min(left(c),gap(D(c.s),ends(c)))),r=c.m*d/30;return{r,p:c.t>12?r*.1:Math.min(r*.3,c.m*c.t*.1)}};
const okc=c=>c&&K[c.k]&&D(c.s)&&c.t>=1&&c.t<=120&&c.m>=0&&c.m<=1e8;
const sample=()=>[['인터넷·TV',44000,-38],['정수기·비데',35900,-34.5],['포스',33000,-22],['키오스크',150000,-12],['CCTV·보안',55000,-8]].map(x=>{const f=Math.floor(x[2]),d=add(T(),f);if(f!==x[2])d.setDate(d.getDate()+15);return{k:x[0],n:'',m:x[1],s:I(d),t:36}});
let L=[],ex=true,ed=-1,ck={};
try{const j=JSON.parse(localStorage.getItem(KEY)||'null');if(j){ck=j.c||{};if(Array.isArray(j.l)){L=j.l.filter(okc).slice(0,30);ex=false}}}catch(e){}
if(ex)L=sample();
const save=()=>{try{localStorage.setItem(KEY,JSON.stringify(ex?{c:ck}:{l:L,c:ck}))}catch(e){}};
const nm=c=>c.n?`${c.k} (${c.n})`:c.k;
const say=c=>{const d=left(c);return d<0?['o','끝난 지 '+(-d)+'일','약정이 끝났습니다. 자동으로 늘어난 조건이 없는지 보고, 요금을 다시 물어보세요.']:d===0?['o','오늘 끝남','오늘 약정이 끝납니다. 요금과 반납 조건을 물어보세요.']:d<=60?['w',d+'일 남음','지금이 물어볼 때입니다. 그대로 쓸 때와 바꿀 때의 조건을 함께 받으세요.']:['k',d>=365?`${Math.floor(d/365)}년 ${Math.floor(d%365/30)}달 남음`:d>=60?`${Math.floor(d/30)}달 남음`:d+'일 남음','']};
function board(){const t=T(),a=add(t,-12),b=L.reduce((x,c)=>{const e=ends(c);return e>x?e:x},add(t,24)),w=gap(a,b)||1,P=d=>Math.max(0,Math.min(100,gap(a,d)/w*100));
 const ord=L.map((c,i)=>i).sort((x,y)=>ends(L[x])-ends(L[y]));let y='';for(let q=a.getFullYear()+1;q<=b.getFullYear();q++){const p=P(new Date(q,0,1));if(p<96)y+=`<i style="left:${p}%">${q}</i>`}
 $('ex').hidden=!ex;$('emp').hidden=L.length>0;$('ax').innerHTML=L.length?y+`<b style="left:${P(t)}%">오늘</b>`:'';
 $('bd').innerHTML=ord.map(i=>{const c=L[i],s=D(c.s),e=ends(c),v=say(c),A=P(s),B=P(e),N=P(t);return`<li class="${v[0]}"><div class="nm"><b>${E(nm(c))}</b><span>한 달 ${W(c.m)}</span></div><div class="tr" role="img" aria-label="${H(s)}부터 ${H(e)}까지"><u style="left:${A}%;width:${Math.max(.8,B-A)}%"></u>${e<t?`<s style="left:${B}%;width:${Math.max(.8,N-B)}%"></s>`:''}<em style="left:${N}%"></em></div><div class="st"><strong>${v[1]}</strong><span>${H(e)} 끝</span></div>${v[2]?`<p>${v[2]}</p>`:''}<div class="ac"><button type="button" data-c="${i}">해지 비용 보기</button><button type="button" data-e="${i}">고치기</button><button type="button" data-d="${i}">지우기</button></div></li>`}).join('');
 $('s1').textContent=W(L.reduce((x,c)=>x+c.m,0));$('s2').textContent=L.filter(c=>left(c)<=0).length+'건';$('s3').textContent=L.filter(c=>left(c)>0&&left(c)<=183).length+'건';
 const o=$('pk').value;$('pk').innerHTML=ord.map(i=>`<option value="${i}">${E(nm(L[i]))}, 한 달 ${W(L[i].m)}</option>`).join('')||'<option value="">위에 약정을 먼저 넣으세요</option>';const want=ord.find(i=>String(i)===o&&K[L[i].k]==='r');$('pk').value=String(want??ord.find(i=>K[L[i].k]==='r'&&left(L[i])>60)??ord[0]??'');cut()}
function cut(){const c=L[$('pk').value];if(!c){$('ct').innerHTML='<p>약정을 넣으면 지금 끊을 때의 기준 금액이 나옵니다.</p>';$('lt').value='';return}
 const q=['q1','q2','q3','q4'].map(num),sum=q.reduce((a,b)=>a+b,0),d=left(c),r=K[c.k]==='r',B=base(c);let h='';
 if(d<=0)h=`<p class="big">0원부터 확인하세요</p><p>${E(nm(c))} 약정은 ${H(ends(c))}에 끝났습니다. 자동으로 약정이 늘어났는지, 철거비나 반납비가 있는지만 물어보세요.</p>`;
 else if(!r)h=`<p class="big">물어봐야 아는 금액입니다</p><p>${WHY[c.k]}</p>`;
 else h=`<p class="big">약 ${W(B.p)}</p><p>${c.t>12?'남은 임대료의 10%로 계산한 위약금입니다.':'남은 임대료의 30%와 전체 임대료의 10% 가운데 적은 쪽입니다.'} 남은 날은 ${d}일, 남은 임대료는 약 ${W(B.r)}입니다.</p>`;
 if(sum>0)h+=`<table><tr><th>업체가 요구한 돈</th><td>${W(sum)}</td></tr>${r&&d>0?`<tr><th>위약금만 견주면</th><td>${q[0]>B.p+1?W(q[0]-B.p)+' 많음':'기준 안쪽'}</td></tr>`:''}${q[1]+q[2]+q[3]>0?`<tr><th>할인, 설치, 철거로 더한 돈</th><td>${W(q[1]+q[2]+q[3])}</td></tr>`:''}</table>${r&&d>0&&q[0]>B.p+1?'<p>계산 근거를 글로 받으세요. 답이 맞지 않으면 한국공정거래조정원에 조정을 신청할 수 있습니다.</p>':''}`;
 $('ct').innerHTML=h;
 const X=['위약금','할인받은 요금 반환','설치비','철거비와 반납비'].map((n,i)=>q[i]?`${n} ${W(q[i])}`:'').filter(Boolean);
 $('lt').value=`안녕하세요. [가게 이름]입니다.\n${H(D(c.s))}에 시작한 ${nm(c)} 계약을 해지하면 드는 돈을 확인하고 싶습니다.\n${X.length?`\n안내받은 금액: ${X.join(', ')}\n`:''}\n아래 네 가지를 글로 보내 주세요.\n1. 위약금을 계산한 식과 계약서 조항\n2. 할인 반환금, 설치비, 철거비를 따로 받는다면 금액과 계약서 조항\n3. 장비를 돌려드리는 방법과 받았다는 확인서\n4. 해지가 끝나는 날과 마지막 청구 금액\n${r&&d>0?`\n${c.t>12?'공정거래위원회 표준약관은 1년 넘는 계약을 빌린 쪽이 해지할 때 남은 임대료의 10%를 위약금으로 정하고 있습니다.':'소비자분쟁해결기준은 1년 이하 계약의 위약금을 남은 임대료의 30%와 전체 임대료의 10% 가운데 적은 금액으로 정하고 있습니다.'} 이 기준으로는 약 ${W(B.p)}입니다. 다르다면 까닭을 알려 주세요.\n`:''}\n[이름] [전화번호]`}
function cmp(){const n=Math.min(120,Math.max(1,num('cn')||36)),x=num('cx'),R=[['지금 그대로',num('a1')*n,num('a1')*n,0],['견적 가',num('b1')*n+num('b2')-num('b3')+x,num('b1'),num('b3')],['견적 나',num('c1')*n+num('c2')-num('c3')+x,num('c1'),num('c3')]],V=R.filter((r,i)=>[num('a1'),num('b1'),num('c1')][i]>0),lo=Math.min(...V.map(r=>r[1])),W1=V.filter(r=>r[1]===lo),mx=Math.max(...V.map(r=>Math.max(0,r[1])),1),g=Math.max(...V.map(r=>r[3]),0);
 if(V.length<2){$('co').innerHTML='<p>두 곳 이상의 월 요금을 넣으면 견줄 수 있습니다.</p>';return}
 const G=V.find(r=>r[3]===g&&g>0),K0=V.find(r=>r[0]==='지금 그대로');
 $('co').innerHTML=`<p class="big">${W1.length>1?'총액이 같은 곳이 있습니다':W1[0][0]==='지금 그대로'?'바꾸지 않는 편이 쌉니다':W1[0][0]+' 쪽이 가장 쌉니다'}</p><ol>${V.map(r=>`<li class="${r[1]===lo?'lo':''}"><span>${r[0]}</span><i style="width:${Math.max(1,Math.max(0,r[1])/mx*100)}%"></i><b>${W(r[1])}</b><em>한 달로 나누면 ${W(r[1]/n)}</em></li>`).join('')}</ol>${G&&!W1.includes(G)?`<p>사은품은 ${G[0]} 쪽이 가장 많지만, ${n}달 총액은 ${W(G[1]-lo)} 더 듭니다.</p>`:K0&&K0[1]>lo?`<p>지금 그대로 쓸 때보다 ${n}달 동안 ${W(K0[1]-lo)} 덜 듭니다.</p>`:''}`}
const fmt=i=>{const x=$(i);x.addEventListener('input',()=>{const v=x.value.replace(/[^\d]/g,'').slice(0,10);x.value=v?(+v).toLocaleString('ko-KR'):''})};
['fmm','q1','q2','q3','q4','a1','b1','b2','b3','c1','c2','c3','cx'].forEach(fmt);
$('fk').innerHTML=Object.keys(K).map(k=>`<option>${k}</option>`).join('');$('fk').value='키오스크';
$('ad').addEventListener('submit',e=>{e.preventDefault();const c={k:$('fk').value,n:$('fn').value.trim().slice(0,20),m:num('fmm'),s:$('fs').value,t:parseInt($('ft').value,10)},m=$('am');m.className='msg er';
 if(!c.m)return m.textContent='한 달 요금을 적어 주세요.',$('fmm').focus();if(c.m>1e8)return m.textContent='한 달 요금이 너무 큽니다. 다시 확인해 주세요.',$('fmm').focus();if(!D(c.s))return m.textContent='시작한 날을 골라 주세요.',$('fs').focus();if(!(c.t>=1&&c.t<=120))return m.textContent='약정 기간은 1달에서 120달 사이로 적어 주세요.',$('ft').focus();
 if(ex){L=[];ex=false;ed=-1}if(ed<0&&L.length>=30)return m.textContent='약정은 30개까지 넣을 수 있습니다.';if(ed>=0)L[ed]=c;else L.push(c);m.className='msg';m.textContent=ed>=0?'고쳤습니다.':`${nm(c)} 약정을 넣었습니다. ${H(ends(c))}에 끝납니다.`;done();board();save()});
function done(){ed=-1;$('fb').textContent='약정 넣기';$('fc').hidden=true;$('fn').value='';$('fmm').value=''}
$('fc').onclick=()=>{done();$('am').textContent=''};
$('bd').addEventListener('click',e=>{const b=e.target.closest('button');if(!b)return;if(b.dataset.c!=null){$('pk').value=b.dataset.c;cut();$('cut').scrollIntoView();$('pk').focus({preventScroll:true})}
 else if(b.dataset.e!=null){const c=L[ed=+b.dataset.e];if(ex){ex=false;save()}$('fk').value=c.k;$('fn').value=c.n;$('fmm').value=c.m.toLocaleString('ko-KR');$('fs').value=c.s;$('ft').value=c.t;$('fb').textContent='고친 내용 넣기';$('fc').hidden=false;$('ad').scrollIntoView({block:'center'});$('fmm').focus({preventScroll:true});board()}
 else{const c=L.splice(+b.dataset.d,1)[0];ex=false;done();board();save();$('am').className='msg';$('am').textContent=nm(c)+' 약정을 지웠습니다.'}});
$('clr').onclick=()=>{L=[];ex=false;done();board();save();$('am').className='msg';$('am').textContent='모두 비웠습니다. 첫 약정을 넣어 보세요.';$('fk').focus()};
$('ics').onclick=()=>{const t=T(),V=[],s=x=>x.replace(/[\\;,]/g,'\\$&'),f=d=>I(d).replace(/-/g,'');L.forEach((c,i)=>{const e=ends(c),b=new Date(e);b.setDate(b.getDate()-60);[[b,'조건 물어볼 때: '+nm(c)],[e,'약정 끝나는 날: '+nm(c)]].forEach((x,j)=>{if(x[0]>=t){const z=new Date(x[0]);z.setDate(z.getDate()+1);V.push(`BEGIN:VEVENT\r\nUID:${f(x[0])}-${i}${j}-${c.m}@gipax.kr\r\nDTSTAMP:${f(t)}T000000Z\r\nDTSTART;VALUE=DATE:${f(x[0])}\r\nDTEND;VALUE=DATE:${f(z)}\r\nSUMMARY:${s(x[1])}\r\nBEGIN:VALARM\r\nACTION:DISPLAY\r\nDESCRIPTION:${s(x[1])}\r\nTRIGGER:PT9H\r\nEND:VALARM\r\nEND:VEVENT`)}})});
 if(!V.length)return $('bm').textContent='앞으로 올 날짜가 없습니다. 약정을 먼저 넣으세요.';const a=document.createElement('a');a.href=URL.createObjectURL(new Blob([`BEGIN:VCALENDAR\r\nVERSION:2.0\r\nPRODID:-//GIPAX//yakjeong//KO\r\n${V.join('\r\n')}\r\nEND:VCALENDAR\r\n`],{type:'text/calendar'}));a.download='gage-yakjeong.ics';document.body.append(a);a.click();a.remove();setTimeout(()=>URL.revokeObjectURL(a.href),3e3);$('bm').textContent=`날짜 ${V.length}개를 달력 파일로 만들었습니다. 파일을 열면 달력에 들어갑니다.`};
const cp=async(t,m)=>{if(!t)return $(m).textContent='복사할 내용이 없습니다.';try{await navigator.clipboard.writeText(t)}catch(e){const a=document.createElement('textarea');a.value=t;document.body.append(a);a.select();document.execCommand('copy');a.remove()}$(m).textContent='복사했습니다.'};
$('lc').onclick=()=>cp($('lt').value,'lm');$('ac').onclick=()=>cp([...document.querySelectorAll('#aq li')].map((x,i)=>`${i+1}. ${x.textContent}\n답: `).join('\n\n'),'qm');
$('pk').onchange=cut;['q1','q2','q3','q4'].forEach(i=>$(i).addEventListener('input',cut));['cn','cx','a1','b1','b2','b3','c1','c2','c3'].forEach(i=>$(i).addEventListener('input',cmp));
document.querySelectorAll('#af input').forEach((x,i)=>{x.checked=!!ck[i];x.onchange=()=>{ck[i]=x.checked;save()}});
$('put').onclick=()=>{if(ex||!L.length)return $('fm-m').textContent='위에서 내 약정을 먼저 넣어 주세요. 지금은 예시입니다.';$('fm-x').value=(L.map(c=>`${nm(c)}: 한 달 ${W(c.m)}, ${H(ends(c))} 끝`).join('\n')+'\n'+$('fm-x').value).slice(0,1500);$('fm-m').className='';$('fm-m').textContent='내 약정 목록을 넣었습니다. 보내기 전에 지우고 싶은 줄을 지우세요.'};
board();cmp();
})();
