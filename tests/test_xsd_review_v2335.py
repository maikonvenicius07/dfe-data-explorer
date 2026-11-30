from test_nfe_xsd_audit_v2334 import package, load, inventory, compare, project, ROOT
from nfe_xsd_audit import review_queue, monitor_diagnostic

def test_review_waiting_real_catalog():
    rows=project(ROOT/'public/data/catalogo_atual.json')
    q=review_queue(rows)
    assert q and all(x['status']=='aguardando-pacote' and not x['candidates'] for x in q)
    assert len({x['key'] for x in q})==len(q)

def test_review_keeps_ambiguous_candidates_and_evidence():
    _,docs=load(package());paths,_=inventory(docs)
    rows=[{'key':'a','id':'R','tag':'pFCP','xpath':None,'hierarchyIssue':'pai pendente'}]
    results,_=compare(rows,paths);q=review_queue(rows,results,paths)
    assert q[0]['status']=='vinculo-moc-pendente' and len(q[0]['candidates'])==2
    assert all(c['declarations'][0]['file']=='schema/types.xsd' for c in q[0]['candidates'])
    assert rows[0]['xpath'] is None

def test_monitor_diagnostic():
    d=monitor_diagnostic();assert 'status' in d
    if d['status']!='indisponivel': assert d['storedPackages']>=0 and d['directLinks']>=0

def test_audit_workflow_isolated():
    s=(ROOT/'.github/workflows/auditar_xsd_nfe.yml').read_text()
    assert 'monitor_documents.py' not in s and 'monitor_xsd.py' not in s
    assert 'git add public/data/auditoria_xsd_nfe.json' in s and 'git push origin HEAD:main' in s
    assert "steps.audit.outputs.code != '0'" in s
