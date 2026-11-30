# Oracle Cloud Infrastructure (OCI)

> **Entity ID**: `dec23e45-b7a3-40ee-a279-78ae12fecc8c` | **Type**: Service | **Confidence**: 9.0/10 | **Updated**: 2026-11-30T05:08:41.425193Z

## Description
Hyperscaler with aggressive H100 pricing

## Attributes
- **gpus**: ['H100', 'A100']
- **h100_price_per_hr**: 2.39
- **always_free_tier**: True
- **billing**: per_second
- **region**: Global

## Sources
- https://www.oracle.com/cloud/gpu/
- https://gpuleaderboard.marktechpost.com/dashboard

## Relationships (2)
- **provides_gpu** → H100 80GB (confidence: 8.5/10)
  - Source: https://www.oracle.com/cloud/gpu/
- **provides_gpu** → A100 80GB (confidence: 8.5/10)
  - Source: https://www.oracle.com/cloud/gpu/

---
*Auto-generated from knowledge base*