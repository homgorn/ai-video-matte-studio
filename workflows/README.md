# GPU Workflow Presets Index

This directory contains **~57 YAML preset files** for the AI Video Matte Studio pipeline. Each preset defines hardware-specific configuration for running the 6-stage pipeline (matte, face, audio, captions, assemble, relight) on different GPUs and cloud platforms.

## Quick Pick Guide

| Your Hardware / Budget | Use This Preset |
|------------------------|-----------------|
| **Local RTX 3090/4090 24GB** | `local-rtx3090-24gb.yaml` / `local-rtx4090-24gb.yaml` |
| **Local RTX 3060 12GB** | `local-rtx3060-12gb.yaml` (720p only, no relight) |
| **Local GTX 1060 6GB / GTX 850M 4GB** | `local-gtx1060-6gb.yaml` / `local-gtx850m-4gb.yaml` (audio/face only) |
| **Local CPU only / Apple Silicon** | `local-cpu-only.yaml` / `local-apple-m3max.yaml` (limited) |
| **Cheapest cloud batch (fault-tolerant)** | `cloud-vast-rtx3090-24gb-interruptible.yaml` ($0.20/hr) |
| **Best balance cloud (recommended)** | `cloud-runpod-rtx3090-24gb-secure.yaml` ($0.50/hr) |
| **Zero-ops sporadic workloads** | `cloud-modal-a10g-24gb.yaml` ($1.10/hr, per-second) |
| **Low latency API / repeated calls** | `cloud-beam-rtx4090-24gb.yaml` ($0.69/hr, persistent VMs) |
| **Best 48GB value (FP16 all models)** | `cloud-massed-a6000-48gb.yaml` ($0.57/hr) / `cloud-hyperstack-a6000-48gb.yaml` ($0.50/hr) |
| **Best 80GB value** | `cloud-jarvis-a100-80gb-spot.yaml` ($0.89/hr spot) / `cloud-hyperstack-a100-80gb.yaml` ($1.08/hr spot) |
| **AWS / GCP / Azure integration** | `cloud-aws-g5-xlarge-a10g-24gb-spot.yaml` / `cloud-gcp-l4-24gb-spot.yaml` / `cloud-azure-nvads-a10-24gb-spot.yaml` |
| **EU data residency / monthly** | `cloud-hetzner-rtx3090-24gb.yaml` (~$0.28/hr effective) |
| **Ultra-cheap research (high failure)** | `cloud-salad-rtx3090-24gb-lowest.yaml` ($0.10/hr) |
| **Free tier experimentation** | `cloud-colab-free-t4-16gb.yaml` / `cloud-kaggle-t4-16gb.yaml` |

---

## ⚠️ LICENSE WARNING — CRITICAL

**Most presets load NON-COMMERCIAL models.** See `research/RESEARCH_EXPANSION.md` for full audit.

| Model | License | Commercial Use |
|-------|---------|----------------|
| **MatAnyone 2** | NTU S-Lab License 1.0 | ❌ **NON-COMMERCIAL ONLY** |
| **IC-Light V2** | Non-commercial (custom) | ❌ **NON-COMMERCIAL ONLY** |
| **Depth-Anything-V2 Base/Large** | CC-BY-NC-4.0 | ❌ **NON-COMMERCIAL ONLY** |
| **Depth-Anything-V2 Small** | Apache-2.0 | ✅ Commercial OK |
| GroundingDINO, SAM 2.1 | Apache-2.0 | ✅ Commercial OK |
| faster-whisper, ClearVoice, MediaPipe | MIT / Apache-2.0 | ✅ Commercial OK |

**Permissive alternatives for video matting:** RobustVideoMatting (GPL-3.0, 8GB VRAM), BiRefNet (MIT code — verify weights license).

**Every preset YAML includes a `license_warning` field** specifying which non-commercial models are loaded. **These presets are for RESEARCH / PERSONAL / NON-COMMERCIAL use only.**

---

## Presets by Hardware Tier

### Local GPUs (Windows + CUDA)

