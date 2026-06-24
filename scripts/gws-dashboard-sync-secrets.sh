#!/usr/bin/env bash
# Dashboard Secrets をローカル正本で同期（ユーザー操作不要・Tier3 のみ）
set -euo pipefail
REPO_ROOT="$(cd "$(dirname "$0")/.." && pwd)"
cd "$REPO_ROOT"
export GWS_VISUAL=1

echo "[gws-dashboard-sync] ローカル Secret 検証"
bash scripts/verify-local-secrets.sh

echo "[gws-dashboard-sync] Dashboard 上書き更新"
python3 scripts/chrome-dashboard-setup.py --replace

echo "[gws-dashboard-sync] 完了"
