# Hardware Entities

## [A10 24GB](a10_24gb.md)
- **Type**: Hardware
- **Confidence**: 9.0/10
- **Description**: Ampere datacenter GPU (similar to A10G)
- **vram_gb**: 24
- **architecture**: Ampere
- **cloud_price_range**: 0.60-0.86
- **Sources**: https://inferencebench.io/providers/lambda, https://deploybase.ai/articles/lambda-labs-gpu-pricing-2

## [A100 40GB](a100_40gb.md)
- **Type**: Hardware
- **Confidence**: 10.0/10
- **Description**: Datacenter GPU, 40GB VRAM, Ampere architecture
- **vram_gb**: 40
- **architecture**: Ampere
- **cuda_capability**: 8.0
- **tflops_fp32**: 19.5
- **tflops_tensor**: 312
- **memory_bandwidth_gbps**: 1555
- **Sources**: https://www.nvidia.com/en-us/data-center/a100/

## [A100 80GB](a100_80gb.md)
- **Type**: Hardware
- **Confidence**: 10.0/10
- **Description**: Datacenter GPU, 80GB VRAM, Ampere architecture
- **vram_gb**: 80
- **architecture**: Ampere
- **cuda_capability**: 8.0
- **tflops_fp32**: 19.5
- **tflops_tensor**: 312
- **memory_bandwidth_gbps**: 2039
- **Sources**: https://www.nvidia.com/en-us/data-center/a100/

## [A10G 24GB](a10g_24gb.md)
- **Type**: Hardware
- **Confidence**: 9.0/10
- **Description**: Datacenter GPU, 24GB VRAM, Ampere architecture (GCP/AWS)
- **vram_gb**: 24
- **architecture**: Ampere
- **cuda_capability**: 8.0
- **tflops_fp32**: 31.2
- **tflops_tensor**: 249
- **Sources**: https://cloud.google.com/compute/docs/gpus

## [A30 24GB](a30_24gb.md)
- **Type**: Hardware
- **Confidence**: 8.5/10
- **Description**: Ampere datacenter GPU
- **vram_gb**: 24
- **architecture**: Ampere
- **cloud_price_range**: 0.22-0.41
- **inference_focused**: True
- **Sources**: https://www.runpod.io/pricing, https://jarvislabs.ai/pricing

## [A40 48GB](a40_48gb.md)
- **Type**: Hardware
- **Confidence**: 9.0/10
- **Description**: Ampere datacenter GPU
- **vram_gb**: 48
- **architecture**: Ampere
- **cloud_price_range**: 0.40-0.79
- **Sources**: https://www.runpod.io/pricing, https://fluidstack.io/pricing, https://www.cudocompute.com/blog/cudo-compute-boosts-gpu-fleet-more-nvidia-a40s-a6000s-and-v100s-now-available-to-power-ai-and-hpc-globally

## [A5000 24GB](a5000_24gb.md)
- **Type**: Hardware
- **Confidence**: 9.0/10
- **Description**: Ampere professional GPU
- **vram_gb**: 24
- **architecture**: Ampere
- **cloud_price_range**: 1.38
- **Sources**: https://www.paperspace.com/pricing, https://www.runpod.io/pricing

## [B200 192GB](b200_192gb.md)
- **Type**: Hardware
- **Confidence**: 8.5/10
- **Description**: Blackwell datacenter GPU
- **vram_gb**: 192
- **architecture**: Blackwell
- **hbm3e**: True
- **cloud_price_range**: 6.00-8.99
- **Sources**: https://www.hyperstack.cloud/gpu-pricing, https://www.runpod.io/pricing, https://massedcompute.com/pricing

## [B300 288GB](b300_288gb.md)
- **Type**: Hardware
- **Confidence**: 8.0/10
- **Description**: Blackwell Ultra datacenter GPU
- **vram_gb**: 288
- **architecture**: Blackwell Ultra
- **cloud_price_range**: 7.40-8.99
- **Sources**: https://www.hyperstack.cloud/gpu-pricing, https://massedcompute.com/pricing

## [GH200 96GB](gh200_96gb.md)
- **Type**: Hardware
- **Confidence**: 8.0/10
- **Description**: Grace Hopper Superchip
- **vram_gb**: 96
- **architecture**: Grace Hopper
- **cloud_price_range**: 1.99
- **Sources**: https://deploybase.ai/articles/lambda-labs-gpu-pricing-2