| Preset | GPU | VRAM | Precision | Max Size | Stages | Est. FPS | Cost/hr |
|--------|-----|------|-----------|----------|--------|----------|---------|
| [local-gtx850m-4gb.yaml](presets/local-gtx850m-4gb.yaml) | GTX 850M | 4 GB | fp32 | — | ❌ none | 0.02 | $0.00 |
| [local-gtx1060-6gb.yaml](presets/local-gtx1060-6gb.yaml) | GTX 1060 | 6 GB | fp32 | — | face, audio, captions | 0.05 | $0.00 |
| [local-rtx3060-12gb.yaml](presets/local-rtx3060-12gb.yaml) | RTX 3060 | 12 GB | int8 | 720p | matte, face, audio, captions | 3.5 | $0.00 |
| [local-rtx3090-24gb.yaml](presets/local-rtx3090-24gb.yaml) | RTX 3090 | 24 GB | int8 | 1080p | **ALL 6** | 12.0 | $0.00 |
| [local-rtx4090-24gb.yaml](presets/local-rtx4090-24gb.yaml) | RTX 4090 | 24 GB | int8 | 1080p | **ALL 6** | 18.0 | $0.00 |
| [local-rtxa6000-48gb.yaml](presets/local-rtxa6000-48gb.yaml) | RTX A6000 | 48 GB | fp16 | 1080p | **ALL 6** | 15.0 | $0.00 |
| [local-rtx6000ada-48gb.yaml](presets/local-rtx6000ada-48gb.yaml) | RTX 6000 Ada | 48 GB | fp16 | 4K | **ALL 6** | 28.0 | $0.00 |
| [local-cpu-only.yaml](presets/local-cpu-only.yaml) | None | 0 GB | fp32 | — | audio, captions | 0.01 | $0.00 |
| [local-apple-m1max.yaml](presets/local-apple-m1max.yaml) | M1 Max | 32 GB* | fp16 | 720p | matte, face, audio, captions | 1.5 | $0.00 |
| [local-apple-m2max.yaml](presets/local-apple-m2max.yaml) | M2 Max | 32 GB* | fp16 | 720p | matte, face, audio, captions | 1.8 | $0.00 |
| [local-apple-m3max.yaml](presets/local-apple-m3max.yaml) | M3 Max | 36 GB* | fp16 | 800p | matte, face, audio, captions | 2.2 | $0.00 |

*Apple Silicon: unified memory; MPS backend has limited operator support. IC-Light relighting NOT SUPPORTED.

---

### Cloud: 16 GB VRAM (T4 / V100) — 720p Only, INT8 Mandatory

| Preset | Provider | GPU | Precision | Max Size | Stages | Est. FPS | Cost/hr |
|--------|----------|-----|-----------|----------|--------|----------|---------|
| [cloud-colab-free-t4-16gb.yaml](presets/cloud-colab-free-t4-16gb.yaml) | Colab Free | T4 | int8 | 720p | matte, face, audio, captions, assemble | 4.0 | $0.00 |
| [cloud-colab-pro-v100-16gb.yaml](presets/cloud-colab-pro-v100-16gb.yaml) | Colab Pro | V100 | int8 | 720p | matte, face, audio, captions, assemble | 5.5 | ~$0.50* |
| [cloud-kaggle-t4-16gb.yaml](presets/cloud-kaggle-t4-16gb.yaml) | Kaggle Free | T4 | int8 | 720p | matte, face, audio, captions, assemble | 4.0 | $0.00 |

*Colab Pro uses compute units (~2-3 units/hr for V100). Ephemeral storage; no background execution.

---

### Cloud: 24 GB VRAM (RTX 3090/4090, L4, A10G, A5000) — Full Pipeline 1080p INT8

