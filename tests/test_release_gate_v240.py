"""Release consistency regressions use the actual shipped catalogs and assets."""
import json
import re
import shutil
import sys
from pathlib import Path
import pytest

R = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(R / 'scripts'))
from release_gate import inspect


@pytest.fixture
def package(tmp_path):
    shutil.copytree(R / 'public', tmp_path / 'public')
    shutil.copy2(R / 'VERSION', tmp_path / 'VERSION')
    return tmp_path


def test_current_release():
    report = inspect(R)
    assert report['version'] == (R / 'VERSION').read_text().strip()
    assert report['technicalConsistency'] == 'passed'
    assert len(report['catalogs']) == 14 and len(report['xsdFamilies']) == 10
    assert report['productionValidation'] == report['fiscalCertification'] == 'not-assessed'


def test_same_count_catalog_change(package):
    p = package / 'public/data/mdfe/catalogo_atual.json'
    cat = json.loads(p.read_bytes())
    cat['nodes'][0]['description'] = 'QA different bytes'
    p.write_text(json.dumps(cat))
    with pytest.raises(ValueError, match='Catálogos offline divergentes'):
        inspect(package)


def test_stale_offline_asset(package):
    p = package / 'public/app.js'
    p.write_text(p.read_text() + '\n// QA different code\n')
    with pytest.raises(ValueError, match='Asset offline divergente: app.js'):
        inspect(package)


def test_stale_offline_monitor(package):
    p = package / 'public/EXPLORADOR_OFFLINE_COMPLETO.html'
    h = p.read_text()
    h = re.sub(r'(<script id="offlineMonitoring" type="application/json">).*?(</script>)', r'\1{}\2', h, count=1, flags=re.S)
    p.write_text(h)
    with pytest.raises(ValueError, match='Diagnóstico offline divergente'):
        inspect(package)


def test_wrong_release_version(package):
    (package / 'VERSION').write_text('99.0.0-rc.1\n')
    with pytest.raises(ValueError, match='Versão HTML divergente'):
        inspect(package)


def test_wrong_release_suffix(package):
    p = package / 'public/index.html'
    version = (package / 'VERSION').read_text().strip()
    p.write_text(p.read_text().replace(f'data-release-version="{version}"', 'data-release-version="0.0.0-other"', 1))
    with pytest.raises(ValueError, match='Versão HTML divergente'):
        inspect(package)


def test_duplicate_seed(package):
    p = package / 'public/index.html'
    p.write_text(p.read_text() + '<script id="seedData" type="application/json">{}</script>')
    with pytest.raises(ValueError, match='Bloco ausente ou duplicado: seedData'):
        inspect(package)


def test_release_workflows():
    build = (R / 'scripts/prepare_release.py').read_text()
    assert build.index('build_offline.py') < build.index('release_gate.py')
    pages = (R / '.github/workflows/publicar_paginas.yml').read_text()
    assert pages.index('tests/test_release_gate_v240.py') < pages.index('actions/upload-pages-artifact@v4')
    ci = (R / '.github/workflows/validar.yml').read_text()
    assert 'test_release_gate_v240.py' in ci and 'test_browser_print_v2349.py' in ci
