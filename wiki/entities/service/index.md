# Service Entities

## [AWS EC2 Spot](aws_ec2_spot.md)
- **Type**: Service
- **Confidence**: 9.0/10
- **Description**: AWS EC2 Spot
- **billing**: per_second
- **interruption_notice_min**: 2
- **max_runtime_hr**: None
- **persistence**: ebs
- **capacity_blocks**: True
- **savings_plans**: True
- **regions**: Global
- **website**: https://aws.amazon.com/ec2/spot/
- **Sources**: https://aws.amazon.com/ec2/spot/

## [AWS Spot Instances](aws_spot_instances.md)
- **Type**: Service
- **Confidence**: 9.5/10
- **Description**: Spot instances for GPU (g4dn, g5, p3, p4d, p5)
- **billing**: per_second
- **spot**: True
- **instance_types**: ['g4dn.xlarge (T4 16GB)', 'g5.xlarge (A10G 24GB)', 'p3.2xlarge (V100 16GB)', 'p4d.24xlarge (A100 40GB)', 'p5.48xlarge (H100 80GB)']
- **savings_plans**: True
- **capacity_blocks**: True
- **Sources**: https://aws.amazon.com/ec2/spot/pricing/, https://aws.amazon.com/ec2/instance-types/

## [Akash Network](akash_network.md)
- **Type**: Service
- **Confidence**: 8.0/10
- **Description**: Decentralized GPU marketplace, blockchain governance, crypto payments
- **gpus**: ['H100', 'A100', 'RTX 4090']
- **decentralized**: True
- **blockchain**: True
- **crypto_payments**: True
- **h100_avg_price**: 1.15
- **a100_avg_price**: 0.77
- **governance**: blockchain
- **Sources**: https://akash.network/, https://gpuleaderboard.marktechpost.com/dashboard, https://deploybase.ai/articles/h100-vastai

## [Anyscale / Ray](anyscale___ray.md)
- **Type**: Service
- **Confidence**: 8.5/10
- **Description**: Managed Ray clusters for distributed compute
- **managed_ray**: True
- **distributed_compute**: True
- **ray_framework**: True
- **Sources**: https://www.anyscale.com/, https://www.ray.io/

## [Azure Spot VMs](azure_spot_vms.md)
- **Type**: Service
- **Confidence**: 9.0/10
- **Description**: Azure Spot VMs
- **billing**: per_second
- **low_priority**: True
- **persistence**: managed_disks
- **regions**: Global
- **website**: https://azure.microsoft.com/en-us/pricing/details/virtual-machines/spot/
- **Sources**: https://azure.microsoft.com/en-us/pricing/details/virtual-machines/spot/

## [Banana.dev](bananadev.md)
- **Type**: Service
- **Confidence**: 8.0/10
- **Description**: Serverless GPU, per-second
- **billing**: per_second
- **python_sdk**: True
- **gpus**: ['A10G', 'A100']
- **Sources**: https://banana.dev/pricing

## [Baseten](baseten.md)
- **Type**: Service
- **Confidence**: 9.0/10
- **Description**: Baseten
- **billing**: per_gpu_second
- **truss**: True
- **dedicated_inference**: True
- **model_apis**: True
- **training**: True
- **sandboxes**: True
- **grid**: True
- **website**: https://www.baseten.co
- **Sources**: https://www.baseten.co

## [Beam.cloud](beamcloud.md)
- **Type**: Service
- **Confidence**: 9.0/10
- **Description**: Beam.cloud
- **billing**: per_millisecond
- **serverless**: True
- **persistent_vms**: True
- **byoc**: True
- **cold_start_sec**: 10
- **python_sdk**: True
- **max_concurrent_vcpus_developer**: 30
- **max_concurrent_vcpus_team**: 1000
- **max_concurrent_gpus_developer**: 5
- **max_concurrent_gpus_team**: 50
- **website**: https://beam.cloud
- **Sources**: https://beam.cloud

## [BentoML / Yatai](bentoml___yatai.md)
- **Type**: Service
- **Confidence**: 8.0/10
- **Description**: Self-hosted model serving platform
- **self_hosted**: True
- **model_serving**: True
- **bento_format**: True
- **Sources**: https://www.bentoml.com/, https://yatai.bentoml.com/

## [Cirrascale](cirrascale.md)
- **Type**: Service
- **Confidence**: 7.5/10
- **Description**: HPC/AI cloud provider
- **gpus**: ['H100']
- **h100_price_per_hr**: 2.49
- **cluster_sizes**: 8x, 16-node+
- **Sources**: https://cirrascale.com/

