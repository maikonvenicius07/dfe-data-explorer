from test_nfe_xsd_audit_v2334 import package,load,inventory,compare,HEAD

def test_distinct_choices_and_branch_context():
    types=HEAD+'''<xs:complexType name="T"><xs:sequence><xs:choice minOccurs="0"><xs:element name="a" type="xs:string"/><xs:sequence><xs:element name="b" type="xs:string"/><xs:element name="c" type="xs:string"/></xs:sequence></xs:choice><xs:choice maxOccurs="3"><xs:element name="d" type="xs:string"/><xs:element name="e" type="xs:string"/></xs:choice></xs:sequence></xs:complexType></xs:schema>'''
    _,docs=load(package(types=types));paths,_=inventory(docs)
    def choice(tag):return [x for x in paths['/NFe/'+tag][0]['particles'] if x['kind']=='choice'][0]
    a,b,c,d,e=map(choice,'abcde');assert a['declaration']==b['declaration']==c['declaration'];assert a['branch']!=b['branch']==c['branch'];assert d['declaration']==e['declaration']!=a['declaration'];assert a['minOccurs']=='0' and d['maxOccurs']=='3'
    out,_=compare([{'key':'a','tag':'a','kind':'CE','xpath':'/NFe/a','occur':'1-1'}],paths);assert out[0]['choiceEvidence']==[a];assert out[0]['cardinality']=='revisao-contextual'
