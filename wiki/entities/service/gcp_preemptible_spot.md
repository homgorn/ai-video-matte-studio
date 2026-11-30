# GCP Preemptible/Spot

> **Entity ID**: `d0110847-4936-4fa3-a7d1-70bacea34d70` | **Type**: Service | **Confidence**: 9.0/10 | **Updated**: 2026-11-30T05:14:06.851372Z

## Description
GCP Preemptible/Spot

## Attributes
- **billing**: per_second
- **preemptible_max_runtime_hr**: 24
- **spot_max_runtime_hr**: None
- **persistence**: persistent_disks
- **sole_tenant**: True
- **regions**: Global
- **website**: https://cloud.google.com/compute/docs/instances/preemptible

## Sources
- https://cloud.google.com/compute/docs/instances/preemptible

## Relationships (3)
- **prop_preemptibleMaxRuntimeHr** → 24 (confidence: 9.0/10)
  - Source: knowledge_base/kg/triplets.ttl
- **prop_hasBilling** → per_second (confidence: 9.0/10)
  - Source: knowledge_base/kg/triplets.ttl
- **prop_persistenceType** → persistent_disks (confidence: 9.0/10)
  - Source: knowledge_base/kg/triplets.ttl

## Referenced By (6)
- **NVIDIA L4** --prop_pricePerHour--> **GCP Preemptible/Spot**
- **NVIDIA L4** --prop_availableOn--> **GCP Preemptible/Spot**
- **NVIDIA L4** --prop_pricePerHour--> **GCP Preemptible/Spot**
- **NVIDIA T4** --prop_pricePerHour--> **GCP Preemptible/Spot**
- **NVIDIA T4** --prop_availableOn--> **GCP Preemptible/Spot**
- **NVIDIA T4** --prop_pricePerHour--> **GCP Preemptible/Spot**

---
*Auto-generated from knowledge base*