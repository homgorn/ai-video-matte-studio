#!/usr/bin/env python3
"""Final repo integrity checks: presets, plugins, safety, no fabricated costs."""

import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
issues = []

presets = list((ROOT / "workflows" / "presets").glob("*.yaml"))
if len(presets) < 40:
    issues.append(f"Only {len(presets)} presets (expected >=40)")

plugins = [p for p in (ROOT / "plugins").rglob("*") if p.is_file()]
if len(plugins) < 13:
    issues.append(f"Only {len(plugins)} plugin files (expected >=13)")

for p in plugins:
    text = p.read_text(encoding="utf-8", errors="ignore")
    if "NEVER delete" not in text:
        issues.append(f"Plugin missing safety rule: {p.relative_to(ROOT)}")

for p in presets:
    text = p.read_text(encoding="utf-8", errors="ignore")
    if "matanyone2" in text.lower() and not any(k in text.lower() for k in ["license_warning", "non-commercial"]):
        issues.append(f"Preset missing license warning: {p.name}")
    if "$5-7" in text:
        issues.append(f"Stale fabricated cost in {p.name}")

required = ["README.md", "README.ru.md", "LICENSE", "GPU_INFERENCE_RESEARCH_REPORT.md",
            "research/RESEARCH_EXPANSION.md", "site/index.html", "site/llms.txt",
            "calculator/data.json", "db/knowledge.db", "db/knowledge_graph.json"]
for rel in required:
    if not (ROOT / rel).exists():
        issues.append(f"Missing required file: {rel}")

print(f"Presets: {len(presets)} | Plugins: {len(plugins)} | Issues: {len(issues)}")
for i in issues:
    print(f"  - {i}")
sys.exit(1 if issues else 0)
