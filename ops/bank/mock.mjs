// 화면 시험용 가짜 서버(web.py 가 연다) (구글 대신 가짜 표와 메일함을 쓴다. 메일도 돈도 움직이지 않는다)
import fs from 'node:fs';import vm from 'node:vm';import crypto from 'node:crypto';
const mails=[],props={},T={};let quota=100;
class Sheet{constructor(n){this.n=n;this.r=[]}getLastRow(){return this.r.length}appendRow(a){this.r.push(a.slice())}setFrozenRows(){}deleteRow(i){this.r.splice(i-1,1)}getRange(r,c,n=1,m=1){const t=this;return{getValues:()=>Array.from({length:n},(_,i)=>Array.from({length:m},(_,k)=>{const v=t.r[r-1+i][c-1+k];return v===undefined?'':typeof v==='string'&&v[0]==="'"?v.slice(1):v})),setValue:v=>{t.r[r-1][c-1]=v}}}}
T['접수']=new Sheet('접수');const book={getSheets:()=>Object.values(T),getSheetByName:n=>T[n]||null,insertSheet:n=>T[n]=new Sheet(n)};const cache={};
const ctx=vm.createContext({console,Date,JSON,Math,
 SpreadsheetApp:{getActive:()=>book,flush(){}},PropertiesService:{getScriptProperties:()=>({getProperty:k=>props[k]??null,setProperty:(k,v)=>{props[k]=v}})},
 Utilities:{Charset:{UTF_8:'utf8'},getUuid:()=>crypto.randomUUID(),computeHmacSha256Signature:(t,k)=>[...crypto.createHmac('sha256',Buffer.from(k)).update(t).digest()],base64Encode:b=>Buffer.from(b).toString('base64'),base64EncodeWebSafe:b=>Buffer.from(b).toString('base64').replace(/\+/g,'-').replace(/\//g,'_'),base64Decode:s=>[...Buffer.from(s,'base64')],newBlob:()=>({}),
  formatDate:(d,z,f)=>{const k=new Date(+d+324e5),p=n=>String(n).padStart(2,'0'),o={yyyy:k.getUTCFullYear(),yy:p(k.getUTCFullYear()%100),MM:p(k.getUTCMonth()+1),M:k.getUTCMonth()+1,dd:p(k.getUTCDate()),d:k.getUTCDate(),HH:p(k.getUTCHours()),mm:p(k.getUTCMinutes()),ss:p(k.getUTCSeconds())};return f.replace(/yyyy|yy|MM|M|dd|d|HH|mm|ss/g,x=>o[x])}},
 CacheService:{getScriptCache:()=>({get:k=>cache[k]??null,put:(k,v)=>{cache[k]=v}})},LockService:{getScriptLock:()=>({waitLock(){},releaseLock(){}})},MailApp:{getRemainingDailyQuota:()=>quota,sendEmail:(to,t,x,o)=>mails.push({to,t,x,h:o.htmlBody||''})},
 ContentService:{MimeType:{JSON:1},createTextOutput:t=>({t,setMimeType(){return this}})},HtmlService:{createHtmlOutput:h=>({h,setTitle(){return this},addMetaTag(){return this}})}});
vm.runInContext(fs.readFileSync(new URL('./server.txt',import.meta.url),'utf8'),ctx);
import http from 'node:http';props.DL_MASTER='mock-master';
http.createServer(async(q,a)=>{let b=[];for await(const c of q)b.push(c);b=Buffer.concat(b).toString();for(const k in cache)delete cache[k];if(q.url.startsWith('/owner?')){const n=q.url.split('?')[1];return a.end(n+'.'+ctx.mac_('owner '+n,ctx.secret_()).slice(0,32))}a.end(ctx.doPost({postData:{contents:b},parameter:{}}).t)}).listen(8941,'127.0.0.1',()=>console.log('열림'));
