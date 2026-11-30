#!/usr/bin/env python3
"""P0 KB fix: mark duplicate hardware entities as deprecated without deleting rows.

Rule: NO deletion. Duplicate rows get canonical_name prefix 'deprecated:',
attributes['merged_into'] = keeper id, and lower confidence. All triplets and
wiki_index references are repointed to the keeper. Run once; safe to re-run.
"""

import json
import re
import sqlite3
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
DB = ROOT / "db" / "knowledge.db"

def normalize(name: str) -> str:
    s = name.lower()
    s = s.replace("nvidia ", "").replace("generation ", "")
    s = re.sub(r"\s*\d+\s*gb", "", s)
    s = re.sub(r"[^a-z0-9]+", "", s)
    return s

def main():
    with sqlite3.connect(DB) as conn:
        conn.row_factory = sqlite3.Row
        rows = conn.execute("SELECT id, canonical_name, name, type, attributes, confidence FROM entities WHERE type='Hardware'").fetchall()
        groups = {}
        for r in rows:
            key = normalize(r["name"])
            groups.setdefault(key, []).append(dict(r))
        merged = 0
        for key, items in groups.items():
            if len(items) < 2:
                continue
            # keeper: highest confidence, then richest attributes
            keeper = sorted(items, key=lambda x: (x["confidence"], len(x["attributes"])), reverse=True)[0]
            for d in items:
                if d["id"] == keeper["id"]:
                    continue
                attrs = json.loads(d["attributes"] or "{}")
                attrs["merged_into"] = keeper["id"]
                attrs["deprecated_reason"] = "duplicate entity merged by dedupe_kb.py; no data deleted"
                conn.execute("UPDATE entities SET canonical_name=?, attributes=?, confidence=? WHERE id=?",
                             (f"deprecated:{d['canonical_name']}", json.dumps(attrs), min(d["confidence"], 3.0), d["id"]))
                conn.execute("UPDATE triplets SET subject_id=? WHERE subject_id=?", (keeper["id"], d["id"]))
                conn.execute("UPDATE triplets SET object_id=? WHERE object_id=?", (keeper["id"], d["id"]))
                conn.execute("UPDATE wiki_index SET entity_id=? WHERE entity_id=?", (keeper["id"], d["id"]))
                merged += 1
        conn.commit()
    print(f"Deprecated duplicate rows (no deletion): {merged}")
    print(f"Active hardware entities: {len(groups) - sum(1 for g in groups.values() if len(g) > 1)}")

if __name__ == "__main__":
    main()
