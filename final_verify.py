from pathlib import Path

plugins_dir = Path(r"H:\susa ai 500\DEPLOY-LOCAL-AI-STUDIO\plugins")
exts = ["*.md", "*.yml", "*.yaml", "*.json", "*.cursorrules", "*.windsurfrules", "*.roorules", "*.clinerules", "*.conf.yml"]
plugin_files = []
for ext in exts:
    plugin_files.extend(list(plugins_dir.rglob(ext)))

print(f"Total plugin files: {len(plugin_files)}")

license_count = 0
cost_note_count = 0

for f in plugin_files:
    content = f.read_text(encoding="utf-8")
    rel = f.relative_to(plugins_dir)
    has_license = "NON-COMMERCIAL" in content or "non-commercial" in content
    has_cost = "PROVISIONAL" in content or "provisional" in content
    if has_license:
        license_count += 1
    else:
        print(f"  MISSING LICENSE: {rel}")
    if has_cost:
        cost_note_count += 1
    else:
        print(f"  MISSING COST NOTE: {rel}")

print(f"Plugin files with license warning: {license_count} / {len(plugin_files)}")
print(f"Plugin files with provisional cost note: {cost_note_count} / {len(plugin_files)}")

# Also verify presets
presets_dir = Path(r"H:\susa ai 500\DEPLOY-LOCAL-AI-STUDIO\workflows\presets")
files = list(presets_dir.glob("*.yaml"))

license_count = 0
bad_cost_count = 0

for f in files:
    content = f.read_text(encoding="utf-8")
    if "license_warning:" in content:
        license_count += 1
    if any(phrase in content for phrase in ["~$5-7", "~$8-14", "~$3.00", "~$16.50", "~$21.00", "per hour of video", "total: ~$", "total ~$"]):
        bad_cost_count += 1
        print(f"FOUND BAD COST IN: {f.name}")

print(f"\nPreset files with license_warning: {license_count} / {len(files)}")
print(f"Preset files with bad cost estimates: {bad_cost_count} / {len(files)}")