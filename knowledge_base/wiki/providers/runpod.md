# RunPod Deep Dive

**Primary Source:** [RunPod Pricing](https://www.runpod.io/pricing) (retrieved 2026-11-30, updated Nov 26, 2026)

## Overview

RunPod is a GPU cloud platform offering three compute models:
- **Pods** — Dedicated GPU instances (per-second billing)
- **Serverless** — Auto-scaling inference endpoints (per-second while workers alive)
- **Clusters** — Multi-GPU clusters with InfiniBand (per-GPU/hr)

## GPU Pricing (Secure Cloud vs Community Cloud)

| GPU | VRAM | Secure Cloud/hr | Community/hr | Serverless/hr | Best For |
|-----|------|-----------------|--------------|---------------|----------|
| **RTX 3090** | 24 GB | **$0.50** | $0.22 | $0.75 | Best value 24GB |
| **RTX 4090** | 24 GB | $0.89 | $0.34 | $1.34 | Best consumer perf |
| RTX A5000 | 24 GB | $0.27 | $0.16 | $0.58 | Prosumer, reliable |
| RTX A6000 | 48 GB | $0.69 | $0.33 | $1.22 | 48GB VRAM |
| L4 | 24 GB | $0.69 | $0.44 | $0.75 | Datacenter 24GB |
| A100 PCIe | 80 GB | $2.09 | $1.19 | $2.99 | Training/large models |
| A100 SXM | 80 GB | $2.19 | $1.39 | $2.99 | High perf 80GB |
| H100 PCIe | 80 GB | $2.89 | $1.99 | $5.89 | Latest gen |
| H100 SXM | 80 GB | $4.39 | $2.69 | $5.89 | Max perf |

**Key Difference:** Secure Cloud = RunPod-managed datacenters (reliable, SLA). Community Cloud = 3rd party hosts (cheaper, variable reliability).

## For This Pipeline

| GPU | Tier | Cost/hr | Est. 1hr Video Cost | Notes |
|-----|------|---------|---------------------|-------|
| RTX 3090 | Secure | $0.50 | **$5.25** | **Recommended** |
| RTX 3090 | Community | $0.22 | $2.29 | Risk: host reliability |
| RTX 4090 | Secure | $0.89 | $6.28 | 40% faster |
| RTX A5000 | Secure | $0.27 | $2.81 | 24GB, cheaper but slower |
| A100 80GB | Secure | $2.09 | $12.50 | Overkill for single video |

## Persistence

| Storage Type | Price | Use Case |
|--------------|-------|----------|
| Container Disk | $0.10/GB/mo | Ephemeral, deleted on pod stop |
| Volume Disk (Running) | $0.10/GB/mo | Attached to running pod |
| Volume Disk (Idle) | $0.20/GB/mo | Persists after pod termination |
| Network Storage (Standard) | $0.05-0.07/GB/mo | **Best for models/checkpoints** |
| Network Storage (High-Perf) | $0.14/GB/mo | High IOPS workloads |

**Recommended:** Create 100 GB Network Storage volume ($5-7/mo), mount at `/workspace/models` and `/workspace/checkpoints`.

## Pod Lifecycle

```
CREATE → SCHEDULED → DOWNLOADING → RUNNING → (STOPPED/TERMINATED)
```

- **Billed states:** RUNNING only (per-second)
- **Not billed:** SCHEDULED, DOWNLOADING, STOPPED
- **Volume persists** through STOPPED → RUNNING transitions

## Templates

Official templates available for:
- PyTorch (2.0.1, 2.1.0, 2.2.0, 2.3.0, 2.4.0, 2.5.0) + CUDA 11.8/12.1/12.4/12.6/12.8
- TensorFlow, JAX, vLLM, ComfyUI, Automatic1111, Ollama, Text Generation Inference

**Custom Docker:** Push to Docker Hub/GHCR, use `docker.io/username/image:tag` in custom template.

## CLI Usage

```bash
# Install
pip install runpodctl

# Auth
runpodctl config set api_key YOUR_API_KEY

# Create pod
runpodctl create pod \
  --name video-pipeline \
  --gpu "RTX 3090" \
  --cloud "SECURE" \
  --image "runpod/pytorch:2.5.1-cuda12.8" \
  --volume "/workspace:100GB" \
  --ports "8888,22" \
  --env HF_TOKEN=your_token

# SSH
runpodctl ssh video-pipeline

# List pods
runpodctl get pods

# Stop/Start (volume persists)
runpodctl stop pod <POD_ID>
runpodctl start pod <POD_ID>

# Terminate (volume persists unless deleted)
runpodctl terminate pod <POD_ID>
```

## Network

- **Inbound:** SSH (22), Jupyter (8888), custom ports via TCP proxy
- **Outbound:** Unrestricted (free egress)
- **Internal:** Pods in same project can communicate via private IPs

## Serverless (For Inference Endpoints)

| GPU | Workers | Price/hr | Price/sec |
|-----|---------|----------|-----------|
| RTX 3090/L4/A5000 | 24 GB | $0.75 | $0.000208 |
| RTX 4090 | 24 GB | $1.34 | $0.000372 |
| A100 80GB | 80 GB | $2.99 | $0.000831 |
| H100 80GB | 80 GB | $5.89 | $0.001636 |

- Billed per second while worker in: SETUP, IDLE, RUNNING, DRAINING, TERMINATING
- Not billed: PENDING (scheduling), DOCKER_PULL
- 5xx errors not charged
- Multi-GPU worker = GPU count × duration

## Public Endpoints (Pre-deployed Models)

| Model | Price |
|-------|-------|
| Whisper V3 Large | $0.05 / 1000 chars |
| Wan 2.1 I2V 720p | $0.30 / 5 sec |
| Flux 1.1 Pro | $0.04 / image |
| Qwen 2.5 | $10.00 / 1M tokens |

## Reliability

| Tier | SLA | Interruption | Best For |
|------|-----|--------------|----------|
| Secure Cloud | 99.9% | None | Production |
| Community Cloud | None | Host-dependent | Development |
| Serverless | 99.9% | Auto-reschedule | Variable traffic |

## Cost Optimization

1. **Use Community Cloud** for development (50-70% cheaper)
2. **Network Storage** for models ($0.05/GB/mo vs $0.10 container)
3. **Stop pods** when not in use (volumes persist)
4. **Reservations** for 1mo+ workloads (contact sales)
5. **Spot-like** Community Cloud for fault-tolerant batch

## Limits

| Resource | Starter | Team | Enterprise |
|----------|---------|------|------------|
| Concurrent GPUs | 10 | 50 | Custom |
| Concurrent Containers | 250 | 10,000 | Custom |
| Volume Storage | Unlimited | Unlimited | Unlimited |
| Network Storage | Unlimited | Unlimited | Unlimited |
| Deployed Apps | 200 | 1,000 | Custom |

## Common Issues

| Issue | Solution |
|-------|----------|
| "No GPUs available" | Try different region; Secure Cloud has more capacity |
| Pod stuck in DOWNLOADING | Large container image; use smaller base or pre-pull |
| OOM on 24GB | Enable INT8 quantization, offload models sequentially |
| Slow HF downloads | Use `hf_transfer` or pre-bake into custom image |

## Verdict for Pipeline

**RunPod Secure Cloud RTX 3090 (24 GB) is the top recommendation:**
- ✅ Reliable (99.9% SLA)
- ✅ Persistent network volumes
- ✅ Per-second billing ($0.50/hr)
- ✅ 30+ regions globally
- ✅ SSH + Jupyter + custom containers
- ✅ Free egress
- ✅ $5.25 per hour of 1080p video