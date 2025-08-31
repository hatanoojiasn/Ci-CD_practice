#!/usr/bin/env bash
set -euo pipefail
IFS=$'\n\t'

log(){ printf '[INFO] %s\n' "$*"; }
warn(){ printf '[WARN] %s\n' "$*" >&2; }
err(){ printf '[ERR ] %s\n' "$*" >&2; }
die(){ code=${1:-1}; line=${2:-0}; err "failed at line ${line}"; exit "$code"; }
cleanup(){ :; }
trap 'cleanup' EXIT
trap 'die $? $LINENO' ERR

cmd="${1:-create}"
file="${2:-manifest.sha256}"

if [ "$cmd" = "create" ]; then
  find . -type f ! -path "./.git/*" -print0 | xargs -0 sha256sum > "$file"
  log "created $file"
elif [ "$cmd" = "verify" ]; then
  sha256sum -c "$file"
else
  err "usage: $0 [create|verify] [file]"; exit 2
fi
