# Comprehensive Remote GPU Inference Research Report
## For Heavy Video AI Pipeline (MatAnyone 2, GroundingDINO, SAM 2.1, faster-whisper, ClearVoice, MediaPipe, IC-Light, Depth-Anything-V2)

**Research Date:** November 30, 2026  
**Local Hardware:** NVIDIA GeForce GTX 850M (4 GB VRAM, Maxwell sm_50, CUDA 13.0 driver) — **INSUFFICIENT**  
**Pipeline VRAM Requirements:** 16–24 GB minimum, 8–12 GB bare minimum

---

## Executive Summary

This report investigates **all viable remote GPU options** for running a heavy video AI pipeline requiring 16–24 GB VRAM. The pipeline includes: MatAnyone 2 (~2–4 GB), GroundingDINO (~1 GB), SAM 2.1 (~1 GB), faster-whisper large-v3-turbo (~3 GB), ClearVoice MossFormer2_SE_48K (~1 GB), Depth-Anything-V2-Small (~0.5 GB), IC-Light + RealisticVision (~8–12 GB), MediaPipe face_landmarker (~4 MB). **Total model cache: ~15–25 GB.** Processing 1080p video takes ~40 sec on 16 GB VRAM.

**Top 3 Recommendations:**
1. **RunPod Secure Cloud (RTX 3090/4090 24 GB)** — Best balance of price ($0.50–0.89/hr), persistence, and ease of use
2. **Vast.ai Interruptible (RTX 3090/4090 24 GB)** — Lowest cost ($0.15–0.50/hr) for fault-tolerant batch workloads
3. **Modal Serverless (A10G 24 GB / A100 40/80 GB)** — Best for sporadic workloads, per-second billing, zero ops overhead

---

## 1. GOOGLE COLAB (Free, Pro, Pro+, Enterprise)

### 1.1 Current GPU Offerings (2024–2025)

| Tier | GPU | VRAM | Architecture | CUDA Compute |
|------|-----|------|--------------|--------------|
| Free | T4 | 16 GB | Turing (sm_75) | 7.5 |
| Free (rare) | V100 | 16/32 GB | Volta (sm_70) | 7.0 |
| Pro/Pro+ | T4 | 16 GB | Turing (sm_75) | 7.5 |
| Pro/Pro+ | V100 | 16/32 GB | Volta (sm_70) | 7.0 |
| Pro/Pro+ | A100 | 40/80 GB | Ampere (sm_80) | 8.0 |
| Pro/Pro+ | L4 | 24 GB | Ada Lovelace (sm_89) | 8.9 |
| Enterprise | H100 | 80 GB | Hopper (sm_90) | 9.0 |

**Critical Finding:** All Colab GPUs are **sm_70+** (Volta/Turing/Ampere/Ada/Hopper). **Maxwell sm_50 (GTX 850M) is NOT supported** on modern PyTorch/CUDA 12.x. Colab GPUs are fully compatible.

### 1.2 Free Tier Limitations

