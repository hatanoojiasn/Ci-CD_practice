
from __future__ import annotations
import argparse, json, os, sys, time, random, hashlib, pathlib, subprocess, signal
from typing import Iterable, Callable, Dict, List, Tuple, Any, Set
from concurrent.futures import ThreadPoolExecutor, as_completed
import yaml

def jsonl_filter(in_path:str, out_path:str, predicate:Callable[[str], bool])->int:
    cnt=0
    with open(in_path, 'r', encoding='utf-8') as fin, open(out_path, 'w', encoding='utf-8') as fout:
        for line in fin:
            if predicate(line):
                fout.write(line); cnt+=1
    return cnt

def retry(ex:tuple[type[BaseException],...], tries:int, base:float, jitter:float):
    def deco(fn):
        def wrap(*a, **kw):
            delay = base
            for i in range(tries):
                try:
                    return fn(*a, **kw)
                except ex:  # type: ignore
                    if i==tries-1:
                        raise
                    sleep = delay * (0.9 + random.random()*0.2)
                    time.sleep(sleep)
                    delay *= 2
        return wrap
    return deco

def hash_dir(path:str, n_workers:int=4)->Dict[str,str]:
    p = pathlib.Path(path)
    files = [f for f in p.iterdir() if f.is_file()]
    def h(f:pathlib.Path)->Tuple[str,str]:
        hh = hashlib.sha256()
        with open(f, 'rb') as fin:
            for chunk in iter(lambda: fin.read(8192), b''):
                hh.update(chunk)
        return (f.name, hh.hexdigest())
    out: Dict[str,str] = {}
    with ThreadPoolExecutor(max_workers=n_workers) as ex:
        futs = {ex.submit(h, f): f for f in files}
        for fut in as_completed(futs):
            k,v = fut.result()
            out[k]=v
    return out

def toposort(edges:List[Tuple[str,str]])->List[str]:
    g: Dict[str, Set[str]] = {}
    indeg: Dict[str,int] = {}
    for a,b in edges:
        g.setdefault(a,set()).add(b)
        g.setdefault(b,set())
        indeg[b]=indeg.get(b,0)+1
        indeg.setdefault(a, indeg.get(a,0))
    q=[n for n in g if indeg.get(n,0)==0]
    res=[]
    while q:
        n=q.pop(0)
        res.append(n)
        for m in g[n]:
            indeg[m]-=1
            if indeg[m]==0:
                q.append(m)
    if len(res)!=len(g):
        raise ValueError("cycle detected")
    return res

def select_steps(changed_files:Iterable[str])->List[str]:
    steps=set()
    for f in changed_files:
        if f.endswith('.py'):
            steps.add('pytest')
        if f.startswith('shell/'):
            steps.add('shell-check')
        if f.endswith('.md'):
            steps.add('docs-check')
    return sorted(steps)

def load_config(cli:Dict[str,Any], env:Dict[str,str], yaml_path:str)->Dict[str,Any]:
    base: Dict[str,Any] = {}
    if pathlib.Path(yaml_path).exists():
        with open(yaml_path,'r',encoding='utf-8') as f:
            y = yaml.safe_load(f) or {}
            base.update(y)
    # env override
    for k,v in env.items():
        if k.startswith('APP_'):
            base[k[4:].lower()] = v
    # cli override
    for k,v in cli.items():
        if v is not None:
            base[k] = v
    return base

def run(cmd:List[str], timeout:float)->Dict[str,Any]:
    p = subprocess.Popen(cmd, stdout=subprocess.PIPE, stderr=subprocess.PIPE, text=True)
    try:
        out, err = p.communicate(timeout=timeout)
        return {"code": p.returncode, "stdout": out, "stderr": err}
    except subprocess.TimeoutExpired:
        p.kill()
        out, err = p.communicate()
        return {"code": -9, "stdout": out, "stderr": err, "timeout": True}

