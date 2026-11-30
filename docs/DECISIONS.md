# Architecture Decision Records (ADR)

## ADR-001 — Maxwell sm_50 cannot run the pipeline locally

- **Status**: Accepted
- **Context**: Measured GPU is GTX 850M 4 GB, driver 582.78 (CUDA 13.0), sm_50. Modern PyTorch CUDA 12.x wheels target sm_70+.
- **Decision**: Treat local machine as unsupported; route all real work to cloud or CPU-only dev. Presets include a `gtx850m-cpu-fallback` entry.
- **Consequences**: Honest messaging in README/site; no false promise of local execution.
- **Confidence**: 8/10 INFERRED (verify with `torch.cuda.is_available()` after install).

## ADR-002 — Do not `pip install git+...MatAnyone2`

- **Status**: Accepted (from source skill)
- **Context**: Fresh hatchling fails with duplicate wheel file `matanyone2/config/__init__.py`.
- **Decision**: Clone into `vendor/`, expose via `.pth`.
- **Consequences**: Reproducible; patching is possible.

## ADR-003 — `studio.ps1` uses `@args`, not `param(...)`

- **Status**: Accepted
- **Context**: PowerShell 5.1 interprets `-o` as `-OutVariable` / `-OutBuffer` when `param()` is declared.
- **Decision**: `@args` forwarding + explicit env vars before Python.
- **Consequences**: Flags pass through untouched.

## ADR-004 — Cost estimates are provisional

- **Status**: Accepted
- **Context**: The skill's "40 sec" was misread by an earlier research agent as per-frame, inflating estimates ~5x. No real benchmark exists.
- **Decision**: Calculator displays ranges and a "verify before paying" warning; `tests/BENCHMARKS.md` is the only place for MEASURED numbers.
- **Consequences**: No fabricated precision; user runs one clip to calibrate.

## ADR-006 — MatAnyone2 is non-commercial; commercial path requires model swap

- **Status**: Accepted
- **Context**: `pq-yang/MatAnyone2/LICENSE.txt` states "Redistribution and use for non-commercial purpose ... are permitted" and requires contacting authors for commercial use (MEASURED 10/10, retrieved 2026-11-30). Depth-Anything-V2 Base/Large/Giant and BRIA RMBG are CC-BY-NC. IC-Light V2 non-commercial.
- **Decision**: Keep MatAnyone2 as the research/quality path; for commercial use, swap matting to RobustVideoMatting (GPL-3.0, 14.5 MB, measured 172 FPS HD on RTX 3090 FP16) or BiRefNet (owner confirmed MIT code+weights in issue #316, 2026-07-29; DIS5K dataset-lineage risk noted for v2). Depth stage → Depth-Anything-V2 Small (Apache-2.0).
- **Consequences**: License warnings in every preset that loads non-commercial models; calculator has research/commercial mode; site FAQ and README warn. No legal advice is offered — users must verify.
- **Confidence**: 10/10 for MatAnyone2 license, 9/10 for BiRefNet owner statement.

## ADR-005 — Knowledge base is SQLite + JSON graph, not a hosted DB

- **Status**: Accepted
- **Context**: Offline-first, LLM-readable, no credentials.
- **Decision**: `db/knowledge.db` with FTS5 + `db/knowledge_graph.json`, generated wiki markdown.
- **Consequences**: Works in CI and on a laptop; no server to maintain.
