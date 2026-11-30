# Local AI Studio Pipeline Requirements

> **Entity ID**: `11cb3901-5fe6-4732-b6a7-bcf28fad3933` | **Type**: Concept | **Confidence**: 10.0/10 | **Updated**: 2026-11-30T05:00:22.350278Z

## Description
Aggregate requirements for the video processing pipeline

## Attributes
- **min_vram_gb**: 8
- **recommended_vram_gb**: 16
- **optimal_vram_gb**: 24
- **model_cache_gb**: 15-25
- **storage_input_gb**: 1-10
- **processing_time_1080p_16gb_sec**: 40
- **cuda_version_required**: 12.x
- **python_version**: 3.12
- **pytorch_cuda**: cu128
- **maxwell_sm50_supported**: False
- **stages**: ['matte', 'face', 'audio', 'captions', 'assemble']
- **optional_stages**: ['clean_plate_vfx', '3d_relighting', 'ic_light']

## Sources
- file://DEPLOY-LOCAL-AI-STUDIO-WINDOWS.md

## Relationships (14)
- **gpu_suitability_insufficient_vram** → T4 16GB (confidence: 8.0/10)
  - Evidence: Only 16GB VRAM, MatAnyone2 needs 16GB+ recommended, no bfloat16
  - Source: research_analysis
- **gpu_suitability_insufficient_vram** → V100 16GB (confidence: 8.0/10)
  - Evidence: Only 16GB VRAM, older Volta architecture
  - Source: research_analysis
- **gpu_suitability_marginal** → V100 32GB (confidence: 8.0/10)
  - Evidence: 32GB VRAM helps but older architecture, no bfloat16
  - Source: research_analysis
- **gpu_suitability_suitable_inference** → L4 24GB (confidence: 8.0/10)
  - Evidence: 24GB VRAM, Ada Lovelace, bfloat16, good for inference, 2.4 CU/hr on Colab
  - Source: research_analysis
- **gpu_suitability_suitable_inference** → A10G 24GB (confidence: 8.0/10)
  - Evidence: 24GB VRAM, Ampere, good for inference, $0.75-1.10/hr
  - Source: research_analysis
- **gpu_suitability_suitable_training** → A100 40GB (confidence: 8.0/10)
  - Evidence: 40GB VRAM, Ampere, bfloat16, MIG support, $1.29-3.67/hr
  - Source: research_analysis
- **gpu_suitability_optimal** → A100 80GB (confidence: 8.0/10)
  - Evidence: 80GB VRAM, Ampere, bfloat16, MIG, NVLink, best for IC-Light + full pipeline, $1.49-5.03/hr
  - Source: research_analysis
- **gpu_suitability_optimal_plus** → H100 80GB (confidence: 8.0/10)
  - Evidence: 80GB VRAM, Hopper, 3TB/s bandwidth, best for large model training, $1.99-6.88/hr
  - Source: research_analysis
- **gpu_suitability_budget_option** → RTX 3090 24GB (confidence: 8.0/10)
  - Evidence: 24GB VRAM, Ampere, consumer GPU, cheapest at $0.09-0.22/hr on Vast/Salad
  - Source: research_analysis
- **gpu_suitability_best_consumer** → RTX 4090 24GB (confidence: 8.0/10)
  - Evidence: 24GB VRAM, Ada Lovelace, best consumer GPU performance, $0.16-0.69/hr
  - Source: research_analysis
- **gpu_suitability_professional_48gb** → RTX 6000 Ada 48GB (confidence: 8.0/10)
  - Evidence: 48GB VRAM, Ada Lovelace, professional, $0.49-0.99/hr
  - Source: research_analysis
- **gpu_suitability_inference_optimized** → L40S 48GB (confidence: 8.0/10)
  - Evidence: 48GB VRAM, Ada Lovelace, inference focused, $0.79-1.30/hr
  - Source: research_analysis
- **gpu_suitability_blackwell_pro** → RTX Pro 6000 SE 96GB (confidence: 8.0/10)
  - Evidence: 96GB VRAM, Blackwell, $1.80-2.09/hr
  - Source: research_analysis
- **gpu_suitability_blackwell_frontier** → B200 192GB (confidence: 8.0/10)
  - Evidence: 192GB VRAM, Blackwell, frontier training, $6.00-8.99/hr
  - Source: research_analysis

---
*Auto-generated from knowledge base*