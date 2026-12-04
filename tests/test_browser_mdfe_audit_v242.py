"""MDF-e audit with real PDF, exact selection, and stale catalog rejection."""
from pathlib import Path
import shutil,fitz
from playwright.sync_api import sync_playwright
R=Path(__file__).resolve().parents[1]
def run():
 with sync_playwright() as pw:
  b=pw.chromium.launch(executable_path=shutil.which('chromium'),args=['--no-sandbox']);p=b.new_page(accept_downloads=True);p.set_default_timeout(60000);errors=[];p.on('pageerror',lambda e:errors.append(str(e)))
  html=(R/'public/EXPLORADOR_OFFLINE_COMPLETO.html').read_text().replace("normalize(data);activateView('diagrama');", "normalize(data);window.qa={get nodes(){return nodes},get audit(){return mdfeAudit},get selection(){return printSelection},get graph(){return diagramGraph},get data(){return data},normalize,goWorkflowStep,printable};activateView('diagrama');",1)
  p.set_content(html,wait_until='load');p.locator('[data-document=mdfe]').click();p.wait_for_function("qa.data.metadata.documentId==='mdfe'")
  a=p.evaluate("JSON.parse(document.getElementById('mdfeAuditSeed').textContent)")
  assert not p.locator('#mdfeAuditPanel').evaluate('(e)=>e.hidden')
  if a['status']!='comparacao-executada':
   assert p.evaluate('qa.audit===null') and 'desatualizado' in p.locator('#mdfeAuditSummary').text_content()
   assert not errors,errors;b.close();print('PASS: MDF-e diagnóstico pendente não aplicado');return
  assert p.evaluate('qa.audit!==null')
  keys=p.evaluate("qa.nodes.filter(n=>n.mdfeAudit?.parentCorrection).map(n=>n.key)")
  assert len(keys)==a['corrections']
  if a['catalogSourceHash']=='6397e36096f1e51591fa50c9163a33689af19707f0afed1f9fafac7b476cccd5':
   assert len(keys)==3
   assert p.evaluate("qa.nodes.some(n=>n.tag==='infNFePresParcial'&&n.xpath.endsWith('/mdfe:infNFePrestParcial')&&qa.nodes.find(x=>x.id===n.parent).tag==='infCTe')")
   assert p.evaluate("qa.nodes.some(n=>n.tag==='chNFe'&&n.xpath?.endsWith('/mdfe:infNFePrestParcial/mdfe:chNFe')&&qa.nodes.find(x=>x.id===n.parent).tag==='infNFePresParcial')")
  p.locator('#mdfeAuditPanel').evaluate('(e)=>e.open=true');p.locator('#mdfeAuditFilter').evaluate("e=>{e.value='vinculo';e.dispatchEvent(new Event('change'))}")
  assert f"{len(keys)} registros encontrados" in p.locator('#mdfeAuditRows').text_content()
  if not keys:keys=p.evaluate("qa.nodes.filter(n=>n.mdfeAudit?.status==='correspondente').slice(0,2).map(n=>n.key)")
  assert keys
  tags=p.evaluate("keys=>qa.nodes.filter(n=>keys.includes(n.key)).map(n=>n.tag)",keys)
  p.evaluate("keys=>{qa.selection.changeKeys([...qa.selection.selected],false);qa.selection.changeKeys(keys,true);qa.goWorkflowStep('impressao');document.getElementById('printOutputKind').value='both';document.getElementById('printDiagramFormat').value='faithful-compact';qa.printable()}",keys)
  assert set(p.locator('#printDocument [data-integrated-section=moc] tr[data-key]').evaluate_all('es=>es.map(e=>e.dataset.key)'))==set(keys)
  with p.expect_download() as d:p.locator('#btnDownloadPdf').click()
  with fitz.open(d.value.path()) as pdf:
   text='\n'.join(pg.get_text() for pg in pdf);assert all(t in text for t in (*tags,'V'+(R/'VERSION').read_text().strip()))
  p.evaluate("()=>{const c=structuredClone(qa.data);c.nodes[0].tag='alterado';qa.normalize(c)}")
  assert p.evaluate('qa.audit===null') and 'desatualizado' in p.locator('#mdfeAuditSummary').text_content()
  assert not errors,errors;b.close()
 print('PASS: MDF-e, 3 vínculos, grafia MOC/XML, filtro, PDF estrito e rejeição de catálogo alterado.')
if __name__=='__main__':run()
