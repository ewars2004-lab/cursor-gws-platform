# cursor-gws-platform

Cursor ワークスペース全体の **GWS 二重アカウント基盤**（ローカル + Cloud）。

WBS-cloud・slide-team 等のプロダクトリポとは別。どの Mac からでも同じ手順で環境を整える。

## 入口

```bash
cd ~/Projects/cursor-gws-platform
bash scripts/bootstrap.sh
bash scripts/gws-bootstrap-all.sh
```

または Cursor チャット: **「GWS環境整えて」**（`gws-platform` Skill）

## ドキュメント

| ファイル | 内容 |
|----------|------|
| [docs/GWS_NORTH_STAR.md](docs/GWS_NORTH_STAR.md) | 目的・完了条件 |
| [docs/NEW_MAC.md](docs/NEW_MAC.md) | どの Mac からでも（引っ越しではない） |
| [docs/GWS_DUAL_ACCOUNT.md](docs/GWS_DUAL_ACCOUNT.md) | アカウントの使い分け |
| [docs/NEW_REPO_GWS.md](docs/NEW_REPO_GWS.md) | 新プロダクトリポ向け |

## ステータス確認

```bash
bash scripts/gws-goal-status.sh
```

## 他リポへの配布

```bash
bash scripts/install-gws-per-repo-cloud.sh   # cloud-install + verify をコピー
bash scripts/install-gws-cursor-rules.sh   # .cursor/rules をコピー
```
