"""Read-only MOC/XSD cross-audit. Never patches catalog or certifies fiscal rules."""
from __future__ import annotations
import argparse, hashlib, io, json, posixpath, re, subprocess, zipfile
from collections import Counter, defaultdict
from pathlib import Path, PurePosixPath
from urllib.parse import urlsplit, unquote
from lxml import etree as E
from monitor_xsd import analyze, allowed, MAX
from catalog_core import atomic_json
from nfe_xsd_review import build_review
from nfe_xsd_context import build_context
ROOT=Path(__file__).resolve().parents[1]
XS='{http://www.w3.org/2001/XMLSchema}'
NS='http://www.portalfiscal.inf.br/nfe'
ENTRY='nfe_v4.00.xsd'

def parser(): return E.XMLParser(resolve_entities=False,load_dtd=False,no_network=True,huge_tree=False)
def qname(e,v):
    if ':' in v:
        p,n=v.split(':',1); ns=e.nsmap.get(p)
        if ns is None: raise ValueError('Prefixo desconhecido: '+p)
    else: n=v; ns=e.nsmap.get(None)
    return (ns or '',n)

def load(raw,entry=None, *, entry_name=ENTRY, namespace=NS, root_name="NFe"):
    # Existing monitor validates archive size, paths, DTDs and node limits before parsing.
    analyze(raw)
    with zipfile.ZipFile(io.BytesIO(raw)) as z:
        files={str(PurePosixPath(f.filename.replace('\\','/'))):z.read(f) for f in z.infolist() if not f.is_dir() and f.filename.lower().endswith('.xsd')}
    choices=[p for p in files if PurePosixPath(p).name.lower()==entry_name.lower()]
    if entry is None:
        if len(choices)!=1: raise ValueError('Entrada XSD ausente ou ambígua; informe --entry')
        entry=choices[0]
    if entry not in choices: raise ValueError('Entrada deve corresponder ao XSD solicitado no ZIP')
    # A no-targetNamespace include adopts the effective namespace of its includer.
    # Key by physical file AND effective namespace: the same file may be reused
    # in distinct namespace contexts. Keep original bytes for compilation/evidence.
    docs={}
    def visit(p,effective):
        key=(p,effective)
        if key in docs: return
        root=E.fromstring(files[p],parser()); docs[key]=root
        if len(docs)>256: raise ValueError('Limite de contextos XSD excedido')
        for el in root:
            if el.tag not in (XS+'include',XS+'import',XS+'redefine',XS+'override'): continue
            if el.tag in (XS+'redefine',XS+'override'): raise ValueError('Redefine/override não suportado')
            loc=el.get('schemaLocation',''); u=urlsplit(loc)
            if not loc or u.scheme or u.netloc or u.query or u.fragment or loc.startswith('/') or chr(92) in loc or '%' in loc: raise ValueError('Dependência XSD não local: '+loc)
            target=posixpath.normpath(posixpath.join(posixpath.dirname(p),loc))
            if target not in files: raise ValueError('Dependência ausente: '+target)
            other=E.fromstring(files[target],parser()); ns=other.get('targetNamespace','')
            if el.tag==XS+'include':
                if ns and ns!=effective: raise ValueError('Include com namespace incompatível')
                next_ns=effective
            else:
                if ns!=el.get('namespace','') or ns==effective: raise ValueError('Namespace importado divergente')
                next_ns=ns
            visit(target,next_ns)
    visit(entry,namespace)
    reachable={file for file,ns in docs}
    class Local(E.Resolver):
        def resolve(self,url,pubid,context):
            u=urlsplit(url); name=unquote(u.path).removeprefix('/schemas/')
            if u.scheme!='file' or u.netloc or not u.path.startswith('/schemas/') or name not in reachable: raise IOError('Dependência fora do pacote: '+url)
            return self.resolve_string(files[name],context,base_url='file:///schemas/'+name)
    p=parser(); p.resolvers.add(Local()); root=E.fromstring(files[entry],p,base_url='file:///schemas/'+entry)
    if root.get('targetNamespace')!=namespace or not any(e.get('name')==root_name for e in root.findall(XS+'element')): raise ValueError('Entrada não declara a raiz solicitada no namespace fiscal')
    E.XMLSchema(root) # XSD compilável, não uma validação de documento de instância
    return entry,docs

