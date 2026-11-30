from pathlib import Path
import re,shutil,tempfile
from playwright.sync_api import sync_playwright
import fitz
R=Path(__file__).resolve().parents[1]/'public'
def run():
 with sync_playwright() as pw:
  b=pw.chromium.launch(executable_path=shutil.which('chromium'),args=['--no-sandbox']);p=b.new_page(viewport={'width':1400,'height':900},accept_downloads=True);p.set_default_timeout(12000);errors=[];p.on('pageerror',lambda e:errors.append(str(e)))
  p.set_content((R/'EXPLORADOR_OFFLINE_COMPLETO.html').read_text(),wait_until='load');p.wait_for_selector('#diagramSvg [data-node-key]');assert p.locator('#view-diagrama').is_visible();assert p.locator('#diagramSidebar').count()==0;assert p.locator('#offlineNfeXsdAudit').count()==1;assert 'aguardando-pacote' in p.locator('#offlineNfeXsdAudit').text_content()
  p.locator('#diagramSearchPanel summary').click()
  def mark(key,term):
   p.locator('#diagramSearch').fill(term);p.locator(f'[data-result-reveal="{key}"]').click();p.locator(f'[data-result-check="{key}"]').check()
  mark('moc-recovered:192.x:N17b','pFCP');mark('N17b|N17.1|1','pFCP');mark('Y02','fat');mark('VA05','obsFisco');mark('UB90|UB90|2','gIBSMonoAdValorem')
  p.locator('#diagramToMocSelected').click();assert p.locator('[data-moc-print="moc-recovered:192.x:N17b"]').is_checked();assert p.locator('[data-moc-print="N17b|N17.1|1"]').is_checked();assert 'Vínculo pendente' in p.locator('#mocTables tr[data-key="VA05"]').inner_text();assert 'Sequência MOC' in p.locator('#mocTables tr[data-key="N17.1|N04|2"]').inner_text();assert '5 selecionados' in p.locator('#mocCount').inner_text()
  p.locator('#mocPrintSelected').click();p.locator('#printVisibility').select_option('all')
  for mode in ('moc','diagram','both'):
   p.locator('#printOutputKind').select_option(mode)
   with p.expect_download() as dl:p.locator('#btnDownloadPdf').click()
   out=Path(tempfile.gettempdir())/f'dfe-v2334-{mode}.pdf';dl.value.save_as(out)
   with fitz.open(out) as pdf:
    text=' '.join(x.get_text() for x in pdf);assert ('V'+(R.parent/'VERSION').read_text().strip().split('-')[0]) in text and 'ICMS00' in text and 'ICMS20' in text and 'pFCP' in text,(mode,text[:1500]);print(mode,len(pdf),'páginas',flush=True)
  p.locator('[data-document="dce"]').click();assert p.locator('#view-diagrama').is_visible();assert '0 selecionados' in p.locator('#mocCount').inner_text();assert not errors,errors;print('PASS: navegador, seleção de 5 registros, 3 PDFs reais, DC-e, zero erros JavaScript.');b.close()
if __name__=='__main__':run()
