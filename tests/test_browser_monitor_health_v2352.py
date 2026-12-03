"""Browser rendering test with simulated transport and real fixture hashes."""
from pathlib import Path
import base64,hashlib,json,shutil,re
from playwright.sync_api import sync_playwright
R=Path(__file__).resolve().parents[1]/'public'

def run():
 with sync_playwright() as pw:
  b=pw.chromium.launch(executable_path=shutil.which('chromium'),args=['--no-sandbox']);p=b.new_page(viewport={'width':1440,'height':900});p.set_default_timeout(25000);errors=[];p.on('pageerror',lambda e:errors.append(str(e)))
  tamper=False
  wrong_release=False
  def fetch_bytes(url):
   path=url.split('?')[0].removeprefix('./').lstrip('/');f=R/path
   if not f.is_file():return None
   body=f.read_bytes()
   if tamper and path=='data/xsd_monitoramento.json':body+=b'\n'
   if wrong_release and path=='data/saude_monitoramento.json':
    obj=json.loads(body);obj['version']=obj['version'].split('-')[0]+'-other';body=json.dumps(obj).encode()
   return base64.b64encode(body).decode()
  p.expose_function('qaFetchBytes',fetch_bytes)
  p.expose_function('qaDigest',lambda encoded:hashlib.sha256(base64.b64decode(encoded)).hexdigest())
  h=(R/'index.html').read_text();h=re.sub(r'<link rel="stylesheet" href="\./styles\.css(?:\?[^"]*)?">',lambda _: '<style>'+(R/'styles.css').read_text()+'</style>',h)
  for name in ('documents.js','selection.js','diagram-state.js','pdf-export.js','app.js'):
   h=re.sub(r'<script src="\./'+re.escape(name)+r'(?:\?[^"]*)?"></script>',lambda _: '<script>'+(R/name).read_text().replace('</script','<\\/script')+'</script>',h)
  h=h.replace('</head>', '''<script>
  window.fetch=async u=>{const encoded=await qaFetchBytes(String(u));if(encoded===null)return new Response('missing',{status:404});return new Response(Uint8Array.from(atob(encoded),c=>c.charCodeAt(0)),{status:200});};
  if(!crypto.subtle)Object.defineProperty(crypto,'subtle',{value:{digest:async (alg,raw)=>{const bytes=new Uint8Array(raw);let str='';for(let i=0;i<bytes.length;i+=16384)str+=String.fromCharCode(...bytes.subarray(i,i+16384));const hex=await qaDigest(btoa(str));return Uint8Array.from(hex.match(/../g),x=>parseInt(x,16)).buffer;}}});
  </script></head>''')
  p.set_content(h,wait_until='load');p.locator('[data-view=atualizacoes]').click()
  p.wait_for_function('document.querySelector("#monitorHealthStatus").textContent.includes("SHA-256")');assert p.locator('#monitorHealthDetail tbody tr').count()==24
  p.wait_for_function('document.querySelector("#nfeXsdAuditStatus").textContent.includes("Comparação por caminho executada")')
  tamper=True;p.locator('#monitorReload').click();p.wait_for_function('document.querySelector("#nfeXsdAuditStatus").textContent.includes("Snapshot divergente")');assert p.locator('#nfeXsdAuditDetail').inner_text()==''
  tamper=False;p.locator('#monitorReload').click();p.wait_for_function('document.querySelector("#nfeXsdAuditStatus").textContent.includes("Comparação por caminho executada")');assert not errors,errors
  wrong_release=True;p.locator('#monitorReload').click();p.wait_for_function('document.querySelector("#nfeXsdAuditStatus").textContent.includes("Manifesto incompatível")');assert p.locator('#nfeXsdAuditDetail').inner_text()==''
  wrong_release=False;p.locator('#monitorReload').click();p.wait_for_function('document.querySelector("#nfeXsdAuditStatus").textContent.includes("Comparação por caminho executada")');assert not errors,errors
  p.close();q=b.new_page();q.set_content((R/'EXPLORADOR_OFFLINE_COMPLETO.html').read_text().replace("location.protocol==='file:'",'true'),wait_until='load');q.locator('[data-view=atualizacoes]').click();q.wait_for_function('document.querySelector("#monitorHealthStatus").textContent.includes("Cópia offline")');assert q.locator('#monitorHealthDetail tbody tr').count()==24;b.close()
  print('PASS: 24 estados, bytes e SHA-256 reais com transporte simulado, divergência bloqueada, recuperação e cópia offline.')
if __name__=='__main__':run()
