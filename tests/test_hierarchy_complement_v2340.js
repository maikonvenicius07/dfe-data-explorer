const assert=require('node:assert/strict');
const {projectNfe,DiagramState}=require('../public/diagram-state.js');
const {HierarchicalSelection}=require('../public/selection.js');
const raw=require('../data/snapshots/2026-11-30T18-15-48+00-00-fb20f0096137.json'),original=JSON.stringify(raw);
const p=projectNfe(raw.nodes,raw.metadata), map=new Map(p.active.map(n=>[n.key,n])), d=new DiagramState(p.active), s=new HierarchicalSelection(p.active);
assert.equal(JSON.stringify(raw),original);assert.equal(p.active.length,1192);assert.equal(p.archived.length,10);
const parents={VA01:'H01',VA02:'VA01',VA03:'VA02',VA04:'VA02',VA05:'VA01',VA06:'VA05',VA07:'VA05'};
for(const [k,parent] of Object.entries(parents)){const n=map.get(k);assert.equal(d.parent.get(k),parent);assert.equal(s.parent.get(k),parent);assert.equal(n.xpath,null);assert(n.complementBranch);assert(n.complementSource.includes('nfe.fazenda.gov.br'));assert(n.documentaryPath.startsWith('/NFe/infNFe/det/obsItem'));}
assert.equal(map.get('VA06').documentaryPath,'/NFe/infNFe/det/obsItem/obsFisco/@xCampo');
assert.equal(map.get('VA07').documentaryPath,'/NFe/infNFe/det/obsItem/obsFisco/xTexto');
assert.equal(map.get('UB109').documentaryPath,null);assert.equal(map.get('UB109').pendingBranch,true);
assert.equal(map.get('ZZ01').xpath,null);assert.equal(map.get('N26b|N25.1|2').xpath,null);
assert.equal(p.active.filter(n=>n.documentaryComplement).length,4);assert.equal(p.active.filter(n=>n.hierarchyIssue).length,5);
for(const n of p.active){assert.equal(d.parent.get(n.key),s.parent.get(n.key));if(n.xpath)assert.equal(n.xpath,n.documentaryPath);}
s.changeKeys(['VA06'],true);assert.deepEqual([...s.selected],['VA06']);d.reveal('VA06');assert.deepEqual([...s.selected],['VA06']);
s.all(false);s.changeNode('VA01',true);assert.deepEqual([...s.selected].sort(),Object.keys(parents).sort());
// Do not synthesize anything in another MOC version, partial correction, or incompatible source fingerprint.
for(const [rows,meta] of [[raw.nodes,{...raw.metadata,technicalNote:'NT futura'}],[raw.nodes.map(n=>n.id==='VA05'?{...n,parent:'X'}:n),raw.metadata],[raw.nodes.concat([{...map.get('VA01'),documentaryComplement:false,pathUnverified:false,hierarchyIssue:null}]),raw.metadata]]){
 const q=projectNfe(rows,meta);assert.equal(q.active.filter(n=>n.documentaryComplement).length,0);
}
console.log('PASS VA01–VA07, provenance, no XPath certification, shared graph, explicit selection and version guards.');