## [GTX 850M 4GB](gtx_850m_4gb.md)
- **Type**: Hardware
- **Confidence**: 10.0/10
- **Description**: Local laptop GPU - Maxwell architecture, sm_50, 4GB VRAM
- **vram_gb**: 4
- **architecture**: Maxwell
- **cuda_capability**: 5.0
- **driver_cuda_version**: 13.0
- **status**: insufficient
- **Sources**: https://www.nvidia.com/en-us/geforce/notebooks/800m/gtx-850m/

## [H100 80GB](h100_80gb.md)
- **Type**: Hardware
- **Confidence**: 10.0/10
- **Description**: Datacenter GPU, 80GB VRAM, Hopper architecture
- **vram_gb**: 80
- **architecture**: Hopper
- **cuda_capability**: 9.0
- **tflops_fp32**: 67
- **tflops_tensor**: 1979
- **memory_bandwidth_gbps**: 3352
- **Sources**: https://www.nvidia.com/en-us/data-center/h100/

## [L4 24GB](l4_24gb.md)
- **Type**: Hardware
- **Confidence**: 10.0/10
- **Description**: Datacenter GPU, 24GB VRAM, Ada Lovelace architecture
- **vram_gb**: 24
- **architecture**: Ada Lovelace
- **cuda_capability**: 8.9
- **tflops_fp32**: 30.3
- **tflops_tensor**: 242
- **Sources**: https://www.nvidia.com/en-us/data-center/l4/

## [L40 48GB](l40_48gb.md)
- **Type**: Hardware
- **Confidence**: 9.0/10
- **Description**: Ada Lovelace datacenter GPU
- **vram_gb**: 48
- **architecture**: Ada Lovelace
- **cloud_price_range**: 0.80-1.00
- **Sources**: https://www.hyperstack.cloud/gpu-pricing, https://massedcompute.com/pricing

## [L40S 48GB](l40s_48gb.md)
- **Type**: Hardware
- **Confidence**: 9.0/10
- **Description**: Ada Lovelace datacenter GPU
- **vram_gb**: 48
- **architecture**: Ada Lovelace
- **cloud_price_range**: 0.79-1.30
- **inference_focused**: True
- **Sources**: https://www.runpod.io/pricing, https://www.hyperstack.cloud/gpu-pricing, https://www.cudocompute.com/blog/nvidia-l40s-and-a100-gpus-now-available-on-cudo-compute

## [M4000 8GB](m4000_8gb.md)
- **Type**: Hardware
- **Confidence**: 9.5/10
- **Description**: Maxwell professional GPU (free tier on Paperspace)
- **vram_gb**: 8
- **architecture**: Maxwell
- **free_tier_paperspace**: True
- **memory_bandwidth_gbps**: 192
- **fp32_tflops**: 2.6
- **cuda_cores**: 1664
- **Sources**: https://blog.paperspace.com/gpu-benchmarking/, https://www.paperspace.com/pricing

## [MI300X 512GB](mi300x_512gb.md)
- **Type**: Hardware
- **Confidence**: 8.0/10
- **Description**: AMD Instinct GPU
- **vram_gb**: 512
- **architecture**: CDNA 3
- **cloud_price_range**: 15.00
- **Sources**: https://massedcompute.com/pricing

## [NVIDIA A100 40GB](nvidia_a100_40gb.md)
- **Type**: Hardware
- **Confidence**: 9.0/10
- **Description**: NVIDIA A100 40GB - Ampere architecture, 40 GB VRAM
- **vram_gb**: 40
- **architecture**: Ampere
- **cuda_cores**: 6912
- **fp16_tflops**: 156
- **sm_version**: 8.0
- **price_runpod_secure_usd_hr**: 2.09
- **price_runpod_community_usd_hr**: 1.19
- **price_lambda_ondemand_usd_hr**: 1.5
- **price_modal_serverless_usd_hr**: 2.1
- **price_hyperstack_ondemand_usd_hr**: 1.35

## [NVIDIA A100 80GB](nvidia_a100_80gb.md)
- **Type**: Hardware
- **Confidence**: 9.0/10
- **Description**: NVIDIA A100 80GB - Ampere architecture, 80 GB VRAM
- **vram_gb**: 80
- **architecture**: Ampere
- **cuda_cores**: 6912
- **fp16_tflops**: 312
- **sm_version**: 8.0
- **price_runpod_secure_usd_hr**: 2.19
- **price_runpod_community_usd_hr**: 1.39
- **price_lambda_ondemand_usd_hr**: 2.5
- **price_modal_serverless_usd_hr**: 2.5
- **price_hf_spaces_usd_hr**: 2.5
- **price_hyperstack_ondemand_usd_hr**: 1.6
- **price_massed_ondemand_usd_hr**: 1.39
- **price_paperspace_ondemand_usd_hr**: 2.24
- **price_replicate_usd_hr**: 5.04

