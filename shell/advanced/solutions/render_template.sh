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

set +u
render(){
  local in="$1"; local out="$2"
  local content; content=$(cat "$in")
  # replace {{VAR}} by env
  while grep -q "{{[^}][^}]*}}" <<<"$content"; do
    content=$(perl -pe 's/{{\s*([A-Za-z_][A-Za-z0-9_]*)\s*}}/exists $ENV{$1}? $ENV{$1} : die("ENV $1 not set")/ge' <<<"$content")
  done
  printf "%s" "$content" > "$out"
}
set -u

in="${1:-advanced/templates/hello.tmpl}"
out="${2:-advanced/templates/hello.txt}"
render "$in" "$out"