def rotate_log(path:str, max_bytes:int, backup_count:int)->None:
    p = pathlib.Path(path)
    if not p.exists(): p.write_text("", encoding="utf-8")
    if p.stat().st_size <= max_bytes: return
    # shift backups
    for i in range(backup_count-1, 0, -1):
        src = p.with_suffix(p.suffix + f".{i}")
        dst = p.with_suffix(p.suffix + f".{i+1}")
        if src.exists():
            if i+1>backup_count:
                src.unlink()
            else:
                src.replace(dst)
    # move current to .1
    b1 = p.with_suffix(p.suffix + ".1")
    p.replace(b1)
    p.write_text("", encoding="utf-8")

def artifact_write(dir:str, meta:Dict[str,Any])->str:
    d = pathlib.Path(dir); d.mkdir(parents=True, exist_ok=True)
    out = d / "manifest.json"
    out.write_text(json.dumps(meta, ensure_ascii=False, indent=2), encoding="utf-8")
    return str(out)

def mini_template(s:str, vars:Dict[str,Any])->str:
    def repl(m):
        key = m.group(1).strip()
        if key not in vars:
            raise KeyError(key)
        return str(vars[key])
    import re
    return re.sub(r"{{\s*([A-Za-z_][A-Za-z0-9_]*)\s*}}", repl, s)

def discover_plugins(dir:str)->List[Any]:
    res=[]
    d=pathlib.Path(dir)
    for f in d.glob("*.py"):
        ns={}
        exec(f.read_text(encoding="utf-8"), ns, ns)
        if 'plugin' in ns and callable(ns['plugin']):
            res.append(ns['plugin']())
    return res

def json_stats(path:str)->Dict[str,Any]:
    from collections import Counter
    c=Counter()
    n=0
    with open(path,'r',encoding='utf-8') as f:
        for line in f:
            n+=1
            try:
                obj=json.loads(line)
                for k in obj.keys():
                    c[k]+=1
            except Exception:
                pass
    return {"count": n, "top_keys": c.most_common(3)}

def safe_ints(lines:Iterable[str])->Tuple[int,int]:
    s=0; bad=0
    for ln in lines:
        try: s+=int(ln.strip())
        except: bad+=1
    return (s,bad)

def build_cli()->argparse.ArgumentParser:
    ap=argparse.ArgumentParser()
    sub=ap.add_subparsers(dest='cmd')
    p=sub.add_parser('etl'); p.add_argument('--in'); p.add_argument('--out'); p.add_argument('--expr', required=True)
    h=sub.add_parser('hash'); h.add_argument('--dir', required=True); h.add_argument('--workers', type=int, default=4)
    d=sub.add_parser('dag'); d.add_argument('--edges', nargs='+', help='a:b form', required=True)
    ap.add_argument('--demo-advanced', action='store_true')
    return ap

def main(argv:List[str]|None=None)->int:
    ap=build_cli(); ns=ap.parse_args(argv)
    if ns.demo_advanced:
        # quick demo
        tmp = pathlib.Path('python/advanced/demo.jsonl')
        tmp.parent.mkdir(parents=True, exist_ok=True)
        tmp.write_text('{"level":"INFO"}\n{"level":"ERROR"}\n', encoding='utf-8')
        out = tmp.with_suffix('.out')
        jsonl_filter(str(tmp), str(out), lambda line: '"ERROR"' in line)
        artifact_write('artifacts', {"filtered": out.name})
        print("demo ok"); return 0
    if ns.cmd=='etl':
        pred = eval(f"lambda line: {ns.expr}")
        jsonl_filter(ns.__dict__['in'], ns.__dict__['out'], pred)
        return 0
    if ns.cmd=='hash':
        m=hash_dir(ns.dir, ns.workers); print(json.dumps(m, ensure_ascii=False)); return 0
    if ns.cmd=='dag':
        edges=[]
        for s in ns.edges:
            a,b=s.split(':',1); edges.append((a,b))
        print(json.dumps(toposort(edges))); return 0
    ap.print_help(); return 0

if __name__ == "__main__":
    raise SystemExit(main())
