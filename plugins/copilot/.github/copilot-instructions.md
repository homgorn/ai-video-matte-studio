# AI Video Matte Studio — GitHub Copilot Instructions

## Project Overview

100% local/remote video AI pipeline: MatAnyone2 video matting, GroundingDINO, SAM 2.1, faster-whisper large-v3-turbo, ClearVoice 48kHz, MediaPipe FaceLandmarker, Depth-Anything-V2, IC-Light, ffmpeg h264_nvenc.

**6 Stages:** matte → face → audio → captions → assemble → relight

**CLI:** `python studio.py --stages matte,face,audio,captions,assemble,relight --input video.mp4 --output out/ --preset config/preset.yaml`

---

## Mandatory Windows Patches (Always Apply)

1. **torchvision.read_video → cv2.VideoCapture** in `vendor/MatAnyone2/matanyone2/utils/inference_utils.py`
2. **Launch env vars:** `HF_HUB_DISABLE_XET=1`, `HF_HUB_DISABLE_SYMLINKS_WARNING=1`, `PYTHONUNBUFFERED=1`
3. **cublas64_12.dll PATH fix** for faster-whisper (add torch lib to PATH)
4. **PyAV decode_audio fix:** ffmpeg → numpy array → transcribe(array)
5. **Sam2Processor input_boxes:** 3-level nesting `[[[x1,y1,x2,y2],...]]`
6. **MatAnyone2 max_size:** ALWAYS set (720/800/1080) — NEVER `max_size=-1` on <48GB VRAM

---

## Hardware Presets

Presets in `workflows/presets/` (YAML). Key fields:
- `target`: local-windows, runpod, vast, modal, beam, lambda, jarvis, fluidstack, massed, hyperstack, salad, digitalocean, aws, gcp, azure, hetzner, colab, kaggle, paperspace
- `vram_gb`, `precision` (fp16/int8/fp32), `matanyone_max_size`
- `enabled_stages`, `models_to_load`, `env_vars`
- `model_offload_strategy`, `expected_fps`, `cost_estimate_per_hour_usd`

**Quick pick:**
- Local RTX 3090/4090 24GB → `local-rtx3090-24gb.yaml` / `local-rtx4090-24gb.yaml`
- Local RTX 3060 12GB → `local-rtx3060-12gb.yaml` (720p, no relight)
- RunPod Secure RTX 3090 → `cloud-runpod-rtx3090-24gb-secure.yaml` ($0.50/hr)
- Vast.ai Interruptible RTX 3090 → `cloud-vast-rtx3090-24gb-interruptible.yaml` ($0.20/hr)
- Modal Serverless A10G → `cloud-modal-a10g-24gb.yaml` ($1.10/hr)
- See `workflows/README.md` for full index, `workflows/DECISION_TREE.md` for flowchart.

---

## Code Standards

- **Python 3.12** only (3.13/3.14 break mediapipe, ctranslate2, numba)
- **Type hints** on all public functions
- **No hardcoded paths** — use config/preset.yaml
- **HF_TOKEN via secret manager** — never in code/config
- **Checkpoint every 10 min** on spot instances
- **Verify GPU** at startup: `torch.cuda.is_available()`

---

## Stage Implementation Rules

### Stage 1: matte_video.py
- GroundingDINO: `box_threshold=0.28` (include), `0.42` (exclude)
- SAM 2.1: `facebook/sam2.1-hiera-small` (12-24GB) or `large` (24GB+)
- MatAnyone2: `processor.process_video(max_size=720/800/1080, n_warmup=10)`
- Composite: 5-frame anti-flicker + cine grain sigma=1.0

### Stage 2: enhance_face.py
- MediaPipe FaceLandmarker VIDEO mode, 478 points + irises (468-477)
- Optical iris centering + frequency separation skin polish
- Return `median_x` of nose tip (landmark[1]) for 9:16 auto-crop

### Stage 3: enhance_audio.py
- Extract mono 48kHz WAV via ffmpeg
- ClearVoice: `MossFormer2_SE_48K`
- Broadcast chain: `highpass=f=75,equalizer=f=240:t=q:w=1.2:g=-1.5,equalizer=f=3200:t=q:w=1.0:g=1.8,acompressor=threshold=-20dB:ratio=2.5:attack=10:release=120:makeup=2,loudnorm=I=-14.0:TP=-1.5:LRA=11`

### Stage 4: transcribe_captions.py
- faster-whisper: `large-v3-turbo`, `cuda`, `float16`, `word_timestamps=True`, `vad_filter=True`
- Output: `words.json`, `.srt`, `.ass` (active word highlight)

### Stage 5: assemble.py
- FFmpeg: `-c:v h264_nvenc -preset p5 -cq 18 -pix_fmt yuv420p -colorspace bt709 -color_primaries bt709 -color_trc bt709 -movflags +faststart`
- Fallback: `libx264`
- Outputs: 16:9, 9:16 (speaker_x crop), split-screen, 2x2 grid

### Stage 6: relight.py
- Fast: Depth-Anything-V2-Small → LAB alignment + 3D normals → Half-Lambertian
- Full: IC-Light + RealisticVision (12-ch UNet) + frequency separation

---

## Safety Rules

- **NEVER delete files without double confirmation**
- **HF_TOKEN via secret manager only**
- **No hardcoded secrets, paths, or credentials**
- **Validate preset VRAM vs actual GPU** before running

---

## ⚠️ License Warning — CRITICAL

**Most presets load NON-COMMERCIAL models.** See `../../../research/RESEARCH_EXPANSION.md` for full audit.

| Model | License | Commercial Use |
|-------|---------|----------------|
| **MatAnyone 2** | NTU S-Lab License 1.0 | ❌ **NON-COMMERCIAL ONLY** |
| **IC-Light V2** | Non-commercial (custom) | ❌ **NON-COMMERCIAL ONLY** |
| **Depth-Anything-V2 Base/Large** | CC-BY-NC-4.0 | ❌ **NON-COMMERCIAL ONLY** |

**Permissive alternatives for video matting:** RobustVideoMatting (GPL-3.0, 8GB VRAM), BiRefNet (MIT code — verify weights license).

**Every preset YAML includes a `license_warning` field.** **These presets are for RESEARCH / PERSONAL / NON-COMMERCIAL use only.**

---

## Cost Estimates — PROVISIONAL

**Published $/hr rates are sourced from provider pricing pages.**

**Cost per video is PROVISIONAL — run a benchmark and fill tests/BENCHMARKS.md. Published $/hr shown only.**

Previous per-video estimates (e.g., "$5-7 per hour of video") were fabricated from a 5x miscalculation and have been removed.

---

## File Structure

```
studio.py              # CLI entry
setup.py               # Patch + install
config/preset.yaml     # Active preset (copy from workflows/presets/)
stages/                # 6 stage modules
vendor/MatAnyone2/     # Cloned via .pth
assets/face_landmarker.task
workflows/presets/     # ~57 YAML presets
workflows/README.md    # Index
workflows/DECISION_TREE.md
../../../research/RESEARCH_EXPANSION.md  # License audit
plugins/copilot/.github/copilot-instructions.md  # This file
```