## [Clore.ai](cloreai.md)
- **Type**: Service
- **Confidence**: 8.5/10
- **Description**: P2P GPU marketplace with crypto payments, ultra-low fees (1.8%)
- **gpus**: ['RTX 4090', 'RTX 3090', 'H100', 'A100', 'RTX 5090']
- **marketplace**: True
- **crypto_payments**: True
- **fee_percent**: 1.8
- **rtx4090_price_range**: 0.10-0.25
- **h100_price_range**: 1.00-2.00
- **a100_price_range**: 0.70-1.00
- **Sources**: https://blog.clore.ai/gpu-cloud-pricing-comparison, https://clore.ai/

## [CoreWeave](coreweave.md)
- **Type**: Service
- **Confidence**: 9.0/10
- **Description**: Specialized GPU cloud for training, InfiniBand, Kubernetes-native
- **gpus**: ['H100', 'A100', 'L40S', 'B200']
- **h100_price_per_hr**: 4.75
- **a100_price_per_hr**: 2.21
- **infiband**: True
- **kubernetes_native**: True
- **billing**: per_hour
- **Sources**: https://www.coreweave.com/pricing, https://turion.ai/blog/gpu-clouds-compared-coreweave-lambda-runpod

## [Crusoe Cloud](crusoe_cloud.md)
- **Type**: Service
- **Confidence**: 8.0/10
- **Description**: Flared gas powered GPU cloud, climate-aligned
- **gpus**: ['H100', 'A100', 'L40S', 'B200']
- **h100_price_per_hr**: 3.9
- **climate_aligned**: True
- **billing**: per_hour
- **Sources**: https://crusoecloud.com/, https://www.aquanode.io/blog/cheapest-cloud-gpu-providers

## [Cudo Compute](cudo_compute.md)
- **Type**: Service
- **Confidence**: 8.0/10
- **Description**: Spot/on-demand, consumer + datacenter, per-minute
- **billing**: per_minute
- **spot**: True
- **on_demand**: True
- **consumer_gpus**: True
- **datacenter_gpus**: True
- **Sources**: https://cudocompute.com/pricing

## [Databricks Community Edition](databricks_community_edition.md)
- **Type**: Service
- **Confidence**: 7.5/10
- **Description**: Free Databricks for learning
- **free_tier**: True
- **databricks**: True
- **spark**: True
- **Sources**: https://community.cloud.databricks.com/

## [Deepnote](deepnote.md)
- **Type**: Service
- **Confidence**: 7.5/10
- **Description**: Collaborative notebooks, free tier + paid
- **collaborative_notebooks**: True
- **free_tier**: True
- **paid_tier**: True
- **Sources**: https://deepnote.com/pricing

## [Denvr Dataworks](denvr_dataworks.md)
- **Type**: Service
- **Confidence**: 7.5/10
- **Description**: Canadian GPU cloud
- **gpus**: ['H100', 'A100']
- **h100_price_per_hr**: 2.45
- **region**: Canada
- **Sources**: https://denvrdataworks.com/

## [DigitalOcean GPU Droplets](digitalocean_gpu_droplets.md)
- **Type**: Service
- **Confidence**: 9.0/10
- **Description**: DigitalOcean GPU Droplets
- **billing**: per_second
- **tiers**: ['On-Demand', 'Spot', 'Reserved (12mo)']
- **persistence**: volumes
- **kubernetes**: True
- **regions**: ['NYC', 'SFO', 'AMS', 'SGP', 'BLR']
- **website**: https://www.digitalocean.com
- **Sources**: https://www.digitalocean.com

## [DigitalOcean Paperspace (Gradient)](digitalocean_paperspace_(gradient).md)
- **Type**: Service
- **Confidence**: 9.5/10
- **Description**: DigitalOcean's Paperspace with Gradient notebooks and CORE GPU cloud
- **gpus**: ['H100', 'A100', 'V100', 'RTX A6000', 'A5000', 'A4000', 'RTX 5000', 'RTX 4000', 'P6000', 'P5000', 'P4000', 'M4000']
- **free_tier_gpus**: ['M4000']
- **pro_tier_gpus**: ['P4000', 'P5000', 'RTX 4000', 'RTX 5000', 'A4000']
- **growth_tier_gpus**: ['A5000', 'A6000', 'A100-80G']
- **h100_price_per_hr**: 5.95
- **a100_80gb_price_per_hr**: 3.18
- **a100_40gb_price_per_hr**: 3.09
- **monthly_plans**: True
- **storage_overage_per_gb**: 0.29
- **per_second_billing**: False
- **Sources**: https://docs.digitalocean.com/products/paperspace/pricing, https://www.paperspace.com/pricing, https://fastero.com/blog/paperspace-gradient

