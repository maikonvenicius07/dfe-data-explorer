from pathlib import Path
import sys, threading, urllib.request, urllib.error
import pytest
R=Path(__file__).resolve().parents[1];sys.path.insert(0,str(R/'scripts'))
import serve
from monitor_xsd import allowed,extract_publications,sources

@pytest.fixture
def server(tmp_path,monkeypatch):
    public=tmp_path/'public';public.mkdir();(public/'index.html').write_text('ok');(public/'data').mkdir();(public/'data'/'a.json').write_text('{}');(tmp_path/'private').write_text('secret');(public/'escape').symlink_to(tmp_path/'private');monkeypatch.setattr(serve,'PUBLIC',public)
    http=serve.ThreadingHTTPServer(('127.0.0.1',0),serve.Handler);t=threading.Thread(target=http.serve_forever,daemon=True);t.start()
    def req(path,method='GET',token=None):
        headers={} if token is None else {'Authorization':'Bearer '+token}
        try:r=urllib.request.urlopen(urllib.request.Request(f'http://127.0.0.1:{http.server_port}'+path,method=method,headers=headers),timeout=4)
        except urllib.error.HTTPError as e:r=e
        with r:return r.status,r.headers,r.read()
    yield req
    http.shutdown();http.server_close();t.join()

def test_static_headers_and_private_paths(server):
    code,h,b=server('/');assert code==200 and b==b'ok';assert h['X-Content-Type-Options']=='nosniff' and h['X-Frame-Options']=='SAMEORIGIN' and h['Referrer-Policy']=='no-referrer'
    assert server('/data/')[0]==403 and server('/escape')[0]==403 and server('/data/a.json')[0]==200
    assert server('/health')[0]==200

def test_admin_guard_and_concurrent_update(server,monkeypatch):
    monkeypatch.delenv('ADMIN_TOKEN',raising=False);assert server('/api/atualizar','POST')[0]==403
    monkeypatch.setenv('ADMIN_TOKEN','test');assert server('/api/atualizar','POST','bad')[0]==401
    assert server('/api/atualizar','POST','é')[0]==401
    entered=threading.Event();release=threading.Event();calls=[]
    def sync():
        calls.append(1);entered.set();assert release.wait(3);return {'changed':False}
    monkeypatch.setattr(serve,'synchronize',sync);result=[];t=threading.Thread(target=lambda:result.append(server('/api/atualizar','POST','test')[0]));t.start()
    try:
        assert entered.wait(2);assert server('/api/atualizar','POST','test')[0]==409
    finally:release.set();t.join()
    assert result==[200] and len(calls)==1
    assert server('/api/atualizar','POST','test')[0]==200

def test_update_lock_released_on_reported_failure(server,monkeypatch):
    monkeypatch.setenv('ADMIN_TOKEN','test');monkeypatch.setattr(serve,'synchronize',lambda:{'error':'failed'});assert server('/api/atualizar','POST','test')[0]==500
    monkeypatch.setattr(serve,'synchronize',lambda:{'changed':False});assert server('/api/atualizar','POST','test')[0]==200

def test_malformed_xsd_urls_do_not_break_listing():
    assert not allowed('https://www.nfe.fazenda.gov.br:bad/a.zip') and not allowed('https://[invalid/a.zip')
    rows=extract_publications('nfe',sources('nfe')[1],b'<a href="https://[invalid/a.zip">Pacote Schemas NT 2026.001</a><a href="https://www.nfe.fazenda.gov.br:bad/a.zip">Pacote Schemas NT 2026.002</a><a href="/a.zip">Pacote Schemas NT 2026.003</a>')
    assert len(rows)==3 and not rows[0]['url'] and not rows[1]['url'] and rows[2]['url'].endswith('/a.zip')
