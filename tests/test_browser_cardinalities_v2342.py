from pathlib import Path
import json, shutil
from playwright.sync_api import sync_playwright
import fitz
R=Path(__file__).resolve().parents[1]/'public'
def run():
 with sync_playwright() as pw:
  b=pw.chromium.launch(executable_path=shutil.which('chromium'),args=['--no-sandbox']);p=b.new_page(viewport={'width':1440,'height':900},accept_downloads=True);p.set_default_timeout(12000);errors=[];p.on('pageerror',lambda e:errors.append(str(e)))
  p.set_content((R/'EXPLORADOR_OFFLINE_COMPLETO.html').read_text().replace("location.protocol==='file:'",'true'),wait_until='load');p.wait_for_selector('#diagramSvg [data-node-key]')
  p.locator('#diagramAdvanced summary').first.click();p.locator('#cardinalityComparison summary').click();p.locator('#cardinalityFilter').select_option('CG');assert '67 registros' in p.locator('#cardinalityCount').inner_text();p.locator('#cardinalityFilter').select_option('CE');assert '33 registros' in p.locator('#cardinalityCount').inner_text();p.locator('#cardinalitySearch').fill('C02');assert 'Condicional à alternativa' in p.locator('#cardinalityRows').inner_text()
  with p.expect_download() as dl:p.locator('#cardinalityDownload').click()
  payload=json.loads(Path(dl.value.path()).read_text());assert len(payload['rows'])==1192 and not payload['xsdValidated'];p.locator('#diagramAdvanced summary').first.click()
  p.locator('#diagramSearchPanel summary').click();keys={'C02','C02a','N02','N04'}
  for key in keys:
   p.locator('#diagramSearch').fill(key);p.locator(f'[data-result-reveal="{key}"]').click();p.locator(f'[data-result-check="{key}"]').check()
  p.locator('button[data-flow-step="moc"]').click();assert set(p.locator('#mocTables tr[data-key]').evaluate_all('(es)=>es.map(e=>e.dataset.key)'))==keys
  p.locator('button[data-flow-step="impressao"]').click()
  for kind in ('moc','diagram','both'):
   p.locator('#printOutputKind').select_option(kind)
   if kind!='diagram':assert set(p.locator('#printDocument tr[data-key]').evaluate_all('(es)=>es.map(e=>e.dataset.key)'))==keys
   if kind!='moc':assert set(p.locator('#printDocument [data-integrated-key]').evaluate_all('(es)=>es.map(e=>e.dataset.integratedKey)'))==keys
   with p.expect_download() as dl:p.locator('#btnDownloadPdf').click()
   with fitz.open(dl.value.path()) as pdf:
    text=' '.join(' '.join(pg.get_text().split()) for pg in pdf);assert all(v in text for v in ('V2.3.42','ICMS00','ICMS20','CNPJ','CPF','CG','CE')),text[:1500]
   print('PASS PDF',kind,flush=True)
  p.locator('[data-document="dce"]').click();p.wait_for_selector('#diagramSvg [data-node-key]');assert p.locator('#cardinalityComparison').evaluate('(el)=>el.hidden');assert not errors,errors;b.close();print('PASS consulta CG/CE, exportação, seleção múltipla estrita, DC-e; zero pageerrors',flush=True)
if __name__=='__main__':run()
