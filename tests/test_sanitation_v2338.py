import sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'scripts'))
from catalog_core import parse_moc
from nfe_xsd_audit import compare

def test_strike_import():
    cols=['#','ID','Campo','Descrição','Ele','Pai','Tipo','Ocor.','Tam.','Observação']
    row=lambda i,tag: '<tr>'+''.join('<td>'+x+'</td>' for x in ['1',i,tag,'descrição','E','A01','C','0-1','10','obs'])+'</tr>'
    html='<table><tr>'+''.join('<th>'+x+'</th>' for x in cols)+'</tr>'+row('<s>B01</s>','<del>campo</del>')+row('B02','<s>parte</s>ativa')+row('<span style="text-decoration:line-through">B03</span>','<strike>outro</strike>')+'</table>'
    rows=parse_moc(html)['nodes']; assert rows[0]['mocHistorical'] and not rows[1].get('mocHistorical') and rows[2]['mocHistorical']

def test_variant_not_confirmed_by_name():
    path='/NFe/infNFe/gIBSCBSMono'; out,_=compare([{'tag':'gIBSCBSMono','xpath':path,'variantCode':'anterior'}],{path:[{}]});assert out[0]['status']=='variante-vigencia-pendente'
