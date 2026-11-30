# AI Video Matte Studio — Claude Code Instructions

## Overview

This repository contains a **100% local/remote video AI pipeline** for background removal/replacement, clean plate VFX, 3D relighting, studio-quality 48kHz audio enhancement, and subtitle generation.

**Pipeline Stages (6):**
1. **matte** — Video matting with MatAnyone 2 + GroundingDINO + SAM 2.1
2. **face** — Eye contact correction + cinema skin (MediaPipe FaceLandmarker)
3. **audio** — 48kHz speech enhancement (ClearVoice MossFormer2) + broadcast chain
4. **captions** — Transcription with faster-whisper large-v3-turbo (word timestamps)
5. **assemble** — FFmpeg composition (h264_nvenc, 16:9/9:16/split-screen)
6. **relight** — 3D relighting (Depth-Anything-V2) or diffusion (IC-Light)

**Models:** MatAnyone2, GroundingDINO, SAM 2.1, faster-whisper, ClearVoice, MediaPipe, Depth-Anything-V2, IC-Light

---

## Quick Start

```bash
# 1. Clone and enter
git clone https://github.com/homgorn/ai-video-matte-studio.git
cd ai-video-matte-studio

# 2. Select your hardware preset (see workflows/presets/)
# Example: RTX 3090 24GB local
cp workflows/presets/local-rtx3090-24gb.yaml config/preset.yaml

# 3. Run setup (applies 6 mandatory Windows patches)
python setup.py --preset config/preset.yaml

# 4. Verify GPU
python -c "import torch; print('CUDA:', torch.cuda.is_available(), torch.cuda.get_device_name(0))"

# 5. Process video
python studio.py --stages matte,face,audio,captions,assemble,relight \
  --input input/video.mp4 --output output/ --preset config/preset.yaml
```

---

## Mandatory Windows Patches (Auto-Applied by setup.py)

These 6 patches from `DEPLOY-LOCAL-AI-STUDIO-WINDOWS.md` are **required** on Windows:

1. **torchvision.read_video → cv2.VideoCapture** in `vendor/MatAnyone2/matanyone2/utils/inference_utils.py`
2. **Environment variables** in launch wrapper:
   ```powershell
   $env:HF_HUB_DISABLE_XET = "1"
   $env:HF_HUB_DISABLE_SYMLINKS_WARNING = "1"
   $env:PYTHONUNBUFFERED = "1"
   ```
3. **cublas64_12.dll PATH fix** for faster-whisper (ctranslate2) — adds torch lib to PATH
4. **PyAV decode_audio fix**: decode via ffmpeg → numpy array → transcribe(array)
5. **Sam2Processor input_boxes**: must be 3-level nested `[[[x1,y1,x2,y2],...]]`
6. **MatAnyone2 max_size**: ALWAYS set (720/800/1080) — NEVER use `max_size=-1` on <48GB VRAM

---

## Hardware Presets

Located in `workflows/presets/`. Each YAML defines:
- `id`, `name`, `hardware` (GPU + VRAM), `target` (local-windows, runpod, vast, modal, etc.)
- `vram_gb`, `precision` (fp16/int8/fp32), `matanyone_max_size`
- `enabled_stages`, `models_to_load`, `env_vars`
- `model_offload_strategy`, `expected_fps`, `cost_estimate_per_hour_usd`
- `notes`, `warnings`

**Select preset matching your GPU:**
- Local RTX 3090/4090 24GB → `local-rtx3090-24gb.yaml` / `local-rtx4090-24gb.yaml`
- Local RTX 3060 12GB → `local-rtx3060-12gb.yaml` (720p, no relight)
- RunPod RTX 3090 → `cloud-runpod-rtx3090-24gb-secure.yaml`
- Vast.ai RTX 3090 interruptible → `cloud-vast-rtx3090-24gb-interruptible.yaml`
- Modal A10G → `cloud-modal-a10g-24gb.yaml`
- See `workflows/README.md` for full index and `workflows/DECISION_TREE.md` for selection guide.

---

## CLI Usage

```bash
# Full pipeline (all 6 stages)
python studio.py --stages matte,face,audio,captions,assemble,relight \
  --input input/video.mp4 --output output/ --preset config/preset.yaml

# Subset of stages
python studio.py --stages matte,face,audio,captions,assemble \
  --input input/video.mp4 --output output/ --preset config/preset.yaml

# With background image/video
python studio.py --stages matte,assemble \
  --input input/video.mp4 --output output/ \
  --bg background.jpg --bg-blur 0.3 --preset config/preset.yaml

# 9:16 vertical crop (auto speaker tracking)
python studio.py --stages matte,face,audio,captions,assemble \
  --input input/video.mp4 --output output/ --crop 9:16 --preset config/preset.yaml

# Resume from checkpoint (spot/interruptible instances)
python studio.py --stages matte,face,audio,captions,assemble,relight \
  --input input/video.mp4 --output output/ --preset config/preset.yaml --resume
```

