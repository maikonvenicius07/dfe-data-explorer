"""Browser regression on the actual catalog, including strict selection and warnings."""
from pathlib import Path
import shutil
from playwright.sync_api import sync_playwright
import fitz
R=Path(__file__).resolve().parents[1]/'public'

def run():
 with sync_playwright() as pw:
  b=pw.chromium.launch(executable_path=shutil.which('chromium'),args=['--no-sandbox']);p=b.new_page(viewport={'width':1440,'height':900},accept_downloads=True);p.set_default_timeout(15000);errors=[];p.on('pageerror',lambda e:errors.append(str(e)))
  p.set_content((R/'EXPLORADOR_OFFLINE_COMPLETO.html').read_text(),wait_until='load');p.wait_for_selector('#diagramSvg [data-node-key]')
  assert p.locator('#diagramSvg [data-node-key="UB109"]').count()==1
  assert 'Pendente' in p.locator('#diagramSvg [data-node-key="UB109"]').text_content()
  assert 'N0' not in p.locator('#diagramSvg [data-node-key="UB109"]').text_content()
  p.locator('#diagramSearchPanel summary').click();p.locator('#diagramSearch').fill('gCompraGov');assert p.locator('[data-result-check="B31"]').count()==0;assert p.locator('[data-result-check="moc-recovered:29.z1:BB01"]').count()==1
  for key in ('UB84|UB14k|1','UB84|UB14k|2','UB109'):
   p.locator('#diagramSearch').fill(key.split('|')[0]);p.locator(f'[data-result-reveal="{key}"]').click();p.locator(f'[data-result-check="{key}"]').check()
  p.locator('button[data-flow-step="moc"]').click();rows=p.locator('#mocTables tr[data-key]');assert rows.count()==3
  assert 'Variante anterior' in rows.filter(has=p.locator('[data-moc-print="UB84|UB14k|1"]')).inner_text()
  assert 'Variante reformulada' in rows.filter(has=p.locator('[data-moc-print="UB84|UB14k|2"]')).inner_text()
  assert 'Pendente' in rows.filter(has=p.locator('[data-moc-print="UB109"]')).inner_text()
  p.locator('button[data-flow-step="impressao"]').click();assert p.locator('#printDocument tr[data-key]').count()==3
  for kind in ('moc','diagram','both'):
   p.locator('#printOutputKind').select_option(kind)
   with p.expect_download() as dl:p.locator('#btnDownloadPdf').click()
   with fitz.open(dl.value.path()) as pdf:
    t=' '.join(' '.join(x.get_text().split()) for x in pdf);assert ('V'+(R.parent/'VERSION').read_text().strip().split('-')[0]) in t and 'Variante anterior' in t and 'Variante reformulada' in t and 'Pendente' in t,(kind,t[:1800])
   print('PASS PDF',kind,flush=True)
  p.locator('[data-view="atualizacoes"]').click();p.locator('#nfeSanitation summary').click();assert p.locator('#nfeSanitationDetail tbody tr').count()==10
  with p.expect_download() as dl:p.locator('#nfeArchiveDownload').click()
  import json
  assert len(json.loads(Path(dl.value.path()).read_text())['rows'])==10
  assert not errors,errors;print('PASS arquivo histórico, 10 registros, zero erros JS.',flush=True);b.close()
if __name__=='__main__':run()
