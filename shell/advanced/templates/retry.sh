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

# usage: retry N base_delay_sec cmd...
# TODO: 実装
