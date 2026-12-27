'use strict';
const $=i=>document.getElementById(i),E=s=>String(s).replace(/[&<>"]/g,c=>'&#'+c.charCodeAt(0)+';');
const N=[['y','있음'],['p','만드는 중'],['n','없음'],['x','해당 없음']],F=Q.map((q,i)=>i).filter(i=>Q[i][7]),MIN={'취업규칙':10,'안전 담당자':20};
const EX='yypypnynyyyynnpnyyyp';let st={},ex=true;
const load=()=>{try{const j=JSON.parse(localStorage.getItem('gip-vendorqa')||'null');if(j&&j.s){st={};F.forEach(i=>{if('ypnx'.includes(j.s[Q[i][1]]||'-'))st[i]=j.s[Q[i][1]]});$('em').value=j.e||'';ex=false;return}}catch(e){}F.forEach((i,k)=>st[i]=EX[k]);$('em').value=35};
const save=()=>{try{const s={};F.forEach(i=>{if(st[i])s[Q[i][1]]=st[i]});localStorage.setItem('gip-vendorqa',JSON.stringify({s,e:$('em').value}))}catch(e){}};
const em=()=>{const n=parseInt($('em').value,10);return n>0&&n<1e6?n:0};
const late=q=>'아직 '+q[4][0]+' 자료가 없습니다. [담당]이 [날짜]까지 마련하겠습니다.';
const ans=(q,s)=>s==='y'?q[5]:s==='p'?q[4][0]+' 자료를 만들고 있습니다. [날짜]까지 마치고 보내 드리겠습니다.':s==='n'?late(q):s==='x'?'우리 회사에는 해당하지 않습니다. 까닭은 [까닭]입니다.':'';
const law=q=>{if(!q[8])return'';const m=MIN[q[1]],n=em();return q[8]+(m&&n&&n<m?' 지금 직원 수로는 의무가 아닐 수 있지만 거래처는 물을 수 있습니다.':'')};
const link=q=>q[9]?`<a href="${E(q[9])}">이 일을 돕는 화면 열기</a>`:'';
function rows(){let o='',a=-1;F.forEach(i=>{const q=Q[i];if(q[0]!==a){a=q[0];o+=`<h2 class="ar">${E(A[a])}</h2>`}
 o+=`<fieldset class="q" data-i="${i}"><legend>${E(q[2])}</legend><p class="wh">${E(q[3])}</p><div class="op">${N.map(n=>`<label><input type="radio" name="q${i}" value="${n[0]}"${st[i]===n[0]?' checked':''}><span>${n[1]}</span></label>`).join('')}</div></fieldset>`});$('qs').innerHTML=o;paint()}
function paint(){document.querySelectorAll('.q').forEach(f=>f.dataset.s=st[f.dataset.i]||'')}
function out(){const c={y:0,p:0,n:0,x:0};let d=0;F.forEach(i=>{if(st[i]){c[st[i]]++;d++}});
 $('ex').hidden=!ex;$('c1').textContent=c.y;$('c2').textContent=c.p+c.n;$('c3').textContent=F.length-d;
 $('bars').innerHTML=A.map((a,k)=>{const L=F.filter(i=>Q[i][0]===k&&st[i]!=='x'),y=L.filter(i=>st[i]==='y').length;return`<li><span>${E(a)}</span><b aria-hidden="true">${L.map(i=>`<i class="${st[i]||''}"></i>`).join('')}</b><em>${L.length?`${L.length}개 가운데 ${y}개`:'해당 없음'}</em></li>`}).join('');
 const T=F.filter(i=>st[i]==='n'||st[i]==='p').sort((a,b)=>(Q[b][8]?1:0)-(Q[a][8]?1:0)||(st[a]==='n'?0:1)-(st[b]==='n'?0:1)||a-b);
 $('todo').innerHTML=T.length?T.map(i=>{const q=Q[i];return`<li><b>${E(q[1])}</b><p>${q[4].map(E).join(', ')}</p>${law(q)?`<p class="lw">${E(law(q))}</p>`:''}${link(q)}</li>`}).join(''):`<li>${d?'새로 만들 서류가 없습니다. 있는 서류의 날짜와 서명을 확인하세요.':'위에서 답을 고르면 여기에 만들 서류가 나옵니다.'}</li>`;
 const G=F.filter(i=>st[i]);$('dr').value=G.length?G.map((i,k)=>`${k+1}. ${Q[i][2]}\n답: ${ans(Q[i],st[i])}\n붙일 서류: ${st[i]==='x'?'없음':Q[i][4].join(', ')}`).join('\n\n'):'';}
document.addEventListener('change',e=>{const f=e.target.closest('.q');if(f){st[f.dataset.i]=e.target.value;ex=false;paint();out();save()}});
$('em').addEventListener('input',()=>{ex=false;out();save()});
$('rs').onclick=()=>{st={};ex=false;$('em').value='';rows();out();save();$('m1').textContent='모두 비웠습니다. 첫 질문부터 고르세요.';document.querySelector('.q input').focus()};
const cp=async(t,m)=>{if(!t){$(m).textContent='복사할 내용이 없습니다. 먼저 답을 고르세요.';return}try{await navigator.clipboard.writeText(t)}catch(e){const a=document.createElement('textarea');a.value=t;document.body.append(a);a.select();document.execCommand('copy');a.remove()}$(m).textContent='복사했습니다.'};
$('c-d').onclick=()=>cp($('dr').value,'m2');
$('c-x').onclick=()=>{const G=F.filter(i=>st[i]);cp(G.length?[['갈래','질문','상태','답','붙일 서류'],...G.map(i=>[A[Q[i][0]],Q[i][2],N.find(n=>n[0]===st[i])[1],ans(Q[i],st[i]),Q[i][4].join(', ')])].map(r=>r.join('\t')).join('\n'):'','m2')};
$('c-p').onclick=()=>{$('pr').textContent=$('dr').value;print()};
/* 받은 질문 한 줄 찾기 */
const nz=s=>s.toLowerCase().replace(/[^0-9a-z가-힣 ]/g,' ').replace(/\s+/g,' ').trim(),STOP=new Set('있습니까 합니까 했습니까 압니까 받게 관리 기록 직원 회사 우리 최근 정하고 있는지 하고 있고 모두 않습니까 하지 가지 확인 the and for you your does have has are any policy company work of free conduct code rules interest report year how many number'.split(' '));
const KEY=Q.map(q=>{const m=new Map,put=(w,s)=>{w=nz(w);if(w.length>1&&!STOP.has(w)&&!(m.get(w)>=s))m.set(w,s)};put(q[1],9);put(q[2],30);put(q[1].replace(/\s/g,''),9);q[1].split(/\s|와 |과 /).forEach(w=>put(w.replace(/(와|과)$/,''),4));q[6].split(' ').forEach(w=>put(w,5));nz(q[2]).split(' ').forEach(w=>{if(w.length>2)put(w.replace(/(에서|으로|에게|까지|을|를|이|가|은|는|의|에|와|과|도|로)$/,''),1)});return m});
function find(t){t=nz(t);if(t.length<2)return[];const u=t.replace(/\s/g,'');return KEY.map((m,i)=>{let s=0;m.forEach((v,w)=>{if(/^[a-z0-9 ]+$/.test(w)?(' '+t+' ').includes(' '+w)&&(w.length>3||(' '+t+' ').includes(' '+w+' ')):t.includes(w)||w.length>2&&u.includes(w.replace(/\s/g,'')))s+=v*(1+w.length/20)});return[s,i]}).filter(x=>x[0]>=3).sort((a,b)=>b[0]-a[0]).slice(0,3)}
const card=i=>{const q=Q[i];return`<li><b>${E(q[1])}</b><span class="sm">${E(A[q[0]])}</span><p>${E(q[3])}</p><p><strong>붙일 서류</strong> ${q[4].map(E).join(', ')}</p><p><strong>갖췄을 때 답</strong> ${E(q[5])}</p>${law(q)?`<p class="lw">${E(law(q))}</p>`:''}${link(q)}</li>`};
function look(){const v=$('sq').value,R=find(v);$('sm').textContent=nz(v).length<2?'':R.length?'가까운 항목부터 보여 드립니다. 답은 초안이니 회사 사실에 맞게 고치세요.':'맞는 항목을 찾지 못했습니다. 안전 교육, 폐기물처럼 짧은 낱말로 바꿔 보세요.';$('sr').innerHTML=R.map(x=>card(x[1])).join('')}
$('sq').addEventListener('input',look);
$('all').innerHTML=A.map((a,k)=>`<details><summary>${E(a)} 20개</summary><ul class="res"></ul></details>`).join('');
$('all').querySelectorAll('details').forEach((d,k)=>d.addEventListener('toggle',()=>{const u=d.querySelector('ul');if(d.open&&!u.innerHTML)u.innerHTML=Q.map((q,i)=>q[0]===k?card(i):'').join('')}));
window.__vq={find,Q};load();rows();out();$('sq').value='Do you have a whistleblower hotline?';look();
