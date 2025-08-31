# Python Advanced 問題（15問）

- サブコマンド `etl` / `hash` / `dag` を持つCLIを作成し、`python -m advapp --help`で使えるようにせよ。
- `jsonl_filter(in_path, out_path, predicate)`：predicate(str)->bool でフィルタ。CLIから `--expr '"ERROR" in line'` を受けて動的評価。
- `retry(ex, tries, base, jitter)` デコレータを実装（指定例外で再試行）。
- `hash_dir(path, n_workers)`：ディレクトリ直下のファイルsha256を並列計算し dict を返す。
- `toposort(edges)`：`edges=[('a','b'),('a','c')]` 形式からトポロジカル順を返す。循環検出時は例外。
- `select_steps(changed_files)`：拡張子やフォルダに応じて実行ステップを返す（例：`*.py`→pytest、`shell/`→shell-check）。
- `load_config(cli_args, env, yaml_path)`：優先度は CLI > ENV > YAML。
- `run(cmd, timeout)`：サブプロセスのstdout/stderr/returncodeを返す。タイムアウトでkill。
- `rotate_log(path, max_bytes, backup_count)`：ローテーション実装。
- `artifact_write(dir, meta)`：`dir`配下に`manifest.json`を書き出し。
- `mini_template(s, vars)`：`{{name}}` 置換（未定義は例外）。
- `discover_plugins(dir)`：`dir`配下の`.py`から関数`plugin()`を収集して実行。
- `json_stats(path)`：JSONLの件数とキー出現頻度トップ3を返す。
- `safe_ints(lines)`：壊れた行をスキップしつつ整数合計と失敗件数を返す。
- `main()`：`--demo-advanced`で上記機能のデモを一通り実行して終了0。
