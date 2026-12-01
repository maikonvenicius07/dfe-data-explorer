import sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'scripts'))
from nfe_version_history import compare, build
from catalog_core import parse_moc

def row(key,desc='a',parent='P',order='1'):
    return {'key':key,'id':'X','tag':'x','order':order,'parent':parent,'description':desc}

def test_exact_matching_duplicate_multiplicity_and_keys():
    result=compare([row('1'),row('2'),row('3','b')],[row('4','b'),row('5'),row('6','c')])
    assert result['unchanged']==2
    assert result['events'][0]['changedFields']==['description']

def test_ambiguous_unmatched_and_parent_change_not_automatic_move():
    result=compare([row('1'),row('2','b')],[row('3','c'),row('4','d')])
    assert result['events'][0]['status']=='identidade-ambigua'
    result=compare([row('1')],[row('2',parent='Q')])
    assert set(result['eventCounts'])=={'ausente-no-snapshot-posterior','presente-no-snapshot-posterior'}

def test_actual_retained_snapshots():
    report=build(Path(__file__).resolve().parents[1]); assert not report['errors']; assert not report['xsdValidated']
    a,b=report['snapshots'][:2]; assert (a['rows'],b['rows'])==(1173,1201); assert a['w06d1Count']==b['w06d1Count']==0
    c=report['comparisons'][0];assert c['sameTechnicalNote']; assert c['unchanged']==1172;assert c['eventCounts']=={'presente-no-snapshot-posterior':29,'ausente-no-snapshot-posterior':1}

def test_importer_accepts_w06d1_format():
    def tr(a):return '<tr>'+''.join('<td>'+x+'</td>' for x in a)+'</tr>'
    html='<table>'+tr(['#','ID','Campo','Descrição','Ele','Pai','Tipo','Ocor.','Tam.','Observação'])+tr(['331.04a','W06d.1','qBCMonoRet','Quantidade','E','W02','N','0-1','13v2','id:N43a'])+'</table>'
    n=parse_moc(html)['nodes'][0];assert n['id']=='W06d.1' and n['order']=='331.04a' and n['parent']=='W02'
