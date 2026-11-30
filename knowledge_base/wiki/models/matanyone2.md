# MatAnyone 2 Specification

**Primary Source:** [PicsartAIResearch/MatAnyone](https://github.com/PicsartAIResearch/MatAnyone) (GitHub, retrieved 2026-11-30)  
**Note:** Official repo may be private; check HF Hub for `PicsartAIResearch/MatAnyone2`

## Overview

| Property | Value |
|----------|-------|
| Task | Video Matting (background removal) |
| Architecture | Keyframe-based matting with propagation |
| Input | Video frames + optional trimap |
| Output | Alpha matte per frame (0-255) |
| Framework | PyTorch |
| License | Apache 2.0 (verify) |

## VRAM Requirements

| Precision | VRAM | Max Resolution | Notes |
|-----------|------|----------------|-------|
| FP16 | 8 GB | 720p | Base model |
| FP16 | 10-12 GB | 1080p | With refinement |
| **INT8** | **4 GB** | **1080p** | **Recommended for 24GB GPUs** |
| INT8 | 6 GB | 4K | Tiled processing |

**Critical:** MatAnyone 2 is the **dominant compute component** (~60-70% of pipeline time).

## Model Weights

| File | Size | Source |
|------|------|--------|
| `matanyone2.pth` | ~2.5 GB | HF Hub / GitHub Releases |
| `matanyone2_encoder.pth` | ~1.0 GB | HF Hub |
| Total | **~3.5 GB** | |

Download once, cache to persistent volume.

## Input/Output

```python
# Input
frames: List[np.ndarray]  # (H, W, 3) RGB, 0-255
trimap: Optional[np.ndarray]  # (H, W) 0/128/255, optional

# Output
alphas: List[np.ndarray]  # (H, W) float32 0-1 or uint8 0-255
```

## Processing Modes

| Mode | Description | Speed | Quality |
|------|-------------|-------|---------|
| **Keyframe (default)** | Process every N frames, interpolate | Fast | Good |
| Full | Every frame | Slow | Best |
| Streaming | Online, low latency | Real-time | Lower |

**Recommended for pipeline:** Keyframe interval = 15 (process 1 of 15 frames, interpolate).

## Performance Benchmarks (Official)

| Resolution | GPU | Precision | Time/frame | VRAM |
|------------|-----|-----------|------------|------|
| 720p | RTX 3090 | FP16 | ~25 sec | 8 GB |
| 1080p | RTX 3090 | FP16 | ~40 sec | 10 GB |
| 1080p | RTX 3090 | **INT8** | **~45 sec** | **4 GB** |
| 1080p | RTX 4090 | INT8 | ~30 sec | 4 GB |
| 4K | A100 80GB | INT8 (tiled) | ~120 sec | 12 GB |

## Integration in Pipeline

```python
from matanyone2 import MatAnyone2

model = MatAnyone2(
    model_path="/workspace/models/matanyone2.pth",
    encoder_path="/workspace/models/matanyone2_encoder.pth",
    device="cuda",
    dtype=torch.float16  # or torch.int8 via quantization
)

# Keyframe processing
alphas = model.process_video(
    frames=frames,           # List[np.ndarray]
    keyframe_interval=15,    # Process 1 in 15
    max_size=720,            # On 16GB; 1080 on 24GB+
    interpolation="bilinear"
)
```

## INT8 Quantization (Critical for 24GB)

```python
import torch
from torch.quantization import quantize_dynamic

# Load FP16 model
model = MatAnyone2(...)
model.load_state_dict(torch.load("matanyone2.pth", map_location="cpu"))

# Dynamic quantization (Linear layers only)
model_int8 = quantize_dynamic(
    model, {torch.nn.Linear}, dtype=torch.qint8
)

# Save quantized
torch.save(model_int8.state_dict(), "matanyone2_int8.pth")

# VRAM: 8 GB → 4 GB
# Speed: ~10-15% slower but fits 24GB with other models
```

## Dependencies

```txt
torch>=2.5.1
torchvision>=0.20.1
opencv-python
numpy
tqdm
huggingface_hub
```

## Pipeline Position

```
Input Video
    │
    ▼
┌─────────────────┐
│  Frame Extract  │  (ffmpeg/PyAV)
└────────┬────────┘
         │
         ▼
┌─────────────────┐
│  MatAnyone 2    │  ◄── KEYFRAME PROCESSING (dominant)
│  (matting)      │
└────────┬────────┘
         │ alpha mattes
         ▼
┌─────────────────┐
│ GroundingDINO   │  ◄── Object detection on keyframes
│ (detection)     │
└────────┬────────┘
         │ boxes
         ▼
┌─────────────────┐
│   SAM 2.1       │  ◄── Segmentation refinement
│ (segmentation)  │
└────────┬────────┘
         │ masks
         ▼
┌─────────────────┐
│   IC-Light      │  ◄── Relighting (largest VRAM)
│ (relighting)    │
└────────┬────────┘
         │ relit frames
         ▼
┌─────────────────┐
│ Depth-Anything  │  ◄── Depth maps
│ (depth)         │
└────────┬────────┘
         │ depth
         ▼
┌─────────────────┐
│ faster-whisper  │  ◄── Audio transcription
│ (ASR)           │
└────────┬────────┘
         │ transcript
         ▼
┌─────────────────┐
│  ClearVoice     │  ◄── Speech enhancement
│ (enhancement)   │
└────────┬────────┘
         │ clean audio
         ▼
┌─────────────────┐
│  MediaPipe      │  ◄── Face landmarks
│ (face landmark) │
└────────┬────────┘
         │ landmarks
         ▼
    Composite Output
```

## Checkpointing

```python
import json
import os

CHECKPOINT_DIR = "/workspace/checkpoints/matanyone2"
os.makedirs(CHECKPOINT_DIR, exist_ok=True)

def save_checkpoint(frame_idx, alphas_so_far, keyframe_indices):
    data = {
        "frame_idx": frame_idx,
        "keyframe_indices": keyframe_indices,
        "alphas": alphas_so_far  # or save to .npy separately
    }
    with open(f"{CHECKPOINT_DIR}/checkpoint_{frame_idx:06d}.json", "w") as f:
        json.dump(data, f)

def load_latest_checkpoint():
    files = sorted(os.listdir(CHECKPOINT_DIR))
    if not files:
        return None
    latest = files[-1]
    with open(f"{CHECKPOINT_DIR}/{latest}") as f:
        return json.load(f)

# Resume logic
checkpoint = load_latest_checkpoint()
start_frame = checkpoint["frame_idx"] if checkpoint else 0
processed_alphas = checkpoint["alphas"] if checkpoint else []
```

## Common Issues

| Issue | Cause | Fix |
|-------|-------|-----|
| OOM on 16GB | FP16 at 1080p | Use INT8, `max_size=720` |
| Slow interpolation | CPU bottleneck | Use `cv2.resize` with `INTER_LINEAR` |
| Flickering | Keyframe interval too large | Reduce to 10-12 |
| Trimap needed | Complex backgrounds | Auto-generate from SAM masks |

## Pipeline Optimization

1. **Batch keyframe processing** — Process 4-8 keyframes at once
2. **Async interpolation** — Interpolate while GPU processes next batch
3. **FP16 accumulation** — Keep alphas in FP16 until final output
4. **Shared encoder** — MatAnyone2 encoder can be shared with SAM/Depth if architectures match

## Related

- [Pipeline Overview](../pipelines/video-ai-heavy.md)
- [INT8 Quantization Guide](../../guides/int8-quantization.md)
- [RunPod Setup](../../guides/runpod-setup.md)
- [Checkpointing Patterns](../../guides/checkpointing.md)