/* 적은 내용을 그림 한 장으로 저장. 이 기기에서만 그리고 밖으로 보내지 않는다 */
(function(){
window.gipPic=function(title,text,done){
  var W=1080,P=72,F='"Noto Sans KR","Malgun Gothic",sans-serif',c=document.createElement('canvas'),x=c.getContext('2d'),m=document.querySelector('meta[name=theme-color]'),col=(m&&m.content)||'#1c0f08';
  function wrap(t,font,w){x.font=font;var out=[];String(t).split('\n').forEach(function(l){l=l.replace(/\t/g,'   ').replace(/\s+$/,'');if(!l){out.push('');return}var cur='';l.split(/( +)/).forEach(function(k){if(x.measureText(cur+k).width<=w){cur+=k;return}if(cur.trim()){out.push(cur.replace(/\s+$/,''));cur=''}k=k.trim();while(k&&x.measureText(k).width>w){var n=k.length;while(n>1&&x.measureText(k.slice(0,n)).width>w)n--;out.push(k.slice(0,n));k=k.slice(n)}cur=k});if(cur.trim())out.push(cur)});return out}
  text=String(text||'').trim();if(text.split('\n')[0].trim()==title)text=text.split('\n').slice(1).join('\n').trim();
  var hf='900 60px '+F,bf='400 36px '+F,h=wrap(title,hf,W-P*2),b=wrap(text,bf,W-P*2),cut=b.length>90;if(cut)b=b.slice(0,89).concat('(뒤 내용은 화면에서 보세요)');
  var top=P+h.length*78+44,H=Math.max(1080,top+48+b.length*56+150);c.width=W;c.height=H;
  x.fillStyle='#fff';x.fillRect(0,0,W,H);x.fillStyle=col;x.fillRect(0,0,W,18);x.fillStyle='#1b1b1b';x.textBaseline='top';x.font=hf;h.forEach(function(l,i){x.fillText(l,P,P+i*78)});
  x.fillRect(P,top,W-P*2,3);x.font=bf;b.forEach(function(l,i){x.fillText(l,P,top+48+i*56)});
  x.fillStyle='#555';x.font='400 28px '+F;var d=new Date();x.fillText('www.gipax.kr'+location.pathname,P,H-100);x.fillText(d.getFullYear()+'년 '+(d.getMonth()+1)+'월 '+d.getDate()+'일에 적음. 참고용입니다.',P,H-62);
  c.toBlob(function(bl){if(!bl){done&&done(false);return}var a=document.createElement('a');a.href=URL.createObjectURL(bl);a.download=title.replace(/[^가-힣A-Za-z0-9]+/g,'_')+'.png';a.click();setTimeout(function(){URL.revokeObjectURL(a.href)},4000);done&&done(true,c)},'image/png')};
var doc=document.getElementById('doc'),pr=document.getElementById('pr');
if(doc&&pr&&window.T&&!document.getElementById('pic')){var b=document.createElement('button');b.type='button';b.id='pic';b.className='ln';b.textContent='그림 한 장으로 저장';pr.after(b);b.onclick=function(){window.gipPic(T.n,doc.textContent,function(ok){var s=document.getElementById('msg');if(s)s.textContent=ok?'그림을 저장했습니다.':'그림을 만들지 못했습니다. 인쇄를 눌러 주세요.'})}}
})();
