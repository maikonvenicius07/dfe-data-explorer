"""Regressão do conflito de publicação da V2.3.30, commit 696d8f2."""
import os
from pathlib import Path
import subprocess
import sys
from urllib.error import HTTPError
import pytest

R = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(R / 'scripts'))
from publication_receipt import verify_once

WORKFLOW = R / '.github/workflows/publicar_paginas.yml'

@pytest.mark.parametrize('mode,code,output', [('workflow',0,'build_type=workflow'),('legacy',0,'build_type=legacy'),('unknown',1,'')])
def test_detect_mode(tmp_path, mode, code, output):
    text=WORKFLOW.read_text()
    block=text.split('        run: |\n',1)[1].split('\n\n  build:',1)[0]
    shell='\n'.join(line[10:] for line in block.splitlines())
    env={**os.environ,'GITHUB_REPOSITORY':'owner/repo','GITHUB_OUTPUT':str(tmp_path/'output'),'GITHUB_STEP_SUMMARY':str(tmp_path/'summary')}
    env['TEST_MODE']=mode
    result=subprocess.run(['bash','-c','gh() { printf "%s\\n" "$TEST_MODE"; }\n'+shell],env=env,capture_output=True,text=True)
    assert result.returncode==code,result.stderr
    assert (tmp_path/'output').read_text().strip()==output if output else not (tmp_path/'output').exists()
    if mode=='legacy':
        assert 'NÃO foi verificada' in (tmp_path/'summary').read_text()
        assert '::warning::' in result.stdout
    assert "if: needs.mode.outputs.build_type == 'workflow'" in text
    assert 'needs: build' in text


def test_404_identifies_missing_receipt():
    def missing(url):
        raise HTTPError(url,404,'Not Found',{},None)
    with pytest.raises(ValueError,match=r'HTTP 404.*public/publicacao\.json'):
        verify_once('https://example.test/repo/public/',{},missing)
