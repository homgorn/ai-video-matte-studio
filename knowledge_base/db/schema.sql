-- GPU Inference Knowledge Base Schema
-- Generated: 2026-11-30
-- Compatible with: PostgreSQL, MySQL, SQLite

-- =============================================================================
-- GPUs
-- =============================================================================
CREATE TABLE gpus (
    id VARCHAR(64) PRIMARY KEY,
    name VARCHAR(128) NOT NULL,
    vram_gb INTEGER NOT NULL,
    architecture VARCHAR(64),
    cuda_cores INTEGER,
    fp16_tflops DECIMAL(10,2),
    int8_tops DECIMAL(10,2),
    sm_version VARCHAR(16),
    release_date DATE,
    manufacturer VARCHAR(32) DEFAULT 'NVIDIA',
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

-- GPU Pricing (many-to-many with provider tiers)
CREATE TABLE gpu_pricing (
    id SERIAL PRIMARY KEY,
    gpu_id VARCHAR(64) NOT NULL REFERENCES gpus(id),
    provider_id VARCHAR(64) NOT NULL REFERENCES providers(id),
    tier VARCHAR(64) NOT NULL,  -- 'secure', 'community', 'interruptible', 'ondemand', 'spot', 'serverless', 'reserved'
    price_usd_per_hour DECIMAL(10,4),
    price_usd_per_second DECIMAL(15,8),
    currency VARCHAR(3) DEFAULT 'USD',
    effective_date DATE DEFAULT CURRENT_DATE,
    expiry_date DATE,
    is_current BOOLEAN DEFAULT true,
    source_url TEXT,
    retrieved_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    UNIQUE(gpu_id, provider_id, tier, effective_date)
);

-- =============================================================================
-- Providers
-- =============================================================================
CREATE TABLE providers (
    id VARCHAR(64) PRIMARY KEY,
    name VARCHAR(128) NOT NULL,
    type VARCHAR(32) NOT NULL,  -- 'cloud', 'marketplace', 'serverless', 'orchestrator', 'colab'
    billing_model VARCHAR(32),  -- 'per_second', 'per_minute', 'per_hour', 'per_month', 'compute_units', 'per_prediction', 'per_token', 'free'
    has_persistence BOOLEAN DEFAULT false,
    persistence_type VARCHAR(64),  -- 'network_volumes', 'volumes', 'modal_volumes', 'ebs', 'persistent_disks', 'ssvs', 'google_drive', 'gcs', 'datasets', 'built_in_storage', 'none'
    has_ssh BOOLEAN DEFAULT false,
    has_jupyter BOOLEAN DEFAULT false,
    has_http_proxy BOOLEAN DEFAULT false,
    regions_count INTEGER,
    region_list TEXT[],
    sla VARCHAR(128),
    website_url TEXT,
    api_docs_url TEXT,
    cli_tool VARCHAR(64),
    supports_custom_containers BOOLEAN DEFAULT false,
    supports_byoc BOOLEAN DEFAULT false,
    is_serverless BOOLEAN DEFAULT false,
    cold_start_seconds INTEGER,
    autoscale BOOLEAN DEFAULT false,
    free_tier BOOLEAN DEFAULT false,
    free_credits_monthly_usd DECIMAL(10,2),
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

-- Provider Features (key-value for flexible attributes)
CREATE TABLE provider_features (
    provider_id VARCHAR(64) NOT NULL REFERENCES providers(id),
    feature_key VARCHAR(64) NOT NULL,
    feature_value TEXT,
    PRIMARY KEY (provider_id, feature_key)
);

-- Provider Tiers
CREATE TABLE provider_tiers (
    id SERIAL PRIMARY KEY,
    provider_id VARCHAR(64) NOT NULL REFERENCES providers(id),
    tier_name VARCHAR(64) NOT NULL,
    description TEXT,
    price_usd_monthly DECIMAL(10,2),
    includes TEXT[],
    limits JSONB,
    UNIQUE(provider_id, tier_name)
);

-- =============================================================================
-- Models
-- =============================================================================
CREATE TABLE models (
    id VARCHAR(64) PRIMARY KEY,
    name VARCHAR(128) NOT NULL,
    task VARCHAR(128) NOT NULL,
    size_gb DECIMAL(10,2),
    vram_fp16_gb DECIMAL(8,2),
    vram_int8_gb DECIMAL(8,2),
    vram_fp32_gb DECIMAL(8,2),
    parameters_millions DECIMAL(10,2),
    precision_support VARCHAR(64)[],  -- ['fp16', 'int8', 'bf16', 'fp8']
    github_repo TEXT,
    huggingface_repo TEXT,
    checkpoint_filename VARCHAR(256),
    backbone VARCHAR(128),
    encoder VARCHAR(128),
    sample_rate INTEGER,
    notes TEXT,
    license VARCHAR(64),
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

-- Model Benchmarks
CREATE TABLE model_benchmarks (
    id SERIAL PRIMARY KEY,
    model_id VARCHAR(64) NOT NULL REFERENCES models(id),
    metric_name VARCHAR(128) NOT NULL,
    metric_value DECIMAL(15,4),
    metric_unit VARCHAR(32),
    conditions JSONB,  -- e.g., {"gpu": "RTX 3090", "precision": "int8", "batch_size": 8}
    source_url TEXT,
    retrieved_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

-- =============================================================================
-- Pipelines
-- =============================================================================
CREATE TABLE pipelines (
    id VARCHAR(64) PRIMARY KEY,
    name VARCHAR(128) NOT NULL,
    description TEXT,
    model_ids VARCHAR(64)[],  -- array of model IDs in execution order
    total_model_size_gb DECIMAL(10,2),
    min_vram_fp16_gb DECIMAL(8,2),
    min_vram_int8_gb DECIMAL(8,2),
    recommended_vram_gb INTEGER,
    optimal_vram_gb INTEGER,
    processing_time_per_frame_sec DECIMAL(8,2),
    gpu_hours_per_hour_video DECIMAL(8,2),
    input_resolution VARCHAR(32),
    fps INTEGER,
    keyframe_interval INTEGER,
    dominant_model_id VARCHAR(64) REFERENCES models(id),
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

-- Pipeline GPU Requirements (which GPUs can run this pipeline)
CREATE TABLE pipeline_gpu_compatibility (
    pipeline_id VARCHAR(64) NOT NULL REFERENCES pipelines(id),
    gpu_id VARCHAR(64) NOT NULL REFERENCES gpus(id),
    compatibility VARCHAR(16) NOT NULL,  -- 'full_fp16', 'full_int8', 'partial_offload', 'incompatible'
    max_resolution VARCHAR(32),
    notes TEXT,
    PRIMARY KEY (pipeline_id, gpu_id)
);

-- =============================================================================
-- Cost Estimates
-- =============================================================================
CREATE TABLE cost_estimates (
    id SERIAL PRIMARY KEY,
    pipeline_id VARCHAR(64) NOT NULL REFERENCES pipelines(id),
    provider_id VARCHAR(64) NOT NULL REFERENCES providers(id),
    gpu_id VARCHAR(64) NOT NULL REFERENCES gpus(id),
    tier VARCHAR(64),
    gpu_hours_required DECIMAL(8,2),
    compute_cost_usd DECIMAL(10,4),
    storage_cost_usd_per_hour DECIMAL(10,6),
    total_cost_usd DECIMAL(10,4),
    assumptions JSONB,  -- e.g., {"precision": "int8", "keyframe_interval": 15, "optimization": "batched"}
    estimated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    source_report_id VARCHAR(64)
);

-- =============================================================================
-- Research Sources
-- =============================================================================
CREATE TABLE research_sources (
    id SERIAL PRIMARY KEY,
    url TEXT NOT NULL UNIQUEODD,
    title TEXT,
    source_type VARCHAR(32),  -- 'pricing_page', 'docs', 'github', 'blog', 'benchmark'
    entity_type VARCHAR(32),  -- 'gpu', 'provider', 'model', 'pipeline'
    entity_id VARCHAR(64),
    retrieved_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    status_code INTEGER,
    content_hash VARCHAR(64),
    notes TEXT
);

-- =============================================================================
-- Indexes for Performance
-- =============================================================================
CREATE INDEX idx_gpu_pricing_gpu_provider ON gpu_pricing(gpu_id, provider_id);
CREATE INDEX idx_gpu_pricing_current ON gpu_pricing(is_current) WHERE is_current = true;
CREATE INDEX idx_models_task ON models(task);
CREATE INDEX idx_pipelines_dominant_model ON pipelines(dominant_model_id);
CREATE INDEX idx_cost_estimates_pipeline ON cost_estimates(pipeline_id);
CREATE INDEX idx_research_sources_entity ON research_sources(entity_type, entity_id);

-- =============================================================================
-- Views for Common Queries
-- =============================================================================

-- Current GPU prices across all providers
CREATE VIEW current_gpu_prices AS
SELECT
    g.id AS gpu_id,
    g.name AS gpu_name,
    g.vram_gb,
    g.architecture,
    p.id AS provider_id,
    p.name AS provider_name,
    gp.tier,
    gp.price_usd_per_hour,
    gp.price_usd_per_second
FROM gpus g
JOIN gpu_pricing gp ON g.id = gp.gpu_id
JOIN providers p ON gp.provider_id = p.id
WHERE gp.is_current = true
ORDER BY g.vram_gb, gp.price_usd_per_hour;

-- Pipeline cost comparison across providers
CREATE VIEW pipeline_cost_comparison AS
SELECT
    pl.name AS pipeline_name,
    ce.provider_id,
    pr.name AS provider_name,
    ce.gpu_id,
    g.name AS gpu_name,
    g.vram_gb,
    ce.tier,
    ce.total_cost_usd,
    ce.gpu_hours_required,
    ce.assumptions
FROM cost_estimates ce
JOIN pipelines pl ON ce.pipeline_id = pl.id
JOIN providers pr ON ce.provider_id = pr.id
JOIN gpus g ON ce.gpu_id = g.id
ORDER BY pl.id, ce.total_cost_usd;

-- Models with their VRAM requirements
CREATE VIEW model_vram_requirements AS
SELECT
    m.id,
    m.name,
    m.task,
    m.size_gb,
    m.vram_fp16_gb,
    m.vram_int8_gb,
    m.precision_support,
    m.github_repo,
    m.huggingface_repo
FROM models m
ORDER BY m.vram_fp16_gb DESC;

-- =============================================================================
-- Sample Data Insertion Statements
-- =============================================================================

-- Insert GPUs
INSERT INTO gpus (id, name, vram_gb, architecture, cuda_cores, fp16_tflops, sm_version) VALUES
('gpu:rtx_3090', 'NVIDIA RTX 3090', 24, 'Ampere', 10496, 35.6, '8.6'),
('gpu:rtx_4090', 'NVIDIA RTX 4090', 24, 'Ada Lovelace', 16384, 82.6, '8.9'),
('gpu:rtx_a6000', 'NVIDIA RTX A6000', 48, 'Ampere', 10752, 38.7, '8.6'),
('gpu:rtx_6000_ada', 'NVIDIA RTX 6000 Ada', 48, 'Ada Lovelace', 18176, 91.1, '8.9'),
('gpu:l4', 'NVIDIA L4', 24, 'Ada Lovelace', 7424, 30.3, '8.9'),
('gpu:a10g', 'NVIDIA A10G', 24, 'Ampere', 9216, 31.2, '8.0'),
('gpu:a100_80gb', 'NVIDIA A100 80GB', 80, 'Ampere', 6912, 312, '8.0'),
('gpu:h100_80gb', 'NVIDIA H100 80GB', 80, 'Hopper', 14592, 756, '9.0'),
('gpu:h200_141gb', 'NVIDIA H200 141GB', 141, 'Hopper', 14592, 756, '9.0'),
('gpu:t4', 'NVIDIA T4', 16, 'Turing', 2560, 11.2, '7.5');

-- Insert Providers
INSERT INTO providers (id, name, type, billing_model, has_persistence, persistence_type, has_ssh, has_jupyter, regions_count, website_url) VALUES
('provider:runpod', 'RunPod', 'cloud', 'per_second', true, 'network_volumes', true, true, 30, 'https://www.runpod.io'),
('provider:vast_ai', 'Vast.ai', 'marketplace', 'per_second', true, 'volumes', true, true, 0, 'https://vast.ai'),
('provider:modal', 'Modal', 'serverless', 'per_second', true, 'modal_volumes', false, false, 0, 'https://modal.com'),
('provider:beam', 'Beam.cloud', 'serverless', 'per_millisecond', true, 'persistent_vms', false, false, 0, 'https://beam.cloud'),
('provider:jarvis_labs', 'Jarvis Labs', 'cloud', 'per_second', true, 'disks_filesystems', true, true, 1, 'https://jarvislabs.ai'),
('provider:lambda_labs', 'Lambda Labs', 'cloud', 'per_hour', true, 'persistent_storage', false, true, 2, 'https://lambdalabs.com'),
('provider:mased_compute', 'Massed Compute', 'cloud', 'per_second', true, 'storage', false, false, 1, 'https://massedcompute.com'),
('provider:hyperstack', 'Hyperstack', 'cloud', 'per_minute', true, 'ssvs', false, false, 2, 'https://www.hyperstack.cloud'),
('provider:salad_cloud', 'SaladCloud', 'marketplace', 'per_second', false, 'none', false, false, 0, 'https://salad.com'),
('provider:huggingface_spaces', 'Hugging Face Spaces', 'platform', 'per_minute', true, 'built_in_storage', false, false, 0, 'https://huggingface.co/spaces'),
('provider:paperspace', 'Paperspace', 'cloud', 'per_hour', true, 'persistent_storage', false, true, 0, 'https://www.paperspace.com'),
('provider:digitalocean_gpu', 'DigitalOcean GPU Droplets', 'cloud', 'per_second', true, 'volumes', false, false, 5, 'https://www.digitalocean.com'),
('provider:aws_spot', 'AWS EC2 Spot', 'cloud', 'per_second', true, 'ebs', true, false, 0, 'https://aws.amazon.com/ec2/spot/'),
('provider:gcp_spot', 'GCP Preemptible/Spot', 'cloud', 'per_second', true, 'persistent_disks', true, false, 0, 'https://cloud.google.com'),
('provider:azure_spot', 'Azure Spot VMs', 'cloud', 'per_second', true, 'managed_disks', true, false, 0, 'https://azure.microsoft.com'),
('provider:colab', 'Google Colab', 'notebook', 'compute_units', false, 'google_drive_gcs', false, true, 0, 'https://colab.research.google.com'),
('provider:kaggle', 'Kaggle', 'notebook', 'free', true, 'datasets', false, true, 0, 'https://www.kaggle.com');

-- Insert Models
INSERT INTO models (id, name, task, size_gb, vram_fp16_gb, vram_int8_gb, precision_support, github_repo, huggingface_repo, checkpoint_filename, backbone) VALUES
('model:matanyone2', 'MatAnyone 2', 'video_matting', 3.5, 8.0, 4.0, ARRAY['fp16', 'int8'], 'https://github.com/PicsartAIResearch/MatAnyone', 'PicsartAIResearch/MatAnyone2', NULL, NULL),
('model:grounding_dino', 'GroundingDINO (Swin-T)', 'open_vocabulary_detection', 0.9, 2.5, 1.2, ARRAY['fp16', 'int8'], 'https://github.com/IDEA-Research/GroundingDINO', 'ShilongLiu/GroundingDINO', 'groundingdino_swint_ogc.pth', 'Swin-T'),
('model:sam_2_1_large', 'SAM 2.1 Large', 'segmentation', 1.0, 3.5, 1.8, ARRAY['fp16', 'int8', 'bf16'], 'https://github.com/facebookresearch/segment-anything-2', 'facebook/sam2-hiera-large', 'sam2.1_hiera_large.pt', 'Hiera-Large'),
('model:faster_whisper_large_v3_turbo', 'faster-whisper large-v3-turbo', 'automatic_speech_recognition', 3.0, 3.5, 1.8, ARRAY['fp16', 'int8_float16', 'int8'], 'https://github.com/SYSTRAN/faster-whisper', 'Systran/faster-whisper-large-v3-turbo', NULL, NULL),
('model:clearvoice_mossformer2', 'ClearVoice MossFormer2_SE_48K', 'speech_enhancement', 1.0, 1.5, 0.8, ARRAY['fp16', 'int8'], 'https://github.com/modelscope/ClearerVoice-Studio', 'alibabasglab/ClearVoice', NULL, NULL),
('model:depth_anything_v2_small', 'Depth-Anything-V2 Small', 'monocular_depth_estimation', 0.5, 0.8, 0.4, ARRAY['fp16', 'int8'], 'https://github.com/DepthAnything/Depth-Anything-V2', 'depth-anything/Depth-Anything-V2-Small', 'depth_anything_v2_vits.pth', 'ViT-S'),
('model:ic_light', 'IC-Light (Text-Conditioned)', 'relighting', 10.0, 10.0, 5.0, ARRAY['fp16', 'int8'], 'https://github.com/lllyasviel/IC-Light', 'lllyasviel/IC-Light', NULL, NULL),
('model:mediapipe_face_landmarker', 'MediaPipe Face Landmarker', 'face_landmark_detection', 0.004, 0.01, 0.01, ARRAY['fp16', 'int8', 'fp32'], 'https://github.com/google/mediapipe', NULL, NULL, NULL);

-- Insert Pipeline
INSERT INTO pipelines (id, name, description, model_ids, total_model_size_gb, min_vram_fp16_gb, min_vram_int8_gb, recommended_vram_gb, optimal_vram_gb, processing_time_per_frame_sec, gpu_hours_per_hour_video, input_resolution, fps, keyframe_interval, dominant_model_id) VALUES
('pipeline:video_ai_heavy', 'Heavy Video AI Pipeline', 'MatAnyone2 + GroundingDINO + SAM 2.1 + faster-whisper + ClearVoice + Depth-Anything-V2 + IC-Light + MediaPipe',
 ARRAY['model:matanyone2', 'model:grounding_dino', 'model:sam_2_1_large', 'model:faster_whisper_large_v3_turbo', 'model:clearvoice_mossformer2', 'model:depth_anything_v2_small', 'model:ic_light', 'model:mediapipe_face_landmarker'],
 20.0, 30.0, 15.0, 24, 48, 2.5, 10.4, '1920x1080', 30, 15, 'model:matanyone2');

-- Insert Pipeline-GPU Compatibility
INSERT INTO pipeline_gpu_compatibility (pipeline_id, gpu_id, compatibility, max_resolution, notes) VALUES
('pipeline:video_ai_heavy', 'gpu:t4', 'partial_offload', '720p', 'INT8 only, tight VRAM, offload required'),
('pipeline:video_ai_heavy', 'gpu:l4', 'full_int8', '1080p', 'INT8 with offload'),
('pipeline:video_ai_heavy', 'gpu:rtx_3090', 'full_int8', '1080p', 'Best value, INT8 recommended'),
('pipeline:video_ai_heavy', 'gpu:rtx_4090', 'full_int8', '1080p', 'Faster than 3090, INT8 recommended'),
('pipeline:video_ai_heavy', 'gpu:rtx_a5000', 'full_int8', '1080p', 'Prosumer, reliable'),
('pipeline:video_ai_heavy', 'gpu:rtx_a6000', 'full_fp16', '4K', '48GB enables FP16 all models resident'),
('pipeline:video_ai_heavy', 'gpu:rtx_6000_ada', 'full_fp16', '4K', 'Latest Ada, 48GB'),
('pipeline:video_ai_heavy', 'gpu:a10g', 'full_int8', '1080p', 'Datacenter 24GB'),
('pipeline:video_ai_heavy', 'gpu:a100_80gb', 'full_fp16', '4K', '80GB comfortable for multi-video'),
('pipeline:video_ai_heavy', 'gpu:h100_80gb', 'full_fp16', '4K', 'Fastest, 80GB'),
('pipeline:video_ai_heavy', 'gpu:h200_141gb', 'full_fp16', '4K', 'Maximum VRAM');

-- Insert Cost Estimates (for 1 hour 1080p video = 10.4 GPU hours)
INSERT INTO cost_estimates (pipeline_id, provider_id, gpu_id, tier, gpu_hours_required, compute_cost_usd, storage_cost_usd_per_hour, total_cost_usd, assumptions, source_report_id) VALUES
('pipeline:video_ai_heavy', 'provider:runpod', 'gpu:rtx_3090', 'secure', 10.4, 5.20, 0.05, 5.25, '{"precision": "int8", "keyframe_interval": 15, "batched": true}', 'report_2026_11_30'),
('pipeline:video_ai_heavy', 'provider:runpod', 'gpu:rtx_4090', 'secure', 7.0, 6.23, 0.05, 6.28, '{"precision": "int8", "keyframe_interval": 15, "batched": true, "speedup": 1.4}', 'report_2026_11_30'),
('pipeline:video_ai_heavy', 'provider:vast_ai', 'gpu:rtx_3090', 'interruptible', 10.4, 2.08, 0.05, 2.13, '{"precision": "int8", "keyframe_interval": 15, "checkpoint_every_min": 10}', 'report_2026_11_30'),
('pipeline:video_ai_heavy', 'provider:jarvis_labs', 'gpu:rtx_3090', 'spot', 10.4, 3.02, 0.01, 3.03, '{"precision": "int8", "keyframe_interval": 15, "latency_ms": 250}', 'report_2026_11_30'),
('pipeline:video_ai_heavy', 'provider:modal', 'gpu:a10g', 'serverless', 10.4, 11.44, 0.09, 11.53, '{"precision": "int8", "cold_start_sec": 10, "autoscale": true}', 'report_2026_11_30'),
('pipeline:video_ai_heavy', 'provider:modal', 'gpu:a100_80gb', 'serverless', 6.0, 12.60, 0.09, 12.69, '{"precision": "fp16", "speedup": 1.7}', 'report_2026_11_30'),
('pipeline:video_ai_heavy', 'provider:beam', 'gpu:rtx_4090', 'serverless', 7.0, 4.83, 0.00, 4.83, '{"precision": "int8", "persistent_vm": true, "billing_ms": true}', 'report_2026_11_30'),
('pipeline:video_ai_heavy', 'provider:lambda_labs', 'gpu:a10g', 'ondemand', 10.4, 7.80, 0.00, 7.80, '{"precision": "int8", "jupyter_1click": true}', 'report_2026_11_30'),
('pipeline:video_ai_heavy', 'provider:huggingface_spaces', 'gpu:l4', 'paid', 10.4, 8.32, 0.00, 8.32, '{"precision": "int8", "gradio": true, "persistent_storage": true}', 'report_2026_11_30'),
('pipeline:video_ai_heavy', 'provider:paperspace', 'gpu:rtx_a6000', 'ondemand', 10.4, 11.44, 0.00, 11.44, '{"precision": "fp16", "monthly_option": true}', 'report_2026_11_30'),
('pipeline:video_ai_heavy', 'provider:digitalocean_gpu', 'gpu:rtx_4000_ada', 'ondemand', 10.4, 7.90, 0.00, 7.90, '{"precision": "int8", "vram": 20}', 'report_2026_11_30'),
('pipeline:video_ai_heavy', 'provider:mased_compute', 'gpu:rtx_a6000', 'ondemand', 10.4, 5.93, 0.00, 5.93, '{"precision": "fp16", "uk_region": true}', 'report_2026_11_30'),
('pipeline:video_ai_heavy', 'provider:hyperstack', 'gpu:rtx_a6000', 'ondemand', 10.4, 5.20, 0.00, 5.20, '{"precision": "fp16", "per_minute_billing": true, "free_egress": true}', 'report_2026_11_30'),
('pipeline:video_ai_heavy', 'provider:salad_cloud', 'gpu:rtx_3090', 'lowest', 10.4, 1.04, 0.00, 1.04, '{"precision": "int8", "no_persistence": true, "preemptible": true}', 'report_2026_11_30'),
('pipeline:video_ai_heavy', 'provider:aws_spot', 'gpu:a10g', 'spot', 10.4, 4.16, 0.10, 4.26, '{"precision": "int8", "interruption_notice_min": 2}', 'report_2026_11_30'),
('pipeline:video_ai_heavy', 'provider:gcp_spot', 'gpu:l4', 'spot', 10.4, 4.16, 0.10, 4.26, '{"precision": "int8", "preemptible_max_hr": 24}', 'report_2026_11_30'),
('pipeline:video_ai_heavy', 'provider:colab', 'gpu:a100_80gb', 'pro_plus', 10.4, 8.32, 0.00, 8.32, '{"precision": "int8", "compute_units": true, "max_session_hr": 12}', 'report_2026_11_30');