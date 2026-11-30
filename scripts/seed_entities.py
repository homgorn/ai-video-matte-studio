#!/usr/bin/env python3
"""
Seed the knowledge base with known entities for GPU providers, hardware, models, etc.
Run this after knowledge_base.py initialization.
"""

import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent))
from knowledge_base import KnowledgeBase, create_entity, create_triplet, WIKI_ROOT

kb = KnowledgeBase()

# ============ GPU HARDWARE ============
gpus = [
    create_entity("Hardware", "GTX 850M 4GB", "Local laptop GPU - Maxwell architecture, sm_50, 4GB VRAM",
        attributes={"vram_gb": 4, "architecture": "Maxwell", "cuda_capability": "5.0", "driver_cuda_version": "13.0", "status": "insufficient"},
        source_urls=["https://www.nvidia.com/en-us/geforce/notebooks/800m/gtx-850m/"], confidence=10.0),
    
    create_entity("Hardware", "RTX 3090 24GB", "Consumer GPU, 24GB VRAM, Ampere architecture",
        attributes={"vram_gb": 24, "architecture": "Ampere", "cuda_capability": "8.6", "tflops_fp32": 35.6, "tflops_tensor": 285},
        source_urls=["https://www.nvidia.com/en-us/geforce/graphics-cards/30-series/rtx-3090/"], confidence=10.0),
    
    create_entity("Hardware", "RTX 4090 24GB", "Consumer GPU, 24GB VRAM, Ada Lovelace architecture",
        attributes={"vram_gb": 24, "architecture": "Ada Lovelace", "cuda_capability": "8.9", "tflops_fp32": 82.6, "tflops_tensor": 661},
        source_urls=["https://www.nvidia.com/en-us/geforce/graphics-cards/40-series/rtx-4090/"], confidence=10.0),
    
    create_entity("Hardware", "RTX 6000 Ada 48GB", "Professional GPU, 48GB VRAM, Ada Lovelace",
        attributes={"vram_gb": 48, "architecture": "Ada Lovelace", "cuda_capability": "8.9", "tflops_fp32": 91.1, "tflops_tensor": 1457},
        source_urls=["https://www.nvidia.com/en-us/design-visualization/rtx-6000-ada/"], confidence=10.0),
    
    create_entity("Hardware", "A100 40GB", "Datacenter GPU, 40GB VRAM, Ampere architecture",
        attributes={"vram_gb": 40, "architecture": "Ampere", "cuda_capability": "8.0", "tflops_fp32": 19.5, "tflops_tensor": 312, "memory_bandwidth_gbps": 1555},
        source_urls=["https://www.nvidia.com/en-us/data-center/a100/"], confidence=10.0),
    
    create_entity("Hardware", "A100 80GB", "Datacenter GPU, 80GB VRAM, Ampere architecture",
        attributes={"vram_gb": 80, "architecture": "Ampere", "cuda_capability": "8.0", "tflops_fp32": 19.5, "tflops_tensor": 312, "memory_bandwidth_gbps": 2039},
        source_urls=["https://www.nvidia.com/en-us/data-center/a100/"], confidence=10.0),
    
    create_entity("Hardware", "H100 80GB", "Datacenter GPU, 80GB VRAM, Hopper architecture",
        attributes={"vram_gb": 80, "architecture": "Hopper", "cuda_capability": "9.0", "tflops_fp32": 67, "tflops_tensor": 1979, "memory_bandwidth_gbps": 3352},
        source_urls=["https://www.nvidia.com/en-us/data-center/h100/"], confidence=10.0),
    
    create_entity("Hardware", "T4 16GB", "Datacenter GPU, 16GB VRAM, Turing architecture",
        attributes={"vram_gb": 16, "architecture": "Turing", "cuda_capability": "7.5", "tflops_fp32": 8.1, "tflops_tensor": 65},
        source_urls=["https://www.nvidia.com/en-us/data-center/tesla-t4/"], confidence=10.0),
    
    create_entity("Hardware", "V100 16GB", "Datacenter GPU, 16GB VRAM, Volta architecture",
        attributes={"vram_gb": 16, "architecture": "Volta", "cuda_capability": "7.0", "tflops_fp32": 15.7, "tflops_tensor": 125},
        source_urls=["https://www.nvidia.com/en-us/data-center/v100/"], confidence=10.0),
    
    create_entity("Hardware", "V100 32GB", "Datacenter GPU, 32GB VRAM, Volta architecture",
        attributes={"vram_gb": 32, "architecture": "Volta", "cuda_capability": "7.0", "tflops_fp32": 15.7, "tflops_tensor": 125},
        source_urls=["https://www.nvidia.com/en-us/data-center/v100/"], confidence=10.0),
    
    create_entity("Hardware", "L4 24GB", "Datacenter GPU, 24GB VRAM, Ada Lovelace architecture",
        attributes={"vram_gb": 24, "architecture": "Ada Lovelace", "cuda_capability": "8.9", "tflops_fp32": 30.3, "tflops_tensor": 242},
        source_urls=["https://www.nvidia.com/en-us/data-center/l4/"], confidence=10.0),
    
    create_entity("Hardware", "A10G 24GB", "Datacenter GPU, 24GB VRAM, Ampere architecture (GCP/AWS)",
        attributes={"vram_gb": 24, "architecture": "Ampere", "cuda_capability": "8.0", "tflops_fp32": 31.2, "tflops_tensor": 249},
        source_urls=["https://cloud.google.com/compute/docs/gpus"], confidence=9.0),
]

