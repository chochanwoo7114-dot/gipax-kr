(function(){var $=function(i){return document.getElementById(i)},K="gipax-4weeks",N=[["견적서", "견적서 한 장", "보낸 견적서"], ["급여", "급여명세서 한 장", "맞춰 본 급여명세서"], ["안전", "위험성평가 한 장", "직원과 함께 만든 위험성평가표"], ["받을 돈", "받을 돈 나이표 한 장", "받을 돈 표와 보낸 글"]],S={};
try{S=JSON.parse(localStorage.getItem(K)||"{}")||{}}catch(e){}
function p2(n){return(n<10?"0":"")+n}function iso(d){return d.getFullYear()+"-"+p2(d.getMonth()+1)+"-"+p2(d.getDate())}
function save(){try{localStorage.setItem(K,JSON.stringify(S))}catch(e){}}
function mon(){var d=new Date;d.setDate(d.getDate()+((8-d.getDay())%7||7));return iso(d)}
function day(i){var a=(S.sd||mon()).split("-").map(Number);return new Date(a[0],a[1]-1,a[2]+i*7)}
function kd(d){return(d.getMonth()+1)+"월 "+d.getDate()+"일 "+"일월화수목금토"[d.getDay()]+"요일"}
function num(v){v=parseFloat(String(v==null?"":v).replace(/[^0-9.]/g,""));return isFinite(v)?v:0}
function hm(m){m=Math.round(m);var h=Math.floor(m/60);return(h?h+"시간":"")+(m%60||!h?(h?" ":"")+m%60+"분":"")}
var ID=["sd","tm"];N.forEach(function(_,i){["c"+i+"0","c"+i+"1","c"+i+"2","p"+i,"q"+i,"r"+i,"x"+i].forEach(function(k){ID.push(k)})});
function fill(){ID.forEach(function(k){var e=$(k);if(e.type==="checkbox")e.checked=!!S[k];else if(S[k]!=null)e.value=S[k];else e.value=k==="sd"?mon():k==="tm"?"09:00":""})}
function draw(){var done=0,sv=0,meas=0,more=0,L=["[4주 실습 정리]"];
$("st").innerHTML=N.map(function(n,i){var z=S["z"+i];if(z)done++;return z?'<a class="on" href="#w'+(i+1)+'" aria-label="'+(i+1)+'주 '+n[1]+' 끝냄"><span class="stamp">'+n[0]+"<br>끝냄<small>"+z.slice(5).replace("-",".")+"</small></span></a>":'<a href="#w'+(i+1)+'"><b>'+(i+1)+"주 "+n[0]+"</b>"+kd(day(i))+"</a>"}).join("");$("cnt").textContent=done+" / 4";
N.forEach(function(n,i){$("d"+i).textContent=kd(day(i));var a=num(S["p"+i]),b=num(S["q"+i]),c=num(S["r"+i]),t=n[1]+": "+(S["z"+i]?"끝냄("+S["z"+i]+")":"아직");if(a&&b){t+=", 전 "+a+"분, 이번 "+b+"분";if(c){t+=", 한 달 "+c+"번";meas++;sv+=(a-b)*c;if(b>a)more++}}if(S["x"+i])t+=", 막힌 곳: "+S["x"+i];L.push((i+1)+"주 "+t);
var B=document.querySelector('[data-s="'+i+'"]');B.textContent=S["z"+i]?"도장 지우기":"이 주 도장 찍기";B.className="b "+(S["z"+i]?"o":"r")});
var h='<p class="dh">'+(meas?(sv>0?"한 달에 "+hm(sv)+" 아낍니다":sv<0?"아직 "+hm(-sv)+" 더 걸립니다":"걸리는 시간이 같습니다"):done===4?"네 가지를 다 끝냈습니다":"아직 잰 시간이 없습니다")+"</p>";
if(!meas)h+="<p>각 주에 전에 걸린 시간, 이번에 걸린 시간, 한 달에 몇 번 하는지를 적으면 여기에 나옵니다.</p>";
else{h+="<p>시간을 잰 서류 "+meas+"가지를 더한 값입니다.</p>";if(sv>0)h+="<p>한 해로 치면 "+hm(sv*12)+"입니다. 직접 잰 시간이라 우리 회사에 맞는 숫자입니다.</p>";if(more)h+="<p>처음 쓰는 도구는 더 걸리는 것이 보통입니다. 두 번째 할 때 다시 재 보세요.</p>"}
if(meas)L.push(sv>=0?"한 달에 아낀 시간: "+hm(sv):"한 달에 더 걸린 시간: "+hm(-sv));$("r").innerHTML=h;$("o").value=L.join("\n");
$("iv").value="4주 동안 회사 서류를 한 주에 하나씩 같이 끝내 보실래요?\n\n1주 견적서, 2주 급여명세서, 3주 위험성평가, 4주 받을 돈 정리입니다.\n"+kd(day(0))+" "+(S.tm||"09:00")+"에 시작합니다. 강의는 없고 각자 자기 회사 것으로 합니다.\n무료이고 가입도 없습니다.\n\nhttps://www.gipax.kr/ceoclass/practice/"}
document.querySelector("main").addEventListener("input",function(e){var k=e.target.id;if(ID.indexOf(k)<0)return;S[k]=e.target.type==="checkbox"?(e.target.checked?1:0):e.target.value;if(k==="sd"&&!e.target.value)delete S.sd;save();draw()});
document.querySelector("main").addEventListener("click",function(e){var b=e.target.closest("button");if(!b)return;if(b.dataset.s){var i=b.dataset.s;if(S["z"+i]){delete S["z"+i];$("m"+i).textContent="도장을 지웠습니다."}else if(!S["c"+i+"0"]||!S["c"+i+"1"]||!S["c"+i+"2"]){$("m"+i).textContent="세 가지를 모두 한 뒤에 찍을 수 있습니다.";return}else{S["z"+i]=iso(new Date);$("m"+i).textContent="도장을 찍었습니다. 걸린 시간도 적어 두세요."}save();draw()}
if(b.dataset.cp){var o=$(b.dataset.cp),n=b.dataset.cp==="o"?$("mo"):b;(navigator.clipboard?navigator.clipboard.writeText(o.value):Promise.reject()).then(function(){if(n===b)b.textContent="복사했습니다";else n.textContent="복사했습니다."}).catch(function(){o.focus();o.select();if(n!==b)n.textContent="글을 골라 두었습니다. 복사해서 쓰세요."})}});
var sure=0;$("clr").addEventListener("click",function(){if(!sure){sure=1;this.textContent="정말 지울까요? 한 번 더 누르세요";var t=this;setTimeout(function(){sure=0;t.textContent="모두 지우기"},5000);return}sure=0;S={};try{localStorage.removeItem(K)}catch(e){}fill();draw();this.textContent="모두 지우기";$("mo").textContent="모두 지웠습니다."});
$("ics").addEventListener("click",function(){var t=(S.tm||"09:00").split(":"),st=new Date().toISOString().replace(/[-:]|\.\d+/g,"");var f=function(d,h,m){var x=new Date(d);x.setHours(h,m,0,0);return iso(x).replace(/-/g,"")+"T"+p2(x.getHours())+p2(x.getMinutes())+"00"};
var a=["BEGIN:VCALENDAR","VERSION:2.0","PRODID:-//GIPAX//4weeks//KO","CALSCALE:GREGORIAN"];N.forEach(function(n,i){a.push("BEGIN:VEVENT","UID:gipax-4weeks-"+i+"-"+iso(day(0))+"@gipax.kr","DTSTAMP:"+st,"DTSTART;TZID=Asia/Seoul:"+f(day(i),+t[0],+t[1]),"DURATION:PT40M","SUMMARY:"+(i+1)+"주 "+n[1]+" 끝내기","URL:https://www.gipax.kr/ceoclass/practice/#w"+(i+1),"END:VEVENT")});a.push("END:VCALENDAR");
var l=document.createElement("a");l.href=URL.createObjectURL(new Blob([a.join("\r\n")],{type:"text/calendar"}));l.download="4주_실습.ics";l.click();$("mi").textContent=kd(day(0))+"부터 "+kd(day(3))+"까지 네 번을 담은 파일입니다. 받은 파일을 열면 달력에 들어갑니다."});
fill();draw()})();