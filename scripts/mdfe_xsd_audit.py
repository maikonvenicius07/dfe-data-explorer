"""Read-only MDF-e audit by independent MOC table and XSD entry.
Pinned monitored package: no fiscal vigency inference or cross-section matching.
"""
from collections import Counter
from pathlib import Path
import hashlib, json, re, zipfile
from lxml import etree
from nfe_xsd_audit import load, inventory
from monitor_xsd import analyze
ROOT=Path(__file__).resolve().parents[1]
NS='http://www.portalfiscal.inf.br/mdfe'
DS='http://www.w3.org/2000/09/xmldsig#'
PACKAGE='ada44b547663203d4014b6ddfc69219551dfe05db822537193a5b038f7b4ecc5'
# Section names are also checked: table number alone is not a stable identifier.
SCOPES={1:('2. Leiaute Geral do MDF-e','mdfe_v3.00.xsd','MDFe'),2:('3. Leiaute do Modal Rodoviário','mdfeModalRodoviario_v3.00.xsd','rodo'),3:('4. Leiaute do Modal Aéreo','mdfeModalAereo_v3.00.xsd','aereo'),4:('5. Leiaute do Modal Ferroviário','mdfeModalFerroviario_v3.00.xsd','ferrov'),5:('6. Leiaute do Modal Aquaviário','mdfeModalAquaviario_v3.00.xsd','aquav')}
PARTIAL='/MDFe/infMDFe/infDoc/infMunDescarga/infCTe'
RULES='https://moc.sped.fazenda.pr.gov.br/MDFe/RegrasDeValidacao.html#'
GUARD=('key','id','tag','parent','sourceTable','sourceSection','sourceRow','sourceLevel','kind','type','occur','officialParent','sourceHierarchyPath','hierarchyIssue','nonXmlMarker')
def guard(n):return [n.get(k) for k in GUARD]
def segment(n):return ('@' if n['kind'] in ('A','ID') else '')+n['tag'].split(':')[-1]
def marker(n):return n.get('nonXmlMarker') or n['tag']=='Sequência XML' or bool(re.fullmatch(r'[-–—\s]+[xX][-–—\s]+',n['tag']))
def occurrence(value):
    m=re.fullmatch(r'\s*(\d+)\s*-\s*(\d+|[nN])\s*',value or '')
    return [m[1],m[2].lower()] if m else None

