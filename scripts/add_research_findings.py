#!/usr/bin/env python3
"""
Add all research findings to the knowledge base.
This script processes the websearch results and adds entities, triplets, documents to the KB.
"""

import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent))

from knowledge_base import KnowledgeBase, create_entity, create_triplet, WIKI_ROOT
import json
from datetime import datetime

kb = KnowledgeBase()

# ============================================================
# ADDITIONAL ENTITIES FROM RESEARCH
# ============================================================

# Google Colab specific entities
colab_entities = [
    create_entity("Service", "Google Colab Free", "Free tier Google Colab with T4 GPU access",
        attributes={"gpu": "T4 16GB", "max_session_hours": 12, "idle_timeout_minutes": 90, "background_execution": False, "terminal": False, "cost": 0, "compute_units_per_hour_t4": 1.19},
        source_urls=["https://fastero.com/blog/google-colab-gpu", "https://mccormickml.com/2024/04/23/colab-gpus-features-and-pricing/", "https://zenn.dev/manase/scraps/da89bf64e76725"], confidence=9.5),
    
    create_entity("Service", "Google Colab Pro", "Colab Pro subscription ~$10/month + compute units",
        attributes={"gpus": ["T4", "L4", "A100"], "max_session_hours": 12, "idle_timeout_minutes": 90, "background_execution": False, "terminal": True, "monthly_cost_usd": 9.99, "included_cu": 100},
        source_urls=["https://fastero.com/blog/google-colab-gpu", "https://atmarkit.itmedia.co.jp/ait/articles/2106/07/news025.html"], confidence=9.0),
    
    create_entity("Service", "Google Colab Pro+", "Colab Pro+ subscription ~$50/month + compute units",
        attributes={"gpus": ["T4", "L4", "A100"], "max_session_hours": 24, "idle_timeout_minutes": "longer", "background_execution": True, "terminal": True, "monthly_cost_usd": 49.99, "included_cu": 500},
        source_urls=["https://fastero.com/blog/google-colab-gpu", "https://atmarkit.itmedia.co.jp/ait/articles/2106/07/news025.html"], confidence=9.0),
    
    create_entity("Service", "Google Colab Pay As You Go", "Pay-as-you-go compute units, no subscription",
        attributes={"gpus": ["T4", "L4", "A100"], "max_session_hours": 12, "cost_per_100_cu_usd": 10, "cu_per_usd": 10},
        source_urls=["https://mccormickml.com/2024/04/23/colab-gpus-features-and-pricing/"], confidence=9.0),
    
    create_entity("Service", "Google Colab Enterprise", "Enterprise Colab via Vertex AI / Gemini Enterprise Agent Platform",
        attributes={"gpus": ["T4", "L4", "A100", "H100"], "billing": "per_second_gce_rates", "management_fee_per_vcpu_hour": 0.0063, "management_fee_per_gpu_hour_t4": 0.035, "management_fee_per_gpu_hour_premium": 0.25, "boot_disk_gb": 100, "data_disk_gb": 100, "idle_shutdown_minutes": 180, "max_runtime_hours": 18, "vpc_support": True, "iam_support": True, "cmek_support": False, "github_integration": False},
        source_urls=["https://cloud.google.com/colab/pricing", "https://fastero.com/blog/colab-enterprise", "https://blog.g-gen.co.jp/entry/colab-enterprise-and-vertexai-workbench-explained"], confidence=9.5),
]

for e in colab_entities:
    kb.upsert_entity(e)

# GPU Cloud Providers - Additional/Updated
additional_providers = [
    create_entity("Service", "Thunder Compute", "Budget GPU cloud with market-leading A100 pricing",
        attributes={"gpus": ["A100", "H100"], "a100_price_per_hr": 0.66, "h100_price_per_hr": 2.50, "billing": "per_hour", "region": "US", "uptime_sla": "99.9%"},
        source_urls=["https://gpuleaderboard.marktechpost.com/dashboard", "https://www.thundercompute.com/"], confidence=8.5),
    
    create_entity("Service", "CoreWeave", "Specialized GPU cloud for training, InfiniBand, Kubernetes-native",
        attributes={"gpus": ["H100", "A100", "L40S", "B200"], "h100_price_per_hr": 4.75, "a100_price_per_hr": 2.21, "infiband": True, "kubernetes_native": True, "billing": "per_hour"},
        source_urls=["https://www.coreweave.com/pricing", "https://turion.ai/blog/gpu-clouds-compared-coreweave-lambda-runpod"], confidence=9.0),
    
    create_entity("Service", "Nebius AI", "Managed MLOps platform with H200 support, Yandex Cloud spinout",
        attributes={"gpus": ["H200", "H100", "A100", "L40S"], "managed_mlops": True, "billing": "per_hour", "region": "US/EU"},
        source_urls=["https://nebius.com/", "https://gpuleaderboard.marktechpost.com/dashboard"], confidence=8.5),
    
    create_entity("Service", "Oracle Cloud Infrastructure (OCI)", "Hyperscaler with aggressive H100 pricing",
        attributes={"gpus": ["H100", "A100"], "h100_price_per_hr": 2.39, "always_free_tier": True, "billing": "per_second", "region": "Global"},
        source_urls=["https://www.oracle.com/cloud/gpu/", "https://gpuleaderboard.marktechpost.com/dashboard"], confidence=9.0),
    
    create_entity("Service", "Crusoe Cloud", "Flared gas powered GPU cloud, climate-aligned",
        attributes={"gpus": ["H100", "A100", "L40S", "B200"], "h100_price_per_hr": 3.90, "climate_aligned": True, "billing": "per_hour"},
        source_urls=["https://crusoecloud.com/", "https://www.aquanode.io/blog/cheapest-cloud-gpu-providers"], confidence=8.0),
    
    create_entity("Service", "Verda (ex-DataCrunch)", "European GPU cloud, renewable energy",
        attributes={"gpus": ["H100", "A100", "L40S"], "h100_price_per_hr": 3.25, "a100_price_per_hr": 1.79, "renewable_energy": True, "region": "EU", "billing": "per_hour"},
        source_urls=["https://datacrunch.io/", "https://www.aquanode.io/blog/cheapest-cloud-gpu-providers"], confidence=8.5),
    
    create_entity("Service", "OpenRelay", "Cheap consumer GPU inference with auto-failover",
        attributes={"gpus": ["RTX 4090", "RTX 3090"], "rtx4090_price_per_hr": 0.35, "rtx3090_price_per_hr": 0.18, "auto_failover": True, "billing": "per_hour", "focus": "inference"},
        source_urls=["https://openrelay.inc/blog/gpu-cloud-pricing-comparison"], confidence=8.0),
    
    create_entity("Service", "GPU.ai", "GPU marketplace/aggregator",
        attributes={"gpus": ["A100", "H100", "RTX 4090"], "marketplace": True},
        source_urls=["https://gpu.ai/"], confidence=7.5),
    
    create_entity("Service", "Seeweb", "European provider with competitive A100 pricing",
        attributes={"gpus": ["A100", "RTX A6000"], "a100_price_per_hr": 0.90, "region": "EU"},
        source_urls=["https://gputable.dev/provider/jarvis-labs"], confidence=7.5),
    
    create_entity("Service", "Voltage Park", "Non-profit GPU cloud, competitive H100 pricing",
        attributes={"gpus": ["H100", "A100"], "h100_price_per_hr": 1.99, "non_profit": True},
        source_urls=["https://voltagepark.com/"], confidence=8.0),
    
    create_entity("Service", "Denvr Dataworks", "Canadian GPU cloud",
        attributes={"gpus": ["H100", "A100"], "h100_price_per_hr": 2.45, "region": "Canada"},
        source_urls=["https://denvrdataworks.com/"], confidence=7.5),
    
    create_entity("Service", "UpCloud", "European cloud with GPU offerings",
        attributes={"gpus": ["H100"], "h100_price_per_hr": 2.50, "region": "EU"},
        source_urls=["https://upcloud.com/"], confidence=7.5),
    
    create_entity("Service", "Koyeb", "Serverless GPU platform",
        attributes={"gpus": ["H100", "A100"], "serverless": True, "h100_price_per_hr": 2.50},
        source_urls=["https://www.koyeb.com/"], confidence=7.5),
    
    create_entity("Service", "Shadeform", "GPU marketplace aggregator",
        attributes={"gpus": ["H100", "A100", "RTX 4090"], "marketplace": True, "aggregator": True},
        source_urls=["https://shadeform.ai/"], confidence=8.0),
    
    create_entity("Service", "Prime Intellect", "Decentralized compute for AI training",
        attributes={"gpus": ["H100", "A100"], "decentralized": True, "focus": "training"},
        source_urls=["https://primeintellect.ai/"], confidence=7.5),
    
    create_entity("Service", "VastData", "Data platform with GPU compute",
        attributes={"gpus": ["H100", "A100"], "data_platform": True},
        source_urls=["https://vastdata.com/"], confidence=7.0),
    
    create_entity("Service", "Clore.ai", "P2P GPU marketplace with crypto payments, ultra-low fees (1.8%)",
        attributes={"gpus": ["RTX 4090", "RTX 3090", "H100", "A100", "RTX 5090"], "marketplace": True, "crypto_payments": True, "fee_percent": 1.8, "rtx4090_price_range": "0.10-0.25", "h100_price_range": "1.00-2.00", "a100_price_range": "0.70-1.00"},
        source_urls=["https://blog.clore.ai/gpu-cloud-pricing-comparison", "https://clore.ai/"], confidence=8.5),
    
    create_entity("Service", "Akash Network", "Decentralized GPU marketplace, blockchain governance, crypto payments",
        attributes={"gpus": ["H100", "A100", "RTX 4090"], "decentralized": True, "blockchain": True, "crypto_payments": True, "h100_avg_price": 1.15, "a100_avg_price": 0.77, "governance": "blockchain"},
        source_urls=["https://akash.network/", "https://gpuleaderboard.marktechpost.com/dashboard", "https://deploybase.ai/articles/h100-vastai"], confidence=8.0),
    
    create_entity("Service", "TensorDock", "GPU marketplace with enhanced SLAs vs pure P2P",
        attributes={"gpus": ["H100", "A100", "RTX 4090"], "marketplace": True, "enhanced_slas": True, "h100_price_per_hr": 2.25, "a100_price_range": "1.50-1.80"},
        source_urls=["https://tensordock.com/", "https://gpuleaderboard.marktechpost.com/dashboard"], confidence=8.0),
    
    create_entity("Service", "NScale", "European GPU cloud, available via Lightning AI",
        attributes={"gpus": ["H100", "A100"], "region": "EU", "available_via": ["Lightning AI"]},
        source_urls=["https://lightning.ai/pricing"], confidence=7.5),
    
    create_entity("Service", "Spheron Network", "Decentralized compute, compared to Cudo",
        attributes={"gpus": ["H100", "A100"], "decentralized": True},
        source_urls=["https://www.spheron.network/blog/cudo-compute-pricing-2026-gpu-cost-vs-spheron/"], confidence=7.0),
    
    create_entity("Service", "PowerGPU", "Fixed pricing at 70% of market median, no quotes",
        attributes={"gpus": ["H100", "A100"], "pricing_model": "fixed_70_percent_median", "interruptible_discount": "50%", "reserved_discount": "35%"},
        source_urls=["https://powergpu.io/alternatives/cudo-compute"], confidence=7.5),
    
    create_entity("Service", "LI Lium", "GPU marketplace/provider",
        attributes={"gpus": ["H100"], "h100_price_per_hr": 2.20},
        source_urls=["https://savrn.com/ai-index/companies/massed-compute"], confidence=7.0),
    
    create_entity("Service", "Vultr", "Cloud provider with HGX H100",
        attributes={"gpus": ["HGX H100"], "h100_price_per_hr": 2.30, "billing": "per_hour"},
        source_urls=["https://www.vultr.com/products/gpu/"], confidence=8.0),
    
    create_entity("Service", "Cirrascale", "HPC/AI cloud provider",
        attributes={"gpus": ["H100"], "h100_price_per_hr": 2.49, "cluster_sizes": "8x, 16-node+"},
        source_urls=["https://cirrascale.com/"], confidence=7.5),
    
    create_entity("Service", "DigitalOcean Paperspace (Gradient)", "DigitalOcean's Paperspace with Gradient notebooks and CORE GPU cloud",
        attributes={"gpus": ["H100", "A100", "V100", "RTX A6000", "A5000", "A4000", "RTX 5000", "RTX 4000", "P6000", "P5000", "P4000", "M4000"], "free_tier_gpus": ["M4000"], "pro_tier_gpus": ["P4000", "P5000", "RTX 4000", "RTX 5000", "A4000"], "growth_tier_gpus": ["A5000", "A6000", "A100-80G"], "h100_price_per_hr": 5.95, "a100_80gb_price_per_hr": 3.18, "a100_40gb_price_per_hr": 3.09, "monthly_plans": True, "storage_overage_per_gb": 0.29, "per_second_billing": False},
        source_urls=["https://docs.digitalocean.com/products/paperspace/pricing", "https://www.paperspace.com/pricing", "https://fastero.com/blog/paperspace-gradient"], confidence=9.5),
    
    create_entity("Service", "Lightning AI Studios", "PyTorch Lightning team platform, multi-cloud (AWS, GCP, Lightning, Lambda, Nebius, NScale), per-second billing",
        attributes={"gpus": ["T4", "L4", "L40S", "RTX Pro 6000", "A100 40GB", "A100 80GB", "H100 80GB", "H200 141GB"], "free_tier_credits": 30, "free_tier_gpu_hours_max": "80 (interruptible)", "free_studio_restart_hours": 4, "pro_monthly_usd": 20, "pro_annual_credits": 240, "billing": "per_second", "multi_cloud": True, "cloud_providers": ["AWS", "GCP", "Lightning", "Lambda", "Nebius", "NScale"], "persistent_storage_gb_free": 50, "ssh_access": True, "vscode_web": True, "collaboration": True},
        source_urls=["https://lightning.ai/pricing", "https://fastero.com/blog/lightning-ai-studio", "https://lightning.ai/docs/platform/overview/faq/billing"], confidence=9.5),
]