for gpu in gpus:
    kb.upsert_entity(gpu)

# ============ GPU CLOUD PROVIDERS ============
providers = [
    create_entity("Service", "RunPod", "GPU cloud with per-second billing, secure & community clouds",
        attributes={"billing": "per_second", "clouds": ["secure", "community", "serverless"], "ssh": True, "jupyter": True, "persistent_volumes": True, "templates": True, "cli": "runpodctl"},
        source_urls=["https://runpod.io/pricing", "https://docs.runpod.io/"], confidence=9.5),
    
    create_entity("Service", "Vast.ai", "GPU marketplace with bid/ask pricing, Docker-based",
        attributes={"billing": "per_minute", "marketplace": True, "ssh": True, "jupyter": True, "docker": True, "cli": "vastai", "reliability_score": True, "dlperf": True},
        source_urls=["https://vast.ai/pricing", "https://docs.vast.ai/"], confidence=9.0),
    
    create_entity("Service", "Lambda Labs", "GPU cloud with 1-click Jupyter, persistent storage, Lambda Stack",
        attributes={"billing": "per_hour", "jupyter": True, "persistent_storage": True, "lambda_stack": True, "on_demand": True, "reserved": True},
        source_urls=["https://lambdalabs.com/service/gpu-cloud", "https://docs.lambdalabs.com/"], confidence=9.5),
    
    create_entity("Service", "Jarvis Labs", "Indian GPU provider, cheap consumer GPUs, Jupyter/SSH",
        attributes={"billing": "per_hour", "location": "India", "jupyter": True, "ssh": True, "persistent_volumes": True, "consumer_gpus": True},
        source_urls=["https://jarvislabs.ai/pricing"], confidence=8.5),
    
    create_entity("Service", "Massed Compute", "UK-based, H100/A100/RTX 4090, per-second billing",
        attributes={"billing": "per_second", "location": "UK", "kubernetes": True, "terraform": True},
        source_urls=["https://massedcompute.com/pricing"], confidence=8.0),
    
    create_entity("Service", "TensorDock", "GPU marketplace, per-minute, consumer + datacenter",
        attributes={"billing": "per_minute", "marketplace": True, "consumer_gpus": True, "datacenter_gpus": True},
        source_urls=["https://tensordock.com/pricing"], confidence=8.0),
    
    create_entity("Service", "Hyperstack (NexGen Cloud)", "L4/A100/H100, per-second, Kubernetes, Terraform",
        attributes={"billing": "per_second", "kubernetes": True, "terraform": True, "datacenter_gpus": True},
        source_urls=["https://hyperstack.io/pricing"], confidence=8.5),
    
    create_entity("Service", "FluidStack", "Consumer GPUs + datacenter, per-hour, VPN access",
        attributes={"billing": "per_hour", "consumer_gpus": True, "datacenter_gpus": True, "vpn": True},
        source_urls=["https://fluidstack.io/pricing"], confidence=8.0),
    
    create_entity("Service", "Cudo Compute", "Spot/on-demand, consumer + datacenter, per-minute",
        attributes={"billing": "per_minute", "spot": True, "on_demand": True, "consumer_gpus": True, "datacenter_gpus": True},
        source_urls=["https://cudocompute.com/pricing"], confidence=8.0),
    
    create_entity("Service", "SaladCloud", "Distributed consumer GPU network, very cheap, container-based",
        attributes={"billing": "per_hour", "distributed": True, "container_based": True, "cheap": True, "unreliable": True, "no_persistence": True},
        source_urls=["https://salad.com/pricing"], confidence=7.5),
    
    create_entity("Service", "Akash Network", "Decentralized GPU marketplace, crypto payments",
        attributes={"billing": "per_block", "decentralized": True, "crypto_payments": True, "variable_reliability": True},
        source_urls=["https://akash.network/pricing"], confidence=7.0),
]

for p in providers:
    kb.upsert_entity(p)