def inventory(docs, *, namespace=NS, root_name="NFe"):
    symbols={}; locations={}; effective_ns={}; warnings=set(); paths=defaultdict(list); budget=0
    for (file,ns),root in docs.items():
        locations[root]=file; effective_ns[root]=ns
        for e in root:
            if e.tag in [XS+x for x in ('element','attribute','complexType','simpleType','group','attributeGroup')] and e.get('name'):
                key=(e.tag[ len(XS):],ns,e.get('name'))
                if key in symbols: raise ValueError('Declaração global ambígua: '+str(key))
                symbols[key]=e
    def resolve_name(e,value):
        ns,name=qname(e,value)
        root=e.getroottree().getroot()
        if not ns and not root.get('targetNamespace') and ':' not in value:
            ns=effective_ns[root]
        return ns,name
    def lookup(kind,e,value):
        ns,n=resolve_name(e,value); k=(kind,ns,n)
        if k not in symbols: raise ValueError('Referência não resolvida: '+str(k))
        return symbols[k]
    def declaration_namespace(e,global_decl=False,attr=False):
        root=e.getroottree().getroot(); form=e.get('form',root.get('attributeFormDefault' if attr else 'elementFormDefault','unqualified'))
        return effective_ns[root] if global_decl or form=='qualified' else ''
    def record(e,decl,path,ns_chain,ctx,attr=False,glob=False,particles=()):
        nonlocal budget
        budget+=1
        if budget>30000 or len(path)>70: raise ValueError('Limite de expansão estrutural excedido')
        ns=declaration_namespace(decl,glob,attr); name=decl.get('name'); seg=('@' if attr else '')+name
        local=path+(seg,); qualified=ns_chain+((ns,seg),)
        if attr: mn,mx=('1' if e.get('use')=='required' else '0'),'1'
        else: mn,mx=e.get('minOccurs','1'),e.get('maxOccurs','1')
        if attr and e.get('use')=='prohibited': return
        type_info=None
        if decl.get('type'):
            tns,tname=resolve_name(decl,decl.get('type'))
            td=symbols.get(('simpleType',tns,tname))
            if td is None: td=symbols.get(('complexType',tns,tname))
            type_info={'namespace':tns,'name':tname,'file':locations[td.getroottree().getroot()] if td is not None else None,'line':td.sourceline if td is not None else None}
        paths['/'+ '/'.join(local)].append({'namespacePath':list(qualified),'file':locations[decl.getroottree().getroot()],'line':decl.sourceline,'minOccurs':mn,'maxOccurs':mx,'context':list(ctx),'particles':list(particles),'type':decl.get('type'),'typeEvidence':type_info,'attribute':attr})
        if not attr: content(decl,local,qualified,(),set())
    def content(decl,path,nsp,ctx,stack):
        t=decl.get('type')
        if t:
            ns,name=resolve_name(decl,t)
            if ns==XS[1:-1] or ('simpleType',ns,name) in symbols: return
            walk(symbols.get(('complexType',ns,name)),path,nsp,ctx,stack)
        else:
            for x in decl.findall(XS+'complexType'): walk(x,path,nsp,ctx,stack)
    def walk(el,path,nsp,ctx,stack,particles=()):
        if el is None: raise ValueError('Tipo complexo não resolvido')
        if el in stack: raise ValueError('Ciclo de tipos/grupos: '+ '/'.join(path))
        stack=stack|{el}
        kind=el.tag[len(XS):]
        if kind in ('annotation','simpleType','simpleContent'):
            if kind=='simpleContent':
                for ch in el:
                    if ch.tag in (XS+'extension',XS+'restriction'):
                        for a in ch:
                            if a.tag in (XS+'attribute',XS+'attributeGroup',XS+'anyAttribute'): walk(a,path,nsp,ctx,stack,particles)
                        warnings.add('simpleContent: atributos herdados podem exigir revisão')
            return
        if kind in ('element','attribute'):
            attr=kind=='attribute'; ref=el.get('ref'); decl=lookup(kind,el,ref) if ref else el
            if not decl.get('name'): raise ValueError('Declaração sem nome')
            record(el,decl,path,nsp,ctx,attr,bool(ref),particles); return
        if kind in ('any','anyAttribute'):
            warnings.add('Wildcard não enumerado em /'+'/'.join(path)); return
        if kind in ('group','attributeGroup') and el.get('ref'):
            newctx=ctx+((kind+':'+el.get('ref')+':'+el.get('minOccurs','1')+'-'+el.get('maxOccurs','1')),)
            site={'kind':kind,'file':locations[el.getroottree().getroot()],'line':el.sourceline,'declaration':el.getroottree().getpath(el),'minOccurs':el.get('minOccurs','1'),'maxOccurs':el.get('maxOccurs','1')}
            walk(lookup(kind,el,el.get('ref')),path,nsp,newctx,stack,particles+(site,));return
        if kind=='extension' and el.get('base'):
            ns,name=resolve_name(el,el.get('base')); base=symbols.get(('complexType',ns,name))
            if base is not None: walk(base,path,nsp,ctx+('extension',),stack,particles)
        if kind=='restriction': warnings.add('Restrição de tipo complexo: revisar herança em /'+'/'.join(path))
        if kind in ('sequence','choice','all'):
            ctx=ctx+(kind+':'+el.get('minOccurs','1')+'-'+el.get('maxOccurs','1'),)
        for i,ch in enumerate(el):
            if not isinstance(ch.tag,str) or not ch.tag.startswith(XS): continue
            ancestry=particles
            if kind in ('sequence','choice','all'):
                ancestry=particles+({'kind':kind,'file':locations[el.getroottree().getroot()],'line':el.sourceline,'declaration':el.getroottree().getpath(el),'minOccurs':el.get('minOccurs','1'),'maxOccurs':el.get('maxOccurs','1'),'branch':i,'branchCount':sum(1 for child in el if isinstance(child.tag,str) and child.tag in (XS+'element',XS+'group',XS+'choice',XS+'sequence',XS+'all',XS+'any'))},)
            walk(ch,path,nsp,ctx,stack,ancestry)
    nfe=symbols[('element',namespace,root_name)];record(nfe,nfe,(),(),(),glob=True)
    return dict(paths),sorted(warnings)

