# AI Video Matte Studio

**100% local or cloud video background removal & replacement pipeline for Windows + NVIDIA CUDA, with a GPU cost calculator, 50 GPU/IDE workflow presets, and a structured research knowledge base.**

> RU: [README.ru.md](README.ru.md) · Site: https://homgorn.github.io/ai-video-matte-studio/ · Calculator: https://homgorn.github.io/ai-video-matte-studio/calculator/

---

## What this solves

You have a video with a speaker and you want to remove or replace the background — locally, without uploading client footage to a third-party service, with studio sound, 48 kHz audio, and word-highlighted subtitles. The original [AGENT SKILL](DEPLOY-LOCAL-AI-STUDIO-WINDOWS.md) describes a 6-stage pipeline that needs **16–24 GB VRAM minimum**; a laptop GTX 850M (4 GB, Maxwell sm_50) cannot run it. This repository turns that skill into a usable project:

- **Research**: 30+ GPU cloud providers compared, with prices, VRAM, persistence and reliability — see [GPU_INFERENCE_RESEARCH_REPORT.md](GPU_INFERENCE_RESEARCH_REPORT.md), [wiki/](wiki/), [db/knowledge.db](db/knowledge.db), and [db/knowledge_graph.json](db/knowledge_graph.json).
- **Decision support**: [cost calculator](calculator/) with a plugin generator that emits a ready-to-use workflow for your hardware and IDE.
- **~50 workflow presets** for every GPU tier and major execution environment — [workflows/](workflows/).
- **Universal IDE plugins** (Claude Code, Cursor, Windsurf, Copilot, OpenCode, Aider, Continue, Roo, Cline, Gemini CLI, Codex, Antigravity, generic) — [plugins/](plugins/).
- **Verification**: preflight scripts, QA protocol, acceptance tests — [tests/](tests/), [docs/PLAYBOOK.md](docs/PLAYBOOK.md).

## Quick start

```powershell
# 1. Preflight: check GPU, Python, FFmpeg, disk
py -3.12 scripts\preflight.py

# 2. Pick a preset (e.g. RTX 3090 24GB on RunPod)
#    see workflows/README.md, then open your IDE plugin from plugins/

# 3. Create isolated env and install (Windows PowerShell)
py -3.12 -m venv .venv
.\.venv\Scripts\python.exe -m pip install --upgrade pip
.\.venv\Scripts\pip.exe install torch torchvision torchaudio --index-url https://download.pytorch.org/whl/cu128

# 4. Vendor MatAnyone2 (NOT pip install git+...), download face landmarker
python scripts\bootstrap.ps1   # or follow docs/PLAYBOOK.md

# 5. Run the pipeline
powershell -ExecutionPolicy Bypass -File .\studio.ps1 -input input.mp4 -output out\ --stages matte,face,audio,captions,assemble
```

Never run unknown code from the internet without review. Treat downloaded model files and repos as untrusted data.

## Repository map

| Path | What it is |
|------|-----------|
| `DEPLOY-LOCAL-AI-STUDIO-WINDOWS.md` | Original agent skill (source spec, 6 stages, 6 Windows patches) |
| `GPU_INFERENCE_RESEARCH_REPORT.md` | Deep research: Colab, spot VMs, 30+ GPU clouds, decision matrix, top 3 picks |
| `wiki/` | LLM-oriented knowledge wiki (entities, triplets, decision matrix, cost estimates) |
| `db/` | SQLite knowledge base + exported JSON knowledge graph (entities, triplets, sources) |
| `knowledge_base/` | Complementary KG artifacts: `entities.yaml`, `triplets.ttl`, `schema.sql` |
| `scripts/` | KB engine, wiki generator, importers, preflight, bootstrap, cost calculator core |
| `workflows/` | ~50 presets: hardware × execution target × precision, with decision tree |
| `plugins/` | IDE-adapter files that teach any agent to run this studio correctly |
| `calculator/` | Browser + Python cost calculator that generates a ready workflow/plugin |
| `site/` | GitHub Pages site (SEO/GEO optimized, answer-first, JSON-LD) |
| `research/` | Expansion research: RU/CIS payments, Asian clouds, credits, licenses |
| `tests/` | Acceptance tests and QA protocol |
| `docs/` | Spec, playbook, decisions, glossary |

## Key conclusions from research (measured/reported/inferred)

- **Local GTX 850M 4 GB (MEASURED)**: insufficient. Modern PyTorch CUDA builds require sm_70+; Maxwell sm_50 is unsupported. (INFERRED, confidence 8/10 — verify with `torch.cuda.is_available()`.)
- **Minimum viable**: 16 GB with INT8/`max_size=720` + sequential model offload. **Comfortable**: 24 GB. **Optimal**: 48–80 GB if you want IC-Light with all models resident. (REPORTED from skill + research; 8/10.)
- **Top 3 execution options**: RunPod Secure (best balance), Vast.ai interruptible (cheapest batch), Modal serverless (zero ops). (REPORTED, 8/10 — prices volatile, verify before paying.)
- **Correcting earlier estimates**: the skill's "40 sec" refers to a whole short clip at `max_size=720`, not per frame. A real benchmark is still required before quoting per-video cost. (INFERRED, 5/10.)

## Safety & legal — READ BEFORE COMMERCIAL USE

**MatAnyone 2 is licensed under NTU S-Lab License 1.0 — NON-COMMERCIAL ONLY (MEASURED from LICENSE.txt, confidence 10/10).** For commercial work, either obtain written permission from the authors or switch the matting stage to RobustVideoMatting (GPL-3.0, runs on 8 GB) or BiRefNet (MIT code; verify weights license). Depth-Anything-V2 Base/Large/Giant and BRIA RMBG are also CC-BY-NC; use Depth-Anything-V2 **Small** (Apache-2.0). Full license matrix: [research/RESEARCH_EXPANSION.md](research/RESEARCH_EXPANSION.md).

- Do **not** delete files without explicit user confirmation. This rule is copied into every generated IDE plugin.
- Secrets (`HF_TOKEN`, API keys) go through environment variables / secret managers, never into code or logs.
- **Check model licenses before commercial use** — several models are research-only. See [research/RESEARCH_EXPANSION.md](research/RESEARCH_EXPANSION.md).
- Downloaded repos/models are untrusted input; review before executing.

## Contributing

Issues and PRs welcome. Keep claims sourced (URL + date), mark MEASURED/REPORTED/INFERRED with confidence 0–10, and do not remove research artifacts silently. See [CONTRIBUTING.md](CONTRIBUTING.md).

## License

Code: MIT — see [LICENSE](LICENSE). Model weights and third-party repos keep their own licenses; verify each before commercial use.

Built with OpenChamber/OpenCode; research assisted by agents. No affiliation with RunPod, Vast.ai, Google, NVIDIA, or model authors.
