#!/usr/bin/env bash
# solutions.sh: Shell 30問の模範解答例（各行が独立コマンド）
# 安全設定は利用側で個別に。
# 01
date +"%Y-%m-%d %H:%M"
# 02
grep -c ' 500"' data/access.log
# 03
find src -type f -name "*.sh" | wc -l
# 04
wc README.md
# 05
cut -d',' -f2 data/users.csv | tail -n +2 | sort | uniq
# 06
grep -Ff data/ng_words.txt data/input.txt
# 07
sed 's/$/ #CI/' data/input.txt > data/output_ci.txt
# 08
git rev-parse --short HEAD 2>/dev/null || echo NO_GIT
# 09
find . -type f -name "*.md" -mtime -1 -print
# 10
awk '{s+=$1} END{print s}' data/nums.txt
# 11
: "${TARGET:?set TARGET}"; find . -type f -name "*.${TARGET}" | wc -l
# 12
grep -E '^[A-Za-z]' data/mixed.txt
# 13
tr ' ' '\n' < data/words.txt | awk 'NF{c[$0]++} END{for(k in c)print c[k],k}' | sort -nr | head -n 3
# 14
grep -E '"level"\s*:\s*"ERROR"' data/log.jsonl
# 15
ls -lS | awk 'NR>1{print $9,$5}' | head -n 5
# 16
grep -E -o '[[:alnum:]_.%+-]+@[[:alnum:].-]+\.[A-Za-z]{2,}' data/emails.txt
# 17
find src -type f -name "*.sh" ! -perm -111 -print -exec chmod +x {} \;
# 18
mkdir -p chunks && split -l 1000 -d data/big.txt chunks/chunk_
# 19
sed -i 's#^http://#https://#' data/urls.txt
# 20
sort -t'=' -k1,1 data/kv.txt
# 21
grep -E -o '([0-9]{1,3}\.){3}[0-9]{1,3}' data/access.log | sort -u | wc -l
# 22
find . -type f -size 0 -print
# 23
find . -type f -name "*.tmp" -print # | xargs rm -f
# 24
git rev-parse --abbrev-ref HEAD
# 25
printf '['; paste -sd',' data/jsons/*.json; printf ']\n'
# 26
d="$1"; [ -n "$d" ] || { echo "usage: $0 DIR"; exit 1; }; find "$d" -maxdepth 1 -type f | wc -l
# 27
cores=$(getconf _NPROCESSORS_ONLN 2>/dev/null || nproc); echo "CORES=${cores} SHELL=${SHELL##*/}"
# 28
awk '{cmd="sha256sum \""$0"\""; cmd | getline out; close(cmd); print out}\' data/sha.txt
# 29
mkdir -p artifacts && tar cfz artifacts/pack.tar.gz .
# 30
git diff --name-only | grep -E '\.py$' || true
