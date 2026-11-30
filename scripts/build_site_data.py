#!/usr/bin/env python3
"""Build site/data.js from calculator/data.json — same-origin, no runtime fetch."""

import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
src = ROOT / "calculator" / "data.json"
dst = ROOT / "site" / "data.js"

data = json.loads(src.read_text(encoding="utf-8"))
js = "window.STUDIO_DATA = " + json.dumps(data, ensure_ascii=False, indent=2) + ";\n"
dst.write_text(js, encoding="utf-8")
print(f"Wrote {dst} ({len(js)} bytes)")
