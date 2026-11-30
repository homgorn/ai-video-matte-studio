# Preset Decision Tree

Follow this flowchart to select the right workflow preset and IDE plugin for your setup.

---

## Step 1: Where Will You Run?

```
START
  │
  ├─► LOCAL MACHINE (your PC/laptop) ──► Go to Step 2A
  │
  ├─► CLOUD GPU (rent by minute/hour) ──► Go to Step 2B
  │
  └─► FREE TIER (Colab/Kaggle) ──► Go to Step 2C
```

---

## Step 2A: Local Machine — What GPU?

```
LOCAL MACHINE
  │
  ├─► NVIDIA GPU? ──NO──► CPU only / Apple Silicon ──► Go to 2A-CPU
  │
  ├─► GTX 850M (4GB, Maxwell) ──► PRESET: local-gtx850m-4gb.yaml
  │   └─⚠️ CUDA 12.x UNSUPPORTED — CPU fallback only
  │
  ├─► GTX 1060 6GB (Pascal) ──► PRESET: local-gtx1060-6gb.yaml
  │   └─⚠️ No Tensor Cores — audio/face/captions only
  │
  ├─► RTX 3060 12GB (Ampere) ──► PRESET: local-rtx3060-12gb.yaml
  │   └─⚠️ 720p matte only, no relight
  │
  ├─► RTX 3090 24GB (Ampere) ──► PRESET: local-rtx3090-24gb.yaml
  │   └─✅ Full pipeline 1080p INT8
  │
  ├─► RTX 4090 24GB (Ada) ──► PRESET: local-rtx4090-24gb.yaml
  │   └─✅ Full pipeline 1080p INT8, 40% faster
  │
  ├─► RTX A6000 48GB (Ampere Pro) ──► PRESET: local-rtxa6000-48gb.yaml
  │   └─✅ FP16 all models resident
  │
  ├─► RTX 6000 Ada 48GB (Ada Pro) ──► PRESET: local-rtx6000ada-48gb.yaml
  │   └─✅ FP16 all models + 4K support
  │
  └─► Other NVIDIA (8-16GB) ──► Check VRAM:
      │
      ├─► 8-10 GB ──► Like RTX 3060: local-rtx3060-12gb.yaml (reduce max_size)
      │
      └─► 16 GB (T4, V100, A4000) ──► Like Colab T4: use cloud-colab-free-t4-16gb.yaml locally
```

### 2A-CPU: No NVIDIA GPU / Apple Silicon

```
NO NVIDIA GPU
  │
  ├─► Apple M1/M2/M3 Max ──► PRESET: local-apple-m3max.yaml (or m1max/m2max)
  │   └─⚠️ MPS limited: no IC-Light, partial CPU fallback, ~15% of RTX 4090
  │
  └─► CPU Only (x86_64) ──► PRESET: local-cpu-only.yaml
      └─⚠️ Audio/captions only, 50-200x slower
```

---

## Step 2B: Cloud GPU — What's Your Priority?