for e in additional_providers:
    kb.upsert_entity(e)

# Additional Hardware (if not already present)
additional_hardware = [
    create_entity("Hardware", "RTX 5090 32GB", "Next-gen consumer GPU, Blackwell architecture",
        attributes={"vram_gb": 32, "architecture": "Blackwell", "availability": "limited", "cloud_price_range": "0.25-0.60"},
        source_urls=["https://salad.com/pricing", "https://blog.clore.ai/gpu-cloud-pricing-comparison"], confidence=8.0),
    
    create_entity("Hardware", "RTX 5080 16GB", "Next-gen consumer GPU, Blackwell architecture",
        attributes={"vram_gb": 16, "architecture": "Blackwell", "cloud_price_range": "0.15-0.33"},
        source_urls=["https://salad.com/pricing", "https://deploybase.ai/articles/rtx-4090-vastai"], confidence=8.0),
    
    create_entity("Hardware", "B200 192GB", "Blackwell datacenter GPU",
        attributes={"vram_gb": 192, "architecture": "Blackwell", "hbm3e": True, "cloud_price_range": "6.00-8.99"},
        source_urls=["https://www.hyperstack.cloud/gpu-pricing", "https://www.runpod.io/pricing", "https://massedcompute.com/pricing"], confidence=8.5),
    
    create_entity("Hardware", "B300 288GB", "Blackwell Ultra datacenter GPU",
        attributes={"vram_gb": 288, "architecture": "Blackwell Ultra", "cloud_price_range": "7.40-8.99"},
        source_urls=["https://www.hyperstack.cloud/gpu-pricing", "https://massedcompute.com/pricing"], confidence=8.0),
    
    create_entity("Hardware", "GH200 96GB", "Grace Hopper Superchip",
        attributes={"vram_gb": 96, "architecture": "Grace Hopper", "cloud_price_range": "1.99"},
        source_urls=["https://deploybase.ai/articles/lambda-labs-gpu-pricing-2"], confidence=8.0),
    
    create_entity("Hardware", "MI300X 512GB", "AMD Instinct GPU",
        attributes={"vram_gb": 512, "architecture": "CDNA 3", "cloud_price_range": "15.00"},
        source_urls=["https://massedcompute.com/pricing"], confidence=8.0),
    
    create_entity("Hardware", "L40S 48GB", "Ada Lovelace datacenter GPU",
        attributes={"vram_gb": 48, "architecture": "Ada Lovelace", "cloud_price_range": "0.79-1.30", "inference_focused": True},
        source_urls=["https://www.runpod.io/pricing", "https://www.hyperstack.cloud/gpu-pricing", "https://www.cudocompute.com/blog/nvidia-l40s-and-a100-gpus-now-available-on-cudo-compute"], confidence=9.0),
    
    create_entity("Hardware", "RTX 6000 Ada 48GB", "Ada Lovelace professional GPU",
        attributes={"vram_gb": 48, "architecture": "Ada Lovelace", "cloud_price_range": "0.49-0.99"},
        source_urls=["https://www.runpod.io/pricing", "https://www.hyperstack.cloud/gpu-pricing", "https://massedcompute.com/pricing"], confidence=9.0),
    
    create_entity("Hardware", "RTX Pro 6000 SE 96GB", "Blackwell professional GPU",
        attributes={"vram_gb": 96, "architecture": "Blackwell", "cloud_price_range": "1.80-2.09"},
        source_urls=["https://www.hyperstack.cloud/gpu-pricing", "https://jarvislabs.ai/pricing"], confidence=8.5),
    
    create_entity("Hardware", "RTX 4080 Super 16GB", "Ada Lovelace consumer GPU",
        attributes={"vram_gb": 16, "architecture": "Ada Lovelace", "cloud_price_range": "0.13-0.22"},
        source_urls=["https://vast.ai/pricing", "https://salad.com/pricing"], confidence=8.5),
    
    create_entity("Hardware", "RTX 4070 Ti Super 16GB", "Ada Lovelace consumer GPU",
        attributes={"vram_gb": 16, "architecture": "Ada Lovelace", "cloud_price_range": "0.12-0.20"},
        source_urls=["https://vast.ai/pricing", "https://salad.com/pricing"], confidence=8.5),
    
    create_entity("Hardware", "RTX 3090 Ti 24GB", "Ampere consumer GPU",
        attributes={"vram_gb": 24, "architecture": "Ampere", "cloud_price_range": "0.07-0.20"},
        source_urls=["https://vast.ai/pricing", "https://salad.com/pricing"], confidence=9.0),
    
    create_entity("Hardware", "RTX A6000 48GB", "Ampere professional GPU",
        attributes={"vram_gb": 48, "architecture": "Ampere", "cloud_price_range": "0.20-0.89"},
        source_urls=["https://www.runpod.io/pricing", "https://www.hyperstack.cloud/gpu-pricing", "https://massedcompute.com/pricing", "https://jarvislabs.ai/pricing"], confidence=9.5),
    
    create_entity("Hardware", "A40 48GB", "Ampere datacenter GPU",
        attributes={"vram_gb": 48, "architecture": "Ampere", "cloud_price_range": "0.40-0.79"},
        source_urls=["https://www.runpod.io/pricing", "https://fluidstack.io/pricing", "https://www.cudocompute.com/blog/cudo-compute-boosts-gpu-fleet-more-nvidia-a40s-a6000s-and-v100s-now-available-to-power-ai-and-hpc-globally"], confidence=9.0),
    
    create_entity("Hardware", "A30 24GB", "Ampere datacenter GPU",
        attributes={"vram_gb": 24, "architecture": "Ampere", "cloud_price_range": "0.22-0.41", "inference_focused": True},
        source_urls=["https://www.runpod.io/pricing", "https://jarvislabs.ai/pricing"], confidence=8.5),
    
    create_entity("Hardware", "L40 48GB", "Ada Lovelace datacenter GPU",
        attributes={"vram_gb": 48, "architecture": "Ada Lovelace", "cloud_price_range": "0.80-1.00"},
        source_urls=["https://www.hyperstack.cloud/gpu-pricing", "https://massedcompute.com/pricing"], confidence=9.0),
    
    create_entity("Hardware", "V100 32GB", "Volta datacenter GPU",
        attributes={"vram_gb": 32, "architecture": "Volta", "cloud_price_range": "0.20-0.24"},
        source_urls=["https://vast.ai/pricing", "https://www.paperspace.com/pricing"], confidence=9.0),
    
    create_entity("Hardware", "P100 16GB", "Pascal datacenter GPU",
        attributes={"vram_gb": 16, "architecture": "Pascal", "cloud_price_range": "0.11-0.49"},
        source_urls=["https://cloud.google.com/spot-vms/pricing", "https://vast.ai/pricing"], confidence=8.5),
    
    create_entity("Hardware", "M4000 8GB", "Maxwell professional GPU (free tier on Paperspace)",
        attributes={"vram_gb": 8, "architecture": "Maxwell", "free_tier_paperspace": True, "memory_bandwidth_gbps": 192, "fp32_tflops": 2.6, "cuda_cores": 1664},
        source_urls=["https://blog.paperspace.com/gpu-benchmarking/", "https://www.paperspace.com/pricing"], confidence=9.5),
    
    create_entity("Hardware", "P4000 8GB", "Pascal professional GPU",
        attributes={"vram_gb": 8, "architecture": "Pascal", "memory_bandwidth_gbps": 243, "fp32_tflops": 5.3, "cuda_cores": 1792, "free_tier_paperspace_pro": True},
        source_urls=["https://blog.paperspace.com/gpu-benchmarking/", "https://www.paperspace.com/pricing"], confidence=9.0),
    
    create_entity("Hardware", "P5000 16GB", "Pascal professional GPU",
        attributes={"vram_gb": 16, "architecture": "Pascal", "memory_bandwidth_gbps": 288, "fp32_tflops": 8.9, "cuda_cores": 2560, "free_tier_paperspace_pro": True},
        source_urls=["https://blog.paperspace.com/gpu-benchmarking/", "https://www.paperspace.com/pricing"], confidence=9.0),
    
    create_entity("Hardware", "RTX 4000 8GB", "Turing professional GPU",
        attributes={"vram_gb": 8, "architecture": "Turing", "memory_bandwidth_gbps": 416, "fp32_tflops": 7.1, "cuda_cores": 2304, "free_tier_paperspace_pro": True},
        source_urls=["https://blog.paperspace.com/gpu-benchmarking/", "https://www.paperspace.com/pricing"], confidence=9.0),
    
    create_entity("Hardware", "RTX 5000 16GB", "Turing professional GPU",
        attributes={"vram_gb": 16, "architecture": "Turing", "memory_bandwidth_gbps": 448, "fp32_tflops": 11.15, "cuda_cores": 3072, "free_tier_paperspace_pro": True},
        source_urls=["https://blog.paperspace.com/gpu-benchmarking/", "https://www.paperspace.com/pricing"], confidence=9.0),
    
    create_entity("Hardware", "A5000 24GB", "Ampere professional GPU",
        attributes={"vram_gb": 24, "architecture": "Ampere", "cloud_price_range": "1.38"},
        source_urls=["https://www.paperspace.com/pricing", "https://www.runpod.io/pricing"], confidence=9.0),
    
    create_entity("Hardware", "A10 24GB", "Ampere datacenter GPU (similar to A10G)",
        attributes={"vram_gb": 24, "architecture": "Ampere", "cloud_price_range": "0.60-0.86"},
        source_urls=["https://inferencebench.io/providers/lambda", "https://deploybase.ai/articles/lambda-labs-gpu-pricing-2"], confidence=9.0),
]

