from pathlib import Path
import re, shutil, tempfile
from playwright.sync_api import sync_playwright
R=Path(__file__).resolve().parents[1]/'public'
def run():
 with sync_playwright() as pw:
  b=pw.chromium.launch(executable_path=shutil.which('chromium'),args=['--no-sandbox']);p=b.new_page(viewport={'width':1500,'height':900},accept_downloads=True);p.set_default_timeout(8000);errors=[];p.on('pageerror',lambda e:errors.append(str(e)))
  p.set_content((R/'EXPLORADOR_OFFLINE_COMPLETO.html').read_text(),wait_until='load');p.wait_for_selector('#diagramSvg [data-node-key]');assert p.locator('#view-diagrama').is_visible();assert not p.locator('#diagramGroup').is_visible();assert not p.locator('#diagramSearch').is_visible();p.locator('#diagramSearchPanel summary').click();p.wait_for_selector('#diagramSvg [data-node-key]');
  def count():return int(re.search(r'(\d+) selecionados',p.locator('#mocCount').text_content())[1])
  def reveal(k):
   p.locator('#diagramSearch').fill(k);p.locator(f'[data-result-reveal="{k}"]').click()
  def mark(k):
   p.locator('#diagramSearch').fill(k);p.locator(f'[data-result-check="{k}"]').check()
  assert count()==0
  for k in ('I05','I08','N02','N04','Q01'):
   reveal(k);mark(k)
  assert count()==5
  p.locator('#diagramToMocSelected').click();assert not p.locator('#searchMoc').is_visible();assert not p.locator('#mocSelectFiltered').is_visible();p.locator('#mocAdvanced summary').click();assert p.locator('#searchMoc').is_visible();p.locator('#mocAdvanced summary').click();assert p.locator('#mocOnlySelected').is_checked();assert p.locator('[data-moc-print="I05"]').is_checked();assert p.locator('[data-moc-print="S01"]').count()==0;assert p.locator('[data-moc-print="H01"]').count()==1 and not p.locator('[data-moc-print="H01"]').is_checked()
  p.locator('[data-moc-toggle="I01"]').click();assert p.locator('[data-moc-print="I05"]').count()==0;assert count()==5
  p.locator('#mocToDiagramIntegrated').click();p.wait_for_function('!document.querySelector("#diagramSvg [data-node-key=I05]")');assert p.locator('#diagramOnlySelected').is_checked()
  p.locator('#diagramToMocSelected').click();p.locator('[data-moc-toggle="I01"]').click();assert p.locator('[data-moc-print="I05"]').is_checked();assert count()==5
  p.locator('[data-moc-toggle="I01"]').click();p.locator('#mocPrintSelected').click();assert not p.locator('#printMargin').is_visible();p.locator('#printAdvanced summary').click();assert p.locator('#printMargin').is_visible();p.locator('#printAdvanced summary').click();p.locator('#printOutputKind').select_option('both');p.locator('#printVisibility').select_option('visible');assert p.locator('#printDocument [data-integrated-section=moc] tr[data-key=I05]').count()==0;assert p.locator('#printDocument [data-integrated-section=diagram] svg').count()>0
  p.locator('#printVisibility').select_option('all');assert p.locator('#printDocument [data-integrated-section=moc] tr[data-key=I05]').count()==1;assert p.locator('#printDocument [data-integrated-section=diagram] [data-integrated-key=I05]').count()>0
  import fitz
  for mode in ['moc','diagram','both']:
   p.locator('#printOutputKind').select_option(mode)
   with p.expect_download() as dl:p.locator('#btnDownloadPdf').click()
   out=Path(tempfile.gettempdir())/f'dfe-v2331-{mode}.pdf';dl.value.save_as(out)
   with fitz.open(out) as pdf:
    text=' '.join(x.get_text() for x in pdf);assert 'V2.3.31' in text and 'I05' in text and 'N02' in text,(mode,text[:1000]);print(mode,len(pdf),'páginas',flush=True)
  p.locator('[data-document="dce"]').click();assert count()==0;assert p.locator('#view-diagrama').is_visible();p.locator('#diagramToMocSelected').click();assert count()==0
  # Exercise each embedded document and verify both views share its own selection.
  families={'cteos':'cte','gtve':'cte','bpetm':'bpe','bpeta':'bpe'}
  import json
  for f in sorted(R.glob('data/*/catalogo_atual.json')):
   d=f.parent.name;g=families.get(d,d);p.locator(f'[data-document="{g}"]').click()
   if d!=g:p.locator('#documentVariant').select_option(d)
   n=len(json.loads(f.read_text())['nodes']);p.wait_for_function('n=>document.querySelector("#mocCount").textContent.includes("de "+n+" registros")',arg=n);assert count()==0
   assert p.locator('#view-diagrama').is_visible();p.locator('#diagramOnlySelected').uncheck();p.wait_for_selector('#diagramSvg [data-diagram-check]');first=p.locator('#diagramSvg [data-diagram-check]').first;key=first.get_attribute('data-diagram-check');first.click();assert count()==1
   p.locator('#diagramToMocSelected').click();assert p.locator(f'[data-moc-print="{key}"]').is_checked();p.locator('#mocToDiagramIntegrated').click();p.locator('#view-diagrama [data-select-command=clear]').click();assert count()==0;print(d,n,'OK',flush=True)
  p.locator('[data-document="nfe"]').click();assert count()==5;p.locator('#diagramOnlySelected').uncheck();p.locator('#diagramSearchPanel').evaluate('(e)=>e.open=false');p.set_viewport_size({'width':390,'height':844});assert p.locator('#diagramViewport').bounding_box()['width']<=390;p.screenshot(path='/tmp/dfe31-mobile.png');p.set_viewport_size({'width':1440,'height':900});p.screenshot(path='/tmp/dfe31-desktop.png');assert not errors,errors;print('PASS: integração, expansão, seleção, PDF, isolamento NF-e/DC-e; erros JS: 0.',flush=True);b.close()
if __name__=='__main__':run()
