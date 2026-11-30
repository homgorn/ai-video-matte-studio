# GCP Preemptible/Spot VMs

> **Entity ID**: `20df7f8d-1498-4f5e-8135-9004f5af7085` | **Type**: Service | **Confidence**: 9.5/10 | **Updated**: 2026-11-30T05:00:18.932560Z

## Description
Preemptible and Spot VMs with GPU (T4, V100, A100, L4)

## Attributes
- **billing**: per_second
- **preemptible**: True
- **spot**: True
- **gpu_types**: ['T4', 'V100', 'A100', 'L4']
- **sole_tenant**: True

## Sources
- https://cloud.google.com/compute/docs/gpus
- https://cloud.google.com/compute/docs/instances/preemptible

## Relationships (22)
- **provides_gpu** → T4 16GB (confidence: 9.5/10)
  - Source: https://cloud.google.com/compute/docs/gpus
- **provides_gpu** → V100 16GB (confidence: 9.5/10)
  - Source: https://cloud.google.com/compute/docs/gpus
- **provides_gpu** → A100 40GB (confidence: 9.5/10)
  - Source: https://cloud.google.com/compute/docs/gpus
- **provides_gpu** → L4 24GB (confidence: 9.5/10)
  - Source: https://cloud.google.com/compute/docs/gpus
- **provides_gpu** → T4 16GB (confidence: 9.5/10)
  - Source: https://cloud.google.com/compute/docs/gpus
- **provides_gpu** → V100 16GB (confidence: 9.5/10)
  - Source: https://cloud.google.com/compute/docs/gpus
- **provides_gpu** → A100 40GB (confidence: 9.5/10)
  - Source: https://cloud.google.com/compute/docs/gpus
- **provides_gpu** → L4 24GB (confidence: 9.5/10)
  - Source: https://cloud.google.com/compute/docs/gpus
- **billing_model** → per_second (confidence: 8.5/10)
- **provides_gpu** → T4 16GB (confidence: 9.5/10)
  - Source: https://cloud.google.com/compute/docs/gpus
- **provides_gpu** → V100 16GB (confidence: 9.5/10)
  - Source: https://cloud.google.com/compute/docs/gpus
- **provides_gpu** → A100 40GB (confidence: 9.5/10)
  - Source: https://cloud.google.com/compute/docs/gpus
- **provides_gpu** → L4 24GB (confidence: 9.5/10)
  - Source: https://cloud.google.com/compute/docs/gpus
- **billing_model** → per_second (confidence: 8.5/10)
- **pricing_t4_spot_price** → 0.1986 (confidence: 8.5/10)
  - Source: websearch_results_2024_2025
- **pricing_v100_spot_price** → 1.48 (confidence: 8.5/10)
  - Source: websearch_results_2024_2025
- **pricing_a100_80gb_spot_price** → 2.35 (confidence: 8.5/10)
  - Source: websearch_results_2024_2025
- **pricing_a100_40gb_spot_price** → 1.76 (confidence: 8.5/10)
  - Source: websearch_results_2024_2025
- **pricing_spot_discount_up_to** → 0.91 (confidence: 8.5/10)
  - Source: websearch_results_2024_2025
- **pricing_committed_use_discount_1yr** → 0.40 (confidence: 8.5/10)
  - Source: websearch_results_2024_2025
- **pricing_committed_use_discount_3yr** → 0.49 (confidence: 8.5/10)
  - Source: websearch_results_2024_2025
- **pricing_egress_per_gb** → 0.12 (confidence: 8.5/10)
  - Source: websearch_results_2024_2025

---
*Auto-generated from knowledge base*