## [Docker + SSH + rsync](docker_+_ssh_+_rsync.md)
- **Type**: Service
- **Confidence**: 10.0/10
- **Description**: Manual but full control, any SSH-accessible GPU
- **manual**: True
- **full_control**: True
- **any_ssh**: True
- **docker**: True
- **rsync**: True

## [Fal.ai](falai.md)
- **Type**: Service
- **Confidence**: 9.0/10
- **Description**: Fal.ai
- **billing**: per_output
- **serverless_gpus**: True
- **model_apis**: True
- **video_models**: True
- **website**: https://fal.ai
- **Sources**: https://fal.ai

## [Fireworks AI](fireworks_ai.md)
- **Type**: Service
- **Confidence**: 9.0/10
- **Description**: Fireworks AI
- **billing**: per_token
- **serverless**: True
- **reserved_throughput**: True
- **sovereign**: True
- **spot_mode**: True
- **training_api**: True
- **website**: https://fireworks.ai
- **Sources**: https://fireworks.ai

## [FluidStack](fluidstack.md)
- **Type**: Service
- **Confidence**: 8.0/10
- **Description**: Consumer GPUs + datacenter, per-hour, VPN access
- **billing**: per_hour
- **consumer_gpus**: True
- **datacenter_gpus**: True
- **vpn**: True
- **Sources**: https://fluidstack.io/pricing

## [GCP Preemptible/Spot](gcp_preemptible_spot.md)
- **Type**: Service
- **Confidence**: 9.0/10
- **Description**: GCP Preemptible/Spot
- **billing**: per_second
- **preemptible_max_runtime_hr**: 24
- **spot_max_runtime_hr**: None
- **persistence**: persistent_disks
- **sole_tenant**: True
- **regions**: Global
- **website**: https://cloud.google.com/compute/docs/instances/preemptible
- **Sources**: https://cloud.google.com/compute/docs/instances/preemptible

## [GCP Preemptible/Spot VMs](gcp_preemptible_spot_vms.md)
- **Type**: Service
- **Confidence**: 9.5/10
- **Description**: Preemptible and Spot VMs with GPU (T4, V100, A100, L4)
- **billing**: per_second
- **preemptible**: True
- **spot**: True
- **gpu_types**: ['T4', 'V100', 'A100', 'L4']
- **sole_tenant**: True
- **Sources**: https://cloud.google.com/compute/docs/gpus, https://cloud.google.com/compute/docs/instances/preemptible

## [GPU.ai](gpuai.md)
- **Type**: Service
- **Confidence**: 7.5/10
- **Description**: GPU marketplace/aggregator
- **gpus**: ['A100', 'H100', 'RTX 4090']
- **marketplace**: True
- **Sources**: https://gpu.ai/

## [Google Colab](google_colab.md)
- **Type**: Service
- **Confidence**: 9.0/10
- **Description**: Google Colab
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
- **Sources**: https://colab.research.google.com

## [Google Colab Enterprise](google_colab_enterprise.md)
- **Type**: Service
- **Confidence**: 9.5/10
- **Description**: Enterprise Colab via Vertex AI / Gemini Enterprise Agent Platform
- **gpus**: ['T4', 'L4', 'A100', 'H100']
- **billing**: per_second_gce_rates
- **management_fee_per_vcpu_hour**: 0.0063
- **management_fee_per_gpu_hour_t4**: 0.035
- **management_fee_per_gpu_hour_premium**: 0.25
- **boot_disk_gb**: 100
- **data_disk_gb**: 100
- **idle_shutdown_minutes**: 180
- **max_runtime_hours**: 18
- **vpc_support**: True
- **iam_support**: True
- **cmek_support**: False
- **github_integration**: False
- **Sources**: https://cloud.google.com/colab/pricing, https://fastero.com/blog/colab-enterprise, https://blog.g-gen.co.jp/entry/colab-enterprise-and-vertexai-workbench-explained

