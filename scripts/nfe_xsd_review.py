"""Evidence-only triage of structural comparisons; never rewrites MOC or XSD."""
from collections import Counter, defaultdict

REVIEW_VERSION = '2.3.50'


def build_review(results, paths, extra):
    by_key = {r['key']: r for r in results}
    references = defaultdict(set)
    context_references = defaultdict(set)
    cases = []
    for r in results:
        status = r['status']
        if status == 'marcador-documental':
            continue
        for p in set(r.get('candidates', [])):
            references[p].add(r['key'])
            if p in (r.get('xpath'), r.get('documentaryPath')): context_references[p].add(r['key'])
        if status == 'caminho-correspondente' and r.get('cardinality') not in ('local-divergente', 'revisao-contextual'):
            continue
        parent = by_key.get(r.get('parentKey'), {})
        confirmed_parent = parent.get('xpath') if parent.get('status') == 'caminho-correspondente' else None
        documentary = r.get('documentaryPath')
        candidates = []
        for p in ([r['xpath']] if status in ('caminho-correspondente','caminho-ambiguo') else r.get('candidates', [])):
            ds = paths.get(p, [])
            flags = []
            if p == r.get('xpath'): flags.append('xpath-moc')
            if p == documentary: flags.append('caminho-documental')
            if confirmed_parent and p.rsplit('/', 1)[0] == confirmed_parent:
                flags.append('pai-correspondente'); context_references[p].add(r['key'])
            candidates.append({'path': p, 'signals': flags, 'declarationCount': len(ds), 'declarations': ds})
        exact = paths.get(r.get('xpath'), [])
        # Same physical declaration reused through multiple particle contexts is
        # evidence of reuse, not proof that the contexts are interchangeable.
        if status == 'caminho-ambiguo':
            identities = {(d['file'], d['line'], tuple(map(tuple, d['namespacePath']))) for d in exact}
            category = 'declaracao-reutilizada' if len(identities) == 1 else 'declaracoes-distintas'
        elif status == 'variante-vigencia-pendente': category = 'vigencia-pendente'
        elif status == 'caminho-correspondente': category = 'cardinalidade-local' if r['cardinality'] == 'local-divergente' else 'cardinalidade-contextual'
        elif status == 'nao-localizado-no-pacote': category = 'sem-candidato'
        elif status in ('vinculo-moc-pendente', 'caminho-divergente'):
            supported = [c for c in candidates if c['declarationCount'] == 1 and c['signals']]
            if len(supported) == 1: category = 'candidato-contextual'
            elif len(candidates) == 1 and candidates[0]['declarationCount'] == 1: category = 'candidato-unico-nome'
            else: category = 'multiplos-candidatos' if candidates else 'sem-candidato'
        else: category = 'pendente'
        # Local occurrence evidence is not effective cardinality.
        local = [{'min': d['minOccurs'], 'max': d['maxOccurs'], 'context': d['context'], 'file': d['file'], 'line': d['line']} for d in exact]
        cases.append({**{k:r.get(k) for k in ('key','id','order','tag','parent','parentKey','xpath','documentaryPath','hierarchyIssue','occur','status','cardinality','variantCode')},
                      'category':category, 'priority':'contextual' if category == 'cardinalidade-contextual' else 'revisar',
                      'confirmedParentPath':confirmed_parent,'candidateEvidence':candidates,'localOccurrences':local,'decision':'pendente','automaticChange':False})
    unmatched = [{'path':p,'category':'candidato-contextual-moc' if context_references[p] else 'somente-nome-moc' if references[p] else 'sem-candidato-moc',
                  'contextKeys':sorted(context_references[p]),
                  'candidateKeys':sorted(references[p]),'declarations':paths[p]} for p in extra]
    return {'version':REVIEW_VERSION,'counts':dict(Counter(c['category'] for c in cases)),
            'priorities':dict(Counter(c['priority'] for c in cases)), 'cases':cases,
            'unmatchedCounts':dict(Counter(c['category'] for c in unmatched)), 'unmatched':unmatched,
            'automaticChanges':0, 'certified':False,
            'note':'Sinais contextuais são evidência para revisão, não propostas aprovadas. Ocorrências locais não equivalem à cardinalidade efetiva. Caminhos sem correspondência única não são erros confirmados.'}
