(function(){var D=document,IN=D.documentElement.className.indexOf('in')>=0,F=[].slice.call(D.querySelectorAll('.f')),small=function(){return innerWidth<1100};
function size(){if(window.parent!==window)parent.postMessage({gip300:D.body.scrollHeight},'*')}
function set(f,on){f.classList.toggle('off',!on);f.querySelector('h2 button').setAttribute('aria-expanded',on)}
function lay(){F.forEach(function(f,i){set(f,!small()||f.id===location.hash.slice(1)||!location.hash&&i===0)});size()}
F.forEach(function(f){f.querySelector('h2 button').addEventListener('click',function(){if(!small())return;set(f,f.classList.contains('off'));size()})});
[].forEach.call(D.querySelectorAll('a[href^="#"]'),function(a){a.addEventListener('click',function(e){var f=D.getElementById(a.getAttribute('href').slice(1));if(!f)return;e.preventDefault();set(f,true);size();f.scrollIntoView({block:'start'})})});
if(IN)[].forEach.call(D.querySelectorAll('.two a'),function(a){a.href+='?in=1'});
var w=innerWidth;lay();addEventListener('load',size);addEventListener('resize',function(){if(innerWidth!==w){w=innerWidth;lay()}})})();