---

## Environment Variables

Set these **before** running (from preset `env_vars`):

```bash
export HF_HUB_DISABLE_XET=1
export HF_HUB_DISABLE_SYMLINKS_WARNING=1
export PYTHONUNBUFFERED=1
# Cloud-specific:
export HF_TOKEN=your_token_here  # Via secret manager, NEVER hardcoded
```

---

## GPU Verification

Always verify at startup:

```python
import torch
print(f"CUDA Available: {torch.cuda.is_available()}")
if torch.cuda.is_available():
    print(f"GPU: {torch.cuda.get_device_name(0)}")
    print(f"VRAM: {torch.cuda.get_device_properties(0).total_memory / 1e9:.1f} GB")
    print(f"CUDA Version: {torch.version.cuda}")
```

---

## Safety Rules

- **NEVER delete files without double confirmation**
- **HF_TOKEN via secret manager only** — never hardcode in code, config, or logs
- **Checkpoint every 10 minutes** on spot/interruptible instances (Vast.ai, SaladCloud, AWS/GCP/Azure Spot)
- **Monitor VRAM** during first run: `watch -n 5 nvidia-smi`
- **Apply all 6 Windows patches** before first run (setup.py does this)

---

## Model Offload Strategies

| Strategy | Use Case |
|----------|----------|
| `cpu_only_all` | No GPU / unsupported GPU |
| `int8_sequential_offload_iclight_cpu` | 16 GB VRAM — load one model at a time, IC-Light on CPU |
| `int8_resident_selective_offload` | 24 GB VRAM — keep MatAnyone2+SAM+DINO resident, offload IC-Light |
| `fp16_resident_selective` | 40 GB VRAM — most models FP16 resident |
| `fp16_all_resident` | 48+ GB VRAM — all models FP16 resident, no offload |
| `mps_sequential_offload` | Apple Silicon MPS |

---

## Troubleshooting

| Issue | Solution |
|-------|----------|
| `torchvision.io.read_video` missing | Patch 1 applied? Check `vendor/MatAnyone2/matanyone2/utils/inference_utils.py` |
| HF Hub hangs on Windows | `HF_HUB_DISABLE_XET=1` `HF_HUB_DISABLE_SYMLINKS_WARNING=1` set? |
| `cublas64_12.dll` not found | Patch 3: torch lib added to PATH? |
| `faster_whisper` TypeError metadata_errors | Patch 4: using ffmpeg → numpy array path? |
| SAM 2.1 input_boxes error | Patch 5: 3-level nesting `[[[x1,y1,x2,y2]]]`? |
| MatAnyone2 OOM at frame 32 | Patch 6: `max_size=720` (or 800/1080) set? |
| VRAM OOM with all models | Use INT8, reduce `matanyone_max_size`, enable offload strategy |

---

## File Structure

```
ai-video-matte-studio/
├── studio.py              # Main CLI orchestrator
├── setup.py               # Applies patches, installs deps
├── config/
│   └── preset.yaml        # Active hardware preset (copy from workflows/presets/)
├── stages/
│   ├── matte_video.py     # Stage 1: MatAnyone2 + GroundingDINO + SAM 2.1
│   ├── enhance_face.py    # Stage 2: MediaPipe face landmarks
│   ├── enhance_audio.py   # Stage 3: ClearVoice + ffmpeg broadcast chain
│   ├── transcribe_captions.py  # Stage 4: faster-whisper
│   ├── assemble.py        # Stage 5: FFmpeg composition
│   └── relight.py         # Stage 6: Depth-Anything-V2 / IC-Light
├── vendor/
│   └── MatAnyone2/        # Cloned via .pth (not pip)
├── assets/
│   └── face_landmarker.task  # MediaPipe model (~3.7 MB)
├── workflows/
│   ├── presets/           # ~40 hardware preset YAMLs
│   ├── README.md          # Preset index
│   └── DECISION_TREE.md   # Selection flowchart
└── plugins/
    └── ...                # IDE plugins (this file in plugins/claude-code/)
```

---

## ⚠️ License Warning — CRITICAL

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

Previous per-video estimates (e.g., "$5-7 per hour of video") were fabricated from a 5x miscalculation and have been removed.

---

## References

- `DEPLOY-LOCAL-AI-STUDIO-WINDOWS.md` — Original skill doc with 6 mandatory patches
- `GPU_INFERENCE_RESEARCH_REPORT.md` — Cloud GPU pricing & analysis
- `workflows/README.md` — Preset index with tables (~57 presets)
- `workflows/DECISION_TREE.md` — Interactive selection guide
- `research/RESEARCH_EXPANSION.md` — **License compliance audit & permissive alternatives**