for e in additional_hardware:
    kb.upsert_entity(e)

# Orchestration/Serverless
orchestration_entities = [
    create_entity("Service", "Runhouse", "Python functions on remote hardware, any cloud",
        attributes={"python_functions_remote": True, "any_cloud": True, "ssh": True, "cluster_management": True, "billing": "depends_on_underlying_cloud"},
        source_urls=["https://www.run.house/", "https://docs.run.house/"], confidence=8.5),
    
    create_entity("Service", "Baseten", "Truss models, autoscaling, per-second billing",
        attributes={"truss_models": True, "autoscaling": True, "per_second_billing": True, "a100_80gb_price_per_hr": 6.14},
        source_urls=["https://baseten.co/", "https://modal.com/blog/nvidia-a100-price-article"], confidence=8.0),
    
    create_entity("Service", "BentoML / Yatai", "Self-hosted model serving platform",
        attributes={"self_hosted": True, "model_serving": True, "bento_format": True},
        source_urls=["https://www.bentoml.com/", "https://yatai.bentoml.com/"], confidence=8.0),
    
    create_entity("Service", "Anyscale / Ray", "Managed Ray clusters for distributed compute",
        attributes={"managed_ray": True, "distributed_compute": True, "ray_framework": True},
        source_urls=["https://www.anyscale.com/", "https://www.ray.io/"], confidence=8.5),
    
    create_entity("Service", "vLLM / TGI / TensorRT-LLM", "Self-hosted inference engines on rented GPU",
        attributes={"inference_engines": True, "self_hosted_on_rented_gpu": True, "vllm": True, "tgi": True, "tensorrt_llm": True},
        source_urls=["https://github.com/vllm-project/vllm", "https://github.com/huggingface/text-generation-inference", "https://github.com/NVIDIA/TensorRT-LLM"], confidence=9.0),
    
    create_entity("Service", "Modal.com", "Serverless functions with GPU (A10G, A100, H100), per-second, Python SDK, great for batch",
        attributes={"billing": "per_second", "gpus": ["T4", "L4", "L40S", "A10", "A100 40GB", "A100 80GB", "H100", "H200", "B200", "B300", "RTX Pro 6000"], "python_sdk": True, "batch_processing": True, "ephemeral": True, "great_for_batch": True, "cold_start_ms": "<200", "free_credits_monthly_usd": 30, "starter_plan_free": True, "team_plan_usd_monthly": 250},
        source_urls=["https://modal.com/pricing", "https://modal.com/blog/nvidia-a10g-price-article", "https://modal.com/blog/nvidia-a100-price-article", "https://blog.imseankim.com/modal-labs-gpu-cloud-serverless-ai-inference-cost-savings", "https://dupple.com/learn/modal-pricing", "https://devshot.co/blog/modal-pricing", "https://www.beam.cloud/blog/modal-pricing-explained", "https://gpuhosted.com/en/modal-pricing-guide"], confidence=9.5),
    
    create_entity("Service", "Beam.cloud", "Serverless GPU functions, per-second, fast cold start",
        attributes={"billing": "per_second", "gpus": ["A10G", "A100", "H100"], "fast_cold_start": True, "python_sdk": True},
        source_urls=["https://beam.cloud/pricing", "https://docs.beam.cloud/"], confidence=9.0),
    
    create_entity("Service", "Banana.dev", "Serverless GPU, per-second",
        attributes={"billing": "per_second", "python_sdk": True, "gpus": ["A10G", "A100"]},
        source_urls=["https://banana.dev/pricing"], confidence=8.0),
    
    create_entity("Service", "Mystic.ai", "Serverless GPU inference",
        attributes={"billing": "per_second", "inference_focused": True},
        source_urls=["https://mystic.ai/pricing"], confidence=7.5),
    
    create_entity("Service", "Fal.ai", "Fast inference for Flux, video models, per-second",
        attributes={"billing": "per_second", "specialized": ["Flux", "video_models"], "fast_cold_start": True, "api": True},
        source_urls=["https://fal.ai/pricing", "https://fal.ai/docs"], confidence=9.0),
    
    create_entity("Service", "Segmind", "Serverless Stable Diffusion/video APIs",
        attributes={"billing": "per_prediction", "specialized": ["Stable Diffusion", "video"]},
        source_urls=["https://segmind.com/"], confidence=7.5),
    
    create_entity("Service", "Replicate", "Pay-per-prediction model hosting, thousands of models, API, cold starts",
        attributes={"billing": "per_prediction", "model_hosting": True, "api": True, "cold_starts": True, "thousands_of_models": True},
        source_urls=["https://replicate.com/pricing", "https://replicate.com/docs"], confidence=9.0),
    
    create_entity("Service", "Together AI", "Serverless Llama, Flux, etc., per-token, also GPU clusters",
        attributes={"billing": "per_token", "models": ["Llama", "Flux", "Mixtral"], "api": True, "serverless": True, "gpu_clusters": True},
        source_urls=["https://api.together.xyz/pricing", "https://docs.together.ai/"], confidence=9.0),
    
    create_entity("Service", "Fireworks AI", "Fast inference, per-token, function calling",
        attributes={"billing": "per_token", "fast_inference": True, "function_calling": True, "api": True},
        source_urls=["https://fireworks.ai/pricing", "https://docs.fireworks.ai/"], confidence=8.5),
    
    create_entity("Service", "Kaggle", "Free GPU (T4/P100 16GB, 30h/week), notebooks, competitions, data persistence via datasets",
        attributes={"billing": "free", "free_hours_per_week": 30, "gpus": ["T4", "P100"], "notebooks": True, "competitions": True, "datasets_persistence": True, "max_session_hours": "unknown", "internet_access": True},
        source_urls=["https://www.kaggle.com/settings", "https://www.kaggle.com/docs"], confidence=9.0),
    
    create_entity("Service", "Deepnote", "Collaborative notebooks, free tier + paid",
        attributes={"collaborative_notebooks": True, "free_tier": True, "paid_tier": True},
        source_urls=["https://deepnote.com/pricing"], confidence=7.5),
    
    create_entity("Service", "Hex", "Data notebooks, SQL + Python, free tier + paid",
        attributes={"data_notebooks": True, "sql_python": True, "free_tier": True, "paid_tier": True},
        source_urls=["https://hex.tech/pricing"], confidence=7.5),
    
    create_entity("Service", "Noteable", "Collaborative notebooks, free tier + paid",
        attributes={"collaborative_notebooks": True, "free_tier": True, "paid_tier": True},
        source_urls=["https://noteable.io/pricing"], confidence=7.5),
    
    create_entity("Service", "Databricks Community Edition", "Free Databricks for learning",
        attributes={"free_tier": True, "databricks": True, "spark": True},
        source_urls=["https://community.cloud.databricks.com/"], confidence=7.5),
]

for e in orchestration_entities:
    kb.upsert_entity(e)

# ============================================================
# TRIPLETS: Provider -> GPU (additional)
# ============================================================

def add_provider_gpu_triplets(provider_name, gpu_names, confidence=8.5, source_url=""):
    provider = kb.find_entities(type_="Service", name_contains=provider_name)
    if not provider:
        return
    provider = provider[0]
    for gpu_name in gpu_names:
        gpu = kb.find_entities(type_="Hardware", name_contains=gpu_name)
        if gpu:
            kb.upsert_triplet(create_triplet(provider.id, "provides_gpu", gpu[0].id, confidence=confidence, source_url=source_url))

# Thunder Compute
add_provider_gpu_triplets("Thunder Compute", ["A100 80GB", "H100 80GB"], source_url="https://gpuleaderboard.marktechpost.com/dashboard")

# CoreWeave
add_provider_gpu_triplets("CoreWeave", ["H100 80GB", "A100 80GB", "L40S 48GB", "B200 192GB"], source_url="https://www.coreweave.com/pricing")

# Nebius AI
add_provider_gpu_triplets("Nebius AI", ["H200 141GB", "H100 80GB", "A100 80GB", "L40S 48GB"], source_url="https://nebius.com/")

# Oracle Cloud
add_provider_gpu_triplets("Oracle Cloud Infrastructure (OCI)", ["H100 80GB", "A100 80GB"], source_url="https://www.oracle.com/cloud/gpu/")

# Crusoe Cloud
add_provider_gpu_triplets("Crusoe Cloud", ["H100 80GB", "A100 80GB", "L40S 48GB", "B200 192GB"], source_url="https://crusoecloud.com/")

# Verda
add_provider_gpu_triplets("Verda (ex-DataCrunch)", ["H100 80GB", "A100 80GB", "L40S 48GB"], source_url="https://datacrunch.io/")

# OpenRelay
add_provider_gpu_triplets("OpenRelay", ["RTX 4090 24GB", "RTX 3090 24GB"], source_url="https://openrelay.inc/blog/gpu-cloud-pricing-comparison")

# Clore.ai
add_provider_gpu_triplets("Clore.ai", ["RTX 4090 24GB", "RTX 3090 24GB", "RTX 5090 32GB", "H100 80GB", "A100 80GB"], source_url="https://blog.clore.ai/gpu-cloud-pricing-comparison")

# Akash Network
add_provider_gpu_triplets("Akash Network", ["H100 80GB", "A100 80GB", "RTX 4090 24GB"], source_url="https://akash.network/")

