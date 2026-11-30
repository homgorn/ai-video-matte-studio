# AWS EC2 Spot

> **Entity ID**: `aa820338-81da-4bca-aaaf-f459f2dfd9cb` | **Type**: Service | **Confidence**: 9.0/10 | **Updated**: 2026-11-30T05:14:06.657837Z

## Description
AWS EC2 Spot

## Attributes
- **billing**: per_second
- **interruption_notice_min**: 2
- **max_runtime_hr**: None
- **persistence**: ebs
- **capacity_blocks**: True
- **savings_plans**: True
- **regions**: Global
- **website**: https://aws.amazon.com/ec2/spot/

## Sources
- https://aws.amazon.com/ec2/spot/

## Relationships (3)
- **prop_interruptionNoticeMin** → 2 (confidence: 9.0/10)
  - Source: knowledge_base/kg/triplets.ttl
- **prop_hasBilling** → per_second (confidence: 9.0/10)
  - Source: knowledge_base/kg/triplets.ttl
- **prop_persistenceType** → ebs (confidence: 9.0/10)
  - Source: knowledge_base/kg/triplets.ttl

## Referenced By (6)
- **NVIDIA A10G** --prop_pricePerHour--> **AWS EC2 Spot**
- **NVIDIA A10G** --prop_availableOn--> **AWS EC2 Spot**
- **NVIDIA A10G** --prop_pricePerHour--> **AWS EC2 Spot**
- **NVIDIA T4** --prop_pricePerHour--> **AWS EC2 Spot**
- **NVIDIA T4** --prop_availableOn--> **AWS EC2 Spot**
- **NVIDIA T4** --prop_pricePerHour--> **AWS EC2 Spot**

---
*Auto-generated from knowledge base*