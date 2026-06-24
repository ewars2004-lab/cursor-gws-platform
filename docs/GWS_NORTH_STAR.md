# GWS プラットフォーム — 北極星仕様

## 目的（これがゴール）

**Cursor ワークスペース全体**で、今後どの GitHub リポでも:

- GWS 二重アカウント（`aircloset` / `personal`）を
- **ローカル Cursor** と **Cloud Agents** の両方から使える
- **どの Mac からでも**同じチーム（Skill + スクリプト）で整備できる

**Mac / ワークスペースで一度セットアップ。リポごとの OAuth・Secret 複製は原則なし。**

正本リポ: **`cursor-gws-platform`**（WBS-cloud ではない）

## 完了定義

| # | 条件 | 確認方法 |
|---|------|----------|
| L1 | aircloset OAuth 有効 | `gws-verify-profile.py aircloset` |
| L2 | personal OAuth 有効 | `gws-verify-profile.py personal` |
| L3 | グローバル MCP 有効 | `~/.cursor/mcp.json` + Cursor 再起動後にツール呼び出し |
| C1 | Dashboard Secrets 登録済み | Cloud Agents → Secrets に2名前 |
| C2 | 任意リポの Cloud Agent で GWS 動作 | VM 上で `verify-gws-cloud.sh` が OK |
| C2' | **ドライラン**（Agent 不要） | `bash scripts/gws-dry-run-cloud-verify.sh` |

## やらないこと

- WBS-cloud を GWS 正本とみなす
- ユーザーに Dashboard コピペを常態化する（Tier3 のみ）
- Cloud Agent を勝手に複数本起動する

## ローカル（どの Mac でも）

```bash
cd ~/Projects/cursor-gws-platform
bash scripts/gws-heal.sh --visual
bash scripts/gws-verify-workspace.sh
```

## Cloud（API キー不要・デフォルト）

1. Dashboard Secrets は workspace 共通
2. https://cursor.com/agents から任意リポで Agent 起動
3. `bash scripts/cloud-install.sh && bash scripts/verify-gws-cloud.sh`

## エージェント向けチェック

1. これは GWS 基盤か、特定プロダクト（WBS 等）か？
2. 正本パスは `~/Projects/cursor-gws-platform` か？
3. Tier3 以外をユーザーにやらせていないか？