# ============ SERVERLESS / PAY-PER-INFERENCE ============
serverless = [
    create_entity("Service", "Replicate", "Pay-per-prediction model hosting, thousands of models, API",
        attributes={"billing": "per_prediction", "model_hosting": True, "api": True, "cold_starts": True, "thousands_of_models": True},
        source_urls=["https://replicate.com/pricing", "https://replicate.com/docs"], confidence=9.0),
    
    create_entity("Service", "Fal.ai", "Fast inference for Flux, video models, per-second",
        attributes={"billing": "per_second", "specialized": ["Flux", "video_models"], "fast_cold_start": True, "api": True},
        source_urls=["https://fal.ai/pricing", "https://fal.ai/docs"], confidence=9.0),
    
    create_entity("Service", "Together AI", "Serverless Llama, Flux, etc., per-token",
        attributes={"billing": "per_token", "models": ["Llama", "Flux", "Mixtral"], "api": True, "serverless": True},
        source_urls=["https://api.together.xyz/pricing", "https://docs.together.ai/"], confidence=9.0),
    
    create_entity("Service", "Fireworks AI", "Fast inference, per-token, function calling",
        attributes={"billing": "per_token", "fast_inference": True, "function_calling": True, "api": True},
        source_urls=["https://fireworks.ai/pricing", "https://docs.fireworks.ai/"], confidence=8.5),
    
    create_entity("Service", "Modal.com", "Serverless functions with GPU (A10G, A100, H100), per-second, Python SDK",
        attributes={"billing": "per_second", "gpus": ["A10G", "A100", "H100"], "python_sdk": True, "batch_processing": True, "ephemeral": True, "great_for_batch": True},
        source_urls=["https://modal.com/pricing", "https://modal.com/docs"], confidence=9.5),
    
    create_entity("Service", "Beam.cloud", "Serverless GPU functions, per-second, fast cold start",
        attributes={"billing": "per_second", "fast_cold_start": True, "python_sdk": True, "gpus": ["A10G", "A100", "H100"]},
        source_urls=["https://beam.cloud/pricing", "https://docs.beam.cloud/"], confidence=9.0),
    
    create_entity("Service", "Banana.dev", "Serverless GPU, per-second",
        attributes={"billing": "per_second", "python_sdk": True, "gpus": ["A10G", "A100"]},
        source_urls=["https://banana.dev/pricing"], confidence=8.0),
    
    create_entity("Service", "Mystic.ai", "Serverless GPU inference",
        attributes={"billing": "per_second", "inference_focused": True},
        source_urls=["https://mystic.ai/pricing"], confidence=7.5),
    
    create_entity("Service", "Hugging Face Spaces", "Free CPU, paid GPU (T4, A10G, A100), persistent storage, Gradio/Streamlit/Docker",
        attributes={"billing": "per_hour", "free_tier": True, "gpus": ["T4", "A10G", "A100"], "persistent_storage": True, "frameworks": ["Gradio", "Streamlit", "Docker"]},
        source_urls=["https://huggingface.co/pricing", "https://huggingface.co/docs/hub/spaces"], confidence=9.0),
    
    create_entity("Service", "Kaggle", "Free GPU (T4/P100 16GB, 30h/week), notebooks, competitions",
        attributes={"billing": "free", "free_hours_per_week": 30, "gpus": ["T4", "P100"], "notebooks": True, "competitions": True, "datasets_persistence": True},
        source_urls=["https://www.kaggle.com/settings", "https://www.kaggle.com/docs"], confidence=9.0),
    
    create_entity("Service", "Paperspace Gradient", "Free tier (M4000/P4000), paid (RTX 4000/5000/6000, A100), per-hour, persistent storage",
        attributes={"billing": "per_hour", "free_tier": True, "gpus": ["M4000", "P4000", "RTX 4000", "RTX 5000", "RTX 6000", "A100"], "persistent_storage": True, "jupyter": True, "cli": True},
        source_urls=["https://www.paperspace.com/pricing", "https://docs.paperspace.com/gradient"], confidence=9.0),
    
    create_entity("Service", "Lightning AI Studios", "Free tier + paid, persistent storage, VS Code web",
        attributes={"billing": "per_hour", "free_tier": True, "persistent_storage": True, "vscode_web": True, "collaboration": True},
        source_urls=["https://lightning.ai/pricing"], confidence=8.5),
]

for s in serverless:
    kb.upsert_entity(s)

# ============ CLOUD PROVIDERS (SPOT/PREEMPTIBLE) ============
clouds = [
    create_entity("Service", "AWS Spot Instances", "Spot instances for GPU (g4dn, g5, p3, p4d, p5)", 
        attributes={"billing": "per_second", "spot": True, "instance_types": ["g4dn.xlarge (T4 16GB)", "g5.xlarge (A10G 24GB)", "p3.2xlarge (V100 16GB)", "p4d.24xlarge (A100 40GB)", "p5.48xlarge (H100 80GB)"], "savings_plans": True, "capacity_blocks": True},
        source_urls=["https://aws.amazon.com/ec2/spot/pricing/", "https://aws.amazon.com/ec2/instance-types/"], confidence=9.5),
    
    create_entity("Service", "GCP Preemptible/Spot VMs", "Preemptible and Spot VMs with GPU (T4, V100, A100, L4)",
        attributes={"billing": "per_second", "preemptible": True, "spot": True, "gpu_types": ["T4", "V100", "A100", "L4"], "sole_tenant": True},
        source_urls=["https://cloud.google.com/compute/docs/gpus", "https://cloud.google.com/compute/docs/instances/preemptible"], confidence=9.5),
    
    create_entity("Service", "Azure Spot VMs", "Spot VMs with GPU (NV-series T4, NVadsA10 v5 A10G, ND-series A100)",
        attributes={"billing": "per_second", "spot": True, "gpu_types": ["T4", "A10G", "A100"], "low_priority": True},
        source_urls=["https://azure.microsoft.com/pricing/details/virtual-machines/linux/", "https://learn.microsoft.com/azure/virtual-machines/spot-vms"], confidence=9.0),
    
    create_entity("Service", "Oracle Cloud", "Always Free tier (4x V100?), paid GPU instances",
        attributes={"billing": "per_hour", "always_free": True, "free_gpus": "4x V100 (check current)", "paid_gpus": True},
        source_urls=["https://www.oracle.com/cloud/free/", "https://www.oracle.com/cloud/gpu/"], confidence=7.0),
    
    create_entity("Service", "DigitalOcean GPU Droplets", "H100/A100, per-hour (recently launched)",
        attributes={"billing": "per_hour", "gpus": ["H100", "A100"], "simple_pricing": True},
        source_urls=["https://www.digitalocean.com/pricing/gpu-droplets"], confidence=8.5),
    
    create_entity("Service", "Vultr GPU", "A100 instances, per-hour",
        attributes={"billing": "per_hour", "gpus": ["A100"], "simple_pricing": True},
        source_urls=["https://www.vultr.com/products/gpu/"], confidence=8.0),
    
    create_entity("Service", "Linode (Akamai) GPU", "GPU instances",
        attributes={"billing": "per_hour", "gpus": ["RTX 6000", "A100"]},
        source_urls=["https://www.linode.com/pricing/gpu/"], confidence=8.0),
    
    create_entity("Service", "Hetzner GPU", "Dedicated GPU servers (RTX 3090/4090), monthly billing",
        attributes={"billing": "monthly", "dedicated": True, "gpus": ["RTX 3090", "RTX 4090"], "location": "Germany/Finland/US"},
        source_urls=["https://www.hetzner.com/dedicated-rootserver/ax102-gpu"], confidence=8.5),
]

