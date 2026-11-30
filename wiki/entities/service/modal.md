# Modal

> **Entity ID**: `a5d130ff-8021-49e1-b534-6c1378663899` | **Type**: Service | **Confidence**: 9.0/10 | **Updated**: 2026-11-30T05:14:04.599453Z

## Description
Modal

## Attributes
- **billing**: per_second
- **serverless**: True
- **persistence**: modal_volumes
- **python_sdk**: True
- **cold_start_sec**: 10
- **autoscale**: True
- **max_containers**: 1000000
- **max_gpu_concurrency_starter**: 10
- **max_gpu_concurrency_team**: 50
- **free_credits_monthly_usd**: 30
- **free_network_egress_tib_mo**: 1
- **website**: https://modal.com

## Sources
- https://modal.com

## Relationships (5)
- **prop_coldStartSec** → 10 (confidence: 9.0/10)
  - Source: knowledge_base/kg/triplets.ttl
- **prop_freeCreditsMonthlyUSD** → 30 (confidence: 9.0/10)
  - Source: knowledge_base/kg/triplets.ttl
- **prop_freeNetworkEgressTiBMo** → 1 (confidence: 9.0/10)
  - Source: knowledge_base/kg/triplets.ttl
- **prop_hasBilling** → per_second (confidence: 9.0/10)
  - Source: knowledge_base/kg/triplets.ttl
- **prop_persistenceType** → modal_volumes (confidence: 9.0/10)
  - Source: knowledge_base/kg/triplets.ttl

## Referenced By (7)
- **NVIDIA L4** --prop_availableOn--> **Modal**
- **NVIDIA A10G** --prop_availableOn--> **Modal**
- **NVIDIA A100 80GB** --prop_availableOn--> **Modal**
- **NVIDIA H100 80GB** --prop_availableOn--> **Modal**
- **NVIDIA H200 141GB** --prop_availableOn--> **Modal**
- **NVIDIA T4** --prop_availableOn--> **Modal**
- **NVIDIA T4** --prop_availableOn--> **Modal**

---
*Auto-generated from knowledge base*