| Preset | Provider | GPU | Tier | Precision | Max Size | Est. FPS | Cost/hr |
|--------|----------|-----|------|-----------|----------|----------|---------|
| [cloud-runpod-rtx3090-24gb-secure.yaml](presets/cloud-runpod-rtx3090-24gb-secure.yaml) | RunPod | RTX 3090 | Secure | int8 | 1080p | 12.0 | **$0.50** |
| [cloud-runpod-rtx4090-24gb-secure.yaml](presets/cloud-runpod-rtx4090-24gb-secure.yaml) | RunPod | RTX 4090 | Secure | int8 | 1080p | 18.0 | $0.89 |
| [cloud-runpod-rtxa5000-24gb-secure.yaml](presets/cloud-runpod-rtxa5000-24gb-secure.yaml) | RunPod | RTX A5000 | Secure | int8 | 1080p | 11.0 | **$0.27** |
| [cloud-runpod-l4-24gb-secure.yaml](presets/cloud-runpod-l4-24gb-secure.yaml) | RunPod | L4 | Secure | int8 | 1080p | 10.0 | $0.69 |
| [cloud-vast-rtx3090-24gb-interruptible.yaml](presets/cloud-vast-rtx3090-24gb-interruptible.yaml) | Vast.ai | RTX 3090 | Interruptible | int8 | 1080p | 12.0 | **$0.20** |
| [cloud-vast-rtx4090-24gb-interruptible.yaml](presets/cloud-vast-rtx4090-24gb-interruptible.yaml) | Vast.ai | RTX 4090 | Interruptible | int8 | 1080p | 18.0 | $0.40 |
| [cloud-lambda-a10g-24gb.yaml](presets/cloud-lambda-a10g-24gb.yaml) | Lambda | A10G | On-Demand | int8 | 1080p | 10.0 | $0.75 |
| [cloud-modal-a10g-24gb.yaml](presets/cloud-modal-a10g-24gb.yaml) | Modal | A10G | Serverless | int8 | 1080p | 10.0 | $1.10 |
| [cloud-modal-l4-24gb.yaml](presets/cloud-modal-l4-24gb.yaml) | Modal | L4 | Serverless | int8 | 1080p | 10.0 | $0.80 |
| [cloud-beam-rtx4090-24gb.yaml](presets/cloud-beam-rtx4090-24gb.yaml) | Beam | RTX 4090 | Serverless | int8 | 1080p | 18.0 | $0.69 |
| [cloud-jarvis-rtx3090-24gb-spot.yaml](presets/cloud-jarvis-rtx3090-24gb-spot.yaml) | Jarvis | RTX 3090 | Spot | int8 | 1080p | 12.0 | **$0.29** |
| [cloud-fluidstack-rtx3090-24gb.yaml](presets/cloud-fluidstack-rtx3090-24gb.yaml) | FluidStack | RTX 3090 | Consumer | int8 | 1080p | 12.0 | ~$0.40 |
| [cloud-salad-rtx3090-24gb-lowest.yaml](presets/cloud-salad-rtx3090-24gb-lowest.yaml) | SaladCloud | RTX 3090 | Lowest | int8 | 1080p | 12.0 | **$0.10** |
| [cloud-digitalocean-rtx4000ada-20gb.yaml](presets/cloud-digitalocean-rtx4000ada-20gb.yaml) | DigitalOcean | RTX 4000 Ada | On-Demand | int8 | 1080p | 9.0 | $0.76 |
| [cloud-aws-g5-xlarge-a10g-24gb-spot.yaml](presets/cloud-aws-g5-xlarge-a10g-24gb-spot.yaml) | AWS Spot | A10G | Spot | int8 | 1080p | 10.0 | $0.40 |
| [cloud-gcp-l4-24gb-spot.yaml](presets/cloud-gcp-l4-24gb-spot.yaml) | GCP Spot | L4 | Spot | int8 | 1080p | 10.0 | $0.40 |
| [cloud-azure-nvads-a10-24gb-spot.yaml](presets/cloud-azure-nvads-a10-24gb-spot.yaml) | Azure Spot | A10G | Spot | int8 | 1080p | 10.0 | $0.45 |
| [cloud-hetzner-rtx3090-24gb.yaml](presets/cloud-hetzner-rtx3090-24gb.yaml) | Hetzner | RTX 3090 | Monthly | int8 | 1080p | 12.0 | ~$0.28* |

*Hetzner: monthly billing only (~€150-200/mo effective hourly).

---

### Cloud: 40-48 GB VRAM (A100 40GB, A6000, RTX 6000 Ada, L40S) — FP16 All Models

