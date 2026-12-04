"""Read-only CT-e model 57 audit by independent MOC table and XSD entry.
Pinned monitored package: no fiscal vigency inference or cross-section matching.
"""
from collections import Counter
from pathlib import Path
import hashlib, json, re, zipfile
from lxml import etree
from nfe_xsd_audit import load, inventory
from monitor_xsd import analyze
ROOT=Path(__file__).resolve().parents[1]
NS='http://www.portalfiscal.inf.br/cte'
DS='http://www.w3.org/2000/09/xmldsig#'
PACKAGE='0e3d687c20719fbaa67595157abd4943aa7b2682f0d086e1184d075893c945af'
# Section names are also checked: table number alone is not a stable identifier.
SCOPES={1:('2. CT-e de Transporte de Carga — Modelo 57','cte_v4.00.xsd','CTe'),2:('2.1. CT-e Simplificado — Modelo 57','cteSimp_v4.00.xsd','CTeSimp'),3:('2.2. Evento de Apropriação do Crédito Presumido — Modelo 57','evApropriaCredPres_v4.00.xsd','evApropriaCredPres'),4:('2.2.1. Evento de Solicitação Estorno do Evento de Apropriação de Crédito Presumido — Modelo 57',None,None),5:('2.3. Evento de Tributação do Simples Nacional','evTributacaoSN_v1.00.xsd','evTributacaoSN'),6:('2.4. Evento de Cancelamento da Tributação do Simples Nacional','evCancTributacaoSN_v1.00.xsd','evCancTribSN'),7:('3.1. Modal Rodoviário','cteModalRodoviario_v4.00.xsd','rodo'),8:('3.2. Modal Aéreo','cteModalAereo_v4.00.xsd','aereo'),9:('3.3. Modal Ferroviário','cteModalFerroviario_v4.00.xsd','ferrov'),10:('3.4. Modal Aquaviário','cteModalAquaviario_v4.00.xsd','aquav'),11:('3.5. Modal Dutoviário','cteModalDutoviario_v4.00.xsd','duto'),12:('3.6. Multimodal','cteMultiModal_v4.00.xsd','multimodal')}
GUARD=('key','id','tag','parent','sourceTable','sourceSection','sourceRow','sourceLevel','kind','occur','officialParent','sourceHierarchyPath','hierarchyIssue','nonXmlMarker')
def guard(n):return [n.get(k) for k in GUARD]
def segment(n):return ('@' if n['kind'] in ('A','ID') else '')+n['tag'].split(':')[-1]
def marker(n):return n.get('nonXmlMarker') or bool(re.fullmatch(r'[-–—\s]+[xX][-–—\s]+',n['tag']))
def occurrence(value):
    m=re.fullmatch(r'\s*(\d+)\s*-\s*(\d+|[nN])\s*',value or '')
    return [m[1],m[2].lower()] if m else None

