# IC-Light + RealisticVision

> **Entity ID**: `f5139484-58a6-4e85-a355-db62a5ef2aa9` | **Type**: Model | **Confidence**: 9.0/10 | **Updated**: 2026-11-30T05:00:20.853950Z

## Description
Diffusion relighting, ~8-12 GB, 12-channel UNet

## Attributes
- **size_gb**: 8-12
- **task**: relighting
- **unet_channels**: 12
- **base_model**: stablediffusionapi/realistic-vision-v51
- **iclight_weights**: lllyasviel/ic-light
- **requires_diffusers_peft**: True

## Sources
- https://github.com/lllyasviel/IC-Light
- https://huggingface.co/lllyasviel/ic-light

## Relationships (4)
- **requires_vram_gb** → 24-48 (confidence: 9.0/10)
  - Source: https://github.com/lllyasviel/IC-Light
- **requires_diffusers_peft** → true (confidence: 9.5/10)
  - Source: https://github.com/lllyasviel/IC-Light
- **requires_vram_gb** → 24-48 (confidence: 9.0/10)
  - Source: https://github.com/lllyasviel/IC-Light
- **requires_diffusers_peft** → true (confidence: 9.5/10)
  - Source: https://github.com/lllyasviel/IC-Light

## Referenced By (2)
- **80b1e814-bdb8-4376-97f9-f2a9b5da1af7** --optionally_uses_model--> **IC-Light + RealisticVision**
- **477a1f83-ef0f-4c67-8dcc-4fc16685c2cf** --optionally_uses_model--> **IC-Light + RealisticVision**

---
*Auto-generated from knowledge base*