# OpenRelay

> **Entity ID**: `ed10c279-0ac8-46ec-b465-3d3a217621b3` | **Type**: Service | **Confidence**: 8.0/10 | **Updated**: 2026-11-30T05:08:41.425193Z

## Description
Cheap consumer GPU inference with auto-failover

## Attributes
- **gpus**: ['RTX 4090', 'RTX 3090']
- **rtx4090_price_per_hr**: 0.35
- **rtx3090_price_per_hr**: 0.18
- **auto_failover**: True
- **billing**: per_hour
- **focus**: inference

## Sources
- https://openrelay.inc/blog/gpu-cloud-pricing-comparison

## Relationships (2)
- **provides_gpu** → RTX 4090 24GB (confidence: 8.5/10)
  - Source: https://openrelay.inc/blog/gpu-cloud-pricing-comparison
- **provides_gpu** → RTX 3090 24GB (confidence: 8.5/10)
  - Source: https://openrelay.inc/blog/gpu-cloud-pricing-comparison

---
*Auto-generated from knowledge base*