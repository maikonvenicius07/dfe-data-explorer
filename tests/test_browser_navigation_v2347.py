"""Zoom without replacing DOM, search pagination, fullscreen and strict PDF geometry."""
from pathlib import Path
import shutil
from playwright.sync_api import sync_playwright
import fitz
R=Path(__file__).resolve().parents[1]/'public'
def run():
 with sync_playwright() as pw:
  b=pw.chromium.launch(executable_path=shutil.which('chromium'),args=['--no-sandbox']);p=b.new_page(viewport={'width':1440,'height':900},accept_downloads=True);p.set_default_timeout(15000);errors=[];p.on('pageerror',lambda e:errors.append(str(e)))
  p.set_content((R/'EXPLORADOR_OFFLINE_COMPLETO.html').read_text(),wait_until='load');p.wait_for_selector('#diagramSvg [data-node-key]')
  assert p.locator('#zoomIn').is_visible() and not p.locator('#diagramAdvanced').evaluate('(e)=>e.open')
  p.locator('#diagramSearchPanel summary').click();p.locator('#diagramSearch').fill('N02');p.locator('[data-result-reveal="N02"]').click();p.locator('[data-result-check="N02"]').check();p.locator('#diagramSearchPanel summary').click()
  p.evaluate('window.originalNode=document.querySelector(\'#diagramSvg [data-node-key="N02"]\')');p.locator('#zoomIn').click();assert p.locator('#zoomReset').text_content()=='125%';assert p.evaluate('originalNode===document.querySelector(\'#diagramSvg [data-node-key="N02"]\')')
  assert p.locator('#diagramSvg [data-diagram-check="N02"]').get_attribute('aria-checked')=='true'
  p.locator('#zoomReset').click();assert p.locator('#zoomReset').text_content()=='100%'
  p.locator('#diagramViewport').focus();p.keyboard.press('+');assert p.locator('#zoomReset').text_content()=='125%';p.keyboard.press('0')
  p.locator('#diagramFullscreen').click();p.wait_for_function('document.fullscreenElement?.id==="diagramFrame"');assert p.locator('#zoomIn').is_visible();p.locator('#diagramExitFullscreen').click();p.wait_for_function('!document.fullscreenElement')
  p.locator('#diagramSearchPanel summary').click();p.locator('#diagramSearch').fill('a');assert p.locator('#diagramSearchNext').is_enabled();first=p.locator('[data-result-check]').first.get_attribute('data-result-check');p.locator('#diagramSearchNext').click();assert p.locator('[data-result-check]').first.get_attribute('data-result-check')!=first;p.locator('#diagramSearchPrev').click();assert p.locator('[data-result-check]').first.get_attribute('data-result-check')==first
  p.locator('#diagramSearch').fill('N01');p.locator('[data-result-check="N01"]').check();p.locator('#diagramSearchPanel summary').click();p.locator('button[data-flow-step="impressao"]').click();p.locator('#printOutputKind').select_option('diagram');p.locator('#printAdvanced summary').click();p.locator('#printDiagramFormat').select_option('screen')
  assert set(p.locator('#printDocument [data-integrated-key]').evaluate_all('(els)=>els.map(e=>e.dataset.integratedKey)'))=={'N01','N02'}
  edges=p.locator('#printDocument [data-print-edge]').evaluate_all('(els)=>els.map(e=>e.getAttribute("d"))');assert edges and all(' H' in x and ' V' in x and ' C' not in x for x in edges)
  with p.expect_download() as dl:p.locator('#btnDownloadPdf').click()
  with fitz.open(dl.value.path()) as doc:
   text='\n'.join(pg.get_text() for pg in doc);assert 'ICMS00' in text and ('V'+(R.parent/'VERSION').read_text().strip().split('-')[0]) in text and 'infNFe' not in text
  # Multi-page branch report: exact set, no implicit ancestors, title unbroken.
  p.locator('button[data-flow-step="diagrama"]').click();p.locator('#diagramSearchPanel summary').click();p.locator('#diagramSearch').fill('N02');p.locator('[data-result-branch="N02"]').click();p.locator('#diagramSearch').fill('ICMS20');p.locator('[data-result-branch]').first.click();p.locator('#diagramSearchPanel summary').click()
  p.locator('button[data-flow-step="impressao"]').click();p.locator('#printOutputKind').select_option('moc');expected=set(p.locator('#printDocument tr[data-key]').evaluate_all('(els)=>els.map(e=>e.dataset.key)'));assert len(expected)>10
  p.locator('#pageOrient').select_option('portrait');p.locator('#printOutputKind').select_option('diagram');p.locator('#printDiagramFormat').evaluate('(e)=>{e.value="horizontal";e.dispatchEvent(new Event("change"))}')
  assert p.locator('#printDocument figure.print-graph-horizontal').count()>1
  actual=set(p.locator('#printDocument [data-integrated-key]').evaluate_all('(els)=>els.map(e=>e.dataset.integratedKey)'));assert actual==expected and not actual.intersection({'ROOT','A01','H01','M01'})
  with p.expect_download() as dl:p.locator('#btnDownloadPdf').click()
  with fitz.open(dl.value.path()) as doc:
   text='\n'.join(pg.get_text() for pg in doc);assert len(doc)>1 and 'ICMS00' in text and 'ICMS20' in text
  p.locator('button[data-flow-step="diagrama"]').click();p.set_viewport_size({'width':390,'height':844});assert p.locator('#zoomIn').is_visible();assert p.locator('#diagramFrame').evaluate('(e)=>e.clientWidth')<=390
  assert not errors,errors;b.close();print('PASS: zoom DOM, keyboard, fullscreen, search pagination, strict orthogonal PDF, mobile viewport; zero JS errors')
if __name__=='__main__':run()