for c in clouds:
    kb.upsert_entity(c)

# ============ ORCHESTRATION TOOLS ============
orchestration = [
    create_entity("Service", "SkyPilot", "Run on any cloud (AWS/GCP/Azure/RunPod/Lambda/Vast), spot-aware, auto-failover, YAML config",
        attributes={"multi_cloud": True, "spot_aware": True, "auto_failover": True, "yaml_config": True, "supported_clouds": ["AWS", "GCP", "Azure", "RunPod", "Lambda", "Vast", "FluidStack", "Cudo"]},
        source_urls=["https://skypilot.readthedocs.io/", "https://github.com/skypilot-org/skypilot"], confidence=9.0),
    
    create_entity("Service", "Runhouse", "Python functions on remote hardware, any cloud",
        attributes={"python_functions": True, "any_cloud": True, "ssh": True, "cluster_management": True},
        source_urls=["https://www.run.house/", "https://docs.run.house/"], confidence=8.5),
    
    create_entity("Service", "Docker + SSH + rsync", "Manual but full control, any SSH-accessible GPU",
        attributes={"manual": True, "full_control": True, "any_ssh": True, "docker": True, "rsync": True},
        source_urls=[], confidence=10.0),
]

for o in orchestration:
    kb.upsert_entity(o)

# ============ MODELS ============
models = [
    create_entity("Model", "MatAnyone 2", "Video matting model, ~2-4 GB weights, requires CUDA 12.x",
        attributes={"size_gb": "2-4", "task": "video_matting", "cuda_required": "12.x", "max_size_16gb": 720, "max_size_24gb": 1080, "repo": "PeiqingYang/MatAnyone2"},
        source_urls=["https://github.com/pq-yang/MatAnyone2", "https://huggingface.co/PeiqingYang/MatAnyone2"], confidence=9.5),
    
    create_entity("Model", "GroundingDINO Tiny", "Text-to-box detection, ~1 GB",
        attributes={"size_gb": 1, "task": "text_to_box", "box_threshold_include": 0.28, "box_threshold_exclude": 0.42, "repo": "IDEA-Research/grounding-dino-tiny"},
        source_urls=["https://github.com/IDEA-Research/GroundingDINO", "https://huggingface.co/IDEA-Research/grounding-dino-tiny"], confidence=9.5),
    
    create_entity("Model", "SAM 2.1 Hiera Small", "Segmentation, ~1 GB",
        attributes={"size_gb": 1, "task": "segmentation", "variant": "hiera_small", "repo": "facebook/sam2.1-hiera-small"},
        source_urls=["https://github.com/facebookresearch/sam2", "https://huggingface.co/facebook/sam2.1-hiera-small"], confidence=9.5),
    
    create_entity("Model", "SAM 3 (Gated)", "Segmentation, gated access, requires HF_TOKEN",
        attributes={"size_gb": "unknown", "task": "segmentation", "gated": True, "requires_hf_token": True, "repo": "facebook/sam3"},
        source_urls=["https://huggingface.co/facebook/sam3"], confidence=8.0),
    
    create_entity("Model", "faster-whisper large-v3-turbo", "ASR, ~3 GB, CUDA float16/int8",
        attributes={"size_gb": 3, "task": "asr", "model": "large-v3-turbo", "cuda": True, "float16": True, "int8": True, "word_timestamps": True, "vad_filter": True, "repo": "Systran/faster-whisper-large-v3-turbo"},
        source_urls=["https://github.com/SYSTRAN/faster-whisper", "https://huggingface.co/Systran/faster-whisper-large-v3-turbo"], confidence=9.5),
    
    create_entity("Model", "ClearVoice MossFormer2_SE_48K", "Speech enhancement 48kHz, ~1 GB",
        attributes={"size_gb": 1, "task": "speech_enhancement", "sample_rate": 48000, "model": "MossFormer2_SE_48K", "repo": "ClearVoice"},
        source_urls=["https://github.com/modelscope/clearvoice", "https://huggingface.co/models?search=MossFormer2"], confidence=9.0),
    
    create_entity("Model", "Depth-Anything-V2 Small", "Depth estimation, ~0.5 GB",
        attributes={"size_gb": 0.5, "task": "depth_estimation", "variant": "small", "fps_rtx4080": "4-5", "repo": "depth-anything/Depth-Anything-V2-Small-hf"},
        source_urls=["https://github.com/DepthAnything/Depth-Anything-V2", "https://huggingface.co/depth-anything/Depth-Anything-V2-Small-hf"], confidence=9.5),
    
    create_entity("Model", "IC-Light + RealisticVision", "Diffusion relighting, ~8-12 GB, 12-channel UNet",
        attributes={"size_gb": "8-12", "task": "relighting", "unet_channels": 12, "base_model": "stablediffusionapi/realistic-vision-v51", "iclight_weights": "lllyasviel/ic-light", "requires_diffusers_peft": True},
        source_urls=["https://github.com/lllyasviel/IC-Light", "https://huggingface.co/lllyasviel/ic-light"], confidence=9.0),
    
    create_entity("Model", "MediaPipe FaceLandmarker", "Face landmarks 478 points + iris, ~4 MB",
        attributes={"size_mb": 4, "task": "face_landmarks", "points": 478, "iris_points": "468-477", "running_mode": "VIDEO", "repo": "mediapipe/tasks/vision/face_landmarker"},
        source_urls=["https://developers.google.com/mediapipe/solutions/vision/face_landmarker", "https://storage.googleapis.com/mediapipe-models/face_landmarker/face_landmarker/float16/1/face_landmarker.task"], confidence=10.0),
]

