# MatAnyone 2

> **Entity ID**: `a1ca288b-4dd5-4c33-b85c-26af75b64bc0` | **Type**: Model | **Confidence**: 9.5/10 | **Updated**: 2026-11-30T05:14:02.336261Z

## Description
MatAnyone 2 - video_matting, 3.5 GB

## Attributes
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

## Sources
- https://github.com/PicsartAIResearch/MatAnyone
- https://huggingface.co/PicsartAIResearch/MatAnyone2

## Relationships (8)
- **requires_min_vram_gb** → 8 (confidence: 9.5/10)
  - Source: https://github.com/pq-yang/MatAnyone2
- **recommended_vram_gb** → 16 (confidence: 9.5/10)
  - Source: https://github.com/pq-yang/MatAnyone2
- **max_size_16gb** → 720 (confidence: 9.5/10)
  - Source: file://DEPLOY-LOCAL-AI-STUDIO-WINDOWS.md
- **cuda_version** → 12.x (confidence: 10.0/10)
  - Source: https://github.com/pq-yang/MatAnyone2
- **requires_min_vram_gb** → 8 (confidence: 9.5/10)
  - Source: https://github.com/pq-yang/MatAnyone2
- **recommended_vram_gb** → 16 (confidence: 9.5/10)
  - Source: https://github.com/pq-yang/MatAnyone2
- **max_size_16gb** → 720 (confidence: 9.5/10)
  - Source: file://DEPLOY-LOCAL-AI-STUDIO-WINDOWS.md
- **cuda_version** → 12.x (confidence: 10.0/10)
  - Source: https://github.com/pq-yang/MatAnyone2

## Referenced By (2)
- **80b1e814-bdb8-4376-97f9-f2a9b5da1af7** --uses_model--> **MatAnyone 2**
- **477a1f83-ef0f-4c67-8dcc-4fc16685c2cf** --uses_model--> **MatAnyone 2**

---
*Auto-generated from knowledge base*