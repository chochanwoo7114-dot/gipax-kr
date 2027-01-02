var fs=require('fs'),C=require('./core.js');
module.exports=function(){var O=[];'abcdefghij'.split('').forEach(function(g){fs.readFileSync(__dirname+'/d/'+g+'.txt','utf8').split('\n').filter(Boolean).forEach(function(l,i){var x=l.split('|');if(x.length!==4)throw Error(g+(i+1)+' 칸 '+x.length+' '+l.slice(0,40));O.push({id:g+(i+1),g:g,n:x[0],w:x[1],k:x[2],p:x[3]})})});return O};
