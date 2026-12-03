from test_nfe_xsd_audit_v2334 import HEAD, package, load, inventory, compare
from nfe_xsd_context import build_context, occurrence, parent_evidence
from nfe_xsd_audit import choose_monitor, project, ROOT


def test_particle_envelope_is_per_parent_and_choice_is_conditional():
    types=HEAD+'''<xs:complexType name="T"><xs:sequence><xs:element name="item" maxOccurs="990"><xs:complexType><xs:sequence><xs:group ref="n:G" minOccurs="0" maxOccurs="3"/><xs:choice maxOccurs="2"><xs:element name="a" type="xs:string"/><xs:element name="b" type="xs:string"/></xs:choice><xs:choice><xs:element name="single" type="xs:string"/></xs:choice></xs:sequence><xs:attribute name="id" use="required" type="xs:string"/></xs:complexType></xs:element></xs:sequence></xs:complexType><xs:group name="G"><xs:sequence><xs:element name="x" type="xs:string" minOccurs="1" maxOccurs="2"/><xs:element name="y" type="xs:string" maxOccurs="unbounded"/></xs:sequence></xs:group></xs:schema>'''
    _,docs=load(package(types=types)); paths,_=inventory(docs)
    def ev(tag):return occurrence(paths['/NFe/item/'+tag][0])
    assert ev('x')['local']==['1','2'] and ev('x')['envelopePerParent']==['0','6']
    assert ev('y')['envelopePerParent']==['0','unbounded']
    assert ev('a')['envelopePerParent']==['0','2'] and ev('a')['minIfBranchesChosen']=='1'
    assert ev('single')['envelopePerParent']==['1','1']
    assert ev('@id')['envelopePerParent']==['1','1']
    assert occurrence(paths['/NFe/item'][0])['envelopePerParent']==['1','990']


def test_marker_chain_and_invalid_parent_evidence():
    _,docs=load(package()); paths,_=inventory(docs)
    rows=[{'key':'root','tag':'NFe','xpath':'/NFe','occur':'1-1'},
          {'key':'inf','tag':'infNFe','xpath':'/NFe/infNFe','parentKey':'root'},
          {'key':'marker','tag':'-x-','sequenceMarker':True,'parentKey':'inf'},
          {'key':'c','tag':'CPF','xpath':'/NFe/infNFe/CPF','parentKey':'marker','kind':'CE','occur':'1-1'},
          {'key':'wrong','tag':'CNPJ','xpath':'/NFe/infNFe/CNPJ','parentKey':'root'},
          {'key':'absent','tag':'CNPJ','xpath':'/NFe/infNFe/CNPJ','parentKey':'missing'},
          {'key':'cyclic','tag':'CNPJ','xpath':'/NFe/infNFe/CNPJ','parentKey':'cyclic'},
          {'key':'variant','tag':'CPF','xpath':'/NFe/infNFe/CPF','parentKey':'inf','variantCode':'future'}]
    results,_=compare(rows,paths); review=build_context(results,paths); by={r['key']:r for r in review['rows']}
    assert by['c']['hierarchy']['status']=='via-marcador' and by['c']['hierarchy']['markers']==['marker']
    assert by['c']['occurrenceStatus']=='escolha-revisar'
    assert by['wrong']['hierarchy']['status']=='pai-divergente'
    assert by['absent']['hierarchy']['status']=='pai-ausente'
    assert by['cyclic']['hierarchy']['status']=='ciclo'
    assert by['variant']['evidence'] is None and by['variant']['occurrenceStatus']=='declaracao-pendente'
    results_by={r['key']:r for r in results};paths['/NFe/infNFe/CPF'][0]['namespacePath']=[('other','NFe'),('other','infNFe'),('other','CPF')]
    assert parent_evidence(results_by['c'],results_by,paths)['status']=='namespace-divergente'


def test_real_context_coverage_and_repeated_ids():
    raw,_=choose_monitor();_,docs=load(raw);paths,_=inventory(docs);results,_=compare(project(ROOT/'public/data/catalogo_atual.json'),paths);review=build_context(results,paths)
    rows=review['rows']; assert len(rows)==sum(r['status']!='marcador-documental' for r in results)==len({r['key'] for r in rows})
    assert sum(review['hierarchyCounts'].values())==sum(review['occurrenceCounts'].values())==len(rows)
    assert not review['certified'] and review['automaticChanges']==0
    assert all(r['decision']=='pendente' for r in rows)
    assert all(r['evidence'] is None for r in rows if r['status']!='caminho-correspondente')
    assert all(r['hierarchy']['actual']==r['hierarchy']['expected'] for r in rows if r['hierarchy']['status'] in ('pai-direto','via-marcador'))
    if any(r['id']=='B28' for r in rows):
        row=next(r for r in rows if r['id']=='B28');assert row['hierarchy']['status']=='via-marcador';assert row['evidence']['local']==['1','1'];assert row['evidence']['envelopePerParent']==['0','1']


def test_print_version_guard_matches_release():
    version=(ROOT/'VERSION').read_text().strip().split('-')[0]
    app=(ROOT/'public/app.js').read_text()
    assert f"dataset.appVersion!=='{version}'" in app
    assert f"DfePdfExport.version!=='{version}'" in app
    release=(ROOT/'VERSION').read_text().strip()
    assert f"DF-e Data Explorer · V{release}'" in app
    assert f"DfePdfExport.releaseVersion!=='{release}'" in app
