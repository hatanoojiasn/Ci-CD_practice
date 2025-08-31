
# Shell Advanced（関数設計・大きめスクリプト）※解説のみ

ここでは実務で困りがちな **堅牢性・再利用性・並列化・ロック・バックオフ** などを扱います。

## 設計ポイント
- `set -euo pipefail` と `IFS=$'\n\t'` を基本にし、**未定義変数をエラー化**。
- 関数で分割：`main`/`parse_args`/`run`/`cleanup`/`die`。
- エラーハンドリング：`trap 'cleanup' EXIT`、`trap 'die $? $LINENO' ERR`。
- ロック：`flock` で排他実行。
- 並列：`xargs -P` や `GNU parallel` がない前提なら `xargs -P` を優先。
- 一時ファイル：`mktemp` で作成し、`cleanup` で削除。
- ログ：`log()`, `warn()`, `err()` を用意して出力先を分ける。

> まずは `problems.md` を確認し、`templates/` から実装してください。回答例は `solutions/`。CI は `shell/check_advanced.sh` が回します。
