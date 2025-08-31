# Shell Advanced 問題（15問）

- ログローテータ `rotate_logs.sh`：`logs/*.log` が 100KB 超なら gzip 圧縮し `.1.gz` の世代を詰める（最大3世代）。関数で分離。
- 変更ファイルのみ対象の並列グレップ `fast_grep_changed.sh`：`git diff --name-only` から `*.txt` を取り、パターンを並列検索。
- 再試行ラッパー `retry.sh`：`retry N delay_jitter cmd...` 形式。指数バックオフ＋±10%ジッタ。失敗時は最後のrcを返す。
- 安全削除 `safe_rm_tmp.sh`：拡張子`.tmp`のみ削除。`FORCE=1`なら確認なし。誤爆防止のパターンチェックを実装。
- 排他ロック `with_lock.sh`：`flock` でロックファイルを掴み、同時実行を防止。臨界区間でランダムsleep。
- JSONL 集計 `jsonl_sum_errors.sh`：`data/app.log.jsonl` を読み、`level==ERROR` の件数を出力。`jq`なしで実装。
- リリースノート `release_notes.sh`：`GIT_TAG_FROM`..`GIT_TAG_TO` のコミットを`RELEASE_NOTES.md`にMarkdown整形。
- YAML検証 `validate_yaml.sh`：`configs/*.yml` を `python - <<'PY'` ワンライナーで `yaml.safe_load` し、NGなら終了コード非0。
- CSV列集計 `csv_topn.sh`：`datasets/*.csv` の第2列を横断集計し、出現上位Nを`count,word`で出力。
- 差分監視 `scan_changes.sh`：`state/last.md5` にハッシュを保存し、前回から変わった`*.md`だけ列挙。初回は全件。
- テンプレ展開 `render_template.sh`：`templates/*.tmpl` の `{{VAR}}` を環境変数で置換。未定義はエラー。
- タスクリスト実行 `run_tasks.sh`：`tasks.txt` の各行を `timeout 3s` で実行。失敗コマンドは`failed.txt`へ。
- 拡張子別容量 `du_by_ext.sh`：カレント配下のファイル容量を拡張子別で合算し、降順表示。拡張子なしは`(none)`。
- Lint `lint_shebang_strict.sh`：`*.sh` が `#!/usr/bin/env bash` と `set -euo pipefail` を含むかを検査。
- チェックサム `manifest.sh`：`sha256sum` のマニフェストを作成・検証（`verify`サブコマンド）。
