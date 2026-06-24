#!/usr/bin/env bash
# ローカル Secret ファイルのメールアドレスを検証（Dashboard 登録前後）
set -euo pipefail
REPO_ROOT="$(cd "$(dirname "$0")/.." && pwd)"
cd "$REPO_ROOT"
bash scripts/prepare-dual-secrets.sh >/dev/null
python3 "${REPO_ROOT}/scripts/verify_local_secrets.py"
