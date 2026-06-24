# 新プロダクトリポ向け GWS ブートストラップ

新しい step-rope リポジトリでも **同じ2アカウント・2 MCP** を使う。リポジトリごとに OAuth や MCP JSON を複製しない。

## やること（リポジトリ側）

1. README または `docs/MCP_SETUP.md` に1行追記:

   > Google Workspace: [cursor-gws-platform/docs/GWS_DUAL_ACCOUNT.md](https://github.com/ewars2004-lab/cursor-gws-platform/blob/main/docs/GWS_DUAL_ACCOUNT.md)

2. **`.cursor/mcp.json` は作らない**（グローバル `~/.cursor/mcp.json` が正本）

3. Cloud Agent を使う場合、リポジトリ固有の Secret は不要。Dashboard の workspace 共通 Secret をそのまま使う。

4. Cloud で GWS を使うリポには Mac で:

   ```bash
   bash ~/Projects/cursor-gws-platform/scripts/install-gws-per-repo-cloud.sh
   ```

## やること（どの Mac でも・全リポ共通）

```bash
cd ~/Projects/cursor-gws-platform
bash scripts/bootstrap.sh
bash scripts/gws-bootstrap-all.sh
```

詳細: `docs/NEW_MAC.md`

## Cloud Agent 起動時

```bash
bash scripts/cloud-install.sh
bash scripts/verify-gws-cloud.sh
```

プロダクト固有の検証（WBS Sheets 等）は各リポの `verify-cloud-ready.sh` を使う。