def build(root=ROOT, catalog=None):
    root=Path(root);catraw=(Path(catalog) if catalog else root/'public/data/cte/catalogo_atual.json').read_bytes();cat=json.loads(catraw);meta=cat['metadata'];rows=cat['nodes']; report={'schemaVersion':1,'documentId':'cte','catalogSha256':hashlib.sha256(catraw).hexdigest(),'catalogSourceHash':meta.get('sourceHash'),'catalogTechnicalHash':meta.get('technicalHash'),'guardFields':list(GUARD),'package':{'structuralHash':PACKAGE},'status':'pendente','sections':[],'rows':[],'limitations':['Comparação estrutural de snapshot; não certifica vigência, regras fiscais ou XML de instância. A referência fixa deve ser revista quando houver nova NT/pacote.','Modais e eventos têm entradas próprias; wildcard e atributos herdados exigem revisão.','CT-e OS e GTV-e não integram esta auditoria.']}
    monitor=json.loads((root/'public/data/xsd_monitoramento.json').read_bytes())['families']['cte'];p=next((p for p in monitor['packages'].values() if p.get('hash')==PACKAGE),None)
    try:
        raw=(root/'data/xsd_monitor/cte'/f'{PACKAGE}.zip').read_bytes()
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
        for n in rr:
            k=n['key'];tag=segment(n); parent=n.get('parent'); r={'key':k,'tag':n['tag'],'table':t,'sourceRow':n['sourceRow'],'kind':n['kind'],'mocOccur':n['occur'],'mocParent':n.get('officialParent'),'originalPath':n.get('sourceHierarchyPath'),'guard':guard(n),'status':'sem-correspondencia','path':None,'parentCorrection':None}
            if marker(n):r['status']='marcador-documental'
            elif err:r['status']='entrada-pendente'
            elif n['tag']=='xs:any' and parent in confirmed and any(w=='Wildcard não enumerado em '+confirmed[parent] for w in warnings):r['status']='wildcard-xsd';r['wildcardParent']=confirmed[parent]
            else:
                # Match only through a proven parent in the same section, or a declared document root.
                path=None; correction=None
                if parent in confirmed:path=confirmed[parent]+'/'+tag
                elif not parent and n['tag']==rootname:path='/'+rootname
                elif t in (1,2) and not parent and n.get('officialParent')=='Raiz':path='/'+rootname+'/'+tag
                elif not parent and n.get('hierarchyIssue'):
                    opts=[(pk,pp+'/'+tag) for pk,pp in confirmed.items() if indexed[pk]['tag']==n.get('officialParent') and len(candidates(pp+'/'+tag,n))==1]
                    # Documented MOC inconsistency: vPrestLiq is a sibling of vPrest in det, not its child.
                    if t==2 and n['tag']=='vPrestLiq' and n.get('officialParent')=='vPrest':
                        opts=[(pk,pp+'/'+tag) for pk,pp in confirmed.items() if pp=='/CTeSimp/infCte/det' and len(candidates(pp+'/'+tag,n))==1 and any(indexed[v]['tag']=='vPrest' and vp==pp+'/vPrest' for v,vp in confirmed.items())]
                    if len(opts)==1:correction,path=opts[0]
                    elif len(opts)>1:r['status']='ambigua'
                if path:
                    matches=candidates(path,n)
                    if len(matches)==1 and path not in used:
                        e=matches[0]; r.update(status='correspondente',path=path,evidence=e,parentCorrection=correction,xpath='/'+'/'.join(('cte:' if ns==NS else 'ds:' if ns==DS else '')+seg for ns,seg in e['namespacePath']));confirmed[k]=path;used.add(path)
                        moc=occurrence(n['occur']);xsd=[e['minOccurs'],e['maxOccurs']];r['cardinalityStatus']='local-divergente' if moc and moc!=xsd and not(moc[1]=='n' and xsd[1]=='unbounded' and moc[0]==xsd[0]) else 'local-correspondente' if moc else 'nao-comparavel'
                    elif matches:r['status']='ambigua'
                if r['status']!='correspondente':
                    # Candidate names are diagnostic only, never proof of parent or identity.
                    r['candidates']=[p for p in paths if p.rsplit('/',1)[-1]==tag and candidates(p,n)]
            out.append(r)
        report['rows'].extend(out);report['sections'].append({'table':t,'section':section,'entry':entry,'root':rootname,'error':err,'warnings':warnings+(['Raiz documental evTribSN diverge de evTributacaoSN; não foi aplicada equivalência automática.'] if t==5 and rootname=='evTributacaoSN' and any(n['tag']=='evTribSN' for n in rr) else []),'inventoryPaths':len(paths),'unrepresentedPaths':sorted(set(paths)-used),'counts':dict(Counter(r['status'] for r in out))})
    report['status']='comparacao-executada' if any(not s['error'] for s in report['sections']) else 'pendente';report['counts']=dict(Counter(r['status'] for r in report['rows']));report['corrections']=sum(bool(r['parentCorrection']) for r in report['rows']);report['localCardinalityDifferences']=sum(r.get('cardinalityStatus')=='local-divergente' for r in report['rows']);return report

if __name__=='__main__':print(json.dumps(build(),ensure_ascii=False,indent=2))
