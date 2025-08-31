
# Python 解説（答えなし）

CI/CD 業務でよく使う **標準ライブラリ** と **実務構成** を意識した要点だけまとめます。**答えは書きません**（`solutions/` を後で確認）。

## 1. コード基本
- `argparse` で CLI を作る
- `logging` でログ出力（JSON も）
- 例外処理 / 型ヒント / `pathlib` / `datetime`

## 2. 設定とフォーマット
- `json` / `yaml` / `tomllib`（py>=3.11）
- `.env` 読み込み（環境変数優先）

## 3. テストと品質
- `pytest` のフィクスチャ / パラメタライズ
- `ruff` / `black` / `mypy`（今回は最小構成）

## 4. CIとのつなぎ
- exit code / 標準出力の整形
- フォルダ構成とキャッシュ／成果物出力（`artifacts/`）

---

次に **30 問の演習**（`problems.md`）へ。雛形は `src/` と `templates/` に。テストは `tests/` が用意されています。
