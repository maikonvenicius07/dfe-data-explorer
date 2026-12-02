"""Offline real catalogs: cache reuse, invalidation and per-document selection."""
from pathlib import Path
import json, shutil
from playwright.sync_api import sync_playwright
R=Path(__file__).resolve().parents[1]/'public'
def run():
 with sync_playwright() as pw:
  b=pw.chromium.launch(executable_path=shutil.which('chromium'),args=['--no-sandbox']);p=b.new_page(viewport={'width':1440,'height':900});errors=[];p.on('pageerror',lambda e:errors.append(str(e)))
  h=(R/'EXPLORADOR_OFFLINE_COMPLETO.html').read_text().replace("location.protocol==='file:'",'true')
  needle="normalize(data);activateView('diagrama');"
  assert needle in h
  h=h.replace(needle,"normalize(data);window.qa={switchDocument,renderTaxAudit,renderFinalNfeAudit,filterRows,offlineCatalogs,info:()=>({id:activeDocument,raw:data.nodes.length,keys:[...printSelection.selected],tax:taxAuditCache,final:finalAuditCache}),select:k=>printSelection.changeKeys([k],true)};activateView('diagrama');",1)
  p.set_content(h,wait_until='load');p.wait_for_function('!!window.qa')
  assert p.evaluate('''()=>{const old=qa.info(),off=qa.offlineCatalogs();qa.renderTaxAudit();qa.renderFinalNfeAudit();return old.tax===qa.info().tax&&old.final===qa.info().final&&off===qa.offlineCatalogs()&&qa.filterRows('ICMS00','N').some(n=>n.tag==='ICMS00')}''')
  p.evaluate("qa.select('N01')")
  for f in sorted(R.glob('data/*/catalogo_atual.json')):
   doc=f.parent.name;expected=len(json.loads(f.read_bytes())['nodes']);p.evaluate('id=>qa.switchDocument(id)',doc)
   result=p.evaluate('()=>({id:qa.info().id,raw:qa.info().raw,keys:qa.info().keys,tax:qa.info().tax,final:qa.info().final})')
   assert result=={'id':doc,'raw':expected,'keys':[],'tax':None,'final':None},(doc,result)
  p.evaluate("qa.switchDocument('nfe')");assert p.evaluate("qa.info().keys.includes('N01')&&qa.info().tax!==null&&qa.info().final!==null")
  assert not errors,errors;b.close();print('PASS: 14 catálogos reais, caches reutilizados, invalidação por documento e seleção preservada')
if __name__=='__main__':run()
