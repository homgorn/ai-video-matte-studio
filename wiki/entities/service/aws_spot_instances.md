# AWS Spot Instances

> **Entity ID**: `c67dc9ed-a380-4d19-aa20-e52e20c86c5e` | **Type**: Service | **Confidence**: 9.5/10 | **Updated**: 2026-11-30T05:00:18.931559Z

## Description
Spot instances for GPU (g4dn, g5, p3, p4d, p5)

## Attributes
- **billing**: per_second
- **spot**: True
- **instance_types**: ['g4dn.xlarge (T4 16GB)', 'g5.xlarge (A10G 24GB)', 'p3.2xlarge (V100 16GB)', 'p4d.24xlarge (A100 40GB)', 'p5.48xlarge (H100 80GB)']
- **savings_plans**: True
- **capacity_blocks**: True

## Sources
- https://aws.amazon.com/ec2/spot/pricing/
- https://aws.amazon.com/ec2/instance-types/

## Relationships (28)
- **provides_gpu** → T4 16GB (confidence: 9.5/10)
  - Source: https://aws.amazon.com/ec2/instance-types/
- **provides_gpu** → A10G 24GB (confidence: 9.5/10)
  - Source: https://aws.amazon.com/ec2/instance-types/
- **provides_gpu** → V100 16GB (confidence: 9.5/10)
  - Source: https://aws.amazon.com/ec2/instance-types/
- **provides_gpu** → A100 40GB (confidence: 9.5/10)
  - Source: https://aws.amazon.com/ec2/instance-types/
- **provides_gpu** → H100 80GB (confidence: 9.5/10)
  - Source: https://aws.amazon.com/ec2/instance-types/
- **provides_gpu** → T4 16GB (confidence: 9.5/10)
  - Source: https://aws.amazon.com/ec2/instance-types/
- **provides_gpu** → A10G 24GB (confidence: 9.5/10)
  - Source: https://aws.amazon.com/ec2/instance-types/
- **provides_gpu** → V100 16GB (confidence: 9.5/10)
  - Source: https://aws.amazon.com/ec2/instance-types/
- **provides_gpu** → A100 40GB (confidence: 9.5/10)
  - Source: https://aws.amazon.com/ec2/instance-types/
- **provides_gpu** → H100 80GB (confidence: 9.5/10)
  - Source: https://aws.amazon.com/ec2/instance-types/
- **billing_model** → per_second (confidence: 8.5/10)
- **provides_gpu** → T4 16GB (confidence: 9.5/10)
  - Source: https://aws.amazon.com/ec2/instance-types/
- **provides_gpu** → A10G 24GB (confidence: 9.5/10)
  - Source: https://aws.amazon.com/ec2/instance-types/
- **provides_gpu** → V100 16GB (confidence: 9.5/10)
  - Source: https://aws.amazon.com/ec2/instance-types/
- **provides_gpu** → A100 40GB (confidence: 9.5/10)
  - Source: https://aws.amazon.com/ec2/instance-types/
- **provides_gpu** → H100 80GB (confidence: 9.5/10)
  - Source: https://aws.amazon.com/ec2/instance-types/
- **billing_model** → per_second (confidence: 8.5/10)
- **pricing_g4dn_xlarge_t4_price** → 0.53 (confidence: 8.5/10)
  - Source: websearch_results_2024_2025
- **pricing_g5_xlarge_a10g_price** → 1.10 (confidence: 8.5/10)
  - Source: websearch_results_2024_2025
- **pricing_p3_2xlarge_v100_price** → 3.06 (confidence: 8.5/10)
  - Source: websearch_results_2024_2025
- **pricing_p4d_24xlarge_a100_8gpu_price** → 32.77 (confidence: 8.5/10)
  - Source: websearch_results_2024_2025
- **pricing_p5_48xlarge_h100_8gpu_price** → 98.32 (confidence: 8.5/10)
  - Source: websearch_results_2024_2025
- **pricing_spot_discount_g5** → 0.60-0.70 (confidence: 8.5/10)
  - Source: websearch_results_2024_2025
- **pricing_spot_discount_p4d** → 0.50-0.70 (confidence: 8.5/10)
  - Source: websearch_results_2024_2025
- **pricing_spot_discount_p5** → 0.50-0.70 (confidence: 8.5/10)
  - Source: websearch_results_2024_2025
- **pricing_savings_plan_1yr_discount** → 0.31 (confidence: 8.5/10)
  - Source: websearch_results_2024_2025
- **pricing_savings_plan_3yr_discount** → 0.31 (confidence: 8.5/10)
  - Source: websearch_results_2024_2025
- **pricing_capacity_blocks_available** → true (confidence: 8.5/10)
  - Source: websearch_results_2024_2025

---
*Auto-generated from knowledge base*