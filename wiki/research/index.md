# GPU Inference Knowledge Base

**Generated:** 2026-11-30  
**For:** Heavy Video AI Pipeline (MatAnyone 2, GroundingDINO, SAM 2.1, faster-whisper, ClearVoice, MediaPipe, IC-Light, Depth-Anything-V2)

## Quick Start

| Need | Recommended Option | Est. Cost/hr Video |
|------|-------------------|-------------------|
| **Best balance** | RunPod Secure Cloud (RTX 3090 24GB) | **$5.25** |
| **Cheapest batch** | Vast.ai Interruptible (RTX 3090) | **$2.13** |
| **Zero ops** | Modal Serverless (A10G 24GB) | **$11.53** |
| **Low latency** | Beam Serverless (RTX 4090) | **$4.83** |
| **EU/UK** | Hyperstack (A6000 48GB) | **$5.20** |

## Pipeline Requirements Summary

| Metric | Value |
|--------|-------|
| Models | 8 (MatAnyone2, GroundingDINO, SAM 2.1, faster-whisper, ClearVoice, Depth-Anything-V2, IC-Light, MediaPipe) |
| Total model size | ~20 GB |
| Min VRAM (FP16) | 30 GB |
| Min VRAM (INT8) | 15 GB |
| **Recommended VRAM** | **24 GB** |
| Optimal VRAM | 48 GB |
| GPU hours per hour of 1080p30 video | 10.4 hrs |

## Knowledge Base Structure

```
knowledge_base/
├── wiki/                    # Human-readable documentation
│   ├── index.md            # This file
│   ├── providers/          # Provider deep-dives
│   ├── models/             # Model specifications
│   ├── pipelines/          # Pipeline definitions
│   ├── guides/             # Step-by-step tutorials
│   ├── decision-matrix/    # Comparison tables
│   └── api/                # Knowledge graph schema
├── db/                     # Relational database schema
│   └── schema.sql          # PostgreSQL/MySQL/SQLite schema + sample data
└── kg/                     # Knowledge graph
    ├── entities.yaml       # Entity definitions with properties
    └── triplets.ttl        # RDF/Turtle triplets for graph DB
```

## Key Decisions

1. **Use INT8 quantization** — Reduces VRAM from 30GB → 15GB, enabling 24GB GPUs
2. **Checkpoint every 10 minutes** — Required for spot/preemptible instances
3. **Pre-download models to persistent volume** — Avoids re-download on each session
4. **Keyframe interval 15** — MatAnyone2 processes keyframes, interpolates between

## Provider Categories

### Specialized GPU Clouds (Best for ML)
- [RunPod](providers/runpod.md) — Per-second, persistent volumes, 30+ regions
- [Vast.ai](providers/vast-ai.md) — Marketplace, interruptible 50% cheaper
- [Lambda Labs](providers/lambda-labs.md) — 1-click Jupyter, Lambda Stack
- [Jarvis Labs](providers/jarvis-labs.md) — India-based, cheap spot, free egress
- [Massed Compute](providers/massed-compute.md) — UK, per-second, InfiniBand
- [Hyperstack](providers/hyperstack.md) — UK/EU, per-minute, Terraform/K8s
- [SaladCloud](providers/salad-cloud.md) — Distributed consumer GPUs, ultra-cheap

### Serverless (Zero Ops)
- [Modal](providers/modal.md) — Per-second, autoscale, Python SDK
- [Beam](providers/beam.md) — Millisecond billing, BYOC, persistent VMs
- [Hugging Face Spaces](providers/huggingface-spaces.md) — Gradio/Docker demos, ZeroGPU free

### Major Clouds (Spot/Preemptible)
- [AWS Spot](providers/aws-spot.md) — g4dn/g5/p3/p4d, Capacity Blocks
- [GCP Spot](providers/gcp-spot.md) — Preemptible (24h max) + Spot
- [Azure Spot](providers/azure-spot.md) — Low-priority VMs

### Notebooks/Free Tiers
- [Google Colab](providers/colab.md) — Free T4, Pro/Pro+ A100/L4, 12h max
- [Kaggle](providers/kaggle.md) — 30h/week free T4/P100
- [Paperspace](providers/paperspace.md) — Free M4000/P4000, paid tiers

