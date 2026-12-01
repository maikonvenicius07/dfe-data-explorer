/* Validate the current catalog without expecting a fixed number of fiscal rows. */
const assert=require('node:assert/strict'),fs=require('node:fs'),path=require('node:path'),crypto=require('node:crypto');
const d=require('../public/diagram-state.js'),{HierarchicalSelection}=require('../public/selection.js');
const root=path.resolve(__dirname,'..');
const historical='2026-11-30T18-15-48+00-00-fb20f0096137.json';
const fixture=fs.readFileSync(path.join(root,'data/snapshots',historical));
assert.equal(crypto.createHash('sha256').update(fixture).digest('hex'),'6925389325b8ed76b133d00ebfb0626b027c83f5782d3e384d1acaeee0ea8110','historical fixture changed');
function verify(c){
 const before=JSON.stringify(c),p=d.projectNfe(c.nodes,c.metadata),active=p.active,archived=p.archived;
 const keys=new Set(active.map(n=>n.key)),old=new Set(archived.map(n=>n.key)),sel=new HierarchicalSelection(active),tree=new d.DiagramState(active);
 assert.equal(keys.size,active.length);assert.equal(old.size,archived.length);assert.equal(p.all.length,active.length+archived.length);
 assert(active.every(n=>!old.has(n.key)));assert(archived.every(n=>!n.xpath));assert.equal(active.filter(n=>n.rootStatus==='raiz').length,1);
 for(const n of active){assert(!n.parentKey||keys.has(n.parentKey));assert.equal(tree.parent.get(n.key),sel.parent.get(n.key));if(n.sequenceMarker||n.controlMarker||n.pendingBranch||n.hierarchyIssue)assert.equal(n.xpath,null);}
 assert.equal(p.physical.length,active.length);assert.equal(p.cardinalities.length,active.length);
 assert.equal(new Set(p.physical.map(n=>n.key)).size,keys.size);assert.equal(new Set(p.cardinalities.map(n=>n.key)).size,keys.size);
 const audit=d.finalNfeAudit(active,archived,c.metadata,{snapshots:[]},HierarchicalSelection);
 assert.equal(audit.internalStatus,'ok',JSON.stringify(audit.checks));assert.equal(audit.rows.length,active.length+archived.length);assert.equal(audit.counts.eligible,p.physical.filter(r=>!['sequencia','controle'].includes(r.category)).length);
 assert.equal(audit.fiscalStatus,'nao-certificado');assert(audit.rows.every(r=>!r.xsdCertified));
 const tax=d.taxAudit(active,c.metadata);assert.equal(tax.rows.length,new Set(tax.rows.map(r=>r.key)).size);assert(tax.rows.every(r=>keys.has(r.key)));assert.equal(Object.values(tax.familyCounts).reduce((a,b)=>a+b,0),tax.rows.length);
 assert.equal(sel.count(),0);sel.all(true);assert.equal(sel.count(),active.length);assert([...sel.selected].every(k=>!old.has(k)));sel.all(false);
 const child=active.find(n=>n.parentKey&&!n.sequenceMarker);assert(child);sel.changeKeys([child.key],true);tree.reveal(child.key);assert.deepEqual([...sel.selected],[child.key]);
 assert.equal(JSON.stringify(c),before);return {raw:c.nodes.length,active:active.length,archived:archived.length,eligible:audit.counts.eligible,tax:tax.rows.length};
}
const current=require('../public/data/catalogo_atual.json');
console.log('PASS histórico:',verify(JSON.parse(fixture)));console.log('PASS corrente:',verify(current));
