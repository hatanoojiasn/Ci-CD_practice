#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
echo "Shell advanced checks start"
bash solutions/rotate_logs.sh advanced/logs
test -f advanced/logs/app.log.1.gz
cnt=$(bash solutions/jsonl_sum_errors.sh advanced/data/app.log.jsonl)
[ "$cnt" = "1" ] || { echo "NG: jsonl_sum_errors expected 1, got $cnt"; exit 1; }
USER="World" bash solutions/render_template.sh advanced/templates/hello.tmpl advanced/templates/hello.txt
grep -q "Hello, World!" advanced/templates/hello.txt
bash solutions/manifest.sh create advanced.manifest
grep -q "advanced/templates/hello.txt" advanced.manifest
echo "Shell advanced checks OK"