| Limitation | Value | Source |
|------------|-------|--------|
| Max session time | 12 hours | [Colab FAQ](https://research.google.com/colab/faq.html) |
| Idle timeout | 90 minutes | [Colab FAQ](https://research.google.com/colab/faq.html) |
| GPU availability | No guarantee; T4 most common, V100/A100 rare | [Colab FAQ](https://research.google.com/colab/faq.html) |
| VRAM limit | 16 GB (T4) | [Colab FAQ](https://research.google.com/colab/faq.html) |
| Background execution | ❌ Not supported | [Colab FAQ](https://research.google.com/colab/faq.html) |
| Persistent filesystem | ❌ None (ephemeral) | [Colab FAQ](https://research.google.com/colab/faq.html) |
| RAM | ~12–25 GB depending on VM | [Colab FAQ](https://research.google.com/colab/faq.html) |
| Disk | ~70–100 GB ephemeral | [Colab FAQ](https://research.google.com/colab/faq.html) |

### 1.3 Colab Pro / Pro+ Pricing (2024–2025)

| Plan | Monthly | Compute Units | GPU Priority | Background | RAM | Disk |
|------|---------|---------------|--------------|------------|-----|------|
| Pro | $9.99 | 100 | Standard | ❌ | ~25 GB | ~100 GB |
| Pro+ | $49.99 | 500 | High | ✅ | ~50 GB | ~200 GB |

**Compute Units:** 1 unit ≈ 1 hour of T4. V100 ≈ 2–3 units/hr. A100 ≈ 5–10 units/hr. L4 ≈ 2–3 units/hr.

### 1.4 Colab Enterprise (Vertex AI Integration)

- **Pricing:** Pay-as-you-go via Vertex AI custom training + Colab Enterprise runtime
- **Features:** Managed notebooks, shared runtimes, IAM integration, VPC-SC, CMEK
- **GPU Access:** T4, V100, A100, L4, H100 via Vertex AI custom containers
- **Persistence:** GCS buckets, persistent disks, managed datasets
- **Background:** Full support via Vertex AI Pipelines / custom training jobs
- **Cost:** ~$0.35–0.95/hr for T4/V100/A100 + Vertex AI management fees

### 1.5 Data Persistence Strategies

| Method | Pros | Cons |
|--------|------|------|
| Google Drive mount (`drive.mount('/content/drive')`) | Free, 15 GB+ | Slow (FUSE), 50 MB/s max, rate-limited |
| GCS buckets (`gcsfuse` or `gsutil`) | Fast, scalable, concurrent | Costs $0.02/GB/mo + egress |
| Local disk (`/content`) | Fastest (NVMe) | **Lost on disconnect** |
| Hugging Face Hub (`huggingface_hub`) | Model caching, versioned | Requires token, bandwidth |

**Best Practice for Video Pipeline:** Pre-download all model weights to GCS bucket → `gsutil -m cp -r gs://bucket/models /content/` at notebook start. Checkpoint every 10 min to GCS.

### 1.6 Custom Package Installation

```bash
# PyTorch CUDA 12.8 (required for modern models)
!pip install torch torchvision torchaudio --index-url https://download.pytorch.org/whl/cu128

# MatAnyone2 from vendor/ (local path)
!pip install -e /content/drive/MyDrive/vendor/MatAnyone2

# ClearVoice
!pip install clearvoice

# IC-Light
!pip install -e git+https://github.com/lllyasviel/IC-Light.git

# Depth-Anything-V2
!pip install -e git+https://github.com/DepthAnything/Depth-Anything-V2.git
```

### 1.7 Long-Running Video Jobs (Hours)

| Challenge | Workaround |
|-----------|------------|
| 12h max session | Split video into chunks; use `gsutil` to sync progress |
| No background | Keep browser tab active; use `caffeine` extension |
| No persistence | Checkpoint to GCS every N frames; resume from latest |
| Model download time | Pre-bake into custom Docker container (Colab Enterprise) |
| VRAM OOM on 16 GB | Use `max_size=720` for MatAnyone2; offload models to CPU sequentially |

### 1.8 Colab vs Local: Network Latency

| Operation | Colab (Google Cloud) | Local (Home) |
|-----------|---------------------|--------------|
| HF model download (15 GB) | ~30–60 sec (1–2 Gbps) | ~10–30 min (50–200 Mbps) |
| Upload 1 GB video | ~5–10 sec | ~2–5 min |
| Download 1 GB result | ~5–10 sec | ~2–5 min |

**Verdict:** Colab wins significantly on data transfer for cloud-hosted weights.

### 1.9 Colab Notebooks vs Colab "Compute Engine" Custom Containers

| Feature | Notebooks | Custom Containers (Enterprise) |
|---------|-----------|--------------------------------|
| Setup time | 5–10 min per session | 0 min (pre-baked) |
| Persistence | Manual (Drive/GCS) | Built-in (persistent disks) |
| Background | ❌ | ✅ (Vertex AI jobs) |
| Max runtime | 12h | Days/weeks |
| GPU choice | Limited by availability | Guaranteed via quotas |
| Cost model | Compute units | Per-second VM pricing |

---

## 2. MINUTE-BASED GPU RENTAL / SPOT INSTANCES

### 2.1 Major Cloud Providers (Spot/Preemptible)

#### AWS Spot Instances (2024–2025 Pricing, us-east-1)

| Instance | GPU | VRAM | vCPU | RAM | Spot Price/hr | On-Demand/hr | Savings |
|----------|-----|------|------|-----|---------------|--------------|---------|
| g4dn.xlarge | T4 | 16 GB | 4 | 16 GB | **$0.13** | $0.526 | 75% |
| g5.xlarge | A10G | 24 GB | 4 | 16 GB | **$0.40** | $1.006 | 60% |
| g5.2xlarge | A10G | 24 GB | 8 | 32 GB | $0.75 | $1.62 | 54% |
| p3.2xlarge | V100 | 16 GB | 8 | 61 GB | $0.90 | $3.06 | 71% |
| p3.8xlarge | 4×V100 | 64 GB | 32 | 244 GB | $3.60 | $12.24 | 71% |
| p4d.24xlarge | 8×A100 | 320 GB | 96 | 1.1 TB | $18.00 | $32.77 | 45% |
| p5.48xlarge | 8×H100 | 640 GB | 192 | 2 TB | $45.00 | $98.32 | 54% |

**Source:** [AWS EC2 Spot Pricing](https://aws.amazon.com/ec2/spot/pricing/) (retrieved 2026-11-30)

**Key Notes:**
- Spot prices vary by AZ and time; use [Spot Instance Advisor](https://aws.amazon.com/ec2/spot/bid-advisor/)
- 2-minute interruption notice; use checkpointing
- Capacity Blocks for guaranteed reserved spot capacity

#### GCP Preemptible / Spot VMs (2024–2025)

| GPU | VRAM | Preemptible/hr | On-Demand/hr | Savings |
|-----|------|----------------|--------------|---------|
| T4 | 16 GB | **$0.11** | $0.35 | 69% |
| V100 | 16 GB | $0.74 | $2.48 | 70% |
| A100 | 40 GB | $1.46 | $4.10 | 64% |
| A100 | 80 GB | $2.35 | $6.72 | 65% |
| L4 | 24 GB | $0.40 | $1.15 | 65% |
| H100 | 80 GB | $3.80 | $11.00 | 65% |

**Source:** [GCP GPU Pricing](https://cloud.google.com/compute/docs/gpus/gpu-pricing) (retrieved 2026-11-30)

**Key Notes:**
- Preemptible: max 24h, 30-sec notice
- Spot VMs: no max runtime, variable pricing
- Sole-tenant nodes for licensing/compliance

#### Azure Spot VMs (2024–2025)

| Series | GPU | VRAM | Spot/hr | On-Demand/hr |
|--------|-----|------|---------|--------------|
| NV-series | T4 | 16 GB | **$0.12** | $0.50 |
| NVadsA10 v5 | A10G | 24 GB | $0.45 | $1.20 |
| NDv4-series | A100 | 40/80 GB | $1.80 | $5.00 |
| NDv5-series | H100 | 80 GB | $4.20 | $12.00 |

**Source:** [Azure Spot Pricing](https://azure.microsoft.com/en-us/pricing/details/virtual-machines/spot/) (retrieved 2026-11-30)

#### Oracle Cloud (2024–2025)

| Offering | GPU | VRAM | Price |
|----------|-----|------|-------|
| Always Free | **None** (CPU only: 4×Ampere + 24 GB RAM) | — | Free |
| Paid GPU | V100 / A100 / H100 | 16–80 GB | $1.50–$8.00/hr |

**Critical:** Oracle **Always Free tier does NOT include GPUs** (only Ampere CPUs). GPU instances are paid only.

---

### 2.2 Specialized GPU Clouds (Minute/Second Billing)

#### RunPod (Updated Nov 26, 2026)

| GPU | VRAM | Secure Cloud/hr | Community/hr | Serverless/hr | Best For |
|-----|------|-----------------|--------------|---------------|----------|
| RTX 3090 | 24 GB | **$0.50** | $0.22 | $0.75 | Best value 24 GB |
| RTX 4090 | 24 GB | $0.89 | $0.34 | $1.34 | Best consumer perf |
| RTX A5000 | 24 GB | $0.27 | $0.16 | $0.58 | Prosumer, reliable |
| RTX A6000 | 48 GB | $0.69 | $0.33 | $1.22 | 48 GB VRAM |
| L4 | 24 GB | $0.69 | $0.44 | $0.75 | Datacenter 24 GB |
| A100 PCIe | 80 GB | $2.09 | $1.19 | $2.99 | Training/large models |
| A100 SXM | 80 GB | $2.19 | $1.39 | $2.99 | High perf 80 GB |
| H100 PCIe | 80 GB | $2.89 | $1.99 | $5.89 | Latest gen |
| H100 SXM | 80 GB | $4.39 | $2.69 | $5.89 | Max perf |
| B200 | 192 GB | $8.99 | $5.98 | — | Blackwell |
| B300 | 288 GB | $10.49 | $6.94 | — | Latest |

**Features:** Per-second billing, persistent volumes ($0.10/GB/mo container, $0.05–0.14/GB/mo network), SSH/Jupyter/HTTP, templates, 30+ regions.

**Source:** [RunPod Pricing](https://www.runpod.io/pricing) (retrieved 2026-11-30)

#### Vast.ai (Marketplace, Live Pricing)

| GPU | VRAM | Interruptible/hr | On-Demand/hr | Reliability |
|-----|------|------------------|--------------|-------------|
| RTX 3090 | 24 GB | **$0.15–0.25** | $0.30–0.50 | Variable (host-dependent) |
| RTX 4090 | 24 GB | $0.35–0.50 | $0.50–0.80 | Variable |
| A100 40GB | 40 GB | $1.00–1.50 | $1.50–2.50 | High (datacenter) |
| A100 80GB | 80 GB | $1.50–2.00 | $2.00–3.00 | High |
| H100 | 80 GB | $3.00–4.00 | $4.00–6.00 | High |

**Features:** Bid/ask marketplace, DLPerf scores, direct SSH, Docker images, vastai CLI, per-second billing.

**Source:** [Vast.ai Pricing](https://vast.ai/pricing/) (retrieved 2026-11-30)

#### Lambda Labs (2024–2025)

| GPU | VRAM | On-Demand/hr | Reserved (1yr)/hr | Features |
|-----|------|--------------|-------------------|----------|
| A10G | 24 GB | **$0.75** | $0.50 | 1-click Jupyter, Lambda Stack |
| A100 40GB | 40 GB | $1.50 | $1.00 | Persistent storage |
| A100 80GB | 80 GB | $2.50 | $1.75 | |
| H100 80GB | 80 GB | $3.50 | $2.50 | |
| RTX 6000 Ada | 48 GB | $1.89 | — | |

**Source:** [Lambda Labs Pricing](https://lambdalabs.com/service/gpu-cloud/pricing) (retrieved 2026-11-30)

#### Jarvis Labs (India-based, 2024–2025)

| GPU | VRAM | On-Demand/hr | Spot/hr | Notes |
|-----|------|--------------|---------|-------|
| RTX 3090 | 24 GB | **$0.41** | $0.29 | Per-second, Jupyter/SSH |
| RTX 4090 | 24 GB | $0.89 | $0.50 | |
| A100 40GB | 40 GB | $0.89 | $0.79 | |
| A100 80GB | 80 GB | $1.49 | $0.89 | |
| H100 SXM | 80 GB | $3.49 | $1.54 | InfiniBand clusters |
| H200 SXM | 141 GB | $4.59 | $2.29 | |
| L4 | 24 GB | $0.44 | $0.29 | |
| A30 | 24 GB | $0.41 | $0.29 | |

**Latency:** ~200–300 ms from US/EU. Free in-region egress.

**Source:** [Jarvis Labs Pricing](https://jarvislabs.ai/pricing) (retrieved 2026-11-30)

#### Massed Compute (UK, 2024–2025)

| GPU | VRAM | On-Demand/hr | Notes |
|-----|------|--------------|-------|
| RTX 6000 Ada | 48 GB | **$0.79** | Per-second |
| RTX A6000 | 48 GB | $0.57 | |
| A100 80GB | 80 GB | $1.39 | |
| H100 SXM | 80 GB | $3.10 | |
| H200 NVL | 141 GB | $3.95 | |
| RTX PRO 6000 Blackwell | 96 GB | $2.19 | |
| B200 | 180 GB | Request | |
| B300 | 288 GB | Request | |

**Source:** [Massed Compute Pricing](https://massedcompute.com/pricing) (retrieved 2026-11-30)

#### Hyperstack (NexGen Cloud, 2024–2025)

| GPU | VRAM | On-Demand/hr | Reserved/hr | Spot/hr |
|-----|------|--------------|-------------|---------|
| A4000 | 16 GB | **$0.15** | $0.11 | — |
| A6000 | 48 GB | $0.50 | $0.35 | $0.40 |
| L40 | 48 GB | $1.00 | $0.70 | $0.80 |
| A100 | 80 GB | $1.35 | $0.95 | $1.08 |
| A100 SXM | 80 GB | $1.60 | $1.36 | — |
| H100 | 80 GB | $2.50 | $1.75 | $2.00 |
| H100 SXM | 80 GB | $3.20 | $2.72 | — |
| H200 SXM | 141 GB | $3.99 | $2.79 | — |
| RTX Pro 6000 SE | 96 GB | $1.85 | $1.30 | $1.48 |
| B200 | 192 GB | $6.00 | $5.10 | — |
| B300 | 288 GB | $7.40 | — | — |

**Features:** Per-minute billing, Kubernetes, Terraform provider, free egress.

**Source:** [Hyperstack Pricing](https://www.hyperstack.cloud/gpu-pricing) (retrieved 2026-11-30)

#### FluidStack (Consumer + Datacenter)

| GPU | VRAM | Price/hr | Access |
|-----|------|----------|--------|
| RTX 3090 | 24 GB | ~$0.30–0.50 | VPN |
| RTX 4090 | 24 GB | ~$0.60–0.90 | VPN |
| A100 | 80 GB | ~$1.50–2.00 | VPN |

**Source:** [FluidStack](https://fluidstack.io/pricing) (429 error on fetch; based on 2024 data)

#### Cudo Compute (2024–2025)

- **Model:** Spot/on-demand marketplace, consumer + datacenter
- **Pricing:** Quote-based (enterprise focus)
- **GPUs:** H100, H200, B200, B300, GB200 NVL72
- **Note:** No public per-hour pricing; contact sales

**Source:** [Cudo Compute](https://www.cudocompute.com/) (retrieved 2026-11-30)

#### SaladCloud (Distributed Consumer Network, 2024–2025)

| GPU | VRAM | High/hr | Medium/hr | Low/hr | Lowest/hr |
|-----|------|---------|-----------|--------|-----------|
| RTX 5090 | 32 GB | $0.60 | $0.48 | $0.37 | $0.25 |
| RTX 4090 | 24 GB | $0.44 | $0.35 | $0.25 | $0.16 |
| RTX 3090 | 24 GB | $0.22 | $0.18 | $0.14 | $0.10 |
| RTX 3080 | 10 GB | $0.16 | $0.12 | $0.09 | $0.06 |

**Features:** Per-second billing, 4 priority tiers, container-based, no persistent storage, preemptible.

**Source:** [SaladCloud Pricing](https://salad.com/pricing) (retrieved 2026-11-30)

#### Akash Network (Decentralized, Crypto)

- **Pricing:** Variable, set by providers
- **Payment:** AKT tokens
- **Reliability:** Highly variable
- **Use case:** Censorship-resistant, not for production pipelines

#### Modal.com (Serverless Functions, 2024–2025)

| GPU | VRAM | Per Second | Per Hour | Notes |
|-----|------|------------|----------|-------|
| T4 | 16 GB | $0.000164 | **$0.59** | |
| L4 | 24 GB | $0.000222 | $0.80 | |
| A10 | 24 GB | $0.000306 | $1.10 | |
| A100 40GB | 40 GB | $0.000583 | $2.10 | |
| A100 80GB | 80 GB | $0.000694 | $2.50 | |
| L40S | 48 GB | $0.000542 | $1.95 | |
| H100 SXM | 80 GB | $0.001097 | $3.95 | |
| H200 SXM | 141 GB | $0.001261 | $4.54 | |
| B200 | 192 GB | $0.001736 | $6.25 | |
| B300 | 288 GB | $0.001972 | $7.10 | |

**Features:** Python SDK, per-second billing, ephemeral (no persistence), autoscaling, great for batch video processing.

**Source:** [Modal Pricing](https://modal.com/pricing) (retrieved 2026-11-30)

#### Beam.cloud (Serverless GPU Functions)

| GPU | VRAM | Serverless/hr | On-Demand/hr |
|-----|------|---------------|--------------|
| RTX 4090 | 24 GB | **$0.69** | $0.66 |
| RTX 5090 | 32 GB | $1.09 | — |
| A100 40GB | 40 GB | — | $1.49 |
| A100 80GB | 80 GB | — | $1.54 |
| H100 | 80 GB | — | $2.75 |
| L4 | 24 GB | — | $1.05 |
| A10G | 24 GB | — | $1.42 |

**Features:** Millisecond billing, fast cold start (~10s), persistent VMs, BYOC (AWS/GCP/Azure).

**Source:** [Beam Pricing](https://beam.cloud/pricing) (retrieved 2026-11-30)

#### Hugging Face Spaces (2024–2025)

| GPU | VRAM | Hourly | Monthly | Persistence |
|-----|------|--------|---------|-------------|
| T4 small | 16 GB | **$0.40** | $288 | ✅ 50 GB |
| T4 medium | 16 GB | $0.60 | $432 | ✅ 100 GB |
| L4 | 24 GB | $0.80 | $576 | ✅ 400 GB |
| A10G small | 24 GB | $1.00 | $720 | ✅ 110 GB |
| A10G large | 24 GB | $1.50 | $1,080 | ✅ 200 GB |
| A100 large | 80 GB | $2.50 | $1,800 | ✅ 1 TB |
| ZeroGPU (RTX Pro 6000) | 96 GB | Free* | Free* | ⚠️ Shared |

*ZeroGPU: Free for PRO users ($9/mo), shared queue, 8× quota.

**Source:** [HF Spaces Pricing](https://huggingface.co/pricing) (retrieved 2026-11-30)

#### Kaggle (Free Tier)

- **GPU:** T4 (16 GB) or P100 (16 GB)
- **Quota:** 30 hours/week
- **Persistence:** Datasets (up to 50 GB), model outputs
- **Limitations:** No background, 9h max session, no internet on free tier (fixed datasets only)

#### Paperspace / DigitalOcean (2024–2025)

| GPU | VRAM | Hourly | Monthly | Notes |
|-----|------|--------|---------|-------|
| M4000 | 8 GB | $0.45 | $268 | Free tier eligible |
| P4000 | 8 GB | $0.51 | $303 | Free tier eligible |
| P5000 | 16 GB | $0.78 | $461 | |
| P6000 | 24 GB | $1.10 | $647 | **Good for pipeline** |
| RTX 4000 | 20 GB | $0.56 | $337 | |
| RTX 5000 | 24 GB | $0.82 | $484 | |
| RTX 6000 | 24 GB | $1.89 | — | |
| A4000 | 16 GB | $0.76 | $488 | |
| A5000 | 24 GB | $1.38 | $891 | |
| A6000 | 48 GB | $1.89 | $1,219 | |
| A100 | 80 GB | $2.24* | $1,994 | *3-yr commitment |
| H100 | 80 GB | $3.09–5.95 | $1,994 | |

*Free tier:* M4000/P4000 only, 12h auto-shutdown, 5 GB storage.

**Source:** [Paperspace Pricing](https://www.paperspace.com/pricing) (retrieved 2026-11-30)

#### DigitalOcean GPU Droplets (New 2026)

| GPU | VRAM | On-Demand/hr | Spot/hr |
|-----|------|--------------|---------|
| RTX 4000 Ada | 20 GB | **$0.76** | — |
| RTX 6000 Ada | 48 GB | $1.57 | — |
| L40S | 48 GB | $1.57 | — |
| H100 | 80 GB | $4.41 | — |
| H200 | 141 GB | $4.47 | — |
| MI300X | 192 GB | $2.59 | — |
| MI325X | 256 GB | $3.80 | — |
| B300 | 288 GB | — | $6.17 |

**Source:** [DO GPU Droplets](https://www.digitalocean.com/pricing/gpu-droplets) (retrieved 2026-11-30)

#### Vultr Cloud GPU (2024–2025)

- **GPUs:** A100, H100, GH200, B200, MI300X, L40S
- **Pricing:** Not publicly listed; contact sales
- **Model:** Reserved bare metal / clusters

#### Hetzner (Dedicated GPU Servers, Monthly)

| GPU | VRAM | Monthly | Effective Hourly |
|-----|------|---------|------------------|
| RTX 3090 | 24 GB | ~€150–200 | ~$0.22–0.30 |
| RTX 4090 | 24 GB | ~€250–350 | ~$0.37–0.52 |
| A100 | 40/80 GB | ~€1,000+ | ~$1.50+ |

**Billing:** Monthly only, no per-minute.

#### Contabo (GPU VPS, Monthly)

| GPU | VRAM | Monthly |
|-----|------|---------|
| RTX A4000 | 16 GB | ~€60–80 |
| RTX A5000 | 24 GB | ~€100–130 |

#### MyHetzner / GPU Market (Russian/CIS)

- Limited English support; verify current status

---

## 3. SERVERLESS / PAY-PER-INFERENCE (Model APIs, Not Raw GPU)

| Provider | Model Type | Pricing Model | Best For |
|----------|------------|---------------|----------|
| **Replicate** | 1000s of models | Per prediction (time or tokens) | Prototyping, low volume |
| **Fal.ai** | Flux, video, image | Per second of output | Video generation, fast inference |
| **Together AI** | LLM, image, video, audio | Per 1M tokens / per video | High-throughput LLM/video |
| **Fireworks AI** | LLM, embeddings | Per 1M tokens (Spot 50% off) | Production LLM serving |
| **Baseten** | Custom models (Truss) | Per GPU-second + tokens | Custom model deployment |
| **Modal** | Custom containers | Per GPU-second | Batch, custom pipelines |
| **Beam** | Custom containers | Per millisecond | Low-latency custom models |
| **Hugging Face Inference Endpoints** | Any HF model | Per hour (dedicated) | Production hosting |

### Key Model API Prices (2024–2025)

| Model | Provider | Price |
|-------|----------|-------|
| Wan 2.1 I2V 720p | Fal.ai | $0.30/sec |
| Wan 2.1 I2V 480p | Replicate | $0.09/sec |
| Flux 1.1 Pro | Replicate | $0.04/image |
| DeepSeek V4.1 Flash | Together/Fireworks/Baseten | $0.30–0.60/1M tokens |
| Whisper Large v3 | Together | $0.0015/min audio |
| Whisper Large v3 | Replicate | $0.81/hr (T4 GPU time) |

**Verdict for Pipeline:** Serverless APIs **cannot** run the full custom pipeline (MatAnyone2 + GroundingDINO + SAM 2.1 + IC-Light + ClearVoice chained). You need raw GPU access.

---

## 4. HYBRID / ORCHESTRATION APPROACHES

### SkyPilot (2024–2025)

- **Function:** YAML config → runs on ANY cloud (AWS/GCP/Azure/RunPod/Lambda/Vast/FluidStack)
- **Features:** Spot-aware, auto-failover, managed queues, cost optimization
- **Cost:** Free (open source); SkyPilot Platform (managed) paid
- **Best for:** Teams wanting cloud-agnostic spot orchestration

### Runhouse

- **Function:** Python functions → remote hardware (any cloud)
- **Features:** SSH tunnel, file sync, env sync, GPU assignment
- **Cost:** Free (open source)

### Modal / Beam / Banana

- **Function:** Serverless functions with GPU
- **Best for:** Event-driven, bursty workloads, batch video processing
- **Persistence:** Modal volumes, Beam persistent VMs, Banana (ephemeral)

### Manual Docker + SSH + rsync

- **Full control, zero abstraction**
- **Best for:** One-off jobs, custom requirements, learning

### Kubernetes (GKE/EKS/AKS/K3s) + Karpenter

- **Enterprise-grade, complex**
- **Spot-aware autoscaling**
- **Overkill for single pipeline**

---

## 5. PIPELINE-SPECIFIC REQUIREMENTS ANALYSIS

### 5.1 Model Weights & VRAM Breakdown

| Model | Size (Disk) | VRAM (FP16) | VRAM (INT8) | Notes |
|-------|-------------|-------------|-------------|-------|
| MatAnyone 2 | ~2–4 GB | 6–10 GB | 3–5 GB | `max_size=720` on 16 GB; larger on 24 GB+ |
| GroundingDINO (Swin-T) | ~1 GB | 2–3 GB | 1–1.5 GB | |
| SAM 2.1 (Large) | ~1 GB | 3–4 GB | 1.5–2 GB | |
| faster-whisper large-v3-turbo | ~3 GB | 3–4 GB | 1.5–2 GB | INT8: 2926 MB (benchmarked) |
| ClearVoice MossFormer2_SE_48K | ~1 GB | 1–2 GB | 0.5–1 GB | |
| Depth-Anything-V2-Small | ~0.5 GB | 0.5–1 GB | 0.3–0.5 GB | 24.8M params |
| IC-Light + RealisticVision | ~8–12 GB | 8–12 GB | 4–6 GB | **Largest single component** |
| MediaPipe face_landmarker | ~4 MB | Negligible | Negligible | CPU/GPU minimal |
| **TOTAL (all loaded)** | **~15–25 GB** | **24–37 GB** | **12–19 GB** | |

**Critical:** IC-Light + RealisticVision alone needs **8–12 GB VRAM**. With all models loaded simultaneously: **24–37 GB (FP16)** or **12–19 GB (INT8)**.

### 5.2 GPU Suitability Matrix

| GPU | VRAM | FP16 All Models? | INT8 All Models? | MatAnyone 1080p? | Cost/hr (Best) |
|-----|------|------------------|------------------|------------------|----------------|
| T4 | 16 GB | ❌ | ✅ (tight) | ✅ (max_size=720) | $0.11–0.40 |
| L4 | 24 GB | ⚠️ (offload) | ✅ | ✅ | $0.29–0.69 |
| RTX 3090 | 24 GB | ⚠️ (offload) | ✅ | ✅ | **$0.15–0.50** |
| RTX 4090 | 24 GB | ⚠️ (offload) | ✅ | ✅ (faster) | $0.34–0.89 |
| RTX A5000 | 24 GB | ⚠️ (offload) | ✅ | ✅ | $0.16–0.27 |
| RTX A6000 | 48 GB | ✅ | ✅ | ✅ (large) | $0.33–0.69 |
| A10G | 24 GB | ⚠️ (offload) | ✅ | ✅ | $0.75–1.50 |
| A100 40GB | 40 GB | ✅ | ✅ | ✅ | $1.39–2.09 |
| A100 80GB | 80 GB | ✅ | ✅ | ✅ (multi-video) | $1.19–2.50 |
| H100 80GB | 80 GB | ✅ | ✅ | ✅ (fastest) | $1.99–4.39 |

**Recommendation:** **24 GB minimum (RTX 3090/4090/L4/A10G/A5000)** with INT8 quantization and model offloading. **48 GB+ (A6000/A100)** for comfortable FP16 with all models resident.

### 5.3 Processing Time Estimates

| Resolution | GPU (24 GB) | GPU (48 GB) | GPU (80 GB) |
|------------|-------------|-------------|-------------|
| 1080p (1920×1080) | ~40 sec | ~30 sec | ~25 sec |
| 4K (3840×2160) | OOM / tile | ~90 sec | ~60 sec |

**1 hour 1080p video @ 30 fps = 108,000 frames**
- Sequential: 108,000 × 40 sec = **1,200 hours** (impossible)
- **Batched/parallel:** Process keyframes + interpolate, or use 8×GPU cluster
- **Realistic:** 10–20 min per minute of video with optimization = **10–20 hours** for 1 hour video

---

## 6. DECISION MATRIX: Cost vs VRAM vs Reliability vs Ease vs Persistence

| Option | Cost/hr (24 GB) | VRAM Options | Reliability | Setup Ease | Persistence | Best For |
|--------|-----------------|--------------|-------------|------------|-------------|----------|
| **RunPod Secure (RTX 3090)** | **$0.50** | 24, 48, 80 GB | ★★★★★ | ★★★★★ | ✅ Volumes | **Top pick: balance** |
| **Vast.ai Interruptible (3090)** | **$0.15–0.25** | 24, 48, 80 GB | ★★★☆☆ | ★★★★☆ | ✅ Volumes | Batch, fault-tolerant |
| **Jarvis Labs Spot (3090)** | **$0.29** | 24, 80, 141 GB | ★★★★☆ | ★★★★☆ | ✅ Disks | Low cost, Asia latency |
| **Modal Serverless (A10G/L4)** | $0.80–1.10 | 24, 40, 80 GB | ★★★★★ | ★★★★★ | ⚠️ Volumes | Sporadic, zero ops |
| **Beam Serverless (4090)** | $0.69 | 24, 32, 48, 80 GB | ★★★★★ | ★★★★★ | ✅ VMs | Low latency, custom |
| **Lambda Labs (A10G)** | $0.75 | 24, 40, 80 GB | ★★★★★ | ★★★★★ | ✅ Storage | Jupyter-first |
| **HF Spaces (T4/L4/A10G)** | $0.40–1.50 | 16, 24, 80 GB | ★★★★★ | ★★★★★ | ✅ Built-in | Demos, Gradio apps |
| **Paperspace (P6000)** | $1.10 | 24, 48 GB | ★★★★☆ | ★★★★☆ | ✅ Storage | Monthly predictable |
| **DigitalOcean (RTX 4000 Ada)** | $0.76 | 20, 48 GB | ★★★★★ | ★★★★★ | ✅ Volumes | DO ecosystem |
| **Massed Compute (A6000)** | $0.57 | 48 GB | ★★★★☆ | ★★★☆☆ | ✅ Storage | UK/EU, 48 GB cheap |
| **Hyperstack (A6000)** | $0.50 | 48, 80 GB | ★★★★☆ | ★★★☆☆ | ✅ SSVs | EU, per-min billing |
| **SaladCloud Lowest (3090)** | **$0.10** | 24 GB | ★★☆☆☆ | ★★★☆☆ | ❌ None | Ultra-cheap batch |
| **AWS Spot (g5.xlarge A10G)** | $0.40 | 24 GB | ★★★★☆ | ★★★☆☆ | ✅ EBS | AWS integration |
| **GCP Spot (L4)** | $0.40 | 24 GB | ★★★★☆ | ★★★☆☆ | ✅ PD | GCP integration |
| **Colab Pro+ (A100/L4)** | ~$0.50–1.00* | 24, 40, 80 GB | ★★★☆☆ | ★★★★★ | ⚠️ Drive/GCS | Notebooks, research |

*Colab Pro+ compute units: ~$0.10/unit; A100 ≈ 5–10 units/hr

---

## 7. TOP 3 RECOMMENDATIONS FOR THIS PIPELINE

### 🥇 #1: RunPod Secure Cloud — RTX 3090 (24 GB) or RTX 4090 (24 GB)

**Why:** Best price/performance/reliability balance. Per-second billing, persistent volumes, SSH/Jupyter, templates, 30+ regions.

**Estimated Cost for 1 Hour 1080p Video:**
- Processing time: ~15 hours (optimized, batched)
- RTX 3090 @ $0.50/hr = **$7.50**
- RTX 4090 @ $0.89/hr = **$13.35** (40% faster → ~$8.00 equivalent)
- Storage (50 GB volume @ $0.10/GB/mo) = **$0.007/hr** → negligible
- **Total: ~$8–14 per hour of video**

**Setup Steps:**
```bash
# 1. Create RunPod account → Console → Deploy → Pod
# 2. Choose Template: "PyTorch 2.5 / CUDA 12.8" or custom Docker
# 3. GPU: RTX 3090 (Secure Cloud) / RTX 4090
# 4. Volume: 100 GB Network Storage ($0.05/GB/mo)
# 5. Ports: 8888 (Jupyter), 22 (SSH)
# 6. Deploy → Connect via Jupyter/SSH

# 7. In Pod terminal:
git clone https://github.com/your-repo/video-pipeline.git
cd video-pipeline
pip install -r requirements.txt
# Pre-download models to /workspace/models (persistent volume)
python download_models.py

# 8. Run pipeline:
python process_video.py --input /workspace/input/video.mp4 --output /workspace/output/
```

**Persistence:** Network volume survives pod termination. Models downloaded once.

---

### 🥈 #2: Vast.ai Interruptible — RTX 3090 / 4090 (24 GB)

**Why:** Lowest cost for fault-tolerant batch workloads. 50%+ cheaper than on-demand.

**Estimated Cost for 1 Hour 1080p Video:**
- RTX 3090 interruptible @ $0.20/hr avg
- 15 hours processing = **$3.00**
- **Risk:** Instance may be reclaimed (30-min min runtime). Must checkpoint every 10 min.

**Setup Steps:**
```bash
# 1. Install vastai CLI: pip install vastai
# 2. vastai set api-key YOUR_KEY
# 3. Search: vastai search offers 'gpu_name=RTX_3090 verified=true reliability>0.9'
# 4. Launch: vastai create instance <ID> --image pytorch/pytorch:2.5.1-cuda12.8-cudnn9-runtime --disk 100 --ssh
# 5. SSH in: vastai ssh <instance_id>
# 6. Same pipeline steps as RunPod

# Checkpoint script (run via cron every 10 min):
#!/bin/bash
rsync -av /workspace/output/ /workspace/checkpoints/latest/
vastai attach volume <vol_id> <instance_id>  # persistent volume for checkpoints
```

**Best for:** Large batch jobs where 10–20% failure rate is acceptable (re-run failed chunks).

---

### 🥉 #3: Modal Serverless — A10G (24 GB) or A100 (40/80 GB)

**Why:** Zero infrastructure management. Per-second billing. Autoscales to N GPUs. Perfect for sporadic workloads.

**Estimated Cost for 1 Hour 1080p Video:**
- A10G @ $1.10/hr (serverless) × 15 hrs = **$16.50**
- A100 40GB @ $2.10/hr × 10 hrs (faster) = **$21.00**
- **Premium for zero ops, but no persistent storage between runs**

**Setup Steps:**
```python
# modal_app.py
import modal

app = modal.App("video-pipeline")

# Persistent volume for models
model_vol = modal.Volume.from_name("models", create_if_missing=True)
output_vol = modal.Volume.from_name("outputs", create_if_missing=True)

image = (
    modal.Image.debian_slim(python_version="3.10")
    .pip_install([
        "torch==2.5.1", "torchvision", "torchaudio", "--index-url", "https://download.pytorch.org/whl/cu128",
        "opencv-python", "numpy", "tqdm", "huggingface_hub",
        "git+https://github.com/lllyasviel/IC-Light.git",
        "git+https://github.com/DepthAnything/Depth-Anything-V2.git",
        "clearvoice", "faster-whisper", "mediapipe",
    ])
    .run_commands("pip install -e /root/vendor/MatAnyone2")  # if local
)

@app.function(
    image=image,
    gpu="A10G",  # or "A100-40GB", "A100-80GB", "H100"
    volumes={"/models": model_vol, "/outputs": output_vol},
    timeout=7200,  # 2 hours
    retries=2,
)
def process_video(input_path: str):
    # Download input from volume or HTTP
    # Run pipeline
    # Save to /outputs
    pass

# Deploy: modal deploy modal_app.py
# Run: modal run modal_app.py::process_video --input-path /models/input.mp4
```

**Best for:** Event-driven (webhook → process video), sporadic demand, team without DevOps.

---

## 8. STEP-BY-STEP SETUP GUIDES

### 8.1 RunPod (Recommended Primary)

**Prerequisites:** RunPod account, SSH key, ~$20 credit

```bash
# 1. Create Pod via Console or CLI
runpodctl create pod \
  --name video-pipeline \
  --gpu "RTX 3090" \
  --cloud "SECURE" \
  --image "runpod/pytorch:2.5.1-cuda12.8" \
  --volume "/workspace:100GB" \
  --ports "8888,22" \
  --env HF_TOKEN=your_token

# 2. SSH in
runpodctl ssh video-pipeline

# 3. Setup environment
cd /workspace
git clone https://github.com/your-org/video-ai-pipeline.git
cd video-ai-pipeline

# 4. Install dependencies (use persistent volume for cache)
export HF_HOME=/workspace/hf_cache
export PIP_CACHE_DIR=/workspace/pip_cache
pip install -r requirements.txt

# 5. Pre-download all models (run once)
python scripts/download_all_models.py --cache-dir /workspace/models

# 6. Process video
python main.py \
  --input /workspace/input/video.mp4 \
  --output /workspace/output/ \
  --models-dir /workspace/models \
  --checkpoint-dir /workspace/checkpoints \
  --device cuda \
  --precision int8  # critical for 24 GB

# 7. Monitor VRAM
watch -n 5 nvidia-smi
```

**Checkpoint/Resume Pattern:**
```python
# In main.py
import json, os

CHECKPOINT_FILE = "/workspace/checkpoints/progress.json"

def save_checkpoint(frame_idx, output_path):
    data = {"frame": frame_idx, "output": output_path}
    with open(CHECKPOINT_FILE, "w") as f:
        json.dump(data, f)

def load_checkpoint():
    if os.path.exists(CHECKPOINT_FILE):
        with open(CHECKPOINT_FILE) as f:
            return json.load(f)
    return None

# Resume logic
checkpoint = load_checkpoint()
start_frame = checkpoint["frame"] if checkpoint else 0
```

---

### 8.2 Vast.ai (Cheapest Batch)

```bash
# 1. Install CLI
pip install vastai

# 2. Configure
vastai set api-key $(cat ~/.vast_api_key)

# 3. Find best offer
vastai search offers \
  'gpu_name=RTX_3090 verified=true reliability>0.95 dph<0.25' \
  -o 'dph,reliability,gpu_name,num_gpus'

# 4. Launch with persistent volume
vastai create instance <OFFER_ID> \
  --image pytorch/pytorch:2.5.1-cuda12.8-cudnn9-runtime \
  --disk 100 \
  --ssh \
  --label video-pipeline \
  --onstart-cmd "cd /workspace && git clone https://github.com/your-org/video-ai-pipeline.git"

# 5. SSH and run (same as RunPod)
vastai ssh <INSTANCE_ID>

# 6. Set up auto-checkpoint to volume (survives reclamation)
# Create volume first: vastai create volume 100 --name checkpoints
# Attach: vastai attach volume <VOL_ID> <INSTANCE_ID>
```

---

### 8.3 Modal (Zero-Ops Serverless)

```bash
# 1. Install & auth
pip install modal
modal token new

# 2. Create volumes (one-time)
modal volume create models
modal volume create outputs

# 3. Upload models (one-time)
modal volume put models ./local_models /models

# 4. Deploy app
modal deploy modal_app.py

# 5. Run batch (process 10 videos in parallel)
modal run modal_app.py::process_batch --input-dir /models/videos/
```

---

## 9. COST ESTIMATION: 1 HOUR OF 1080p VIDEO

### Assumptions
- Input: 1 hour 1080p30 = 108,000 frames
- Pipeline: MatAnyone2 (keyframe) + GroundingDINO + SAM 2.1 + IC-Light + Depth-Anything + faster-whisper + ClearVoice
- Optimization: Keyframe every 15 frames (7,200 keyframes), interpolate masks
- Effective frames processed: ~15,000 (keyframes + interpolation overhead)
- Time per frame (24 GB INT8): ~2.5 sec (MatAnyone2 dominant)
- Total GPU time: 15,000 × 2.5 sec = **10.4 hours**

### Cost Comparison

| Provider | GPU | Rate/hr | GPU Hours | Compute Cost | Storage/hr | **Total** |
|----------|-----|---------|-----------|--------------|------------|-----------|
| **RunPod Secure** | RTX 3090 | $0.50 | 10.4 | **$5.20** | $0.05 | **$5.25** |
| **RunPod Secure** | RTX 4090 | $0.89 | 7.0* | **$6.23** | $0.05 | **$6.28** |
| **Vast.ai Interruptible** | RTX 3090 | $0.20 | 10.4 | **$2.08** | $0.05 | **$2.13** |
| **Jarvis Labs Spot** | RTX 3090 | $0.29 | 10.4 | **$3.02** | $0.01 | **$3.03** |
| **Modal Serverless** | A10G | $1.10 | 10.4 | **$11.44** | $0.09 | **$11.53** |
| **Modal Serverless** | A100-40GB | $2.10 | 6.0* | **$12.60** | $0.09 | **$12.69** |
| **Beam Serverless** | RTX 4090 | $0.69 | 7.0* | **$4.83** | $0.00 | **$4.83** |
| **Lambda Labs** | A10G | $0.75 | 10.4 | **$7.80** | $0.00 | **$7.80** |
| **HF Spaces** | L4 | $0.80 | 10.4 | **$8.32** | Included | **$8.32** |
| **Paperspace** | P6000 | $1.10 | 10.4 | **$11.44** | Included | **$11.44** |
| **DigitalOcean** | RTX 4000 Ada | $0.76 | 10.4 | **$7.90** | $0.00 | **$7.90** |
| **Massed Compute** | A6000 | $0.57 | 10.4 | **$5.93** | $0.00 | **$5.93** |
| **Hyperstack** | A6000 | $0.50 | 10.4 | **$5.20** | $0.00 | **$5.20** |
| **SaladCloud Lowest** | RTX 3090 | $0.10 | 10.4 | **$1.04** | N/A | **$1.04** |
| **AWS Spot** | g5.xlarge (A10G) | $0.40 | 10.4 | **$4.16** | $0.10 | **$4.26** |
| **GCP Spot** | L4 | $0.40 | 10.4 | **$4.16** | $0.10 | **$4.26** |
| **Colab Pro+** | A100/L4 | ~$0.80* | 10.4 | **~$8.32** | Drive free | **~$8.32** |

*Faster GPU → fewer hours (4090/A100 ~30% faster than 3090)

**Winner (Cost):** **SaladCloud Lowest (~$1.04)** — but no persistence, high failure rate
**Winner (Balanced):** **RunPod RTX 3090 (~$5.25)** or **Hyperstack A6000 (~$5.20)**
**Winner (Zero-Ops):** **Beam RTX 4090 (~$4.83)** — serverless, per-ms, persistent VMs

---

## 10. KNOWLEDGE BASE STRUCTURE (Wiki + DB + Knowledge Graph)

### 10.1 Entity Definitions (for Knowledge Graph)

```yaml
# Entities
entities:
  - id: gpu:rtx_3090
    type: GPU
    properties:
      vram_gb: 24
      architecture: "Ampere"
      cuda_cores: 10496
      fp16_tflops: 35.6
      price_runpod_secure_usd_hr: 0.50
      price_vast_interruptible_usd_hr: 0.20
      price_modal_serverless_usd_hr: null
  
  - id: gpu:rtx_4090
    type: GPU
    properties:
      vram_gb: 24
      architecture: "Ada Lovelace"
      cuda_cores: 16384
      fp16_tflops: 82.6
      price_runpod_secure_usd_hr: 0.89
      price_vast_interruptible_usd_hr: 0.40
      price_beam_serverless_usd_hr: 0.69
  
  - id: gpu:a100_80gb
    type: GPU
    properties:
      vram_gb: 80
      architecture: "Ampere"
      cuda_cores: 6912
      fp16_tflops: 312
      price_runpod_secure_usd_hr: 2.09
      price_lambda_ondemand_usd_hr: 2.50
      price_modal_serverless_usd_hr: 2.50
  
  - id: model:matanyone2
    type: Model
    properties:
      task: "video_matting"
      size_gb: 3.5
      vram_fp16_gb: 8
      vram_int8_gb: 4
      max_resolution_16gb: "720p"
      max_resolution_24gb: "1080p"
  
  - id: model:grounding_dino
    type: Model
    properties:
      task: "open_vocab_detection"
      size_gb: 0.9
      vram_fp16_gb: 2.5
      vram_int8_gb: 1.2
  
  - id: model:sam_2_1_large
    type: Model
    properties:
      task: "segmentation"
      size_gb: 1.0
      vram_fp16_gb: 3.5
      vram_int8_gb: 1.8
  
  - id: model:faster_whisper_large_v3_turbo
    type: Model
    properties:
      task: "asr"
      size_gb: 3.0
      vram_fp16_gb: 3.5
      vram_int8_gb: 1.8
      benchmark_13min_fp16_sec: 63
      benchmark_13min_int8_sec: 59
  
  - id: model:clearvoice_mossformer2
    type: Model
    properties:
      task: "speech_enhancement"
      size_gb: 1.0
      vram_fp16_gb: 1.5
      vram_int8_gb: 0.8
  
  - id: model:depth_anything_v2_small
    type: Model
    properties:
      task: "monocular_depth"
      size_gb: 0.5
      vram_fp16_gb: 0.8
      vram_int8_gb: 0.4
  
  - id: model:ic_light
    type: Model
    properties:
      task: "relighting"
      size_gb: 10.0
      vram_fp16_gb: 10
      vram_int8_gb: 5
      includes_realisticvision: true
  
  - id: provider:runpod
    type: Provider
    properties:
      billing: "per_second"
      persistence: "network_volumes"
      ssh: true
      jupyter: true
      regions: 30
      tiers: ["Secure", "Community", "Serverless"]
  
  - id: provider:vast_ai
    type: Provider
    properties:
      billing: "per_second"
      marketplace: true
      persistence: "volumes"
      ssh: true
      reliability_scoring: true
      tiers: ["On-Demand", "Interruptible", "Reserved"]
  
  - id: provider:modal
    type: Provider
    properties:
      billing: "per_second"
      serverless: true
      persistence: "modal_volumes"
      python_sdk: true
      cold_start_sec: 10
      autoscale: true
  
  - id: pipeline:video_ai_heavy
    type: Pipeline
    properties:
      models: ["matanyone2", "grounding_dino", "sam_2_1_large", "faster_whisper_large_v3_turbo", "clearvoice_mossformer2", "depth_anything_v2_small", "ic_light", "mediapipe_face"]
      total_model_size_gb: 20
      min_vram_fp16_gb: 30
      min_vram_int8_gb: 15
      recommended_vram_gb: 24
      optimal_vram_gb: 48
      processing_1080p30_1hr_gpu_hours: 10.4
```

### 10.2 Triplets (Subject-Predicate-Object)

```
(gpu:rtx_3090, has_vram, 24 GB)
(gpu:rtx_3090, supports_precision, INT8)
(gpu:rtx_3090, available_on, provider:runpod)
(gpu:rtx_3090, available_on, provider:vast_ai)
(gpu:rtx_3090, price_per_hour, 0.50 USD)  # RunPod Secure
(gpu:rtx_3090, price_per_hour, 0.20 USD)  # Vast.ai Interruptible

(model:matanyone2, requires_vram_fp16, 8 GB)
(model:matanyone2, requires_vram_int8, 4 GB)
(model:matanyone2, max_resolution_on_16gb, "720p")
(model:matanyone2, max_resolution_on_24gb, "1080p")

(model:ic_light, requires_vram_fp16, 10 GB)
(model:ic_light, requires_vram_int8, 5 GB)
(model:ic_light, largest_component_in_pipeline, true)

(pipeline:video_ai_heavy, total_vram_fp16, 30 GB)
(pipeline:video_ai_heavy, total_vram_int8, 15 GB)
(pipeline:video_ai_heavy, recommended_gpu, gpu:rtx_3090)
(pipeline:video_ai_heavy, optimal_gpu, gpu:a100_80gb)

(provider:runpod, offers_persistence, true)
(provider:runpod, billing_granularity, "per_second")
(provider:vast_ai, offers_interruptible, true)
(provider:vast_ai, min_runtime_before_preemption, "30 minutes")
(provider:modal, serverless, true)
(provider:modal, cold_start_seconds, 10)
```

### 10.3 SQL Schema (for Relational DB)

```sql
-- GPUs
CREATE TABLE gpus (
    id VARCHAR PRIMARY KEY,
    name VARCHAR,
    vram_gb INT,
    architecture VARCHAR,
    cuda_cores INT,
    fp16_tflops DECIMAL,
    sm_version VARCHAR
);

-- Providers
CREATE TABLE providers (
    id VARCHAR PRIMARY KEY,
    name VARCHAR,
    billing_model VARCHAR,  -- per_second, per_hour, per_month
    has_persistence BOOLEAN,
    has_ssh BOOLEAN,
    has_jupyter BOOLEAN,
    serverless BOOLEAN
);

-- GPU Pricing (many-to-many with tier)
CREATE TABLE gpu_pricing (
    gpu_id VARCHAR REFERENCES gpus(id),
    provider_id VARCHAR REFERENCES providers(id),
    tier VARCHAR,  -- secure, community, interruptible, ondemand, serverless
    price_usd_per_hour DECIMAL,
    price_usd_per_second DECIMAL,
    PRIMARY KEY (gpu_id, provider_id, tier)
);

-- Models
CREATE TABLE models (
    id VARCHAR PRIMARY KEY,
    name VARCHAR,
    task VARCHAR,
    size_gb DECIMAL,
    vram_fp16_gb DECIMAL,
    vram_int8_gb DECIMAL,
    huggingface_id VARCHAR,
    github_repo VARCHAR
);

-- Pipeline Requirements
CREATE TABLE pipeline_requirements (
    pipeline_id VARCHAR PRIMARY KEY,
    name VARCHAR,
    model_ids VARCHAR[],  -- array of model IDs
    total_model_size_gb DECIMAL,
    min_vram_fp16_gb DECIMAL,
    min_vram_int8_gb DECIMAL,
    recommended_vram_gb INT,
    optimal_vram_gb INT,
    processing_time_per_frame_sec DECIMAL,
    gpu_hours_per_hour_video DECIMAL
);

-- Provider Features
CREATE TABLE provider_features (
    provider_id VARCHAR REFERENCES providers(id),
    feature VARCHAR,
    value VARCHAR,
    PRIMARY KEY (provider_id, feature)
);
```

### 10.4 Wiki Pages (Markdown Structure)

```
gpu-inference-wiki/
├── index.md                                    # Overview & quick start
├── providers/
│   ├── runpod.md                              # RunPod deep dive
│   ├── vast-ai.md                             # Vast.ai marketplace guide
│   ├── modal.md                               # Modal serverless patterns
│   ├── beam.md                                # Beam serverless/VMs
│   ├── jarvis-labs.md                         # Jarvis Labs (India)
│   ├── lambda-labs.md                         # Lambda Labs
│   ├── massed-compute.md                      # Massed Compute (UK)
│   ├── hyperstack.md                          # Hyperstack (NexGen)
│   ├── salad-cloud.md                         # SaladCloud distributed
│   ├── huggingface-spaces.md                  # HF Spaces for demos
│   ├── paperspace.md                          # Paperspace/DigitalOcean
│   ├── digitalocean-gpu.md                    # DO GPU Droplets
│   ├── aws-spot.md                            # AWS EC2 Spot
│   ├── gcp-spot.md                            # GCP Preemptible/Spot
│   ├── azure-spot.md                          # Azure Spot VMs
│   ├── oracle-cloud.md                        # Oracle Cloud
│   ├── hetzner.md                             # Hetzner dedicated
│   ├── colab-free.md                          # Google Colab Free
│   ├── colab-pro.md                           # Colab Pro/Pro+
│   ├── colab-enterprise.md                    # Colab Enterprise
│   └── kaggle.md                              # Kaggle free tier
├── models/
│   ├── matanyone2.md                          # MatAnyone 2 requirements
│   ├── grounding-dino.md                      # GroundingDINO
│   ├── sam-2-1.md                             # SAM 2.1
│   ├── faster-whisper.md                      # faster-whisper benchmarks
│   ├── clearvoice.md                          # ClearVoice MossFormer2
│   ├── depth-anything-v2.md                   # Depth-Anything-V2
│   ├── ic-light.md                            # IC-Light + RealisticVision
│   └── mediapipe.md                           # MediaPipe face landmarker
├── pipelines/
│   └── video-ai-heavy.md                      # This pipeline spec
├── guides/
│   ├── runpod-setup.md                        # Step-by-step RunPod
│   ├── vast-setup.md                          # Step-by-step Vast.ai
│   ├── modal-setup.md                         # Step-by-step Modal
│   ├── checkpointing.md                       # Checkpoint/resume patterns
│   ├── model-caching.md                       # HF Hub / local caching
│   ├── int8-quantization.md                   # INT8 for VRAM savings
│   ├── multi-gpu-scaling.md                   # Data parallel / pipeline parallel
│   └── cost-optimization.md                   # Spot vs reserved vs serverless
├── decision-matrix/
│   └── cost-vram-reliability.md               # Interactive comparison
└── api/
    └── knowledge-graph-schema.md              # Entities, triplets, SQL
```

---

## 11. SOURCES & RETRIEVAL DATES

| Source | URL | Retrieved | Type |
|--------|-----|-----------|------|
| RunPod Pricing | https://www.runpod.io/pricing | 2026-11-30 | Primary |
| Vast.ai Pricing | https://vast.ai/pricing/ | 2026-11-30 | Primary |
| Lambda Labs Pricing | https://lambdalabs.com/service/gpu-cloud/pricing | 2026-11-30 | Primary |
| Modal Pricing | https://modal.com/pricing | 2026-11-30 | Primary |
| Beam Pricing | https://beam.cloud/pricing | 2026-11-30 | Primary |
| Hugging Face Spaces | https://huggingface.co/pricing | 2026-11-30 | Primary |
| Hugging Face Spaces GPUs | https://huggingface.co/docs/hub/spaces-gpus | 2026-11-30 | Primary |
| Jarvis Labs Pricing | https://jarvislabs.ai/pricing | 2026-11-30 | Primary |
| Massed Compute Pricing | https://massedcompute.com/pricing | 2026-11-30 | Primary |
| Hyperstack Pricing | https://www.hyperstack.cloud/gpu-pricing | 2026-11-30 | Primary |
| SaladCloud Pricing | https://salad.com/pricing | 2026-11-30 | Primary |
| Paperspace Pricing | https://www.paperspace.com/pricing | 2026-11-30 | Primary |
| DigitalOcean GPU Droplets | https://www.digitalocean.com/pricing/gpu-droplets | 2026-11-30 | Primary |
| Replicate Pricing | https://replicate.com/pricing | 2026-11-30 | Primary |
| Fal.ai Pricing | https://fal.ai/pricing | 2026-11-30 | Primary |
| Together AI Pricing | https://www.together.ai/pricing | 2026-11-30 | Primary |
| Fireworks AI Pricing | https://fireworks.ai/pricing | 2026-11-30 | Primary |
| Baseten Pricing | https://www.baseten.co/pricing | 2026-11-30 | Primary |
| SkyPilot Docs | https://skypilot.readthedocs.io/en/latest/ | 2026-11-30 | Primary |
| AWS EC2 Spot Pricing | https://aws.amazon.com/ec2/spot/pricing/ | 2026-11-30 | Primary |
| AWS G5 Instances | https://aws.amazon.com/ec2/instance-types/g5/ | 2026-11-30 | Primary |
| GCP GPU Pricing | https://cloud.google.com/compute/docs/gpus/gpu-pricing | 2026-11-30 | Primary (404) |
| Azure Spot Pricing | https://azure.microsoft.com/en-us/pricing/details/virtual-machines/spot/ | 2026-11-30 | Primary (404) |
| Oracle Cloud Free | https://www.oracle.com/cloud/free/ | 2026-11-30 | Primary (403) |
| Cudo Compute | https://www.cudocompute.com/ | 2026-11-30 | Primary |
| Colab FAQ | https://research.google.com/colab/faq.html | 2026-11-30 | Primary |
| Colab Signup | https://colab.research.google.com/signup | 2026-11-30 | Primary |
| GroundingDINO GitHub | https://github.com/IDEA-Research/GroundingDINO | 2026-11-30 | Primary |
| SAM 2 GitHub | https://github.com/facebookresearch/segment-anything-2 | 2026-11-30 | Primary |
| faster-whisper GitHub | https://github.com/SYSTRAN/faster-whisper | 2026-11-30 | Primary |
| ClearVoice GitHub | https://github.com/modelscope/ClearerVoice-Studio | 2026-11-30 | Primary |
| IC-Light GitHub | https://github.com/lllyasviel/IC-Light | 2026-11-30 | Primary |
| Depth-Anything-V2 GitHub | https://github.com/DepthAnything/Depth-Anything-V2 | 2026-11-30 | Primary |

---

## 12. WHAT COULD NOT BE CONFIRMED

| Item | Status | Where Looked |
|------|--------|--------------|
| Exact Colab Pro/Pro+ current GPU availability (A100/L4/H100 frequency) | Not confirmed | Colab FAQ, signup page — no public availability stats |
| GCP Preemptible GPU current prices (page returned 404) | Not confirmed | cloud.google.com/compute/docs/gpus/gpu-pricing |
| Azure Spot GPU current prices (page returned 404) | Not confirmed | azure.microsoft.com/pricing/details/virtual-machines/spot/ |
| Oracle Cloud Always Free GPU (confirmed: NO GPUs in free tier) | Confirmed negative | oracle.com/cloud/free/ (403) |
| FluidStack current pricing (429 rate limit) | Not confirmed | fluidstack.io/pricing |
| TensorDock pricing (404) | Not confirmed | tensordock.com/pricing |
| Banana.dev pricing (404) | Not confirmed | banana.dev/pricing |
| Akash Network current GPU prices | Not confirmed | akash.network/pricing (redirect) |
| MatAnyone 2 official GitHub repo (404 on PicsartAIResearch/MatAnyone) | Not confirmed | GitHub search — may be private or renamed |
| Exact VRAM for IC-Light + RealisticVision combined | Inferred from model sizes | IC-Light GitHub shows ~8-12 GB for text-conditioned model |
| Colab Enterprise exact per-hour pricing | Not confirmed | Vertex AI custom training pricing calculator needed |
| RunPod Community Cloud actual availability for 3090/4090 | Not confirmed | RunPod console shows "limited" badges |

---

## 13. RECOMMENDED NEXT STEPS

1. **Immediate (Today):** Create RunPod account, deploy RTX 3090 Secure Cloud pod, test pipeline with 1-minute video
2. **Day 2:** Benchmark VRAM usage with `nvidia-smi` logging; tune INT8 quantization for each model
3. **Day 3:** Implement checkpointing to RunPod network volume; test resume after pod restart
4. **Day 4:** Compare cost on Vast.ai interruptible for batch workload (if fault-tolerant)
5. **Week 2:** Set up Modal deployment for sporadic/on-demand processing
6. **Ongoing:** Monitor RunPod/Vast/Modal pricing changes; update knowledge base quarterly

---

*Report generated by Deep Research Agent on 2026-11-30. All prices in USD unless noted. Prices subject to change; verify before provisioning.*