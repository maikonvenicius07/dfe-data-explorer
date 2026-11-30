import io,sys,zipfile
from pathlib import Path
import pytest
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'scripts'))
from nfe_xsd_audit import load,inventory,compare,project,ROOT
NS='http://www.portalfiscal.inf.br/nfe'
HEAD=f'<xs:schema xmlns:xs="http://www.w3.org/2001/XMLSchema" xmlns:n="{NS}" targetNamespace="{NS}" elementFormDefault="qualified">'
ENTRY=HEAD+'<xs:include schemaLocation="types.xsd"/><xs:element name="NFe" type="n:T"/></xs:schema>'
TYPES=HEAD+'''<xs:complexType name="T"><xs:sequence><xs:element name="infNFe"><xs:complexType><xs:sequence><xs:element name="ICMS00" type="n:Tax"/><xs:element name="ICMS20" type="n:Tax"/><xs:choice><xs:element name="CNPJ" type="xs:string"/><xs:element name="CPF" type="xs:string"/></xs:choice></xs:sequence><xs:attribute name="versao" type="xs:string" use="required"/></xs:complexType></xs:element></xs:sequence></xs:complexType><xs:complexType name="Tax"><xs:group ref="n:G"/></xs:complexType><xs:group name="G"><xs:sequence><xs:element name="pFCP" type="xs:decimal" minOccurs="0"/></xs:sequence></xs:group></xs:schema>'''
def package(entry=ENTRY,types=TYPES,extra=None):
    b=io.BytesIO()
    with zipfile.ZipFile(b,'w') as z:
        z.writestr('schema/nfe_v4.00.xsd',entry)
        if types is not None:z.writestr('schema/types.xsd',types)
        for name,content in (extra or {}).items():z.writestr(name,content)
    return b.getvalue()
def test_paths_and_cardinality():
    _,docs=load(package()); paths,w=inventory(docs)
    assert '/NFe/infNFe/ICMS00/pFCP' in paths and '/NFe/infNFe/ICMS20/pFCP' in paths
    assert paths['/NFe/infNFe/@versao'][0]['namespacePath'][-1]==('', '@versao')
    rows=[{'key':'a','id':'1','tag':'pFCP','xpath':'/NFe/infNFe/ICMS00/pFCP','occur':'0-1'},{'key':'b','tag':'CPF','xpath':'/NFe/infNFe/CPF','occur':'1-1'},{'key':'c','tag':'versao','kind':'A','xpath':'/NFe/infNFe/@versao','occur':'1-1'},{'key':'d','tag':'pFCP','xpath':None},{'key':'e','tag':'-x-','sequenceMarker':True},{'key':'f','tag':'CPF','xpath':'/NFe/CPF'},{'key':'g','tag':'zzz','xpath':'/NFe/zzz'}]
    out,extra=compare(rows,paths);assert [x['status'] for x in out]==['caminho-correspondente']*3+['vinculo-moc-pendente','marcador-documental','caminho-divergente','nao-localizado-no-pacote'];assert out[1]['cardinality']=='revisao-contextual';assert out[2]['cardinality']=='local-igual';assert len(out[3]['candidates'])==2
    assert '/NFe/infNFe/ICMS20/pFCP' in extra
@pytest.mark.parametrize('raw',[package(types=None),package(entry=ENTRY.replace('types.xsd','https://example.com/types.xsd')),package(extra={'other/nfe_v4.00.xsd':ENTRY}),package(entry=ENTRY.replace('name="NFe"','name="wrong"')),package(types=TYPES.replace('name="Tax"','name="Broken"'))])
def test_reject_incomplete_or_ambiguous(raw):
    with pytest.raises((ValueError,Exception)):load(raw)
def test_real_catalog_projection():
    rows=project(ROOT/'public/data/catalogo_atual.json');assert len(rows)>=1000
    assert any(r.get('hierarchyIssue') for r in rows)
