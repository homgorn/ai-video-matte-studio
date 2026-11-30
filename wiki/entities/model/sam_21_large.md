# SAM 2.1 Large

> **Entity ID**: `859db7e8-4d8f-4a86-9817-0da2dea8a93c` | **Type**: Model | **Confidence**: 9.5/10 | **Updated**: 2026-11-30T05:14:02.727080Z

## Description
SAM 2.1 Large - segmentation, 1.0 GB

## Attributes
- **task**: segmentation
- **size_gb**: 1.0
- **vram_fp16_gb**: 3.5
- **vram_int8_gb**: 1.8
- **github_repo**: https://github.com/facebookresearch/segment-anything-2
- **huggingface_id**: facebook/sam2-hiera-large
- **checkpoint**: sam2.1_hiera_large.pt
- **precision_support**: ['fp16', 'int8', 'bf16']
- **backbone**: Hiera-Large

## Sources
- https://github.com/facebookresearch/segment-anything-2
- https://huggingface.co/facebook/sam2-hiera-large

## Relationships (8)
- **prop_hasSizeGB** → 1.0 (confidence: 9.0/10)
  - Source: knowledge_base/kg/triplets.ttl
- **prop_requiresVRAMFP16** → 3.5 (confidence: 9.0/10)
  - Source: knowledge_base/kg/triplets.ttl
- **prop_requiresVRAMINT8** → 1.8 (confidence: 9.0/10)
  - Source: knowledge_base/kg/triplets.ttl
- **prop_hasTask** → segmentation (confidence: 9.0/10)
  - Source: knowledge_base/kg/triplets.ttl
- **prop_hasGitHubRepo** → https://github.com/facebookresearch/segment-anything-2 (confidence: 9.0/10)
  - Source: knowledge_base/kg/triplets.ttl
- **prop_hasHFRepo** → facebook/sam2-hiera-large (confidence: 9.0/10)
  - Source: knowledge_base/kg/triplets.ttl
- **prop_checkpoint** → sam2.1_hiera_large.pt (confidence: 9.0/10)
  - Source: knowledge_base/kg/triplets.ttl
- **prop_backbone** → Hiera-Large (confidence: 9.0/10)
  - Source: knowledge_base/kg/triplets.ttl

## Referenced By (1)
- **Heavy Video AI Pipeline** --prop_hasModels--> **SAM 2.1 Large**

---
*Auto-generated from knowledge base*