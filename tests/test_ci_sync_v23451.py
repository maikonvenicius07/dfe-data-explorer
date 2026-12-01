"""Keep the CI and data publication paths synchronized; test no-rebase policy."""
import json,re,subprocess,sys,shutil
from pathlib import Path
R=Path(__file__).resolve().parents[1]

def test_preparation_repairs_stale_online_seed(tmp_path):
    # Isolated reproduction: same number of rows, different content/metadata.
    for d in ('scripts','public','data'):
        shutil.copytree(R/d,tmp_path/d)
    shutil.copy2(R/'VERSION',tmp_path/'VERSION')
    p=tmp_path/'public/index.html';h=p.read_text();old=json.loads((R/'data/snapshots/2026-11-30T18-15-48+00-00-fb20f0096137.json').read_text())
    current=json.loads((tmp_path/'public/data/catalogo_atual.json').read_text())
    # Make the embedded seed stale even when the monitored catalog is the same snapshot.
    old['metadata']['sourceHash']='stale-test';p.write_text(re.sub(r'(<script id="seedData" type="application/json">).*?(</script>)',lambda m:m[1]+json.dumps(old,ensure_ascii=False)+m[2],h,count=1,flags=re.S))
    subprocess.run([sys.executable,str(tmp_path/'scripts/prepare_release.py')],check=True,capture_output=True)
    for file in ('index.html','EXPLORADOR_OFFLINE_COMPLETO.html'):
        h=(tmp_path/'public'/file).read_text();seed=json.loads(re.search(r'<script id="seedData" type="application/json">(.*?)</script>',h,re.S)[1]);assert seed==current
    assert json.loads((tmp_path/'public/data/catalogo_atual.json').read_text())==current

def test_workflow_order_and_no_unsafe_rebase():
    w=(R/'.github/workflows/validar.yml').read_text();assert w.index('scripts/prepare_release.py')<w.index('tests/test_release_v2324.py');assert 'tests/test_live_catalog_v23451.js' in w
    m=(R/'.github/workflows/importar_documentos.yml').read_text();assert 'git pull --rebase' not in m and 'git push origin HEAD:main' in m and 'git push --force' not in m
    assert m.index('node tests/test_live_catalog_v23451.js')<m.index('git commit -m');assert 'gh workflow run validar.yml --ref main' in m
    a=(R/'.github/workflows/auditar_xsd_nfe.yml').read_text();assert a.index('python scripts/prepare_release.py')<a.index('git add public/data/auditoria_xsd_nfe.json');assert 'gh workflow run validar.yml --ref main' in a
