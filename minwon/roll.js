// 하얀 띠 굴리기. 4초마다 다음 사례. 손을 올리거나 멈춤을 누르면 선다
document.querySelectorAll('.gxr').forEach(r=>{const L=[...r.querySelectorAll('li')],b=r.querySelector('button');let i=0,hold=0,stop=matchMedia('(prefers-reduced-motion:reduce)').matches;
const lab=()=>{b.setAttribute('aria-pressed',stop);b.setAttribute('aria-label',stop?'사례 다시 넘기기':'사례 멈추기')};
const go=()=>{const o=L[i];i=(i+1)%L.length;L.forEach(l=>l.classList.remove('off'));o.classList.remove('on');o.classList.add('off');L[i].classList.remove('off');L[i].classList.add('on')};
b.hidden=false;b.onclick=()=>{stop=!stop;lab();if(!stop)go()};lab();
r.addEventListener('pointerenter',e=>{if(e.pointerType==='mouse')hold=1});r.addEventListener('pointerleave',()=>hold=0);r.addEventListener('focusin',e=>{if(e.target!==b)hold=1});r.addEventListener('focusout',()=>hold=0);
setInterval(()=>{if(!stop&&!hold&&!document.hidden)go()},4000)});