| Preset | Provider | GPU | VRAM | Precision | Max Size | Est. FPS | Cost/hr |
|--------|----------|-----|------|-----------|----------|----------|---------|
| [cloud-runpod-rtxa6000-48gb-secure.yaml](presets/cloud-runpod-rtxa6000-48gb-secure.yaml) | RunPod | RTX A6000 | 48 GB | fp16 | 1080p | 15.0 | $0.69 |
| [cloud-massed-a6000-48gb.yaml](presets/cloud-massed-a6000-48gb.yaml) | Massed | RTX A6000 | 48 GB | fp16 | 1080p | 15.0 | **$0.57** |
| [cloud-massed-rtx6000ada-48gb.yaml](presets/cloud-massed-rtx6000ada-48gb.yaml) | Massed | RTX 6000 Ada | 48 GB | fp16 | 4K | 28.0 | $0.79 |
| [cloud-hyperstack-a6000-48gb.yaml](presets/cloud-hyperstack-a6000-48gb.yaml) | Hyperstack | RTX A6000 | 48 GB | fp16 | 1080p | 15.0 | **$0.50** |
| [cloud-digitalocean-rtx6000ada-48gb.yaml](presets/cloud-digitalocean-rtx6000ada-48gb.yaml) | DigitalOcean | RTX 6000 Ada | 48 GB | fp16 | 4K | 28.0 | $1.57 |
| [cloud-colab-pro-a100-40gb.yaml](presets/cloud-colab-pro-a100-40gb.yaml) | Colab Pro | A100 | 40 GB | fp16 | 1080p | 14.0 | ~$1.50* |
| [cloud-lambda-a100-40gb.yaml](presets/cloud-lambda-a100-40gb.yaml) | Lambda | A100 | 40 GB | fp16 | 1080p | 14.0 | $1.50 |
| [cloud-modal-a100-40gb.yaml](presets/cloud-modal-a100-40gb.yaml) | Modal | A100 | 40 GB | fp16 | 1080p | 14.0 | $2.10 |
| [cloud-vast-a100-40gb-interruptible.yaml](presets/cloud-vast-a100-40gb-interruptible.yaml) | Vast.ai | A100 | 40 GB | fp16 | 1080p | 14.0 | $1.20 |

---

### Cloud: 80 GB VRAM (A100 80GB, H100 80GB) — FP16 All Models + 4K + Parallel

| Preset | Provider | GPU | Precision | Max Size | Est. FPS | Cost/hr |
|--------|----------|-----|-----------|----------|----------|---------|
| [cloud-runpod-a100-80gb-secure.yaml](presets/cloud-runpod-a100-80gb-secure.yaml) | RunPod | A100 80GB | fp16 | 4K | 18.0 | $2.09 |
| [cloud-lambda-a100-80gb.yaml](presets/cloud-lambda-a100-80gb.yaml) | Lambda | A100 80GB | fp16 | 4K | 18.0 | $2.50 |
| [cloud-lambda-h100-80gb.yaml](presets/cloud-lambda-h100-80gb.yaml) | Lambda | H100 80GB | fp16 | 4K | 25.0 | $3.50 |
| [cloud-modal-a100-80gb.yaml](presets/cloud-modal-a100-80gb.yaml) | Modal | A100 80GB | fp16 | 4K | 18.0 | $2.50 |
| [cloud-beam-a100-80gb.yaml](presets/cloud-beam-a100-80gb.yaml) | Beam | A100 80GB | fp16 | 4K | 18.0 | $1.54 |
| [cloud-jarvis-a100-80gb-spot.yaml](presets/cloud-jarvis-a100-80gb-spot.yaml) | Jarvis | A100 80GB | fp16 | 4K | 18.0 | **$0.89** |
| [cloud-massed-a100-80gb.yaml](presets/cloud-massed-a100-80gb.yaml) | Massed | A100 80GB | fp16 | 4K | 18.0 | $1.39 |
| [cloud-massed-h100-80gb.yaml](presets/cloud-massed-h100-80gb.yaml) | Massed | H100 80GB | fp16 | 4K | 25.0 | $3.10 |
| [cloud-hyperstack-a100-80gb.yaml](presets/cloud-hyperstack-a100-80gb.yaml) | Hyperstack | A100 80GB | fp16 | 4K | 18.0 | $1.60 ($1.08 spot) |
| [cloud-hyperstack-h100-80gb.yaml](presets/cloud-hyperstack-h100-80gb.yaml) | Hyperstack | H100 80GB | fp16 | 4K | 25.0 | $3.20 |

---

### Cloud: Colab Enterprise / Paperspace (Persistent, Managed)

| Preset | Provider | GPU | VRAM | Precision | Max Size | Cost/hr |
|--------|----------|-----|------|-----------|----------|---------|
| [cloud-colab-enterprise-a100-80gb.yaml](presets/cloud-colab-enterprise-a100-80gb.yaml) | Colab Enterprise | A100 80GB | 80 GB | fp16 | 4K | ~$2.50 |
| [cloud-paperspace-p6000-24gb.yaml](presets/cloud-paperspace-p6000-24gb.yaml) | Paperspace | RTX 6000 Pascal | 24 GB | fp32 | 1080p | $1.10 |
| [cloud-paperspace-a5000-24gb.yaml](presets/cloud-paperspace-a5000-24gb.yaml) | Paperspace | RTX A5000 | 24 GB | int8 | 1080p | $1.38 |
| [cloud-paperspace-a6000-48gb.yaml](presets/cloud-paperspace-a6000-48gb.yaml) | Paperspace | RTX A6000 | 48 GB | fp16 | 1080p | $1.89 |

