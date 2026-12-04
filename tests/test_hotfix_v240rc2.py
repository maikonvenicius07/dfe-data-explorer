"""Regression of stale generated files after a monitored catalog update."""
import json
import re
import shutil
import subprocess
import sys
from pathlib import Path
import pytest

R = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(R / 'scripts'))
from release_gate import inspect, embedded
from monitor_health import verify_public


def test_regenerate_after_other_document_update(tmp_path):
    for folder in ('scripts', 'public', 'data'):
        shutil.copytree(R / folder, tmp_path / folder)
    shutil.copy2(R / 'VERSION', tmp_path / 'VERSION')
    public = tmp_path / 'public'
    # Simulate a stale registry and manifest after a monitored CT-e publication.
    html = public / 'index.html'
    original = html.read_text()
    registry = embedded(original, 'documentRegistry')
    registry['cte']['rows'] -= 1
    html.write_text(re.sub(r'(<script id="documentRegistry" type="application/json">).*?(</script>)', lambda m: m[1]+json.dumps(registry)+m[2], original, count=1, flags=re.S))
    manifest = public / 'data/saude_monitoramento.json'
    stale = json.loads(manifest.read_bytes())
    stale['inputs']['data/monitoramento.json'] = '0'*64
    manifest.write_text(json.dumps(stale))
    catalog_files = [public/'data/catalogo_atual.json', *public.glob('data/*/catalogo_atual.json')]
    before = {p:p.read_bytes() for p in catalog_files}
    with pytest.raises(ValueError, match='Registro de documentos divergente'):
        inspect(tmp_path)
    with pytest.raises(ValueError, match='Manifesto desatualizado'):
        verify_public(public, stale)
    subprocess.run([sys.executable, str(tmp_path/'scripts/prepare_release.py')], check=True, capture_output=True)
    assert inspect(tmp_path)['technicalConsistency']=='passed'
    assert all(p.read_bytes()==raw for p,raw in before.items())


def test_asset_cache_and_pdf_distinguish_release_candidates(tmp_path):
    shutil.copytree(R/'public', tmp_path/'public')
    shutil.copy2(R/'VERSION',tmp_path/'VERSION')
    html = tmp_path/'public/index.html'
    release = (R/'VERSION').read_text().strip()
    short = release.split('-')[0]
    # Stable releases have no RC suffix; use a genuinely different cache tag.
    stale=short if short!=release else release+'-stale'
    html.write_text(html.read_text().replace(f'./app.js?v={release}"',f'./app.js?v={stale}"'))
    with pytest.raises(ValueError,match='Versão do asset divergente: app.js'):
        inspect(tmp_path)
    pdf = (R/'public/pdf-export.js').read_text()
    app = (R/'public/app.js').read_text()
    assert f"releaseVersion:'{release}'" in pdf
    assert f"DfePdfExport.releaseVersion!=='{release}'" in app


def test_partial_xsd_is_not_reported_as_full_success():
    workflow = (R/'.github/workflows/importar_documentos.yml').read_text()
    last = workflow.split('name: Sinalizar documentos que exigem atenção')[-1]
    assert "steps.xsd.outputs.partial == 'true'" in last and 'run: exit 1' in last
    assert workflow.index('name: Registrar catálogos') < workflow.index('name: Sinalizar documentos que exigem atenção')
    assert workflow == (R/'COPIAR_PARA_WORKFLOW_GITHUB.txt').read_text()


def test_render_build_regenerates_before_startup():
    assert 'python scripts/prepare_release.py' in (R/'render.yaml').read_text()