## [NVIDIA A10G](nvidia_a10g.md)
- **Type**: Hardware
- **Confidence**: 9.0/10
- **Description**: NVIDIA A10G - Ampere architecture, 24 GB VRAM
- **vram_gb**: 24
- **architecture**: Ampere
- **cuda_cores**: 9216
- **fp16_tflops**: 31.2
- **sm_version**: 8.0
- **price_lambda_ondemand_usd_hr**: 0.75
- **price_modal_serverless_usd_hr**: 1.1
- **price_hf_spaces_small_usd_hr**: 1.0
- **price_hf_spaces_large_usd_hr**: 1.5
- **price_aws_spot_usd_hr**: 0.4
- **price_beam_ondemand_usd_hr**: 1.42

## [NVIDIA B200 192GB](nvidia_b200_192gb.md)
- **Type**: Hardware
- **Confidence**: 9.0/10
- **Description**: NVIDIA B200 192GB - Blackwell architecture, 192 GB VRAM
- **vram_gb**: 192
- **architecture**: Blackwell
- **cuda_cores**: 16896
- **fp16_tflops**: 1200
- **sm_version**: 10.0
- **price_runpod_secure_usd_hr**: 8.99
- **price_runpod_community_usd_hr**: 5.98
- **price_modal_serverless_usd_hr**: 6.25
- **price_hyperstack_ondemand_usd_hr**: 6.0

## [NVIDIA H100 80GB](nvidia_h100_80gb.md)
- **Type**: Hardware
- **Confidence**: 9.0/10
- **Description**: NVIDIA H100 80GB - Hopper architecture, 80 GB VRAM
- **vram_gb**: 80
- **architecture**: Hopper
- **cuda_cores**: 14592
- **fp16_tflops**: 756
- **sm_version**: 9.0
- **price_runpod_secure_pcie_usd_hr**: 2.89
- **price_runpod_secure_sxm_usd_hr**: 4.39
- **price_runpod_community_pcie_usd_hr**: 1.99
- **price_runpod_community_sxm_usd_hr**: 2.69
- **price_modal_serverless_usd_hr**: 3.95
- **price_hyperstack_ondemand_usd_hr**: 2.5
- **price_hyperstack_sxm_usd_hr**: 3.2
- **price_massed_ondemand_usd_hr**: 3.1
- **price_jarvis_sxm_ondemand_usd_hr**: 3.49
- **price_jarvis_sxm_spot_usd_hr**: 1.54
- **price_lambda_ondemand_usd_hr**: 3.5
- **price_paperspace_ondemand_usd_hr**: 3.09
- **price_replicate_usd_hr**: 5.49
- **price_beam_ondemand_usd_hr**: 2.75
- **price_digitalocean_ondemand_usd_hr**: 4.41

## [NVIDIA H200 141GB](nvidia_h200_141gb.md)
- **Type**: Hardware
- **Confidence**: 9.0/10
- **Description**: NVIDIA H200 141GB - Hopper architecture, 141 GB VRAM
- **vram_gb**: 141
- **architecture**: Hopper
- **cuda_cores**: 14592
- **fp16_tflops**: 756
- **sm_version**: 9.0
- **price_runpod_secure_usd_hr**: 5.29
- **price_runpod_community_usd_hr**: 3.59
- **price_modal_serverless_usd_hr**: 4.54
- **price_hyperstack_ondemand_usd_hr**: 3.99
- **price_massed_ondemand_usd_hr**: 3.95
- **price_jarvis_sxm_ondemand_usd_hr**: 4.59
- **price_jarvis_sxm_spot_usd_hr**: 2.29

## [NVIDIA L4](nvidia_l4.md)
- **Type**: Hardware
- **Confidence**: 9.0/10
- **Description**: NVIDIA L4 - Ada Lovelace architecture, 24 GB VRAM
- **vram_gb**: 24
- **architecture**: Ada Lovelace
- **cuda_cores**: 7424
- **fp16_tflops**: 30.3
- **sm_version**: 8.9
- **price_runpod_secure_usd_hr**: 0.69
- **price_runpod_community_usd_hr**: 0.44
- **price_modal_serverless_usd_hr**: 0.8
- **price_hf_spaces_usd_hr**: 0.8
- **price_jarvis_ondemand_usd_hr**: 0.44
- **price_jarvis_spot_usd_hr**: 0.29

