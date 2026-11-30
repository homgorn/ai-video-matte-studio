# IC-Light (Text-Conditioned)

> **Entity ID**: `c656aeed-b20f-4f37-9d7d-e649da3d121b` | **Type**: Model | **Confidence**: 9.5/10 | **Updated**: 2026-11-30T05:14:03.592269Z

## Description
IC-Light (Text-Conditioned) - relighting, 10.0 GB

## Attributes
- **task**: relighting
- **size_gb**: 10.0
- **vram_fp16_gb**: 10
- **vram_int8_gb**: 5
- **github_repo**: https://github.com/lllyasviel/IC-Light
- **huggingface_id**: lllyasviel/IC-Light
- **includes_realisticvision**: True
- **precision_support**: ['fp16', 'int8']
- **notes**: Largest single component in pipeline; background-conditioned variant also exists

## Sources
- https://github.com/lllyasviel/IC-Light
- https://huggingface.co/lllyasviel/IC-Light

## Relationships (6)
- **prop_hasSizeGB** → 10.0 (confidence: 9.0/10)
  - Source: knowledge_base/kg/triplets.ttl
- **prop_requiresVRAMFP16** → 10 (confidence: 9.0/10)
  - Source: knowledge_base/kg/triplets.ttl
- **prop_requiresVRAMINT8** → 5 (confidence: 9.0/10)
  - Source: knowledge_base/kg/triplets.ttl
- **prop_hasTask** → relighting (confidence: 9.0/10)
  - Source: knowledge_base/kg/triplets.ttl
- **prop_hasGitHubRepo** → https://github.com/lllyasviel/IC-Light (confidence: 9.0/10)
  - Source: knowledge_base/kg/triplets.ttl
- **prop_hasHFRepo** → lllyasviel/IC-Light (confidence: 9.0/10)
  - Source: knowledge_base/kg/triplets.ttl

## Referenced By (1)
- **Heavy Video AI Pipeline** --prop_hasModels--> **IC-Light (Text-Conditioned)**

---
*Auto-generated from knowledge base*