## [Google Colab Free](google_colab_free.md)
- **Type**: Service
- **Confidence**: 9.5/10
- **Description**: Free tier Google Colab with T4 GPU access
- **gpu**: T4 16GB
- **max_session_hours**: 12
- **idle_timeout_minutes**: 90
- **background_execution**: False
- **terminal**: False
- **cost**: 0
- **compute_units_per_hour_t4**: 1.19
- **Sources**: https://fastero.com/blog/google-colab-gpu, https://mccormickml.com/2024/04/23/colab-gpus-features-and-pricing/, https://zenn.dev/manase/scraps/da89bf64e76725

## [Google Colab Pay As You Go](google_colab_pay_as_you_go.md)
- **Type**: Service
- **Confidence**: 9.0/10
- **Description**: Pay-as-you-go compute units, no subscription
- **gpus**: ['T4', 'L4', 'A100']
- **max_session_hours**: 12
- **cost_per_100_cu_usd**: 10
- **cu_per_usd**: 10
- **Sources**: https://mccormickml.com/2024/04/23/colab-gpus-features-and-pricing/

## [Google Colab Pro](google_colab_pro.md)
- **Type**: Service
- **Confidence**: 9.0/10
- **Description**: Colab Pro subscription ~$10/month + compute units
- **gpus**: ['T4', 'L4', 'A100']
- **max_session_hours**: 12
- **idle_timeout_minutes**: 90
- **background_execution**: False
- **terminal**: True
- **monthly_cost_usd**: 9.99
- **included_cu**: 100
- **Sources**: https://fastero.com/blog/google-colab-gpu, https://atmarkit.itmedia.co.jp/ait/articles/2106/07/news025.html

## [Google Colab Pro+](google_colab_pro+.md)
- **Type**: Service
- **Confidence**: 9.0/10
- **Description**: Colab Pro+ subscription ~$50/month + compute units
- **gpus**: ['T4', 'L4', 'A100']
- **max_session_hours**: 24
- **idle_timeout_minutes**: longer
- **background_execution**: True
- **terminal**: True
- **monthly_cost_usd**: 49.99
- **included_cu**: 500
- **Sources**: https://fastero.com/blog/google-colab-gpu, https://atmarkit.itmedia.co.jp/ait/articles/2106/07/news025.html

## [Hetzner GPU](hetzner_gpu.md)
- **Type**: Service
- **Confidence**: 8.5/10
- **Description**: Dedicated GPU servers (RTX 3090/4090), monthly billing
- **billing**: monthly
- **dedicated**: True
- **gpus**: ['RTX 3090', 'RTX 4090']
- **location**: Germany/Finland/US
- **Sources**: https://www.hetzner.com/dedicated-rootserver/ax102-gpu

## [Hex](hex.md)
- **Type**: Service
- **Confidence**: 7.5/10
- **Description**: Data notebooks, SQL + Python, free tier + paid
- **data_notebooks**: True
- **sql_python**: True
- **free_tier**: True
- **paid_tier**: True
- **Sources**: https://hex.tech/pricing

## [Hugging Face Spaces](hugging_face_spaces.md)
- **Type**: Service
- **Confidence**: 9.0/10
- **Description**: Hugging Face Spaces
- **billing**: per_minute
- **tiers**: ['Free (CPU/ZeroGPU)', 'Paid GPU']
- **persistence**: built_in_storage
- **gradio**: True
- **docker**: True
- **static_sites**: True
- **zerogpu_free_for_pro**: True
- **pro_price_usd_mo**: 9
- **team_price_usd_mo_per_user**: 20
- **website**: https://huggingface.co/spaces
- **Sources**: https://huggingface.co/spaces

## [Hyperstack (NexGen Cloud)](hyperstack_(nexgen_cloud).md)
- **Type**: Service
- **Confidence**: 9.0/10
- **Description**: Hyperstack (NexGen Cloud)
- **billing**: per_minute
- **tiers**: ['On-Demand', 'Reserved', 'Spot']
- **persistence**: ssvs
- **kubernetes**: True
- **terraform_provider**: True
- **python_sdk**: True
- **go_sdk**: True
- **free_egress**: True
- **regions**: ['UK (London)', 'Spain (Marbella)']
- **website**: https://www.hyperstack.cloud
- **Sources**: https://www.hyperstack.cloud

