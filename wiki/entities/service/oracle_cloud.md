# Oracle Cloud

> **Entity ID**: `252f5380-544d-4354-b30b-0e4c36f85abc` | **Type**: Service | **Confidence**: 7.0/10 | **Updated**: 2026-11-30T05:00:18.932560Z

## Description
Always Free tier (4x V100?), paid GPU instances

## Attributes
- **billing**: per_hour
- **always_free**: True
- **free_gpus**: 4x V100 (check current)
- **paid_gpus**: True

## Sources
- https://www.oracle.com/cloud/free/
- https://www.oracle.com/cloud/gpu/

## Relationships (5)
- **provides_gpu** → V100 16GB (confidence: 7.0/10)
  - Source: https://www.oracle.com/cloud/free/
- **provides_gpu** → V100 16GB (confidence: 7.0/10)
  - Source: https://www.oracle.com/cloud/free/
- **billing_model** → per_hour (confidence: 8.5/10)
- **provides_gpu** → V100 16GB (confidence: 7.0/10)
  - Source: https://www.oracle.com/cloud/free/
- **billing_model** → per_hour (confidence: 8.5/10)

---
*Auto-generated from knowledge base*