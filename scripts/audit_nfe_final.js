/* Consolidated documentary report. Exit 1 on internal structural failures only.
 * The independent XSD audit must still be reviewed; this is not a publication approval.
 * Usage: node scripts/audit_nfe_final.js > auditoria_final.json
 */
const fs=require('node:fs'),path=require('node:path'),crypto=require('node:crypto');
const {projectNfe,finalNfeAudit}=require('../public/diagram-state.js');
const {HierarchicalSelection}=require('../public/selection.js');
const root=path.resolve(__dirname,'..'),raw=fs.readFileSync(path.join(root,'public/data/catalogo_atual.json')),cat=JSON.parse(raw);
const hash=crypto.createHash('sha256').update(raw).digest('hex');
const html=fs.readFileSync(path.join(root,'public/index.html'),'utf8');
const history=JSON.parse(html.match(/<script id="nfeVersionHistory" type="application\/json">([\s\S]*?)<\/script>/)?.[1]||'{}');
const p=projectNfe(cat.nodes.map(n=>({...n,group:n.mocGroup||'MOC'})),cat.metadata);
const a=finalNfeAudit(p.active,p.archived,cat.metadata,history,HierarchicalSelection);
a.catalogSha256=hash;a.sourceRows=cat.nodes.length;
try{const x=JSON.parse(fs.readFileSync(path.join(root,'public/data/auditoria_xsd_nfe.json'),'utf8'));const matches=x.schemaVersion===1&&x.engine==='2.3.45.2'&&x.catalogSha256===hash&&x.catalogSourceHash===a.sourceHash&&x.catalogReference===a.reference&&x.projectedRows===a.counts.active;
 a.independentXsd={status:matches?x.status:'relatorio-incompativel',matchesCatalog:matches,coverage:matches?x.coverage:null,targetRelease:matches?x.targetRelease:null,certified:false};
}catch(e){a.independentXsd={status:'relatorio-indisponivel',matchesCatalog:false,coverage:null,certified:false};}
console.log(JSON.stringify(a,null,2));if(a.internalStatus!=='ok')process.exitCode=1;
