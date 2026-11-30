import os
import yaml
from pathlib import Path

presets_dir = Path(r"H:\susa ai 500\DEPLOY-LOCAL-AI-STUDIO\workflows\presets")

LICENSE_WARNING_FULL = """NON-COMMERCIAL MODELS LOADED:
- MatAnyone2: NTU S-Lab License 1.0 (NON-COMMERCIAL ONLY)
- IC-Light: Non-commercial license
- Depth-Anything-V2 Base/Large: CC-BY-NC-4.0
See research/RESEARCH_EXPANSION.md for permissive alternatives (RobustVideoMatting GPL-3.0, BiRefNet MIT-code, Depth-Anything-V2 Small Apache-2.0).
This preset is for RESEARCH / PERSONAL / NON-COMMERCIAL use only."""

LICENSE_WARNING_DEPTH_SMALL_ONLY = """Depth-Anything-V2 Small (Apache-2.0) loaded - permissive.
MatAnyone2 and IC-Light NOT loaded in this preset.
See research/RESEARCH_EXPANSION.md for full license audit."""

LICENSE_WARNING_NONE = """No non-commercial models loaded in this preset.
All models: Apache-2.0, MIT, or permissive.
See research/RESEARCH_EXPANSION.md for full license audit."""

def determine_license_warning(models_to_load, enabled_stages):
    models = set(models_to_load)
    has_matanyone = any('matanyone' in m.lower() for m in models)
    has_iclight = any('ic-light' in m.lower() or 'iclight' in m.lower() for m in models)
    has_depth_large = any('depth-anything' in m.lower() and 'small' not in m.lower() for m in models)
    has_depth_small = any('depth-anything-v2-small' in m.lower() for m in models)
    has_relight = 'relight' in enabled_stages
    if has_matanyone or has_iclight or has_depth_large or (has_relight and not has_depth_small):
        return LICENSE_WARNING_FULL
    elif has_depth_small:
        return LICENSE_WARNING_DEPTH_SMALL_ONLY
    else:
        return LICENSE_WARNING_NONE

def clean_notes(notes):
    if not notes:
        return notes
    lines = notes.split('\n')
    cleaned = []
    for line in lines:
        if any(phrase in line.lower() for phrase in [
            'estimated cost for 1 hour',
            'estimated cost for 1hr',
            'cost for 1 hour',
            '~$5-7',
            '~$8-14',
            '~$3.00',
            '~$16.50',
            '~$21.00',
            'per hour of video',
            'per hour video',
            'total: ~$',
            'total ~$',
        ]):
            continue
        cleaned.append(line)
    return '\n'.join(cleaned).strip()

count = 0
for yaml_file in presets_dir.glob('*.yaml'):
    with open(yaml_file, 'r', encoding='utf-8') as f:
        data = yaml.safe_load(f)
    models = data.get('models_to_load', [])
    stages = data.get('enabled_stages', [])
    data['license_warning'] = determine_license_warning(models, stages)
    if 'notes' in data:
        data['notes'] = clean_notes(data['notes'])
    if 'cost_estimate_per_hour_usd' not in data:
        data['cost_estimate_per_hour_usd'] = 0.0
    with open(yaml_file, 'w', encoding='utf-8') as f:
        yaml.dump(data, f, default_flow_style=False, sort_keys=False, allow_unicode=True)
    count += 1
print(f'Updated {count} preset files')