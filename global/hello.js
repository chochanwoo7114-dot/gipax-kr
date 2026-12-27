(()=>{const $=i=>document.getElementById(i),v=$('hv');if(!v)return;const y=$('hy'),s=$('hs1'),D=$('hd')?JSON.parse($('hd').textContent):null,calm=matchMedia('(prefers-reduced-motion:reduce)').matches;let i=0,want=!calm;
const ui=()=>{y.textContent=v.paused?y.dataset.a:y.dataset.b;s.textContent=v.muted?s.dataset.a:s.dataset.b},play=()=>{const p=v.play();p&&p.catch(()=>{if(!v.muted){v.muted=true;v.play().catch(()=>{})}ui()})};
const go=(n,k)=>{i=(n+D.length)%D.length;const[c,m,l,g,u]=D[i];v.poster='/global/v/'+c+'.jpg';v.src='/global/v/'+c+'.mp4';v.setAttribute('aria-label',m+', '+g);$('hc').replaceChildren(Object.assign(document.createElement('i'),{className:'fl'}),m);$('hc').firstChild.style.setProperty('--i',i);const b=$('hg');b.textContent=g;b.lang=l;b.dir=l==='ar'?'rtl':'ltr';$('ho').href=u;$('ho').textContent=(c==='kr'?'200홈':m)+' 열기';if(k||want)play();ui()};
y.onclick=()=>{want=v.paused;want?play():v.pause()};s.onclick=()=>{v.muted=!v.muted;if(!v.muted){v.currentTime=0;want=true;play()}ui()};v.onplay=v.onpause=v.onvolumechange=ui;
if(D){$('hp').onclick=()=>go(i-1,!calm);$('hn').onclick=()=>go(i+1,!calm);v.onended=()=>want&&go(i+1,1);go(0)}else if(want)play();ui();
// 화면 밖에서는 멈춘다
new IntersectionObserver(x=>{const o=x[0].isIntersecting;if(!o&&!v.paused)v.pause();else if(o&&want&&v.paused&&!v.ended)play()},{threshold:.15}).observe(v);
})();
(()=>{const M=[...document.querySelectorAll('.mn')],shut=k=>M.forEach(m=>{if(m!==k)m.open=false});M.forEach(m=>m.addEventListener('toggle',()=>m.open&&shut(m)));
document.addEventListener('click',x=>{const m=x.target.closest('.mn');shut(m);if(m&&x.target.closest('.mp a'))m.open=false;const n=x.target.closest('[data-n]');if(n){n.parentNode.querySelectorAll('button').forEach(b=>b.setAttribute('aria-pressed',b===n));m.querySelectorAll('ol').forEach(o=>o.hidden=o.dataset.l!==n.dataset.n);if(innerWidth<=820)m.querySelector('ol:not([hidden])').scrollIntoView({block:'nearest'})}
const p=x.target.closest('[data-pr]');if(p){const k=document.getElementById('k'),t=document.getElementById('t');k.value='q';t.value=p.dataset.pr;document.getElementById('req').scrollIntoView();document.getElementById('o').focus({preventScroll:true})}});
document.addEventListener('keydown',x=>{if(x.key==='Escape'){const m=M.find(m=>m.open);if(m){m.open=false;m.querySelector('summary').focus()}}})})();
