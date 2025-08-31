from __future__ import annotations
import re, json, hashlib, os, statistics, itertools, csv, sys, pathlib
from typing import Iterable, List, Tuple, Dict, Any

def add(a:int, b:int)->int:
    return a + b

def is_palindrome(s:str)->bool:
    t = re.sub(r'\W+', '', s).lower()
    return t == t[::-1]

def flatten(lst:List[list])->List:
    out = []
    for x in lst:
        out.extend(x)
    return out

def uniq(seq:Iterable)->List:
    seen = set()
    out = []
    for x in seq:
        if x not in seen:
            seen.add(x); out.append(x)
    return out

def read_jsonl(path:str)->List[Dict[str,Any]]:
    p = pathlib.Path(path)
    return [json.loads(line) for line in p.read_text(encoding='utf-8').splitlines() if line.strip()]

def top_k_words(text:str, k:int)->List[Tuple[str,int]]:
    words = re.findall(r'[A-Za-z0-9_]+', text.lower())
    from collections import Counter
    c = Counter(words)
    return c.most_common(k)

def parse_kv(lines:Iterable[str])->Dict[str,str]:
    d = {}
    for line in lines:
        if '=' in line:
            k,v = line.strip().split('=',1)
            d[k]=v
    return d

def sum_file(path:str)->int:
    s = 0
    for line in pathlib.Path(path).read_text(encoding='utf-8').splitlines():
        if line.strip():
            s += int(line.strip())
    return s

def sha256_file(path:str)->str:
    h = hashlib.sha256()
    with open(path, 'rb') as f:
        for chunk in iter(lambda: f.read(8192), b''):
            h.update(chunk)
    return h.hexdigest()

def grep(pattern:str, lines:Iterable[str])->List[str]:
    r = re.compile(pattern)
    return [ln for ln in lines if r.search(ln)]

def load_yaml(path:str)->dict:
    import yaml
    with open(path, 'r', encoding='utf-8') as f:
        return yaml.safe_load(f)

def dump_json(obj:Any, path:str)->None:
    pathlib.Path(path).write_text(json.dumps(obj, ensure_ascii=False, indent=2), encoding='utf-8')

def env_or_default(name:str, default:str)->str:
    return os.environ.get(name, default)

def args_echo(argv:List[str]|None=None)->str:
    import argparse
    ap = argparse.ArgumentParser()
    ap.add_argument('text')
    ns = ap.parse_args(argv)
    return ns.text

def json_logger()->str:
    return json.dumps({"level":"INFO","msg":"hello"}, ensure_ascii=False)

def calc_stats(nums:Iterable[float])->Tuple[float,float,float]:
    nums = list(nums)
    if not nums: return (0.0, 0.0, 0.0)
    mean = statistics.mean(nums)
    median = statistics.median(nums)
    var = statistics.pvariance(nums)
    return (mean, median, var)

def tail(path:str, n:int)->List[str]:
    lines = pathlib.Path(path).read_text(encoding='utf-8').splitlines()
    return lines[-n:]

def head(path:str, n:int)->List[str]:
    lines = pathlib.Path(path).read_text(encoding='utf-8').splitlines()
    return lines[:n]

def chunked(iterable:Iterable, size:int):
    it = iter(iterable)
    while True:
        chunk = list(itertools.islice(it, size))
        if not chunk:
            break
        yield chunk

def read_csv_col(path:str, idx:int)->List[str]:
    out = []
    with open(path, newline='', encoding='utf-8') as f:
        for row in csv.reader(f):
            if len(row)>idx:
                out.append(row[idx])
    return out

def merge_dicts(*dicts:Dict)->Dict:
    res = {}
    for d in dicts:
        res.update(d)
    return res

def safe_int(s:str, default:int)->int:
    try:
        return int(s)
    except Exception:
        return default

def replace_http_to_https(lines:Iterable[str])->List[str]:
    return [re.sub(r'^http://', 'https://', ln) for ln in lines]

def json_array_concat(paths:Iterable[str], out:str)->None:
    arr = []
    for p in paths:
        arr.append(json.loads(pathlib.Path(p).read_text(encoding='utf-8')))
    pathlib.Path(out).write_text(json.dumps(arr, ensure_ascii=False), encoding='utf-8')

def top_n_files_by_size(dir:str, n:int)->List[pathlib.Path]:
    p = pathlib.Path(dir)
    files = [x for x in p.iterdir() if x.is_file()]
    files.sort(key=lambda x: x.stat().st_size, reverse=True)
    return files[:n]

def current_branch()->str:
    import subprocess
    try:
        out = subprocess.check_output(['git','rev-parse','--abbrev-ref','HEAD'], stderr=subprocess.DEVNULL).decode().strip()
        return out
    except Exception:
        return 'NO_GIT'

def sum_stdin()->int:
    s = 0
    for line in sys.stdin:
        line=line.strip()
        if line:
            s += int(line)
    return s

def dedent_trim(s:str)->str:
    import textwrap
    return textwrap.dedent(s).strip()

def parse_args_config(argv:List[str]|None=None)->dict:
    import argparse, yaml, pathlib
    ap = argparse.ArgumentParser()
    ap.add_argument('--config', required=True)
    ns = ap.parse_args(argv)
    with open(ns.config, 'r', encoding='utf-8') as f:
        return yaml.safe_load(f)

def main(argv:List[str]|None=None)->int:
    import argparse
    ap = argparse.ArgumentParser()
    ap.add_argument('--demo', action='store_true')
    ns = ap.parse_args(argv)
    if ns.demo:
        print(json_logger())
        return 0
    print("app ok")
    return 0

if __name__ == "__main__":
    raise SystemExit(main())
