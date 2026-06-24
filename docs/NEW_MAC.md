# どの Mac からでも — 初回ブートストラップ

「旧 Mac から引っ越し」ではなく、**今開いている Mac** で足りないものを埋める手順。

## 1. リポジトリ

```bash
git clone https://github.com/ewars2004-lab/cursor-gws-platform.git ~/Projects/cursor-gws-platform
cd ~/Projects/cursor-gws-platform
bash scripts/bootstrap.sh
```

## 2. OAuth アプリ JSON（各 Mac で1回）

リポに入れない。次のどちらか:

| 方法 | 手順 |
|------|------|
| A. 安全な共有ストア | 1Password 等から `client_secret.json` を2つ取得 |
| B. Google Cloud Console | 同じ OAuth アプリの JSON を再ダウンロード |

配置:

```bash
mkdir -p ~/.config/gws-aircloset ~/.config/gws
# aircloset 用 → ~/.config/gws-aircloset/client_secret.json
# personal 用  → ~/.config/gws/client_secret.json
```

## 3. 自走 heal

```bash
bash scripts/gws-bootstrap-all.sh
# またはチャット: GWS環境整えて
```

- Google OAuth（aircloset / personal）→ **Tier3**
- `~/.cursor/mcp.json` はスクリプトが書く
- `.local/GWS_CREDENTIALS_*.txt` は pickle から自動生成

## 4. Dashboard Secrets（必要なときだけ）

ワークスペースで既に正しければスキップ可。更新時:

```bash
bash scripts/gws-dashboard-sync-secrets.sh
```

## 5. 完了確認

```bash
bash scripts/gws-goal-status.sh
```

## レイヤー整理

| 層 | Mac ごと？ | リポ？ |
|----|-----------|--------|
| スクリプト・Skill | 共通 | ✅ git |
| pickle / mcp.json | Mac ごと | ❌ スクリプトが生成 |
| Dashboard Secrets | ワークスペース共通 | ❌ CDP で同期 |