# TensorDock
add_provider_gpu_triplets("TensorDock", ["H100 80GB", "A100 80GB", "RTX 4090 24GB"], source_url="https://tensordock.com/")

# NScale
add_provider_gpu_triplets("NScale", ["H100 80GB", "A100 80GB"], source_url="https://lightning.ai/pricing")

# Spheron
add_provider_gpu_triplets("Spheron Network", ["H100 80GB", "A100 80GB"], source_url="https://www.spheron.network/")

# Vultr
add_provider_gpu_triplets("Vultr", ["H100 80GB"], source_url="https://www.vultr.com/products/gpu/")

# Cirrascale
add_provider_gpu_triplets("Cirrascale", ["H100 80GB"], source_url="https://cirrascale.com/")

# UpCloud
add_provider_gpu_triplets("UpCloud", ["H100 80GB"], source_url="https://upcloud.com/")

# Koyeb
add_provider_gpu_triplets("Koyeb", ["H100 80GB", "A100 80GB"], source_url="https://www.koyeb.com/")

# Shadeform
add_provider_gpu_triplets("Shadeform", ["H100 80GB", "A100 80GB", "RTX 4090 24GB"], source_url="https://shadeform.ai/")

# Prime Intellect
add_provider_gpu_triplets("Prime Intellect", ["H100 80GB", "A100 80GB"], source_url="https://primeintellect.ai/")

# VastData
add_provider_gpu_triplets("VastData", ["H100 80GB", "A100 80GB"], source_url="https://vastdata.com/")

# DigitalOcean Paperspace
add_provider_gpu_triplets("DigitalOcean Paperspace (Gradient)", ["H100 80GB", "A100 80GB", "A100 40GB", "V100 32GB", "RTX A6000 48GB", "A5000 24GB", "A4000 16GB", "RTX 5000 16GB", "RTX 4000 8GB", "P6000 24GB", "P5000 16GB", "P4000 8GB", "M4000 8GB"], source_url="https://docs.digitalocean.com/products/paperspace/pricing")

# Lightning AI Studios
add_provider_gpu_triplets("Lightning AI Studios", ["T4 16GB", "L4 24GB", "L40S 48GB", "RTX Pro 6000 SE 96GB", "A100 40GB", "A100 80GB", "H100 80GB", "H200 141GB"], source_url="https://lightning.ai/pricing")

# Modal
add_provider_gpu_triplets("Modal.com", ["T4 16GB", "L4 24GB", "L40S 48GB", "A10 24GB", "A100 40GB", "A100 80GB", "H100 80GB", "H200 141GB", "B200 192GB", "B300 288GB", "RTX Pro 6000 SE 96GB"], source_url="https://modal.com/pricing")

# Beam
add_provider_gpu_triplets("Beam.cloud", ["A10G 24GB", "A100 80GB", "H100 80GB"], source_url="https://beam.cloud/pricing")

# Banana
add_provider_gpu_triplets("Banana.dev", ["A10G 24GB", "A100 80GB"], source_url="https://banana.dev/pricing")

# Fal.ai
add_provider_gpu_triplets("Fal.ai", ["A10G 24GB", "A100 80GB", "H100 80GB"], source_url="https://fal.ai/pricing")

# Replicate (model hosting, not raw GPU - but they run on GPUs)
# Together AI
add_provider_gpu_triplets("Together AI", ["H100 80GB", "A100 80GB"], source_url="https://api.together.xyz/pricing")

# Fireworks AI
# Mystic.ai

# Kaggle
add_provider_gpu_triplets("Kaggle", ["T4 16GB", "V100 16GB"], source_url="https://www.kaggle.com/settings")

# ============================================================
# TRIPLETS: Provider -> Pricing Details
# ============================================================

pricing_triplets = [
    # Colab
    ("Google Colab Free", "compute_units_per_hour_t4", "1.19"),
    ("Google Colab Free", "max_session_hours", "12"),
    ("Google Colab Free", "idle_timeout_minutes", "90"),
    ("Google Colab Free", "background_execution", "false"),
    ("Google Colab Pro", "monthly_cost_usd", "9.99"),
    ("Google Colab Pro", "included_cu", "100"),
    ("Google Colab Pro+", "monthly_cost_usd", "49.99"),
    ("Google Colab Pro+", "included_cu", "500"),
    ("Google Colab Pro+", "background_execution", "true"),
    ("Google Colab Pro+", "max_session_hours", "24"),
    ("Google Colab Pay As You Go", "cost_per_100_cu_usd", "10"),
    ("Google Colab Enterprise", "billing", "per_second_gce_rates"),
    ("Google Colab Enterprise", "management_fee_per_vcpu_hour", "0.0063"),
    ("Google Colab Enterprise", "management_fee_per_gpu_hour_t4", "0.035"),
    ("Google Colab Enterprise", "management_fee_per_gpu_hour_premium", "0.25"),
    ("Google Colab Enterprise", "idle_shutdown_minutes", "180"),
    ("Google Colab Enterprise", "max_runtime_hours", "18"),
    ("Google Colab Enterprise", "vpc_support", "true"),
    ("Google Colab Enterprise", "iam_support", "true"),
    
    # RunPod
    ("RunPod", "billing", "per_second"),
    ("RunPod", "community_cloud_rtx3090_price", "0.22"),
    ("RunPod", "community_cloud_rtx4090_price", "0.34"),
    ("RunPod", "secure_cloud_rtx4090_price", "0.44"),
    ("RunPod", "secure_cloud_a100_80gb_price", "1.39"),
    ("RunPod", "secure_cloud_h100_pcie_price", "2.89"),
    ("RunPod", "serverless_a100_flex_price", "2.72"),
    ("RunPod", "serverless_h100_flex_price", "4.18"),
    ("RunPod", "storage_network_volume_under_1tb_per_gb_month", "0.07"),
    ("RunPod", "storage_network_volume_over_1tb_per_gb_month", "0.05"),
    ("RunPod", "no_egress_fees", "true"),
    
    # Vast.ai
    ("Vast.ai", "billing", "per_minute"),
    ("Vast.ai", "marketplace", "true"),
    ("Vast.ai", "rtx4090_price_range", "0.17-0.69"),
    ("Vast.ai", "rtx3090_price_range", "0.10-0.29"),
    ("Vast.ai", "a100_sxm4_price_range", "0.47-1.75"),
    ("Vast.ai", "h100_sxm_price_range", "2.13-2.67"),
    ("Vast.ai", "reliability_score", "true"),
    ("Vast.ai", "dlperf_benchmark", "true"),
    
    # Lambda Labs
    ("Lambda Labs", "billing", "per_second"),
    ("Lambda Labs", "a10_price", "0.60"),
    ("Lambda Labs", "a100_80gb_price", "1.79"),
    ("Lambda Labs", "a100_40gb_price", "1.29"),
    ("Lambda Labs", "h100_sxm_price", "2.49"),
    ("Lambda Labs", "h100_pcie_price", "2.86"),
    ("Lambda Labs", "b200_sxm_price", "4.99"),
    ("Lambda Labs", "free_egress", "true"),
    ("Lambda Labs", "reserved_discount_1yr", "0.30"),
    ("Lambda Labs", "reserved_discount_3yr", "0.40"),
    
    # Jarvis Labs
    ("Jarvis Labs", "billing", "per_minute"),
    ("Jarvis Labs", "l4_price", "0.44"),
    ("Jarvis Labs", "a100_80gb_price", "1.49"),
    ("Jarvis Labs", "a100_40gb_price", "0.89"),
    ("Jarvis Labs", "h100_sxm_price", "3.49"),
    ("Jarvis Labs", "h200_sxm_price", "4.59"),
    ("Jarvis Labs", "rtx_pro_6000_price", "2.19"),
    ("Jarvis Labs", "spot_discount_h100", "0.56"),
    ("Jarvis Labs", "spot_discount_a100", "0.40"),
    ("Jarvis Labs", "free_egress", "true"),
    ("Jarvis Labs", "location", "India"),
    
    # Massed Compute
    ("Massed Compute", "billing", "per_hour"),
    ("Massed Compute", "a100_sxm4_price", "1.38"),
    ("Massed Compute", "a100_pcie_price", "1.20"),
    ("Massed Compute", "h100_sxm5_price", "3.14"),
    ("Massed Compute", "h100_nvl_price", "3.11"),
    ("Massed Compute", "h100_pcie_price", "2.35"),
    ("Massed Compute", "rtx_a6000_price", "0.57"),
    ("Massed Compute", "no_bandwidth_charges", "true"),
    ("Massed Compute", "nvidia_preferred_partner", "true"),
    
    # Hyperstack
    ("Hyperstack", "billing", "per_minute"),
    ("Hyperstack", "a100_sxm_price", "1.60"),
    ("Hyperstack", "a100_pcie_price", "1.35"),
    ("Hyperstack", "a100_nvlink_price", "1.40"),
    ("Hyperstack", "h100_sxm_price", "3.20"),
    ("Hyperstack", "h100_nvlink_price", "2.60"),
    ("Hyperstack", "h100_pcie_price", "2.50"),
    ("Hyperstack", "rtx_a6000_price", "0.50"),
    ("Hyperstack", "l40_price", "1.00"),
    ("Hyperstack", "a4000_price", "0.15"),
    ("Hyperstack", "reserved_a100_price", "0.95"),
    ("Hyperstack", "reserved_h100_price", "1.75"),
    ("Hyperstack", "spot_a100_price", "1.08"),
    ("Hyperstack", "spot_h100_pcie_price", "1.52"),
    ("Hyperstack", "free_egress", "true"),
    ("Hyperstack", "kubernetes_support", "true"),
    ("Hyperstack", "terraform_support", "true"),
    
    # FluidStack
    ("FluidStack", "billing", "per_hour"),
    ("FluidStack", "rtx_4090_price", "0.80"),
    ("FluidStack", "a100_80gb_price", "1.79"),
    ("FluidStack", "h100_sxm_price", "3.19"),
    ("FluidStack", "h100_pcie_price", "2.89"),
    ("FluidStack", "a100_40gb_price", "1.35"),
    ("FluidStack", "l40s_price", "1.30"),
    ("FluidStack", "free_egress", "true"),
    ("FluidStack", "vpn_access", "true"),
    
    # Cudo Compute
    ("Cudo Compute", "h100_sxm_price", "1.79"),
    ("Cudo Compute", "l40s_price", "0.87"),
    ("Cudo Compute", "a100_pcie_price", "1.35"),
    ("Cudo Compute", "pricing_page_quote_only", "true"),
    ("Cudo Compute", "api_has_rates", "true"),
    ("Cudo Compute", "renewable_energy", "true"),
    
    # SaladCloud
    ("SaladCloud", "billing", "per_hour"),
    ("SaladCloud", "rtx_4090_batch_price", "0.16"),
    ("SaladCloud", "rtx_3090_batch_price", "0.09"),
    ("SaladCloud", "rtx_5090_batch_price", "0.25"),
    ("SaladCloud", "four_tier_pricing", "true"),
    ("SaladCloud", "distributed_consumer_gpus", "true"),
    ("SaladCloud", "provider_count", "450000"),
    ("SaladCloud", "max_vram_gb", "24"),
    ("SaladCloud", "l40s_secure_price", "0.32"),
    ("SaladCloud", "a100_40gb_secure_price", "0.40"),
    ("SaladCloud", "a100_80gb_secure_price", "0.50"),
    ("SaladCloud", "no_cold_boot_charge", "true"),
    
    # Paperspace
    ("DigitalOcean Paperspace (Gradient)", "h100_price", "5.95"),
    ("DigitalOcean Paperspace (Gradient)", "a100_80gb_price", "3.18"),
    ("DigitalOcean Paperspace (Gradient)", "a100_40gb_price", "3.09"),
    ("DigitalOcean Paperspace (Gradient)", "free_tier_gpu", "M4000"),
    ("DigitalOcean Paperspace (Gradient)", "pro_monthly_usd", "8"),
    ("DigitalOcean Paperspace (Gradient)", "growth_monthly_usd", "39"),
    ("DigitalOcean Paperspace (Gradient)", "storage_overage_per_gb", "0.29"),
    ("DigitalOcean Paperspace (Gradient)", "auto_shutdown_free_hours", "6"),
    
    # Lightning AI
    ("Lightning AI Studios", "billing", "per_second"),
    ("Lightning AI Studios", "free_tier_credits", "30"),
    ("Lightning AI Studios", "free_studio_restart_hours", "4"),
    ("Lightning AI Studios", "t4_price", "0.55"),
    ("Lightning AI Studios", "l4_price", "0.79"),
    ("Lightning AI Studios", "l40s_price", "3.54"),
    ("Lightning AI Studios", "a100_40gb_price", "2.19"),
    ("Lightning AI Studios", "h100_price", "5.45"),
    ("Lightning AI Studios", "h200_price", "4.50"),
    ("Lightning AI Studios", "multi_cloud", "true"),
    ("Lightning AI Studios", "ssh_access", "true"),
    ("Lightning AI Studios", "vscode_web", "true"),
    ("Lightning AI Studios", "pro_monthly_annual_usd", "20"),
    
    # Modal
    ("Modal.com", "billing", "per_second"),
    ("Modal.com", "t4_price_per_sec", "0.000164"),
    ("Modal.com", "l4_price_per_sec", "0.000222"),
    ("Modal.com", "a10_price_per_sec", "0.000306"),
    ("Modal.com", "a100_40gb_price_per_sec", "0.000583"),
    ("Modal.com", "a100_80gb_price_per_sec", "0.000694"),
    ("Modal.com", "h100_price_per_sec", "0.001097"),
    ("Modal.com", "h200_price_per_sec", "0.001261"),
    ("Modal.com", "b200_price_per_sec", "0.001736"),
    ("Modal.com", "cpu_core_per_sec", "0.0000131"),
    ("Modal.com", "memory_per_gib_sec", "0.00000222"),
    ("Modal.com", "free_credits_monthly_usd", "30"),
    ("Modal.com", "cold_start_ms", "200"),
    
    # AWS
    ("AWS Spot Instances", "g4dn_xlarge_t4_price", "0.53"),
    ("AWS Spot Instances", "g5_xlarge_a10g_price", "1.10"),
    ("AWS Spot Instances", "p3_2xlarge_v100_price", "3.06"),
    ("AWS Spot Instances", "p4d_24xlarge_a100_8gpu_price", "32.77"),
    ("AWS Spot Instances", "p5_48xlarge_h100_8gpu_price", "98.32"),
    ("AWS Spot Instances", "spot_discount_g5", "0.60-0.70"),
    ("AWS Spot Instances", "spot_discount_p4d", "0.50-0.70"),
    ("AWS Spot Instances", "spot_discount_p5", "0.50-0.70"),
    ("AWS Spot Instances", "savings_plan_1yr_discount", "0.31"),
    ("AWS Spot Instances", "savings_plan_3yr_discount", "0.31"),
    ("AWS Spot Instances", "capacity_blocks_available", "true"),
    
    # GCP
    ("GCP Preemptible/Spot VMs", "t4_spot_price", "0.1986"),
    ("GCP Preemptible/Spot VMs", "v100_spot_price", "1.48"),
    ("GCP Preemptible/Spot VMs", "a100_80gb_spot_price", "2.35"),
    ("GCP Preemptible/Spot VMs", "a100_40gb_spot_price", "1.76"),
    ("GCP Preemptible/Spot VMs", "spot_discount_up_to", "0.91"),
    ("GCP Preemptible/Spot VMs", "committed_use_discount_1yr", "0.40"),
    ("GCP Preemptible/Spot VMs", "committed_use_discount_3yr", "0.49"),
    ("GCP Preemptible/Spot VMs", "egress_per_gb", "0.12"),
    
    # Azure
    ("Azure Spot VMs", "spot_discount_up_to", "0.90"),
    ("Azure Spot VMs", "nd_h100_spot_price", "17.70"),
    ("Azure Spot VMs", "nd_h100_ondemand_price", "88.49"),
    ("Azure Spot VMs", "nc_a100_spot_price", "0.6788"),
    ("Azure Spot VMs", "savings_plan_1yr_discount", "0.17"),
    ("Azure Spot VMs", "savings_plan_3yr_discount", "0.28"),
    ("Azure Spot VMs", "egress_per_gb", "0.02"),
    
    # Clore.ai
    ("Clore.ai", "fee_percent", "1.8"),
    ("Clore.ai", "rtx4090_price_range", "0.10-0.25"),
    ("Clore.ai", "h100_price_range", "1.00-2.00"),
    ("Clore.ai", "a100_price_range", "0.70-1.00"),
    ("Clore.ai", "crypto_payments", "true"),
    
    # Akash Network
    ("Akash Network", "h100_avg_price", "1.15"),
    ("Akash Network", "a100_avg_price", "0.77"),
    ("Akash Network", "blockchain_governance", "true"),
    ("Akash Network", "crypto_payments", "true"),
    
    # SkyPilot
    ("SkyPilot", "multi_cloud", "true"),
    ("SkyPilot", "auto_failover", "true"),
    ("SkyPilot", "spot_support", "true"),
    ("SkyPilot", "supported_clouds", "20+"),
    ("SkyPilot", "byoc", "true"),
    ("SkyPilot", "kubernetes_support", "true"),
    ("SkyPilot", "slurm_support", "true"),
    
    # Runhouse
    ("Runhouse", "python_functions_remote", "true"),
    ("Runhouse", "any_cloud", "true"),
]

