#!/usr/bin/env bash
set -euo pipefail
base="${1:-origin/main}"
git fetch -q || true
git diff --name-only "$base"...HEAD
