#!/usr/bin/env python3
"""Verify .local secret files decode to expected Google accounts."""
from __future__ import annotations

import base64
import json
import os
import subprocess
import sys
import tempfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
EXPECT = {
    "GWS_CREDENTIALS_PICKLE_B64_AIRCLOSET.txt": ("aircloset", "r.yaguchi@air-closet.com"),
    "GWS_CREDENTIALS_PICKLE_B64_PERSONAL.txt": ("personal", "ewars2004@gmail.com"),
}


def main() -> int:
    fail = 0
    for fname, (profile, want) in EXPECT.items():
        path = ROOT / ".local" / fname
        if not path.is_file():
            print(f"❌ missing {path}")
            fail = 1
            continue
        data = path.read_text(encoding="utf-8").strip()
        td = tempfile.mkdtemp()
        cfg = Path(td) / "gws"
        cfg.mkdir()
        (cfg / "python-credentials.pickle").write_bytes(base64.b64decode(data))
        r = subprocess.run(
            [sys.executable, str(ROOT / "scripts/gws-verify-profile.py"), profile],
            env={**os.environ, "GWS_CONFIG_DIR": str(cfg)},
            capture_output=True,
            text=True,
            cwd=ROOT,
        )
        if r.returncode != 0:
            print(f"❌ {fname}: verify failed\n{r.stderr}")
            fail = 1
            continue
        decoder = json.JSONDecoder()
        idx = r.stdout.find("{")
        if idx < 0:
            print(f"❌ {fname}: no JSON in output")
            fail = 1
            continue
        email = decoder.raw_decode(r.stdout, idx)[0].get("email", "")
        if email == want:
            print(f"✅ {fname}: {email}")
        else:
            print(f"❌ {fname}: got {email}, want {want}")
            fail = 1
    return fail


if __name__ == "__main__":
    raise SystemExit(main())
