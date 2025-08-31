
# CI/CD Practice: Shell & Python (30+30)

日本語の学習用リポジトリです。**解説 → 問題 → 解答** の順で構成されています。GitHub へ push すると、`.github/workflows/ci.yml` が **自動採点**（pytest & shell checks）を実行します。

## 使い方（推奨フロー）
1. まず `shell/README.md` と `python/README.md` の **解説** を読みます（※解答は含みません）。
2. `shell/problems.md` と `python/problems.md` を開き、**1 問ずつ** `templates/` にある雛形から実装します。
3. ローカルで `./shell/check.sh` と `pytest -q` を実行し、**実行結果を確認**します。
4. 実装が終わったら **GitHub に push** します。CI が自動で採点します。
5. 自己採点が終わったら、`solutions/` を参照して差分を確認します。

> 受講スタイルに合わせて、「最初は雛形（templates）だけ見て書く → テストを緑にする → 最後に solutions で確認」という流れを推奨。

---

## ローカル実行
```bash
# Shell 側
chmod +x shell/check.sh
./shell/check.sh

# Python 側
pip install -r python/requirements.txt
pytest -q
```

## CI（GitHub Actions）
`push` か `pull_request` が発生すると、`pytest` と `shell/check.sh` が走ります。