## [Jarvis Labs](jarvis_labs.md)
- **Type**: Service
- **Confidence**: 9.0/10
- **Description**: Jarvis Labs
- **billing**: per_second
- **tiers**: ['On-Demand', 'Spot']
- **persistence**: disks_filesystems
- **ssh**: True
- **jupyter**: True
- **vscode**: True
- **regions**: ['India (Noida)']
- **free_egress_in_region**: True
- **storage_price_usd_gb_mo**: 0.1
- **website**: https://jarvislabs.ai
- **Sources**: https://jarvislabs.ai

## [Kaggle](kaggle.md)
- **Type**: Service
- **Confidence**: 9.0/10
- **Description**: Kaggle
- **billing**: free
- **gpu_hours_weekly**: 30
- **gpu_types**: ['T4', 'P100']
- **persistence**: datasets
- **max_session_hr**: 9
- **internet_free_tier**: False
- **website**: https://www.kaggle.com
- **Sources**: https://www.kaggle.com

## [Koyeb](koyeb.md)
- **Type**: Service
- **Confidence**: 7.5/10
- **Description**: Serverless GPU platform
- **gpus**: ['H100', 'A100']
- **serverless**: True
- **h100_price_per_hr**: 2.5
- **Sources**: https://www.koyeb.com/

## [LI Lium](li_lium.md)
- **Type**: Service
- **Confidence**: 7.0/10
- **Description**: GPU marketplace/provider
- **gpus**: ['H100']
- **h100_price_per_hr**: 2.2
- **Sources**: https://savrn.com/ai-index/companies/massed-compute

## [Lambda Labs](lambda_labs.md)
- **Type**: Service
- **Confidence**: 9.0/10
- **Description**: Lambda Labs
- **billing**: per_hour
- **tiers**: ['On-Demand', 'Reserved']
- **persistence**: persistent_storage
- **jupyter_1click**: True
- **lambda_stack**: True
- **regions**: ['US', 'EU']
- **website**: https://lambdalabs.com
- **Sources**: https://lambdalabs.com

## [Lightning AI Studios](lightning_ai_studios.md)
- **Type**: Service
- **Confidence**: 9.5/10
- **Description**: PyTorch Lightning team platform, multi-cloud (AWS, GCP, Lightning, Lambda, Nebius, NScale), per-second billing
- **gpus**: ['T4', 'L4', 'L40S', 'RTX Pro 6000', 'A100 40GB', 'A100 80GB', 'H100 80GB', 'H200 141GB']
- **free_tier_credits**: 30
- **free_tier_gpu_hours_max**: 80 (interruptible)
- **free_studio_restart_hours**: 4
- **pro_monthly_usd**: 20
- **pro_annual_credits**: 240
- **billing**: per_second
- **multi_cloud**: True
- **cloud_providers**: ['AWS', 'GCP', 'Lightning', 'Lambda', 'Nebius', 'NScale']
- **persistent_storage_gb_free**: 50
- **ssh_access**: True
- **vscode_web**: True
- **collaboration**: True
- **Sources**: https://lightning.ai/pricing, https://fastero.com/blog/lightning-ai-studio, https://lightning.ai/docs/platform/overview/faq/billing

## [Linode (Akamai) GPU](linode_(akamai)_gpu.md)
- **Type**: Service
- **Confidence**: 8.0/10
- **Description**: GPU instances
- **billing**: per_hour
- **gpus**: ['RTX 6000', 'A100']
- **Sources**: https://www.linode.com/pricing/gpu/

## [Massed Compute](massed_compute.md)
- **Type**: Service
- **Confidence**: 9.0/10
- **Description**: Massed Compute
- **billing**: per_second
- **tiers**: ['On-Demand']
- **persistence**: storage
- **bare_metal**: True
- **clusters**: True
- **infinitiband**: True
- **regions**: ['US (Las Vegas)']
- **nvidia_partner**: True
- **website**: https://massedcompute.com
- **Sources**: https://massedcompute.com

## [Modal](modal.md)
- **Type**: Service
- **Confidence**: 9.0/10
- **Description**: Modal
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
- **Sources**: https://modal.com

## [Modal.com](modalcom.md)
- **Type**: Service
- **Confidence**: 9.5/10
- **Description**: Serverless functions with GPU (A10G, A100, H100), per-second, Python SDK, great for batch
- **billing**: per_second
- **gpus**: ['T4', 'L4', 'L40S', 'A10', 'A100 40GB', 'A100 80GB', 'H100', 'H200', 'B200', 'B300', 'RTX Pro 6000']
- **python_sdk**: True
- **batch_processing**: True
- **ephemeral**: True
- **great_for_batch**: True
- **cold_start_ms**: <200
- **free_credits_monthly_usd**: 30
- **starter_plan_free**: True
- **team_plan_usd_monthly**: 250
- **Sources**: https://modal.com/pricing, https://modal.com/blog/nvidia-a10g-price-article, https://modal.com/blog/nvidia-a100-price-article

