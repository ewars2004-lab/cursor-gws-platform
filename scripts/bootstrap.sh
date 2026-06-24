#!/usr/bin/env bash
# cursor-gws-platform: skills symlink + 依存（どの Mac でも同じ入口）
set -euo pipefail
REPO_ROOT="$(cd "$(dirname "$0")/.." && pwd)"
SKILLS_DST="${CURSOR_SKILLS_DIR:-$HOME/.cursor/skills}"

echo "==> cursor-gws-platform bootstrap ($REPO_ROOT)"

python3 -m venv "$REPO_ROOT/.venv" 2>/dev/null || true
# shellcheck disable=SC1091
source "$REPO_ROOT/.venv/bin/activate"
pip install -q -U pip
pip install -q -r "$REPO_ROOT/requirements.txt"
python3 -c "import playwright" 2>/dev/null && python3 -m playwright install chromium 2>/dev/null || true

mkdir -p "$SKILLS_DST"
for skill in "$REPO_ROOT/skills"/*/; do
  name="$(basename "$skill")"
  rm -rf "$SKILLS_DST/$name"
  ln -sf "$skill" "$SKILLS_DST/$name"
  echo "  linked skill: $name"
done

echo ""
echo "完了。次:"
echo "  cd $REPO_ROOT"
echo "  bash scripts/gws-bootstrap-all.sh    # またはチャットで「GWS環境整えて」"
echo "  bash scripts/gws-goal-status.sh"
