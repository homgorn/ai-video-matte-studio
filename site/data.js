window.STUDIO_DATA = {
  "schema_version": "1.0",
  "updated": "2026-11-30",
  "warning": "All GPU prices are published rates reported by providers or aggregators (2024-2026), not measured by this project. Verify current price before paying. Processing-time model is provisional until a real benchmark exists.",
  "stage_factors": {
    "matte": 0.6,
    "face": 0.12,
    "audio": 0.08,
    "captions": 0.1,
    "assemble": 0.1
  },
  "resolution_factor": {
    "720p": 0.45,
    "1080p": 1.0,
    "2K": 2.0,
    "4K": 4.5
  },
  "precision_factor": {
    "int8": 0.8,
    "fp16": 1.0,
    "fp32": 1.8
  },
  "vram_rules": [
    {
      "min_vram": 4,
      "max_vram": 8,
      "tier": "unsupported",
      "max_size": null,
      "precision": "int8",
      "stages": [],
      "note": "Maxwell 4GB/sm_50 unsupported by modern PyTorch. CPU fallback or cloud required."
    },
    {
      "min_vram": 9,
      "max_vram": 12,
      "tier": "minimal",
      "max_size": 480,
      "precision": "int8",
      "stages": [
        "matte",
        "audio",
        "captions",
        "assemble"
      ],
      "note": "Very tight; sequential model offload; reduced matting size."
    },
    {
      "min_vram": 13,
      "max_vram": 16,
      "tier": "viable",
      "max_size": 720,
      "precision": "int8",
      "stages": [
        "matte",
        "face",
        "audio",
        "captions",
        "assemble"
      ],
      "note": "Skill default: max_size=720 prevents VRAM swap."
    },
    {
      "min_vram": 17,
      "max_vram": 24,
      "tier": "comfortable",
      "max_size": 800,
      "precision": "fp16",
      "stages": [
        "matte",
        "face",
        "audio",
        "captions",
        "assemble"
      ],
      "note": "1080p matting feasible with offload; IC-Light optional."
    },
    {
      "min_vram": 25,
      "max_vram": 48,
      "tier": "optimal",
      "max_size": 1080,
      "precision": "fp16",
      "stages": [
        "matte",
        "face",
        "audio",
        "captions",
        "assemble",
        "relight"
      ],
      "note": "All models resident possible; IC-Light available."
    },
    {
      "min_vram": 49,
      "max_vram": 999,
      "tier": "flagship",
      "max_size": 1440,
      "precision": "fp16",
      "stages": [
        "matte",
        "face",
        "audio",
        "captions",
        "assemble",
        "relight"
      ],
      "note": "Multi-video parallel possible."
    }
  ],
  "gpu_price_per_hour_usd": {
    "GTX 850M 4GB (local)": 0.0,
    "RTX 3060 12GB (local)": 0.0,
    "RTX 3090 24GB (local)": 0.0,
    "RTX 4090 24GB (local)": 0.0,
    "T4 16GB (Colab Free)": 0.0,
    "T4 16GB (Colab Pro CU)": 0.12,
    "T4 16GB (Kaggle free)": 0.0,
    "T4 16GB (Vast spot)": 0.13,
    "L4 24GB (Colab Pro)": 0.17,
    "L4 24GB (RunPod Secure)": 0.69,
    "L4 24GB (Hyperstack)": 1.0,
    "RTX 3090 24GB (RunPod Community)": 0.22,
    "RTX 3090 24GB (RunPod Secure)": 0.5,
    "RTX 3090 24GB (Vast interruptible)": 0.2,
    "RTX 3090 24GB (Salad batch)": 0.1,
    "RTX 4090 24GB (RunPod Community)": 0.34,
    "RTX 4090 24GB (RunPod Secure)": 0.89,
    "RTX 4090 24GB (Vast)": 0.4,
    "RTX 4090 24GB (Modal serverless)": 1.1,
    "A10G 24GB (Lambda)": 0.75,
    "A10G 24GB (Modal)": 1.1,
    "A10G 24GB (AWS spot g5)": 0.43,
    "RTX A6000 48GB (RunPod Secure)": 0.69,
    "A100 40GB (Lambda)": 1.29,
    "A100 40GB (Modal)": 2.1,
    "A100 80GB (RunPod Community)": 1.39,
    "A100 80GB (Lambda)": 1.79,
    "A100 80GB (Modal)": 2.5,
    "H100 80GB (RunPod Community PCIe)": 1.99,
    "H100 80GB (Modal)": 3.95
  },
  "speed_multiplier": {
    "GTX 850M 4GB (local)": 0.0,
    "T4 16GB (Colab Free)": 0.5,
    "T4 16GB (Vast spot)": 0.5,
    "L4 24GB (Colab Pro)": 1.0,
    "L4 24GB (RunPod Secure)": 1.0,
    "RTX 3090 24GB (RunPod Secure)": 1.0,
    "RTX 4090 24GB (RunPod Secure)": 1.6,
    "A100 80GB (RunPod Community)": 2.2,
    "H100 80GB (Modal)": 3.0
  },
  "baseline_gpu_minutes_per_minute_of_1080p_video": 2.0,
  "ide_targets": [
    "claude-code",
    "cursor",
    "windsurf",
    "copilot",
    "opencode",
    "aider",
    "continue",
    "roo",
    "cline",
    "gemini-cli",
    "codex",
    "antigravity",
    "generic"
  ],
  "license_modes": {
    "research": {
      "matting_model": "MatAnyone 2",
      "license": "NTU S-Lab 1.0 — NON-COMMERCIAL ONLY",
      "note": "Research/education only. Do not use in paid client work."
    },
    "commercial": {
      "matting_model": "RobustVideoMatting (MobileNetV3)",
      "license": "GPL-3.0 — commercial use allowed with compliance",
      "note": "Swap matte stage to RVM; keep GroundingDINO/SAM2.1 (Apache-2.0), faster-whisper (MIT), ClearVoice (MIT), MediaPipe (Apache-2.0), Depth-Anything-V2 Small (Apache-2.0). Avoid IC-Light V2 and BRIA RMBG."
    }
  },
  "price_as_of": {
    "GTX 850M 4GB (local)": "2026-11-30",
    "RTX 3060 12GB (local)": "2026-11-30",
    "RTX 3090 24GB (local)": "2026-11-30",
    "RTX 4090 24GB (local)": "2026-11-30",
    "T4 16GB (Colab Free)": "2026-11-30",
    "T4 16GB (Colab Pro CU)": "2026-11-30",
    "T4 16GB (Kaggle free)": "2026-11-30",
    "T4 16GB (Vast spot)": "2026-11-30",
    "L4 24GB (Colab Pro)": "2026-11-30",
    "L4 24GB (RunPod Secure)": "2026-11-30",
    "L4 24GB (Hyperstack)": "2026-11-30",
    "RTX 3090 24GB (RunPod Community)": "2026-11-30",
    "RTX 3090 24GB (RunPod Secure)": "2026-11-30",
    "RTX 3090 24GB (Vast interruptible)": "2026-11-30",
    "RTX 3090 24GB (Salad batch)": "2026-11-30",
    "RTX 4090 24GB (RunPod Community)": "2026-11-30",
    "RTX 4090 24GB (RunPod Secure)": "2026-11-30",
    "RTX 4090 24GB (Vast)": "2026-11-30",
    "RTX 4090 24GB (Modal serverless)": "2026-11-30",
    "A10G 24GB (Lambda)": "2026-11-30",
    "A10G 24GB (Modal)": "2026-11-30",
    "A10G 24GB (AWS spot g5)": "2026-11-30",
    "RTX A6000 48GB (RunPod Secure)": "2026-11-30",
    "A100 40GB (Lambda)": "2026-11-30",
    "A100 40GB (Modal)": "2026-11-30",
    "A100 80GB (RunPod Community)": "2026-11-30",
    "A100 80GB (Lambda)": "2026-11-30",
    "A100 80GB (Modal)": "2026-11-30",
    "H100 80GB (RunPod Community PCIe)": "2026-11-30",
    "H100 80GB (Modal)": "2026-11-30"
  },
  "preset_for_gpu": {
    "GTX 850M 4GB (local)": "local-gtx850m-4gb",
    "RTX 3060 12GB (local)": "local-rtx3060-12gb",
    "RTX 3090 24GB (local)": "local-rtx3090-24gb",
    "RTX 4090 24GB (local)": "local-rtx4090-24gb",
    "T4 16GB (Colab Free)": "cloud-colab-free-t4-16gb",
    "T4 16GB (Colab Pro CU)": "cloud-colab-pro-v100-16gb",
    "T4 16GB (Kaggle free)": "cloud-kaggle-t4-16gb",
    "T4 16GB (Vast spot)": "cloud-vast-rtx3090-24gb-interruptible",
    "L4 24GB (Colab Pro)": "cloud-colab-pro-l4-24gb",
    "L4 24GB (RunPod Secure)": "cloud-runpod-l4-24gb-secure",
    "L4 24GB (Hyperstack)": "cloud-hyperstack-a6000-48gb",
    "RTX 3090 24GB (RunPod Community)": "cloud-runpod-rtx3090-24gb-secure",
    "RTX 3090 24GB (RunPod Secure)": "cloud-runpod-rtx3090-24gb-secure",
    "RTX 3090 24GB (Vast interruptible)": "cloud-vast-rtx3090-24gb-interruptible",
    "RTX 3090 24GB (Salad batch)": "cloud-salad-rtx3090-24gb-lowest",
    "RTX 4090 24GB (RunPod Community)": "cloud-runpod-rtx4090-24gb-secure",
    "RTX 4090 24GB (RunPod Secure)": "cloud-runpod-rtx4090-24gb-secure",
    "RTX 4090 24GB (Vast)": "cloud-vast-rtx4090-24gb-interruptible",
    "RTX 4090 24GB (Modal serverless)": "cloud-modal-a10g-24gb",
    "A10G 24GB (Lambda)": "cloud-lambda-a10g-24gb",
    "A10G 24GB (Modal)": "cloud-modal-a10g-24gb",
    "A10G 24GB (AWS spot g5)": "cloud-aws-g5-xlarge-a10g-24gb-spot",
    "RTX A6000 48GB (RunPod Secure)": "cloud-runpod-rtxa6000-48gb-secure",
    "A100 40GB (Lambda)": "cloud-lambda-a100-40gb",
    "A100 40GB (Modal)": "cloud-modal-a100-40gb",
    "A100 80GB (RunPod Community)": "cloud-runpod-a100-80gb-secure",
    "A100 80GB (Lambda)": "cloud-lambda-a100-80gb",
    "A100 80GB (Modal)": "cloud-modal-a100-80gb",
    "H100 80GB (RunPod Community PCIe)": "cloud-hyperstack-h100-80gb",
    "H100 80GB (Modal)": "cloud-modal-a100-80gb"
  }
};
