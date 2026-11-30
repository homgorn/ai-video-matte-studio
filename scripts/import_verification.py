#!/usr/bin/env python3
"""Add primary-source license verification triplets to the KB."""

import sys
from pathlib import Path
ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "scripts"))
from knowledge_base import KnowledgeBase, create_triplet

kb = KnowledgeBase()
mat = kb.find_entities(type_="Model", name_contains="MatAnyone 2")
rvm = kb.find_entities(type_="Model", name_contains="RobustVideoMatting")
biref = kb.find_entities(type_="Model", name_contains="BiRefNet")

if mat:
    kb.upsert_triplet(create_triplet(mat[0].id, "license", None, object_value="NTU S-Lab License 1.0 — NON-COMMERCIAL ONLY",
        confidence=10.0, source_url="https://github.com/pq-yang/MatAnyone2/blob/main/LICENSE.txt",
        evidence="LICENSE.txt: 'Redistribution and use for non-commercial purpose...' retrieved 2026-11-30"))
if rvm:
    kb.upsert_triplet(create_triplet(rvm[0].id, "license", None, object_value="GPL-3.0",
        confidence=10.0, source_url="https://github.com/PeterL1n/RobustVideoMatting", evidence="official repo LICENSE"))
    kb.upsert_triplet(create_triplet(rvm[0].id, "measured_speed_hd_1080p_fps", None, object_value="172",
        confidence=10.0, source_url="https://github.com/PeterL1n/RobustVideoMatting", evidence="RTX 3090 FP16, tensor throughput only"))
if biref:
    kb.upsert_triplet(create_triplet(biref[0].id, "license", None, object_value="MIT (code + weights, owner confirmed)",
        confidence=9.0, source_url="https://github.com/ZhengPeng7/BiRefNet/issues/316", evidence="Owner statement 2026-07-29"))
    kb.upsert_triplet(create_triplet(biref[0].id, "license_risk", None, object_value="DIS5K dataset lineage — v2 will separate",
        confidence=8.0, source_url="https://github.com/ZhengPeng7/BiRefNet/issues/306"))

kb.export_knowledge_graph(ROOT / "db" / "knowledge_graph.json")
print("License verification triplets added.")
