"""Real Chromium regression: CT-e audit, strict PDF, stale source guard."""
from pathlib import Path
import shutil,fitz
from playwright.sync_api import sync_playwright
R=Path(__file__).resolve().parents[1]
def run():
 with sync_playwright() as pw:
  b=pw.chromium.launch(executable_path=shutil.which('chromium'),args=['--no-sandbox']);p=b.new_page(accept_downloads=True);p.set_default_timeout(60000);errors=[];p.on('pageerror',lambda e:errors.append(str(e)))
  html=(R/'public/EXPLORADOR_OFFLINE_COMPLETO.html').read_text().replace("normalize(data);activateView('diagrama');", "normalize(data);window.qa={get nodes(){return nodes},get audit(){return cteAudit},get selection(){return printSelection},get graph(){return diagramGraph},get data(){return data},normalize,goWorkflowStep,printable};activateView('diagrama');",1)
  p.set_content(html,wait_until='load');p.locator('[data-document=cte]').click();p.wait_for_function("qa.nodes.some(n=>n.tag==='infCte') && qa.audit!==null")
  a=p.evaluate("({count:qa.nodes.length,confirmed:qa.nodes.filter(n=>n.cteAudit?.status==='correspondente').length,keys:qa.nodes.filter(n=>n.sourceTable===1&&['nPag','idTransacao'].includes(n.tag)).map(n=>n.key)})")
  assert a['count']>0 and a['confirmed']>0 and len(a['keys'])==2
  assert p.evaluate("qa.nodes.filter(n=>n.sourceTable===1&&['nPag','idTransacao'].includes(n.tag)).every(n=>n.xpath.includes('/cte:pgto/@')&&qa.nodes.find(x=>x.id===n.parent).tag==='pgto')")
  assert not p.locator('#cteAuditPanel').evaluate('(e)=>e.hidden')
  p.locator('#cteAuditPanel').evaluate('(e)=>e.open=true');p.locator('#cteAuditFilter').evaluate("e=>{e.value='cardinalidade';e.dispatchEvent(new Event('change'))}")
  assert 'registros encontrados' in p.locator('#cteAuditRows').text_content()
  p.evaluate("keys=>{qa.selection.changeKeys([...qa.selection.selected],false);qa.selection.changeKeys(keys,true);qa.goWorkflowStep('impressao');document.getElementById('printOutputKind').value='both';document.getElementById('printDiagramFormat').value='faithful-compact';qa.printable()}",a['keys'])
  assert set(p.locator('#printDocument [data-integrated-section=moc] tr[data-key]').evaluate_all('es=>es.map(e=>e.dataset.key)'))==set(a['keys'])
  with p.expect_download() as d:p.locator('#btnDownloadPdf').click()
  with fitz.open(d.value.path()) as pdf:
   text='\n'.join(pg.get_text() for pg in pdf);assert 'nPag' in text and 'idTransacao' in text and ('V'+(R/'VERSION').read_text().strip()) in text
  p.evaluate("()=>{const c=structuredClone(qa.data);c.nodes[0].tag='alterado';qa.normalize(c)}")
  assert p.evaluate('qa.audit===null') and 'desatualizado' in p.locator('#cteAuditSummary').text_content()
  assert not errors,errors;b.close()
 print('PASS: CT-e, correção, auditoria, seleção e PDF, bloqueio de diagnóstico divergente.')
if __name__=='__main__':run()
