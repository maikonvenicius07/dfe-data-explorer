"""Horizontal printing: deep selected branches, exact primary coverage and paper geometry."""
from pathlib import Path
from collections import Counter
import shutil, os
import fitz
from playwright.sync_api import sync_playwright
R=Path(__file__).resolve().parents[1]

def run():
 with sync_playwright() as pw:
  b=pw.chromium.launch(executable_path=shutil.which('chromium'),args=['--no-sandbox']);p=b.new_page(viewport={'width':1440,'height':900},accept_downloads=True);p.set_default_timeout(30000);errors=[];p.on('pageerror',lambda e:errors.append(str(e)))
  html=(R/'public/EXPLORADOR_OFFLINE_COMPLETO.html').read_text().replace("normalize(data);activateView('diagrama');", "normalize(data);window.qa={nodes,diagramGraph,printSelection,goWorkflowStep,printable};activateView('diagrama');",1)
  p.set_content(html,wait_until='load');p.wait_for_selector('#diagramSvg [data-node-key]')
  data=p.evaluate('''()=>{const target=qa.nodes.find(n=>n.tag==='vCBSMonoRet');if(!target)throw Error('Campo esperado ausente');const chain=[target.key,...qa.printSelection.ancestors(target.key)];const keys=new Set(chain.filter(k=>!['ROOT','A01','H01','M01'].includes(k)));for(const n of qa.nodes){if(keys.has(qa.printSelection.parent.get(n.key)))keys.add(n.key);}for(const n of qa.nodes.filter(n=>['NCM','CFOP','ICMS00','ICMS20'].includes(n.tag)))keys.add(n.key);return qa.nodes.filter(n=>keys.has(n.key)&&!['ROOT','A01','H01','M01'].includes(n.key)).map(n=>({key:n.key,tag:n.tag}));}''')
  expected={x['key'] for x in data};assert len(expected)>15 and any(x['tag']=='vCBSMonoRet' for x in data)
  p.evaluate('''keys=>{qa.printSelection.changeKeys(keys,true);qa.goWorkflowStep('impressao')}''',list(expected))
  p.locator('#printAdvanced').evaluate('(e)=>e.open=true');p.locator('#printFit').select_option('real');p.locator('#printVisibility').select_option('all');p.locator('#printOutputKind').select_option('diagram');p.locator('#printDiagramFormat').select_option('horizontal')
  for paper,orient in [('A4','portrait'),('A4','landscape'),('A3','portrait'),('A3','landscape')]:
   p.locator('#pageSize').select_option(paper);p.locator('#pageOrient').select_option(orient)
   figs=p.locator('#printDocument figure[data-layout=horizontal]');assert figs.count()>1
   primary=figs.locator('[data-reference=false]').evaluate_all('es=>es.map(e=>e.dataset.integratedKey)');assert Counter(primary)==Counter(expected)
   assert set(figs.locator('[data-integrated-key]').evaluate_all('es=>es.map(e=>e.dataset.integratedKey)'))==expected
   assert figs.locator('[data-context=true]').count()==0
   assert sum(int(x) for x in figs.evaluate_all('es=>es.map(e=>e.dataset.primaryCount)'))==len(expected)
   assert figs.evaluate_all('''els=>els.every(f=>{const s=f.querySelector('svg'),v=s.viewBox.baseVal,rs=[...s.querySelectorAll('g[data-integrated-key]')].map(g=>{const m=g.transform.baseVal.getItem(0).matrix,r=g.querySelector('rect');return {x:m.e,y:m.f,w:+r.getAttribute('width'),h:+r.getAttribute('height')}});return rs.every((a,i)=>a.x>=0&&a.y>=0&&a.x+a.w<=v.width+.01&&a.y+a.h<=v.height+.01&&rs.every((b,j)=>i===j||a.x+a.w<=b.x+.01||b.x+b.w<=a.x+.01||a.y+a.h<=b.y+.01||b.y+b.h<=a.y+.01));})''')
   # Every repeated reference has a direct selected child in the same fragment.
   assert figs.evaluate_all('''fs=>fs.every(f=>[...f.querySelectorAll('[data-reference=true]')].every(r=>[...f.querySelectorAll('[data-print-edge]')].some(e=>e.dataset.printEdge.startsWith(r.dataset.integratedKey+'|'))))''')
   # Every selected direct parent-child edge survives somewhere in the report.
   edges=set(figs.locator('[data-print-edge]').evaluate_all('es=>es.map(e=>e.dataset.printEdge)'))
   wanted=set(p.evaluate('''ks=>{const s=new Set(ks);return ks.flatMap(k=>{const p=qa.printSelection.parent.get(k);return s.has(p)?[p+'|'+k]:[]})}''',list(expected)));assert edges==wanted
   min_font=min(float(x) for x in figs.evaluate_all('es=>es.map(e=>e.dataset.minTagPt)'));assert min_font>=8 or 'abaixo de 8 pt' in figs.all_text_contents().__str__()
   preview=p.locator('#printPreviewRender .physical-preview');assert preview.count()>0
   with p.expect_download() as dl:p.locator('#btnDownloadPdf').click()
   with fitz.open(dl.value.path()) as pdf:
    lines={''.join(s['text'] for s in l['spans']).strip() for pg in pdf for bl in pg.get_text('dict')['blocks'] if 'lines' in bl for l in bl['lines']};assert all(x['tag'] in lines for x in data)
    assert all(pg.rect.contains(fitz.Rect(s['bbox'])) for pg in pdf for bl in pg.get_text('dict')['blocks'] if 'lines' in bl for l in bl['lines'] for s in l['spans'])
    assert len(pdf)==preview.count(),(len(pdf),preview.count());print('PASS',paper,orient,len(expected),'records',figs.count(),'fragments',len(pdf),'pages',round(min_font,2),'min tag pt',flush=True)
    if paper=='A4' and orient=='portrait' and os.environ.get('DFE_QA_DIR'):pdf[0].get_pixmap(matrix=fitz.Matrix(1.3,1.3)).save(str(Path(os.environ['DFE_QA_DIR'])/'horizontal49.png'))
  assert not errors,errors;b.close()
if __name__=='__main__':run()