def project(catfile):
    js="""const fs=require('node:fs');const {projectNfe}=require('./public/diagram-state.js');const c=JSON.parse(fs.readFileSync(process.argv[1]));console.log(JSON.stringify(projectNfe(c.nodes.map(n=>({...n,group:n.mocGroup||'MOC'})),c.metadata).active));"""
    return json.loads(subprocess.check_output(['node','-e',js,str(catfile.resolve())],cwd=ROOT))

def compare(rows,paths):
    byname=defaultdict(list);results=[];matched=set()
    for p in paths: byname[p.rsplit('/',1)[-1]].append(p)
    for n in rows:
        r={k:n.get(k) for k in ('key','id','tag','order','parent','parentKey','xpath','hierarchyIssue','occur','kind','variantCode','documentaryPath','complementBranch','complementSource')}
        if n.get('sequenceMarker') or n.get('controlMarker'):
            r['status']='marcador-documental';results.append(r);continue
        tag=('@' if n.get('kind') in ('A','ID') else '')+n['tag']; path=n.get('xpath'); candidates=byname.get(tag,[])
        r['candidates']=candidates
        r['candidateEvidence']=[{'path':p,'declarations':paths[p]} for p in candidates] if not path or path not in paths or n.get('variantCode') or len(paths.get(path,[]))!=1 else []
        if n.get('variantCode'):
            r.update(status='variante-vigencia-pendente',variantCode=n['variantCode'],pathPresent=bool(path and path in paths));results.append(r);continue
        if path and path in paths and len(paths[path])==1:
            r['status']='caminho-correspondente'; r['xsd']=paths[path]; matched.add(path)
            # MOC paths are unqualified; record namespaces without claiming namespace equivalence.
            x=paths[path][0]; ctx=x['context']; r['choiceEvidence']=[p for p in x.get('particles',[]) if p['kind']=='choice']; m=re.fullmatch(r'\s*(\d+)\s*-\s*(\d+|n|N|unbounded)\s*',n.get('occur') or '')
            # Local cardinality is comparable only if surrounding compositors are neutral.
            if m and n.get('kind') not in ('CG','CE') and all(c in ('sequence:1-1','all:1-1') for c in ctx):
                mx='unbounded' if m[2].lower() in ('n','unbounded') else m[2]
                r['cardinality']='local-igual' if (m[1],mx)==(x['minOccurs'],x['maxOccurs']) else 'local-divergente'
            else: r['cardinality']='revisao-contextual'
        elif path in paths:
            r['status']='caminho-ambiguo';r['xsd']=paths[path]
        elif not path: r['status']='vinculo-moc-pendente'
        elif candidates: r['status']='caminho-divergente'
        else: r['status']='nao-localizado-no-pacote'
        results.append(r)
    return results,sorted(set(paths)-matched)