for m in models:
    kb.upsert_entity(m)

# ============ PIPELINE REQUIREMENTS ============
pipeline = create_entity("Concept", "Local AI Studio Pipeline Requirements", "Aggregate requirements for the video processing pipeline",
    attributes={
        "min_vram_gb": 8,
        "recommended_vram_gb": 16,
        "optimal_vram_gb": 24,
        "model_cache_gb": "15-25",
        "storage_input_gb": "1-10",
        "processing_time_1080p_16gb_sec": 40,
        "cuda_version_required": "12.x",
        "python_version": "3.12",
        "pytorch_cuda": "cu128",
        "maxwell_sm50_supported": False,
        "stages": ["matte", "face", "audio", "captions", "assemble"],
        "optional_stages": ["clean_plate_vfx", "3d_relighting", "ic_light"]
    },
    source_urls=["file://DEPLOY-LOCAL-AI-STUDIO-WINDOWS.md"], confidence=10.0)
kb.upsert_entity(pipeline)

# ============ TRIPLETS: Provider -> GPU ============
# RunPod
runpod = kb.find_entities(type_="Service", name_contains="RunPod")[0]
for gpu_name in ["RTX 3090 24GB", "RTX 4090 24GB", "RTX 6000 Ada 48GB", "A100 80GB"]:
    gpu = kb.find_entities(type_="Hardware", name_contains=gpu_name)[0]
    kb.upsert_triplet(create_triplet(runpod.id, "provides_gpu", gpu.id, confidence=9.0, source_url="https://runpod.io/pricing"))

# Vast.ai
vast = kb.find_entities(type_="Service", name_contains="Vast.ai")[0]
for gpu_name in ["RTX 3090 24GB", "RTX 4090 24GB", "A100 40GB", "A100 80GB", "H100 80GB"]:
    gpu = kb.find_entities(type_="Hardware", name_contains=gpu_name)[0]
    kb.upsert_triplet(create_triplet(vast.id, "provides_gpu", gpu.id, confidence=8.5, source_url="https://vast.ai/pricing"))

# Lambda Labs
lambda_labs = kb.find_entities(type_="Service", name_contains="Lambda Labs")[0]
for gpu_name in ["A10G 24GB", "A100 40GB", "H100 80GB"]:
    gpu = kb.find_entities(type_="Hardware", name_contains=gpu_name)[0]
    kb.upsert_triplet(create_triplet(lambda_labs.id, "provides_gpu", gpu.id, confidence=9.0, source_url="https://lambdalabs.com/service/gpu-cloud"))

# Jarvis Labs
jarvis = kb.find_entities(type_="Service", name_contains="Jarvis Labs")[0]
for gpu_name in ["RTX 3090 24GB", "RTX 4090 24GB", "A100 80GB"]:
    gpu = kb.find_entities(type_="Hardware", name_contains=gpu_name)[0]
    kb.upsert_triplet(create_triplet(jarvis.id, "provides_gpu", gpu.id, confidence=8.0, source_url="https://jarvislabs.ai/pricing"))

# Massed Compute
massed = kb.find_entities(type_="Service", name_contains="Massed Compute")[0]
for gpu_name in ["RTX 4090 24GB", "A100 80GB", "H100 80GB"]:
    gpu = kb.find_entities(type_="Hardware", name_contains=gpu_name)[0]
    kb.upsert_triplet(create_triplet(massed.id, "provides_gpu", gpu.id, confidence=8.0, source_url="https://massedcompute.com/pricing"))

