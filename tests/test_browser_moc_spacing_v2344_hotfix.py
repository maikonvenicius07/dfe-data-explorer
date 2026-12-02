"""Visual layout regression: real MOC records, three screen widths, four paper formats.
Run manually with playwright, chromium and PyMuPDF; output kept outside the repository.
"""
from pathlib import Path
from playwright.sync_api import sync_playwright
import fitz, shutil, os, tempfile, re, base64
R=Path(__file__).resolve().parents[1]
def run(out):
 out.mkdir(parents=True,exist_ok=True)
 with sync_playwright() as pw:
  b=pw.chromium.launch(executable_path=shutil.which('chromium'),args=['--no-sandbox']);p=b.new_page(viewport={'width':1440,'height':900},accept_downloads=True);p.set_default_timeout(15000);errors=[];p.on('pageerror',lambda e:errors.append(str(e)))
  html=(R/'public/EXPLORADOR_OFFLINE_COMPLETO.html').read_text().replace("normalize(data);activateView('diagrama');", "normalize(data);window.qa={nodes,diagramGraph,printSelection,go,goWorkflowStep,renderMoc,printable,mocHierarchyTable,xmlEntries};activateView('diagrama');",1)
  p.set_content(html,wait_until='load');p.wait_for_selector('#diagramSvg [data-node-key]')
  data=p.evaluate('''()=>{const tags=new Set(['IBSCBS','gIBSCBSMono','gMonoRet','vCBSMonoRet','ICMS00','ICMS20','pFCP','ICMSPrevistoPagtoAntecip','pAliqEfetRegIBSMun','NFe','infNFe','det','imposto','ICMS']);return qa.nodes.filter(n=>tags.has(n.tag)).map(n=>({key:n.key,tag:n.tag,depth:qa.printSelection.ancestors(n.key).length}));}''')
  assert any(x['tag']=='vCBSMonoRet' for x in data) and max(x['depth'] for x in data)>=7,data
  keys=[x['key'] for x in data]; expected=set(keys)
  p.evaluate('''keys=>{qa.printSelection.changeKeys(keys,true);keys.forEach(k=>qa.diagramGraph.reveal(k));qa.goWorkflowStep('moc');}''',keys)
  def geometry(root,tag):
   return p.locator(root+' '+tag).evaluate_all('''els=>els.map(e=>{const r=document.createRange();r.selectNodeContents(e);const a=r.getBoundingClientRect(),c=e.closest('td').getBoundingClientRect();return {tag:e.textContent,rects:r.getClientRects().length,left:a.left-c.left,right:c.right-a.right,width:a.width,height:a.height,white:getComputedStyle(e).whiteSpace}})''')
  for width in (1440,768,390):
   p.set_viewport_size({'width':width,'height':900});p.wait_for_timeout(100)
   g=geometry('#mocTables','.moc-field-tag');assert len(g)==len(keys),(len(g),len(keys));assert all(x['rects']==1 and x['right']>=-1 and x['left']>=0 and x['white']=='nowrap' for x in g),g
   assert p.locator('#mocTables .print-branch-lines .print-elbow').count()>0
   print('PASS screen',width,'px',len(g),'tags, min right',round(min(x['right'] for x in g),1),flush=True)
   if width==1440:p.locator('#mocTables').screenshot(path=str(out/'moc_screen.png'))
  # Render all documentary nodes to check the global maximum, not just a handpicked field.
  p.evaluate("document.querySelector('#mocTables').innerHTML='<div class=table-scroller>'+qa.mocHierarchyTable(qa.xmlEntries(false,true))+'</div>'")
  g=geometry('#mocTables','.moc-field-tag');assert len(g)==p.evaluate('qa.xmlEntries(false,true).length'),len(g);assert all(x['rects']==1 and x['right']>=-1 and x['left']>=0 for x in g),[x for x in g if x['rects']!=1 or x['right']<-1 or x['left']<0]
  print('PASS all',len(g),'NF-e catalogue names horizontal',flush=True)
  p.evaluate('qa.renderMoc()')
  p.set_viewport_size({'width':1600,'height':1000});p.evaluate("qa.goWorkflowStep('impressao')");p.locator('#printVisibility').select_option('all');p.locator('#printAdvanced').evaluate('(e)=>e.open=true');p.locator('#printFit').select_option('real')
  for paper,orient,font,margin in [('A4','portrait','10','12'),('A4','portrait','12','18'),('A4','landscape','10','12'),('A3','portrait','10','12'),('A3','landscape','10','12')]:
   p.locator('#pageSize').select_option(paper);p.locator('#pageOrient').select_option(orient);p.locator('#printFont').select_option(font);p.locator('#printMargin').select_option(margin)
   g=geometry('#printPreviewRender','.print-field-tag');assert len(g)==len(keys),(len(g),len(keys));assert all(x['rects']==1 and x['right']>=-1 and x['left']>=0 and x['white']=='nowrap' for x in g),g
   assert set(p.locator('#printDocument tr[data-key]').evaluate_all('es=>es.map(e=>e.dataset.key)'))==expected
   assert set(p.locator('#printPreviewRender tr[data-key]').evaluate_all('es=>es.map(e=>e.dataset.key)'))==expected
   name=f'{paper}_{orient}_{font}_{margin}'
   with p.expect_download() as dl:p.locator('#btnDownloadPdf').click()
   path=out/(name+'.pdf');dl.value.save_as(path)
   if paper=='A4' and orient=='portrait' and font=='10':
    p.evaluate('window.open=(url)=>{window.qaPrintUrl=url;return {opener:null}}');p.locator('#btnDoPrint').click()
    raw=p.evaluate("async()=>{const a=new Uint8Array(await (await fetch(window.qaPrintUrl)).arrayBuffer());return btoa(Array.from(a,x=>String.fromCharCode(x)).join(''))}")
    assert base64.b64decode(raw)==path.read_bytes();print('PASS print button and download use identical PDF bytes',flush=True)
   with fitz.open(path) as pdf:
    text='\n'.join(pg.get_text() for pg in pdf);assert all(x['tag'] in text for x in data),(name,text);assert all(pg.get_drawings() for pg in pdf)
    # The complete tag must occupy a single text line, rather than being split into individual characters.
    lines=[''.join(s['text'] for s in l['spans']) for pg in pdf for bl in pg.get_text('dict')['blocks'] if 'lines' in bl for l in bl['lines']]
    for x in data:assert x['tag'] in [v.strip() for v in lines],(name,x,lines)
    assert all(w[0]>=0 and w[2]<=pg.rect.width+1 for pg in pdf for w in pg.get_text('words'))
    print('PASS PDF',name,len(pdf),'pages',len(g),'tags, min right',round(min(x['right'] for x in g),1),flush=True)
    if paper=='A4' and orient=='portrait' and font=='10':pdf[0].get_pixmap(matrix=fitz.Matrix(1.5,1.5)).save(out/'moc_pdf.png');p.locator('#printPreviewRender .physical-preview').first.screenshot(path=str(out/'moc_preview.png'))
  assert not errors,errors;b.close()
if __name__=='__main__':run(Path(os.environ.get('DFE_QA_DIR',tempfile.mkdtemp(prefix='dfe441_'))))
