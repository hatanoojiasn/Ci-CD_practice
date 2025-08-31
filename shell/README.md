
# Shell 解説（答えなし）

> ここでは **Bash の基礎** と **CI/CD 実務で頻出のコマンド** をコンパクトに整理します。> 以下はあくまでヒントと背景だけで、**答えは書きません**。

## 1. 基本文法の超要点
- 変数: `name="alice"`, 参照: `$name`（ダブルクォートで展開）
- 配列: `arr=(a b c)`, `${arr[0]}`, `"${arr[@]}"`
- 条件分岐: `if [[ condition ]]; then ... elif ... else ... fi`
- 比較演算: 整数 `-eq -ne -lt -le -gt -ge`、文字列 `== != -z -n`
- ループ: `for x in ...; do ...; done` / `while read line; do ...; done`
- 関数: `foo() { echo "ok"; }`
- set -euo pipefail: **CI で推奨**（未定義変数エラー化、パイプ失敗検知）

## 2. ファイル/テキスト操作
- `echo`, `printf`, `cat`, `tac`, `nl`, `head`, `tail`, `sort`, `uniq`, `cut`, `paste`, `tr`
- `grep`（`-E` 正規表現, `-r` 再帰, `-n` 行番号）
- `sed`（置換, 抽出, 行削除）, `awk`（列抽出, 集計）
- find と xargs（**大規模処理で必須**）

## 3. アーカイブ/圧縮/チェックサム
- `tar cfz` / `tar xfz`, `zip/unzip`, `sha256sum`

## 4. Git & CI の実務 Tips
- `git diff --name-only`, `git ls-files`, `git rev-parse --short HEAD`
- 変更ファイルだけ Lint/テスト、タグ・ブランチ条件実行、ジョブの依存関係

## 5. 安全性・可搬性
- スペース/改行を含むファイル名対策: `find -print0 | xargs -0 ...`
- IFS の扱い / クォート徹底
- `trap` で一時ファイル削除

---

次に **30 問の演習**（`problems.md`）を解きましょう。雛形は `templates/` にあります。回答例は `solutions/` にありますが、**先に自分で実装**してください。
