# Model Entities

## [ClearVoice MossFormer2_SE_48K](clearvoice_mossformer2_se_48k.md)
- **Type**: Model
- **Confidence**: 9.5/10
- **Description**: ClearVoice MossFormer2_SE_48K - speech_enhancement, 1.0 GB
- **task**: speech_enhancement
- **size_gb**: 1.0
- **vram_fp16_gb**: 1.5
- **vram_int8_gb**: 0.8
- **github_repo**: https://github.com/modelscope/ClearerVoice-Studio
- **huggingface_id**: alibabasglab/ClearVoice
- **precision_support**: ['fp16', 'int8']
- **sample_rate**: 48000
- **Sources**: https://github.com/modelscope/ClearerVoice-Studio, https://huggingface.co/alibabasglab/ClearVoice

## [Depth-Anything-V2 Small](depth-anything-v2_small.md)
- **Type**: Model
- **Confidence**: 9.5/10
- **Description**: Depth-Anything-V2 Small - monocular_depth_estimation, 0.5 GB
- **task**: monocular_depth_estimation
- **size_gb**: 0.5
- **vram_fp16_gb**: 0.8
- **vram_int8_gb**: 0.4
- **github_repo**: https://github.com/DepthAnything/Depth-Anything-V2
- **huggingface_id**: depth-anything/Depth-Anything-V2-Small
- **checkpoint**: depth_anything_v2_vits.pth
- **params_m**: 24.8
- **precision_support**: ['fp16', 'int8']
- **encoder**: ViT-S
- **Sources**: https://github.com/DepthAnything/Depth-Anything-V2, https://huggingface.co/depth-anything/Depth-Anything-V2-Small

## [GroundingDINO (Swin-T)](groundingdino_(swin-t).md)
- **Type**: Model
- **Confidence**: 9.5/10
- **Description**: GroundingDINO (Swin-T) - open_vocabulary_detection, 0.9 GB
- **task**: open_vocabulary_detection
- **size_gb**: 0.9
- **vram_fp16_gb**: 2.5
- **vram_int8_gb**: 1.2
- **github_repo**: https://github.com/IDEA-Research/GroundingDINO
- **huggingface_id**: ShilongLiu/GroundingDINO
- **checkpoint**: groundingdino_swint_ogc.pth
- **precision_support**: ['fp16', 'int8']
- **backbone**: Swin-T
- **Sources**: https://github.com/IDEA-Research/GroundingDINO, https://huggingface.co/ShilongLiu/GroundingDINO

## [GroundingDINO Tiny](groundingdino_tiny.md)
- **Type**: Model
- **Confidence**: 9.5/10
- **Description**: Text-to-box detection, ~1 GB
- **size_gb**: 1
- **task**: text_to_box
- **box_threshold_include**: 0.28
- **box_threshold_exclude**: 0.42
- **repo**: IDEA-Research/grounding-dino-tiny
- **Sources**: https://github.com/IDEA-Research/GroundingDINO, https://huggingface.co/IDEA-Research/grounding-dino-tiny

## [IC-Light (Text-Conditioned)](ic-light_(text-conditioned).md)
- **Type**: Model
- **Confidence**: 9.5/10
- **Description**: IC-Light (Text-Conditioned) - relighting, 10.0 GB
- **task**: relighting
- **size_gb**: 10.0
- **vram_fp16_gb**: 10
- **vram_int8_gb**: 5
- **github_repo**: https://github.com/lllyasviel/IC-Light
- **huggingface_id**: lllyasviel/IC-Light
- **includes_realisticvision**: True
- **precision_support**: ['fp16', 'int8']
- **notes**: Largest single component in pipeline; background-conditioned variant also exists
- **Sources**: https://github.com/lllyasviel/IC-Light, https://huggingface.co/lllyasviel/IC-Light

## [IC-Light + RealisticVision](ic-light_+_realisticvision.md)
- **Type**: Model
- **Confidence**: 9.0/10
- **Description**: Diffusion relighting, ~8-12 GB, 12-channel UNet
- **size_gb**: 8-12
- **task**: relighting
- **unet_channels**: 12
- **base_model**: stablediffusionapi/realistic-vision-v51
- **iclight_weights**: lllyasviel/ic-light
- **requires_diffusers_peft**: True
- **Sources**: https://github.com/lllyasviel/IC-Light, https://huggingface.co/lllyasviel/ic-light

