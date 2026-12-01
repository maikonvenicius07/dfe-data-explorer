from pathlib import Path
import json, shutil
from playwright.sync_api import sync_playwright
R=Path(__file__).resolve().parents[1]/'public'
def run():
 with sync_playwright() as pw:
  b=pw.chromium.launch(executable_path=shutil.which('chromium'),args=['--no-sandbox']);p=b.new_page(viewport={'width':1440,'height':900},accept_downloads=True);p.set_default_timeout(10000);errors=[];p.on('pageerror',lambda e:errors.append(str(e)))
  p.set_content((R/'EXPLORADOR_OFFLINE_COMPLETO.html').read_text(),wait_until='load');p.wait_for_selector('#diagramSvg [data-node-key]')
  p.locator('#diagramSearchPanel summary').click();p.locator('#diagramSearch').fill('N02');p.locator('[data-result-reveal="N02"]').click();p.locator('[data-result-check="N02"]').check()
  p.locator('[data-view="atualizacoes"]').click();p.locator('#nfeVersionPanel summary').click();assert '1202' in p.locator('#versionSummary').inner_text();assert '1172' in p.locator('#versionDiffCount').inner_text();assert p.locator('#versionDiffRows tr').count()==30;assert '2023-10-30' in p.locator('#versionFieldReview').inner_text()
  p.locator('#versionFilter').select_option('historico-documental');assert p.locator('#versionRows tr').count()==10;p.locator('#versionSearch').fill('gCompraGov');assert p.locator('#versionRows tr').count()==1
  with p.expect_download() as dl:p.locator('#versionDownload').click()
  a=json.loads(Path(dl.value.path()).read_text());assert len(a['audit']['rows'])==1202 and len(a['history']['comparisons'][0]['events'])==30
  p.locator('[data-document="nfe"]').click();p.locator('button[data-flow-step="impressao"]').click();p.locator('#printVisibility').select_option('all');assert p.locator('#printDocument tr[data-key]').count()==1;assert p.locator('#printDocument tr[data-key]').get_attribute('data-key')=='N02'
  p.locator('[data-document="dce"]').click();p.wait_for_selector('#diagramSvg [data-node-key]');assert p.locator('#nfeVersionPanel').evaluate('(e)=>e.hidden');assert not errors,errors;b.close();print('PASS lifecycle UI, filters, JSON, history, selection, DC-e; zero page errors')
if __name__=='__main__':run()
