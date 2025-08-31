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

log_dir="${1:-advanced/logs}"
log_dir="${log_dir%/}"
mkdir -p "$log_dir"

rotate_one(){
  local f="$1"
  local sz; sz=$(stat -c %s "$f")
  if [ "$sz" -le 102400 ]; then return 0; fi
  # shift generations: .2.gz -> .3.gz, .1.gz -> .2.gz
  for i in 3 2 1; do
    if [ -f "${f}.${i}.gz" ]; then
      nxt=$((i+1))
      [ "$nxt" -le 3 ] && mv -f "${f}.${i}.gz" "${f}.${nxt}.gz" || rm -f "${f}.${i}.gz"
    fi
  done
  gzip -c "$f" > "${f}.1.gz"
  : > "$f"
  log "rotated $f"
}

export -f rotate_one
find "$log_dir" -type f -name '*.log' -print0 | xargs -0 -I{} bash -c 'rotate_one "$@"' _ {}