def waiting_rows(rows):
    """A missing archive is not a negative XSD match. Explicitly enumerate coverage."""
    return [{**{k:n.get(k) for k in ('key','id','tag','order','parent','parentKey','xpath','hierarchyIssue','occur','kind','variantCode','documentaryPath','complementBranch','complementSource')},
             'status':'marcador-documental' if n.get('sequenceMarker') or n.get('controlMarker') else 'aguardando-pacote',
             'candidates':[]} for n in rows]

def coverage(results):
    counts=Counter(r['status'] for r in results)
    eligible=len(results)-counts['marcador-documental']
    pending=counts['aguardando-pacote']
    return {'projected':len(results),'documentaryMarkers':counts['marcador-documental'],
            'eligible':eligible,'compared':eligible-pending,'waiting':pending,
            'matchingPaths':counts['caminho-correspondente'],
            'variantPending':counts['variante-vigencia-pendente']}

def file_manifest(raw,docs):
    with zipfile.ZipFile(io.BytesIO(raw)) as z:
        names={str(PurePosixPath(e.filename.replace('\\','/'))):e for e in z.infolist() if not e.is_dir()}
        return [{'file':name,'sha256':hashlib.sha256(z.read(names[name])).hexdigest(),
                 'namespace':root.get('targetNamespace',''),'effectiveNamespace':ns,'chameleon':not root.get('targetNamespace') and bool(ns),'bytes':names[name].file_size}
                for (name,ns),root in sorted(docs.items())]

def choose_monitor(root=ROOT):
    state=json.loads((root/'public/data/xsd_monitoramento.json').read_bytes());packages=state['families']['nfe']['packages'].values()
    # Match release and NT explicitly; do not pick the latest event or older schema.
    candidates=[p for p in packages if re.search(r'\b010h\b',p['title'],re.I) and re.search(r'v\s*\.?\s*1\.03\b',p['title'],re.I) and '2026.008' in p['title'] and p.get('url') and allowed(p['url'])]
    if not candidates: return None,None
    hashes={p['hash'] for p in candidates}
    if len(hashes)!=1: raise ValueError('Pacotes de mesma referência com hashes divergentes; selecione manualmente')
    p=candidates[0]; h=p['hash'];
    if not re.fullmatch('[0-9a-f]{64}',h): raise ValueError('Hash monitor inválido')
    raw=(root/'data/xsd_monitor/nfe'/(h+'.zip')).read_bytes()
    if analyze(raw)['hash']!=h: raise ValueError('Hash estrutural do pacote não coincide com monitor')
    return raw,p

def review_queue(rows, results=None, paths=None):
    """Preserve each warned MOC row by key; candidates are evidence, never corrections."""
    results_by_key={r['key']:r for r in (results or [])}
    queue=[]
    for row in rows:
        if not row.get('hierarchyIssue'): continue
        r=results_by_key.get(row['key'],{})
        candidates=[{'path':p,'declarations':(paths or {}).get(p,[])} for p in r.get('candidates',[])]
        queue.append({**{k:row.get(k) for k in ('key','id','tag','order','parent','xpath','hierarchyIssue','documentaryPath','complementSource')},
                      'status':r.get('status','aguardando-pacote'), 'candidates':candidates})
    return queue