## [NVIDIA RTX 3090](nvidia_rtx_3090.md)
- **Type**: Hardware
- **Confidence**: 9.0/10
- **Description**: NVIDIA RTX 3090 - Ampere architecture, 24 GB VRAM
- **vram_gb**: 24
- **architecture**: Ampere
- **cuda_cores**: 10496
- **fp16_tflops**: 35.6
- **int8_tops**: 71.1
- **sm_version**: 8.6
- **release_date**: 2020-09-24
- **price_runpod_secure_usd_hr**: 0.5
- **price_runpod_community_usd_hr**: 0.22
- **price_vast_interruptible_usd_hr**: 0.2
- **price_vast_ondemand_usd_hr**: 0.4
- **price_jarvis_ondemand_usd_hr**: 0.41
- **price_jarvis_spot_usd_hr**: 0.29
- **price_salad_lowest_usd_hr**: 0.1

## [NVIDIA RTX 4090](nvidia_rtx_4090.md)
- **Type**: Hardware
- **Confidence**: 9.0/10
- **Description**: NVIDIA RTX 4090 - Ada Lovelace architecture, 24 GB VRAM
- **vram_gb**: 24
- **architecture**: Ada Lovelace
- **cuda_cores**: 16384
- **fp16_tflops**: 82.6
- **int8_tops**: 165.2
- **sm_version**: 8.9
- **release_date**: 2022-10-12
- **price_runpod_secure_usd_hr**: 0.89
- **price_runpod_community_usd_hr**: 0.34
- **price_vast_interruptible_usd_hr**: 0.4
- **price_vast_ondemand_usd_hr**: 0.65
- **price_jarvis_ondemand_usd_hr**: 0.89
- **price_jarvis_spot_usd_hr**: 0.5
- **price_salad_lowest_usd_hr**: 0.16
- **price_beam_serverless_usd_hr**: 0.69

## [NVIDIA RTX 6000 Ada Generation](nvidia_rtx_6000_ada_generation.md)
- **Type**: Hardware
- **Confidence**: 9.0/10
- **Description**: NVIDIA RTX 6000 Ada Generation - Ada Lovelace architecture, 48 GB VRAM
- **vram_gb**: 48
- **architecture**: Ada Lovelace
- **cuda_cores**: 18176
- **fp16_tflops**: 91.1
- **sm_version**: 8.9
- **price_runpod_secure_usd_hr**: 1.09
- **price_runpod_community_usd_hr**: 0.74
- **price_massed_ondemand_usd_hr**: 0.79
- **price_paperspace_ondemand_usd_hr**: 1.89
- **price_beam_ondemand_usd_hr**: 0.81

## [NVIDIA RTX A5000](nvidia_rtx_a5000.md)
- **Type**: Hardware
- **Confidence**: 9.0/10
- **Description**: NVIDIA RTX A5000 - Ampere architecture, 24 GB VRAM
- **vram_gb**: 24
- **architecture**: Ampere
- **cuda_cores**: 8192
- **fp16_tflops**: 27.8
- **sm_version**: 8.6
- **price_runpod_secure_usd_hr**: 0.27
- **price_runpod_community_usd_hr**: 0.16

## [NVIDIA RTX A6000](nvidia_rtx_a6000.md)
- **Type**: Hardware
- **Confidence**: 9.0/10
- **Description**: NVIDIA RTX A6000 - Ampere architecture, 48 GB VRAM
- **vram_gb**: 48
- **architecture**: Ampere
- **cuda_cores**: 10752
- **fp16_tflops**: 38.7
- **sm_version**: 8.6
- **price_runpod_secure_usd_hr**: 0.69
- **price_runpod_community_usd_hr**: 0.33
- **price_massed_ondemand_usd_hr**: 0.57
- **price_hyperstack_ondemand_usd_hr**: 0.5
- **price_paperspace_ondemand_usd_hr**: 1.1

## [NVIDIA T4](nvidia_t4.md)
- **Type**: Hardware
- **Confidence**: 9.0/10
- **Description**: NVIDIA T4 - Turing architecture, 16 GB VRAM
- **vram_gb**: 16
- **architecture**: Turing
- **cuda_cores**: 2560
- **fp16_tflops**: 11.2
- **sm_version**: 7.5
- **price_modal_serverless_usd_hr**: 0.59
- **price_hf_spaces_small_usd_hr**: 0.4
- **price_hf_spaces_medium_usd_hr**: 0.6
- **price_replicate_usd_hr**: 0.81
- **price_aws_spot_usd_hr**: 0.13
- **price_gcp_preemptible_usd_hr**: 0.11
- **price_azure_spot_usd_hr**: 0.12