### Model APIs (Not Raw GPU)
- [Replicate](providers/replicate.md) — Per prediction, 1000s of models
- [Fal.ai](providers/fal-ai.md) — Video/image generation per second
- [Together AI](providers/together-ai.md) — Per-token LLM/video
- [Fireworks AI](providers/fireworks-ai.md) — Per-token, Spot 50% off
- [Baseten](providers/baseten.md) — Truss, dedicated inference

### Orchestration
- [SkyPilot](providers/skypilot.md) — Multi-cloud YAML, spot-aware
- [Runhouse](providers/runhouse.md) — Python functions on remote hardware

## Model Specifications

| Model | Task | Size | VRAM FP16 | VRAM INT8 | Key Constraint |
|-------|------|------|-----------|-----------|----------------|
| [MatAnyone 2](models/matanyone2.md) | Video matting | 3.5 GB | 8 GB | 4 GB | 720p on 16GB, 1080p on 24GB |
| [GroundingDINO](models/grounding-dino.md) | Detection | 0.9 GB | 2.5 GB | 1.2 GB | Swin-T backbone |
| [SAM 2.1](models/sam-2-1.md) | Segmentation | 1.0 GB | 3.5 GB | 1.8 GB | Hiera-Large |
| [faster-whisper](models/faster-whisper.md) | ASR | 3.0 GB | 3.5 GB | 1.8 GB | CTranslate2, INT8: 2926 MB |
| [ClearVoice](models/clearvoice.md) | Speech enhancement | 1.0 GB | 1.5 GB | 0.8 GB | MossFormer2, 48kHz |
| [Depth-Anything-V2](models/depth-anything-v2.md) | Depth | 0.5 GB | 0.8 GB | 0.4 GB | ViT-S, 24.8M params |
| [IC-Light](models/ic-light.md) | Relighting | 10 GB | 10 GB | 5 GB | **Largest component** |
| [MediaPipe](models/mediapipe.md) | Face landmarks | 4 MB | ~0 | ~0 | Negligible |

## Cost Estimation (1 hour 1080p video)

| Provider | GPU | Tier | Compute | Storage | **Total** |
|----------|-----|------|---------|---------|-----------|
| RunPod | RTX 3090 | Secure | $5.20 | $0.05 | **$5.25** |
| Vast.ai | RTX 3090 | Interruptible | $2.08 | $0.05 | **$2.13** |
| Jarvis Labs | RTX 3090 | Spot | $3.02 | $0.01 | **$3.03** |
| Beam | RTX 4090 | Serverless | $4.83 | $0.00 | **$4.83** |
| Modal | A10G | Serverless | $11.44 | $0.09 | **$11.53** |
| Hyperstack | A6000 | On-Demand | $5.20 | $0.00 | **$5.20** |
| Massed Compute | A6000 | On-Demand | $5.93 | $0.00 | **$5.93** |
| Lambda Labs | A10G | On-Demand | $7.80 | $0.00 | **$7.80** |
| HF Spaces | L4 | Paid | $8.32 | Included | **$8.32** |
| DigitalOcean | RTX 4000 Ada | On-Demand | $7.90 | $0.00 | **$7.90** |
| AWS Spot | g5.xlarge (A10G) | Spot | $4.16 | $0.10 | **$4.26** |
| GCP Spot | L4 | Spot | $4.16 | $0.10 | **$4.26** |
| SaladCloud | RTX 3090 | Lowest | $1.04 | N/A | **$1.04** |
| Colab Pro+ | A100/L4 | Compute Units | ~$8.32 | Drive free | **~$8.32** |

## Next Steps

1. [RunPod Setup Guide](guides/runpod-setup.md) — Deploy RTX 3090 pod, configure persistence
2. [Vast.ai Setup Guide](guides/vast-setup.md) — Find interruptible offer, auto-checkpoint
3. [Modal Setup Guide](guides/modal-setup.md) — Serverless deployment with volumes
4. [Checkpointing Patterns](guides/checkpointing.md) — Resume from preemption
5. [INT8 Quantization](guides/int8-quantization.md) — Reduce VRAM 50%
6. [Cost Optimization](guides/cost-optimization.md) — Spot vs reserved vs serverless

## Sources

All data retrieved from primary sources (official pricing pages, GitHub repos, documentation) on **2026-11-30**. See [GPU_INFERENCE_RESEARCH_REPORT.md](../GPU_INFERENCE_RESEARCH_REPORT.md) for full citations.

---

*This knowledge base is versioned. Update quarterly or when provider pricing changes significantly.*