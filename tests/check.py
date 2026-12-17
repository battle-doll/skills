"""Test the standalone directory or a copy installed by the Skills CLI."""
import contextlib
import importlib.util
import io
import json
import os
from pathlib import Path
import re
import subprocess
import sys
import tempfile
from unittest.mock import patch

sys.dont_write_bytecode = True
root = (Path(sys.argv[1]) if len(sys.argv)>1 else Path(__file__).resolve().parents[1]/'skills').resolve()
names = {'orbit-secretary','voice-notify','code-ontology-companion'}
assert {p.parent.name for p in root.glob('*/SKILL.md')} == names
for name in names:
    folder = root/name
    front = (folder/'SKILL.md').read_text(encoding='utf8').split('---')[1]
    assert 'name: '+name in front and 'author: battle-doll' in front
    assert (folder/'LICENSE').is_file()
    assert '$'+name in (folder/'agents/openai.yaml').read_text(encoding='utf8')
    for p in folder.rglob('*'):
        assert not p.is_symlink()
        assert p.name not in ('hooks.json','mcp.json','.app.json','.env','plugin.json')
        if p.suffix=='.py':
            compile(p.read_bytes(),str(p),'exec')
        if p.suffix=='.md':
            for link in re.findall(r'\]\(([^)\s]+)\)',p.read_text(encoding='utf8')):
                if link.startswith(('https://','#')):continue
                dest = (p.parent/link.split('#')[0]).resolve()
                assert folder in dest.parents and dest.is_file(), (p.name,link)
print('Three standalone skills and local references OK')
scripts = root/'code-ontology-companion/scripts'
with tempfile.TemporaryDirectory() as temp:
    base = Path(temp).resolve()
    src, out = base/'sample', base/'work space'
    src.mkdir()
    (src/'math_example.py').write_text('def combine(a,b):\n    return a+b\n\ndef twice(x):\n    return combine(x,x)\n',encoding='utf8')
    def run(script,*args):
        env = dict(os.environ,CODE_ONTOLOGY_HOME=str(base/'registry'), PYTHONUTF8='1')
        response = subprocess.run([sys.executable,'-B',str(scripts/script),*map(str,args)],cwd=base,
                                  stdout=subprocess.PIPE,env=env,check=True,timeout=90)
        return json.loads(response.stdout)
    created = run('companion.py','init','--repo',src,'--workspace',out,'--authorized')
    assert created['counts']['edge_types']['CALLS'] == 1
    assert Path(created['portableRdf']).is_file()
    result = run('companion.py','query','--workspace',out,'--term','combine')
    assert result['matches'][0]['name']=='combine'
    cap = json.dumps({'code':{'installed':True,'verified_cli':True,'skill_exposed':True}})
    session = run('apply_workflow.py','run-code','--capabilities',cap,'--workspace',out,'--term','combine')
    assert session['executionPerformed'] and session['activationStatus']=='PASS'
    assert session['implementationVerified']=='same_skill_bundle'
    assert len(list(src.iterdir()))==1
print('Offline graph, RDF, query and session helper OK')
voice = root/'voice-notify/scripts/notify.py'
spec = importlib.util.spec_from_file_location('voice_notify',voice)
v = importlib.util.module_from_spec(spec)
spec.loader.exec_module(v)
with patch.object(v,'backend',return_value=('test','fake')),patch.object(v,'play') as play:
    for language,phrases in v.MESSAGES.items():
        with patch.object(v,'installed',return_value=[(language,'Sample')]):
            voice_id = next(iter(v.choices(language,'test','fake')))
            for event,phrase in zip(v.EVENTS,phrases):
                args = ['--language',language,'--voice',voice_id,'--event',event]
                with contextlib.redirect_stdout(io.StringIO()) as capture:
                    assert v.main(['preview',*args])==0
                preview = json.loads(capture.getvalue())
                assert preview['phrase']==phrase and not preview['played']
                with contextlib.redirect_stderr(io.StringIO()):
                    try:
                        v.main(['play',*args])
                    except SystemExit as error:
                        assert error.code==2
                    else:
                        raise AssertionError('play requires one-shot consent')
    play.assert_not_called()
assert len(v.MESSAGES)==5
print('15 silent phrase previews, missing consent rejected, playback mocked')
