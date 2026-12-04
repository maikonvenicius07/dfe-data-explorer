from pathlib import Path
import sys,json,hashlib
from collections import Counter
R=Path(__file__).resolve().parents[1];sys.path.insert(0,str(R/'scripts'))
from mdfe_xsd_audit import build,PACKAGE,NS,DS,PARTIAL
from release_gate import embedded

REF='6397e36096f1e51591fa50c9163a33689af19707f0afed1f9fafac7b476cccd5'
def test_mdfe_snapshot():
    path=R/'public/data/mdfe/catalogo_atual.json';raw=path.read_bytes();c=json.loads(raw);a=build(R)
    assert a['catalogSha256']==hashlib.sha256(raw).hexdigest() and a['package']['structuralHash']==PACKAGE
    if not a['rows']:
        assert a['status']=='pendente' and a.get('error');return
    assert len(a['rows'])==len(c['nodes']) and {r['key'] for r in a['rows']}=={n['key'] for n in c['nodes']}
    assert Counter(r['status'] for r in a['rows'])==a['counts']
    by={r['key']:r for r in a['rows']}
    for r in a['rows']:
        if r['status']=='correspondente':
            e=r['evidence'];assert e['line']>0 and e['file'] and e['namespacePath'][-1][0] in ('',NS,DS)
            if r['parentCorrection']:
                p=by[r['parentCorrection']];assert p['table']==r['table'] and p['path']==r['path'].rsplit('/',1)[0]
        else:assert not r['path'] and not r['parentCorrection']
    for s in a['sections']:
        paths=[r['path'] for r in a['rows'] if r['table']==s['table'] and r['path']];assert len(paths)==len(set(paths))
    assert path.read_bytes()==raw
    if c['metadata']['sourceHash']==REF and a['status']=='comparacao-executada':
        assert a['counts']=={'correspondente':320,'wildcard-xsd':1,'marcador-documental':4}
        assert a['corrections']==3 and a['nameDifferences']==1 and a['localCardinalityDifferences']==0
        assert sum(s['inventoryPaths'] for s in a['sections'])==345
        assert all(not s['error'] for s in a['sections'])
        r=next(r for r in a['rows'] if r['tag']=='infNFePresParcial');assert r['path']==PARTIAL+'/infNFePrestParcial' and r['xmlTag']=='infNFePrestParcial' and r['documentaryEvidence']
        assert any(r['tag']=='chNFe' and r['path']==PARTIAL+'/infNFePrestParcial/chNFe' and r['parentCorrection'] for r in a['rows'])
        assert any(r['tag']=='ds:Signature' and r['xpath']=='/mdfe:MDFe/ds:Signature' for r in a['rows'])
        assert sum(r['kind'] in ('CG','CE') and any(p['kind']=='choice' for p in r.get('evidence',{}).get('particles',[])) for r in a['rows'])==24

def test_no_guess_on_changed_sequence(tmp_path):
    path=R/'public/data/mdfe/catalogo_atual.json';c=json.loads(path.read_bytes());row=next((n for n in c['nodes'] if n['tag']=='infNFePresParcial'),None)
    if not row:return
    row['sourceLevel']='9';p=tmp_path/'altered.json';p.write_text(json.dumps(c));a=build(R,p)
    if a['status']=='comparacao-executada':
        assert not next(r for r in a['rows'] if r['key']==row['key'])['parentCorrection']
        assert not any(r.get('nameDifference') for r in a['rows'])

def test_mdfe_embedded():
    a=embedded((R/'public/index.html').read_text(),'mdfeAuditSeed');assert a==embedded((R/'public/EXPLORADOR_OFFLINE_COMPLETO.html').read_text(),'mdfeAuditSeed')
    assert a['catalogSha256']==hashlib.sha256((R/'public/data/mdfe/catalogo_atual.json').read_bytes()).hexdigest()
