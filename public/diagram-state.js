/* DF-e V2.3.4 — estado do diagrama: expansão independente, sem alteração da seleção de impressão. */
(function(root,factory){if(typeof module==='object'&&module.exports)module.exports=factory();else root.DfeDiagramState=factory();})(typeof globalThis==='object'?globalThis:this,function(){'use strict';
// NF-e: resolve by occurrence in the current documented branch, never globally by repeated ID.
const isSequence=n=>/^(?:-?x-?)$/i.test(String(n.tag||'').replace(/\s/g,''))&&/sequ[eê]ncia/i.test(n.description||'');
const isStructural=n=>['G','CG','GS','SG','Raiz'].includes(n.kind);
const refId=v=>String(v||'').trim().replace(/\s+-$/,'');
const recoveredRows=[{"after":"192.0","row":{"id":"N17a","officialId":"N17a","order":"192.w","tag":"vBCFCP","description":"Valor da Base de Cálculo do FCP","kind":"E","parent":"N17.1","type":"N","occur":"1-1","length":"13v2","observation":"Informar o valor da Base de Cálculo do FCP","source":"https://moc.sped.fazenda.pr.gov.br/NFe_NFCe/Leiaute.html","key":"moc-recovered:192.w:N17a","recoveredFromMoc":true,"hierarchyEvidence":"Registro recuperado do MOC NT 2026.008 v.1.01: numeração não aceita pelo importador anterior."}},{"after":"192.w","row":{"id":"N17b","officialId":"N17b","order":"192.x","tag":"pFCP","description":"Percentual do ICMS relativo ao Fundo de Combate à Pobreza (FCP)","kind":"E","parent":"N17.1","type":"N","occur":"1-1","length":"3v2-4","observation":"Percentual relativo ao Fundo de Combate à Pobreza (FCP).","source":"https://moc.sped.fazenda.pr.gov.br/NFe_NFCe/Leiaute.html","key":"moc-recovered:192.x:N17b","recoveredFromMoc":true,"hierarchyEvidence":"Registro recuperado do MOC NT 2026.008 v.1.01: numeração não aceita pelo importador anterior."}},{"after":"192.x","row":{"id":"N17c","officialId":"N17c","order":"192.y","tag":"vFCP","description":"Valor do Fundo de Combate à Pobreza (FCP)","kind":"E","parent":"N17.1","type":"N","occur":"1-1","length":"13v2","observation":"Valor do ICMS relativo ao Fundo de Combate à Pobreza (FCP).","source":"https://moc.sped.fazenda.pr.gov.br/NFe_NFCe/Leiaute.html","key":"moc-recovered:192.y:N17c","recoveredFromMoc":true,"hierarchyEvidence":"Registro recuperado do MOC NT 2026.008 v.1.01: numeração não aceita pelo importador anterior."}},{"after":"201.0","row":{"id":"N23a","officialId":"N23a","order":"201.w","tag":"vBCFCPST","description":"Valor da Base de Cálculo do FCP","kind":"E","parent":"N23.1","type":"N","occur":"1-1","length":"13v2","observation":"Informar o valor da Base de Cálculo do FCP retido por Substituição Tributária","source":"https://moc.sped.fazenda.pr.gov.br/NFe_NFCe/Leiaute.html","key":"moc-recovered:201.w:N23a","recoveredFromMoc":true,"hierarchyEvidence":"Registro recuperado do MOC NT 2026.008 v.1.01: numeração não aceita pelo importador anterior."}},{"after":"201.w","row":{"id":"N23b","officialId":"N23b","order":"201.x","tag":"pFCPST","description":"Percentual do FCP retido por Substituição Tributária","kind":"E","parent":"N23.1","type":"N","occur":"1-1","length":"3v2-4","observation":"Percentual relativo ao Fundo de Combate à Pobreza (FCP) retido por substituição tributária.","source":"https://moc.sped.fazenda.pr.gov.br/NFe_NFCe/Leiaute.html","key":"moc-recovered:201.x:N23b","recoveredFromMoc":true,"hierarchyEvidence":"Registro recuperado do MOC NT 2026.008 v.1.01: numeração não aceita pelo importador anterior."}},{"after":"201.x","row":{"id":"N23d","officialId":"N23d","order":"201.y","tag":"vFCPST","description":"Valor do FCP retido por Substituição Tributária","kind":"E","parent":"N23.1","type":"N","occur":"1-1","length":"13v2","observation":"Valor do ICMS relativo ao Fundo de Combate à Pobreza (FCP) retido por substituição tributária.","source":"https://moc.sped.fazenda.pr.gov.br/NFe_NFCe/Leiaute.html","key":"moc-recovered:201.y:N23d","recoveredFromMoc":true,"hierarchyEvidence":"Registro recuperado do MOC NT 2026.008 v.1.01: numeração não aceita pelo importador anterior."}},{"after":"217.0","row":{"id":"N27a","officialId":"N27a","order":"217.w","tag":"vBCFCPSTRet","description":"Valor da Base de Cálculo do FCP retido anteriormente","kind":"E","parent":"N27.1","type":"N","occur":"1-1","length":"13v2","observation":"Informar o valor da Base de Cálculo do FCP retido anteriormente por ST","source":"https://moc.sped.fazenda.pr.gov.br/NFe_NFCe/Leiaute.html","key":"moc-recovered:217.w:N27a","recoveredFromMoc":true,"hierarchyEvidence":"Registro recuperado do MOC NT 2026.008 v.1.01: numeração não aceita pelo importador anterior."}},{"after":"217.w","row":{"id":"N27b","officialId":"N27b","order":"217.x","tag":"pFCPSTRet","description":"Percentual do FCP retido anteriormente por Substituição Tributária","kind":"E","parent":"N27.1","type":"N","occur":"1-1","length":"3v2-4","observation":"Percentual relativo ao Fundo de Combate à Pobreza (FCP).","source":"https://moc.sped.fazenda.pr.gov.br/NFe_NFCe/Leiaute.html","key":"moc-recovered:217.x:N27b","recoveredFromMoc":true,"hierarchyEvidence":"Registro recuperado do MOC NT 2026.008 v.1.01: numeração não aceita pelo importador anterior."}},{"after":"217.x","row":{"id":"N27d","officialId":"N27d","order":"217.y","tag":"vFCPSTRet","description":"Valor do FCP retido anteriormente por Substituição Tributária","kind":"E","parent":"N27.1","type":"N","occur":"1-1","length":"13v2","observation":"Valor do ICMS relativo ao Fundo de Combate à Pobreza (FCP) retido por substituição tributária.","source":"https://moc.sped.fazenda.pr.gov.br/NFe_NFCe/Leiaute.html","key":"moc-recovered:217.y:N27d","recoveredFromMoc":true,"hierarchyEvidence":"Registro recuperado do MOC NT 2026.008 v.1.01: numeração não aceita pelo importador anterior."}},{"after":"245.35|vICMSST","row":{"id":"N23.1","officialId":"N23.1","order":"245.35.0","tag":"-x-","description":"Sequência xml","kind":"G","parent":"N10e","type":"","occur":"0-1","length":"","observation":"Grupo opcional. (Incluído na NT 2016/002)","source":"https://moc.sped.fazenda.pr.gov.br/NFe_NFCe/Leiaute.html","key":"moc-recovered:245.35.0:N23.1","recoveredFromMoc":true,"hierarchyEvidence":"Registro recuperado do MOC NT 2026.008 v.1.01: numeração não aceita pelo importador anterior."}},{"after":"245.46|vICMSST","row":{"id":"N23.1 -","officialId":"N23.1 -","order":"245.46.0","tag":"-x-","description":"Sequência xml","kind":"G","parent":"N10.f","type":"","occur":"0-1","length":"","observation":"Grupo opcional. (Incluído na NT 2016/002)","source":"https://moc.sped.fazenda.pr.gov.br/NFe_NFCe/Leiaute.html","key":"moc-recovered:245.46.0:N23.1 -","recoveredFromMoc":true,"hierarchyEvidence":"Registro recuperado do MOC NT 2026.008 v.1.01: numeração não aceita pelo importador anterior."}},{"after":"245.50|vBCSTRet","row":{"id":"N26a","officialId":"N26a","order":"245.50.0","tag":"pST","description":"Alíquota suportada pelo Consumidor Final","kind":"E","parent":"N25.1","type":"N","occur":"1-1","length":"3v2-4","observation":"Deve ser informada a alíquota do cálculo do ICMS-ST, já incluso o FCP caso incida sobre a mercadoria. Exemplo: alíquota da mercadoria na venda ao consumidor final = 18% e 2% de FCP. A alíquota a ser informada no campo pST deve ser\n 20%. (Atualizada NT 2016/002)","source":"https://moc.sped.fazenda.pr.gov.br/NFe_NFCe/Leiaute.html","key":"moc-recovered:245.50.0:N26a","recoveredFromMoc":true,"hierarchyEvidence":"Registro recuperado do MOC NT 2026.008 v.1.01: numeração não aceita pelo importador anterior."}},{"after":"245.50.0","row":{"id":"N26b","officialId":"N26b","order":"245.50.1","tag":"vICMSSubstituto","description":"Valor do ICMS próprio do Substituto","kind":"E","parent":"N25.1","type":"N","occur":"1-1","length":"13v2","observation":"Valor do ICMS próprio do Substituto cobrado em operação anterior (Criado na NT 2018.005 v1.10)","source":"https://moc.sped.fazenda.pr.gov.br/NFe_NFCe/Leiaute.html","key":"moc-recovered:245.50.1:N26b","recoveredFromMoc":true,"hierarchyEvidence":"Registro recuperado do MOC NT 2026.008 v.1.01: numeração não aceita pelo importador anterior."}},{"after":"245.51|vICMSSTRet","row":{"id":"N27.1","officialId":"N27.1","order":"245.51.0","tag":"-x-","description":"Sequência xml","kind":"G","parent":"N10g","type":"","occur":"0-1","length":"","observation":"Grupo opcional. (Incluído na NT 2016/002)","source":"https://moc.sped.fazenda.pr.gov.br/NFe_NFCe/Leiaute.html","key":"moc-recovered:245.51.0:N27.1","recoveredFromMoc":true,"hierarchyEvidence":"Registro recuperado do MOC NT 2026.008 v.1.01: numeração não aceita pelo importador anterior."}},{"after":"245.51y","row":{"id":"N33","officialId":"N33","order":"245.51.1","tag":"- x -","description":"Sequência XML","kind":"G","parent":"N10g","type":"","occur":"0-1","length":"","observation":"Grupo opcional para informações do ICMS Efetivo. (Incluído na NT 2016/002)","source":"https://moc.sped.fazenda.pr.gov.br/NFe_NFCe/Leiaute.html","key":"moc-recovered:245.51.1:N33","recoveredFromMoc":true,"hierarchyEvidence":"Registro recuperado do MOC NT 2026.008 v.1.01: numeração não aceita pelo importador anterior."}},{"after":"245.51.1","row":{"id":"N34","officialId":"N34","order":"245.51.2","tag":"pRedBCEfet","description":"Percentual de redução da base de cálculo efetiva","kind":"E","parent":"N33","type":"N","occur":"1-1","length":"3v2-4","observation":"Percentual de redução, caso estivesse submetida ao regime comum de tributação, para obtenção da base de cálculo efetiva (vBCEfet). Obs.: opcional a critério da UF.","source":"https://moc.sped.fazenda.pr.gov.br/NFe_NFCe/Leiaute.html","key":"moc-recovered:245.51.2:N34","recoveredFromMoc":true,"hierarchyEvidence":"Registro recuperado do MOC NT 2026.008 v.1.01: numeração não aceita pelo importador anterior."}},{"after":"245.51.2","row":{"id":"N35","officialId":"N35","order":"245.51.3","tag":"vBCEfet","description":"Valor da base de cálculo efetiva","kind":"E","parent":"N33","type":"N","occur":"1-1","length":"13v2","observation":"Valor da base de cálculo que seria atribuída à operação própria do contribuinte substituído, caso estivesse submetida ao regime comum de tributação, obtida pelo produto do Vprod por (1- pRedBCEfet). Obs.: opcional a critério da UF.","source":"https://moc.sped.fazenda.pr.gov.br/NFe_NFCe/Leiaute.html","key":"moc-recovered:245.51.3:N35","recoveredFromMoc":true,"hierarchyEvidence":"Registro recuperado do MOC NT 2026.008 v.1.01: numeração não aceita pelo importador anterior."}},{"after":"245.51.3","row":{"id":"N36","officialId":"N36","order":"245.51.4","tag":"pICMSEfet","description":"Alíquota do ICMS efetiva","kind":"E","parent":"N33","type":"N","occur":"1-1","length":"3v2-4","observation":"Alíquota do ICMS na operação a consumidor final, caso estivesse submetida ao regime comum de tributação. Obs.: opcional a critério da UF.","source":"https://moc.sped.fazenda.pr.gov.br/NFe_NFCe/Leiaute.html","key":"moc-recovered:245.51.4:N36","recoveredFromMoc":true,"hierarchyEvidence":"Registro recuperado do MOC NT 2026.008 v.1.01: numeração não aceita pelo importador anterior."}},{"after":"245.51.4","row":{"id":"N37","officialId":"N37","order":"245.51.5","tag":"vICMSEfet","description":"Valor do ICMS efetivo","kind":"E","parent":"N33","type":"N","occur":"1-1","length":"13v2","observation":"Obtido pelo produto do valor do campo pICMSEfet pelo valor do campo vBCEfet, caso estivesse submetida ao regime comum de tributação. Obs.: opcional a critério da UF.","source":"https://moc.sped.fazenda.pr.gov.br/NFe_NFCe/Leiaute.html","key":"moc-recovered:245.51.5:N37","recoveredFromMoc":true,"hierarchyEvidence":"Registro recuperado do MOC NT 2026.008 v.1.01: numeração não aceita pelo importador anterior."}},{"after":"245.59","row":{"id":"N17.1","officialId":"N17.1","order":"245.59.0","tag":"-x-","description":"Sequência XML","kind":"G","parent":"N10h","type":"","occur":"0-1","length":"","observation":"Grupo opcional.","source":"https://moc.sped.fazenda.pr.gov.br/NFe_NFCe/Leiaute.html","key":"moc-recovered:245.59.0:N17.1","recoveredFromMoc":true,"hierarchyEvidence":"Registro recuperado do MOC NT 2026.008 v.1.01: numeração não aceita pelo importador anterior."}},{"after":"245.65|vICMSST","row":{"id":"N23.1","officialId":"N23.1","order":"245.65.0","tag":"-x-","description":"Sequência xml","kind":"G","parent":"N10h","type":"","occur":"0-1","length":"","observation":"Grupo opcional. (Incluído na NT 2016/002)","source":"https://moc.sped.fazenda.pr.gov.br/NFe_NFCe/Leiaute.html","key":"moc-recovered:245.65.0:N23.1","recoveredFromMoc":true,"hierarchyEvidence":"Registro recuperado do MOC NT 2026.008 v.1.01: numeração não aceita pelo importador anterior."}},{"after":"245.52|-x-","row":{"id":"N29","tag":"pCredSN","description":"Alíquota aplicável de cálculo do crédito (Simples Nacional).","kind":"E","parent":"N27.1","type":"N","occur":"1-1","length":"3v2-4","observation":"(v2.0)","order":"245.52.0","source":"https://moc.sped.fazenda.pr.gov.br/NFe_NFCe/Leiaute.html","officialId":"N29","key":"moc-recovered:245.52.0:N29","recoveredFromMoc":true,"hierarchyEvidence":"Registro recuperado do MOC NT 2026.008 v.1.01: numeração não aceita pelo importador anterior."}}];
function prepareNfe(rows,metadata){
 let result=rows.slice();
 // Remove only the known illustrative duplicate after the signature, and the three identical IS rows repeated in VA.
 if(metadata?.technicalNote==='NT 2026.008 v.1.01'){
  const signature=result.findIndex(n=>n.id==='ZZ01'&&n.tag==='Signature');
  const firstCobr=result.findIndex(n=>n.id==='Y01'&&n.tag==='cobr');
  if(signature>=0&&firstCobr>=0&&firstCobr<signature)result=result.filter((n,i)=>!(i>signature&&n.id==='Y01'&&n.tag==='cobr'&&n.parent==='A01'&&n.order==='389'));
  const firstIS=result.findIndex(n=>n.id==='UB01'&&n.tag==='IS'),v=result.findIndex(n=>n.id==='V01'&&n.tag==='infAdProd');
  if(firstIS>=0&&v>firstIS){const known=result.slice(firstIS,firstIS+3);if(known.map(n=>n.id).join(',')==='UB01,UB02,UB03')result=result.filter((n,i)=>!(i>v&&i<v+4&&known.some(k=>['id','order','tag','kind','parent','type','occur','length','description','observation'].every(f=>k[f]===n[f]))));}
  for(const {after,row} of recoveredRows){if(result.some(n=>n.order===row.order&&n.id===row.id&&n.parent===row.parent&&n.tag===row.tag))continue;const [order,tag]=after.split('|');const indices=result.flatMap((n,i)=>n.order===order&&(!tag||n.tag===tag)?[i]:[]);if(indices.length===1)result.splice(indices[0]+1,0,{...row,group:'N'});}
 }
 return result;
}
function resolveNfe(nodes){
 const byId=new Map(), byKey=new Map(nodes.map(n=>[n.key,n]));
 for(const n of nodes){const id=refId(n.id);if(!byId.has(id))byId.set(id,[]);byId.get(id).push(n);n.parentKey=null;n.sequenceMarker=isSequence(n);n.controlMarker=n.kind==='RC';if(n.id==='UB84'&&n.tag==='gIBSCBSMono'&&nodes.filter(r=>r.id==='UB84'&&r.tag==='gIBSCBSMono').length>1)n.variantLabel=byId.get(id).length===1?'Versão anterior (MOC)':'Leiaute reformulado (MOC)';}
 let chain=[];const processed=new Set();const modality=n=>/^ICMS(?:\d|Part|ST|SN)/.test(n.tag||'');
 for(const n of nodes){
  let ref=refId(n.parent);const original=ref;let evidence='';processed.add(n.key);
  if(n.id==='ROOT'&&n.tag==='NFe'||n.controlMarker){chain=[];continue;}
  if(ref==='Raiz')ref='ROOT';
  if(['I05b','I11a'].includes(ref)&&!byId.has(ref)){ref='l'+ref.slice(1);evidence='Grafia I/l divergente no MOC; sequência identificada.';}
  if(ref==='N10.f'&&n.id==='N23.1 -'){ref='N10f';evidence='Grafia N10.f divergente no MOC; grupo ICMSSN202.';}
  if(ref==='R031.'&&n.id==='R04'){ref='R03.1';evidence='Referência R031. corrigida pela sequência do PIS ST.';}
  if(ref==='N23.1 N'&&n.id==='N23d'){ref='N23.1';evidence='Sufixo N indevido na referência do MOC.';}
  // A referência N25.1 do ICMSST aponta para outra modalidade no MOC.
  if(n.order==='245.20b'&&n.id==='N26b'&&chain.some(p=>p.id==='N10b')){ref='N10b';evidence='Pai inferido pelos campos adjacentes do ICMSST; confirmar no XSD.';n.pathUnverified=true;}
  // O MOC publica uma autorreferência na estrutura reformulada; não ligar ao grupo antigo.
  if(n.id==='UB90'&&n.tag==='gIBSMonoAdValorem'&&ref==='UB90'){ref='UB85';evidence='Vínculo provisório pela sequência IBS monofásico reformulada; autorreferência do MOC, confirmar no XSD.';n.pathUnverified=true;}
  if(n.id==='ZZ01'&&n.tag==='Signature'){n.pathUnverified=true;n.hierarchyIssue='Pai documental A01; validar posição da assinatura no XSD.';}
  const candidates=(byId.get(ref)||[]).filter(p=>p.key!==n.key&&processed.has(p.key)&&isStructural(p));
  let p=[...chain].reverse().find(p=>candidates.includes(p));
  const current=chain.find(modality);
  const branchOf=c=>{let q=c,seen=new Set();while(q&&!seen.has(q.key)){seen.add(q.key);if(modality(q))return q;q=byKey.get(q.parentKey);}return null;};
  // Resolver uma referência anterior fora da pilha apenas se houver uma ocorrência inequívoca no MESMO ramo.
  if(!p&&current){const local=candidates.filter(c=>branchOf(c)===current);if(local.length===1)p=local[0];}
  // Referência única pode atravessar seções editoriais, nunca cruzar modalidades tributárias.
  if(!p&&candidates.length===1){const c=candidates[0],other=branchOf(c);if(!current||!other||current===other)p=c;}
  if(p&&ref===refId(n.id)&&!evidence)p=null;
  if(p){let q=p,seen=new Set([n.key]);while(q){if(seen.has(q.key)){p=null;break;}seen.add(q.key);q=byKey.get(q.parentKey);}}
  if(!p){n.hierarchyIssue=n.hierarchyIssue||'Pai não resolvido no contexto: '+(original||'não informado');n.parentUnresolved=true;const current=chain.find(modality);if(!current)chain=[];continue;}
  n.parentKey=p.key;if(evidence)n.hierarchyEvidence=evidence;else if(candidates.length>1)n.hierarchyEvidence='ID repetido resolvido no ramo documental corrente.';
  if(n.pathUnverified&&evidence)n.hierarchyIssue=evidence;
  const ancestry=[],seen=new Set();let q=p;while(q&&!seen.has(q.key)){seen.add(q.key);ancestry.unshift(q);q=byKey.get(q.parentKey);}chain=ancestry;if(isStructural(n))chain.push(n);
 }
 // A chave de pai é explícita inclusive quando não resolvida: nenhum consumidor pode adivinhar.
 for(const n of nodes){let x=n,parts=[],seen=new Set(),valid=true;while(x){if(seen.has(x.key)||x.hierarchyIssue||x.pathUnverified||x.controlMarker){valid=false;break;}seen.add(x.key);if(!x.sequenceMarker)parts.unshift((['A','ID'].includes(x.kind)?'@':'')+x.tag);if(!x.parentKey){valid=x.id==='ROOT'&&x.tag==='NFe';break;}x=byKey.get(x.parentKey);if(!x)valid=false;}n.xpath=valid&&!n.sequenceMarker?'/'+parts.join('/'):null;}
 return nodes;
}
// V2.3.40: bounded documentary complement, never a certified XSD correction.
const vaSource='https://www.nfe.fazenda.gov.br/portal/exibirArquivo.aspx?AspxAutoDetectCookieSupport=1&conteudo=cg5YiSwNBcU%3D#page=11';
function complementVA(rows,metadata){
 const result=rows.map(n=>({...n}));
 if(metadata?.technicalNote!=='NT 2026.008 v.1.01')return result;
 const missing=['VA01','VA02','VA03','VA04'];
 if(result.some(n=>missing.includes(n.id)))return result; // never overwrite a future MOC correction or partially imported branch
 const expected=[['H01','98','det','A01','G'],['VA05','325e','obsFisco','VA01','G'],['VA06','325f','xCampo','VA05','A'],['VA07','325g','xTexto','VA05','E']];
 if(!expected.every(([id,order,tag,parent,kind])=>result.filter(n=>n.id===id).length===1&&result.some(n=>n.id===id&&n.order===order&&n.tag===tag&&n.parent===parent&&n.kind===kind)))return result;
 const definitions=[['VA01','325a','obsItem','Observações de uso livre do item','G','H01','','0-1',''],['VA02','325b','obsCont','Observações do contribuinte por item','G','VA01','','0-1',''],['VA03','325c','xCampo','Identificação do campo','A','VA02','C','1-1','1-20'],['VA04','325d','xTexto','Conteúdo do campo','E','VA02','C','1-1','1-60']];
 const additions=definitions.map(([id,order,tag,description,kind,parent,type,occur,length])=>({id,officialId:id,key:id,order,tag,description,kind,parent,type,occur,length,group:'VA',mocGroup:'VA',source:vaSource,observation:'Complemento documental da NT 2021.004 v.1.31, seção 3.4; vigência no pacote alvo não confirmada.',documentaryComplement:true,pathUnverified:true,hierarchyEvidence:'NT 2021.004 v.1.31, seção 3.4; conferir XSD 010h v.1.03.'}));
 if(additions.some(n=>result.some(r=>r.key===n.key)))return result;
 additions[0].hierarchyIssue='Grupo VA01 recuperado de NT anterior; vigência e estrutura física dependem do XSD 010h.';
 result.splice(result.findIndex(n=>n.id==='VA05'),0,...additions);
 return result;
}
// Derive a documentary candidate only from the explicit graph. Never infer via a global tag lookup.
function documentaryPath(n,map){const seen=new Set(),parts=[];let q=n;while(q){if(seen.has(q.key)||q.controlMarker)return null;seen.add(q.key);if(!q.sequenceMarker)parts.unshift((['A','ID'].includes(q.kind)?'@':'')+q.tag);if(!q.parentKey)return q.id==='ROOT'&&q.tag==='NFe'&&!n.sequenceMarker?'/'+parts.join('/'):null;q=map.get(q.parentKey);}return null;}
// V2.3.41: independent indicative XML projection. Never modify documentary edges or selection.
function physicalProjection(rows){
 const map=new Map(rows.map(n=>[n.key,n]));
 const kind=n=>n.controlMarker||n.kind==='RC'?'controle':n.sequenceMarker||isSequence(n)?'sequencia': ['A','ID'].includes(n.kind)?'atributo':n.id==='ROOT'&&n.tag==='NFe'?'raiz':isStructural(n)?'grupo':'elemento';
 return rows.map(n=>{
  const chain=[],seen=new Set();let q=n,connected=false;
  while(q&&!seen.has(q.key)){seen.add(q.key);chain.unshift(q);if(!q.parentKey){connected=kind(q)==='raiz';break;}q=map.get(q.parentKey);}
  const category=kind(n),onlyDoc=['controle','sequencia'].includes(category),physical=chain.filter(x=>!['controle','sequencia'].includes(kind(x)));
  const invalid=chain.some((x,i)=>i<chain.length-1&&['atributo','elemento','controle'].includes(kind(x)));
  const usable=connected&&!invalid&&!onlyDoc;
  const parent=usable?physical.at(-2):null,attr=category==='atributo';
  const uncertain=chain.some(x=>x.hierarchyIssue||x.pathUnverified||x.pendingBranch||x.complementBranch||x.variantCode);
  return {key:n.key,category,documentaryDepth:connected?chain.length-1:null,documentaryParentKey:n.parentKey||null,
   physicalParentKey:parent?.key||null,physicalParentTag:parent?.tag||null,physicalDepth:usable&&!attr?physical.length-1:null,ownerDepth:usable&&attr?physical.length-2:null,
   physicalPath:usable?'/'+physical.map(x=>(kind(x)==='atributo'?'@':'')+x.tag).join('/'):null,
   sequenceKeys:chain.filter(x=>kind(x)==='sequencia').map(x=>x.key),
   physicalStatus:onlyDoc?'somente-documental':!usable?'sem-caminho-resolvido':uncertain?'candidato-pendente':'indicativo-moc',xsdValidated:false};
 });
}
// V2.3.42 — MOC occurrences are local documentary bounds, not instance constraints.
function parseOccurrence(raw){
 const m=String(raw??'').match(/^\s*(\d+)\s*[-–]\s*(\d+|n|unbounded)\s*$/i);if(!m)return null;
 const min=Number(m[1]),max=/^\d+$/.test(m[2])?Number(m[2]):'unbounded';
 return Number.isSafeInteger(min)&&(max==='unbounded'||Number.isSafeInteger(max)&&max>=min)?{min,max}:null;
}
function cardinalityProjection(rows){
 const map=new Map(rows.map(n=>[n.key,n])),buckets=new Map();
 const alt=n=>['CG','CE'].includes(n.kind),bound=n=>parseOccurrence(n.occur);
 for(const n of rows)if(alt(n)&&map.has(n.parentKey)){const a=buckets.get(n.parentKey)||[];a.push(n.key);buckets.set(n.parentKey,a);}
 return rows.map(n=>{const chain=[],seen=new Set([n.key]);let q=map.get(n.parentKey);while(q&&!seen.has(q.key)){seen.add(q.key);chain.push(q);q=map.get(q.parentKey);}
  const local=bound(n),choiceAncestors=chain.filter(alt).map(x=>x.key),optionalAncestors=chain.filter(x=>bound(x)?.min===0).map(x=>x.key),repeatingAncestors=chain.filter(x=>{const b=bound(x);return b&&(b.max==='unbounded'||b.max>1)}).map(x=>x.key),sequenceAncestors=chain.filter(x=>x.sequenceMarker||isSequence(x)).map(x=>x.key);
  const category=alt(n)?n.kind:null,onlyDoc=n.controlMarker||n.kind==='RC';
  const interpretation=onlyDoc?'controle-documental':!local?'ocorrencia-indeterminada':category||choiceAncestors.length?'condicional-alternativa':optionalAncestors.length?'condicional-ancestral':local.min===0?'opcional-local':'obrigatorio-local';
  return {key:n.key,documentaryParentKey:n.parentKey||null,kind:n.kind,occurrence:n.occur??null,local,category,interpretation,choiceAncestors,optionalAncestors,repeatingAncestors,sequenceAncestors,variantCode:n.variantCode||null,relatedAlternativeKeys:category?(buckets.get(n.parentKey)||[]).filter(k=>k!==n.key):[],familyStatus:category?'candidatos-mesmo-pai-nao-confirmados':null,xsdValidated:false};
 });
}
// V2.3.38: documentary classification is separate from source records and selection.
function projectNfe(rows,metadata){
 const all=resolveNfe(prepareNfe(complementVA(rows,metadata),metadata));
 const map=new Map(all.map(n=>[n.key,n]));
 const ancestors=n=>{const a=[],seen=new Set([n.key]);let p=map.get(n.parentKey);while(p&&!seen.has(p.key)){a.push(p);seen.add(p.key);p=map.get(p.parentKey);}return a;};
 for(const n of all){
  const obs=String(n.observation||'');
  if(n.mocHistorical===true)n.historicalReason=n.mocHistoricalReason||'Registro riscado na fonte MOC';
  else if(/\bexclu[ií]do no leiaute 4[.,]0\b/i.test(obs))n.historicalReason='Excluído no leiaute 4.00 conforme MOC';
  else if(n.id==='B31'&&n.tag==='gCompraGov'&&/movido para.*grupo BB/i.test(obs)&&all.some(r=>r.id==='BB01'&&r.tag==='gCompraGov'&&r.parent==='B01'))n.historicalReason='Transferido para BB01 conforme MOC';
 }
 const variants=all.filter(n=>n.id==='UB84'&&n.tag==='gIBSCBSMono');
 // Identify by branch content, not by order or the shared ID. Unknown versions remain unclassified.
 if(variants.length===2){for(const v of variants){const direct=all.filter(n=>n.parentKey===v.key);if(direct.some(n=>n.tag==='gMonoPadrao'))v.variantCode='anterior';else if(all.some(n=>n.tag==='gIBSMonoAdRem'&&ancestors(n).includes(v)))v.variantCode='reformulado';}}
 for(const n of all){const chain=ancestors(n),history=chain.find(p=>p.historicalReason),variant=[n,...chain].find(p=>p.variantCode),root=chain.at(-1)||n;
  if(!n.historicalReason&&history)n.historicalReason='Descendente de '+history.id+' — '+history.historicalReason;
  if(variant){n.variantCode=variant.variantCode;n.variantLabel=variant.variantCode==='anterior'?'Variante anterior (vigência pendente)':'Variante reformulada (vigência pendente)';}
  // No arbitrary new root or XPath: documentary pending branch stays available for review.
  n.pendingBranch=Boolean(root.parentUnresolved);n.rootStatus=n.pendingBranch?'pendente':n.controlMarker?'controle':n.id==='ROOT'&&n.tag==='NFe'?'raiz':'vinculado';
  const complement=[n,...chain].find(p=>p.documentaryComplement);
  if(complement){n.complementBranch=true;n.complementSource=vaSource;n.pathUnverified=true;n.xpath=null;}
  n.documentaryPath=n.historicalReason?null:documentaryPath(n,map);
  if(n.historicalReason)n.xpath=null;
 }
 const archived=all.filter(n=>n.historicalReason),active=all.filter(n=>!n.historicalReason);
 const physical=physicalProjection(active);
 return {active,archived,all,physical,cardinalities:cardinalityProjection(active)};
}
// V2.3.43 — documentary tax review. This projection never mutates the catalogue or selection.
function taxAudit(rows,metadata={}){
 const map=new Map(rows.map(n=>[n.key,n])), byId=new Map(),children=new Map();
 for(const n of rows){const a=byId.get(n.id)||[];a.push(n);byId.set(n.id,a);const b=children.get(n.parentKey)||[];b.push(n);children.set(n.parentKey,b);}
 const chain=n=>{const a=[n],seen=new Set([n.key]);while(map.has(a.at(-1).parentKey)&&!seen.has(a.at(-1).parentKey)){const p=map.get(a.at(-1).parentKey);a.push(p);seen.add(p.key);}return a;};
 // Anchors are exact documentary ID, tag and parent, never just a tag name.
 const specs=[['imposto','M01','imposto','H01'],['icms','N01','ICMS','M01'],['difal','NA01','ICMSUFDest','M01'],['ipi','O01','IPI','M01'],['ii','P01','II','M01'],['pis','Q01','PIS','M01'],['pis-st','R01','PISST','M01'],['cofins','S01','COFINS','M01'],['cofins-st','T01','COFINSST','M01'],['issqn','U01','ISSQN','M01'],['is','UB01','IS','M01'],['ibs-cbs','UB12','IBSCBS','M01'],['devolucao','UA01','impostoDevol','H01'],['total','W01','total','A01'],['total-icms','W02','ICMSTot','W01'],['total-issqn','W17','ISSQNtot','W01'],['retencoes','W23','retTrib','W01'],['total-is','W31','ISTot','W01'],['total-ibs-cbs','W34','IBSCBSTot','W01'],['credito-pendente','UB109','gCredPresIBSZFM',null]];
 const findings=[],roots=new Map();
 for(const [family,id,tag,parent] of specs){const candidates=(byId.get(id)||[]).filter(n=>n.tag===tag&&(parent===null?!n.parentKey:map.get(n.parentKey)?.id===parent));if(candidates.length===1)roots.set(candidates[0].key,family);else findings.push({type:'ancora-a-revisar',id,tag,expectedParent:parent,candidates:candidates.map(n=>n.key)});}
 const contexts=new Map(rows.map(n=>[n.key,chain(n)]));
 const output=[];
 for(const n of rows){const lineage=contexts.get(n.key),anchor=lineage.find(p=>roots.has(p.key));if(!anchor&&n.id!=='I11c'&&n.id!=='VB01')continue;
  const family=anchor?roots.get(anchor.key):'valores-item';
  const facets=[];const tags=lineage.map(p=>p.tag);if(family==='icms'||family==='difal'||family==='total-icms'){
   if(tags.some(t=>/FCP/i.test(t)))facets.push('FCP');if(tags.some(t=>/ICMS(?:ST|10|30|60|70|Part|SN201|SN202|SN500|SN900|90)$|ST(?:Ret)?$/i.test(t)))facets.push('ST-candidato');if(tags.some(t=>/Mono|ICMS0[2]|ICMS15|ICMS53|ICMS61/i.test(t)))facets.push('monofasico');}
  if(['ibs-cbs','total-ibs-cbs','credito-pendente'].includes(family)){if(tags.some(t=>/IBSUF/i.test(t)))facets.push('IBS-UF');if(tags.some(t=>/IBSMun/i.test(t)))facets.push('IBS-Mun');if(tags.some(t=>/CBS/i.test(t)&&!/(IBSCBS|IBSCBSTot)/i.test(t)))facets.push('CBS');if(tags.some(t=>/Mono/i.test(t)))facets.push('monofasico');if(tags.some(t=>/CredPres/i.test(t)))facets.push('credito-presumido');}
  const review=lineage.filter(p=>p.hierarchyIssue).map(p=>({key:p.key,issue:p.hierarchyIssue}));
  output.push({key:n.key,id:n.id,tag:n.tag,family,facets,kind:n.kind,occurrence:n.occur??null,documentaryParentKey:n.parentKey||null,path:n.xmlProjection?.physicalPath||n.xpath||null,documentaryPath:n.documentaryPath||null,variant:n.variantCode||null,review,marker:!!(n.sequenceMarker||n.controlMarker),status:review.length?'vinculo-pendente':n.variantCode?'variante-pendente':'documental-xsd-pendente',xsdValidated:false});
 }
 const indexed=new Map(output.map(r=>[r.key,r]));
 // Compare direct modalities against the pinned snapshot; extra/missing are review warnings, not tax errors.
 const expected={icms:['ICMS00','ICMS02','ICMS10','ICMS15','ICMS20','ICMS30','ICMS40','ICMS51','ICMS53','ICMS60','ICMS61','ICMS70','ICMS90','ICMSPart','ICMSST','ICMSSN101','ICMSSN102','ICMSSN201','ICMSSN202','ICMSSN500','ICMSSN900','ICMSPrevistoPagtoAntecip'],ipi:['IPITrib','IPINT'],pis:['PISAliq','PISQtde','PISNT','PISOutr'],cofins:['COFINSAliq','COFINSQtde','COFINSNT','COFINSOutr']};
 const modalities=Object.entries(expected).map(([family,tags])=>{const root=[...roots].find(([,v])=>v===family)?.[0];const actual=(children.get(root)||[]).filter(n=>n.kind==='CG').map(n=>({key:n.key,tag:n.tag}));const missing=tags.filter(t=>!actual.some(n=>n.tag===t)),extra=actual.filter(n=>!tags.includes(n.tag));if(missing.length||extra.length)findings.push({type:'modalidade-a-revisar',family,missing,extra});return {family,expected:tags,actual,missing,extra};});
 const rulesSource='https://moc.sped.fazenda.pr.gov.br/NFe_NFCe/RegrasDeValida%C3%A7%C3%A3o.html';
 const layoutSource='https://moc.sped.fazenda.pr.gov.br/NFe_NFCe/Leiaute.html';
 // Manually reviewed reference pairs. Scope is required; they are not executable formulas.
 const refs=[['W01a','I11c','valores-item','W01a-20','Valor líquido dos itens'],['W03','N15','icms','W03-10','Base ICMS'],['W04','N17','icms','W04-10','Excluir CST 40, 41 e 50 conforme a regra'],['W04a','N28a','icms','W04a-10','ICMS desonerado'],['W04c','NA13','difal','W04c-10','FCP destino'],['W04e','NA15','difal','W04e-10','ICMS destino'],['W04g','NA17','difal','W04g-10','ICMS remetente'],['W11','P04','ii','W11-10','II'],['W12','O14','ipi','W12-10','IPI'],['W12a','UA04','devolucao','W12a-10','IPI devolvido'],['W13','Q09','pis','W13-10','Somente item sujeito ao ICMS'],['W14','S11','cofins','W14-10','Somente item sujeito ao ICMS'],['W19','U02','issqn','W19-10','Somente item sujeito ao ISSQN'],['W20','U04','issqn','W20-10','Somente item sujeito ao ISSQN'],['W21','Q09','pis','W21-10','Somente item sujeito ao ISSQN'],['W22','S11','cofins','W22-10','Somente item sujeito ao ISSQN'],['W22b','U07','issqn','W22b-10','Dedução ISS'],['W22c','U08','issqn','W22c-10','Outras retenções ISS'],['W22d','U09','issqn','W22d-10','Desconto incondicionado ISS'],['W22e','U10','issqn','W22e-10','Desconto condicionado ISS'],['W22f','U11','issqn','W22f-10','ISS retido'],['W33','UB11','is','W33-10','Implementação futura conforme regra consultada'],['W35','UB16','ibs-cbs','W35-10','Base IBS/CBS'],['W38','UB23','ibs-cbs','W38-10','Diferimento IBS UF'],['W39','UB25','ibs-cbs','W39-10','Devolução IBS UF'],['W41','UB35','ibs-cbs','W41-10','IBS UF'],['W43','UB42','ibs-cbs','W43-10','Diferimento IBS municipal'],['W44','UB44','ibs-cbs','W44-10','Devolução IBS municipal'],['W46','UB54','ibs-cbs','W46-10','IBS municipal'],['W47','UB54a','ibs-cbs','W47-10','IBS'],['W53','UB61','ibs-cbs','W53-10','Diferimento CBS'],['W54','UB63','ibs-cbs','W54-10','Devolução CBS'],['W56','UB67','ibs-cbs','W56-10','CBS']];
 refs.push(['W06d.1','N43a','icms',null,'MOC online, ordem 331.04a; conferir ausência no snapshot local']);
 for(const n of rows){if(!indexed.get(n.key)?.family.startsWith('total-'))continue;const match=String(n.observation||'').match(/soma dos campos\s+id\s*:\s*([A-Z]+[0-9][\w]*(?:\.[\w]+)*)/i);if(match&&!refs.some(r=>r[0]===n.id&&r[1]===match[1]))refs.push([n.id,match[1],n.id==='W12a'?'devolucao':'icms',null,'Referência explícita na observação MOC']);}
 const links=refs.map(([totalId,itemId,family,rule,note])=>{const totals=(byId.get(totalId)||[]).filter(n=>indexed.get(n.key)?.family.startsWith('total'));const candidates=(byId.get(itemId)||[]).filter(n=>indexed.get(n.key)?.family===family);return {totalId,itemId,family,rule,note,source:rule?rulesSource:layoutSource,totalKeys:totals.map(n=>n.key),itemKeys:candidates.map(n=>n.key),status:totals.length===1&&candidates.length?'referencia-documental-localizada':'referencia-a-revisar',xsdValidated:false};});
 for(const l of links.filter(l=>l.status==='referencia-a-revisar'))findings.push({type:'referencia-total-a-revisar',totalId:l.totalId,itemId:l.itemId});
 // Surface ambiguous IDs without removing legitimate repeated fields.
 const repeatedIds=[...byId].map(([id,ns])=>({id,keys:ns.filter(n=>indexed.has(n.key)).map(n=>n.key)})).filter(r=>r.keys.length>1);
 const familyCounts=Object.fromEntries([...new Set(output.map(r=>r.family))].map(f=>[f,output.filter(r=>r.family===f).length]));
 return {schemaVersion:1,reference:metadata.technicalNote||null,snapshotId:metadata.snapshotId||null,sourceHash:metadata.sourceHash||null,reviewedReference:'NT 2026.008 v.1.01',referenceMatches:metadata.technicalNote==='NT 2026.008 v.1.01',sources:[layoutSource,rulesSource],xsdValidated:false,rows:output,familyCounts,modalities,links,repeatedIds,findings};
}

class DiagramState{
 constructor(nodes){this.reset(nodes)}
 reset(nodes){this.nodes=nodes||[];this.map=new Map(this.nodes.map(n=>[n.key,n]));this.parent=new Map();this.children=new Map();const ids=new Map();for(const n of this.nodes){if(!ids.has(n.id))ids.set(n.id,[]);ids.get(n.id).push(n)}for(const n of this.nodes){const candidates=Object.prototype.hasOwnProperty.call(n,"parentKey")?(this.map.has(n.parentKey)?[this.map.get(n.parentKey)]:[]):ids.get(n.parentRef)||[];if(candidates.length!==1||candidates[0].key===n.key)continue;const p=candidates[0];this.parent.set(n.key,p.key);const arr=this.children.get(p.key)||[];arr.push(n.key);this.children.set(p.key,arr)}this.open=new Set();for(const n of this.nodes)if(n.id==='ROOT'||n.id==='A01')this.open.add(n.key)}
 hasChildren(key){return (this.children.get(key)||[]).length>0}
 toggle(key){if(this.open.has(key))this.open.delete(key);else if(this.hasChildren(key))this.open.add(key)}
 setOpen(key,value){if(value&&this.hasChildren(key))this.open.add(key);else this.open.delete(key)}
 expandAll(){this.open.clear();for(const key of this.children.keys())this.open.add(key)}
 collapseAll(){this.open.clear()}
 reveal(key){const seen=new Set();let cur=key;while(this.parent.has(cur)&&!seen.has(cur)){seen.add(cur);cur=this.parent.get(cur);this.open.add(cur)}}
 branchRoots(group,focus){if(focus&&this.map.has(focus))return [focus];if(group==='__ALL__'){const r=this.nodes.filter(n=>n.id==='ROOT');return this.nodes.some(n=>n.sourceSection)?this.nodes.filter(n=>!this.parent.has(n.key)).map(n=>n.key):r.length?r.map(n=>n.key):this.nodes.filter(n=>!this.parent.has(n.key)).map(n=>n.key)}const scoped=this.nodes.filter(n=>n.group===group),set=new Set(scoped.map(n=>n.key));return scoped.filter(n=>!set.has(this.parent.get(n.key))).map(n=>n.key)}
 visible(group,focus,all=false){const items=[],seen=new Set(),roots=this.branchRoots(group,focus),stack=roots.map(key=>({key,d:0})).reverse();while(stack.length){const {key,d}=stack.pop();if(seen.has(key))continue;seen.add(key);const n=this.map.get(key);if(!n)continue;if(group!=='__ALL__'&&n.group!==group)continue;items.push({n,d});if(all||this.open.has(key)){const kids=this.children.get(key)||[];for(let i=kids.length-1;i>=0;i--)stack.push({key:kids[i],d:d+1})}}return items}
}
// V2.3.44: documentary lifecycle, never a claim of legal validity.
function versionLifecycle(active,archived,metadata={},history={}){
 const rows=[...active,...archived].map(n=>{
  const state=n.historicalReason?'historico-documental':n.variantCode?'variante-vigencia-pendente':n.complementBranch?'complemento-nt-pendente':n.sequenceMarker||n.controlMarker?'controle-documental':n.pathUnverified||n.pendingBranch||n.hierarchyIssue?'vinculo-pendente':'catalogo-consultavel';
  const notes=[...new Set((String(n.observation||'')+' '+String(n.hierarchyEvidence||'')).match(/(?:NT|Nota Técnica)\s+\d{4}[./]\d{3}(?:\s+v\.?\s*\d+(?:\.\d+)*)?/gi)||[])];
  return {key:n.key,id:n.id,tag:n.tag,order:n.order,parent:n.parent,kind:n.kind,state,variant:n.variantCode||null,flags:{historical:!!n.historicalReason,variant:!!n.variantCode,complement:!!n.complementBranch,documentaryOnly:!!(n.sequenceMarker||n.controlMarker),pathPending:!!(n.pathUnverified||n.pendingBranch||n.hierarchyIssue)},reason:n.historicalReason||n.hierarchyIssue||n.hierarchyEvidence||null,source:n.source||metadata.source||null,notes,observation:n.observation||'',effectiveFrom:null,effectiveUntil:null,xsdValidated:false};
 });
 const counts={};for(const n of rows)counts[n.state]=(counts[n.state]||0)+1;
 const matches=(history.snapshots||[]).filter(s=>s.id===metadata.snapshotId&&s.sourceHash===metadata.sourceHash&&s.technicalNote===metadata.technicalNote);
 const field=rows.filter(n=>n.id==='W06d.1');
 return {schemaVersion:1,reference:metadata.technicalNote||null,snapshotId:metadata.snapshotId||null,metadataMatchesStoredSnapshot:matches.length===1,counts,rows,xsdValidated:false,fieldReview:{id:'W06d.1',tag:'qBCMonoRet',status:field.length?'presente-revisar':'ausente-no-catalogo',currentKeys:field.map(n=>n.key),reviewedAt:'2026-12-01',source:'https://moc.sped.fazenda.pr.gov.br/NFe_NFCe/Leiaute.html',ruleSource:'https://moc.sped.fazenda.pr.gov.br/NFe_NFCe/RegrasDeValida%C3%A7%C3%A3o.html',rule:'W06d.1-10',ruleHomologation:'2023-09-25',ruleProduction:'2023-10-30',ruleDateScope:'Datas documentadas da regra de validação, não vigência do campo ou do pacote XSD.',evidence:'Ordem 331.04a; pai W02; E; N; 0-1; 13v2; referência N43a. O formato da ordem é aceito pelo importador atual; causa da ausência histórica não comprovada.',xsdValidated:false}};
}
// V2.3.45: consolidated documentary audit. Does not mutate catalog or selection.
function finalNfeAudit(active,archived,metadata={},history={},Selection){
 const physical=physicalProjection(active), cardinalities=cardinalityProjection(active), tax=taxAudit(active,metadata), lifecycle=versionLifecycle(active,archived,metadata,history);
 const all=[...active,...archived], map=new Map(active.map(n=>[n.key,n])), graph=new DiagramState(active), selection=Selection?new Selection(active):null;
 const pmap=new Map(physical.map(r=>[r.key,r])),cmap=new Map(cardinalities.map(r=>[r.key,r])),lmap=new Map(lifecycle.rows.map(r=>[r.key,r])),tmap=new Map(tax.rows.map(r=>[r.key,r]));
 const findings=[],checks=[];const add=(code,severity,keys,detail)=>findings.push({code,severity,keys,detail});
 const check=(id,label,issues)=>{checks.push({id,label,status:issues.length?'falha':'ok',issues:issues.length});for(const i of issues)add(id,'erro-interno',i.keys,i.detail);};
 const buckets=(rows,fn)=>{const m=new Map();for(const r of rows){const k=fn(r);if(!k)continue;const a=m.get(k)||[];a.push(r.key);m.set(k,a);}return m;};
 const duplicateKeys=[...buckets(all,n=>n.key)].filter(([,keys])=>keys.length>1);
 check('chaves','Chaves internas únicas',[...duplicateKeys.map(([k,keys])=>({keys,detail:'Chave duplicada: '+k})),...all.filter(n=>!n.key).map(n=>({keys:[],detail:'Registro sem chave: '+n.id}))]);
 const roots=active.filter(n=>n.id==='ROOT'&&n.tag==='NFe'&&!n.parentKey),orphans=active.filter(n=>!n.parentKey&&!n.controlMarker&&!roots.includes(n));
 check('raiz','Raiz documental NFe única',roots.length===1?[]:[{keys:roots.map(n=>n.key),detail:'Quantidade de raízes NFe: '+roots.length}]);
 check('pais','Vínculos internos existentes e estruturais',active.filter(n=>n.parentKey&&(!map.has(n.parentKey)||!isStructural(map.get(n.parentKey)))).map(n=>({keys:[n.key],detail:'Pai inexistente ou não estrutural: '+n.parentKey})));
 const cycle=[];for(const n of active){const seen=new Set();let k=n.key;while(k&&map.has(k)){if(seen.has(k)){cycle.push({keys:[n.key],detail:'Ciclo alcançado em '+k});break;}seen.add(k);k=map.get(k).parentKey;}}
 check('ciclos','Ausência de ciclos na árvore',cycle);
 check('historico','Histórico fora da projeção consultável',all.filter(n=>active.includes(n)?!!n.historicalReason:!n.historicalReason).map(n=>({keys:[n.key],detail:'Classificação histórica inconsistente'})));
 check('marcadores','Marcadores documentais sem XPath',physical.filter(r=>r.physicalStatus==='somente-documental'&&(r.physicalPath||map.get(r.key)?.xpath)).map(r=>({keys:[r.key],detail:'Marcador aparece como tag física'})));
 check('atributos','Atributos com sintaxe de caminho apropriada',physical.filter(r=>r.category==='atributo'&&r.physicalPath&&!r.physicalPath.split('/').at(-1).startsWith('@')).map(r=>({keys:[r.key],detail:'Atributo sem @'})));
 check('ocorrencias','Cardinalidades documentais interpretáveis',cardinalities.filter(r=>!r.local).map(r=>({keys:[r.key],detail:'Ocorrência não interpretada: '+r.occurrence})));
 if(selection){const dif=active.filter(n=>graph.parent.get(n.key)!==selection.parent.get(n.key)).map(n=>({keys:[n.key],detail:'Divergência entre diagrama e seleção'}));check('paridade','Paridade dos motores de hierarquia e seleção',dif);const initial=selection.count(),leaf=active.find(n=>n.parentKey&&!graph.hasChildren(n.key));if(leaf)selection.changeKeys([leaf.key],true);const rows=selection.orderedRows();graph.expandAll();graph.collapseAll();check('selecao','Seleção isolada independente da expansão',initial===0&&leaf&&rows.length===1&&rows[0].key===leaf.key&&selection.count()===1?[]:[{keys:leaf?[leaf.key]:[],detail:'Falha no teste de seleção independente'}]);}else checks.push({id:'selecao',label:'Paridade e seleção',status:'nao-executado',issues:0});
 for(const n of active.filter(n=>n.hierarchyIssue))add('vinculo','pendencia-xsd',[n.key],n.hierarchyIssue);
 for(const n of orphans)add('orfao','pendencia-xsd',[n.key],'Ramo sem pai confirmado: '+n.parent);
 const duplicates=[...buckets(physical,r=>r.physicalPath)].filter(([,keys])=>keys.length>1).map(([path,keys])=>({path,keys,variants:keys.map(k=>map.get(k)?.variantCode||null)}));
 for(const d of duplicates)add('caminho-repetido','revisao-documental',d.keys,'Caminho candidato repetido: '+d.path+'; não unificar automaticamente.');
 for(const f of tax.findings)add('tributo','revisao-documental',tax.links.filter(l=>l.totalId===f.totalId&&l.itemId===f.itemId).flatMap(l=>[...l.totalKeys,...l.itemKeys]),[f.type,f.totalId,f.itemId,f.id,f.family].filter(Boolean).join(' · '));
 if(!lifecycle.metadataMatchesStoredSnapshot)add('snapshot','revisao-documental',[],'Metadados sem correspondência no histórico local.');
 const byFinding=new Map();for(const f of findings)for(const k of new Set(f.keys)){const a=byFinding.get(k)||[];a.push(f.code);byFinding.set(k,a);}
 const rows=all.map(n=>{const p=pmap.get(n.key),c=cmap.get(n.key),l=lmap.get(n.key),t=tmap.get(n.key);return {key:n.key,id:n.id,tag:n.tag,order:n.order,kind:n.kind,parent:n.parent,parentKey:n.parentKey||null,category:p?.category||null,documentaryPath:n.documentaryPath||null,xpath:n.xpath||null,physicalCandidate:p?.physicalPath||null,physicalStatus:p?.physicalStatus||null,occurrence:n.occur,local:c?.local||null,choice:c?.category||null,lifecycle:l?.state||null,taxFamily:t?.family||null,variant:n.variantCode||null,findings:byFinding.get(n.key)||[],xsdCertified:false};});
 const counts={active:active.length,archived:archived.length,rows:all.length,documentary:physical.filter(r=>r.physicalStatus==='somente-documental').length,eligible:physical.filter(r=>r.physicalStatus!=='somente-documental').length,orphans:orphans.length,orphanRows:active.filter(n=>n.pendingBranch).length,warnings:active.filter(n=>n.hierarchyIssue).length,repeatedIds:[...buckets(active,n=>n.id)].filter(([,keys])=>keys.length>1).length,duplicateCandidatePaths:duplicates.length,choices:cardinalities.filter(r=>r.category).length,taxRows:tax.rows.length,taxLinks:tax.links.length,taxLinksLocated:tax.links.filter(l=>l.status==='referencia-documental-localizada').length};
 return {schemaVersion:1,reference:metadata.technicalNote||null,snapshotId:metadata.snapshotId||null,sourceHash:metadata.sourceHash||null,counts,checks,findings,duplicates,rows,fieldReview:lifecycle.fieldReview,internalStatus:checks.some(c=>c.status==='falha')?'falha':checks.some(c=>c.status==='nao-executado')?'incompleto':'ok',fiscalStatus:'nao-certificado',xsdNote:'A auditoria consolidada é documental. Consulte o relatório XSD independente, vinculado ao snapshot; nenhuma vigência ou conformidade fiscal é certificada aqui.'};
}
// V2.3.46: geometry only. Use visible, keyed nodes and real direct links.
// Iterative forest traversal: no recursive stack limit or invented connections.
function layoutVisibleTree(items,parent,options={}){
 const vertical=!!options.vertical,bw=options.width||280,bh=options.height||66,gap=options.gap||36,step=options.step||14,pad=20;
 const keys=[...new Set(items.map(e=>e.n.key))],set=new Set(keys),parents=new Map(),kids=new Map(),roots=[],coords=new Map(),depths=new Map(),slots=new Map(),visited=new Set(),order=[],warnings=[];
 for(const k of keys){const p=parent.get(k);if(set.has(p)&&p!==k){parents.set(k,p);if(!kids.has(p))kids.set(p,[]);kids.get(p).push(k);}else roots.push(k);}
 function walk(root){const stack=[[root,0]];while(stack.length){const [k,d]=stack.pop();if(visited.has(k))continue;visited.add(k);depths.set(k,d);order.push(k);const cs=kids.get(k)||[];for(let i=cs.length-1;i>=0;i--)stack.push([cs[i],d+1]);}}
 roots.forEach(walk);
 // Corrupt cycles have no root. Break one display edge, report it, and leave source untouched.
 for(const k of keys)if(!visited.has(k)){const p=parents.get(k);if(p!==undefined){parents.delete(k);kids.set(p,(kids.get(p)||[]).filter(c=>c!==k));warnings.push(k);}roots.push(k);walk(k);}
 let cursor=0;for(const k of order)if(!(kids.get(k)||[]).length)slots.set(k,cursor++);
 for(let i=order.length-1;i>=0;i--){const k=order[i],cs=kids.get(k)||[];if(cs.length)slots.set(k,(slots.get(cs[0])+slots.get(cs[cs.length-1]))/2);}
 let w=2*pad,h=2*pad;for(const k of keys){const d=depths.get(k),slot=slots.get(k),x=pad+(vertical?slot*(bw+step):d*(bw+gap)),y=pad+(vertical?d*(bh+gap):slot*(bh+step));coords.set(k,{x,y,depth:d});w=Math.max(w,x+bw+pad);h=Math.max(h,y+bh+pad);}
 const edges=[];for(const [k,p] of parents){const a=coords.get(p),b=coords.get(k);if(vertical){const x=a.x+bw/2,y=a.y+bh,tx=b.x+bw/2,ty=b.y,m=(y+ty)/2;edges.push({parent:p,child:k,path:`M${x} ${y} V${m} H${tx} V${ty}`});}else{const x=a.x+bw,y=a.y+bh/2,tx=b.x,ty=b.y+bh/2,m=(x+tx)/2;edges.push({parent:p,child:k,path:`M${x} ${y} H${m} V${ty} H${tx}`});}}
 return {coords,edges,w,h,warnings};
}
return {layoutVisibleTree,finalNfeAudit,DiagramState,resolveNfe,isSequence,prepareNfe,projectNfe,physicalProjection,parseOccurrence,cardinalityProjection,taxAudit,versionLifecycle};
});
