# RunPod Setup Guide for Video AI Pipeline

**Target:** RTX 3090 (24 GB) Secure Cloud — **$0.50/hr**  
**Estimated Cost:** ~$5.25 per hour of 1080p video  
**Time to Deploy:** ~5 minutes

## Prerequisites

- RunPod account ([signup](https://www.runpod.io/))
- SSH key pair (`ssh-keygen -t ed25519`)
- ~$20 credit for testing
- GitHub repo with pipeline code

---

## Step 1: Create Network Volume (Persistent Storage)

```bash
# Via Console: Storage → Create Volume
# Name: video-pipeline-storage
# Size: 100 GB (adjust as needed)
# Type: Network Storage (Standard) — $0.05/GB/mo = $5/mo
# Region: Same as your pod (e.g., US-EAST-1)
```

**Mount Points:**
- `/workspace/models` — Model weights (~20 GB)
- `/workspace/checkpoints` — Resume checkpoints
- `/workspace/input` — Input videos
- `/workspace/output` — Processed output

---

## Step 2: Deploy Pod

### Option A: Via Console (GUI)

1. **Console → Pods → Deploy**
2. **Template:** `PyTorch 2.5.1 / CUDA 12.8` (or latest)
3. **GPU:** `RTX 3090` (Secure Cloud)
4. **Volume:** Attach `video-pipeline-storage` → Mount at `/workspace`
5. **Ports:** `8888` (Jupyter), `22` (SSH)
6. **Env Vars:**
   ```
   HF_TOKEN=your_huggingface_token
   WANDB_API_KEY=your_wandb_key  # optional
   ```
6. **Deploy** → Wait ~30-60 sec for "Running"

### Option B: Via CLI (Scriptable)

```bash
# Install CLI
pip install runpodctl

# Configure
runpodctl config set api_key YOUR_API_KEY

# Get volume ID (from console or API)
VOLUME_ID="vol_xxxxxxxx"

# Deploy
runpodctl create pod \
  --name video-pipeline \
  --gpu "RTX 3090" \
  --cloud "SECURE" \
  --image "runpod/pytorch:2.5.1-cuda12.8" \
  --volume "${VOLUME_ID}:/workspace" \
  --ports "8888,22" \
  --env HF_TOKEN=your_huggingface_token \
  --env WANDB_API_KEY=your_wandb_key
```

---

## Step 3: Connect & Initialize

### SSH (Recommended for Long Jobs)

```bash
# Get SSH command
runpodctl ssh video-pipeline --dry-run
# Copy the ssh command, e.g.:
ssh root@123.45.67.89 -p 12345 -i ~/.ssh/id_ed25519

# Or use runpodctl directly
runpodctl ssh video-pipeline
```

### Jupyter (For Interactive Debugging)

1. Console → Pod → Connect → Jupyter
2. Token from pod logs or Console → Pod → Logs
3. Navigate to `/workspace`

---

## Step 4: Environment Setup

```bash
# In pod terminal (SSH or Jupyter terminal)
cd /workspace

# Verify GPU
nvidia-smi
# Should show RTX 3090, 24GB VRAM

# Set cache directories to persistent volume
export HF_HOME=/workspace/hf_cache
export PIP_CACHE_DIR=/workspace/pip_cache
export TORCH_HOME=/workspace/torch_cache
mkdir -p $HF_HOME $PIP_CACHE_DIR $TORCH_HOME

# Clone pipeline repo
git clone https://github.com/your-org/video-ai-pipeline.git
cd video-ai-pipeline

# Install dependencies
pip install -r requirements.txt

# Verify PyTorch CUDA
python -c "import torch; print(torch.version.cuda); print(torch.cuda.get_device_name(0))"
# Should print: 12.8 and NVIDIA GeForce RTX 3090
```

---

## Step 5: Pre-download Models (One-Time)

Create `scripts/download_models.py`:

```python
#!/usr/bin/env python3
"""Pre-download all model weights to persistent volume."""

import os
from huggingface_hub import snapshot_download
from pathlib import Path

MODELS_DIR = Path("/workspace/models")
MODELS_DIR.mkdir(parents=True, exist_ok=True)

MODELS = {
    "matanyone2": "PicsartAIResearch/MatAnyone2",
    "grounding_dino": "ShilongLiu/GroundingDINO",
    "sam2": "facebook/sam2-hiera-large",
    "faster_whisper": "Systran/faster-whisper-large-v3-turbo",
    "clearvoice": "alibabasglab/ClearVoice",
    "depth_anything_v2": "depth-anything/Depth-Anything-V2-Small",
    "ic_light": "lllyasviel/IC-Light",
}

def download_all():
    for name, repo_id in MODELS.items():
        local_dir = MODELS_DIR / name
        if local_dir.exists() and any(local_dir.iterdir()):
            print(f"✓ {name} already exists")
            continue
        print(f"⬇ Downloading {name} from {repo_id}...")
        snapshot_download(
            repo_id=repo_id,
            local_dir=local_dir,
            local_dir_use_symlinks=False,
            resume_download=True,
        )
        print(f"✓ {name} done")

if __name__ == "__main__":
    download_all()
```

```bash
# Run once (takes 5-15 min depending on connection)
python scripts/download_models.py

# Verify
du -sh /workspace/models/*
# Should show ~20 GB total
```

---

## Step 6: Pipeline Configuration

Create `config/runpod.yaml`:

```yaml
# Pipeline config for RunPod RTX 3090 24GB
device: "cuda"
precision: "int8"  # Critical for 24GB VRAM

models_dir: "/workspace/models"
checkpoint_dir: "/workspace/checkpoints"
input_dir: "/workspace/input"
output_dir: "/workspace/output"

matanyone2:
  model_path: "/workspace/models/matanyone2/matanyone2.pth"
  encoder_path: "/workspace/models/matanyone2/matanyone2_encoder.pth"
  max_size: 1080  # 1080p on 24GB with INT8
  keyframe_interval: 15
  precision: "int8"

grounding_dino:
  config: "/workspace/models/grounding_dino/groundingdino/config/GroundingDINO_SwinT_OGC.py"
  weights: "/workspace/models/grounding_dino/groundingdino_swint_ogc.pth"
  box_threshold: 0.35
  text_threshold: 0.25
  precision: "int8"

sam2:
  checkpoint: "/workspace/models/sam2/sam2.1_hiera_large.pt"
  config: "configs/sam2.1/sam2.1_hiera_l.yaml"
  precision: "int8"

faster_whisper:
  model: "/workspace/models/faster_whisper"
  compute_type: "int8_float16"  # Best balance
  batch_size: 8
  beam_size: 5

clearvoice:
  model_dir: "/workspace/models/clearvoice"
  task: "enhancement"
  precision: "int8"

depth_anything_v2:
  encoder: "vits"
  checkpoint: "/workspace/models/depth_anything_v2/depth_anything_v2_vits.pth"
  precision: "int8"

ic_light:
  model_dir: "/workspace/models/ic_light"
  bg_model: true  # background-conditioned
  precision: "int8"

mediapipe:
  model: "face_landmarker.task"
```

---

## Step 7: Run Pipeline

### Basic Run

```bash
# Put input video in /workspace/input/
cp /path/to/video.mp4 /workspace/input/video.mp4

# Run
python main.py \
  --config config/runpod.yaml \
  --input /workspace/input/video.mp4 \
  --output /workspace/output/video_matted.mp4
```

### With Checkpointing (Production)

```bash
# main.py should implement checkpointing every 10 minutes
# See guides/checkpointing.md for pattern

# Run with resume capability
python main.py \
  --config config/runpod.yaml \
  --input /workspace/input/video.mp4 \
  --output /workspace/output/video_matted.mp4 \
  --resume  # Auto-resume from latest checkpoint
```

### Monitor VRAM

```bash
# In separate terminal
watch -n 5 nvidia-smi

# Or in Python
import torch
print(f"Allocated: {torch.cuda.memory_allocated()/1e9:.2f} GB")
print(f"Reserved: {torch.cuda.memory_reserved()/1e9:.2f} GB")
```

---

## Step 8: Retrieve Results

### Download via SCP

```bash
# From local machine
scp -P 12345 -i ~/.ssh/id_ed25519 root@123.45.67.89:/workspace/output/video_matted.mp4 ./output/
```

### Or Sync to Cloud Storage

```bash
# In pod: install gcloud/awscli
pip install google-cloud-storage

# Upload to GCS
gsutil -m cp -r /workspace/output/* gs://your-bucket/video-pipeline/output/
```

---

## Step 9: Cleanup (Cost Control)

```bash
# Stop pod (keeps volume, stops billing)
runpodctl stop pod video-pipeline

# Resume later
runpodctl start pod video-pipeline

# Terminate pod (keeps volume)
runpodctl terminate pod video-pipeline

# Delete volume (PERMANENT - deletes all models/checkpoints!)
# runpodctl delete volume $VOLUME_ID
```

---

## Troubleshooting

| Issue | Solution |
|-------|----------|
| Pod stuck "SCHEDULED" | No GPU capacity in region → try different region |
| "DOWNLOADING" > 5 min | Large container → use smaller base image or pre-built template |
| OOM Error | Enable INT8, reduce `max_size`, offload models sequentially |
| Slow HF downloads | Use `hf_transfer`: `pip install hf_transfer; export HF_HUB_ENABLE_HF_TRANSFER=1` |
| SSH timeout | Check port in Console → Pod → Connect; ensure SSH key added |
| Volume not mounted | Check Console → Pod → Volumes; re-attach if needed |

---

## Cost Tracking

```bash
# Real-time cost estimate
# RTX 3090 Secure: $0.50/hr = $0.000139/sec
# 10.4 GPU hrs per hour video = ~$5.20 compute + $0.05 storage = $5.25

# Check current spend
runpodctl get pods --wide
# Or Console → Billing
```

---

## Next Steps

1. **Test with 30-sec clip** → Verify quality, VRAM, speed
2. **Benchmark INT8 vs FP16** → Quality vs speed tradeoff
3. **Implement batch processing** → Multiple videos in parallel
4. **Set up monitoring** → Prometheus/Grafana or RunPod metrics
5. **Automate deployment** → CI/CD with `runpodctl` in GitHub Actions

---

## Related Guides

- [Vast.ai Setup](../guides/vast-setup.md) — Cheaper interruptible option
- [Modal Setup](../guides/modal-setup.md) — Zero-ops serverless
- [Checkpointing Patterns](../guides/checkpointing.md) — Resume from preemption
- [INT8 Quantization](../guides/int8-quantization.md) — Fit models in 24GB
- [Cost Optimization](../guides/cost-optimization.md) — Spot vs reserved vs serverless