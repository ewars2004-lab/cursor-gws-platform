#!/usr/bin/env python3
"""Cursor Dashboard Secrets を Google Chrome (CDP) で登録・更新（デュアル GWS）。"""
from __future__ import annotations

import argparse
import sys
from pathlib import Path

REPO = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(Path(__file__).resolve().parent))

from gws_chrome_lib import connect_page, log, vlog, wait_for_url

DASHBOARD_URL = "https://cursor.com/dashboard/cloud-agents"

SECRETS = [
    ("GWS_CREDENTIALS_PICKLE_B64_AIRCLOSET", REPO / ".local" / "GWS_CREDENTIALS_PICKLE_B64_AIRCLOSET.txt"),
    ("GWS_CREDENTIALS_PICKLE_B64_PERSONAL", REPO / ".local" / "GWS_CREDENTIALS_PICKLE_B64_PERSONAL.txt"),
]


def secret_exists(page, name: str) -> bool:
    try:
        return page.get_by_role("button", name=name, exact=True).count() > 0
    except Exception:
        return name in page.inner_text("body")


def _open_secrets(page) -> None:
    page.goto(DASHBOARD_URL, wait_until="domcontentloaded")
    page.wait_for_timeout(2500)
    if not wait_for_url(page, "cursor.com/dashboard", timeout_sec=120):
        log("TIER3: Cursor ログインが必要 → 完了後「続けて」")
        raise RuntimeError("Dashboard に到達できませんでした")


def _dismiss_modals(page) -> None:
    for _ in range(3):
        page.keyboard.press("Escape")
        page.wait_for_timeout(250)
    close = page.locator('button[aria-label="Close"]')
    if close.count() and close.first.is_visible():
        close.first.click(force=True)
        page.wait_for_timeout(500)


def _fill_add_secret_form(page, name: str, secret_value: str) -> None:
    name_input = page.get_by_label("Name", exact=True)
    if name_input.count() == 0:
        name_input = page.locator('input[placeholder*="secret name" i]').last
    name_input.fill(name)

    value_input = page.get_by_label("Value", exact=True)
    if value_input.count() == 0:
        value_input = page.locator('input[type="password"], textarea').last
    value_input.fill(secret_value)
    page.wait_for_timeout(500)

    for i in range(page.get_by_role("button", name="Save").count()):
        btn = page.get_by_role("button", name="Save").nth(i)
        if not btn.is_disabled():
            btn.click()
            break
    page.wait_for_timeout(3000)


def add_secret(page, name: str, secret_value: str) -> None:
    _open_secrets(page)
    _dismiss_modals(page)
    if secret_exists(page, name):
        log(f"✅ Secret '{name}' は既に登録済み（追加スキップ）")
        return

    vlog(f"Secret 新規追加: {name}")
    page.get_by_role("button", name="Add Secrets").last.scroll_into_view_if_needed()
    page.get_by_role("button", name="Add Secrets").last.click()
    page.wait_for_timeout(1000)
    _fill_add_secret_form(page, name, secret_value)
    page.reload(wait_until="domcontentloaded")
    page.wait_for_timeout(2000)
    if secret_exists(page, name):
        log(f"✅ Secret '{name}' を登録しました")
    else:
        log(f"⚠️ '{name}' 登録未確認")


def replace_secret(page, name: str, secret_value: str) -> None:
    _open_secrets(page)
    _dismiss_modals(page)
    if not secret_exists(page, name):
        vlog(f"未登録のため新規追加: {name}")
        add_secret(page, name, secret_value)
        return

    vlog(f"Secret 更新: {name}")
    page.get_by_role("button", name=name, exact=True).click()
    page.wait_for_timeout(1500)

    value_input = page.locator('input[placeholder*="Leave blank" i]')
    if value_input.count() == 0:
        value_input = page.get_by_label("Value", exact=True)
    if value_input.count() == 0:
        raise RuntimeError(f"'{name}' の編集フォームが開けませんでした")

    value_input.first.fill(secret_value)
    page.wait_for_timeout(500)
    page.get_by_role("button", name="Save", exact=True).click()
    page.wait_for_timeout(3000)
    _dismiss_modals(page)
    page.reload(wait_until="domcontentloaded")
    page.wait_for_timeout(2000)
    log(f"✅ Secret '{name}' を更新しました")


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--replace", action="store_true", help="既存 Secret を上書き更新")
    parser.add_argument("--names", nargs="*", default=[], help="対象 Secret 名（省略時は両方）")
    args = parser.parse_args()

    targets = SECRETS
    if args.names:
        names = set(args.names)
        targets = [(n, p) for n, p in SECRETS if n in names]

    missing = [name for name, path in targets if not path.is_file()]
    if missing:
        log(f"ERROR: .local に Secret ファイルがありません: {missing}")
        log("先に: bash scripts/prepare-dual-secrets.sh")
        return 1

    try:
        import playwright  # noqa: F401
    except ImportError:
        log("playwright 未インストール")
        return 1

    pw, browser, page = connect_page(DASHBOARD_URL)
    try:
        fn = replace_secret if args.replace else add_secret
        for name, path in targets:
            fn(page, name, path.read_text(encoding="utf-8").strip())
    finally:
        browser.close()
        pw.stop()

    log("Dashboard Secrets 完了")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
