
import json, pathlib, os, io, time
from advapp import core

def test_jsonl_filter(tmp_path):
    p=tmp_path/'a.jsonl'; p.write_text('{"x":1}\nERROR\n', encoding='utf-8')
    o=tmp_path/'o.jsonl'
    n=core.jsonl_filter(str(p), str(o), lambda line: 'ERROR' in line)
    assert n==1 and 'ERROR' in o.read_text(encoding='utf-8')

def test_retry():
    calls={'n':0}
    @core.retry((ValueError,), tries=3, base=0.01, jitter=0.1)
    def flaky():
        calls['n']+=1
        if calls['n']<2: raise ValueError
        return 42
    assert flaky()==42 and calls['n']>=2

def test_hash_dir(tmp_path):
    (tmp_path/'a').write_text('x', encoding='utf-8')
    (tmp_path/'b').write_text('y', encoding='utf-8')
    m=core.hash_dir(str(tmp_path), 2)
    assert 'a' in m and 'b' in m

def test_toposort():
    order=core.toposort([('a','b'),('a','c')])
    assert order[0]=='a'

def test_select_steps():
    steps=core.select_steps(['x.py','shell/run.sh','README.md'])
    assert steps==['docs-check','pytest','shell-check']

def test_load_config(tmp_path, monkeypatch):
    y=tmp_path/'c.yml'; y.write_text('x: 1\n', encoding='utf-8')
    monkeypatch.setenv('APP_FOO', 'bar')
    cfg=core.load_config({'x':9}, dict(os.environ), str(y))
    assert cfg['x']==9 and cfg['foo']=='bar'

def test_run_timeout():
    res=core.run(['bash','-lc','sleep 0.2; echo ok'], timeout=0.1)
    assert res.get('timeout', False) is True

def test_rotate_log(tmp_path):
    p=tmp_path/'app.log'; p.write_text('x'*1024, encoding='utf-8')
    core.rotate_log(str(p), max_bytes=10, backup_count=2)
    assert (tmp_path/'app.log.1').exists()

def test_artifact_write(tmp_path):
    out=core.artifact_write(str(tmp_path/'art'), {'a':1})
    assert pathlib.Path(out).exists()

def test_mini_template():
    s=core.mini_template('hi {{name}}', {'name':'Bob'})
    assert s=='hi Bob'

def test_discover_plugins(tmp_path):
    d=tmp_path/'plugins'; d.mkdir()
    (d/'p.py').write_text('def plugin():\n  return 123\n', encoding='utf-8')
    arr=core.discover_plugins(str(d))
    assert arr==[123]

def test_json_stats(tmp_path):
    p=tmp_path/'a.jsonl'; p.write_text('{"a":1}\n{"a":2,"b":3}\n', encoding='utf-8')
    st=core.json_stats(str(p))
    assert st['count']==2 and st['top_keys'][0][0]=='a'

def test_safe_ints():
    s,b = core.safe_ints(['1','x','3'])
    assert s==4 and b==1

def test_cli_demo(capsys):
    assert core.main(['--demo-advanced'])==0
