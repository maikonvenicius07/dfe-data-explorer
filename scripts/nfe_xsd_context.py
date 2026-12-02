"""Read-only parent-link and particle occurrence evidence. No fiscal certification."""
from collections import Counter
import re

VERSION = '2.3.51'

def number(s):
    return None if s == 'unbounded' else int(s)

def multiply(a, b):
    if a == 0 or b == 0: return 0
    if a is None or b is None: return None
    return a * b

def pair(a,b):
    return [str(a), 'unbounded' if b is None else str(b)]

def occurrence(declaration):
    """Structural envelope per physical parent, for one enumerated declaration.

    A multi-branch choice can omit this declaration. This is not an instance
    validator; shared paths, wildcards and unenumerated inheritance are not
    resolved here. Never multiply occurrences of ancestor XML elements.
    """
    mn,mx=int(declaration['minOccurs']),number(declaration['maxOccurs'])
    local=pair(mn,mx); conditional_min=mn; choices=[]
    if not declaration.get('attribute'):
        for p in declaration.get('particles',[]):
            if p['kind'] not in ('sequence','all','choice','group'): continue
            lo,hi=int(p['minOccurs']),number(p['maxOccurs'])
            conditional_min*=lo; mn*=lo; mx=multiply(mx,hi)
            if p['kind']=='choice':
                choices.append(p)
                # Missing branch-count evidence cannot justify a positive lower bound.
                if p.get('branchCount',2)!=1: mn=0
    return {'local':local,'envelopePerParent':pair(mn,mx),'minIfBranchesChosen':str(conditional_min),
            'choiceCount':len(choices),'particles':declaration.get('particles',[]),
            'file':declaration.get('file'),'line':declaration.get('line'),
            'namespacePath':declaration.get('namespacePath',[])}

def moc_range(s):
    m=re.fullmatch(r'\s*(\d+)\s*-\s*(\d+|n|N|unbounded)\s*',s or '')
    return [str(int(m[1])), 'unbounded' if m[2].lower() in ('n','unbounded') else str(int(m[2]))] if m else None

def parent_evidence(r, by_key, paths):
    path=r.get('xpath'); key=r.get('parentKey'); traversed=[]; seen={r['key']}
    if not path: return {'status':'caminho-pendente','markers':[]}
    expected=path.rsplit('/',1)[0]
    while key:
        if key in seen: return {'status':'ciclo','markers':traversed,'expected':expected}
        seen.add(key); parent=by_key.get(key)
        if parent is None: return {'status':'pai-ausente','markers':traversed,'expected':expected,'parentKey':key}
        if parent['status']=='marcador-documental':
            traversed.append(key); key=parent.get('parentKey'); continue
        actual=parent.get('xpath'); ev={'markers':traversed,'expected':expected,'actual':actual,'parentKey':key}
        if actual!=expected: return {**ev,'status':'pai-divergente' if actual else 'pai-pendente'}
        if parent['status']!='caminho-correspondente' or r['status']!='caminho-correspondente': return {**ev,'status':'declaracao-pendente'}
        child=paths[path][0]; par=paths[actual][0]
        if child['namespacePath'][:-1]!=par['namespacePath']: return {**ev,'status':'namespace-divergente'}
        return {**ev,'status':'via-marcador' if traversed else 'pai-direto'}
    return {'status':'raiz' if not expected and not traversed else 'pai-ausente','markers':traversed,'expected':expected}

def build_context(results,paths):
    by_key={r['key']:r for r in results}; rows=[]
    for r in results:
        if r['status']=='marcador-documental': continue
        hierarchy=parent_evidence(r,by_key,paths)
        moc=moc_range(r.get('occur')); evidence=None
        if r['status']!='caminho-correspondente': status='declaracao-pendente'
        else:
            evidence=occurrence(paths[r['xpath']][0]); local=evidence['local']; envelope=evidence['envelopePerParent']
            if moc is None: status='ocorrencia-moc-nao-comparavel'
            elif evidence['choiceCount'] or r.get('kind') in ('CG','CE'):
                # MOC choice cardinality can describe a selected branch, not the parent envelope.
                status='escolha-revisar'
            elif moc==envelope: status='envelope-igual'
            elif moc==local: status='local-igual-contexto-diferente'
            else: status='envelope-divergente'
        rows.append({**{k:r.get(k) for k in ('key','id','tag','order','kind','occur','xpath','status','parent','parentKey')},
            'hierarchy':hierarchy,'occurrenceStatus':status,'mocRange':moc,'evidence':evidence,'decision':'pendente'})
    return {'version':VERSION,'rows':rows,'hierarchyCounts':dict(Counter(r['hierarchy']['status'] for r in rows)),
            'occurrenceCounts':dict(Counter(r['occurrenceStatus'] for r in rows)), 'automaticChanges':0,'certified':False,
            'note':'Envelope estrutural por ocorrência do pai XML, não cardinalidade global nem validação fiscal. Escolhas, declarações ambíguas, vigência e herança não enumerada exigem revisão; igualdade numérica não é certificação.'}