```
CLOUD GPU
  │
  ├─► BEST BALANCE (price/reliability/persistence) ──► RunPod Secure
  │   │
  │   ├─► 24 GB: cloud-runpod-rtx3090-24gb-secure.yaml ($0.50/hr) ⭐ RECOMMENDED
  │   ├─► 24 GB Pro (ECC): cloud-runpod-rtxa5000-24gb-secure.yaml ($0.27/hr) BEST VALUE
  │   ├─► 48 GB FP16: cloud-runpod-rtxa6000-48gb-secure.yaml ($0.69/hr)
  │   └─► 80 GB: cloud-runpod-a100-80gb-secure.yaml ($2.09/hr)
  │
  ├─► CHEAPEST BATCH (fault-tolerant, checkpointing OK) ──► Vast.ai Interruptible
  │   │
  │   ├─► 24 GB: cloud-vast-rtx3090-24gb-interruptible.yaml ($0.20/hr) ⭐ CHEAPEST RELIABLE
  │   ├─► 24 GB Fast: cloud-vast-rtx4090-24gb-interruptible.yaml ($0.40/hr)
  │   ├─► 40 GB FP16: cloud-vast-a100-40gb-interruptible.yaml ($1.20/hr)
  │   └─► 80 GB FP16: cloud-vast-a100-80gb-interruptible.yaml ($1.80/hr)
  │   └─⚠️ MUST checkpoint every 10 min to persistent volume
  │
  ├─► ZERO-OPS / SPORADIC / EVENT-DRIVEN ──► Modal Serverless
  │   │
  │   ├─► 24 GB: cloud-modal-l4-24gb.yaml ($0.80/hr) or cloud-modal-a10g-24gb.yaml ($1.10/hr)
  │   ├─► 40 GB: cloud-modal-a100-40gb.yaml ($2.10/hr)
  │   └─► 80 GB: cloud-modal-a100-80gb.yaml ($2.50/hr)
  │   └─⚠️ No SSH, ephemeral containers, Modal Volumes required
  │
  ├─► LOW LATENCY API / REPEATED CALLS ──► Beam
  │   │
  │   ├─► 24 GB Serverless: cloud-beam-rtx4090-24gb.yaml ($0.69/hr, ms billing)
  │   └─► 80 GB Persistent VM: cloud-beam-a100-80gb.yaml ($1.54/hr)
  │
  ├─► JUPYTER-FIRST / INTERACTIVE DEV ──► Lambda Labs
  │   │
  │   ├─► 24 GB: cloud-lambda-a10g-24gb.yaml ($0.75/hr)
  │   ├─► 40 GB: cloud-lambda-a100-40gb.yaml ($1.50/hr)
  │   └─► 80 GB: cloud-lambda-a100-80gb.yaml ($2.50/hr) / H100: cloud-lambda-h100-80gb.yaml ($3.50/hr)
  │
  ├─► CHEAPEST 80GB (high latency OK) ──► Jarvis Labs Spot
  │   │
  │   ├─► 24 GB: cloud-jarvis-rtx3090-24gb-spot.yaml ($0.29/hr)
  │   └─► 80 GB: cloud-jarvis-a100-80gb-spot.yaml ($0.89/hr) ⭐ CHEAPEST 80GB
  │   └─⚠️ ~200-300ms latency from US/EU (India DCs)
  │
  ├─► BEST 48GB VALUE (EU/UK) ──► Massed Compute / Hyperstack
  │   │
  │   ├─► Massed A6000 48GB: cloud-massed-a6000-48gb.yaml ($0.57/hr)
  │   ├─► Massed 6000 Ada 48GB: cloud-massed-rtx6000ada-48gb.yaml ($0.79/hr)
  │   ├─► Hyperstack A6000 48GB: cloud-hyperstack-a6000-48gb.yaml ($0.50/hr) ⭐ CHEAPEST 48GB ON-DEMAND
  │   └─► Hyperstack A100 80GB Spot: cloud-hyperstack-a100-80gb.yaml ($1.08/hr spot)
  │
  ├─► ULTRA-CHEAP RESEARCH (high failure, no persistence) ──► SaladCloud
  │   │
  │   └─► cloud-salad-rtx3090-24gb-lowest.yaml ($0.10/hr)
  │       └─⚠️ NO persistent storage, high preemption, external checkpointing mandatory
  │
  ├─► CLOUD PROVIDER INTEGRATION (existing infra)
  │   │
  │   ├─► AWS: cloud-aws-g5-xlarge-a10g-24gb-spot.yaml ($0.40/hr spot)
  │   ├─► GCP: cloud-gcp-l4-24gb-spot.yaml ($0.40/hr spot)
  │   └─► Azure: cloud-azure-nvads-a10-24gb-spot.yaml ($0.45/hr spot)
  │
  ├─► MONTHLY COMMITMENT / EU DATA RESIDENCY ──► Hetzner
  │   │
  │   └─► cloud-hetzner-rtx3090-24gb.yaml (~$0.28/hr effective, monthly only)
  │
  └─► DO ECOSYSTEM ──► DigitalOcean
      │
      ├─► 20 GB: cloud-digitalocean-rtx4000ada-20gb.yaml ($0.76/hr) ⚠️ tight VRAM
      └─► 48 GB: cloud-digitalocean-rtx6000ada-48gb.yaml ($1.57/hr)
```

---

## Step 2C: Free Tier (Colab / Kaggle)

```
FREE TIER
  │
  ├─► Google Colab Free ──► PRESET: cloud-colab-free-t4-16gb.yaml
  │   └─⚠️ 12h max, 90min idle, no persistence, no background, T4 16GB only
  │
  ├─► Google Colab Pro/Pro+ ──►
  │   │
  │   ├─► V100 16GB: cloud-colab-pro-v100-16gb.yaml (~$0.50/hr via compute units)
  │   ├─► A100 40GB (rare): cloud-colab-pro-a100-40gb.yaml (~$1.50/hr)
  │   └─► L4 24GB: cloud-colab-pro-l4-24gb.yaml (~$0.80/hr)
  │   └─⚠️ Still ephemeral; Pro+ needed for background
  │
  ├─► Colab Enterprise (persistent, managed) ──► cloud-colab-enterprise-a100-80gb.yaml (~$2.50/hr)
  │
  └─► Kaggle Free ──► PRESET: cloud-kaggle-t4-16gb.yaml
      └─⚠️ NO INTERNET — must pre-upload models as Datasets, 30h/week quota
```

