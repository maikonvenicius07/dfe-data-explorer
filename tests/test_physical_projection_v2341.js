const assert=require('node:assert/strict');
const {projectNfe,DiagramState,physicalProjection}=require('../public/diagram-state.js');
const {HierarchicalSelection}=require('../public/selection.js');
const raw=require('../data/snapshots/2026-11-30T18-15-48+00-00-fb20f0096137.json'); const snapshot=JSON.stringify(raw);
const p=projectNfe(raw.nodes,raw.metadata), map=new Map(p.physical.map(r=>[r.key,r])), nodes=new Map(p.active.map(n=>[n.key,n]));
assert.equal(JSON.stringify(raw),snapshot);assert.equal(p.active.length,1192);assert.equal(map.size,1192);assert.equal(p.archived.length,10);
assert.equal(p.physical.filter(r=>r.category==='sequencia').length,64);assert.equal(p.physical.filter(r=>r.category==='controle').length,1);
assert.equal(p.physical.filter(r=>r.category==='atributo').length,10);
for(const r of p.physical){assert.equal(r.xsdValidated,false);assert.equal(r.documentaryParentKey,nodes.get(r.key).parentKey||null);if(['sequencia','controle'].includes(r.category)){assert.equal(r.physicalPath,null);assert.equal(r.physicalParentKey,null);assert.equal(r.physicalStatus,'somente-documental');}if(r.physicalParentKey){assert(nodes.has(r.physicalParentKey));assert(!['sequencia','controle','atributo','elemento'].includes(map.get(r.physicalParentKey).category));}if(r.physicalPath)assert(!r.physicalPath.includes('-x-'));}
for(const [key,parent,depth] of [['N17b|N17.1|1','ICMS00',7],['moc-recovered:192.x:N17b','ICMS20',7],['N17b|N17.0|4','ICMS90',8]]){const r=map.get(key);assert.equal(r.physicalParentTag,parent);assert.equal(r.physicalDepth,6);assert.equal(r.documentaryDepth,depth);assert(r.physicalPath.endsWith('/'+parent+'/pFCP'));}
assert.equal(map.get('A02').ownerDepth,1);assert.equal(map.get('A02').physicalDepth,null);assert.equal(map.get('A02').physicalPath,'/NFe/infNFe/@versao');
assert.equal(map.get('VA06').physicalStatus,'candidato-pendente');assert.equal(nodes.get('VA06').xpath,null);assert.equal(map.get('VA06').physicalParentTag,'obsFisco');
assert.equal(map.get('ZZ01').physicalStatus,'candidato-pendente');assert.equal(nodes.get('ZZ01').xpath,null);
assert.equal(map.get('UB109').physicalStatus,'sem-caminho-resolvido');assert.equal(map.get('UB109').physicalPath,null);
assert.equal(p.physical.filter(r=>r.physicalStatus==='sem-caminho-resolvido').length,3);
assert(p.active.filter(n=>n.variantCode&&!n.sequenceMarker).every(n=>map.get(n.key).physicalStatus==='candidato-pendente'));
const d=new DiagramState(p.active),s=new HierarchicalSelection(p.active);const key='moc-recovered:192.x:N17b';s.changeKeys([key],true);d.reveal(key);assert.deepEqual([...s.selected],[key]);assert.notEqual(d.parent.get(key),map.get(key).physicalParentKey);assert.equal(s.parent.get(key),d.parent.get(key));
const malformed=physicalProjection([{key:'ROOT',id:'ROOT',tag:'NFe',kind:'G'},{key:'a',id:'a',tag:'a',kind:'E',parentKey:'ROOT'},{key:'b',id:'b',tag:'b',kind:'E',parentKey:'a'},{key:'c',id:'c',tag:'c',kind:'G',parentKey:'c'}]);assert.equal(malformed[2].physicalPath,null);assert.equal(malformed[3].physicalPath,null);
console.log('PASS independent MOC/XML projection, nested sequences, attributes, variant and pending guards, strict selection, malformed graph');
