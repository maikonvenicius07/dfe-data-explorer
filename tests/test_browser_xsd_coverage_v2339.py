"""Offline browser regression: complete evidence export and preserved PDF selection."""
from pathlib import Path
import csv,json,shutil
from playwright.sync_api import sync_playwright
import fitz
R=Path(__file__).resolve().parents[1]/'public'
def run():
 with sync_playwright() as pw:
  b=pw.chromium.launch(executable_path=shutil.which('chromium'),args=['--no-sandbox']);p=b.new_page(viewport={'width':1440,'height':900},accept_downloads=True);p.set_default_timeout(15000);errors=[];p.on('pageerror',lambda e:errors.append(str(e)))
  html=(R/'EXPLORADOR_OFFLINE_COMPLETO.html').read_text().replace("location.protocol==='file:'",'true')
  p.set_content(html,wait_until='load');p.wait_for_selector('#diagramSvg [data-node-key]')
  p.locator('[data-view="atualizacoes"]').click();p.locator('summary').filter(has_text='Auditoria estrutural MOC').click()
  p.wait_for_function("document.querySelector('#nfeXsdAuditDetail').textContent.includes('Cobertura:')")
  report=json.loads((R/'data/auditoria_xsd_nfe.json').read_text());c=report['coverage']
  assert c['compared'] in (0,c['eligible'])
  assert f"{c['compared']} de {c['eligible']}" in p.locator('#nfeXsdAuditDetail').inner_text()
  with p.expect_download() as dl:p.locator('#downloadNfeAuditCsv').click()
  with open(dl.value.path(),encoding='utf-8-sig',newline='') as f:rows=list(csv.DictReader(f,delimiter=';'))
  assert len(rows)==c['projected'] and sum(x['Situação']=='aguardando-pacote' for x in rows)==c['waiting']
  with p.expect_download() as dl:p.locator('#downloadNfeAudit').click()
  assert json.loads(Path(dl.value.path()).read_text())==report
  p.locator('[data-document="nfe"]').click();p.wait_for_selector('#diagramSvg [data-node-key]')
  p.locator('#diagramSearchPanel summary').click();p.locator('#diagramSearch').fill('N01');p.locator('[data-result-reveal="N01"]').click();p.locator('[data-result-check="N01"]').check()
  p.locator('button[data-flow-step="moc"]').click();assert p.locator('#mocTables tr[data-key]').count()==1
  p.locator('button[data-flow-step="impressao"]').click();assert p.locator('#printDocument tr[data-key]').count()==1
  for kind in ('moc','diagram','both'):
   p.locator('#printOutputKind').select_option(kind)
   with p.expect_download() as dl:p.locator('#btnDownloadPdf').click()
   with fitz.open(dl.value.path()) as pdf:
    text=' '.join(x.get_text() for x in pdf);assert ('V'+(R.parent/'VERSION').read_text().strip().split('-')[0]) in text and 'ICMS' in text and not any(l.strip() in ('NFe','infNFe') for page in pdf for l in page.get_text().splitlines()),text[:1000]
   print('PASS PDF',kind,flush=True)
  assert not errors,errors;print('PASS CSV/JSON, cobertura, seleção estrita, 0 erros JS',flush=True);b.close()
if __name__=='__main__':run()