# Hyperstack
hyperstack = kb.find_entities(type_="Service", name_contains="Hyperstack")[0]
for gpu_name in ["L4 24GB", "A100 80GB", "H100 80GB"]:
    gpu = kb.find_entities(type_="Hardware", name_contains=gpu_name)[0]
    kb.upsert_triplet(create_triplet(hyperstack.id, "provides_gpu", gpu.id, confidence=8.5, source_url="https://hyperstack.io/pricing"))

# FluidStack
fluid = kb.find_entities(type_="Service", name_contains="FluidStack")[0]
for gpu_name in ["RTX 3090 24GB", "RTX 4090 24GB", "A100 80GB"]:
    gpu = kb.find_entities(type_="Hardware", name_contains=gpu_name)[0]
    kb.upsert_triplet(create_triplet(fluid.id, "provides_gpu", gpu.id, confidence=8.0, source_url="https://fluidstack.io/pricing"))

# Cudo Compute
cudo = kb.find_entities(type_="Service", name_contains="Cudo Compute")[0]
for gpu_name in ["RTX 3090 24GB", "RTX 4090 24GB", "A100 80GB"]:
    gpu = kb.find_entities(type_="Hardware", name_contains=gpu_name)[0]
    kb.upsert_triplet(create_triplet(cudo.id, "provides_gpu", gpu.id, confidence=8.0, source_url="https://cudocompute.com/pricing"))

# SaladCloud
salad = kb.find_entities(type_="Service", name_contains="SaladCloud")[0]
for gpu_name in ["RTX 3090 24GB", "RTX 4090 24GB"]:
    gpu = kb.find_entities(type_="Hardware", name_contains=gpu_name)[0]
    kb.upsert_triplet(create_triplet(salad.id, "provides_gpu", gpu.id, confidence=7.0, source_url="https://salad.com/pricing"))

# AWS
aws = kb.find_entities(type_="Service", name_contains="AWS Spot")[0]
for gpu_name in ["T4 16GB", "A10G 24GB", "V100 16GB", "A100 40GB", "H100 80GB"]:
    gpu = kb.find_entities(type_="Hardware", name_contains=gpu_name)[0]
    kb.upsert_triplet(create_triplet(aws.id, "provides_gpu", gpu.id, confidence=9.5, source_url="https://aws.amazon.com/ec2/instance-types/"))

# GCP
gcp = kb.find_entities(type_="Service", name_contains="GCP Preemptible")[0]
for gpu_name in ["T4 16GB", "V100 16GB", "A100 40GB", "L4 24GB"]:
    gpu = kb.find_entities(type_="Hardware", name_contains=gpu_name)[0]
    kb.upsert_triplet(create_triplet(gcp.id, "provides_gpu", gpu.id, confidence=9.5, source_url="https://cloud.google.com/compute/docs/gpus"))

# Azure
azure = kb.find_entities(type_="Service", name_contains="Azure Spot")[0]
for gpu_name in ["T4 16GB", "A10G 24GB", "A100 80GB"]:
    gpu = kb.find_entities(type_="Hardware", name_contains=gpu_name)[0]
    kb.upsert_triplet(create_triplet(azure.id, "provides_gpu", gpu.id, confidence=9.0, source_url="https://azure.microsoft.com/pricing/details/virtual-machines/linux/"))

# Oracle
oracle = kb.find_entities(type_="Service", name_contains="Oracle Cloud")[0]
v100 = kb.find_entities(type_="Hardware", name_contains="V100 16GB")[0]
kb.upsert_triplet(create_triplet(oracle.id, "provides_gpu", v100.id, confidence=7.0, source_url="https://www.oracle.com/cloud/free/"))

# DigitalOcean
do = kb.find_entities(type_="Service", name_contains="DigitalOcean GPU")[0]
for gpu_name in ["H100 80GB", "A100 80GB"]:
    gpu = kb.find_entities(type_="Hardware", name_contains=gpu_name)[0]
    kb.upsert_triplet(create_triplet(do.id, "provides_gpu", gpu.id, confidence=8.5, source_url="https://www.digitalocean.com/pricing/gpu-droplets"))

# Vultr
vultr = kb.find_entities(type_="Service", name_contains="Vultr GPU")[0]
a100_80 = kb.find_entities(type_="Hardware", name_contains="A100 80GB")[0]
kb.upsert_triplet(create_triplet(vultr.id, "provides_gpu", a100_80.id, confidence=8.0, source_url="https://www.vultr.com/products/gpu/"))

# Linode
linode = kb.find_entities(type_="Service", name_contains="Linode")[0]
for gpu_name in ["RTX 6000 Ada 48GB", "A100 80GB"]:
    gpu = kb.find_entities(type_="Hardware", name_contains=gpu_name)[0]
    kb.upsert_triplet(create_triplet(linode.id, "provides_gpu", gpu.id, confidence=8.0, source_url="https://www.linode.com/pricing/gpu/"))

# Hetzner
hetzner = kb.find_entities(type_="Service", name_contains="Hetzner GPU")[0]
for gpu_name in ["RTX 3090 24GB", "RTX 4090 24GB"]:
    gpu = kb.find_entities(type_="Hardware", name_contains=gpu_name)[0]
    kb.upsert_triplet(create_triplet(hetzner.id, "provides_gpu", gpu.id, confidence=8.5, source_url="https://www.hetzner.com/dedicated-rootserver/ax102-gpu"))

