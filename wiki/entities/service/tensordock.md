# TensorDock

> **Entity ID**: `a1589e6f-dbfe-498b-8cb1-f494199454d1` | **Type**: Service | **Confidence**: 8.0/10 | **Updated**: 2026-11-30T05:08:41.425193Z

## Description
GPU marketplace with enhanced SLAs vs pure P2P

## Attributes
- **gpus**: ['H100', 'A100', 'RTX 4090']
- **marketplace**: True
- **enhanced_slas**: True
- **h100_price_per_hr**: 2.25
- **a100_price_range**: 1.50-1.80

## Sources
- https://tensordock.com/
- https://gpuleaderboard.marktechpost.com/dashboard

## Relationships (5)
- **billing_model** → per_minute (confidence: 8.5/10)
- **billing_model** → per_minute (confidence: 8.5/10)
- **provides_gpu** → H100 80GB (confidence: 8.5/10)
  - Source: https://tensordock.com/
- **provides_gpu** → A100 80GB (confidence: 8.5/10)
  - Source: https://tensordock.com/
- **provides_gpu** → RTX 4090 24GB (confidence: 8.5/10)
  - Source: https://tensordock.com/

---
*Auto-generated from knowledge base*