import sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'scripts'))
from catalog_core import parse_moc, preserve_nfe_keys

def test_numbers_and_example():
    def tr(a): return '<tr>'+''.join('<td>'+x+'</td>' for x in a)+'</tr>'
    head=tr(['#','ID','Campo','Descrição','Ele','Pai','Tipo','Ocor.','Tam.','Observação'])
    def row(o,i,t,p):return tr([o,i,t,'','G',p,'','0-1','',''])
    html='<table>'+head+row('0','-','NFe','-')+row('192.w','N17a','vBCFCP','N17.1')+row('245.59.0','N17.1','-x-','N10h')+row('245.50.1','N26b','vICMSSubstituto','N25.1')+row('389','Y01','cobr','A01')+row('999','ZZ01','Signature','A01')+row('389','Y01','cobr','A01')+'</table>'
    assert [n['order'] for n in parse_moc(html)['nodes']]==['0','192.w','245.59.0','245.50.1','389','999']

def test_preserve_old_duplicate_keys_on_insertion():
    def n(o,k,p='N17.1'):return dict(id='N17b',order=o,tag='pFCP',parent=p,key=k)
    old={'nodes':[n('171.02','N17b|N17.1|1'),n('212.03','N17b|N17.1|2')]}
    new={'nodes':[n('171.02','N17b|N17.1|1'),n('192.x','N17b|N17.1|2'),n('212.03','N17b|N17.1|3')]}
    preserve_nfe_keys(old,new)
    assert [r['key'] for r in new['nodes']]==['N17b|N17.1|1','moc-recovered:192.x:N17b','N17b|N17.1|2']
