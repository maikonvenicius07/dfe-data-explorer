"""Exercise rejection of a stale PDF engine from another release candidate."""
from pathlib import Path
import shutil
from playwright.sync_api import sync_playwright
import fitz

R = Path(__file__).resolve().parents[1]

def run():
    version=(R/'VERSION').read_text().strip()
    with sync_playwright() as pw:
        browser=pw.chromium.launch(executable_path=shutil.which('chromium'),args=['--no-sandbox'])
        page=browser.new_page(viewport={'width':1440,'height':900},accept_downloads=True)
        errors=[];dialogs=[]
        page.on('pageerror',lambda e:errors.append(str(e)))
        page.on('dialog',lambda d:(dialogs.append(d.message),d.accept()))
        page.set_content((R/'public/EXPLORADOR_OFFLINE_COMPLETO.html').read_text(),wait_until='load')
        page.locator('#diagramSearchPanel summary').click()
        page.locator('#diagramSearch').fill('N02')
        page.locator('[data-result-check="N02"]').check()
        page.locator('#diagramSearchPanel summary').click()
        page.locator('button[data-flow-step="impressao"]').click()
        assert set(page.locator('#printDocument [data-integrated-section=moc] tr[data-key]').evaluate_all('(els)=>els.map(e=>e.dataset.key)'))=={'N02'}
        page.evaluate("DfePdfExport.releaseVersion='2.4.0-rc.1'")
        page.locator('#btnDownloadPdf').click()
        assert dialogs and 'Arquivos de versões diferentes' in dialogs[-1], dialogs
        page.evaluate('(v)=>DfePdfExport.releaseVersion=v',version)
        with page.expect_download() as download:
            page.locator('#btnDownloadPdf').click()
        with fitz.open(download.value.path()) as pdf:
            text='\n'.join(p.get_text() for p in pdf)
            assert 'ICMS00' in text and 'V'+version in text, text
        assert not errors,errors
        browser.close()
    print('PASS: motor PDF de outra RC rejeitado; PDF real da RC atual gerado com seleção estrita.')
if __name__=='__main__':run()
