import os
from pathlib import Path

plugins_dir = Path(r"H:\susa ai 500\DEPLOY-LOCAL-AI-STUDIO\plugins")
plugin_files = list(plugins_dir.rglob("*.md")) + list(plugins_dir.rglob("*.yml")) + list(plugins_dir.rglob("*.yaml")) + list(plugins_dir.rglob("*.json"))

license_count = 0
cost_note_count = 0

for f in plugin_files:
    content = f.read_text(encoding="utf-8")
    if "NON-COMMERCIAL" in content or "non-commercial" in content:
        license_count += 1
    if "PROVISIONAL" in content or "provisional" in content:
        cost_note_count += 1

print(f"Plugin files with license warning: {license_count} / {len(plugin_files)}")
print(f"Plugin files with provisional cost note: {cost_note_count} / {len(plugin_files)}")