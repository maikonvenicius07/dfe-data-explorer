from pathlib import Path
import shutil,json,csv,io
from playwright.sync_api import sync_playwright
R=Path(__file__).resolve().parents[1]/'public'

def run():
    report=json.loads((R/'data/auditoria_xsd_nfe.json').read_text())['divergenceReview']
    with sync_playwright() as pw:
        b=pw.chromium.launch(executable_path=shutil.which('chromium'),args=['--no-sandbox'])
        p=b.new_page(accept_downloads=True); errors=[];p.on('pageerror',lambda e:errors.append(str(e)))
        p.set_content((R/'EXPLORADOR_OFFLINE_COMPLETO.html').read_text().replace("location.protocol==='file:'",'true'),wait_until='load')
        p.locator('[data-view="atualizacoes"]').click();p.locator('summary').filter(has_text='Auditoria estrutural MOC').click()
        p.locator('#nfeDivergenceReview summary').first.click();p.wait_for_selector('#reviewScope')
        assert p.locator('#reviewCount').inner_text()==f"{report['priorities']['revisar']} resultados"
        p.locator('#reviewNext').click(); assert 'Página 2' in p.locator('#reviewPage').inner_text()
        p.locator('#reviewSearch').fill('N26b'); assert p.locator('#reviewCount').inner_text()=='1 resultados'
        p.locator('#reviewItems summary').first.click();assert 'ICMSST' in p.locator('#reviewItems').inner_text()
        with p.expect_download() as dl:p.locator('#reviewExport').click()
        rows=list(csv.reader(io.StringIO(Path(dl.value.path()).read_text(encoding='utf-8-sig')),delimiter=';'));assert len(rows)==2 and 'N26b' in rows[1]
        p.locator('#reviewScope').select_option('extra');p.locator('#reviewSearch').fill('/NFe/infNFe/total/ICMSTot/qBCMonoRet');assert p.locator('#reviewCount').inner_text()=='1 resultados'
        p.locator('#reviewItems summary').first.click();assert 'Coincidência de nome' in p.locator('#reviewItems').inner_text()
        p.locator('#reviewScope').select_option('context');p.locator('#reviewSearch').fill('');assert p.locator('#reviewCount').inner_text()==f"{report['priorities']['contextual']} resultados"
        assert not errors,errors
        print('PASS: triagem offline, filtros, paginação, evidências, CSV e zero erros JS.');b.close()
if __name__=='__main__':run()
