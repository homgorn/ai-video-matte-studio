# Spec — AI Video Matte Studio

## Problem Statement

A user has video footage with a speaker and needs a background removed/replaced locally (privacy) with studio audio and subtitles. The original Windows agent skill describes a 6-stage pipeline but requires 16–24 GB VRAM; the user's actual laptop has a 4 GB Maxwell GPU that modern PyTorch cannot use. There is no decision support for choosing a cloud GPU, no reproducible setup path, no IDE-integrated workflow, and no cost estimation tool. Research already exists but is scattered across ad-hoc markdown, a SQLite KB, and an RDF graph with duplicate entities and undated prices.

## Solution

A public GitHub repository and GitHub Pages site that packages: (1) a corrected, sourced research base; (2) a cost calculator that takes hardware + video parameters and generates a ready-to-use workflow/plugin; (3) ~50 hardware/IDE workflow presets; (4) universal IDE adapter files; (5) verification scripts and a playbook; (6) a structured KB with query CLI.

## User Stories

1. As a video editor, I want to remove a background without uploading footage, so that client material stays private.
2. As a user with a weak laptop GPU, I want to know whether my hardware can run the pipeline, so that I don't waste hours on OOM errors.
3. As a user with a weak GPU, I want a ranked list of cloud options with current prices, so that I can pick the cheapest reliable one.
4. As a user in Russia/CIS, I want to know which providers accept my payment method, so that I can actually pay.
5. As a developer, I want a calculator that estimates cost for my video, so that I can budget before starting.
6. As a developer, I want the calculator to generate a ready workflow file, so that I don't hand-write configuration.
7. As a Claude Code user, I want a CLAUDE.md adapter, so that my agent runs the pipeline with the correct patches.
8. As a Cursor/Windsurf/Copilot/OpenCode/Aider/Continue/Roo/Cline/Gemini CLI/Codex/Antigravity user, I want the equivalent adapter, so that any IDE works.
9. As an owner of a 24 GB GPU, I want a preset with correct `max_size`, precision, and offload strategy, so that it runs without VRAM swap.
10. As an owner of an 80 GB GPU, I want a preset that loads all models, so that IC-Light works.
11. As a batch user, I want a spot/interruptible preset with checkpointing, so that preemption doesn't lose work.
12. As a researcher, I want every claim tagged with source and confidence, so that I can audit it.
13. As a commercial user, I want license info per model, so that I don't violate research-only terms.
14. As a maintainer, I want an FTS-indexed KB with a query CLI, so that I can find providers by VRAM/price/persistence.
15. As a visitor of the site, I want an answer-first page with tables, so that search engines and LLMs cite it.
16. As a site owner, I want JSON-LD, sitemap, robots, llms.txt, so that AI search can ingest the content.
17. As a contributor, I want safety rules in every plugin, so that no agent deletes files or hardcodes secrets.

## Implementation Decisions

- Static site (HTML/CSS/JS only) on GitHub Pages; no build step; the calculator runs client-side and generates files via Blob URLs.
- Python calculator core (`scripts/cost_calculator.py`) shares the same data model as the JS calculator (single JSON source: `calculator/data.json`).
- Knowledge base stays SQLite (`db/knowledge.db`) + JSON export; add FTS5 virtual table and a `query.py` CLI.
- Deduplicate hardware entities by normalizing names; keep `valid_as_of` date on every price triplet.
- Workflow presets are YAML; plugin adapters are plain Markdown/JSON per IDE.
- No network calls from the generated plugin; all secrets via environment/secret manager.
- Native Windows PowerShell wrapper (`studio.ps1`) uses `@args`, never `param(...)` for flags.

## Testing Decisions

- Good test checks external behavior: preflight JSON output, KB query results, calculator output for known inputs, plugin generator producing parseable files.
- Test modules: `tests/test_kb.py`, `tests/test_calculator.py`, `tests/test_plugins.py`.
- Prior art: none (new repo); use Python `unittest` with no external deps.

## Out of Scope

- Actually downloading model weights or executing the video pipeline (no video/GPU in CI).
- Registering accounts on GPU clouds or spending money.
- Legal advice; license info is reported, not a legal opinion.
- Paid SEO services / backlink purchasing.

## Further Notes

Prices are volatile; calculator uses published rates with a "verify before paying" warning. Processing time estimates are explicitly provisional until real benchmarks exist.
