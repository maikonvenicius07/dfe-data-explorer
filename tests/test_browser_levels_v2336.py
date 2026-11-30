"""Compact level labels: check the real catalog and all PDF modes in Chromium."""
from pathlib import Path
import shutil, tempfile, re
from playwright.sync_api import sync_playwright
import fitz
R=Path(__file__).resolve().parents[1]/'public'
def run():
 with sync_playwright() as pw:
  b=pw.chromium.launch(executable_path=shutil.which('chromium'),args=['--no-sandbox']);p=b.new_page(viewport={'width':1400,'height':900},accept_downloads=True);p.set_default_timeout(12000);errors=[];p.on('pageerror',lambda e:errors.append(str(e)))
  p.set_content((R/'EXPLORADOR_OFFLINE_COMPLETO.html').read_text(),wait_until='load');p.wait_for_selector('#diagramSvg [data-node-key]')
  p.locator('#diagramSearchPanel summary').click()
  for k,t in [('N10d','ICMSSN102'),('N04','ICMS20'),('moc-recovered:192.x:N17b','pFCP'),('VA05','obsFisco')]:
   p.locator('#diagramSearch').fill(t);p.locator(f'[data-result-reveal="{k}"]').click();p.locator(f'[data-result-check="{k}"]').check()
  p.locator('#diagramToMocSelected').click()
  row=p.locator('#mocTables tr[data-key="N10d"]');depth=row.get_attribute('data-depth');label='N'+depth
  assert row.locator('.moc-structural').first.inner_text()==label
  assert row.locator('[data-moc-print]').is_checked() and '4 selecionados' in p.locator('#mocCount').inner_text()
  assert 'Vínculo pendente' in p.locator('#mocTables tr[data-key="VA05"]').inner_text()
  assert p.locator('#mocTables tr[data-depth="0"] .moc-structural').first.inner_text()=='N0'
  p.locator('#mocPrintSelected').click();p.locator('#printVisibility').select_option('all')
  for mode in ('moc','diagram','both'):
   p.locator('#printOutputKind').select_option(mode)
   if mode!='diagram':
    preview=p.locator('#printDocument [data-integrated-section=moc] tr[data-key="N10d"] .print-branch-label');assert preview.text_content()==label
   if mode!='moc':
    graph=p.locator('#printDocument [data-integrated-key="N10d"]').first.text_content();assert label in graph,graph
   with p.expect_download() as dl:p.locator('#btnDownloadPdf').click()
   out=Path(tempfile.gettempdir())/f'dfe-v2336-{mode}.pdf';dl.value.save_as(out)
   with fitz.open(out) as pdf:
    text=' '.join(x.get_text() for x in pdf);assert 'V2.3.36' in text and 'ICMSSN102' in text and re.search(r'\b'+label+r'\b',text) and 'SUBGRUPO · NÍVEL' not in text,(mode,text[:1500]);print(mode,len(pdf),'páginas; nível',label,flush=True)
    if mode=='moc': pdf[0].get_pixmap().save('/tmp/dfe36-check.png')
  assert not errors,errors;print('PASS: rótulos compactos, seleção preservada, avisos, 3 PDFs e zero erros JS.');b.close()
if __name__=='__main__':run()