for provider_name, attr, value in pricing_triplets:
    provider = kb.find_entities(type_="Service", name_contains=provider_name)
    if provider:
        kb.upsert_triplet(create_triplet(provider[0].id, f"pricing_{attr}", None, object_value=str(value), confidence=8.5, source_url="websearch_results_2024_2025"))

# ============================================================
# TRIPLETS: Pipeline Requirements -> Hardware Suitability
# ============================================================

pipeline_req = kb.find_entities(type_="Concept", name_contains="Local AI Studio Pipeline Requirements")[0]

suitability = [
    ("T4 16GB", "insufficient_vram", "Only 16GB VRAM, MatAnyone2 needs 16GB+ recommended, no bfloat16"),
    ("V100 16GB", "insufficient_vram", "Only 16GB VRAM, older Volta architecture"),
    ("V100 32GB", "marginal", "32GB VRAM helps but older architecture, no bfloat16"),
    ("L4 24GB", "suitable_inference", "24GB VRAM, Ada Lovelace, bfloat16, good for inference, 2.4 CU/hr on Colab"),
    ("A10G 24GB", "suitable_inference", "24GB VRAM, Ampere, good for inference, $0.75-1.10/hr"),
    ("A100 40GB", "suitable_training", "40GB VRAM, Ampere, bfloat16, MIG support, $1.29-3.67/hr"),
    ("A100 80GB", "optimal", "80GB VRAM, Ampere, bfloat16, MIG, NVLink, best for IC-Light + full pipeline, $1.49-5.03/hr"),
    ("H100 80GB", "optimal_plus", "80GB VRAM, Hopper, 3TB/s bandwidth, best for large model training, $1.99-6.88/hr"),
    ("RTX 3090 24GB", "budget_option", "24GB VRAM, Ampere, consumer GPU, cheapest at $0.09-0.22/hr on Vast/Salad"),
    ("RTX 4090 24GB", "best_consumer", "24GB VRAM, Ada Lovelace, best consumer GPU performance, $0.16-0.69/hr"),
    ("RTX 6000 Ada 48GB", "professional_48gb", "48GB VRAM, Ada Lovelace, professional, $0.49-0.99/hr"),
    ("L40S 48GB", "inference_optimized", "48GB VRAM, Ada Lovelace, inference focused, $0.79-1.30/hr"),
    ("RTX Pro 6000 SE 96GB", "blackwell_pro", "96GB VRAM, Blackwell, $1.80-2.09/hr"),
    ("B200 192GB", "blackwell_frontier", "192GB VRAM, Blackwell, frontier training, $6.00-8.99/hr"),
]

for gpu_name, suitability_level, notes in suitability:
    gpu = kb.find_entities(type_="Hardware", name_contains=gpu_name)
    if gpu:
        kb.upsert_triplet(create_triplet(pipeline_req.id, f"gpu_suitability_{suitability_level}", gpu[0].id, confidence=8.0, evidence=notes, source_url="research_analysis"))

# ============================================================
# DECISION MATRIX DOCUMENT
# ============================================================

