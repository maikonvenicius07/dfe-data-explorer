"""Print current collapsed tree; distinguish references, hidden selection, and full MOC."""
from pathlib import Path
from collections import Counter
import os, shutil
import fitz
from playwright.sync_api import sync_playwright
R=Path(__file__).resolve().parents[1]

def run():
 with sync_playwright() as pw:
  b=pw.chromium.launch(executable_path=shutil.which('chromium'),args=['--no-sandbox']);p=b.new_page(viewport={'width':1440,'height':900},accept_downloads=True);p.set_default_timeout(60000);errors=[];p.on('pageerror',lambda e:errors.append(str(e)))
  html=(R/'public/EXPLORADOR_OFFLINE_COMPLETO.html').read_text().replace("normalize(data);activateView('diagrama');", "normalize(data);window.qa={get nodes(){return nodes},get graph(){return diagramGraph},get selection(){return printSelection},goWorkflowStep,printable,renderDiagram,diagramSubset,currentDiagramPrintScope};activateView('diagrama');",1)
  p.set_content(html,wait_until='load');p.wait_for_selector('#diagramSvg [data-node-key]')
  result=p.evaluate('''()=>{const root=qa.nodes.find(n=>n.id==='N01'),det=qa.nodes.find(n=>n.id==='H01'),s=qa.selection,g=qa.graph;const keys=qa.nodes.filter(n=>n.key===det.key||n.key===root.key||s.ancestors(n.key).includes(root.key)).map(n=>n.key);s.changeKeys([...s.selected],false);s.changeKeys(keys,true);g.open.clear();for(const k of s.ancestors(root.key))g.open.add(k);g.open.add(root.key);document.getElementById('diagramOnlySelected').checked=true;qa.renderDiagram();return {keys,visible:qa.currentDiagramPrintScope().rows.map(n=>n.key),refs:qa.diagramSubset().items.filter(e=>!s.selected.has(e.n.key)).map(e=>e.n.key)};}''')
  print('selection',len(result['keys']),'visible',len(result['visible']),'refs',len(result['refs']),flush=True)
  p.evaluate('''()=>{for(const [id,v] of Object.entries({pageSize:'A4',pageOrient:'landscape',printOutputKind:'diagram',printDiagramFormat:'screen-view',printVisibility:'all',printFit:'real',printFont:'10'}))document.getElementById(id).value=v;qa.goWorkflowStep('impressao');qa.printable()}''')
  doc=p.locator('#printDocument [data-integrated-section=diagram]');print(doc.inner_text()[:300],flush=True)
  f=doc.locator('figure[data-layout=screen-view]');assert f.count()==1,'overview did not fit'
  assert Counter(f.locator('[data-integrated-key]').evaluate_all('es=>es.map(e=>e.dataset.integratedKey)'))==Counter(result['visible'])
  assert set(f.locator('[data-navigation-reference]').evaluate_all('es=>es.map(e=>e.dataset.navigationReference)'))==set(result['refs'])
  assert p.evaluate('qa.selection.count()')==len(result['keys'])
  assert p.locator('#printPreviewRender .physical-preview').count()==1
  with p.expect_download() as d:p.locator('#btnDownloadPdf').click()
  with fitz.open(d.value.path()) as pdf:
   print('PDF pages',len(pdf),flush=True);assert len(pdf)==1;page=pdf[0];txt=page.get_text();assert all(t in txt for t in ['ICMS00','ICMS20','ICMSSN900','NFe','Referência','não marcado']);assert 'Valor da BC do ICMS' not in txt;assert not page.get_images();assert all(w[0]>=0 and w[1]>=0 and w[2]<=page.rect.width+1 and w[3]<=page.rect.height+1 for w in page.get_text('words'))
   if os.environ.get('DFE_RC5_SAMPLE'):
    path=os.environ['DFE_RC5_SAMPLE'];shutil.copyfile(d.value.path(),path);page.get_pixmap(matrix=fitz.Matrix(1.5,1.5)).save('/tmp/rc5-overview.png')
  # Map alone uses the same visual scope and MOC still contains the complete selection.
  p.evaluate("document.getElementById('printOutputKind').value='moc';document.getElementById('printMap').checked=true;qa.printable()")
  assert p.locator('#printDocument [data-integrated-section=map] [data-map-key]').count()==len(result['visible'])
  assert p.locator('#printDocument [data-integrated-section=moc] tr[data-key]').count()==len(result['keys'])
  # Portrait or a large view must paginate instead of silently shrinking or omitting selected visible nodes.
  p.evaluate("document.getElementById('printOutputKind').value='diagram';document.getElementById('pageOrient').value='portrait';qa.printable()")
  assert Counter(p.locator('#printDocument [data-integrated-section=diagram] [data-integrated-key]').evaluate_all('es=>es.map(e=>e.dataset.integratedKey)'))==Counter(result['visible'])
  with p.expect_download() as d:p.locator('#btnDownloadPdf').click()
  with fitz.open(d.value.path()) as pdf: assert len(pdf)==p.locator('#printPreviewRender .physical-preview').count()
  p.evaluate("document.getElementById('pageOrient').value='landscape';qa.printable()")
  # Complete table remains independent of the collapsed graphic.
  p.evaluate("document.getElementById('printOutputKind').value='both';qa.printable()")
  assert p.locator('#printDocument [data-integrated-section=moc] tr[data-key]').count()==len(result['keys'])
  assert p.locator('#printDocument [data-integrated-section=diagram] [data-integrated-key]').count()==len(result['visible'])
  # Reopen one modality and verify that its descendants become visible, without changing selection.
  p.evaluate("qa.goWorkflowStep('diagrama');qa.graph.open.add(qa.nodes.find(n=>n.id==='N02').key);qa.renderDiagram();qa.goWorkflowStep('impressao');document.getElementById('printOutputKind').value='diagram';qa.printable()")
  assert p.locator('#printDocument [data-integrated-section=diagram] [data-integrated-key]').count()>len(result['visible']);assert p.evaluate('qa.selection.count()')==len(result['keys'])
  # Full compact mode still includes all selected rows.
  p.evaluate("document.getElementById('printDiagramFormat').value='faithful-compact';qa.printable()")
  assert p.locator('#printDocument [data-integrated-section=diagram] [data-integrated-key]').count()==len(result['keys'])
  p.evaluate("document.getElementById('printDiagramFormat').value='screen-view';qa.graph.open.clear();qa.printable()")
  assert p.locator('#btnDownloadPdf').is_disabled();assert p.evaluate('qa.selection.count()')==len(result['keys'])
  assert not errors,errors;b.close()
  print('PASS current view, one-page PDF, navigation references, full MOC, reopening, complete compact mode.')
if __name__=='__main__':run()
