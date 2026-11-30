#!/usr/bin/env python3
"""Import expansion research entities (payments, licenses, alternatives) into the KB."""

import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "scripts"))
from knowledge_base import KnowledgeBase, create_entity, create_triplet

SRC = ROOT / "research" / "expansion_entities.json"

def main():
    kb = KnowledgeBase()
    data = json.loads(SRC.read_text(encoding="utf-8"))
    entities = data if isinstance(data, list) else (data.get("entities") or data.get("items") or [])
    imported = 0
    for item in entities:
        eid = str(item.get("id", ""))
        etype = str(item.get("type", "Concept"))
        name = str(item.get("name", eid))
        attrs = dict(item.get("attributes") or {})
        if item.get("evidence_type"):
            attrs["evidence_type"] = item["evidence_type"]
        ent = create_entity(
            type_=etype if etype in {"Service", "Hardware", "Model", "Concept", "Organization"} else "Concept",
            name=name,
            description=str(item.get("description", ""))[:500],
            attributes=attrs,
            source_urls=list(item.get("source_urls") or []),
            confidence=float(item.get("confidence", 7.0)),
        )
        kb.upsert_entity(ent)
        # Licence / compatibility triplets
        if "license" in attrs:
            kb.upsert_triplet(create_triplet(ent.id, "has_license", None, object_value=str(attrs["license"]),
                confidence=float(item.get("confidence", 7.0)), source_url="research/RESEARCH_EXPANSION.md"))
        if "commercial_use" in attrs:
            kb.upsert_triplet(create_triplet(ent.id, "commercial_use", None, object_value=str(attrs["commercial_use"]),
                confidence=float(item.get("confidence", 7.0)), source_url="research/RESEARCH_EXPANSION.md"))
        imported += 1
    kb.export_knowledge_graph(ROOT / "db" / "knowledge_graph.json")
    print(f"Imported {imported} expansion entities. Total entities: {len(kb.find_entities())}")

if __name__ == "__main__":
    main()
