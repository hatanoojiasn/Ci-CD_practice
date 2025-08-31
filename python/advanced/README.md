
# Python Advanced（関数設計・並列・設定合成・プラグイン）※解説のみ

- サブコマンドCLI（`argparse`）＋ ロギング設定
- ストリーム処理（JSONL）＋ フィルタ関数の差し替え
- 再試行（指数バックオフ＋ジッタ）デコレータ
- 並列ハッシュ（`concurrent.futures.ThreadPoolExecutor`）
- 簡易DAG実行（トポロジカルソート）
- 設定の優先順位：CLI > ENV > YAML
- サブプロセスの安全ラッパー

問題は `problems.md`、テストは `tests/test_adv.py`。実装は `src/advapp/` に。