def monitor_diagnostic():
    try:
        state=json.loads((ROOT/'public/data/xsd_monitoramento.json').read_bytes())['families']['nfe']
        return {'lastCheckAt':state.get('lastCheckAt'),'status':state.get('status'),'publications':len(state.get('publications',[])),
                'directLinks':state.get('directLinks',0),'storedPackages':len(state.get('packages',{})),
                'errors':state.get('errors',[])}
    except (OSError,ValueError,KeyError,TypeError): return {'status':'indisponivel'}

def main():
    p=argparse.ArgumentParser();p.add_argument('--zip',type=Path);p.add_argument('--entry');p.add_argument('--catalog',type=Path,default=ROOT/'public/data/catalogo_atual.json');p.add_argument('--output',type=Path,default=ROOT/'public/data/auditoria_xsd_nfe.json');a=p.parse_args()
    cat=json.loads(a.catalog.read_bytes());rows=project(a.catalog);report={'schemaVersion':1,'engine':'2.3.45.2','catalogReference':cat['metadata'].get('technicalNote'),'catalogSourceHash':cat['metadata'].get('sourceHash'),'catalogSha256':hashlib.sha256(a.catalog.read_bytes()).hexdigest(),'projectedRows':len(rows),'mocWarnings':[{'id':r['id'],'tag':r['tag'],'order':r.get('order'),'issue':r['hierarchyIssue']} for r in rows if r.get('hierarchyIssue')],'xsdValidated':False,'targetRelease':'010h v.1.03 / NT 2026.008 v.1.01','status':'aguardando-pacote'}
    report['monitor']=monitor_diagnostic()
    report['reviewQueue']=review_queue(rows)
    report['results']=waiting_rows(rows)
    report['coverage']=coverage(report['results'])
    code=3
    try:
        manual=a.zip or (ROOT/'data/xsd_manual/nfe/010h_v1.03.zip' if (ROOT/'data/xsd_manual/nfe/010h_v1.03.zip').is_file() else None)
        if manual and manual.stat().st_size>MAX: raise ValueError('ZIP manual acima do limite')
        if report['catalogReference']!='NT 2026.008 v.1.01':
            raise ValueError('Referência MOC diferente da versão alvo; revisar compatibilidade do pacote antes da auditoria.')
        else:
            raw,meta=(manual.read_bytes(),{'title':manual.name,'source':'arquivo fornecido manualmente; procedência não certificada'}) if manual else choose_monitor()
        if raw is None: report['message']='Nenhum pacote compatível foi lido pelo monitor. Importar o ZIP oficial sem extrair.'
        else:
            report['package']={'title':meta['title'],'source':meta.get('url') or meta.get('source'),'sha256':hashlib.sha256(raw).hexdigest(),'provenance':'manual' if manual else 'monitor oficial','releaseVerifiedByContent':False}
            entry,docs=load(raw,a.entry);paths,warnings=inventory(docs);results,extra=compare(rows,paths)
            report.update(status='comparacao-executada',entry=entry,files=sorted({file for file,ns in docs}),schemaCompiled=True,fileManifest=file_manifest(raw,docs),coverage=coverage(results),counts=dict(Counter(r['status'] for r in results)),cardinalityCounts=dict(Counter(r['cardinality'] for r in results if 'cardinality' in r)),pathsCount=len(paths),warnings=warnings,results=results,xsdPathsWithoutMocMatch=extra,message='Comparação estrutural por caminho; não certifica todas as regras fiscais, vigência, tipos, escolhas ou cardinalidades efetivas. Nenhuma correção automática.')
            report['reviewQueue']=review_queue(rows,results,paths)
            report['divergenceReview']=build_review(results,paths,extra)
            report['contextReview']=build_context(results,paths)
            code=0
    except Exception as e: report.update(status='falha',message=str(e)[:1000]);code=2
    atomic_json(a.output,report);print(report['status'],report.get('counts',{}),report.get('message'));return code
if __name__=='__main__': raise SystemExit(main())
