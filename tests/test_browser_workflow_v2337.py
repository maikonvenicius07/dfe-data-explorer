"""Chromium clicks: all six workflow transitions, shared state and real PDFs."""
from pathlib import Path
import re, shutil
from playwright.sync_api import sync_playwright
import fitz
R=Path(__file__).resolve().parents[1]/'public'
def run():
 with sync_playwright() as pw:
  b=pw.chromium.launch(executable_path=shutil.which('chromium'),args=['--no-sandbox']);p=b.new_page(viewport={'width':1440,'height':900},accept_downloads=True);p.set_default_timeout(12000);errors=[];p.on('pageerror',lambda e:errors.append(str(e)))
  p.set_content((R/'EXPLORADOR_OFFLINE_COMPLETO.html').read_text(),wait_until='load');p.wait_for_selector('#diagramSvg [data-node-key]')
  def step(name,keyboard=False):
   item=p.locator(f'button[data-flow-step="{name}"]');item.press('Enter') if keyboard else item.click();assert p.locator('#view-'+name).is_visible();assert item.get_attribute('aria-current')=='step';assert p.locator('#workflowSteps [aria-current=step]').count()==1
  def count():return int(re.search(r'(\d+) selecionados',p.locator('#mocCount').text_content())[1])
  def audit():return p.evaluate('''() => [...document.querySelectorAll('button')].filter(e=>!e.disabled&&e.getClientRects().length&&getComputedStyle(e).visibility==='visible'&&!e.onclick).map(e=>({id:e.id,text:e.innerText,outer:e.outerHTML.slice(0,250)}))''')
  step('impressao');assert p.locator('#btnDownloadPdf').is_disabled() and 'Nenhum elemento selecionado' in p.locator('#printDocument').inner_text();step('diagrama',True);assert count()==0
  p.locator('#diagramSearchPanel summary').click()
  for k in ('I05','I08','N02','N04','Q01'):
   p.locator('#diagramSearch').fill(k);p.locator(f'[data-result-reveal="{k}"]').click();p.locator(f'[data-result-check="{k}"]').check()
  assert count()==5
  step('moc');assert p.locator('#mocOnlySelected').is_checked();assert p.locator('[data-moc-print="I05"]').is_checked();assert p.locator('[data-moc-print="N02"]').is_checked();assert p.locator('[data-moc-print="H01"]').count()==0
  step('diagrama');p.locator('#diagramSvg [data-expand-key="I01"]').click();step('moc');assert p.locator('[data-moc-print="I05"]').count()==0
  for name in ('diagrama','impressao','moc','impressao','diagrama','moc'):
   step(name);assert count()==5;assert 'NF-e e NFC-e' in p.locator('#activeDocumentTitle').inner_text()
   if name=='diagrama':p.wait_for_function('!document.querySelector("#diagramSvg [data-node-key=I05]") && !!document.querySelector("#diagramSvg [data-node-key=N02]")')
   if name=='moc':assert p.locator('[data-moc-print="I05"]').count()==0 and p.locator('[data-moc-print="N02"]').is_checked()
   if name=='impressao':assert p.locator('#printDocument [data-integrated-section=moc] tr[data-key="I05"]').count()==1
   print('Navegação:',name,'OK; seleção 5',flush=True)
  step('diagrama');p.locator('#diagramSvg [data-expand-key="I01"]').click();step('moc');assert p.locator('[data-moc-print="I05"]').is_checked();step('diagrama');p.locator('#diagramSvg [data-expand-key="I01"]').click();step('moc')
  step('impressao');p.locator('#printVisibility').select_option('visible');assert p.locator('#printDocument tr[data-key="I05"]').count()==0
  step('moc');step('impressao');assert p.locator('#printVisibility').input_value()=='visible';p.locator('#printVisibility').select_option('all')
  for mode in ('moc','diagram','both'):
   p.locator('#printOutputKind').select_option(mode);assert p.locator('#printPreviewRender').inner_text().strip() or p.locator('#printPreviewRender svg').count()
   with p.expect_download() as dl:p.locator('#btnDownloadPdf').click()
   with fitz.open(dl.value.path()) as pdf:
    text=' '.join(x.get_text() for x in pdf);assert all(x in text for x in ('V2.3.37','NCM','CFOP','ICMS00','ICMS20','PIS')), (mode,text[:1000]);print('PDF',mode,len(pdf),'páginas',flush=True)
  findings=[]
  for name in ('diagrama','moc','impressao'):
   step(name)
   for panel in p.locator('#view-'+name+' details').all():panel.evaluate('(e)=>e.open=true')
   findings.extend((name,x) for x in audit())
  for name in ('arvore','dicionario','xsd','oracle','atualizacoes'):
   if name in ('arvore','dicionario','xsd'):
    if not p.locator('#workflowSteps').is_visible():p.locator('#view-'+prev+' [data-goto="moc"]').first.click()
    step('moc');p.locator('#view-moc details').evaluate_all('(els)=>els.forEach(e=>e.open=true)');p.locator(f'#view-moc [data-goto="{name}"]').click()
   else:p.locator(f'[data-view="{name}"]').click()
   assert p.locator('#view-'+name).is_visible();findings.extend((name,x) for x in audit());prev=name
  assert all(x['id'] in ('diagramSelectDescendants','diagramClearDescendants','diagramFindMoc','diagramFindTree') or 'data-exp=' in x['outer'] for _,x in findings),findings
  print('Inspeção: demais botões visíveis vinculados por onclick ou addEventListener.',flush=True)
  p.locator('[data-document="dce"]').click();assert count()==0;step('moc');step('impressao');step('diagrama');assert 'DC-e' in p.locator('#activeDocumentTitle').inner_text()
  p.locator('[data-document="nfe"]').click();assert count()==5;step('moc');assert p.locator('[data-moc-print="I05"]').count()==0
  p.set_viewport_size({'width':390,'height':844});step('impressao');step('diagrama');step('moc',True);assert p.locator('#workflowSteps').bounding_box()['width']<=390
  # Exercise the auxiliary commands with addEventListener, in a clean DC-e session.
  p.set_viewport_size({'width':1440,'height':900});p.locator('[data-document="dce"]').click();step('diagrama');p.locator('#diagramAdvanced').evaluate('(e)=>e.open=true');p.locator('#diagramOnlySelected').uncheck();p.locator('#diagramSvg [data-node-key]').first.click();p.locator('#diagramSelectDescendants').click();assert count()>0;p.locator('#diagramClearDescendants').click();assert count()==0
  p.locator('#diagramFindMoc').click();assert p.locator('#view-moc').is_visible();step('diagrama');p.locator('#diagramFindTree').click();assert p.locator('#view-arvore').is_visible()
  root=p.locator('#treePanel button[data-exp]').first;key=root.get_attribute('data-exp');opened=root.get_attribute('aria-expanded');root.click();assert p.locator(f'#treePanel button[data-exp="{key}"]').get_attribute('aria-expanded')!=opened;assert p.locator('#treePanel button.twisty').evaluate_all('(els)=>els.every(e=>e.textContent!=="·")')
  print('Comandos auxiliares: marcar/desmarcar ramo, localizar MOC, ficha técnica, expansão da árvore OK.',flush=True)
  assert not errors,errors;print('PASS: navegação, seleção, expansão, PDFs, documento, teclado, mobile.');
  # Check the split HTML/assets build without network navigation in the sandbox.
  q=b.new_page();web_errors=[];q.on('pageerror',lambda e:web_errors.append(str(e)))
  html=(R/'index.html').read_text();html=re.sub(r'<script src="\./[^"]+"></script>','',html);html=re.sub(r'<link rel="stylesheet" href="\./styles.css[^"]*">','',html)
  q.set_content(html,wait_until='load');q.add_style_tag(content=(R/'styles.css').read_text())
  for asset in ('documents.js','selection.js','diagram-state.js','pdf-export.js','app.js'):q.add_script_tag(content=(R/asset).read_text())
  q.wait_for_selector('#diagramSvg [data-node-key]')
  q.locator('#diagramSearchPanel summary').click();q.locator('#diagramSearch').fill('I05');q.locator('[data-result-reveal="I05"]').click();q.locator('[data-result-check="I05"]').check()
  for dest in ('moc','impressao','diagrama','impressao','moc','diagrama'):
   q.locator(f'button[data-flow-step="{dest}"]').click();assert q.locator('#view-'+dest).is_visible();assert '1 selecionados' in q.locator('#mocCount').text_content()
  assert not web_errors,web_errors;print('PASS: HTML, JS e CSS separados carregados em harness local, sem HTTP.');b.close()
if __name__=='__main__':run()
