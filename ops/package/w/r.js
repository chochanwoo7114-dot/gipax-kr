(function(){var D=document,d=D.getElementById('rec');if(!d||!d.showModal)return;var K='gip-wrec',$=function(i){return D.getElementById(i)},from=null,b=function(k){return d.querySelector('[data-rc="'+k+'"]')};
function view(f){$('r1').hidden=f;$('r2').hidden=!f;b('go').hidden=f;b('bk').hidden=!f;b('w').hidden=f;d.querySelector('.rb').scrollTop=0;if(f){var c=$('co').value,s=$('g3');if(!s.value&&c){var o=s.querySelector('[data-c="'+c+'"]');if(o)o.selected=true}$('g1').focus()}}
function open(){if(d.open||D.querySelector('dialog[open]'))return;from=D.activeElement;view(false);d.showModal();$('rt').focus();D.documentElement.style.overflow='hidden'}
d.addEventListener('close',function(){D.documentElement.style.overflow='';try{if(Date.now()>+(localStorage.getItem(K)||0))localStorage.setItem(K,Date.now()+864e5)}catch(e){}if(from&&from.focus)from.focus({preventScroll:true})});
D.addEventListener('click',function(e){if(e.target===d)return d.close();var x=e.target.closest('[data-rc]');if(!x)return;var k=x.dataset.rc;if(k==='o')open();else if(k==='x')d.close();else if(k==='w'){try{localStorage.setItem(K,Date.now()+6048e5)}catch(e){}d.close()}else view(k==='go')});
function hash(){if(location.hash==='#join')open()}addEventListener('hashchange',hash);hash();
var t=0;try{t=+(localStorage.getItem(K)||0)}catch(e){}
if(!location.hash&&Date.now()>t&&!navigator.webdriver)setTimeout(function(){var a=D.activeElement;if(!location.hash&&!(a&&/^(INPUT|TEXTAREA|SELECT)$/.test(a.tagName)))open()},6000)})();
