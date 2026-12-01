from pathlib import Path
import csv, json, shutil
from playwright.sync_api import sync_playwright
R=Path(__file__).resolve().parents[1]/'public'
def run():
 with sync_playwright() as pw:
  b=pw.chromium.launch(executable_path=shutil.which('chromium'),args=['--no-sandbox']);p=b.new_page(viewport={'width':1440,'height':900},accept_downloads=True);p.set_default_timeout(15000);errors=[];p.on('pageerror',lambda e:errors.append(str(e)))
  p.set_content((R/'EXPLORADOR_OFFLINE_COMPLETO.html').read_text(),wait_until='load');p.wait_for_selector('#diagramSvg [data-node-key]')
  p.locator('#diagramSearchPanel summary').click();p.locator('#diagramSearch').fill('N02');p.locator('[data-result-reveal="N02"]').click();p.locator('[data-result-check="N02"]').check()
  p.locator('[data-view="atualizacoes"]').click();p.locator('#nfeFinalAuditPanel summary').click();assert '10/10' in p.locator('#finalAuditSummary').inner_text();assert '1127' in p.locator('#finalAuditSummary').inner_text();assert 'W06d.1' in p.locator('#finalAuditFindings').inner_text();assert p.locator('#finalAuditChecks tr').count()==10
  p.locator('#finalAuditFilter').select_option('historico');assert p.locator('#finalAuditRows tr').count()==10;p.locator('#finalAuditSearch').fill('gCompraGov');assert p.locator('#finalAuditRows tr').count()==1
  with p.expect_download() as dl:p.locator('#finalAuditDownload').click()
  a=json.loads(Path(dl.value.path()).read_text());assert len(a['rows'])==1202 and a['internalStatus']=='ok' and a['fiscalStatus']=='nao-certificado'
  with p.expect_download() as dl:p.locator('#finalAuditCsv').click()
  with Path(dl.value.path()).open(encoding='utf-8-sig',newline='') as f:assert len(list(csv.reader(f,delimiter=';')))==1203
  p.locator('[data-document="nfe"]').click();p.locator('button[data-flow-step="impressao"]').click();p.locator('#printVisibility').select_option('all');assert p.locator('#printDocument tr[data-key]').count()==1;assert p.locator('#printDocument tr[data-key]').get_attribute('data-key')=='N02'
  p.locator('[data-document="dce"]').click();p.wait_for_selector('#diagramSvg [data-node-key]');assert p.locator('#nfeFinalAuditPanel').evaluate('(e)=>e.hidden');assert not errors,errors;b.close();print('PASS consolidated UI, filters, full JSON and CSV, selection, DC-e; zero page errors')
if __name__=='__main__':run()
