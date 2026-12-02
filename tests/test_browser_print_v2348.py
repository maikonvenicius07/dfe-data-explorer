"""Real Chromium/PDF regression: compact and vertical fragment coverage, geometry and preview navigation."""
from pathlib import Path
from collections import Counter
import shutil
import fitz
from playwright.sync_api import sync_playwright
R=Path(__file__).resolve().parents[1]/'public'

def run():
 with sync_playwright() as pw:
  browser=pw.chromium.launch(executable_path=shutil.which('chromium'),args=['--no-sandbox']);p=browser.new_page(viewport={'width':1440,'height':900},accept_downloads=True);p.set_default_timeout(20000);errors=[];p.on('pageerror',lambda e:errors.append(str(e)))
  p.set_content((R/'EXPLORADOR_OFFLINE_COMPLETO.html').read_text(),wait_until='load');p.wait_for_selector('#diagramSvg [data-node-key]')
  p.locator('#diagramSearchPanel summary').click()
  for term in ['N02','ICMS20','I05','I08']:
   p.locator('#diagramSearch').fill(term)
   if term in ['N02','ICMS20']:p.locator('[data-result-branch]').first.click()
   else:p.locator(f'[data-result-check="{term}"]').check()
  p.locator('#diagramSearchPanel summary').click();p.locator('button[data-flow-step="impressao"]').click();p.locator('#printOutputKind').select_option('moc')
  expected=set(p.locator('#printDocument tr[data-key]').evaluate_all('(els)=>els.map(e=>e.dataset.key)'));assert len(expected)>10 and not expected.intersection({'ROOT','A01','H01','M01'})
  p.locator('#printAdvanced summary').click();p.locator('#pageOrient').select_option('portrait');p.locator('#printFit').select_option('real');p.locator('#printOutputKind').select_option('diagram')
  for fmt in ['vertical','compact']:
   p.locator('#printDiagramFormat').select_option(fmt)
   figs=p.locator(f'#printDocument figure[data-layout="{fmt}"]');assert figs.count()>1
   primary=figs.locator('[data-reference=false]').evaluate_all('(els)=>els.map(e=>e.dataset.integratedKey)');assert Counter(primary)==Counter(expected)
   allkeys=set(figs.locator('[data-integrated-key]').evaluate_all('(els)=>els.map(e=>e.dataset.integratedKey)'));assert allkeys==expected
   assert figs.locator('[data-context=true]').count()==0
   assert sum(int(x) for x in figs.evaluate_all('(els)=>els.map(e=>e.dataset.primaryCount)'))==len(expected)
   assert figs.evaluate_all('''els=>els.every(f=>{const s=f.querySelector('svg'),v=s.viewBox.baseVal,rs=[...s.querySelectorAll('g[data-integrated-key]')].map(g=>{const m=g.transform.baseVal.getItem(0).matrix,r=g.querySelector('rect');return {x:m.e,y:m.f,w:+r.getAttribute('width'),h:+r.getAttribute('height')}});return rs.every((a,i)=>a.x>=0&&a.y>=0&&a.x+a.w<=v.width+.01&&a.y+a.h<=v.height+.01&&rs.every((b,j)=>i===j||a.x+a.w<=b.x+.01||b.x+b.w<=a.x+.01||a.y+a.h<=b.y+.01||b.y+b.h<=a.y+.01));})''')
   assert figs.evaluate_all('els=>els.every(f=>+f.dataset.minTagPt>=8)')
   preview=p.locator('#printPreviewRender .physical-preview');assert 1<preview.count()<=figs.count(),(fmt,preview.count(),figs.count())
   if fmt=='vertical':assert preview.count()<figs.count(),(preview.count(),figs.count())
   p.locator('#printPageNext').click();p.wait_for_timeout(100);assert p.locator('#printPageSelect').input_value()=='1';p.locator('#printPagePrev').click();assert p.locator('#printPageSelect').input_value()=='0'
   with p.expect_download() as dl:p.locator('#btnDownloadPdf').click()
   with fitz.open(dl.value.path()) as doc:
    text='\n'.join(pg.get_text() for pg in doc);assert len(doc)==preview.count(),(fmt,len(doc),preview.count());assert all(t in text for t in ['ICMS00','ICMS20','NCM','CFOP']);assert 'infNFe' not in text and ('V'+(R.parent/'VERSION').read_text().strip().split('-')[0]) in text
    assert all('Diagrama ' in pg.get_text() and len(pg.get_text())>120 for pg in doc)
    assert all(pg.rect.contains(fitz.Rect(span['bbox'])) for pg in doc for block in pg.get_text('dict')['blocks'] if 'lines' in block for line in block['lines'] for span in line['spans'])
   print('PASS',fmt,len(expected),'registros únicos,',figs.count(),'fragmentos,',preview.count(),'páginas PDF, navegação e geometria',flush=True)
  assert not errors,errors;browser.close()
if __name__=='__main__':run()