decision_matrix_content = """# Decision Matrix: Remote GPU Options for Local AI Studio Pipeline

## Pipeline Requirements Summary
- **Models**: MatAnyone2 (2-4GB), GroundingDINO (1GB), SAM 2.1 (1GB), faster-whisper large-v3-turbo (3GB), ClearVoice (1GB), Depth-Anything-V2 (0.5GB), IC-Light+RealisticVision (8-12GB), MediaPipe (4MB)
- **Total Model Cache**: 15-25 GB
- **VRAM Requirements**: 
  - Minimum: 8 GB (bare minimum, will be slow)
  - Recommended: 16 GB (comfortable for MatAnyone2 at max_size=720)
  - Optimal: 24 GB (allows larger max_size, IC-Light possible)
  - Maximum: 48+ GB (IC-Light + everything loaded simultaneously)
- **CUDA**: 12.x required (PyTorch cu128), Maxwell sm_50 NOT supported
- **Processing Time**: ~40 sec for 1080p on 16GB VRAM (per skill doc)
- **Storage**: Input video 1-10 GB, intermediate frames, output

## Option Comparison Table

| Option | GPU Choices (VRAM) | Cost/hr (Best GPU for Pipeline) | Billing | Persistence | Reliability | Setup Complexity | Best For |
|--------|-------------------|--------------------------------|---------|-------------|-------------|------------------|----------|
| **Google Colab Pro+** | T4(16), L4(24), A100(40/80) | A100 80GB: ~$0.75/hr (CU-based) | Compute Units | Google Drive / GCS | Medium (preemption) | Low (notebook) | Experimentation, dev, <24hr jobs |
| **RunPod Secure Cloud** | RTX 4090(24), A100(80), H100(80) | A100 80GB: $1.39/hr | Per-second | Network volumes ($0.05-0.07/GB/mo) | High (99.99%) | Low (templates, SSH, Jupyter) | **Production, batch, best balance** |
| **RunPod Community** | RTX 3090(24), RTX 4090(24), A100(80) | A100 80GB: $0.89/hr (spot) | Per-second | Network volumes | Medium (host-dependent) | Low | Budget production, dev |
| **Vast.ai** | RTX 3090(24), RTX 4090(24), A100(80), H100(80) | A100 80GB: $0.63-1.79/hr | Per-minute | Host-dependent | Low-Medium (marketplace) | Medium (bidding, Docker) | **Cheapest for flexible workloads** |
| **Lambda Labs** | A10(24), A100(40/80), H100(80) | A100 80GB: $1.79/hr | Per-second | Persistent storage | High (99.9% SLA) | Low (1-click Jupyter) | **Research teams, simple UX** |
| **Jarvis Labs** | L4(24), A100(40/80), H100(80) | A100 80GB: $1.49/hr | Per-minute | Persistent volumes | High | Low (Jupyter, VS Code, SSH) | **Budget A100, Indian region** |
| **Massed Compute** | A100(80), H100(80), RTX A6000(48) | A100 80GB: $1.38/hr | Per-hour | Included storage | High (NVIDIA partner) | Medium | **UK/EU, no bandwidth fees** |
| **Hyperstack** | A100(80), H100(80), L40(48), RTX A6000(48) | A100 80GB: $1.35/hr | Per-minute | Included | High | Low (K8s, Terraform) | **EU, per-min billing, K8s** |
| **FluidStack** | RTX 4090(24), A100(80), H100(80) | A100 80GB: $1.79/hr | Per-hour | NVMe storage | Medium | Medium (API-first) | **Variable pricing, clusters** |
| **Cudo Compute** | L40S(48), A100(80), H100(80) | A100 80GB: ~$1.35/hr | Per-hour (quote for clusters) | Not published | High (ISO 27001) | Medium (quote-gated) | **Enterprise, green energy** |
| **SaladCloud** | RTX 3090/4090(24), L40S(48), A100(80) | A100 80GB Secure: $0.50/hr | Per-hour | Container-based | Low-Medium (distributed) | Medium (container engine) | **Cheapest inference, batch** |
| **Paperspace Gradient** | M4000(8), A100(40/80), H100(80) | A100 80GB: $3.18/hr | Per-hour + sub | Persistent storage | High | Low (notebooks) | **Interactive dev, free tier M4000** |
| **Lightning AI Studios** | T4(16), L4(24), L40S(48), A100(40/80), H100(80), H200(141) | A100 80GB: $1.85-2.19/hr | Per-second | 50-200GB persistent | High | Low (VS Code, SSH) | **Multi-cloud, PyTorch Lightning users** |
| **Modal.com** | T4(16), L4(24), A10(24), A100(40/80), H100(80), H200(141), B200(192) | A100 80GB: $2.50/hr | Per-second | Ephemeral (volumes $0.09/GB/mo) | High | Low (Python SDK) | **Batch processing, spiky workloads** |
| **Beam.cloud** | A10G(24), A100(80), H100(80) | A100 80GB: ~$2.50/hr | Per-second | Ephemeral | High | Low (Python SDK) | **Fast cold start serverless** |
| **AWS Spot** | T4(16), A10G(24), V100(16), A100(40), H100(80) | A100 40GB: ~$4.10/hr (8-GPU node) | Per-second | EBS volumes | High (but spot interruption) | High (full AWS) | **Enterprise, existing AWS infra** |
| **GCP Spot** | T4(16), V100(16), A100(40/80), L4(24) | A100 80GB: ~$2.35/hr | Per-second | Persistent disks | High (but preemption) | High (full GCP) | **Enterprise, existing GCP infra** |
| **Azure Spot** | T4(16), A10G(24), A100(80) | A100 80GB: ~$0.68/hr (spot) | Per-second | Managed disks | High (but eviction) | High (full Azure) | **Enterprise, existing Azure infra** |
| **Colab Enterprise** | T4(16), L4(24), A100(40/80), H100(80) | A100 80GB: ~$4-5/hr (incl. mgmt fees) | Per-second (GCE rates) | GCS buckets | High | Medium (Vertex AI) | **Enterprise, compliance, VPC/IAM** |

## Top 3 Recommendations for This Pipeline

### 1. **RunPod Secure Cloud** (Best Overall Balance)
- **GPU**: A100 80GB SXM at $1.39/hr (or H100 at $2.89/hr for faster processing)
- **Why**: Per-second billing, persistent network volumes ($0.05/GB/mo), 99.99% uptime, templates for fast setup, SSH/Jupyter/HTTP access, free egress, supports all pipeline models including IC-Light
- **Setup**: Use RunPod template with PyTorch 2.x + CUDA 12.8, mount network volume for model cache, run `studio.ps1` via SSH
- **Estimated Cost**: 1 hour 1080p video = ~40 sec processing = $0.015 on A100; with model loading + overhead ~$0.05-0.10 per video

### 2. **Vast.ai** (Cheapest for Fault-Tolerant Workloads)
- **GPU**: A100 80GB PCIe at ~$0.87/hr (spot) or RTX 4090 at $0.40/hr
- **Why**: 60-80% cheaper than managed clouds, per-minute bidding, direct SSH, Docker support
- **Caveats**: Variable reliability (check uptime score >96%), interruptible instances can be terminated, no guaranteed persistence
- **Best For**: Batch processing with checkpointing, development, cost-sensitive projects
- **Setup**: Bid for A100 80GB with >96% uptime score, use Docker image with pre-installed dependencies, implement hourly checkpointing to persistent volume

### 3. **Lambda Labs** (Best UX for Research Teams)
- **GPU**: A100 80GB at $1.79/hr (SXM, NVLink for multi-GPU)
- **Why**: 1-click Jupyter, persistent storage included, Lambda Stack (pre-configured PyTorch/CUDA), 99.9% SLA, free egress, simple per-second billing
- **Caveats**: More expensive than RunPod/Vast, limited consumer GPUs, capacity constraints during peak
- **Setup**: Launch 1-click Jupyter instance, clone repo, run pipeline directly in notebook or via SSH
- **Estimated Cost**: Similar to RunPod, slightly higher hourly but less setup time

## Cost Estimation for 1 Hour of 1080p Video Processing

| Component | Time | A100 80GB ($1.39/hr) | RTX 4090 ($0.44/hr) | H100 80GB ($2.89/hr) |
|-----------|------|---------------------|---------------------|---------------------|
| Model Download (first run) | ~5 min | $0.12 | $0.04 | $0.24 |
| MatAnyone2 (max_size=720) | ~40 sec | $0.015 | $0.005 | $0.032 |
| Face Enhancement | ~30 sec | $0.012 | $0.004 | $0.024 |
| Audio Enhancement (ClearVoice) | ~20 sec | $0.008 | $0.002 | $0.016 |
| Whisper Transcription | ~15 sec | $0.006 | $0.002 | $0.012 |
| Assembly (ffmpeg NVENC) | ~10 sec | $0.004 | $0.001 | $0.008 |
| **Total (warm cache)** | ~2 min | **$0.046** | **$0.014** | **$0.092** |
| **Total (cold start)** | ~7 min | **$0.16** | **$0.05** | **$0.34** |

**Monthly Projection** (10 videos/day, 30 days):
- RunPod A100: ~$14-50/month (depending on cache reuse)
- Vast.ai RTX 4090: ~$4-15/month
- Lambda A100: ~$18-60/month
- Modal (serverless, spiky): ~$10-30/month (pay only for actual compute seconds)

## Google Colab Specific Analysis

### Can Colab Run This Pipeline?
- **Free Tier**: T4 16GB only, 12hr max, no background, frequent preemption → **NOT RECOMMENDED** for production
- **Pro/Pro+**: L4 24GB ($0.48/hr equivalent) or A100 40/80GB ($0.54-0.75/hr equivalent) → **VIABLE** for development and short runs
- **Limitations**: 
  - Max 24hr session (Pro+), 12hr (Pro/Free)
  - No persistent filesystem (must sync to Drive/GCS)
  - Compute Units expire monthly (Pro/Pro+)
  - A100 availability not guaranteed (falls back to V100/L4)
  - No SSH, limited terminal (Pro+ only)
  - CU costs: 100 CU = $10, A100 80GB = 7.52 CU/hr = $0.75/hr
- **Workarounds**: 
  - Mount Google Drive for model persistence (`/content/drive`)
  - Use `HF_HUB_OFFLINE=1` after first download
  - Checkpoint every 30 min to Drive
  - Use Colab Pro+ for 24hr + background execution
  - Consider Colab Enterprise for production (VPC, IAM, no session limits)

### Colab vs RunPod Cost Comparison (A100 80GB equivalent)
| Metric | Colab Pro+ | RunPod Secure |
|--------|-----------|---------------|
| Hourly Rate | ~$0.75 (CU-based) | $1.39 |
| Max Session | 24 hours | Unlimited |
| Background | Yes (Pro+) | Yes (SSH/tmux) |
| Persistence | Drive/GCS sync | Network volume ($0.05/GB/mo) |
| SSH Access | No | Yes |
| GPU Guaranteed | No (fallback) | Yes |
| Setup Time | Low (notebook) | Low (template) |
| **Effective Cost/Video** | ~$0.08 | ~$0.05 |

**Verdict**: Colab Pro+ is cheaper per hour but less reliable for production. RunPod better for consistent workloads.

## Orchestration Recommendation

### Use **SkyPilot** for Multi-Cloud Failover
```yaml
# sky_task.yaml
resources:
  accelerators: A100-80GB:1
  cloud: [runpod, lambda, vast, fluidstack, aws, gcp, azure]
  use_spot: true
setup: |
  git clone https://github.com/your/repo
  cd repo
  pip install -r requirements.txt
run: |
  python studio.py --stages matte,face,audio,captions,assemble --input video.mp4
```
- Auto-failover across 20+ clouds
- Spot instance support with auto-recovery
- Cheapest available GPU selection
- BYOC (Bring Your Own Cloud) - uses your credentials

## Final Decision Framework

| Priority | Recommended Option |
|----------|-------------------|
| **Lowest cost, fault-tolerant** | Vast.ai (bid for A100 80GB / RTX 4090, uptime >96%) |
| **Best balance: cost + reliability + UX** | RunPod Secure Cloud (A100 80GB or H100) |
| **Best UX, research-focused** | Lambda Labs (A100 80GB, 1-click Jupyter) |
| **EU data residency, per-min billing** | Hyperstack / Massed Compute / FluidStack |
| **Enterprise compliance, VPC/IAM** | Colab Enterprise / AWS/GCP/Azure Spot + SkyPilot |
| **Spiky/burst inference workloads** | Modal.com / Beam.cloud (serverless, per-second) |
| **Cheapest batch inference** | SaladCloud (RTX 4090 $0.16/hr batch tier) |
| **Free tier development** | Kaggle (30h/week T4/P100) / Paperspace Free (M4000) / Lightning Free (30 credits) |
| **Multi-cloud orchestration** | SkyPilot (unifies all above) |

## Next Steps
1. **Immediate**: Test pipeline on RunPod Secure Cloud A100 80GB (create template, mount volume, run smoke test)
2. **Compare**: Run same test on Vast.ai (bid A100 80GB) and Lambda Labs for cost/quality comparison
3. **Automate**: Set up SkyPilot config for multi-cloud failover
4. **Optimize**: Implement model caching, checkpointing, and `HF_HUB_OFFLINE=1` for repeat runs
5. **Monitor**: Track actual costs vs estimates, adjust GPU choice based on real throughput

---
*Research conducted: 2024-2025, sources: official pricing pages, provider docs, third-party benchmarks (DeployBase, GPU Leaderboard, Cast AI, SemiAnalysis). Prices volatile, verify before committing.*
"""