---

## Step 3: Select Your IDE Plugin

```
SELECTED PRESET: ________________
  │
  ├─► Claude Code ──► plugins/claude-code/CLAUDE.md
  ├─► Cursor ──► plugins/cursor/.cursorrules
  ├─► Windsurf ──► plugins/windsurf/.windsurfrules
  ├─► GitHub Copilot ──► plugins/copilot/.github/copilot-instructions.md
  ├─► OpenCode/OpenChamber ──► plugins/opencode/AGENTS.md
  ├─► Aider ──► plugins/aider/.aider.conf.yml
  ├─► Continue ──► plugins/continue/continue.json
  ├─► Roo Code ──► plugins/roo/.roorules
  ├─► Cline ──► plugins/cline/.clinerules
  ├─► Gemini CLI ──► plugins/gemini-cli/GEMINI.md
  ├─► Codex CLI ──► plugins/codex/AGENTS.md
  ├─► Antigravity ──► plugins/antigravity/AGENT.md
  └─► Generic / Other ──► plugins/generic/AGENTS.md
```

---

## Step 4: Verify & Run

```
1. Copy preset YAML to your project config folder
2. Install IDE plugin (see plugins/README.md)
3. Set environment variables from preset.env_vars
4. Verify GPU detection:
   python -c "import torch; print('CUDA:', torch.cuda.is_available(), torch.cuda.get_device_name(0) if torch.cuda.is_available() else 'CPU')"
5. Apply 6 mandatory Windows patches (see DEPLOY-LOCAL-AI-STUDIO-WINDOWS.md)
6. Run pipeline:
   python studio.py --stages matte,face,audio,captions,assemble,relight --preset <preset_id> --input video.mp4 --output out/
7. Monitor VRAM: watch -n 5 nvidia-smi
8. Checkpoint every 10 min if on spot/interruptible
```

---

## Quick Reference: VRAM → Preset Mapping

| VRAM | Local | Cloud (Best Balance) | Cloud (Cheapest Batch) | Cloud (Zero-Ops) |
|------|-------|---------------------|------------------------|------------------|
| 4 GB | gtx850m-4gb (CPU only) | — | — | — |
| 6 GB | gtx1060-6gb (audio only) | — | — | — |
| 12 GB | rtx3060-12gb (720p) | — | — | — |
| 16 GB | — | colab-free-t4 / colab-pro-v100 | kaggle-t4 | — |
| 20 GB | — | digitalocean-rtx4000ada | — | — |
| 24 GB | rtx3090-24gb / rtx4090-24gb | **runpod-rtx3090-secure** | **vast-rtx3090-interruptible** | modal-l4 / beam-rtx4090 |
| 40 GB | — | runpod-a100-40gb (not listed) | vast-a100-40gb-interruptible | modal-a100-40gb |
| 48 GB | rtxa6000-48gb / rtx6000ada-48gb | runpod-rtxa6000-secure | — | — |
| 80 GB | — | runpod-a100-80gb-secure | vast-a100-80gb-interruptible / jarvis-a100-spot | modal-a100-80gb / beam-a100-80gb |

---

## Cost Estimation: 1 Hour 1080p30 Video

| Preset | GPU Hours | Compute Cost | Total |
|--------|-----------|--------------|-------|
| runpod-rtx3090-secure | ~10.4 | $5.20 | **~$5.25** |
| vast-rtx3090-interruptible | ~10.4 | $2.08 | **~$2.13** |
| modal-a10g | ~10.4 | $11.44 | **~$11.53** |
| beam-rtx4090 | ~7.0 | $4.83 | **~$4.83** |
| lambda-a10g | ~10.4 | $7.80 | **~$7.80** |
| jarvis-rtx3090-spot | ~10.4 | $3.02 | **~$3.03** |
| massed-a6000-48gb | ~10.4 | $5.93 | **~$5.93** |
| hyperstack-a6000-48gb | ~10.4 | $5.20 | **~$5.20** |
| salad-lowest | ~10.4 | $1.04 | **~$1.04** (high risk) |

*Assumes 1080p30, optimized keyframe processing (~10.4 GPU hrs). RTX 4090/A100 ~30% faster.*

---

## Emergency Fallback

If your chosen preset OOMs or fails:

```
OOM / FAILURE
  │
  ├─► Reduce matanyone_max_size: 1080 → 800 → 720
  ├─► Switch precision: fp16 → int8
  ├─► Disable relight stage (IC-Light)
  ├─► Enable aggressive model offload: sequential CPU offload
  ├─► Downgrade models: SAM 2.1 Large → Small, GroundingDINO Base → Tiny
  └─► Move to next VRAM tier preset
```