#!/usr/bin/env python3
"""Local technical SEO audit for site/*.html — no external services, no fabricated metrics."""

import re
import sys
from pathlib import Path

SITE = Path(__file__).resolve().parent.parent / "site"
BASE = "https://homgorn.github.io/ai-video-matte-studio/"

def audit_html(path: Path):
    html = path.read_text(encoding="utf-8")
    name = path.name
    issues = []
    for needle, label in [
        ('<meta name="description"', "meta description"),
        ('<link rel="canonical"', "canonical"),
        ('<h1>', "H1"),
        ('application/ld+json', "JSON-LD"),
        ('<title>', "title"),
    ]:
        if needle not in html:
            issues.append(f"missing {label}")
    title = re.search(r"<title>(.*?)</title>", html, re.S)
    desc = re.search(r'<meta name="description" content="(.*?)"', html, re.S)
    answer = 'class="answer"' in html
    if not answer:
        issues.append("no answer-first block")
    return {
        "file": name,
        "title_len": len(title.group(1)) if title else 0,
        "description_len": len(desc.group(1)) if desc else 0,
        "answer_first": answer,
        "issues": issues,
    }

def main():
    rows = [audit_html(p) for p in sorted(SITE.glob("*.html"))]
    print(f"Local SEO audit — {len(rows)} HTML pages")
    print(f"{'File':20} {'title':>6} {'desc':>6} {'answer':>7}  issues")
    for r in rows:
        print(f"{r['file']:20} {r['title_len']:>6} {r['description_len']:>6} {str(r['answer_first']):>7}  {', '.join(r['issues']) or 'OK'}")
    bad = sum(1 for r in rows if r["issues"])
    print(f"\nPages with issues: {bad}/{len(rows)}")
    print("Note: this is a local structural check only. No rankings, indexing or traffic data is claimed.")
    return 1 if bad else 0

if __name__ == "__main__":
    sys.exit(main())
