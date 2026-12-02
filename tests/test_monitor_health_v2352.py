from pathlib import Path
import sys,json,shutil,hashlib
import pytest
R=Path(__file__).resolve().parents[1];sys.path.insert(0,str(R/'scripts'))
from monitor_health import build,verify_public,NAME
from monitor_xsd import initial,monitor_family,extract_publications,sources,allowed

@pytest.fixture
def root(tmp_path,monkeypatch):
    for folder in ('public/data','data/xsd_monitor','data/xsd_manual'):
        if (R/folder).exists():shutil.copytree(R/folder,tmp_path/folder)
    shutil.copy2(R/'VERSION',tmp_path/'VERSION')
    # Isolate monitoring cases from future changes in the official reference or ZIP.
    import nfe_xsd_audit
    pkg=tmp_path/'data/xsd_monitor/nfe/fixture.bin';pkg.parent.mkdir(parents=True,exist_ok=True);pkg.write_bytes(b'fixture-package')
    monkeypatch.setattr(nfe_xsd_audit,'choose_monitor',lambda root:(pkg.read_bytes(),{}))
    p=tmp_path/'public/data';cat=(p/'catalogo_atual.json').read_bytes();nfe=json.loads((p/'xsd_monitoramento.json').read_bytes())['families']['nfe']
    (p/'auditoria_xsd_nfe.json').write_text(json.dumps({'status':'comparacao-executada','catalogSha256':hashlib.sha256(cat).hexdigest(),'catalogSourceHash':json.loads(cat)['metadata']['sourceHash'],'monitor':{'lastCheckAt':nfe.get('lastCheckAt')},'package':{'sha256':hashlib.sha256(pkg.read_bytes()).hexdigest(),'provenance':'monitor oficial'}}))
    return tmp_path

def change(root,name,fn):
    p=root/'public/data'/name;d=json.loads(p.read_bytes());fn(d);p.write_text(json.dumps(d))

def test_snapshot_coherent(root):
    h=build(root);assert len(h['documents'])==14 and len(h['families'])==10
    assert h['audit']['status']=='comparacao-executada' and h['audit']['packageSha256']==h['audit']['expectedPackageSha256']
    verify_public(root/'public',h)

def test_stale_catalog_same_count(root):
    change(root,'catalogo_atual.json',lambda d:d['metadata'].update(sourceHash='different'))
    h=build(root);assert 'catalogo-divergente' in h['audit']['issues']

def test_stale_round_and_receipt(root):
    h=build(root);change(root,'xsd_monitoramento.json',lambda d:d['families']['nfe'].update(lastCheckAt='2099-01-01'))
    assert 'rodada-xsd-divergente' in build(root)['audit']['issues']
    with pytest.raises(ValueError,match='Manifesto desatualizado'):verify_public(root/'public',h)

def test_missing_package(root):
    shutil.rmtree(root/'data/xsd_monitor/nfe');assert 'pacote-divergente-ou-ausente' in build(root)['audit']['issues']

def test_bad_count_blocks_build(root):
    change(root,'monitoramento.json',lambda d:d['documents']['nfe'].update(rows=0))
    with pytest.raises(ValueError,match='Catálogo/monitor'):build(root)

def test_missing_diagnostic(root):
    (root/'public/data/auditoria_xsd_nfe.json').unlink();h=build(root);assert h['audit']['issues']==['diagnostico-ausente'];verify_public(root/'public',h)

def test_failure_does_not_reuse_round_counts(tmp_path):
    d=initial()['families']['dce'];d.update(packagesChecked=3,directLinks=4,listedThisCheck=5,lastSuccessAt='old',lastPackageCheckAt='old')
    def fetch(_):raise OSError('offline')
    n=monitor_family('dce',d,tmp_path,fetch,'new');assert n['status']=='falha-preservado' and n['packagesChecked']==n['directLinks']==n['listedThisCheck']==0 and n['lastSuccessAt']=='old' and n['lastPackageCheckAt']=='old'

def test_opaque_url_not_guessed():
    u=sources('nfe')[1];r=extract_publications('nfe',u,b'<a href="/portal/exibirArquivo.aspx?conteudo=abc def=">Pacote Schemas NT 2026.008</a><a href="/portal/exibirArquivo.aspx?conteudo=abc+def=">Pacote Schemas NT 2026.009</a>')
    assert not r[0]['url'] and r[1]['url'].endswith('abc+def=') and not allowed('https://www.nfe.fazenda.gov.br/a\tb.zip')