## [Mystic.ai](mysticai.md)
- **Type**: Service
- **Confidence**: 7.5/10
- **Description**: Serverless GPU inference
- **billing**: per_second
- **inference_focused**: True
- **Sources**: https://mystic.ai/pricing

## [NScale](nscale.md)
- **Type**: Service
- **Confidence**: 7.5/10
- **Description**: European GPU cloud, available via Lightning AI
- **gpus**: ['H100', 'A100']
- **region**: EU
- **available_via**: ['Lightning AI']
- **Sources**: https://lightning.ai/pricing

## [Nebius AI](nebius_ai.md)
- **Type**: Service
- **Confidence**: 8.5/10
- **Description**: Managed MLOps platform with H200 support, Yandex Cloud spinout
- **gpus**: ['H200', 'H100', 'A100', 'L40S']
- **managed_mlops**: True
- **billing**: per_hour
- **region**: US/EU
- **Sources**: https://nebius.com/, https://gpuleaderboard.marktechpost.com/dashboard

## [Noteable](noteable.md)
- **Type**: Service
- **Confidence**: 7.5/10
- **Description**: Collaborative notebooks, free tier + paid
- **collaborative_notebooks**: True
- **free_tier**: True
- **paid_tier**: True
- **Sources**: https://noteable.io/pricing

## [OpenRelay](openrelay.md)
- **Type**: Service
- **Confidence**: 8.0/10
- **Description**: Cheap consumer GPU inference with auto-failover
- **gpus**: ['RTX 4090', 'RTX 3090']
- **rtx4090_price_per_hr**: 0.35
- **rtx3090_price_per_hr**: 0.18
- **auto_failover**: True
- **billing**: per_hour
- **focus**: inference
- **Sources**: https://openrelay.inc/blog/gpu-cloud-pricing-comparison

## [Oracle Cloud](oracle_cloud.md)
- **Type**: Service
- **Confidence**: 7.0/10
- **Description**: Always Free tier (4x V100?), paid GPU instances
- **billing**: per_hour
- **always_free**: True
- **free_gpus**: 4x V100 (check current)
- **paid_gpus**: True
- **Sources**: https://www.oracle.com/cloud/free/, https://www.oracle.com/cloud/gpu/

## [Oracle Cloud Infrastructure (OCI)](oracle_cloud_infrastructure_(oci).md)
- **Type**: Service
- **Confidence**: 9.0/10
- **Description**: Hyperscaler with aggressive H100 pricing
- **gpus**: ['H100', 'A100']
- **h100_price_per_hr**: 2.39
- **always_free_tier**: True
- **billing**: per_second
- **region**: Global
- **Sources**: https://www.oracle.com/cloud/gpu/, https://gpuleaderboard.marktechpost.com/dashboard

## [Paperspace / DigitalOcean](paperspace___digitalocean.md)
- **Type**: Service
- **Confidence**: 9.0/10
- **Description**: Paperspace / DigitalOcean
- **billing**: per_hour
- **tiers**: ['Free', 'Pro', 'Growth', 'Team']
- **free_tier_gpus**: ['M4000', 'P4000']
- **free_tier_hours_limit**: 12
- **free_tier_storage_gb**: 5
- **persistence**: persistent_storage
- **jupyter**: True
- **cli**: gradient
- **website**: https://www.paperspace.com
- **Sources**: https://www.paperspace.com

## [Paperspace Gradient](paperspace_gradient.md)
- **Type**: Service
- **Confidence**: 9.0/10
- **Description**: Free tier (M4000/P4000), paid (RTX 4000/5000/6000, A100), per-hour, persistent storage
- **billing**: per_hour
- **free_tier**: True
- **gpus**: ['M4000', 'P4000', 'RTX 4000', 'RTX 5000', 'RTX 6000', 'A100']
- **persistent_storage**: True
- **jupyter**: True
- **cli**: True
- **Sources**: https://www.paperspace.com/pricing, https://docs.paperspace.com/gradient

