#!/usr/bin/env bash
# Install GWS rules into step-rope + WBS-cloud product repos.
set -euo pipefail

REPO_ROOT="$(cd "$(dirname "$0")/.." && pwd)"
RULES=(
  "gws-dual-account.mdc"
  "gws-platform-goal.mdc"
)

TARGETS=(
  "${HOME}/Projects/WBS-cloud"
  "${HOME}/Projects/step-rope/shuri-team"
  "${HOME}/Projects/step-rope/slide-team"
  "${HOME}/Projects/step-rope/teion-team"
)

for dir in "${TARGETS[@]}"; do
  if [[ ! -d "$dir" ]]; then
    echo "SKIP (no dir): $dir"
    continue
  fi
  if [[ "$(cd "$dir" && pwd)" == "$(cd "$REPO_ROOT" && pwd)" ]]; then
    continue
  fi
  for rule in "${RULES[@]}"; do
    src="${REPO_ROOT}/.cursor/rules/${rule}"
    dest="${dir}/.cursor/rules/${rule}"
    if [[ ! -f "$src" ]]; then
      echo "SKIP (no src): $src"
      continue
    fi
    mkdir -p "$(dirname "$dest")"
    cp "$src" "$dest"
    echo "✅ $dest"
  done
done
