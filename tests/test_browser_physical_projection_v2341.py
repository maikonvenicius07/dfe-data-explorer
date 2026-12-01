"""Chromium: two independent representations; original selected-only PDF is unchanged."""
from pathlib import Path
import json, shutil
from playwright.sync_api import sync_playwright
import fitz
R=Path(__file__).resolve().parents[1]/'public'
def run():
 with sync_playwright() as pw:
  b=pw.chromium.launch(executable_path=shutil.which('chromium'),args=['--no-sandbox']);p=b.new_page(viewport={'width':1440,'height':900},accept_downloads=True);p.set_default_timeout(12000);errors=[];p.on('pageerror',lambda e:errors.append(str(e)))
  p.set_content((R/'EXPLORADOR_OFFLINE_COMPLETO.html').read_text().replace("location.protocol==='file:'",'true'),wait_until='load');p.wait_for_selector('#diagramSvg [data-node-key]')
  p.locator('#diagramAdvanced summary').first.click();p.locator('#physicalComparison summary').click();p.locator('#physicalSearch').fill('pFCP');assert 'ICMS20' in p.locator('#physicalRows').inner_text();p.locator('#physicalFilter').select_option('sequencia');p.locator('#physicalSearch').fill('');assert '64 registros' in p.locator('#physicalCount').inner_text()
  with p.expect_download() as dl:p.locator('#physicalDownload').click()
  payload=json.loads(Path(dl.value.path()).read_text());assert len(payload['rows'])==1192 and not payload['xsdValidated'];assert all(not r['xsdValidated'] for r in payload['rows']);p.locator('#diagramAdvanced summary').first.click()
  p.locator('#diagramSearchPanel summary').click();p.locator('#diagramSearch').fill('192.x');key='moc-recovered:192.x:N17b';p.locator(f'[data-result-reveal="{key}"]').click();p.locator(f'[data-result-check="{key}"]').check();p.locator('button[data-flow-step="moc"]').click();rows=p.locator('#mocTables tr[data-key]');assert rows.count()==1 and rows.first.get_attribute('data-key')==key
  p.locator('button[data-flow-step="impressao"]').click();assert p.locator('#printDocument tr[data-key]').count()==1
  for kind in ('moc','diagram','both'):
   p.locator('#printOutputKind').select_option(kind)
   with p.expect_download() as dl:p.locator('#btnDownloadPdf').click()
   with fitz.open(dl.value.path()) as pdf:
    text=' '.join(' '.join(pg.get_text().split()) for pg in pdf);assert 'pFCP' in text and 'V2.3.41' in text and not any(l.strip() in ('NFe','infNFe') for pg in pdf for l in pg.get_text().splitlines()),(kind,text[:1500])
   if kind!='moc':assert p.locator('#printDocument [data-integrated-key]').count()==1
   print('PASS PDF',kind,flush=True)
  p.locator('[data-document="dce"]').click();p.wait_for_selector('#diagramSvg [data-node-key]');assert p.locator('#physicalComparison').evaluate('(el)=>el.hidden');assert not errors,errors;b.close();print('PASS consulta, exportação, seleção estrita e DC-e; zero pageerrors',flush=True)
if __name__=='__main__':run()
