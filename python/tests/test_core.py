from app import core
import pathlib, json, os, io

def test_add():
    assert core.add(2,3)==5

def test_palindrome():
    assert core.is_palindrome("A man, a plan, a canal: Panama")
    assert not core.is_palindrome("abc")

def test_flatten():
    assert core.flatten([[1,2],[3]])==[1,2,3]

def test_uniq():
    assert core.uniq([1,1,2,3,2])==[1,2,3]

def test_jsonl(tmp_path):
    p = tmp_path/'a.jsonl'
    p.write_text('{"a":1}\n{"b":2}\n', encoding='utf-8')
    assert core.read_jsonl(str(p))==[{"a":1},{"b":2}]

def test_topk():
    txt="apple banana apple kiwi apple banana"
    assert core.top_k_words(txt,2)[0][0]=='apple'

def test_kv():
    d=core.parse_kv(["a=1","b=2"])
    assert d=={"a":"1","b":"2"}

def test_sum_file(tmp_path):
    p=tmp_path/'n.txt'; p.write_text('1\n2\n-3\n',encoding='utf-8')
    assert core.sum_file(str(p))==0

def test_sha256(tmp_path):
    p=tmp_path/'f.txt'; p.write_text('abc',encoding='utf-8')
    assert len(core.sha256_file(str(p)))==64

def test_grep():
    lines=["abc","def","a1b"]
    assert core.grep(r"^a", lines)==["abc","a1b"]

def test_yaml(tmp_path):
    y=tmp_path/'c.yml'; y.write_text('a: 1\n',encoding='utf-8')
    assert core.load_yaml(str(y))=={"a":1}

def test_dump_json(tmp_path):
    out=tmp_path/'o.json'
    core.dump_json({"x":"あ"}, str(out))
    obj=json.loads(out.read_text(encoding='utf-8'))
    assert obj["x"]=="あ"

def test_env_or_default(monkeypatch):
    assert core.env_or_default("ZZZ","d")=="d"
    monkeypatch.setenv("ZZZ","x")
    assert core.env_or_default("ZZZ","d")=="x"

def test_args_echo():
    assert core.args_echo(["hello"])=="hello"

def test_json_logger():
    s=core.json_logger()
    obj=json.loads(s)
    assert obj["msg"]=="hello"

def test_stats():
    m, med, var = core.calc_stats([1,2,3,4])
    assert round(m,2)==2.5 and med==2.5

def test_tail_head(tmp_path):
    p=tmp_path/'t.txt'; p.write_text('a\nb\nc\n',encoding='utf-8')
    assert core.tail(str(p),2)==['b','c']
    assert core.head(str(p),2)==['a','b']

def test_chunked():
    chunks=list(core.chunked(range(5),2))
    assert chunks==[[0,1],[2,3],[4]]

def test_csv(tmp_path):
    p=tmp_path/'c.csv'; p.write_text('a,b,c\n1,2,3\n',encoding='utf-8')
    assert core.read_csv_col(str(p),1)==['b','2']

def test_merge_dicts():
    assert core.merge_dicts({"a":1},{"b":2},{"a":9})=={"a":9,"b":2}

def test_safe_int():
    assert core.safe_int("12",0)==12
    assert core.safe_int("x",0)==0

def test_replace_http():
    out=core.replace_http_to_https(["http://a","https://b"])
    assert out[0].startswith("https://")

def test_json_array_concat(tmp_path):
    a=tmp_path/'a.json'; b=tmp_path/'b.json'; out=tmp_path/'out.json'
    a.write_text('{"a":1}',encoding='utf-8'); b.write_text('{"b":2}',encoding='utf-8')
    core.json_array_concat([str(a),str(b)], str(out))
    arr=json.loads(out.read_text(encoding='utf-8'))
    assert arr[0]["a"]==1 and arr[1]["b"]==2

def test_top_n_files_by_size(tmp_path):
    p1=tmp_path/'x'; p2=tmp_path/'y'
    p1.write_text('a'*10,encoding='utf-8')
    p2.write_text('a'*5,encoding='utf-8')
    res=core.top_n_files_by_size(str(tmp_path),1)
    assert res[0].name=='x'

def test_branch():
    # In non-git env expect NO_GIT
    assert core.current_branch() in ('NO_GIT', 'main','master')

def test_sum_stdin(monkeypatch):
    monkeypatch.setenv("PYTHONIOENCODING","utf-8")
    monkeypatch.setenv("LC_ALL","C")
    data="1\n2\n3\n"
    monkeypatch.setattr('sys.stdin', io.StringIO(data))
    assert core.sum_stdin()==6

def test_dedent_trim():
    s="""
        a
          b
    """
    assert core.dedent_trim(s).splitlines()[0]=='a'

def test_parse_args_config(tmp_path):
    y=tmp_path/'c.yml'; y.write_text('a: 1\n',encoding='utf-8')
    d=core.parse_args_config(['--config', str(y)])
    assert d=={"a":1}