## [NVIDIA V100 16GB](nvidia_v100_16gb.md)
- **Type**: Hardware
- **Confidence**: 9.0/10
- **Description**: NVIDIA V100 16GB - Volta architecture, 16 GB VRAM
- **vram_gb**: 16
- **architecture**: Volta
- **cuda_cores**: 5120
- **fp16_tflops**: 28.2
- **sm_version**: 7.0
- **price_aws_spot_usd_hr**: 0.9
- **price_gcp_preemptible_usd_hr**: 0.74
- **price_paperspace_ondemand_usd_hr**: 2.3

## [P100 16GB](p100_16gb.md)
- **Type**: Hardware
- **Confidence**: 8.5/10
- **Description**: Pascal datacenter GPU
- **vram_gb**: 16
- **architecture**: Pascal
- **cloud_price_range**: 0.11-0.49
- **Sources**: https://cloud.google.com/spot-vms/pricing, https://vast.ai/pricing

## [P4000 8GB](p4000_8gb.md)
- **Type**: Hardware
- **Confidence**: 9.0/10
- **Description**: Pascal professional GPU
- **vram_gb**: 8
- **architecture**: Pascal
- **memory_bandwidth_gbps**: 243
- **fp32_tflops**: 5.3
- **cuda_cores**: 1792
- **free_tier_paperspace_pro**: True
- **Sources**: https://blog.paperspace.com/gpu-benchmarking/, https://www.paperspace.com/pricing

## [P5000 16GB](p5000_16gb.md)
- **Type**: Hardware
- **Confidence**: 9.0/10
- **Description**: Pascal professional GPU
- **vram_gb**: 16
- **architecture**: Pascal
- **memory_bandwidth_gbps**: 288
- **fp32_tflops**: 8.9
- **cuda_cores**: 2560
- **free_tier_paperspace_pro**: True
- **Sources**: https://blog.paperspace.com/gpu-benchmarking/, https://www.paperspace.com/pricing

## [RTX 3090 24GB](rtx_3090_24gb.md)
- **Type**: Hardware
- **Confidence**: 10.0/10
- **Description**: Consumer GPU, 24GB VRAM, Ampere architecture
- **vram_gb**: 24
- **architecture**: Ampere
- **cuda_capability**: 8.6
- **tflops_fp32**: 35.6
- **tflops_tensor**: 285
- **Sources**: https://www.nvidia.com/en-us/geforce/graphics-cards/30-series/rtx-3090/

## [RTX 3090 Ti 24GB](rtx_3090_ti_24gb.md)
- **Type**: Hardware
- **Confidence**: 9.0/10
- **Description**: Ampere consumer GPU
- **vram_gb**: 24
- **architecture**: Ampere
- **cloud_price_range**: 0.07-0.20
- **Sources**: https://vast.ai/pricing, https://salad.com/pricing

## [RTX 4000 8GB](rtx_4000_8gb.md)
- **Type**: Hardware
- **Confidence**: 9.0/10
- **Description**: Turing professional GPU
- **vram_gb**: 8
- **architecture**: Turing
- **memory_bandwidth_gbps**: 416
- **fp32_tflops**: 7.1
- **cuda_cores**: 2304
- **free_tier_paperspace_pro**: True
- **Sources**: https://blog.paperspace.com/gpu-benchmarking/, https://www.paperspace.com/pricing

## [RTX 4070 Ti Super 16GB](rtx_4070_ti_super_16gb.md)
- **Type**: Hardware
- **Confidence**: 8.5/10
- **Description**: Ada Lovelace consumer GPU
- **vram_gb**: 16
- **architecture**: Ada Lovelace
- **cloud_price_range**: 0.12-0.20
- **Sources**: https://vast.ai/pricing, https://salad.com/pricing

## [RTX 4080 Super 16GB](rtx_4080_super_16gb.md)
- **Type**: Hardware
- **Confidence**: 8.5/10
- **Description**: Ada Lovelace consumer GPU
- **vram_gb**: 16
- **architecture**: Ada Lovelace
- **cloud_price_range**: 0.13-0.22
- **Sources**: https://vast.ai/pricing, https://salad.com/pricing

