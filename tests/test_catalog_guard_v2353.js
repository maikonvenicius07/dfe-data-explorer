const assert=require('node:assert/strict'),fs=require('node:fs'),path=require('node:path'),D=require('../public/documents.js');
const root=path.join(__dirname,'../public/data');
(async()=>{
 for(const d of D.documents){const file=path.join(root,d.id==='nfe'?'':d.id,'catalogo_atual.json');const cat=JSON.parse(fs.readFileSync(file));assert.equal(D.validateCatalog(d.id,cat),cat);}
 const valid={nodes:[{id:'ROOT',tag:'NFe'}]};assert.equal(D.validateCatalog('nfe',valid),valid);
 for(const bad of [{nodes:[null]},{nodes:[{tag:'NFe',description:{x:1}}]},{nodes:[{tag:'NFe'}],groups:{}},{nodes:Array(20001).fill({tag:'NFe'})}])assert.throws(()=>D.validateCatalog('nfe',bad));
 let read=false;await assert.rejects(D.readCatalogFile({size:16*1024*1024+1,text:async()=>{read=true;return '{}'}}));assert.equal(read,false);
 assert.deepEqual(await D.readCatalogFile({size:3,text:async()=>'{"a":1}'}),{a:1});
 console.log('PASS: 14 catálogos reais e limites de importação JSON');
})().catch(e=>{console.error(e);process.exitCode=1});
