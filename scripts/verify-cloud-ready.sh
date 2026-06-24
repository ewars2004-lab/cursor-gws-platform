#!/usr/bin/env bash
# Cloud Agent 起動直後の汎用 GWS 検証（リポ固有の Sheets/Slides は各リポの verify を使う）
set -euo pipefail
ROOT="$(cd "$(dirname "$0")/.." && pwd)"
cd "$ROOT"
echo "=== cursor-gws-platform Cloud 検証（デュアル GWS） ==="
exec bash scripts/verify-gws-cloud.sh
