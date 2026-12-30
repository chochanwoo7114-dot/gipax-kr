(function(){if(window.__gdock)return;window.__gdock=1;var D=document,q=function(s){return D.querySelector(s)},t=0;
function box(e){if(!e)return null;var s=getComputedStyle(e),r=e.getBoundingClientRect();return s.position==='fixed'&&s.display!=='none'&&s.visibility!=='hidden'&&r.width>4&&r.height>4?r:null}
function put(e,k,v){v=Math.round(v)+'px';if(e.style.getPropertyValue(k)!==v)e.style.setProperty(k,v,'important')}
function hit(a,b){return a&&b&&a.left<b.right&&b.left<a.right&&a.top<b.bottom&&b.top<a.bottom}
function run(){t=0;var H=innerHeight,W=D.documentElement.clientWidth,n=q('#gsn'),c=q('.gcart-fab'),f=q('.csd-fab')||q('.fab'),m=q('#gip-qm'),k=box(q('#gbr')),u=box(q('#upg-bar')),x=q('.ucxbar'),R=q('#cx-rail,.cx-rail'),g=box(n),b=box(c),l=box(m),p=box(f);
if(g&&b){put(c,'top',g.top-b.height-10);put(c,'bottom',H-(g.top-10));b=box(c)}
if(p&&l){if(l.height>H/2){put(f,'right',W-l.left+12)}else{put(f,'bottom',H-l.top+10)}}
else if(p&&k&&hit(p,k))put(f,'right',W-k.left+12);var tp=q('#upg-top'),lg=box(q('#gip-lang'));if(tp&&lg&&hit(box(tp),lg))put(tp,'bottom',H-lg.top+10);if(tp&&box(tp)&&k&&hit(box(tp),k))put(tp,'right',W-k.left+12);if(x&&u&&box(x)&&hit(box(x),u))put(x,'bottom',H-u.top+10);['#cax-btn','.csd-fab','#gsn','#gbr','#gip-qm'].forEach(function(s){var e=q(s),v;if(!e)return;e.style.removeProperty('opacity');e.style.removeProperty('pointer-events');v=x&&W<760&&hit(box(x),box(e));if(v){e.style.setProperty('opacity','0','important');e.style.setProperty('pointer-events','none','important')}});if(R){R.style.removeProperty('display');if(W<1700)R.style.setProperty('display','none','important');else{var a=box(R);if(a&&b&&hit(a,b))R.style.setProperty('display','none','important')}}}
var w=0;function go(){if(!t)t=requestAnimationFrame(run);clearTimeout(w);w=setTimeout(run,320)}
['scroll','resize','load'].forEach(function(e){addEventListener(e,go,{passive:true})});
[600,1600,3500,7000].forEach(function(x){setTimeout(go,x)});go();
new MutationObserver(go).observe(D.body,{childList:true});var o=new MutationObserver(go);setTimeout(function(){var n=q('#gsn');if(n)o.observe(n,{attributes:true,subtree:true,attributeFilter:['hidden','class']})},900)})();