# Add decision matrix as document
doc_id = str(__import__('uuid').uuid4())
content_hash = __import__('hashlib').sha256(decision_matrix_content.encode()).hexdigest()[:16]
md_path = WIKI_ROOT / "decision_matrix.md"
md_path.write_text(decision_matrix_content, encoding="utf-8")

decision_doc = __import__('dataclasses').replace(__import__('knowledge_base').Document, 
    id=doc_id, title="Decision Matrix: Remote GPU Options for Local AI Studio Pipeline",
    type="decision_matrix", source_url="research_synthesis", content_hash=content_hash,
    summary=decision_matrix_content[:500], markdown_path=str(md_path),
    entities_mentioned=[e.id for e in kb.find_entities()], confidence=9.0,
    fetched_at=datetime.utcnow().isoformat() + "Z"
)
kb.upsert_document(decision_doc)

# Add wiki entry
wiki_id = str(__import__('uuid').uuid4())
kb.upsert_wiki_entry(wiki_id, entity_id=pipeline_req.id, document_id=doc_id,
    section_path="decision_matrix", title="Decision Matrix", content_preview=decision_matrix_content[:300],
    tags=["decision", "cost", "recommendation", "pipeline"])

# ============================================================
# COST ESTIMATES DOCUMENT
# ============================================================

cost_content = """# Cost Estimates for Video Processing Pipeline

## Per-Video Processing Costs (1080p, ~2 min processing with warm cache)

| Provider | GPU | Hourly Rate | Cost/Video (warm) | Cost/Video (cold) | Monthly (10 videos/day) |
|----------|-----|-------------|-------------------|-------------------|-------------------------|
| RunPod Secure | A100 80GB | $1.39 | $0.046 | $0.16 | $14-50 |
| RunPod Community | A100 80GB | $0.89 | $0.030 | $0.10 | $9-30 |
| RunPod Secure | H100 80GB | $2.89 | $0.092 | $0.34 | $28-100 |
| RunPod Community | RTX 4090 | $0.34 | $0.014 | $0.05 | $4-15 |
| Vast.ai (spot) | A100 80GB | $0.87 | $0.029 | $0.10 | $9-30 |
| Vast.ai (spot) | RTX 4090 | $0.40 | $0.013 | $0.04 | $4-12 |
| Lambda Labs | A100 80GB | $1.79 | $0.060 | $0.21 | $18-60 |
| Lambda Labs | H100 SXM | $2.49 | $0.083 | $0.29 | $25-85 |
| Jarvis Labs | A100 80GB | $1.49 | $0.050 | $0.17 | $15-50 |
| Hyperstack | A100 80GB | $1.35 | $0.045 | $0.16 | $14-48 |
| Massed Compute | A100 80GB | $1.38 | $0.046 | $0.16 | $14-50 |
| FluidStack | A100 80GB | $1.79 | $0.060 | $0.21 | $18-60 |
| SaladCloud Secure | A100 80GB | $0.50 | $0.017 | $0.06 | $5-18 |
| SaladCloud Batch | RTX 4090 | $0.16 | $0.005 | $0.02 | $1.5-6 |
| Paperspace Gradient | A100 80GB | $3.18 | $0.106 | $0.37 | $32-110 |
| Lightning AI | A100 80GB | $1.85 | $0.062 | $0.22 | $19-65 |
| Modal (serverless) | A100 80GB | $2.50 | $0.083* | $0.29* | Variable* |
| AWS Spot | A100 40GB | ~$4.10/GPU | $0.137 | $0.48 | $41-145 |
| GCP Spot | A100 80GB | $2.35 | $0.078 | $0.27 | $23-82 |
| Azure Spot | A100 80GB | $0.68 | $0.023 | $0.08 | $7-24 |
| Colab Pro+ (CU) | A100 80GB | ~$0.75 | $0.025 | $0.09 | $7.5-27 |

*Modal serverless: pay only for actual compute seconds; bursty workloads much cheaper.

## Storage Costs (Monthly)

| Provider | Model Cache (25 GB) | Video Storage (100 GB) | Type |
|----------|---------------------|------------------------|------|
| RunPod | $1.25-1.75 | $5-7 | Network volume |
| Lambda | Included (instance) | $0.10/GB | Instance disk |
| Vast.ai | Host-dependent | Host-dependent | Ephemeral/Host |
| Hyperstack | $0.10/TB/hr = $73/TB/mo | Same | SSVs |
| FluidStack | Included (NVMe) | Included | Bare metal |
| Modal | $0.09/GB/mo | $0.09/GB/mo | Volumes |
| Paperspace | Included (plan) | $0.29/GB overage | Persistent |
| Lightning | 50-200 GB included | $0.10/GB/mo | Drive |
| Colab | Drive quota | Drive quota | Google Drive |

## Hidden Costs to Consider

1. **Egress Fees**: AWS/GCP/Azure charge $0.02-0.12/GB; RunPod/Lambda/Hyperstack/Nebius = FREE
2. **Idle Time**: Per-hour billing charges for setup/debug time; per-second (RunPod/Modal/Beam/Lambda) saves 50-90%
3. **Model Re-download**: First run downloads 15-25 GB; cache persistence critical
4. **Spot Interruption**: Checkpointing overhead (15-30 min intervals), potential re-work
5. **Cold Start**: Serverless (Modal/Beam) ~200ms; Colab/Kaggle ~1-2 min; Vast.ai ~2-5 min
6. **Minimums**: Some providers have 1-hr minimum (Paperspace, AWS on-demand); per-second best for short jobs

## Cost Optimization Strategies

| Strategy | Savings | Effort | Best For |
|----------|---------|--------|----------|
| Use Spot/Preemptible | 60-90% | Medium (checkpointing) | Training, batch |
| Persistent Model Cache | 80% cold start | Low (mount volume) | All repeat runs |
| HF_HUB_OFFLINE=1 | Eliminates HF API calls | Low (env var) | Air-gapped/repeat |
| Per-second Billing | 50-90% vs hourly | Low (choose provider) | Short jobs, dev |
| Multi-cloud Failover (SkyPilot) | 30-50% vs single cloud | Medium (setup) | Production |
| Reserved/Committed | 30-50% vs on-demand | High (commitment) | Steady 24/7 workloads |
| Consumer GPUs (RTX 3090/4090) | 70-90% vs datacenter | Low (Vast/Salad) | Inference, models <24GB |
| Free Tier Chaining | $0 | Low (multiple accounts) | Learning, small experiments |

## Break-Even Analysis: Cloud vs Buying GPU

| GPU | Purchase Price | Cloud Cost/hr (cheapest) | Break-even (24/7) | Break-even (8hr/day) |
|-----|---------------|--------------------------|-------------------|---------------------|
| RTX 3090 24GB | $800-1000 | $0.09/hr (Salad batch) | 10-12 months | 30-36 months |
| RTX 4090 24GB | $1600-2000 | $0.16/hr (Salad batch) | 12-14 months | 36-42 months |
| RTX 6000 Ada 48GB | $5000-7000 | $0.49/hr (RunPod) | 14-19 months | 42-57 months |
| A100 80GB | $10000-15000 | $0.87/hr (Vast spot) | 13-20 months | 39-60 months |
| H100 80GB | $25000-30000 | $1.15/hr (Akash) | 2.5-3 years | 7-9 years |

**Rule of Thumb**: If utilization > 50% for 12+ months, buying wins. Cloud wins for variable/spiky workloads.

## Recommended Budget Tiers

| Monthly Budget | Recommended Setup | Expected Throughput |
|----------------|-------------------|---------------------|
| **$0-10** | Kaggle (30h/wk T4/P100) + Colab Free (T4) + Paperspace Free (M4000) | ~50 videos/mo |
| **$10-50** | SaladCloud Batch RTX 4090 ($0.16/hr) + RunPod Community RTX 4090 spot ($0.22/hr) | ~300-1000 videos/mo |
| **$50-200** | RunPod Secure A100 80GB ($1.39/hr) or Vast.ai A100 spot ($0.87/hr) + persistent volume | ~1000-4000 videos/mo |
| **$200-500** | Lambda Labs A100 80GB ($1.79/hr) + Hyperstack H100 spot ($1.52/hr) for heavy jobs | ~4000-10000 videos/mo |
| **$500+** | Multi-cloud with SkyPilot: RunPod A100 + Lambda H100 + Modal serverless burst | 10000+ videos/mo |

---
*All prices from 2024-2025 research. Verify current rates before budgeting. Prices exclude taxes.*
"""

doc_id2 = str(__import__('uuid').uuid4())
content_hash2 = __import__('hashlib').sha256(cost_content.encode()).hexdigest()[:16]
md_path2 = WIKI_ROOT / "cost_estimates.md"
md_path2.write_text(cost_content, encoding="utf-8")

cost_doc = __import__('dataclasses').replace(__import__('knowledge_base').Document,
    id=doc_id2, title="Cost Estimates for Video Processing",
    type="cost_estimates", source_url="research_synthesis", content_hash=content_hash2,
    summary=cost_content[:500], markdown_path=str(md_path2),
    entities_mentioned=[e.id for e in kb.find_entities()], confidence=9.0,
    fetched_at=datetime.utcnow().isoformat() + "Z"
)
kb.upsert_document(cost_doc)

wiki_id2 = str(__import__('uuid').uuid4())
kb.upsert_wiki_entry(wiki_id2, entity_id=pipeline_req.id, document_id=doc_id2,
    section_path="cost_estimates", title="Cost Estimates", content_preview=cost_content[:300],
    tags=["cost", "budget", "pricing", "estimates"])

# ============================================================
# PIPELINE REQUIREMENTS DOCUMENT
# ============================================================