# Hugging Face Spaces
hf_spaces = kb.find_entities(type_="Service", name_contains="Hugging Face Spaces")[0]
for gpu_name in ["T4 16GB", "A10G 24GB", "A100 80GB"]:
    gpu = kb.find_entities(type_="Hardware", name_contains=gpu_name)[0]
    kb.upsert_triplet(create_triplet(hf_spaces.id, "provides_gpu", gpu.id, confidence=9.0, source_url="https://huggingface.co/pricing"))

# Kaggle
kaggle = kb.find_entities(type_="Service", name_contains="Kaggle")[0]
for gpu_name in ["T4 16GB", "V100 16GB"]:
    gpu = kb.find_entities(type_="Hardware", name_contains=gpu_name)[0]
    kb.upsert_triplet(create_triplet(kaggle.id, "provides_gpu", gpu.id, confidence=9.0, source_url="https://www.kaggle.com/settings"))

# Paperspace
paperspace = kb.find_entities(type_="Service", name_contains="Paperspace")[0]
for gpu_name in ["A100 40GB"]:
    gpu = kb.find_entities(type_="Hardware", name_contains=gpu_name)[0]
    kb.upsert_triplet(create_triplet(paperspace.id, "provides_gpu", gpu.id, confidence=9.0, source_url="https://www.paperspace.com/pricing"))
# Note: Paperspace also offers M4000, P4000, RTX 4000/5000/6000 but not in our GPU list

# Modal
modal = kb.find_entities(type_="Service", name_contains="Modal")[0]
for gpu_name in ["A10G 24GB", "A100 80GB", "H100 80GB"]:
    gpu = kb.find_entities(type_="Hardware", name_contains=gpu_name)[0]
    kb.upsert_triplet(create_triplet(modal.id, "provides_gpu", gpu.id, confidence=9.5, source_url="https://modal.com/pricing"))

# Beam
beam = kb.find_entities(type_="Service", name_contains="Beam")[0]
for gpu_name in ["A10G 24GB", "A100 80GB", "H100 80GB"]:
    gpu = kb.find_entities(type_="Hardware", name_contains=gpu_name)[0]
    kb.upsert_triplet(create_triplet(beam.id, "provides_gpu", gpu.id, confidence=9.0, source_url="https://beam.cloud/pricing"))

# ============ TRIPLETS: Model -> Hardware Requirements ============
matanyone = kb.find_entities(type_="Model", name_contains="MatAnyone")[0]
kb.upsert_triplet(create_triplet(matanyone.id, "requires_min_vram_gb", None, object_value="8", confidence=9.5, source_url="https://github.com/pq-yang/MatAnyone2"))
kb.upsert_triplet(create_triplet(matanyone.id, "recommended_vram_gb", None, object_value="16", confidence=9.5, source_url="https://github.com/pq-yang/MatAnyone2"))
kb.upsert_triplet(create_triplet(matanyone.id, "max_size_16gb", None, object_value="720", confidence=9.5, source_url="file://DEPLOY-LOCAL-AI-STUDIO-WINDOWS.md"))
kb.upsert_triplet(create_triplet(matanyone.id, "cuda_version", None, object_value="12.x", confidence=10.0, source_url="https://github.com/pq-yang/MatAnyone2"))

whisper = kb.find_entities(type_="Model", name_contains="faster-whisper")[0]
kb.upsert_triplet(create_triplet(whisper.id, "requires_vram_gb", None, object_value="6-8", confidence=9.0, source_url="https://github.com/SYSTRAN/faster-whisper"))
kb.upsert_triplet(create_triplet(whisper.id, "supports_int8", None, object_value="true", confidence=9.5, source_url="https://github.com/SYSTRAN/faster-whisper"))
kb.upsert_triplet(create_triplet(whisper.id, "supports_float16", None, object_value="true", confidence=9.5, source_url="https://github.com/SYSTRAN/faster-whisper"))

iclight = kb.find_entities(type_="Model", name_contains="IC-Light")[0]
kb.upsert_triplet(create_triplet(iclight.id, "requires_vram_gb", None, object_value="24-48", confidence=9.0, source_url="https://github.com/lllyasviel/IC-Light"))
kb.upsert_triplet(create_triplet(iclight.id, "requires_diffusers_peft", None, object_value="true", confidence=9.5, source_url="https://github.com/lllyasviel/IC-Light"))

depth = kb.find_entities(type_="Model", name_contains="Depth-Anything")[0]
kb.upsert_triplet(create_triplet(depth.id, "requires_vram_gb", None, object_value="4-6", confidence=9.0, source_url="https://github.com/DepthAnything/Depth-Anything-V2"))
kb.upsert_triplet(create_triplet(depth.id, "fps_rtx4080", None, object_value="4-5", confidence=8.5, source_url="file://DEPLOY-LOCAL-AI-STUDIO-WINDOWS.md"))

# ============ TRIPLETS: Pipeline -> Model ============
for model_name in ["MatAnyone 2", "GroundingDINO Tiny", "SAM 2.1 Hiera Small", "faster-whisper large-v3-turbo", "ClearVoice MossFormer2_SE_48K", "Depth-Anything-V2 Small", "MediaPipe FaceLandmarker"]:
    model = kb.find_entities(type_="Model", name_contains=model_name)[0]
    kb.upsert_triplet(create_triplet(pipeline.id, "uses_model", model.id, confidence=10.0, source_url="file://DEPLOY-LOCAL-AI-STUDIO-WINDOWS.md"))

