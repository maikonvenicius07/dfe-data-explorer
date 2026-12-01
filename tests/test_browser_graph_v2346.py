from pathlib import Path
import shutil
from playwright.sync_api import sync_playwright
R=Path(__file__).resolve().parents[1]/'public'
def run():
 with sync_playwright() as pw:
  b=pw.chromium.launch(executable_path=shutil.which('chromium'),args=['--no-sandbox']);p=b.new_page(viewport={'width':1440,'height':900});p.set_default_timeout(10000);errors=[];p.on('pageerror',lambda e:errors.append(str(e)))
  p.set_content((R/'EXPLORADOR_OFFLINE_COMPLETO.html').read_text(),wait_until='load');p.wait_for_selector('#diagramSvg [data-node-key]')
  p.locator('#diagramSearchPanel summary').click();p.locator('#diagramSearch').fill('N02');p.locator('[data-result-reveal="N02"]').click();p.locator('#diagramSearchPanel summary').click()
  node=p.locator('#diagramSvg [data-node-key="N02"]');assert node.count()==1
  check=node.locator('[data-diagram-check]');check.click();assert check.get_attribute('aria-checked')=='true'
  expand=node.locator('[data-expand-key]');expand.focus();expand.press('Enter');assert expand.get_attribute('aria-expanded')=='true';assert p.locator('#diagramSvg [data-diagram-edge^="N02|"]').count()>0
  expand.press('Enter');assert expand.get_attribute('aria-expanded')=='false';assert check.get_attribute('aria-checked')=='true'
  p.locator('#diagramOnlySelected').check();assert p.locator('#diagramSvg [data-diagram-check][aria-checked="true"]').count()==1
  p.locator('#diagramToMocSelected').click();assert p.locator('#view-moc').evaluate('(e)=>e.classList.contains("active")')
  p.locator('button[data-flow-step="impressao"]').click();p.locator('#printVisibility').select_option('all');assert p.locator('#printDocument tr[data-key]').count()==1;assert p.locator('#printDocument tr[data-key]').get_attribute('data-key')=='N02'
  p.locator('button[data-flow-step="diagrama"]').click();assert p.locator('#diagramSvg [data-node-key="N02"] [aria-checked="true"]').count()==1
  p.locator('#diagramAdvanced > summary').click();p.locator('#diagramMode').select_option('vertical');assert p.locator('#diagramSvg [data-diagram-edge]').count()>0
  p.locator('[data-document="dce"]').click();p.wait_for_selector('#diagramSvg [data-node-key]');assert not errors,errors
  p.set_viewport_size({'width':390,'height':844});assert p.locator('#diagramViewport').evaluate('(e)=>e.clientWidth')>0
  b.close();print('PASS offline Chromium: selection, keyboard expand/collapse, MOC, strict print, return, vertical, DC-e, mobile viewport; zero JS errors')
if __name__=='__main__':run()
