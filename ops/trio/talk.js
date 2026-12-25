(()=>{'use strict';
const $=i=>document.getElementById(i),e=s=>String(s??'').replace(/[&<>"']/g,c=>'&#'+c.charCodeAt(0)+';'),Q=(s,r=document)=>[...r.querySelectorAll(s)];
/* 예시: 둘 다 눌러야 연락처가 보인다 */
const TB=Q('#tal button');TB.forEach(b=>b.onclick=()=>{b.setAttribute('aria-pressed',b.getAttribute('aria-pressed')!='true');const y=TB.filter(x=>x.getAttribute('aria-pressed')=='true').length;$('tal').classList.toggle('j',y==2);Q('.cx',$('tal')).forEach(c=>{c.dataset.n=c.dataset.n||c.textContent;c.textContent=y==2?c.dataset.y:c.dataset.n});$('tm').textContent=y==2?'예시: 둘 다 좋다고 해서 서로의 연락처가 보입니다.':y?'예시: 한쪽만 좋다고 했습니다. 연락처는 아직 가려져 있습니다.':'예시입니다. 두 단추를 모두 눌러 보세요.'});
/* 올라온 글: {id,s:'c'|'p',f,h,t,m:[...]} */
let LS=[],K='';const card=x=>`<article class="cd ${x.s}"><small>${x.s=='c'?'회사가 찾는 일':'전문가 소개'}${x.id?', '+e(x.id):''}</small><h3>${e(x.h)}</h3><p>${e(x.t)}</p><p class="mt">${x.m.filter(Boolean).map(v=>`<span>${e(v)}</span>`).join('')}</p>${x.id?`<button class="b o" data-id="${e(x.id)}">${x.s=='c'?'이 일로 이야기하기':'이분과 이야기하기'}</button>`:''}</article>`;
const list=()=>{const a=LS.filter(x=>!K||x.s==K);$('cards').innerHTML=a.map(card).join('')||`<div class="em"><p><b>아직 올라온 글이 없습니다.</b> 이제 문을 열었습니다. 회사의 고민이나 전문가의 경험을 첫 글로 적어 주세요.</p><a class="b" href="#write">글 쓰기</a></div>`};list();
fetch('/seniorpro/talk/list.json?d='+new Date().toISOString().slice(0,10)).then(x=>x.json()).then(x=>{LS=x.list||[];list()}).catch(()=>{});
$('fil').onclick=v=>{const b=v.target.closest('button');if(!b)return;K=b.dataset.k;Q('button',$('fil')).forEach(x=>x.setAttribute('aria-pressed',x==b));list()};
const to=(k,t)=>{$('fm-k').selectedIndex=k;$('fm-x').value=t;$('ask').scrollIntoView();$('fm-n').focus({preventScroll:true})};
$('cards').onclick=v=>{const b=v.target.closest('[data-id]');if(b)to(2,`고른 글: ${b.dataset.id}\n제 소개: \n이야기할 수 있는 때: `)};
/* 글 쓰기 */
let S='c';const v=i=>$(i).value.trim();
const biz=s=>{const d=s.replace(/\D/g,'');if(d.length!=10)return 0;const w=[1,3,7,1,3,7,1,3,5];let n=0;for(let i=0;i<9;i++)n+=d[i]*w[i];n+=Math.floor(d[8]*5/10);return(10-n%10)%10==+d[9]};
const LEAK=/[^\s@]+@[^\s@]+\.[a-z]{2,}|0\d{1,2}[\s.-]?\d{3,4}[\s.-]?\d{4}|https?:|www\.|카톡|오픈채팅/i;
const get=()=>S=='c'?{s:'c',h:v('c3').split(/[.\n]/)[0].slice(0,60)||'풀고 싶은 일을 적어 주세요',t:(v('c4')?'받고 싶은 것: '+v('c4'):'끝나면 받고 싶은 것을 적어 주세요'),m:[$('c1').value,v('c2'),$('c5').value,$('c6').value,v('c7')&&'자문료 '+v('c7')]}:{s:'p',h:v('p3')||'마지막에 맡은 일을 적어 주세요',t:v('p4')||'도울 수 있는 일을 적어 주세요',m:[$('p1').value,yr()?`경력 ${yr()}년`:'',v('p5'),$('p6').value,v('p7')&&'자문료 '+v('p7')]};
const yr=()=>{const n=Math.floor(+v('p2'));return n>=1&&n<=70?n:0};
const draw=()=>{const n=Q('#wc fieldset input:checked').length;$('emp').className=n?'wa':'';$('emp').innerHTML=n?`${n}가지가 직원에 가까운 일입니다. 이름이 자문이어도 고용으로 볼 수 있어 여기에 올리지 않습니다. <a href="/hire/">채용 공고 도움 열기</a>`:'';$('pub').hidden=!$('p8').checked;$('wc').hidden=S!='c';$('wp').hidden=S!='p';
const x=get(),all=[S=='c'?[v('c2'),v('c3'),v('c4'),v('c7')]:[v('p3'),v('p4'),v('p5'),v('p7')]].flat().join(' ');$('pv').innerHTML=card(x);
const C=S=='c'?[[!n,'직원을 뽑는 일이 아니다'],[v('c3').length>=10,'풀고 싶은 일을 10자 넘게 적었다'],[v('c4').length>=4,'끝나면 받을 것이 있다'],[biz(v('c8')),'사업자등록번호가 맞는 번호다'],[!LEAK.test(all),'글에 연락처나 주소가 없다']]:[[v('p3').length>=4,'마지막에 맡은 일을 적었다'],[v('p4').length>=10,'도울 수 있는 일을 10자 넘게 적었다'],[yr()>0,'경력은 1년에서 70년 사이다'],[!LEAK.test(all),'글에 연락처나 주소가 없다']];
$('chk').innerHTML=C.map(c=>`<li class="${c[0]?'y':''}">${c[1]}</li>`).join('');$('go').disabled=!C.every(c=>c[0])};
Q('.tabs button').forEach(b=>b.onclick=()=>{S=b.dataset.s;Q('.tabs button').forEach(x=>x.setAttribute('aria-pressed',x==b));draw()});for(const f of['wc','wp']){$(f).addEventListener('input',draw);$(f).addEventListener('submit',x=>x.preventDefault())}
$('go').onclick=()=>{const x=get();to(S=='c'?0:1,S=='c'?`풀고 싶은 일: ${v('c3')}\n받고 싶은 것: ${v('c4')}\n${x.m.filter(Boolean).join(', ')}\n사업자등록번호: ${v('c8')}`:`마지막에 맡은 일: ${v('p3')}\n도울 수 있는 일: ${v('p4')}\n${x.m.filter(Boolean).join(', ')}${$('p8').checked?'\n공직 경력 있음(제한 여부 확인 필요)':''}`)};
draw();
})();
