# Google Colab

> **Entity ID**: `1a7c4797-ff45-448b-b74d-553208cb66a4` | **Type**: Service | **Confidence**: 9.0/10 | **Updated**: 2026-11-30T05:14:07.259254Z

## Description
Google Colab

## Attributes
- **billing**: compute_units
- **free_tier**: True
- **pro_price_usd_mo**: 9.99
- **pro_plus_price_usd_mo**: 49.99
- **max_session_hr**: 12
- **idle_timeout_min**: 90
- **background_execution_free**: False
- **background_execution_pro_plus**: True
- **persistence**: google_drive_gcs
- **gpu_types**: ['T4', 'V100', 'A100', 'L4']
- **enterprise_integration**: vertex_ai
- **website**: https://colab.research.google.com

## Sources
- https://colab.research.google.com

## Relationships (6)
- **prop_proPriceUSDMonthly** → 9.99 (confidence: 9.0/10)
  - Source: knowledge_base/kg/triplets.ttl
- **prop_proPlusPriceUSDMonthly** → 49.99 (confidence: 9.0/10)
  - Source: knowledge_base/kg/triplets.ttl
- **prop_maxSessionHr** → 12 (confidence: 9.0/10)
  - Source: knowledge_base/kg/triplets.ttl
- **prop_idleTimeoutMin** → 90 (confidence: 9.0/10)
  - Source: knowledge_base/kg/triplets.ttl
- **prop_hasBilling** → compute_units (confidence: 9.0/10)
  - Source: knowledge_base/kg/triplets.ttl
- **prop_enterpriseIntegration** → vertex_ai (confidence: 9.0/10)
  - Source: knowledge_base/kg/triplets.ttl

## Referenced By (1)
- **NVIDIA T4** --prop_availableOn--> **Google Colab**

---
*Auto-generated from knowledge base*