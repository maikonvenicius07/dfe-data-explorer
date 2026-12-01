"""Browser regression of the embedded offline panel; set_content harness forces file-mode checks because navigation is blocked in the sandbox."""
from pathlib import Path
import shutil,json
from playwright.sync_api import sync_playwright
R=Path(__file__).resolve().parents[1]/'public'
def run():
    with sync_playwright() as pw:
        b=pw.chromium.launch(executable_path=shutil.which('chromium'),args=['--no-sandbox'])
        p=b.new_page(accept_downloads=True);errors=[];p.on('pageerror',lambda e:errors.append(str(e)))
        html=(R/'EXPLORADOR_OFFLINE_COMPLETO.html').read_text().replace("location.protocol==='file:'",'true')
        p.set_content(html,wait_until='load');p.wait_for_selector('#diagramSvg [data-node-key]')
        p.locator('[data-view="atualizacoes"]').click();p.locator('summary').filter(has_text='Auditoria estrutural MOC').click()
        p.wait_for_function("document.querySelector('#nfeXsdAuditDetail').textContent.includes('Vínculos prioritários')")
        report=json.loads((R/'data/auditoria_xsd_nfe.json').read_text());assert {'comparacao-executada':'Comparação por caminho executada','aguardando-pacote':'Aguardando pacote XSD','falha':'Falha na auditoria'}[report['status']] in p.locator('#nfeXsdAuditStatus').inner_text();assert p.locator('#nfeXsdAuditDetail tbody tr').count()==len(report['reviewQueue'])
        with p.expect_download() as dl:p.locator('#downloadNfeAudit').click()
        assert json.loads(Path(dl.value.path()).read_text())==report
        assert not errors,errors
        print('PASS: painel offline simulado, referência do catálogo, fila de revisão, exportação JSON e zero erros JS.');b.close()
if __name__=='__main__':run()
