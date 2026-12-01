"""Regression for explicit selection: use Chromium and inspect actual PDF text."""
from pathlib import Path
import re, shutil, os
from playwright.sync_api import sync_playwright
import fitz
R=Path(__file__).resolve().parents[1]/'public'

def run():
 with sync_playwright() as pw:
  b=pw.chromium.launch(executable_path=shutil.which('chromium'),args=['--no-sandbox']);p=b.new_page(viewport={'width':1440,'height':900},accept_downloads=True);p.set_default_timeout(15000);errors=[];p.on('pageerror',lambda e:errors.append(str(e)))
  p.set_content((R/'EXPLORADOR_OFFLINE_COMPLETO.html').read_text(),wait_until='load');p.wait_for_selector('#diagramSvg [data-node-key]')
  def step(name):
   p.locator(f'button[data-flow-step="{name}"]').click();assert p.locator('#view-'+name).is_visible()
  def count():return int(re.search(r'(\d+) selecionados',p.locator('#mocCount').text_content())[1])
  def keys(selector,attr='data-key'):return set(p.locator(selector).evaluate_all('(els,a)=>els.map(e=>e.getAttribute(a))',attr))
  def assert_scope(expected):
   expected=set(expected);assert keys('#printDocument [data-integrated-section=moc] tr[data-key]')==expected
   assert keys('#printPreviewRender tr[data-key]')==expected
   assert p.locator('#printDocument .moc-context, #printPreviewRender .moc-context').count()==0
  def pick(k):
   p.locator('#diagramSearch').fill(k);p.locator(f'[data-result-reveal="{k}"]').click();p.locator(f'[data-result-check="{k}"]').check()
  def set_control(id,value):
   p.locator('#'+id).evaluate('(e,v)=>{if(e.type==="checkbox")e.checked=v;else e.value=v;e.dispatchEvent(new Event("change"))}',value)
  def pdf(expected,absent=()):
   with p.expect_download() as dl:p.locator('#btnDownloadPdf').click()
   with fitz.open(dl.value.path()) as f:
    text='\n'.join(pg.get_text() for pg in f)
    for v in expected:assert v in text,(v,text[:1200])
    for v in absent:assert v not in text,(v,text[:1200])
    assert 'V'+(R.parent/'VERSION').read_text().strip().split('-')[0] in text
  assert count()==0;step('impressao');assert p.locator('#btnDownloadPdf').is_disabled() and not keys('#printDocument tr[data-key]');step('diagrama')
  p.locator('#diagramSearchPanel summary').click();pick('N01');assert count()==1
  step('moc');assert keys('#mocTables tr[data-key]')=={'N01'};assert p.locator('[data-moc-print="N01"]').is_checked()
  step('impressao');assert_scope({'N01'});pdf(['ICMS'],['TAG raiz da NF-e','Informações da NF-e','Detalhamento de Produtos e Serviços'])
  set_control('printMap',True);assert keys('#printDocument [data-map-key]','data-map-key')=={'N01'};set_control('printMap',False)
  for form in ('horizontal','vertical','compact'):
   p.locator('#printOutputKind').select_option('diagram');set_control('printDiagramFormat',form)
   assert keys('#printDocument [data-integrated-key]','data-integrated-key')=={'N01'}
   assert p.locator('#printDocument [data-context=true]').count()==0
   pdf(['ICMS'],['TAG raiz da NF-e','Informações da NF-e','infNFe'])
  p.locator('#printOutputKind').select_option('both');set_control('printDiagramFormat','horizontal');assert_scope({'N01'});assert keys('#printDocument [data-integrated-key]','data-integrated-key')=={'N01'};pdf(['ICMS'])
  print('PASS: ICMS isolado, sem ROOT/A01/H01/M01 como registros, mapa e PDFs em 3 formatos + integrado.',flush=True)
  step('diagrama');pick('I05');pick('W01');assert count()==3;step('moc');assert keys('#mocTables tr[data-key]')=={'N01','I05','W01'}
  p.locator('#mocAdvanced').evaluate('(e)=>e.open=true');p.locator('#searchMoc').fill('NCM');assert keys('#mocTables tr[data-key]')=={'I05'};assert count()==3;p.locator('#searchMoc').fill('');assert count()==3
  step('diagrama');p.locator('#diagramSvg [data-expand-key="I01"]').click();assert count()==3;step('moc');assert keys('#mocTables tr[data-key]')=={'N01','W01'}
  step('impressao');p.locator('#printOutputKind').select_option('moc');assert_scope({'N01','I05','W01'});p.locator('#printVisibility').select_option('visible');assert_scope({'N01','W01'})
  step('diagrama');p.locator('#diagramSvg [data-expand-key="I01"]').click();assert count()==3;step('moc');assert keys('#mocTables tr[data-key]')=={'N01','I05','W01'}
  p.locator('[data-moc-print="I05"]').click();assert count()==2 and keys('#mocTables tr[data-key]')=={'N01','W01'};step('impressao');p.locator('#printVisibility').select_option('all');assert_scope({'N01','W01'})
  p.locator('[data-preview-remove="W01"]').first.click();assert_scope({'N01'});assert count()==1
  step('diagrama');pick('A02');assert count()==2;step('moc');assert keys('#mocTables tr[data-key]')=={'N01','A02'}
  p.locator('#mocAdvanced').evaluate('(e)=>e.open=true');p.locator('#view-moc [data-goto="dicionario"]').click();set_control('dictOnlySelected',True);assert keys('#dictionary tbody tr[data-key]')=={'N01','A02'};p.locator('[data-dict-print="A02"]').click();assert count()==1
  p.locator('#view-dicionario [data-goto="moc"]').click();p.locator('#mocAdvanced').evaluate('(e)=>e.open=true');p.locator('#view-moc [data-goto="arvore"]').click();assert p.locator('[data-tree-print="N01"]').is_checked();assert not p.locator('[data-tree-print="A01"]').is_checked();p.locator('[data-tree-print="N01"]').uncheck();assert count()==0
  p.locator('#view-arvore [data-goto="moc"]').click();step('impressao');assert p.locator('#btnDownloadPdf').is_disabled();assert not keys('#printDocument tr[data-key]');step('diagrama');set_control('diagramOnlySelected',False);pick('N01');assert count()==1
  p.locator('#diagramSvg [data-diagram-branch="N01"]').click();assert count()>1;expected=keys('#printDocument tr[data-key]');assert 'N01' in expected and not expected.intersection({'ROOT','A01','H01','M01'});assert len(expected)==count()
  step('moc');assert not keys('#mocTables tr[data-key]').intersection({'ROOT','A01','H01','M01'});step('impressao');assert_scope(expected)
  # Same branch as screenshot: additionally mark det and imposto, but never ROOT/A01.
  step('diagrama');pick('H01');pick('M01');expected|={'H01','M01'};assert count()==len(expected)
  step('moc');assert not keys('#mocTables tr[data-key]').intersection({'ROOT','A01'});step('impressao');assert_scope(expected);pdf(['ICMS00','ICMS20','ICMSSN102'],['TAG raiz da NF-e','Informações da NF-e']);print('PASS: caso das imagens,',len(expected),'registros autorizados e PDF real.',flush=True)
  step('diagrama');p.locator('#view-diagrama [data-select-command="clear"]').first.click();assert count()==0
  print('PASS: seleção múltipla, atributos, filtros, expansão, 5 áreas, remoção, ramo ICMS e limpeza.',flush=True)
  step('moc');p.locator('#mocAdvanced').evaluate('(e)=>e.open=true');set_control('mocOnlySelected',False);p.locator('#searchMoc').fill('I05');p.locator('#mocSelectFiltered').click();assert count()>0
  step('impressao');assert len(keys('#printDocument tr[data-key]'))==count();step('diagrama');p.locator('#view-diagrama [data-select-command="clear"]').first.click();assert count()==0
  assert not errors,errors;print('PASS: ação coletiva filtrada; zero erros JS.',flush=True);b.close()
if __name__=='__main__':run()