---

## How to Use a Preset

1. **Select preset** matching your hardware/target from the tables above
2. **Load in your IDE** via the plugin (see `../plugins/README.md`)
3. **Set environment variables** from `env_vars` section
4. **Configure model offload strategy** per `model_offload_strategy`
5. **Run pipeline** with `studio.py --stages matte,face,audio,captions,assemble,relight --preset <preset_id>`

### Key Preset Fields

| Field | Description |
|-------|-------------|
| `id` | Unique identifier; use with `--preset` flag |
| `target` | Deployment target: `local-windows`, `local-macos`, `runpod`, `vast`, `modal`, `beam`, `lambda`, `jarvis`, `fluidstack`, `massed`, `hyperstack`, `salad`, `digitalocean`, `aws`, `gcp`, `azure`, `hetzner`, `colab`, `kaggle`, `paperspace` |
| `vram_gb` | GPU VRAM in GB |
| `precision` | `fp32`, `fp16`, `int8` — quantization level |
| `matanyone_max_size` | Max input resolution for MatAnyone2 (0 = disabled, 720/800/1080/2160) |
| `enabled_stages` | List of active pipeline stages |
| `models_to_load` | Models to download/cache |
| `env_vars` | Required environment variables |
| `model_offload_strategy` | How to manage VRAM: `cpu_only_all`, `int8_sequential_offload_iclight_cpu`, `int8_resident_selective_offload`, `fp16_resident_selective`, `fp16_all_resident`, `mps_sequential_offload` |
| `expected_fps` | Estimated processing FPS (1080p30 source) |
| `cost_estimate_per_hour_usd` | Published GPU hourly rate (sourced from provider pricing pages) |
| `license_warning` | **NON-COMMERCIAL model alerts** — see research/RESEARCH_EXPANSION.md |
| `warnings` | Critical limitations and gotchas |

---

## VRAM Requirements Summary

| Pipeline Configuration | Min VRAM (INT8) | Min VRAM (FP16) | Recommended |
|------------------------|-----------------|-----------------|-------------|
| Audio + Captions only | 4 GB | 6 GB | 8 GB |
| + Face Landmarks | 6 GB | 8 GB | 10 GB |
| + Matte (720p) | 10 GB | 16 GB | 12 GB |
| + Matte (1080p) | 16 GB | 24 GB | 24 GB |
| + Relight (IC-Light) | +8 GB | +12 GB | +24 GB |
| **Full Pipeline 1080p** | **16 GB (tight)** | **30 GB** | **24 GB INT8 / 48 GB FP16** |
| **Full Pipeline 4K** | — | 48 GB+ | 48 GB FP16 / 80 GB FP16 |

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

## Safety Rules (All Presets)

- **NEVER delete files without double confirmation**
- **HF_TOKEN via secret manager only** — never hardcode in presets or code
- **Verify GPU** at startup: `torch.cuda.is_available()` and `torch.cuda.get_device_name(0)`
- **Checkpoint every 10 min** on spot/interruptible instances
- **Monitor VRAM** with `nvidia-smi` during first run

---

## Cost Estimates — PROVISIONAL

**Published $/hr rates are sourced from provider pricing pages (see GPU_INFERENCE_RESEARCH_REPORT.md).**

**Cost per video is PROVISIONAL — run a benchmark and fill tests/BENCHMARKS.md. Published $/hr shown only.**

Previous per-video estimates (e.g., "$5-7 per hour of video") were fabricated from a 5x miscalculation and have been removed.

---

## Related Files

- [DECISION_TREE.md](DECISION_TREE.md) — Interactive flowchart for preset selection
- [../plugins/README.md](../plugins/README.md) — IDE plugin installation guide
- [../../DEPLOY-LOCAL-AI-STUDIO-WINDOWS.md](../../DEPLOY-LOCAL-AI-STUDIO-WINDOWS.md) — Original skill doc with Windows patches
- [../../GPU_INFERENCE_RESEARCH_REPORT.md](../../GPU_INFERENCE_RESEARCH_REPORT.md) — Full cloud GPU research
- [../../research/RESEARCH_EXPANSION.md](../../research/RESEARCH_EXPANSION.md) — **License compliance audit & permissive alternatives**