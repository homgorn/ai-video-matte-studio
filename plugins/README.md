# IDE Plugin Installation Guide

This directory contains adapter files for **13 IDEs/coding agents** so any of them can run the AI Video Matte Studio pipeline.

## Quick Install

1. **Find your IDE** in the table below
2. **Copy the file** to your project root (or the specified location)
3. **Restart your IDE** to load the rules

---

## Plugin Mapping Table

| # | IDE / Agent | Plugin File | Install Location | Notes |
|---|-------------|-------------|------------------|-------|
| 1 | **Claude Code** | `claude-code/CLAUDE.md` | Project root as `CLAUDE.md` | Auto-loaded by Claude Code |
| 2 | **Cursor** | `cursor/.cursorrules` | Project root as `.cursorrules` | Legacy; Cursor 0.44+ uses `.cursor/rules/` |
| 3 | **Windsurf** | `windsurf/.windsurfrules` | Project root as `.windsurfrules` | |
| 4 | **GitHub Copilot** | `copilot/.github/copilot-instructions.md` | `.github/copilot-instructions.md` | Requires Copilot Chat in VS Code |
| 5 | **OpenCode / OpenChamber** | `opencode/AGENTS.md` | Project root as `AGENTS.md` | |
| 6 | **Aider** | `aider/.aider.conf.yml` | Project root as `.aider.conf.yml` | Or use `--config` flag |
| 7 | **Continue** | `continue/continue.json` | `~/.continue/config.json` or project `.continue/` | Merge with existing config |
| 8 | **Roo Code** | `roo/.roorules` | Project root as `.roorules` | |
| 9 | **Cline** | `cline/.clinerules` | Project root as `.clinerules` | |
| 10 | **Gemini CLI** | `gemini-cli/GEMINI.md` | Project root as `GEMINI.md` | |
| 11 | **Codex CLI** | `codex/AGENTS.md` | Project root as `AGENTS.md` | |
| 12 | **Antigravity** | `antigravity/AGENT.md` | Project root as `AGENT.md` | |
| 13 | **Generic / Other** | `generic/AGENTS.md` | Project root as `AGENTS.md` | Fallback for any agent |

---

## What Each Plugin Contains

Every plugin file includes:

1. **Project overview** — 6-stage pipeline description
2. **CLI usage** — `studio.py --stages matte,face,audio,captions,assemble,relight ...`
3. **6 Mandatory Windows patches** (from DEPLOY-LOCAL-AI-STUDIO-WINDOWS.md)
4. **Hardware preset selection** — links to `workflows/presets/`
5. **License warning** — **CRITICAL: Non-commercial models loaded**
6. **Code standards** — Python 3.12, type hints, secret management
7. **Cost estimate disclaimer** — Provisional, run benchmarks
8. **Safety rules** — No deletion without confirmation, HF_TOKEN via secrets
9. **File structure** — Project layout reference

---

## Hardware Presets

Located in `../workflows/presets/` — **57 YAML files** covering:

| Tier | Examples |
|------|----------|
| **Local GPUs** | GTX 850M 4GB → RTX 6000 Ada 48GB |
| **Cloud 16GB** | Colab Free T4, Colab Pro V100, Kaggle T4 |
| **Cloud 24GB** | RunPod RTX 3090/4090, Vast.ai interruptible, Modal A10G/L4, Beam RTX 4090, Lambda A10G, Jarvis Spot, AWS/GCP/Azure Spot, Hetzner, DigitalOcean, SaladCloud |
| **Cloud 40-48GB** | RunPod A6000, Massed A6000/6000Ada, Hyperstack A6000, Lambda A100 40GB, Modal A100 40GB, Vast A100 40GB |
| **Cloud 80GB** | RunPod A100 80GB, Lambda A100/H100 80GB, Modal A100 80GB, Beam A100 80GB, Jarvis A100 80GB Spot, Massed A100/H100 80GB, Hyperstack A100/H100 80GB |
| **Managed** | Colab Enterprise A100 80GB, Paperspace A5000/A6000 |

**Select preset matching your GPU/target** — copy to `config/preset.yaml`.

---

## ⚠️ License Warning (In Every Plugin)

**Most presets load NON-COMMERCIAL models.** See `../research/RESEARCH_EXPANSION.md` for full audit.

| Model | License | Commercial Use |
|-------|---------|----------------|
| **MatAnyone 2** | NTU S-Lab License 1.0 | ❌ **NON-COMMERCIAL ONLY** |
| **IC-Light V2** | Non-commercial (custom) | ❌ **NON-COMMERCIAL ONLY** |
| **Depth-Anything-V2 Base/Large** | CC-BY-NC-4.0 | ❌ **NON-COMMERCIAL ONLY** |
| Depth-Anything-V2 Small | Apache-2.0 | ✅ Commercial OK |
| GroundingDINO, SAM 2.1 | Apache-2.0 | ✅ Commercial OK |
| faster-whisper, ClearVoice, MediaPipe | MIT / Apache-2.0 | ✅ Commercial OK |

**Permissive alternatives for video matting:** RobustVideoMatting (GPL-3.0, 8GB VRAM), BiRefNet (MIT code — verify weights license).

**Every preset YAML includes a `license_warning` field.** **These presets are for RESEARCH / PERSONAL / NON-COMMERCIAL use only.**

---

## Cost Estimates — PROVISIONAL

**Published $/hr rates are sourced from provider pricing pages (see GPU_INFERENCE_RESEARCH_REPORT.md).**

**Cost per video is PROVISIONAL — run a benchmark and fill tests/BENCHMARKS.md. Published $/hr shown only.**

Previous per-video estimates (e.g., "$5-7 per hour of video") were fabricated from a 5x miscalculation and have been removed from all presets and docs.

---

## Mandatory Windows Patches (All Presets)

These 6 patches from `DEPLOY-LOCAL-AI-STUDIO-WINDOWS.md` MUST be applied regardless of preset:

1. **torchvision.read_video → cv2.VideoCapture** in `vendor/MatAnyone2/matanyone2/utils/inference_utils.py`
2. **HF_HUB_DISABLE_XET=1** + **HF_HUB_DISABLE_SYMLINKS_WARNING=1** in launch wrapper
3. **cublas64_12.dll PATH fix** for faster-whisper (ctranslate2)
4. **PyAV decode_audio fix**: ffmpeg → numpy array → transcribe(array)
5. **Sam2Processor input_boxes**: must be 3-level nested `[[[x1,y1,x2,y2],...]]`
6. **MatAnyone2 max_size=720/800/1080** — NEVER use `max_size=-1` on 16-24 GB VRAM

---

## Safety Rules (All Plugins)

- **NEVER delete files without double confirmation**
- **HF_TOKEN via secret manager only** — never hardcode in presets or code
- **Verify GPU** at startup: `torch.cuda.is_available()` and `torch.cuda.get_device_name(0)`
- **Checkpoint every 10 min** on spot/interruptible instances
- **Monitor VRAM** with `nvidia-smi` during first run

---

## Related Files

- `../workflows/presets/` — 57 hardware preset YAMLs
- `../workflows/README.md` — Preset index with tables
- `../workflows/DECISION_TREE.md` — Interactive selection flowchart
- `../DEPLOY-LOCAL-AI-STUDIO-WINDOWS.md` — Original skill doc with Windows patches
- `../GPU_INFERENCE_RESEARCH_REPORT.md` — Cloud GPU pricing research
- `../research/RESEARCH_EXPANSION.md` — **License compliance audit & permissive alternatives**