## [MatAnyone 2](matanyone_2.md)
- **Type**: Model
- **Confidence**: 9.5/10
- **Description**: MatAnyone 2 - video_matting, 3.5 GB
- **task**: video_matting
- **size_gb**: 3.5
- **vram_fp16_gb**: 8
- **vram_int8_gb**: 4
- **max_resolution_16gb**: 720p
- **max_resolution_24gb**: 1080p
- **max_resolution_48gb**: 4K
- **github_repo**: https://github.com/PicsartAIResearch/MatAnyone
- **huggingface_id**: PicsartAIResearch/MatAnyone2
- **precision_support**: ['fp16', 'int8']
- **notes**: Keyframe-based processing; 40 sec per 1080p frame on 16GB
- **Sources**: https://github.com/PicsartAIResearch/MatAnyone, https://huggingface.co/PicsartAIResearch/MatAnyone2

## [MediaPipe Face Landmarker](mediapipe_face_landmarker.md)
- **Type**: Model
- **Confidence**: 9.5/10
- **Description**: MediaPipe Face Landmarker - face_landmark_detection, 0.004 GB
- **task**: face_landmark_detection
- **size_gb**: 0.004
- **vram_fp16_gb**: 0.01
- **vram_int8_gb**: 0.01
- **github_repo**: https://github.com/google/mediapipe
- **precision_support**: ['fp16', 'int8', 'fp32']
- **notes**: Negligible VRAM; runs on CPU or GPU
- **Sources**: https://github.com/google/mediapipe

## [MediaPipe FaceLandmarker](mediapipe_facelandmarker.md)
- **Type**: Model
- **Confidence**: 10.0/10
- **Description**: Face landmarks 478 points + iris, ~4 MB
- **size_mb**: 4
- **task**: face_landmarks
- **points**: 478
- **iris_points**: 468-477
- **running_mode**: VIDEO
- **repo**: mediapipe/tasks/vision/face_landmarker
- **Sources**: https://developers.google.com/mediapipe/solutions/vision/face_landmarker, https://storage.googleapis.com/mediapipe-models/face_landmarker/face_landmarker/float16/1/face_landmarker.task

## [SAM 2.1 Hiera Small](sam_21_hiera_small.md)
- **Type**: Model
- **Confidence**: 9.5/10
- **Description**: Segmentation, ~1 GB
- **size_gb**: 1
- **task**: segmentation
- **variant**: hiera_small
- **repo**: facebook/sam2.1-hiera-small
- **Sources**: https://github.com/facebookresearch/sam2, https://huggingface.co/facebook/sam2.1-hiera-small

## [SAM 2.1 Large](sam_21_large.md)
- **Type**: Model
- **Confidence**: 9.5/10
- **Description**: SAM 2.1 Large - segmentation, 1.0 GB
- **task**: segmentation
- **size_gb**: 1.0
- **vram_fp16_gb**: 3.5
- **vram_int8_gb**: 1.8
- **github_repo**: https://github.com/facebookresearch/segment-anything-2
- **huggingface_id**: facebook/sam2-hiera-large
- **checkpoint**: sam2.1_hiera_large.pt
- **precision_support**: ['fp16', 'int8', 'bf16']
- **backbone**: Hiera-Large
- **Sources**: https://github.com/facebookresearch/segment-anything-2, https://huggingface.co/facebook/sam2-hiera-large

## [SAM 3 (Gated)](sam_3_(gated).md)
- **Type**: Model
- **Confidence**: 8.0/10
- **Description**: Segmentation, gated access, requires HF_TOKEN
- **size_gb**: unknown
- **task**: segmentation
- **gated**: True
- **requires_hf_token**: True
- **repo**: facebook/sam3
- **Sources**: https://huggingface.co/facebook/sam3

## [faster-whisper large-v3-turbo](faster-whisper_large-v3-turbo.md)
- **Type**: Model
- **Confidence**: 9.5/10
- **Description**: faster-whisper large-v3-turbo - automatic_speech_recognition, 3.0 GB
- **task**: automatic_speech_recognition
- **size_gb**: 3.0
- **vram_fp16_gb**: 3.5
- **vram_int8_gb**: 1.8
- **github_repo**: https://github.com/SYSTRAN/faster-whisper
- **huggingface_id**: Systran/faster-whisper-large-v3-turbo
- **precision_support**: ['fp16', 'int8_float16', 'int8']
- **benchmark_13min_fp16_sec**: 63
- **benchmark_13min_int8_sec**: 59
- **benchmark_13min_int8_vram_mb**: 2926
- **backend**: CTranslate2
- **Sources**: https://github.com/SYSTRAN/faster-whisper, https://huggingface.co/Systran/faster-whisper-large-v3-turbo

