import hashlib,io,zipfile
from unittest.mock import patch,MagicMock
from test_nfe_xsd_audit_v2334 import package,load,inventory,compare,project,ROOT
from nfe_xsd_audit import waiting_rows,coverage,file_manifest
from monitor_xsd import session_fetcher
from urllib.request import HTTPCookieProcessor
import pytest

def test_waiting_coverage_is_not_validation():
    rows=project(ROOT/'public/data/catalogo_atual.json'); result=waiting_rows(rows); c=coverage(result)
    assert c['projected']==len(rows) >= 1000
    assert c['eligible']==c['waiting'] and c['compared']==c['matchingPaths']==0
    assert c['documentaryMarkers']>0 and len({r['key'] for r in result})==len(rows)

def test_candidate_evidence_and_coverage():
    _,docs=load(package()); paths,_=inventory(docs)
    rows=[{'key':'a','tag':'pFCP','xpath':None},{'key':'b','tag':'CPF','xpath':'/NFe/infNFe/CPF'}, {'key':'c','tag':'CPF','xpath':'/NFe/infNFe/CPF','variantCode':'anterior'},{'key':'d','tag':'-x-','sequenceMarker':True}]
    result,_=compare(rows,paths); c=coverage(result)
    assert c['eligible']==3 and c['compared']==3 and c['matchingPaths']==1 and c['variantPending']==1
    assert len(result[0]['candidateEvidence'])==2 and result[2]['pathPresent'] is True
    assert all(x['declarations'][0]['line']>0 for x in result[0]['candidateEvidence'])

def test_manifest_records_exact_bytes():
    raw=package();_,docs=load(raw);manifest=file_manifest(raw,docs)
    with zipfile.ZipFile(io.BytesIO(raw)) as z:
        assert len(manifest)==2
        for r in manifest:
            assert r['sha256']==hashlib.sha256(z.read(r['file'])).hexdigest()
            assert r['bytes']==len(z.read(r['file']))

def test_session_reuses_cookie_processor_and_rejects_nonofficial_host():
    with patch('monitor_xsd.build_opener') as build:
        response=MagicMock();response.geturl.return_value='https://www.nfe.fazenda.gov.br/portal/listaConteudo.aspx';response.read.return_value=b'abc'
        build.return_value.open.return_value.__enter__.return_value=response
        get=session_fetcher();assert any(isinstance(x,HTTPCookieProcessor) for x in build.call_args.args)
        assert get(response.geturl.return_value)==b'abc';assert get(response.geturl.return_value)==b'abc'
        assert build.call_count==1 and build.return_value.open.call_count==2
        with pytest.raises(ValueError): get('https://example.org/a.zip')
        response.geturl.return_value='https://example.org/a.zip'
        with pytest.raises(ValueError): get('https://www.nfe.fazenda.gov.br/a.zip')
