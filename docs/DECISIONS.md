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

## ADR-005 — Knowledge base is SQLite + JSON graph, not a hosted DB

- **Status**: Accepted
- **Context**: Offline-first, LLM-readable, no credentials.
- **Decision**: `db/knowledge.db` with FTS5 + `db/knowledge_graph.json`, generated wiki markdown.
- **Consequences**: Works in CI and on a laptop; no server to maintain.
