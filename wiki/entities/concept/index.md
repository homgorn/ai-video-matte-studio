# Concept Entities

## [Heavy Video AI Pipeline](heavy_video_ai_pipeline.md)
- **Type**: Concept
- **Confidence**: 10.0/10
- **Description**: Heavy Video AI Pipeline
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
- **Sources**: file://DEPLOY-LOCAL-AI-STUDIO-WINDOWS.md, file://GPU_INFERENCE_RESEARCH_REPORT.md

## [Local AI Studio Pipeline Requirements](local_ai_studio_pipeline_requirements.md)
- **Type**: Concept
- **Confidence**: 10.0/10
- **Description**: Aggregate requirements for the video processing pipeline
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
- **Sources**: file://DEPLOY-LOCAL-AI-STUDIO-WINDOWS.md