# Optional models
for model_name in ["SAM 3 (Gated)", "IC-Light + RealisticVision"]:
    model = kb.find_entities(type_="Model", name_contains=model_name)[0]
    kb.upsert_triplet(create_triplet(pipeline.id, "optionally_uses_model", model.id, confidence=9.0, source_url="file://DEPLOY-LOCAL-AI-STUDIO-WINDOWS.md"))

# ============ TRIPLETS: Provider -> Billing Model ============
billing_models = {
    "per_second": ["RunPod", "Massed Compute", "Hyperstack (NexGen Cloud)", "AWS Spot Instances", "GCP Preemptible/Spot VMs", "Azure Spot VMs", "Modal.com", "Beam.cloud", "Banana.dev"],
    "per_minute": ["Vast.ai", "TensorDock", "Cudo Compute"],
    "per_hour": ["Lambda Labs", "Jarvis Labs", "FluidStack", "Hugging Face Spaces", "Paperspace Gradient", "Lightning AI Studios", "DigitalOcean GPU Droplets", "Vultr GPU", "Linode (Akamai) GPU", "Oracle Cloud"],
    "monthly": ["Hetzner GPU"],
    "per_prediction": ["Replicate", "Fal.ai", "Together AI", "Fireworks AI"],
    "per_token": ["Together AI", "Fireworks AI"],
    "free": ["Kaggle"],
}

for billing, provider_names in billing_models.items():
    for pname in provider_names:
        provider = kb.find_entities(type_="Service", name_contains=pname)
        if provider:
            kb.upsert_triplet(create_triplet(provider[0].id, "billing_model", None, object_value=billing, confidence=8.5))

# ============ TRIPLETS: Provider -> Features ============
feature_triplets = [
    ("RunPod", "persistent_volumes", "true"),
    ("RunPod", "ssh_access", "true"),
    ("RunPod", "jupyter", "true"),
    ("RunPod", "cli_tool", "runpodctl"),
    ("RunPod", "serverless_option", "true"),
    ("RunPod", "community_cloud", "true"),
    ("RunPod", "secure_cloud", "true"),
    
    ("Vast.ai", "marketplace", "true"),
    ("Vast.ai", "docker_based", "true"),
    ("Vast.ai", "ssh_access", "true"),
    ("Vast.ai", "jupyter", "true"),
    ("Vast.ai", "cli_tool", "vastai"),
    ("Vast.ai", "reliability_score", "true"),
    ("Vast.ai", "dlperf_benchmark", "true"),
    
    ("Lambda Labs", "one_click_jupyter", "true"),
    ("Lambda Labs", "persistent_storage", "true"),
    ("Lambda Labs", "lambda_stack", "true"),
    
    ("Jarvis Labs", "location", "India"),
    ("Jarvis Labs", "cheap_consumer_gpus", "true"),
    
    ("Massed Compute", "location", "UK"),
    ("Massed Compute", "kubernetes", "true"),
    ("Massed Compute", "terraform", "true"),
    
    ("Modal.com", "python_sdk", "true"),
    ("Modal.com", "great_for_batch", "true"),
    ("Modal.com", "ephemeral", "true"),
    ("Modal.com", "fast_cold_start", "true"),
    
    ("Beam.cloud", "fast_cold_start", "true"),
    ("Beam.cloud", "python_sdk", "true"),
    
    ("Hugging Face Spaces", "persistent_storage", "true"),
    ("Hugging Face Spaces", "gradio_support", "true"),
    ("Hugging Face Spaces", "streamlit_support", "true"),
    ("Hugging Face Spaces", "docker_support", "true"),
    
    ("Kaggle", "free_tier", "true"),
    ("Kaggle", "free_hours_per_week", "30"),
    ("Kaggle", "competitions", "true"),
    ("Kaggle", "datasets_persistence", "true"),
    
    ("Paperspace Gradient", "free_tier", "true"),
    ("Paperspace Gradient", "persistent_storage", "true"),
    ("Paperspace Gradient", "cli", "true"),
    
    ("Lightning AI Studios", "free_tier", "true"),
    ("Lightning AI Studios", "persistent_storage", "true"),
    ("Lightning AI Studios", "vscode_web", "true"),
    
    ("SkyPilot", "multi_cloud", "true"),
    ("SkyPilot", "spot_aware", "true"),
    ("SkyPilot", "auto_failover", "true"),
    ("SkyPilot", "yaml_config", "true"),
    
    ("Runhouse", "python_functions_remote", "true"),
    ("Runhouse", "any_cloud", "true"),
]

for provider_name, feature, value in feature_triplets:
    provider = kb.find_entities(type_="Service", name_contains=provider_name)
    if provider:
        kb.upsert_triplet(create_triplet(provider[0].id, f"feature_{feature}", None, object_value=value, confidence=8.5))

# ============ EXPORT ============
kb.export_knowledge_graph(WIKI_ROOT.parent / "db" / "knowledge_graph.json")
print(f"Seeded {len(kb.find_entities())} entities and exported knowledge graph")