def build(root=ROOT, catalog=None):
    root=Path(root);catraw=(Path(catalog) if catalog else root/'public/data/mdfe/catalogo_atual.json').read_bytes();cat=json.loads(catraw);meta=cat['metadata'];rows=cat['nodes']; report={'schemaVersion':1,'documentId':'mdfe','catalogSha256':hashlib.sha256(catraw).hexdigest(),'catalogSourceHash':meta.get('sourceHash'),'catalogTechnicalHash':meta.get('technicalHash'),'guardFields':list(GUARD),'package':{'structuralHash':PACKAGE},'status':'pendente','sections':[],'rows':[],'limitations':['Comparação estrutural de snapshot; não certifica vigência, regras fiscais ou XML de instância. A referência fixa deve ser revista quando houver nova NT/pacote.','Modais têm entradas próprias; o wildcard não fornece o caminho de incorporação no envelope. Atributos herdados exigem revisão.','Pacote 3.00b NT 2025.001 v1.03; revisão v1.04 listada no portal, não comparada. Eventos e serviços fora do escopo.']}
    monitor=json.loads((root/'public/data/xsd_monitoramento.json').read_bytes())['families']['mdfe'];p=next((p for p in monitor['packages'].values() if p.get('hash')==PACKAGE),None)
    try:
        raw=(root/'data/xsd_monitor/mdfe'/f'{PACKAGE}.zip').read_bytes()
        if not p or analyze(raw)['hash']!=PACKAGE:raise ValueError('Pacote fixado ausente ou divergente do monitor')
    except (OSError,ValueError,zipfile.BadZipFile,etree.Error) as e:report['error']=str(e);return report
    report['package'].update({k:p.get(k) for k in ('title','url','source','fileCount')}); report['package']['sha256']=hashlib.sha256(raw).hexdigest(); report['monitorCheckedAt']=monitor.get('lastCheckAt')
    for t in sorted({n['sourceTable'] for n in rows}):
        rr=[n for n in rows if n['sourceTable']==t]; scope,entry,rootname=SCOPES.get(t,('','',''));section=rr[0]['sourceSection']; paths={}; warnings=[];err=None
        if not scope or not all(n['sourceSection'].endswith(scope) for n in rr):err='Seção alterada; mapeamento requer revisão'
        elif not entry:err='Entrada específica não disponível no pacote fixado'
        else:
            try:
                file,docs=load(raw,entry_name=entry,namespace=NS,root_name=rootname);paths,warnings=inventory(docs,namespace=NS,root_name=rootname)
            except (ValueError,OSError,KeyError,TypeError,RuntimeError,zipfile.BadZipFile,etree.Error) as e:err=str(e)[:500]
        indexed={n['key']:n for n in rr}; confirmed={}; used=set(); out=[]
        def candidates(path,n):
            expected='' if segment(n).startswith('@') else DS if n['tag'].startswith('ds:') else NS
            return [v for v in paths.get(path,[]) if v['namespacePath'][-1][0]==expected]
        for i,n in enumerate(rr):
            k=n['key'];tag=segment(n); parent=n.get('parent'); r={'key':k,'tag':n['tag'],'table':t,'sourceRow':n['sourceRow'],'kind':n['kind'],'mocOccur':n['occur'],'mocParent':n.get('officialParent'),'originalPath':n.get('sourceHierarchyPath'),'guard':guard(n),'status':'sem-correspondencia','path':None,'parentCorrection':None}
            if marker(n):r['status']='marcador-documental'
            elif err:r['status']='entrada-pendente'
            elif n['tag']=='xs:any' and parent in confirmed and any(w=='Wildcard não enumerado em '+confirmed[parent] for w in warnings):r['status']='wildcard-xsd';r['wildcardParent']=confirmed[parent]
            else:
                # Match only through a proven parent in the same section, or a declared document root.
                path=None; correction=None
                if parent in confirmed:path=confirmed[parent]+'/'+tag
                elif not parent and n['tag']==rootname:path='/'+rootname
                elif t==1 and not parent and not n.get('hierarchyIssue') and n['tag'] in ('infMDFe','infMDFeSupl','ds:Signature'):
                    path='/MDFe/'+tag
                elif t==1 and not parent and n.get('hierarchyIssue')=='Nível aponta para registro não estrutural':
                    # Only the reviewed consecutive sequence under infCTe may be repaired.
                    # The MOC table misspells infNFePrestParcial and labels it E/G.
                    # Rule F36b uses the XSD spelling. Keep the original tag and kind.
                    seq=['Sequência XML','indPrestacaoParcial','infNFePresParcial','chNFe']
                    offset={'indPrestacaoParcial':1,'infNFePresParcial':2,'chNFe':3}.get(n['tag'])
                    if offset is not None and i>=offset and [v['tag'] for v in rr[i-offset:i-offset+4]]==seq:
                        block=rr[i-offset:i-offset+4]; owner=block[0].get('parent')
                        if confirmed.get(owner)==PARTIAL and [str(v.get('sourceLevel')) for v in block]==['4','5','5','6'] and block[2]['kind']=='E' and block[2]['type']=='G':
                            if offset==3:
                                owner=block[2]['key']; target=PARTIAL+'/infNFePrestParcial/chNFe'
                                if confirmed.get(owner)!=PARTIAL+'/infNFePrestParcial':owner=None
                            else:target=PARTIAL+'/'+('infNFePrestParcial' if offset==2 else tag)
                            if owner and len(candidates(target,n))==1:
                                correction,path=owner,target
                                if offset==2:r.update(xmlTag='infNFePrestParcial',nameDifference=True,documentaryEvidence='MOC Regras de Validação F36b: infNFePrestParcial/chNFe',documentarySource='https://moc.sped.fazenda.pr.gov.br/MDFe/RegrasDeValidacao.html')
                if path:
                    matches=candidates(path,n)
                    if len(matches)==1 and path not in used:
                        e=matches[0]; r.update(status='correspondente',path=path,evidence=e,parentCorrection=correction,xpath='/'+'/'.join(('mdfe:' if ns==NS else 'ds:' if ns==DS else '')+seg for ns,seg in e['namespacePath']));confirmed[k]=path;used.add(path)
                        moc=occurrence(n['occur']);xsd=[e['minOccurs'],e['maxOccurs']];r['cardinalityStatus']='local-divergente' if moc and moc!=xsd and not(moc[1]=='n' and xsd[1]=='unbounded' and moc[0]==xsd[0]) else 'local-correspondente' if moc else 'nao-comparavel'
                    elif matches:r['status']='ambigua'
                if r['status']!='correspondente':
                    # Candidate names are diagnostic only, never proof of parent or identity.
                    r['candidates']=[p for p in paths if p.rsplit('/',1)[-1]==tag and candidates(p,n)]
            out.append(r)
        report['rows'].extend(out);report['sections'].append({'table':t,'section':section,'entry':entry,'root':rootname,'error':err,'warnings':warnings,'inventoryPaths':len(paths),'unrepresentedPaths':sorted(set(paths)-used),'counts':dict(Counter(r['status'] for r in out))})
    report['status']='comparacao-executada' if any(not s['error'] for s in report['sections']) else 'pendente';report['counts']=dict(Counter(r['status'] for r in report['rows']));report['corrections']=sum(bool(r['parentCorrection']) for r in report['rows']);report['nameDifferences']=sum(bool(r.get('nameDifference')) for r in report['rows']);report['localCardinalityDifferences']=sum(r.get('cardinalityStatus')=='local-divergente' for r in report['rows']);return report

if __name__=='__main__':print(json.dumps(build(),ensure_ascii=False,indent=2))
