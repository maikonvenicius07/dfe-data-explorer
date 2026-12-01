const assert=require('node:assert/strict');
const {projectNfe,DiagramState}=require('../public/diagram-state.js');
const {HierarchicalSelection}=require('../public/selection.js');
const c=require('../data/snapshots/2026-11-30T18-15-48+00-00-fb20f0096137.json'),raw=JSON.stringify(c);
const p=projectNfe(c.nodes,c.metadata),d=new DiagramState(p.active),sel=new HierarchicalSelection(p.active);
assert.equal(JSON.stringify(c),raw);assert.equal(p.active.length+p.archived.length,p.all.length);
assert.deepEqual(p.archived.map(n=>n.id),['B05','B31','B32','B33','B34','K02','K03','K04','K05','O02']);
assert.equal(p.active.filter(n=>n.tag==='gCompraGov').length,1);assert.equal(p.active.find(n=>n.tag==='gCompraGov').id,'BB01');
assert.equal(p.active.filter(n=>n.rootStatus==='raiz').length,1);assert.equal(p.active.filter(n=>n.pendingBranch).length,3);
assert.equal(p.active.filter(n=>n.variantCode==='anterior').length,24);assert.equal(p.active.filter(n=>n.variantCode==='reformulado').length,64);
for(const n of p.active){assert(!n.parentKey||d.map.has(n.parentKey));assert.equal(d.parent.get(n.key),sel.parent.get(n.key));if(n.pendingBranch)assert.equal(n.xpath,null);}
for(const n of p.archived)assert.equal(n.xpath,null);
sel.all(true);assert.equal(sel.count(),p.active.length);assert(p.archived.every(n=>!sel.selected.has(n.key)));
sel.all(false);sel.changeKeys(['N01'],true);assert.deepEqual([...sel.selected],['N01']);
console.log('PASS: histórico preservado, variantes, ramos pendentes, seleção estrita.');