## [PowerGPU](powergpu.md)
- **Type**: Service
- **Confidence**: 7.5/10
- **Description**: Fixed pricing at 70% of market median, no quotes
- **gpus**: ['H100', 'A100']
- **pricing_model**: fixed_70_percent_median
- **interruptible_discount**: 50%
- **reserved_discount**: 35%
- **Sources**: https://powergpu.io/alternatives/cudo-compute

## [Prime Intellect](prime_intellect.md)
- **Type**: Service
- **Confidence**: 7.5/10
- **Description**: Decentralized compute for AI training
- **gpus**: ['H100', 'A100']
- **decentralized**: True
- **focus**: training
- **Sources**: https://primeintellect.ai/

## [Replicate](replicate.md)
- **Type**: Service
- **Confidence**: 9.0/10
- **Description**: Replicate
- **billing**: per_prediction
- **model_apis**: True
- **custom_models**: cog
- **hardware_billing**: per_second
- **website**: https://replicate.com
- **Sources**: https://replicate.com

## [RunPod](runpod.md)
- **Type**: Service
- **Confidence**: 9.0/10
- **Description**: RunPod
- **billing**: per_second
- **tiers**: ['Secure Cloud', 'Community Cloud', 'Serverless', 'Clusters']
- **persistence**: network_volumes
- **ssh**: True
- **jupyter**: True
- **http_proxy**: True
- **regions**: 30
- **templates**: True
- **custom_containers**: True
- **volume_price_usd_gb_mo**: 0.05
- **volume_price_usd_gb_mo_high_perf**: 0.14
- **container_disk_price_usd_gb_mo**: 0.1
- **sla**: 99.9% (Secure Cloud)
- **website**: https://www.runpod.io
- **Sources**: https://www.runpod.io

## [Runhouse](runhouse.md)
- **Type**: Service
- **Confidence**: 9.0/10
- **Description**: Runhouse
- **type**: orchestrator
- **clouds**: any
- **python_functions_remote**: True
- **ssh_tunnel**: True
- **file_sync**: True
- **env_sync**: True
- **website**: https://runhouse.ai
- **Sources**: https://runhouse.ai

## [SaladCloud](saladcloud.md)
- **Type**: Service
- **Confidence**: 9.0/10
- **Description**: SaladCloud
- **billing**: per_second
- **tiers**: ['High', 'Medium', 'Low', 'Lowest (Batch)']
- **distributed**: True
- **consumer_gpus**: True
- **persistence**: none
- **preemptible**: True
- **container_based**: True
- **virtual_kubelet**: True
- **website**: https://salad.com
- **Sources**: https://salad.com

## [Seeweb](seeweb.md)
- **Type**: Service
- **Confidence**: 7.5/10
- **Description**: European provider with competitive A100 pricing
- **gpus**: ['A100', 'RTX A6000']
- **a100_price_per_hr**: 0.9
- **region**: EU
- **Sources**: https://gputable.dev/provider/jarvis-labs

## [Segmind](segmind.md)
- **Type**: Service
- **Confidence**: 7.5/10
- **Description**: Serverless Stable Diffusion/video APIs
- **billing**: per_prediction
- **specialized**: ['Stable Diffusion', 'video']
- **Sources**: https://segmind.com/

## [Shadeform](shadeform.md)
- **Type**: Service
- **Confidence**: 8.0/10
- **Description**: GPU marketplace aggregator
- **gpus**: ['H100', 'A100', 'RTX 4090']
- **marketplace**: True
- **aggregator**: True
- **Sources**: https://shadeform.ai/

## [SkyPilot](skypilot.md)
- **Type**: Service
- **Confidence**: 9.0/10
- **Description**: SkyPilot
- **type**: orchestrator
- **clouds**: ['aws', 'gcp', 'azure', 'runpod', 'lambda', 'vast', 'fluidstack']
- **spot_aware**: True
- **auto_failover**: True
- **yaml_config**: True
- **cost_optimization**: True
- **managed_platform**: paid
- **website**: https://skypilot.readthedocs.io
- **Sources**: https://skypilot.readthedocs.io

## [Spheron Network](spheron_network.md)
- **Type**: Service
- **Confidence**: 7.0/10
- **Description**: Decentralized compute, compared to Cudo
- **gpus**: ['H100', 'A100']
- **decentralized**: True
- **Sources**: https://www.spheron.network/blog/cudo-compute-pricing-2026-gpu-cost-vs-spheron/

