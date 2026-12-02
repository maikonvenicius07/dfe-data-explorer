"""Deterministic synchronization evidence for a publication; never changes fiscal data."""
import hashlib,json,zipfile
from pathlib import Path
from catalog_core import atomic_json
from monitor_documents import DOCUMENTS,path_for
from monitor_xsd import FAMILIES
ROOT=Path(__file__).resolve().parents[1]
NAME='data/saude_monitoramento.json'
INPUTS=('data/monitoramento.json','data/xsd_monitoramento.json','data/catalogo_atual.json','data/auditoria_xsd_nfe.json')
def sha(raw):return hashlib.sha256(raw).hexdigest()
def build(root=ROOT):
    public=root/'public'; raw={p:(public/p).read_bytes() for p in INPUTS if (public/p).is_file()}
    moc,xsd,cat,audit=[json.loads(raw[p]) if p in raw else {} for p in INPUTS]
    if moc.get('schemaVersion')!=1 or set(moc.get('documents',{}))!=set(DOCUMENTS):raise ValueError('Monitor MOC incompleto')
    if xsd.get('schemaVersion')!=1 or set(xsd.get('families',{}))!=set(FAMILIES):raise ValueError('Monitor XSD incompleto')
    documents={}
    for key,e in moc['documents'].items():
        current=json.loads(path_for(root,key).read_bytes());meta=current.get('metadata',{})
        if not current.get('nodes') or meta.get('documentId',key)!=key or e.get('rows')!=len(current['nodes']):raise ValueError('Catálogo/monitor incompatível: '+key)
        documents[key]={k:e.get(k) for k in ('label','status','lastCheckAt','lastSuccessAt','rows','error')}
    families={k:{**{field:e.get(field) for field in ('label','status','lastCheckAt','lastSuccessAt','lastPackageCheckAt','listedThisCheck','directLinks','packagesChecked')},'storedPackages':len(e.get('packages',{})),'errors':e.get('errors',[])} for k,e in xsd['families'].items()}
    issues=[];package=audit.get('package') or {};nfe=xsd['families']['nfe'];expected=None
    if not audit:issues.append('diagnostico-ausente')
    else:
        if audit.get('catalogSha256')!=sha(raw[INPUTS[2]]) or audit.get('catalogSourceHash')!=cat.get('metadata',{}).get('sourceHash'):issues.append('catalogo-divergente')
        if audit.get('monitor',{}).get('lastCheckAt')!=nfe.get('lastCheckAt'):issues.append('rodada-xsd-divergente')
        if audit.get('status')=='comparacao-executada':
            try:
                if package.get('provenance')=='manual':
                    path=root/'data/xsd_manual/nfe/010h_v1.03.zip'
                    expected=sha(path.read_bytes())
                else:
                    # Reuse the same compatibility rule as the auditor, with an explicit root.
                    from nfe_xsd_audit import choose_monitor
                    content,_=choose_monitor(root)
                    expected=sha(content) if content else None
                if not expected or expected!=package.get('sha256'):issues.append('pacote-divergente-ou-ausente')
            except (OSError,ValueError,KeyError,TypeError,zipfile.BadZipFile):issues.append('pacote-divergente-ou-ausente')
    status='desatualizado' if issues else ('comparacao-executada' if audit.get('status')=='comparacao-executada' else 'nao-concluido')
    return {'schemaVersion':1,'version':(root/'VERSION').read_text().strip(),'inputs':{p:sha(b) for p,b in raw.items()},'mocCheckedAt':moc.get('checkedAt'),'xsdCheckedAt':xsd.get('checkedAt'),'documents':documents,'families':families,'audit':{'status':status,'issues':issues,'reportedStatus':audit.get('status'),'catalogSourceHash':audit.get('catalogSourceHash'),'packageSha256':package.get('sha256'),'expectedPackageSha256':expected,'monitorCheckedAt':audit.get('monitor',{}).get('lastCheckAt'),'provenance':package.get('provenance')}}
def verify_public(public, health):
    if health.get('schemaVersion')!=1 or set(health.get('inputs',{})) not in (set(INPUTS),set(INPUTS[:-1])):raise ValueError('Manifesto de sincronização inválido')
    if (public/INPUTS[-1]).is_file() != (INPUTS[-1] in health['inputs']):raise ValueError('Presença do diagnóstico diverge do manifesto')
    for p,h in health['inputs'].items():
        if sha((public/p).read_bytes())!=h:raise ValueError('Manifesto desatualizado: '+p)
if __name__=='__main__':
    report=build();atomic_json(ROOT/'public'/NAME,report);print('Saúde do monitoramento:',report['audit']['status'],report['audit']['issues'])
