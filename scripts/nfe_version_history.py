"""Compare retained MOC snapshots, not fiscal validity. No source catalogue writes."""
from collections import defaultdict, Counter
from pathlib import Path
import json, hashlib

FIELDS = ('id','officialId','order','tag','description','kind','parent','type','occur','length','observation','mocGroup','mocHistorical','mocHistoricalReason')
IDENT = ('id','order','tag','parent')

def fields(row):
    return {k: row.get(k, None) for k in FIELDS}

def identity(row):
    return tuple(row.get(k) for k in IDENT)

def compare(before, after):
    a,b=defaultdict(list),defaultdict(list)
    for row in before: a[identity(row)].append(row)
    for row in after: b[identity(row)].append(row)
    events=[]; unchanged=0
    for ident in sorted(set(a)|set(b),key=str):
        old=list(a[ident]); new=list(b[ident])
        # Match exact content first, including duplicate multiplicity; keys may change across imports.
        left=[]
        for x in old:
            i=next((i for i,y in enumerate(new) if fields(x)==fields(y)),None)
            if i is None: left.append(x)
            else: new.pop(i);unchanged+=1
        if len(left)==len(new)==1:
            x,y=left[0],new[0]
            events.append({'status':'alterado-no-snapshot','identity':ident,'before':[x],'after':[y], 'changedFields':[k for k in FIELDS if x.get(k)!=y.get(k)]})
        elif left or new:
            status='identidade-ambigua' if left and new else 'ausente-no-snapshot-posterior' if left else 'presente-no-snapshot-posterior'
            events.append({'status':status,'identity':ident,'before':left,'after':new,'changedFields':[]})
    assert unchanged+sum(len(e['before']) for e in events)==len(before)
    assert unchanged+sum(len(e['after']) for e in events)==len(after)
    return {'unchanged':unchanged,'events':events,'eventCounts':dict(Counter(e['status'] for e in events)), 'beforeChangedRows':len(before)-unchanged,'afterChangedRows':len(after)-unchanged}

def build(root):
    snapshots=[]; errors=[]
    for p in sorted((root/'data/snapshots').glob('*.json')):
        try:
            raw=p.read_bytes();cat=json.loads(raw);m=cat['metadata']; rows=cat['nodes']
            if not isinstance(rows,list) or not rows or not all(isinstance(r,dict) for r in rows):raise ValueError('linhas inválidas')
            snapshots.append(({'id':m['snapshotId'],'capturedAt':m['extractedAt'],'technicalNote':m.get('technicalNote'),'publicationDate':m.get('publicationDate'),'sourceHash':m.get('sourceHash'),'technicalHash':m.get('technicalHash'),'fileSha256':hashlib.sha256(raw).hexdigest(),'file':p.name,'rows':len(rows),'w06d1Count':sum(r.get('id')=='W06d.1' for r in rows)},rows))
        except (ValueError,KeyError,TypeError,OSError) as exc: errors.append({'file':p.name,'error':str(exc)})
    snapshots.sort(key=lambda pair:pair[0]['capturedAt'])
    comparisons=[]
    for (a,old),(b,new) in zip(snapshots,snapshots[1:]):
        comparisons.append({'from':a['id'],'to':b['id'],'sameTechnicalNote':a['technicalNote']==b['technicalNote'],**compare(old,new)})
    return {'schemaVersion':1,'snapshots':[s for s,_ in snapshots],'comparisons':comparisons,'errors':errors,'xsdValidated':False,'scope':'Diferenças entre arquivos preservados; não equivalem a inclusão, exclusão ou vigência fiscal.'}

if __name__=='__main__':
    root=Path(__file__).resolve().parents[1]
    report=build(root)
    print(json.dumps(report,ensure_ascii=False))
