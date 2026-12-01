"""Browser regression: documentary recovery, warning and exact selected PDF."""
from pathlib import Path
import shutil
from playwright.sync_api import sync_playwright
import fitz
R=Path(__file__).resolve().parents[1]/'public'
def run():
 with sync_playwright() as pw:
  b=pw.chromium.launch(executable_path=shutil.which('chromium'),args=['--no-sandbox']); p=b.new_page(viewport={'width':1440,'height':900},accept_downloads=True);p.set_default_timeout(12000);errors=[];p.on('pageerror',lambda e:errors.append(str(e)))
  p.set_content((R/'EXPLORADOR_OFFLINE_COMPLETO.html').read_text().replace("location.protocol==='file:'",'true'),wait_until='load');p.wait_for_selector('#diagramSvg [data-node-key]')
  p.locator('#diagramSearchPanel summary').click();p.locator('#diagramSearch').fill('VA06');p.locator('[data-result-reveal="VA06"]').click();p.locator('[data-result-check="VA06"]').check()
  assert p.locator('#diagramSvg [data-node-key="VA01"]').count()==1
  p.locator('button[data-flow-step="moc"]').click();rows=p.locator('#mocTables tr[data-key]');assert rows.count()==1 and rows.first.get_attribute('data-key')=='VA06';assert 'Complemento NT' in rows.first.inner_text()
  p.locator('button[data-flow-step="impressao"]').click();assert p.locator('#printDocument tr[data-key]').count()==1
  for kind in ('moc','diagram','both'):
   p.locator('#printOutputKind').select_option(kind)
   with p.expect_download() as dl:p.locator('#btnDownloadPdf').click()
   with fitz.open(dl.value.path()) as pdf:
    text=' '.join(' '.join(pg.get_text().split()) for pg in pdf);assert 'VA06' in text and 'xCampo' in text and 'Complemento NT' in text,(kind,text[:1500])
   if kind!='moc': assert p.locator('#printDocument [data-integrated-key]').count()==1
   print('PASS PDF',kind,flush=True)
  assert not errors,errors;b.close();print('PASS seleção estrita do atributo VA06 e avisos preservados.',flush=True)
if __name__=='__main__':run()