## [TensorDock](tensordock.md)
- **Type**: Service
- **Confidence**: 8.0/10
- **Description**: GPU marketplace with enhanced SLAs vs pure P2P
- **gpus**: ['H100', 'A100', 'RTX 4090']
- **marketplace**: True
- **enhanced_slas**: True
- **h100_price_per_hr**: 2.25
- **a100_price_range**: 1.50-1.80
- **Sources**: https://tensordock.com/, https://gpuleaderboard.marktechpost.com/dashboard

## [Thunder Compute](thunder_compute.md)
- **Type**: Service
- **Confidence**: 8.5/10
- **Description**: Budget GPU cloud with market-leading A100 pricing
- **gpus**: ['A100', 'H100']
- **a100_price_per_hr**: 0.66
- **h100_price_per_hr**: 2.5
- **billing**: per_hour
- **region**: US
- **uptime_sla**: 99.9%
- **Sources**: https://gpuleaderboard.marktechpost.com/dashboard, https://www.thundercompute.com/

## [Together AI](together_ai.md)
- **Type**: Service
- **Confidence**: 9.0/10
- **Description**: Together AI
- **billing**: per_token
- **serverless**: True
- **dedicated_endpoints**: True
- **gpu_clusters**: True
- **fine_tuning**: True
- **website**: https://www.together.ai
- **Sources**: https://www.together.ai

## [UpCloud](upcloud.md)
- **Type**: Service
- **Confidence**: 7.5/10
- **Description**: European cloud with GPU offerings
- **gpus**: ['H100']
- **h100_price_per_hr**: 2.5
- **region**: EU
- **Sources**: https://upcloud.com/

## [Vast.ai](vastai.md)
- **Type**: Service
- **Confidence**: 9.0/10
- **Description**: Vast.ai
- **billing**: per_second
- **marketplace**: True
- **tiers**: ['On-Demand', 'Interruptible', 'Reserved']
- **persistence**: volumes
- **ssh**: True
- **jupyter**: True
- **reliability_scoring**: True
- **dlperf_benchmark**: True
- **cli**: vastai
- **min_runtime_before_preemption_min**: 30
- **sla**: Variable (host-dependent)
- **website**: https://vast.ai
- **Sources**: https://vast.ai

## [VastData](vastdata.md)
- **Type**: Service
- **Confidence**: 7.0/10
- **Description**: Data platform with GPU compute
- **gpus**: ['H100', 'A100']
- **data_platform**: True
- **Sources**: https://vastdata.com/

## [Verda (ex-DataCrunch)](verda_(ex-datacrunch).md)
- **Type**: Service
- **Confidence**: 8.5/10
- **Description**: European GPU cloud, renewable energy
- **gpus**: ['H100', 'A100', 'L40S']
- **h100_price_per_hr**: 3.25
- **a100_price_per_hr**: 1.79
- **renewable_energy**: True
- **region**: EU
- **billing**: per_hour
- **Sources**: https://datacrunch.io/, https://www.aquanode.io/blog/cheapest-cloud-gpu-providers

## [Voltage Park](voltage_park.md)
- **Type**: Service
- **Confidence**: 8.0/10
- **Description**: Non-profit GPU cloud, competitive H100 pricing
- **gpus**: ['H100', 'A100']
- **h100_price_per_hr**: 1.99
- **non_profit**: True
- **Sources**: https://voltagepark.com/

## [Vultr](vultr.md)
- **Type**: Service
- **Confidence**: 8.0/10
- **Description**: Cloud provider with HGX H100
- **gpus**: ['HGX H100']
- **h100_price_per_hr**: 2.3
- **billing**: per_hour
- **Sources**: https://www.vultr.com/products/gpu/

## [Vultr GPU](vultr_gpu.md)
- **Type**: Service
- **Confidence**: 8.0/10
- **Description**: A100 instances, per-hour
- **billing**: per_hour
- **gpus**: ['A100']
- **simple_pricing**: True
- **Sources**: https://www.vultr.com/products/gpu/

## [vLLM / TGI / TensorRT-LLM](vllm___tgi___tensorrt-llm.md)
- **Type**: Service
- **Confidence**: 9.0/10
- **Description**: Self-hosted inference engines on rented GPU
- **inference_engines**: True
- **self_hosted_on_rented_gpu**: True
- **vllm**: True
- **tgi**: True
- **tensorrt_llm**: True
- **Sources**: https://github.com/vllm-project/vllm, https://github.com/huggingface/text-generation-inference, https://github.com/NVIDIA/TensorRT-LLM

