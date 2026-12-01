"""Independent regression for namespace adoption and the monitored NF-e package."""
from test_nfe_xsd_audit_v2334 import package,load,inventory,HEAD,NS,ROOT
from nfe_xsd_audit import file_manifest,choose_monitor,project,compare,coverage
import pytest

SHARED='''<xs:schema xmlns:xs="http://www.w3.org/2001/XMLSchema" elementFormDefault="qualified"><xs:include schemaLocation="nested.xsd"/><xs:complexType name="Shared"><xs:sequence><xs:element name="child" type="Text"/></xs:sequence><xs:attribute name="code" type="Text"/></xs:complexType></xs:schema>'''
NESTED='''<xs:schema xmlns:xs="http://www.w3.org/2001/XMLSchema"><xs:simpleType name="Text"><xs:restriction base="xs:string"/></xs:simpleType></xs:schema>'''
FOREIGN='''<xs:schema xmlns:xs="http://www.w3.org/2001/XMLSchema" xmlns:f="urn:foreign" targetNamespace="urn:foreign" elementFormDefault="qualified"><xs:include schemaLocation="shared.xsd"/><xs:element name="foreign" type="f:Shared"/></xs:schema>'''
ENTRY=HEAD.replace('xmlns:n=', 'xmlns:f="urn:foreign" xmlns:n=')+'''<xs:include schemaLocation="shared.xsd"/><xs:import namespace="urn:foreign" schemaLocation="foreign.xsd"/><xs:element name="NFe"><xs:complexType><xs:sequence><xs:element name="local" type="n:Shared"/><xs:element ref="f:foreign"/></xs:sequence></xs:complexType></xs:element></xs:schema>'''

def test_nested_chameleon_two_contexts():
    raw=package(entry=ENTRY,types=None,extra={'schema/shared.xsd':SHARED,'schema/nested.xsd':NESTED,'schema/foreign.xsd':FOREIGN})
    _,docs=load(raw);paths,_=inventory(docs);manifest=file_manifest(raw,docs)
    for branch,ns in [('local',NS),('foreign','urn:foreign')]:
        item=paths['/NFe/'+branch+'/child'][0];attr=paths['/NFe/'+branch+'/@code'][0]
        assert item['namespacePath'][-1]==(ns,'child')
        assert item['typeEvidence']['namespace']==attr['typeEvidence']['namespace']==ns
        assert item['typeEvidence']['file']=='schema/nested.xsd'
        assert attr['namespacePath'][-1]==('','@code')
    assert {m['effectiveNamespace'] for m in manifest if m['file']=='schema/shared.xsd'}=={NS,'urn:foreign'}
    assert len([m for m in manifest if m['chameleon']])==4

def test_incompatible_namespace_rejected():
    raw=package(entry=ENTRY,types=None,extra={'schema/shared.xsd':SHARED.replace('<xs:schema ','<xs:schema targetNamespace="urn:wrong" '),'schema/nested.xsd':NESTED,'schema/foreign.xsd':FOREIGN})
    with pytest.raises(ValueError,match='namespace incompatível'):load(raw)

def test_real_monitored_package_when_available():
    raw,meta=choose_monitor()
    if raw is None:pytest.skip('Pacote alvo ainda não armazenado')
    _,docs=load(raw);paths,_=inventory(docs);manifest=file_manifest(raw,docs)
    assert any(m['chameleon'] and m['effectiveNamespace']==NS for m in manifest)
    assert paths['/NFe/Signature'][0]['namespacePath'][-1]==('http://www.w3.org/2000/09/xmldsig#','Signature')
    assert '/NFe/infNFe/total/ICMSTot/qBCMonoRet' in paths
    assert '/NFe/infNFe/det/obsItem/obsFisco/@xCampo' in paths
    rows=project(ROOT/'public/data/catalogo_atual.json');results,_=compare(rows,paths);c=coverage(results)
    assert c['compared']==c['eligible'] and c['waiting']==0 and c['matchingPaths']>0
    assert len(results)==len(rows)
