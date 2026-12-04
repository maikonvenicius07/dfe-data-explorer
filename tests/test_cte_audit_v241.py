from pathlib import Path
import hashlib,json,sys
from collections import Counter
R=Path(__file__).resolve().parents[1]
sys.path.insert(0,str(R/'scripts'))
from cte_xsd_audit import build, PACKAGE, NS, DS, occurrence
from release_gate import embedded

def test_cte_audit_snapshot():
    a=build(R); raw=(R/'public/data/cte/catalogo_atual.json').read_bytes(); c=json.loads(raw)
    assert a['catalogSha256']==hashlib.sha256(raw).hexdigest()
    assert a['package']['structuralHash']==PACKAGE
    if a['status']=='pendente' and not a['rows']:
        assert a.get('error');return
    assert a['status'] in ('comparacao-executada','pendente')
    assert len(a['rows'])==len(c['nodes']) and {r['key'] for r in a['rows']}=={n['key'] for n in c['nodes']}
    assert Counter(r['status'] for r in a['rows'])==a['counts']
    by={r['key']:r for r in a['rows']}
    for r in a['rows']:
        if r['status']=='correspondente':
            assert r['path'] and r['evidence']['file'] and r['evidence']['line']>0
            assert r['evidence']['namespacePath'][-1][0] in ('',NS,DS)
            if r['parentCorrection']:
                p=by[r['parentCorrection']];assert p['table']==r['table'] and p['status']=='correspondente' and r['path'].rsplit('/',1)[0]==p['path']
        else:assert not r['parentCorrection'] and not r['path']
    for sec in a['sections']:
        pp=[r['path'] for r in a['rows'] if r['table']==sec['table'] and r['path']];assert len(pp)==len(set(pp))
    assert (R/'public/data/cte/catalogo_atual.json').read_bytes()==raw

def test_reference_cases_and_offline():
    a=embedded((R/'public/index.html').read_text(),'cteAuditSeed')
    assert a==embedded((R/'public/EXPLORADOR_OFFLINE_COMPLETO.html').read_text(),'cteAuditSeed')
    # Freeze the reviewed case independently of future automatic updates.
    snapshot=R/'data/documents/cte/snapshots/68bc9a191d40270fde0de4c66d63350008ce47e28d728613d17ccefa61c5fc93.json'
    a=build(R,snapshot)
    if a['status']=='comparacao-executada':
        assert a['counts']=={'correspondente':944,'marcador-documental':13,'wildcard-xsd':2,'entrada-pendente':7,'sem-correspondencia':20}
        assert a['corrections']==17 and a['localCardinalityDifferences']==6
        r=next(r for r in a['rows'] if r['table']==2 and r['tag']=='vPrestLiq');assert r['path']=='/CTeSimp/infCte/det/vPrestLiq' and r['parentCorrection']
        sig=[r for r in a['rows'] if r['tag']=='ds:Signature'];assert len(sig)==2 and all(r['xpath'].endswith('/ds:Signature') for r in sig)
        assert all(r['status']=='entrada-pendente' for r in a['rows'] if r['table']==4)
        assert sum(r['kind'] in ('CG','CE') and any(p['kind']=='choice' for p in r.get('evidence',{}).get('particles',[])) for r in a['rows'])==58
    assert occurrence('0 - 99')==['0','99'] and occurrence('1-n')==['1','n']
