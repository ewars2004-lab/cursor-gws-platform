---
name: gws-platform
description: >-
  ワークスペース全体の GWS 二重アカウント基盤（ローカル + Cloud）をどの Mac からでも自走セットアップ。
  「GWS環境整えて」「環境整えて」「GWS二重アカウント」「workspace GWS」で起動。
  Tier3（指紋・Google ログイン）以外はユーザーに Dashboard コピペや API キー入力を求めない。
---

# GWS プラットフォームチーム（オーケストレータ）

**正本:** `~/Projects/cursor-gws-platform`（WBS-cloud ではない）

**仕様:** `docs/GWS_NORTH_STAR.md`

## 目的

- **全 GitHub リポ**で aircloset + personal の GWS を **ローカル Cursor と Cloud Agents** で使える
- **どの Mac からでも**同じ合言葉で起動。旧 Mac からのコピーは前提にしない
- このリポは WBS・slide・shuri 等の **プロダクトリポとは別**

## 起動トリガー

- `GWS環境整えて` / `環境整えて` / `GWS二重アカウント` / `workspace GWS`
- `gws-bootstrap` / `北極星` / `GWSプラットフォーム`

## ユーザー契約

| やる | やらない |
|------|----------|
| 今の Mac で欠けているものを検出して heal | 「旧 Mac からコピーして」 |
| Dashboard Secret 同期（CDP） | Dashboard コピペ・API キー手入力を依頼 |
| Tier3 で止まり「続けて」待つ | Cloud Agent を勝手に複数本起動 |

## 実行フロー

```bash
cd ~/Projects/cursor-gws-platform
bash scripts/bootstrap.sh                 # 初回 or skill 未リンク時
bash scripts/gws-heal.sh --visual
bash scripts/verify-local-secrets.sh
bash scripts/gws-dashboard-sync-secrets.sh
bash scripts/install-gws-per-repo-cloud.sh
bash scripts/install-gws-cursor-rules.sh
bash scripts/gws-goal-status.sh
```

## ナレッジ

1. Integrations に API キー UI はない（デフォルト経路は UI + Secrets）
2. pickle / `.local/*.txt` は Mac ごとに生成（git に入れない）
3. Dashboard Secrets はワークスペース共通（更新時だけ同期）
4. Secret 更新は Secret 名ボタン → `Leave blank to keep` → Save
5. `client_secret.json` は Google Cloud OAuth アプリ JSON（`docs/NEW_MAC.md`）
