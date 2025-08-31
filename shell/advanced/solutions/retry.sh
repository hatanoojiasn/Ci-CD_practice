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

retry(){
  local n="${1:?}"; shift
  local base="${1:?}"; shift
  local attempt=1
  while :; do
    if "$@"; then return 0; fi
    rc=$?
    if [ "$attempt" -ge "$n" ]; then return "$rc"; fi
    # exp backoff with ±10% jitter
    delay=$(awk -v a="$attempt" -v b="$base" 'BEGIN{print b*(2^(a-1))}')
    jitter=$(awk -v d="$delay" 'BEGIN{srand(); print d*(0.9 + rand()*0.2)}')
    warn "retry $attempt/$n sleeping ${jitter}s (rc=$rc)"
    sleep "$jitter"
    attempt=$((attempt+1))
  done
}

# passthrough main
if [ "${BASH_SOURCE[0]}" = "$0" ]; then
  retry "$@"
fi
