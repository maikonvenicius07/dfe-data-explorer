"""Read-only consistency gate. Passing does not certify fiscal or production readiness."""
import argparse
import json
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
DOCS = 'nfe dce cte cteos gtve abi nfgas nfag nf3e nfcom bpe bpetm bpeta mdfe'.split()
ASSETS = ('documents.js', 'selection.js', 'diagram-state.js', 'pdf-export.js', 'app.js')


def require(condition, message):
    if not condition:
        raise ValueError(message)


def embedded(html, name):
    matches = re.findall(r'<script id="' + re.escape(name) + r'" type="application/json">(.*?)</script>', html, re.S)
    require(len(matches) == 1, 'Bloco ausente ou duplicado: ' + name)
    return json.loads(matches[0])


def inspect(root=ROOT):
    from monitor_health import verify_public
    root = Path(root)
    public = root / 'public'
    version = (root / 'VERSION').read_text().strip()
    short = version.split('-')[0]
    require(bool(re.fullmatch(r'\d+\.\d+\.\d+(?:\.\d+)?(?:-[\w.]+)?', version)), 'VERSION inválido')
    online = (public / 'index.html').read_text(encoding='utf8')
    offline = (public / 'EXPLORADOR_OFFLINE_COMPLETO.html').read_text(encoding='utf8')
    for html in (online, offline):
        require(f'data-app-version="{short}"' in html and f'data-release-version="{version}"' in html, 'Versão HTML divergente')
    for name in (*ASSETS, 'styles.css'):
        code = (public / name).read_text(encoding='utf8')
        require(f'./{name}?v={version}"' in online, 'Versão do asset divergente: ' + name)
        tag = '<style>' + code + '</style>' if name == 'styles.css' else '<script>' + code.replace('</script', '<\\/script') + '</script>'
        require(tag in offline, 'Asset offline divergente: ' + name)
    pdf = (public / 'pdf-export.js').read_text(encoding='utf8')
    require(f"version:'{short}'" in pdf and f"releaseVersion:'{version}'" in pdf, 'Versão PDF divergente')
    def load(rel):
        return json.loads((public / rel).read_bytes())
    catalogs = {}
    for doc in DOCS:
        rel = 'data/catalogo_atual.json' if doc == 'nfe' else f'data/{doc}/catalogo_atual.json'
        cat = load(rel)
        meta = cat.get('metadata', {})
        require(meta.get('documentId', 'nfe' if doc == 'nfe' else None) == doc and isinstance(cat.get('nodes'), list) and bool(cat['nodes']), 'Catálogo inválido: ' + doc)
        catalogs[doc] = cat
    registry = {doc: {'rows': len(cat['nodes']), 'status': cat['metadata'].get('status'), 'sourceHash': cat['metadata'].get('sourceHash')} for doc, cat in catalogs.items() if doc != 'nfe'}
    for html in (online, offline):
        require(embedded(html, 'seedData') == catalogs['nfe'], 'Seed NF-e divergente')
        require(embedded(html, 'dceSeed') == catalogs['dce'], 'Seed DC-e divergente')
        require(embedded(html, 'documentRegistry') == registry, 'Registro de documentos divergente')
    require(embedded(offline, 'offlineDocuments') == {k:v for k,v in catalogs.items() if k != 'nfe'}, 'Catálogos offline divergentes')
    cte=embedded(online,'cteAuditSeed')
    require(cte==embedded(offline,'cteAuditSeed'),'Auditoria CT-e offline divergente')
    import hashlib
    require(cte.get('catalogSha256')==hashlib.sha256((public/'data/cte/catalogo_atual.json').read_bytes()).hexdigest(),'Auditoria CT-e desatualizada')
    mdfe=embedded(online,'mdfeAuditSeed')
    require(mdfe==embedded(offline,'mdfeAuditSeed'),'Auditoria MDF-e offline divergente')
    require(mdfe.get('catalogSha256')==hashlib.sha256((public/'data/mdfe/catalogo_atual.json').read_bytes()).hexdigest(),'Auditoria MDF-e desatualizada')
    require(embedded(online, 'nfeVersionHistory') == embedded(offline, 'nfeVersionHistory'), 'Histórico offline divergente')
    for rel, tag in [('data/monitoramento.json','offlineMonitoring'), ('data/xsd_monitoramento.json','offlineXsdMonitor'), ('data/auditoria_xsd_nfe.json','offlineNfeXsdAudit'), ('data/saude_monitoramento.json','offlineMonitorHealth')]:
        if (public / rel).is_file():
            require(embedded(offline, tag) == load(rel), 'Diagnóstico offline divergente: ' + rel)
        else:
            require(rel.endswith('auditoria_xsd_nfe.json') and f'id="{tag}"' not in offline, 'Artefato obrigatório ausente: ' + rel)
    health = load('data/saude_monitoramento.json')
    require(health.get('version') == version, 'Versão do manifesto divergente')
    verify_public(public, health)
    moc = load('data/monitoramento.json')
    require(set(moc.get('documents', {})) == set(DOCS), 'Monitor MOC incompleto')
    require(all(moc['documents'][k].get('rows') == len(c['nodes']) for k,c in catalogs.items()), 'Contagem monitor/catálogo divergente')
    return {'version': version, 'technicalConsistency': 'passed', 'catalogs': {k:len(c['nodes']) for k,c in catalogs.items()}, 'xsdFamilies': {k:v.get('status') for k,v in health['families'].items()}, 'auditStatus': health['audit']['status'], 'productionValidation': 'not-assessed', 'fiscalCertification': 'not-assessed'}


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--root', type=Path, default=ROOT)
    args = parser.parse_args()
    try:
        print(json.dumps(inspect(args.root), ensure_ascii=False, indent=2))
    except (ValueError, OSError, KeyError, TypeError) as exc:
        raise SystemExit('Liberação técnica bloqueada: ' + str(exc)) from exc
