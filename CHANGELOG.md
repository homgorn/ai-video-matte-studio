# Changelog

All notable changes to AI Video Matte Studio. Dates UTC. Claims marked MEASURED / REPORTED / INFERRED.

## 2026-11-30

### Added
- Initial repository (public, MIT): README RU/EN, LICENSE, CONTRIBUTING, docs (SPEC, GLOSSARY, PLAYBOOK, DECISIONS, SEO_GEO_PLAN).
- `GPU_INFERENCE_RESEARCH_REPORT.md` — 1,245-line deep research on Google Colab, spot VMs, 30+ GPU clouds; decision matrix and top-3 picks (REPORTED, 8/10).
- SQLite knowledge base `db/knowledge.db` + `db/knowledge_graph.json`; wiki under `wiki/`; complementary KG artifacts (`entities.yaml`, `triplets.ttl`, `schema.sql`).
- `research/RESEARCH_EXPANSION.md` + `expansion_entities.json` — 6 gaps: RU/CIS payments, Asian clouds, credits, **model licenses**, alternative matting, RU P2P (29 sources, 44 entities).
- `calculator/` — GPU cost calculator data (browser + Python core) with IDE plugin generator; 13 IDE targets.
- `site/` — GitHub Pages site (5 pages), JSON-LD, sitemap, robots, llms.txt; GitHub Actions deploy workflow.
- `workflows/` — ~57 GPU presets and decision tree; `plugins/` — universal IDE adapters.
- `tests/` — 18 deterministic tests; `scripts/site_audit.py`; `tests/BENCHMARKS.md` (empty, MEASURED-only).

### Fixed / corrected
- KB duplicates: 13 duplicate hardware rows deprecated (NOT deleted) by `scripts/dedupe_kb.py`.
- Cost estimates: earlier per-video numbers were inflated ~5x due to a misread of "40 sec" (whole clip, not per frame). All estimates now PROVISIONAL; no fabricated precision.
- License blockers surfaced: MatAnyone2 NTU S-Lab non-commercial; Depth-Anything-V2 Base/Large/Giant and BRIA RMBG CC-BY-NC; IC-Light V2 non-commercial. Commercial path: RobustVideoMatting / BiRefNet / Depth-Anything-V2 Small.
- GitHub Pages: enabled via API after initial workflow failure (configure-pages needs Pages enabled first); deploy verified via webfetch.

### Known gaps
- No real benchmark yet — `tests/BENCHMARKS.md` empty.
- No measured RU payment success (community reports only).
- No external SEO backlinks / webmaster panels (needs user action).
- GCP/Azure/Oracle pricing pages returned 404/403 during research — prices from alternate sources.
