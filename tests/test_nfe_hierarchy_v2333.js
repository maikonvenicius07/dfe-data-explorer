const assert=require('node:assert/strict');
const fs=require('node:fs');const path=require('node:path');
const {prepareNfe,resolveNfe,DiagramState}=require('../public/diagram-state.js');
const {HierarchicalSelection}=require('../public/selection.js');
const raw=JSON.parse(fs.readFileSync(path.join(__dirname,'../data/snapshots/2026-11-25T20-30-08+00-00-80b0f86e15.json')));
const rows=resolveNfe(prepareNfe(raw.nodes.map(n=>({...n,group:'N'})),raw.metadata));
const d=new DiagramState(rows), s=new HierarchicalSelection(rows),map=new Map(rows.map(n=>[n.key,n]));
assert.equal(rows.length,1191);assert.equal(rows.filter(n=>n.recoveredFromMoc).length,22);
assert.equal(new Set(rows.map(n=>n.key)).size,rows.length);
for(const n of rows){assert.equal(d.parent.get(n.key),s.parent.get(n.key));assert(!s.ancestors(n.key).includes(n.key));assert.equal(new Set(s.ancestors(n.key)).size,s.ancestors(n.key).length);if(n.sequenceMarker||n.controlMarker)assert.equal(n.xpath,null);}
const byOrder=o=>rows.find(n=>n.order===o);const expect=(o,p)=>assert(byOrder(o).xpath?.includes(p),`${o}: ${byOrder(o).xpath}`);
expect('171.02','/ICMS00/pFCP');expect('192.x','/ICMS20/pFCP');expect('201.w','/ICMS30/vBCFCPST');expect('217.w','/ICMS60/vBCFCPSTRet');expect('245.35w','/ICMSSN201/vBCFCPST');expect('245.46w','/ICMSSN202/vBCFCPST');expect('245.51w','/ICMSSN500/vBCFCPSTRet');expect('245.65w','/ICMSSN900/vBCFCPST');expect('245.52.0','/ICMSSN900/pCredSN');expect('104.03','/prod/CEST');expect('110.02','/prod/vUnComLiq');expect('290','/PISST/qBCProd');expect('390','/cobr/fat');expect('395','/cobr/dup');
const mon=rows.find(n=>n.tag==='gIBSMonoAdValorem');assert.equal(map.get(mon.parentKey).id,'UB85');assert.equal(mon.xpath,null);assert(mon.hierarchyIssue);
assert.equal(rows.filter(n=>n.tag==='gIBSCBSMono').length,2);assert.equal(rows.filter(n=>n.tag==='cobr').length,1);
assert.deepEqual(rows.filter(n=>!n.parentKey&&!n.controlMarker&&n.id!=='ROOT').map(n=>n.id),['UB109','VA05']);assert.equal(rows.filter(n=>n.hierarchyIssue).length,5);
const icms20=rows.find(n=>n.tag==='ICMS20');s.changeNode(icms20.key,true);assert(s.selected.has(byOrder('192.x').key));assert(!s.selected.has(byOrder('171.02').key));
console.log('PASS: 1191 registros projetados, 22 recuperados, 2 ramos pendentes, 5 avisos, seleção e diagrama idênticos.');