## [RTX 4090 24GB](rtx_4090_24gb.md)
- **Type**: Hardware
- **Confidence**: 10.0/10
- **Description**: Consumer GPU, 24GB VRAM, Ada Lovelace architecture
- **vram_gb**: 24
- **architecture**: Ada Lovelace
- **cuda_capability**: 8.9
- **tflops_fp32**: 82.6
- **tflops_tensor**: 661
- **Sources**: https://www.nvidia.com/en-us/geforce/graphics-cards/40-series/rtx-4090/

## [RTX 5000 16GB](rtx_5000_16gb.md)
- **Type**: Hardware
- **Confidence**: 9.0/10
- **Description**: Turing professional GPU
- **vram_gb**: 16
- **architecture**: Turing
- **memory_bandwidth_gbps**: 448
- **fp32_tflops**: 11.15
- **cuda_cores**: 3072
- **free_tier_paperspace_pro**: True
- **Sources**: https://blog.paperspace.com/gpu-benchmarking/, https://www.paperspace.com/pricing

## [RTX 5080 16GB](rtx_5080_16gb.md)
- **Type**: Hardware
- **Confidence**: 8.0/10
- **Description**: Next-gen consumer GPU, Blackwell architecture
- **vram_gb**: 16
- **architecture**: Blackwell
- **cloud_price_range**: 0.15-0.33
- **Sources**: https://salad.com/pricing, https://deploybase.ai/articles/rtx-4090-vastai

## [RTX 5090 32GB](rtx_5090_32gb.md)
- **Type**: Hardware
- **Confidence**: 8.0/10
- **Description**: Next-gen consumer GPU, Blackwell architecture
- **vram_gb**: 32
- **architecture**: Blackwell
- **availability**: limited
- **cloud_price_range**: 0.25-0.60
- **Sources**: https://salad.com/pricing, https://blog.clore.ai/gpu-cloud-pricing-comparison

## [RTX 6000 Ada 48GB](rtx_6000_ada_48gb.md)
- **Type**: Hardware
- **Confidence**: 9.0/10
- **Description**: Ada Lovelace professional GPU
- **vram_gb**: 48
- **architecture**: Ada Lovelace
- **cloud_price_range**: 0.49-0.99
- **Sources**: https://www.runpod.io/pricing, https://www.hyperstack.cloud/gpu-pricing, https://massedcompute.com/pricing

## [RTX A6000 48GB](rtx_a6000_48gb.md)
- **Type**: Hardware
- **Confidence**: 9.5/10
- **Description**: Ampere professional GPU
- **vram_gb**: 48
- **architecture**: Ampere
- **cloud_price_range**: 0.20-0.89
- **Sources**: https://www.runpod.io/pricing, https://www.hyperstack.cloud/gpu-pricing, https://massedcompute.com/pricing

## [RTX Pro 6000 SE 96GB](rtx_pro_6000_se_96gb.md)
- **Type**: Hardware
- **Confidence**: 8.5/10
- **Description**: Blackwell professional GPU
- **vram_gb**: 96
- **architecture**: Blackwell
- **cloud_price_range**: 1.80-2.09
- **Sources**: https://www.hyperstack.cloud/gpu-pricing, https://jarvislabs.ai/pricing

## [T4 16GB](t4_16gb.md)
- **Type**: Hardware
- **Confidence**: 10.0/10
- **Description**: Datacenter GPU, 16GB VRAM, Turing architecture
- **vram_gb**: 16
- **architecture**: Turing
- **cuda_capability**: 7.5
- **tflops_fp32**: 8.1
- **tflops_tensor**: 65
- **Sources**: https://www.nvidia.com/en-us/data-center/tesla-t4/

## [V100 16GB](v100_16gb.md)
- **Type**: Hardware
- **Confidence**: 10.0/10
- **Description**: Datacenter GPU, 16GB VRAM, Volta architecture
- **vram_gb**: 16
- **architecture**: Volta
- **cuda_capability**: 7.0
- **tflops_fp32**: 15.7
- **tflops_tensor**: 125
- **Sources**: https://www.nvidia.com/en-us/data-center/v100/

## [V100 32GB](v100_32gb.md)
- **Type**: Hardware
- **Confidence**: 9.0/10
- **Description**: Volta datacenter GPU
- **vram_gb**: 32
- **architecture**: Volta
- **cloud_price_range**: 0.20-0.24
- **Sources**: https://vast.ai/pricing, https://www.paperspace.com/pricing

