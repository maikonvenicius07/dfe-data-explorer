from pathlib import Path
import shutil,json,csv,io
from playwright.sync_api import sync_playwright
R=Path(__file__).resolve().parents[1]/'public'

def run():
    review=json.loads((R/'data/auditoria_xsd_nfe.json').read_text())['contextReview']
    with sync_playwright() as pw:
        b=pw.chromium.launch(executable_path=shutil.which('chromium'),args=['--no-sandbox']);p=b.new_page(accept_downloads=True);errors=[];p.on('pageerror',lambda e:errors.append(str(e)))
        p.set_content((R/'EXPLORADOR_OFFLINE_COMPLETO.html').read_text().replace("location.protocol==='file:'",'true'),wait_until='load')
        p.locator('[data-view="atualizacoes"]').click();p.locator('summary').filter(has_text='Auditoria estrutural MOC').click();p.locator('#nfeContextReview summary').first.click()
        assert p.locator('#contextCount').inner_text()==f"{len(review['rows'])} resultados"
        p.locator('#contextNext').click();assert 'Página 2' in p.locator('#contextPage').inner_text()
        p.locator('#contextHierarchy').select_option('via-marcador');assert p.locator('#contextCount').inner_text()==f"{review['hierarchyCounts']['via-marcador']} resultados"
        p.locator('#contextSearch').fill('B28');p.locator('#contextItems summary').first.click();assert 'Envelope por pai: 0–1' in p.locator('#contextItems').inner_text()
        p.locator('#contextSearch').fill('');p.locator('#contextHierarchy').select_option('');p.locator('#contextOccurrence').select_option('envelope-divergente')
        with p.expect_download() as dl:p.locator('#contextExport').click()
        rows=list(csv.reader(io.StringIO(Path(dl.value.path()).read_text(encoding='utf-8-sig')),delimiter=';'));assert len(rows)==1+review['occurrenceCounts']['envelope-divergente'];assert any('N26a' in r for r in rows)
        assert not errors,errors;print('PASS: revisão contextual, filtros combinados, paginação, evidência, CSV, zero erros JS');b.close()
if __name__=='__main__':run()
