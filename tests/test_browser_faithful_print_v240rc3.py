"""Vector PDF, exact selected keys, edges, page parity and no card overlap."""
from pathlib import Path
from collections import Counter
import shutil, tempfile
import fitz
from playwright.sync_api import sync_playwright
R=Path(__file__).resolve().parents[1]

def run():
 with sync_playwright() as pw:
  b=pw.chromium.launch(executable_path=shutil.which('chromium'),args=['--no-sandbox']);p=b.new_page(viewport={'width':1440,'height':900},accept_downloads=True);p.set_default_timeout(60000);errors=[];p.on('pageerror',lambda e:errors.append(str(e)));p.on('dialog',lambda d:d.accept())
  html=(R/'public/EXPLORADOR_OFFLINE_COMPLETO.html').read_text().replace("normalize(data);activateView('diagrama');", "normalize(data);window.qa={get nodes(){return nodes},get graph(){return diagramGraph},get selection(){return printSelection},goWorkflowStep,printable,renderDiagram,diagramTitle};activateView('diagrama');",1)
  p.set_content(html,wait_until='load');p.wait_for_selector('#diagramSvg [data-node-key]');p.locator('#printAdvanced').evaluate('(e)=>e.open=true')
  def scenario(mode,paper,orient,output='diagram',mono='color',font='10',save=None):
   data=p.evaluate('''mode=>{const a=qa.nodes,s=qa.selection,ns=new Set();if(mode==='all')a.forEach(n=>ns.add(n.key));else if(mode==='small'){for(const id of ['M01','N01','N02','N04','Q01']){const n=a.find(n=>n.id===id);if(n)ns.add(n.key)}}else if(mode==='icms'||mode==='ibs'){const root=a.find(n=>mode==='icms'?n.id==='N01':n.tag==='IBSCBS');ns.add(root.key);for(const n of a)if(s.ancestors(n.key).includes(root.key))ns.add(n.key)}else a.slice(0,24).forEach(n=>ns.add(n.key));s.changeKeys([...s.selected],false);s.changeKeys([...ns],true);return a.filter(n=>ns.has(n.key)).map(n=>({k:n.key,t:n.tag}));}''',mode)
   expected={x['k'] for x in data};assert expected
   if mode=='small' and output=='diagram':
    p.evaluate('''keys=>{qa.goWorkflowStep('diagrama');document.getElementById('diagramMode').value='horizontal';document.getElementById('diagramOnlySelected').checked=true;for(const k of keys)for(const a of qa.selection.ancestors(k))qa.graph.open.add(a);qa.renderDiagram()}''',list(expected))
    screen=p.locator('#diagramSvg [data-node-key]').evaluate_all('es=>Object.fromEntries(es.map(e=>[e.dataset.nodeKey,e.querySelector(\"rect\").getAttribute(\"fill\")]))');assert expected<=set(screen)
   p.evaluate('''([paper,orient,output,mono,font])=>{for(const [id,v] of Object.entries({pageSize:paper,pageOrient:orient,printOutputKind:output,printDiagramFormat:'faithful',printVisibility:'all',printFit:'real',printColor:mono,printFont:font}))document.getElementById(id).value=v;document.getElementById('printMap').checked=output==='moc';qa.goWorkflowStep('impressao');qa.printable();}''',[paper,orient,output,mono,font])
   fs=p.locator('#printDocument [data-integrated-section='+('map' if output=='moc' else 'diagram')+'] figure[data-layout=faithful]');assert fs.count()>0
   assert Counter(fs.locator('[data-integrated-key]').evaluate_all('es=>es.map(e=>e.dataset.integratedKey)'))==Counter(expected)
   assert not fs.locator('[data-context=true], [data-diagram-check], [data-expand-key]').count()
   assert fs.locator('[data-map-key]').count()==(len(expected) if output=='moc' else 0)
   if mode=='small' and output=='diagram':
    printed=fs.locator('[data-integrated-key]').evaluate_all('es=>Object.fromEntries(es.map(e=>[e.dataset.integratedKey,e.querySelector(\"rect\").getAttribute(\"fill\")]))');assert printed=={k:screen[k] for k in expected}
   assert fs.locator('[data-integrated-key]').evaluate_all('''es=>es.every(e=>e.querySelector('text').textContent===qa.diagramTitle(qa.nodes.find(n=>n.key===e.dataset.integratedKey)))''')
   edges=set(fs.locator('[data-print-edge]').evaluate_all('es=>es.map(e=>e.dataset.printEdge)'));cross=set(fs.locator('[data-continuation-edge]').evaluate_all('es=>es.map(e=>e.dataset.continuationEdge)'))
   wanted=set(p.evaluate('''ks=>{const s=new Set(ks);return ks.flatMap(k=>{const p=qa.graph.parent.get(k);return s.has(p)?[p+'|'+k]:[]})}''',list(expected)));assert edges|cross==wanted and not edges&cross
   assert fs.evaluate_all('''els=>els.every(f=>{const s=f.querySelector('svg'),v=s.viewBox.baseVal,rs=[...s.querySelectorAll('g[data-integrated-key]')].map(g=>{const m=g.transform.baseVal.getItem(0).matrix,r=g.querySelector('rect');return {x:m.e,y:m.f,w:+r.getAttribute('width'),h:+r.getAttribute('height')}});return rs.every((a,i)=>a.x>=0&&a.y>=0&&a.x+a.w<=v.width+.01&&a.y+a.h<=v.height+.01&&rs.every((b,j)=>i===j||a.x+a.w<=b.x+.01||b.x+b.w<=a.x+.01||a.y+a.h<=b.y+.01||b.y+b.h<=a.y+.01));})''')
   assert p.locator('#printPreviewRender figure[data-layout=faithful]').count()==fs.count()
   preview=p.locator('#printPreviewRender .physical-preview').count();assert preview>0
   with p.expect_download(timeout=90000) as d:p.locator('#btnDownloadPdf').click()
   with fitz.open(d.value.path()) as pdf:
    assert len(pdf)==preview,(mode,len(pdf),preview);assert all(not pg.get_images() for pg in pdf);assert all(pg.get_text().strip() for pg in pdf)
    text='\n'.join(pg.get_text() for pg in pdf);assert 'fragmento F1/' in text
    for pg in pdf:assert all(w[0]>=-1 and w[1]>=-1 and w[2]<=pg.rect.width+1 and w[3]<=pg.rect.height+1 for w in pg.get_text('words'))
    if mode=='small':assert 'ICMS00' in text and 'ICMS20' in text
    if mode=='small' and output=='diagram':assert 'infNFe' not in text
    if save:pdf[0].get_pixmap(matrix=fitz.Matrix(1.3,1.3)).save(save)
    print('PASS',mode,paper,orient,output,len(expected),'registros',fs.count(),'fragmentos',len(pdf),'páginas',len(cross),'continuações',flush=True)
  scenario('small','A4','landscape',save=str(Path(tempfile.gettempdir())/'faithful-small.png'));scenario('small','A4','portrait','moc');scenario('icms','A3','landscape',font='9');scenario('ibs','A3','portrait',mono='bw',font='12');scenario('all','A4','landscape');
  p.evaluate("qa.goWorkflowStep('diagrama')");p.locator('[data-document=dce]').click();p.wait_for_function("qa.nodes.some(n=>n.tag==='DCe')");scenario('other','A4','landscape');p.evaluate("qa.goWorkflowStep('diagrama')");p.locator('[data-document=cte]').click();p.wait_for_function("qa.nodes.some(n=>n.tag==='infCte')");scenario('other','A3','landscape')
  assert not errors,errors;b.close()
if __name__=='__main__':run()
