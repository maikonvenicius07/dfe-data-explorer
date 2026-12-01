/* Diagnostic of the shared MOC projection. Not an XSD validator. */
const fs=require('node:fs'),path=require('node:path'),assert=require('node:assert/strict');
const {projectNfe,DiagramState}=require('../public/diagram-state.js');
const {HierarchicalSelection}=require('../public/selection.js');
const file=process.argv[2]||path.join(__dirname,'../public/data/catalogo_atual.json');
const cat=JSON.parse(fs.readFileSync(file,'utf8'));const projection=projectNfe(cat.nodes.map(n=>({...n,group:n.mocGroup||'MOC'})),cat.metadata),nodes=projection.active;
const d=new DiagramState(nodes),s=new HierarchicalSelection(nodes);assert.equal(new Set(nodes.map(n=>n.key)).size,nodes.length,'Chaves duplicadas');
for(const n of nodes){assert.equal(d.parent.get(n.key),s.parent.get(n.key));let k=n.key;const seen=new Set();while(k){assert(!seen.has(k),'Ciclo: '+k);seen.add(k);k=d.parent.get(k);}if(n.sequenceMarker||n.controlMarker||n.hierarchyIssue)assert.equal(n.xpath,null);}
for(const n of nodes){assert(!n.parentKey||d.map.has(n.parentKey),'Pai arquivado: '+n.key);if(n.pendingBranch)assert.equal(n.xpath,null);}
const report={archived:projection.archived.map(n=>({id:n.id,tag:n.tag,reason:n.historicalReason})),variants:nodes.filter(n=>n.variantCode).length,reference:cat.metadata.technicalNote,sourceRows:cat.nodes.length,projectedRows:nodes.length,recovered:nodes.filter(n=>n.recoveredFromMoc).length,unresolved:nodes.filter(n=>!n.parentKey&&!n.controlMarker&&!(n.id==='ROOT'&&n.tag==='NFe')).map(n=>({id:n.id,tag:n.tag,declaredParent:n.parent,issue:n.hierarchyIssue})),warnings:nodes.filter(n=>n.hierarchyIssue).map(n=>({id:n.id,tag:n.tag,declaredParent:n.parent,resolvedParent:n.parentKey,issue:n.hierarchyIssue})),xsdValidated:false};
console.log(JSON.stringify(report,null,2));