pipeline_content = """# Local AI Studio Pipeline - Technical Requirements

## Model Inventory & VRAM Requirements

| Model | Repo | Size | Task | Min VRAM | Rec VRAM | Opt VRAM | Notes |
|-------|------|------|------|----------|----------|----------|-------|
| MatAnyone 2 | PeiqingYang/MatAnyone2 | 2-4 GB | Video matting | 8 GB | 16 GB | 24 GB | max_size=720 on 16GB, 1080p on 24GB+ |
| GroundingDINO Tiny | IDEA-Research/grounding-dino-tiny | ~1 GB | Text-to-box | 4 GB | 6 GB | 8 GB | box_threshold: 0.28/0.42 |
| SAM 2.1 Hiera Small | facebook/sam2.1-hiera-small | ~1 GB | Segmentation | 4 GB | 6 GB | 8 GB | input_boxes=[boxes] (3 levels) |
| SAM 3 (Gated) | facebook/sam3 | Unknown | Segmentation | 8 GB | 16 GB | 24 GB | Requires HF_TOKEN |
| faster-whisper large-v3-turbo | Systran/faster-whisper-large-v3-turbo | ~3 GB | ASR | 6 GB | 8 GB | 12 GB | Supports int8/float16, word_timestamps |
| ClearVoice MossFormer2_SE_48K | modelscope/clearvoice | ~1 GB | Speech enhancement | 4 GB | 6 GB | 8 GB | 48 kHz output |
| Depth-Anything-V2 Small | depth-anything/Depth-Anything-V2-Small-hf | ~0.5 GB | Depth estimation | 4 GB | 6 GB | 8 GB | ~4-5 fps on RTX 4080 |
| IC-Light + RealisticVision | lllyasviel/ic-light + stablediffusionapi/realistic-vision-v51 | 8-12 GB | Relighting | 24 GB | 32 GB | 48 GB | 12-channel UNet, needs diffusers+peft |
| MediaPipe FaceLandmarker | mediapipe/tasks/vision/face_landmarker | ~4 MB | Face landmarks | 1 GB | 2 GB | 4 GB | 478 points + iris, VIDEO mode |

**Total Model Cache**: ~15-25 GB (download once, persist)

## Pipeline Stages & Compute Profile

### Stage 1: Matte Video (matte_video.py)
- **Models**: GroundingDINO + SAM 2.1 + MatAnyone 2
- **VRAM Peak**: MatAnyone 2 dominates (16-24 GB)
- **Compute**: Heavy GPU, sequential frames
- **Time**: ~40 sec for 1080p @ 30fps on 16GB VRAM
- **Output**: Alpha matte + composited video

### Stage 2: Clean Plate VFX (Optional)
- **Models**: External img2img (Flux/Nano Banana/fal.ai) + inpainting
- **VRAM**: Depends on external API (not local)
- **Note**: Requires external GPU or API credits

### Stage 3: 3D Relighting (Optional)
- **Fast**: Depth-Anything-V2 + LAB + normals (~4-5 fps on RTX 4080)
- **Full**: IC-Light + frequency separation (needs 24-48 GB VRAM)
- **Time**: Fast ~30 sec, Full ~2-5 min per frame

### Stage 4: Enhance Face (enhance_face.py)
- **Models**: MediaPipe FaceLandmarker (VIDEO mode)
- **VRAM**: Low (~2 GB)
- **Compute**: Optical flow + bilateral filtering
- **Output**: median_x for 9:16 crop

### Stage 5: Enhance Audio (enhance_audio.py)
- **Models**: ClearVoice MossFormer2_SE_48K
- **VRAM**: ~6 GB
- **Compute**: ffmpeg (CPU) + ClearVoice (GPU)
- **Chain**: highpass → EQ → compressor → loudnorm (I=-14 LUFS)

### Stage 6: Transcribe + Assemble
- **Models**: faster-whisper large-v3-turbo (CUDA, float16/int8)
- **VRAM**: ~8 GB
- **Output**: words.json, .srt, .ass (word highlighting)
- **Assembly**: ffmpeg h264_nvenc -preset p5 -cq 18 -pix_fmt yuv420p -colorspace bt709

## Hardware Compatibility Matrix

| GPU | VRAM | CUDA Arch | MatAnyone2 | Whisper | IC-Light | Colab Support | Best Cloud Price |
|-----|------|-----------|------------|---------|----------|---------------|------------------|
| GTX 850M (local) | 4 GB | 5.0 (Maxwell) | ❌ OOM | ❌ | ❌ | N/A | N/A |
| T4 | 16 GB | 7.5 (Turing) | ✅ max_size=720 | ✅ int8 | ❌ | Free/Pro | $0.53-0.59/hr |
| V100 16GB | 16 GB | 7.0 (Volta) | ✅ max_size=720 | ✅ fp16 | ❌ | Pro/Pro+ | $0.24-2.30/hr |
| V100 32GB | 32 GB | 7.0 | ✅ larger max_size | ✅ | ⚠️ tight | Pro/Pro+ | $0.24-2.30/hr |
| L4 | 24 GB | 8.9 (Ada) | ✅ 1080p possible | ✅ fp16/bf16 | ⚠️ tight | Pro/Pro+ | $0.35-0.80/hr |
| A10G | 24 GB | 8.0 (Ampere) | ✅ 1080p | ✅ | ⚠️ tight | No | $0.75-1.10/hr |
| A100 40GB | 40 GB | 8.0 | ✅ comfortable | ✅ | ✅ possible | Pro+/Enterprise | $1.29-3.67/hr |
| **A100 80GB** | **80 GB** | **8.0** | **✅ optimal** | **✅** | **✅ comfortable** | **Pro+/Enterprise** | **$1.19-5.03/hr** |
| H100 80GB | 80 GB | 9.0 (Hopper) | ✅ fastest | ✅ fastest | ✅ comfortable | Enterprise | $1.99-6.88/hr |
| RTX 3090 24GB | 24 GB | 8.6 (Ampere) | ✅ 1080p | ✅ | ⚠️ tight | No | $0.09-0.22/hr |
| RTX 4090 24GB | 24 GB | 8.9 (Ada) | ✅ 1080p fast | ✅ | ⚠️ tight | No | $0.16-0.69/hr |
| RTX 6000 Ada 48GB | 48 GB | 8.9 | ✅ comfortable | ✅ | ✅ possible | No | $0.49-0.99/hr |
| L40S 48GB | 48 GB | 8.9 | ✅ comfortable | ✅ | ✅ possible | No | $0.79-1.30/hr |

## Software Requirements

- **Python**: 3.12 (64-bit) strictly - 3.13/3.14 break mediapipe, ctranslate2, numba
- **PyTorch**: cu128 (CUDA 12.8) - compatible with drivers 12.6-13.x
- **CUDA Driver**: ≥ 560 for CUDA 12.8 runtime (local: 582.78 ✅)
- **FFmpeg**: h264_nvenc support (local: gyan.dev 9.0.1 ✅)
- **Key Packages**: transformers, accelerate, timm, einops, opencv-python, mediapipe, faster-whisper, clearvoice, diffusers, peft, av, soundfile, librosa

## Mandatory Windows Patches (from skill doc)

1. **torchvision 0.26+ read_video removed** → Use cv2.VideoCapture in `vendor/MatAnyone2/matanyone2/utils/inference_utils.py`
2. **HF Xet hang on Windows** → Set env: `HF_HUB_DISABLE_XET=1`, `HF_HUB_DISABLE_SYMLINKS_WARNING=1`, `PYTHONUNBUFFERED=1` in `studio.ps1`
3. **cublas64_12.dll for faster-whisper** → Call `ensure_cuda_dlls()` adding `torch.lib` to PATH and `os.add_dll_directory`
4. **PyAV bug in faster_whisper** → Decode audio via ffmpeg to 16kHz mono float32 numpy array, pass array not path
5. **Sam2Processor input_boxes** → Must be 3 levels: `input_boxes = [boxes]` where `boxes = [[x1,y1,x2,y2],...]`
6. **MatAnyone2 VRAM swap** → Always use `max_size=720` (or 800), upscale alpha to original resolution

## QA Protocol (Per Skill Doc)

1. **Import + GPU Check**: `python -c "import torch, transformers, matanyone2, faster_whisper, mediapipe, cv2; from clearvoice import ClearVoice; print('CUDA:', torch.cuda.is_available(), torch.cuda.get_device_name(0))"`
2. **Visual Check `first_frame.png`**: Verify chair, mic, monitors present; if chair missing → `--exclude ""`
3. **Visual Check `first_frame_mask.png`**: Verify mic/monitors not cut off; adjust prompts or add `--mask`
4. **Visual Check Final Frame**: `ffmpeg -ss 4 -frames:v 1` → check head edges, desk seam, halos, subtitle readability

## Deployment Checklist

- [ ] Python 3.12 64-bit installed
- [ ] `.venv` created with `py -3.12 -m venv .venv`
- [ ] PyTorch cu128 installed first
- [ ] All packages installed in order (skill doc §2)
- [ ] MatAnyone2 cloned to `vendor/` + `.pth` file created
- [ ] `face_landmarker.task` downloaded to `assets/`
- [ ] All 6 Windows patches applied
- [ ] `studio.ps1` uses `@args` not `param()`, sets HF env vars
- [ ] `ensure_cuda_dlls()` called before `import faster_whisper`
- [ ] Model cache directory configured (`HF_HOME` on large disk)
- [ ] Test import + GPU check passes
- [ ] Smoke test on short video passes QA 1-4

---
*Source: DEPLOY-LOCAL-AI-STUDIO-WINDOWS.md (AGENT SKILL) + research synthesis*
"""

doc_id3 = str(__import__('uuid').uuid4())
content_hash3 = __import__('hashlib').sha256(pipeline_content.encode()).hexdigest()[:16]
md_path3 = WIKI_ROOT / "pipeline_requirements.md"
md_path3.write_text(pipeline_content, encoding="utf-8")

pipe_doc = __import__('dataclasses').replace(__import__('knowledge_base').Document,
    id=doc_id3, title="Pipeline Requirements & Model Specifications",
    type="pipeline_requirements", source_url="skill_doc + research", content_hash=content_hash3,
    summary=pipeline_content[:500], markdown_path=str(md_path3),
    entities_mentioned=[e.id for e in kb.find_entities()], confidence=10.0,
    fetched_at=datetime.utcnow().isoformat() + "Z"
)
kb.upsert_document(pipe_doc)

wiki_id3 = str(__import__('uuid').uuid4())
kb.upsert_wiki_entry(wiki_id3, entity_id=pipeline_req.id, document_id=doc_id3,
    section_path="pipeline_requirements", title="Pipeline Requirements", content_preview=pipeline_content[:300],
    tags=["pipeline", "models", "requirements", "vrams", "compatibility"])

# ============================================================
# EXPORT FINAL KNOWLEDGE GRAPH
# ============================================================

kg = kb.export_knowledge_graph(WIKI_ROOT.parent / "db" / "knowledge_graph.json")
print(f"Research findings added!")
print(f"Total entities: {len(kg['entities'])}")
print(f"Total triplets: {len(kg['triplets'])}")
print(f"Wiki generated at: {WIKI_ROOT}")

# Regenerate wiki
import subprocess
result = subprocess.run(["python", "wiki_generator.py"], capture_output=True, text=True, cwd=Path(__file__).parent)
print(result.stdout)
if result.stderr:
    print("Warnings:", result.stderr)