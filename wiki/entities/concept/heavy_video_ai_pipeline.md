# Heavy Video AI Pipeline

> **Entity ID**: `cea991d7-6e13-49ff-bdbe-5a16215586af` | **Type**: Concept | **Confidence**: 10.0/10 | **Updated**: 2026-11-30T05:14:03.993537Z

## Description
Heavy Video AI Pipeline

## Attributes
- **models**: ['model:matanyone2', 'model:grounding_dino', 'model:sam_2_1_large', 'model:faster_whisper_large_v3_turbo', 'model:clearvoice_mossformer2', 'model:depth_anything_v2_small', 'model:ic_light', 'model:mediapipe_face_landmarker']
- **total_model_size_gb**: 20
- **min_vram_fp16_gb**: 30
- **min_vram_int8_gb**: 15
- **recommended_vram_gb**: 24
- **optimal_vram_gb**: 48
- **processing_time_per_frame_sec**: 2.5
- **gpu_hours_per_hour_video**: 10.4
- **input_resolution**: 1920x1080
- **fps**: 30
- **keyframe_interval**: 15
- **notes**: MatAnyone2 dominates compute; INT8 quantization critical for 24GB GPUs

## Sources
- file://DEPLOY-LOCAL-AI-STUDIO-WINDOWS.md
- file://GPU_INFERENCE_RESEARCH_REPORT.md

## Relationships (29)
- **prop_totalModelSizeGB** → 20.0 (confidence: 9.0/10)
  - Source: knowledge_base/kg/triplets.ttl
- **prop_minVRAMFP16GB** → 30 (confidence: 9.0/10)
  - Source: knowledge_base/kg/triplets.ttl
- **prop_minVRAMINT8GB** → 15 (confidence: 9.0/10)
  - Source: knowledge_base/kg/triplets.ttl
- **prop_recommendedVRAMGB** → 24 (confidence: 9.0/10)
  - Source: knowledge_base/kg/triplets.ttl
- **prop_optimalVRAMGB** → 48 (confidence: 9.0/10)
  - Source: knowledge_base/kg/triplets.ttl
- **prop_processingTimePerFrameSec** → 2.5 (confidence: 9.0/10)
  - Source: knowledge_base/kg/triplets.ttl
- **prop_gpuHoursPerHourVideo** → 10.4 (confidence: 9.0/10)
  - Source: knowledge_base/kg/triplets.ttl
- **prop_fps** → 30 (confidence: 9.0/10)
  - Source: knowledge_base/kg/triplets.ttl
- **prop_keyframeInterval** → 15 (confidence: 9.0/10)
  - Source: knowledge_base/kg/triplets.ttl
- **prop_hasName** → Heavy Video AI Pipeline (confidence: 9.0/10)
  - Source: knowledge_base/kg/triplets.ttl
- **prop_inputResolution** → 1920x1080 (confidence: 9.0/10)
  - Source: knowledge_base/kg/triplets.ttl
- **prop_hasModels** → N/A (confidence: 9.0/10)
  - Source: knowledge_base/kg/triplets.ttl
- **prop_recommendedGPU** → NVIDIA RTX 3090 (confidence: 9.0/10)
  - Source: knowledge_base/kg/triplets.ttl
- **prop_optimalGPU** → NVIDIA RTX A6000 (confidence: 9.0/10)
  - Source: knowledge_base/kg/triplets.ttl
- **prop_hasModels** → N/A (confidence: 9.0/10)
  - Source: knowledge_base/kg/triplets.ttl
- **prop_hasModels** → GroundingDINO (Swin-T) (confidence: 9.0/10)
  - Source: knowledge_base/kg/triplets.ttl
- **prop_hasModels** → SAM 2.1 Large (confidence: 9.0/10)
  - Source: knowledge_base/kg/triplets.ttl
- **prop_hasModels** → N/A (confidence: 9.0/10)
  - Source: knowledge_base/kg/triplets.ttl
- **prop_hasModels** → N/A (confidence: 9.0/10)
  - Source: knowledge_base/kg/triplets.ttl
- **prop_hasModels** → N/A (confidence: 9.0/10)
  - Source: knowledge_base/kg/triplets.ttl
- **prop_hasModels** → IC-Light (Text-Conditioned) (confidence: 9.0/10)
  - Source: knowledge_base/kg/triplets.ttl
- **prop_hasModels** → MediaPipe Face Landmarker (confidence: 9.0/10)
  - Source: knowledge_base/kg/triplets.ttl
- **prop_recommendedGPU** → NVIDIA RTX 3090 (confidence: 9.0/10)
  - Source: knowledge_base/kg/triplets.ttl
- **prop_recommendedGPU** → NVIDIA RTX 4090 (confidence: 9.0/10)
  - Source: knowledge_base/kg/triplets.ttl
- **prop_recommendedGPU** → NVIDIA L4 (confidence: 9.0/10)
  - Source: knowledge_base/kg/triplets.ttl
- **prop_recommendedGPU** → NVIDIA A10G (confidence: 9.0/10)
  - Source: knowledge_base/kg/triplets.ttl
- **prop_optimalGPU** → NVIDIA RTX A6000 (confidence: 9.0/10)
  - Source: knowledge_base/kg/triplets.ttl
- **prop_optimalGPU** → NVIDIA A100 80GB (confidence: 9.0/10)
  - Source: knowledge_base/kg/triplets.ttl
- **prop_optimalGPU** → NVIDIA H100 80GB (confidence: 9.0/10)
  - Source: knowledge_base/kg/triplets.ttl

---
*Auto-generated from knowledge base*