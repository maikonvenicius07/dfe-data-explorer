import json, sys
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
sys.path.insert(0,str(ROOT/'scripts'))
from nfe_xsd_audit import choose_monitor,load,inventory,project,compare
from nfe_xsd_review import build_review


def test_real_package_triage():
    raw,_=choose_monitor(); _,docs=load(raw); paths,_=inventory(docs)
    rows=project(ROOT/'public/data/catalogo_atual.json'); results,extra=compare(rows,paths)
    review=build_review(results,paths,extra)
    assert len({x['key'] for x in review['cases']})==len(review['cases'])
    assert sum(review['counts'].values())==len(review['cases'])
    assert sum(review['unmatchedCounts'].values())==len(extra)
    assert all(x['decision']=='pendente' and not x['automaticChange'] for x in review['cases'])
    assert not review['certified'] and review['automaticChanges']==0
    assert {x['path'] for x in review['unmatched']}==set(extra)
    # This version's actual archived package, not a hardcoded count for future snapshots.
    ipi=[x for x in review['cases'] if x['id']=='O01' and x['status']=='caminho-ambiguo']
    if ipi: assert ipi[0]['category']=='declaracoes-distintas'
    n26=[x for x in review['cases'] if x['id']=='N26b' and x['status']=='vinculo-moc-pendente']
    if n26: assert any('pai-correspondente' in c['signals'] and '/ICMSST/' in c['path'] for c in n26[0]['candidateEvidence'])
    total='/NFe/infNFe/total/ICMSTot/qBCMonoRet'
    if total in extra: assert next(x for x in review['unmatched'] if x['path']==total)['category']=='somente-nome-moc'
    for x in review['cases']:
        for c in x['candidateEvidence']:
            assert c['declarations']==paths[c['path']]


def test_multiple_declarations_and_name_only_do_not_certify():
    def d(line):return {'file':'schema.xsd','line':line,'namespacePath':[['n','NFe'],['n','X']],'minOccurs':'0','maxOccurs':'1','context':['choice:1-1']}
    paths={'/NFe/X':[d(1),d(1)],'/NFe/Y/X':[d(2)],'/NFe/Z':[d(3)]}
    rows=[{'key':'a','tag':'X','xpath':'/NFe/X','status':'caminho-ambiguo','candidates':['/NFe/X','/NFe/Y/X']}, {'key':'b','tag':'Z','status':'vinculo-moc-pendente','candidates':['/NFe/Z']}]
    r=build_review(rows,paths,list(paths)); assert [x['category'] for x in r['cases']]==['declaracao-reutilizada','candidato-unico-nome']
    assert r['unmatchedCounts']=={'candidato-contextual-moc':1,'somente-nome-moc':2}
    assert r['automaticChanges']==0
