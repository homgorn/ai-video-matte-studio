#!/usr/bin/env python3
"""Query CLI for the Local AI Studio knowledge base (SQLite FTS5)."""

import sqlite3
import sys
from pathlib import Path

DB = Path(__file__).resolve().parent.parent / "db" / "knowledge.db"

def init_fts(conn):
    conn.execute("CREATE VIRTUAL TABLE IF NOT EXISTS kb_fts USING fts5(name, description, attributes, content='entities', content_rowid='rowid')")
    # External-content FTS5 tables need an explicit rebuild after entity imports.
    conn.execute("INSERT INTO kb_fts(kb_fts) VALUES('rebuild')")
    conn.commit()

def search(term: str):
    with sqlite3.connect(DB) as conn:
        init_fts(conn)
        try:
            rows = conn.execute(
                "SELECT e.name, e.type, e.description, e.confidence FROM kb_fts f JOIN entities e ON e.rowid = f.rowid WHERE kb_fts MATCH ? ORDER BY e.confidence DESC LIMIT 20",
                (term,),
            ).fetchall()
        except sqlite3.OperationalError:
            rows = conn.execute(
                "SELECT name, type, description, confidence FROM entities WHERE name LIKE ? OR description LIKE ? LIMIT 20",
                (f"%{term}%", f"%{term}%"),
            ).fetchall()
    for r in rows:
        print(f"[{r[3]}/10] {r[1]}: {r[0]} — {(r[2] or '')[:120]}")

def providers(min_vram=None, max_price=None, ssh=None):
    with sqlite3.connect(DB) as conn:
        rows = conn.execute("SELECT id, name, attributes, confidence FROM entities WHERE type='Service'").fetchall()
    for rid, name, attrs_json, conf in rows:
        import json
        attrs = json.loads(attrs_json or "{}")
        if ssh and not attrs.get("ssh"):
            continue
        print(f"[{conf}/10] {name}: {json.dumps(attrs, ensure_ascii=False)[:200]}")

def main():
    if len(sys.argv) < 2:
        print("Usage: query.py search <term> | query.py providers [--ssh]")
        return
    cmd = sys.argv[1]
    if cmd == "search":
        search(" ".join(sys.argv[2:]))
    elif cmd == "providers":
        providers(ssh="--ssh" in sys.argv)
    else:
        print("Unknown command")

if __name__ == "__main__":
    main()
