# CoreWeave

> **Entity ID**: `98a085db-0aeb-4dd7-9753-db373a1b35d4` | **Type**: Service | **Confidence**: 9.0/10 | **Updated**: 2026-11-30T05:08:41.425193Z

## Description
Specialized GPU cloud for training, InfiniBand, Kubernetes-native

## Attributes
- **gpus**: ['H100', 'A100', 'L40S', 'B200']
- **h100_price_per_hr**: 4.75
- **a100_price_per_hr**: 2.21
- **infiband**: True
- **kubernetes_native**: True
- **billing**: per_hour

## Sources
- https://www.coreweave.com/pricing
- https://turion.ai/blog/gpu-clouds-compared-coreweave-lambda-runpod

## Relationships (4)
- **provides_gpu** → H100 80GB (confidence: 8.5/10)
  - Source: https://www.coreweave.com/pricing
- **provides_gpu** → A100 80GB (confidence: 8.5/10)
  - Source: https://www.coreweave.com/pricing
- **provides_gpu** → L40S 48GB (confidence: 8.5/10)
  - Source: https://www.coreweave.com/pricing
- **provides_gpu** → B200 192GB (confidence: 8.5/10)
  - Source: https://www.coreweave.com/pricing

---
*Auto-generated from knowledge base*