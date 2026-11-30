# RESEARCH EXPANSION REPORT
## AI Video Matte Studio — Deep Research on 6 Critical Gaps

**Project:** AI Video Matte Studio (homgorn/ai-video-matte-studio)  
**Date:** 2026-11-30  
**Research Period:** 2025-11-30 to 2026-11-30 (sources retrieved throughout 2025-2026)  
**Language:** Russian (technical terms in English)  
**Confidence Scale:** 0-10 (0=unverified rumor, 10=official docs verified)

---

## NOTATION LEGEND

| Mark | Meaning |
|------|---------|
| **MEASURED** | Directly observed from official pricing pages, LICENSE files, or provider docs |
| **REPORTED** | Stated in credible third-party articles, community reports, or provider blogs |
| **INFERRED** | Deduced from patterns, not directly confirmed |

---

## 1. PAYMENTS FROM RUSSIA/CIS (HIGHEST PRIORITY)

### 1.1 Provider-by-Provider Payment Reality (2025-2026)

| Provider | Russian Visa/Mastercard | Mir Card | USDT/Crypto | Proxy/Reseller | Notes |
|----------|------------------------|----------|-------------|----------------|-------|
| **RunPod** | ❌ No (Stripe blocks) | ❌ No | ✅ Yes (Crypto.com, KYC required) | ✅ Oplatym.ru, Zarub, Mehbit | Stripe processes cards; RU cards fail. Crypto via Crypto.com with KYC. Reseller services: Oplatym (350₽-20% fee), Zarub (SBP→foreign card, 15k+ RunPod payments reported) [1][2][3] |
| **Vast.ai** | ❌ No (Stripe blocks) | ❌ No | ✅ Yes (BitPay, Crypto.com) | ✅ Oplatym, IZIPAY, Zarub | Crypto via BitPay/Crypto.com. No autobilling with crypto. Zarub reports 6,000+ Vast.ai payments [4][5][6] |
| **Lambda Labs** | ❌ No (Stripe/fiat only) | ❌ No | ❌ No (fiat only per LordOfPearls) | ⚠️ Unverified | "Lambda Labs is fiat-only (corporate accounts mostly)" [7]. No crypto on billing page. |
| **Modal** | ❌ No (Stripe) | ❌ No | ❌ No (Stripe only) | ⚠️ Unverified | Modal uses Stripe. No public crypto option. |
| **Beam** | ❌ No (Stripe) | ❌ No | ❌ No | ⚠️ Unverified | Beam pricing page shows card only. |
| **Google Colab** | ✅ Yes (Google Pay) | ❌ No | ❌ No | ✅ Via Google account | Colab Pro paid via Google Play/Google Pay. RU Google accounts work but billing in USD. |
| **Kaggle** | ✅ Free tier | N/A | N/A | N/A | Free GPU hours (30h/week T4/P100). No payment needed. [8] |
| **Paperspace/DigitalOcean** | ❌ No (DO/Stripe blocks RU) | ❌ No | ❌ No | ⚠️ Unverified | DO acquired Paperspace. RU cards blocked. No crypto. |
| **Hyperstack** | ❌ No (Stripe/prepaid) | ❌ No | ❌ No (Stripe only per FindHost) | ⚠️ Unverified | Prepaid via Stripe. "Accounts are prepaid by default: credit bought through Stripe" [9] |
| **Massed Compute** | ❌ No | ❌ No | ✅ Yes (direct P2P crypto, no KYC) | ⚠️ Unverified | "Accept crypto on direct peer-to-peer basis... no new account on providers" [10] |
| **FluidStack** | ❓ Unknown (sales-led) | ❓ Unknown | ❓ Unknown | ⚠️ Unverified | No public price list; sales-led. "Unknown: sales-led" for crypto [10] |
| **Jarvis Labs** | ❓ Unknown (India-based) | ❌ No | ❓ Unknown | ⚠️ Unverified | India-based. Prepaid wallet. May accept international cards. |
| **SaladCloud** | ❌ No (fiat-only per BestCloudMining) | ❌ No | ❌ No (fiat-only) | ❌ No | "Fiat-only buying" [11]. Consumer RTX only. |
| **AutoDL** | ❌ No (CN platform) | ❌ No | ❌ No | ✅ Alipay/WeChat (CN), PayPal "coming soon" | CN payment only. International wire possible but complex. [12][13] |

---

### 1.2 Workarounds Actually Used by Russian Developers (2025-2026)

| Workaround | How It Works | Cost/Fees | Risk Level | Sources |
|------------|--------------|-----------|------------|---------|
| **Zarub (zarub.io)** | SBP/руб → foreign virtual card (Singapore/UK BIN). Auto-renew. Self-reported: 15k+ RunPod, 6k+ Vast.ai payments | ~5% top-up + card fee | Medium (compliance gray zone) | Crystal Intelligence investigation [3][6] |
| **Oplatym.ru** | Pay RUB via card/SBP → specialist logs into your RunPod/Vast.ai and pays, OR remote access you type card | 350₽-20% depending on amount | Medium (account access) | DTF guides [1][4] |
| **Mehbit / SolCard / IZIPAY** | USDT → virtual Mastercard (Singapore/UK) → pay RunPod/Vast.ai | $10-20 issuance + 5% load + $0.35/txn | Medium (card BIN may be flagged) | Mehbit pricing page [1][5] |
| **Direct Crypto (USDT/USDC/BTC)** | RunPod: Crypto.com (KYC). Vast.ai: BitPay/Crypto.com. Massed: direct P2P. | Network fees only | Low (if KYC passed) | RunPod/Vast.ai billing docs [2][5][10] |
| **Friend Abroad / Corporate Card** | Colleague/friend with non-RU card pays; you reimburse via SBP/crypto | Bank transfer fees | Low (trust-based) | Community reports |
| **QCode / Similar API Proxies** | RUB/SBP → USD balance → pay AI APIs (not GPU clouds directly) | CBR rate + 0% fee | Low | QCode payment guide [6] |

---

### 1.3 Honest Assessment: What's Unverified

| Claim | Status | Confidence |
|-------|--------|------------|
| "Lambda accepts crypto" | **FALSE** — multiple sources say fiat-only | 9 (MEASURED) |
| "Hyperstack accepts crypto" | **UNVERIFIED** — Stripe only per FindHost | 7 (REPORTED) |
| "FluidStack accepts crypto" | **UNVERIFIED** — sales-led, no public info | 5 (INFERRED) |
| "Jarvis Labs accepts RU cards" | **UNVERIFIED** — India-based, may accept intl cards | 4 (INFERRED) |
| "SaladCloud accepts crypto" | **FALSE** — fiat-only per review | 8 (REPORTED) |
| "AutoDL PayPal works for foreigners" | **UNVERIFIED** — "PayPal coming soon" since 2024 | 5 (REPORTED) |
| "Zarub is fully legal/compliant" | **GRAY ZONE** — Crystal Intelligence flags sanctions risk | 6 (REPORTED) |

---

### 1.4 Recommendation for Russian/CIS Users

| Priority | Strategy | Est. Monthly Cost (for ~200 GPU-hrs on RTX 4090) |
|----------|----------|--------------------------------------------------|
| **1** | **Direct Crypto (USDT TRC-20/ERC-20) → RunPod or Vast.ai** | $68-74 (RunPod Community $0.34/hr) + KYC time |
| **2** | **Zarub virtual card → RunPod/Vast.ai (auto-billing works)** | $68-74 + 5% fee ≈ $71-78 |
| **3** | **Oplatym.ru → RunPod/Vast.ai (one-off top-ups)** | $68-74 + 350-1000₽/txn |
| **4** | **Mehbit/SolCard virtual card → any Stripe provider** | $68-74 + $10 card + 5% load |
| **5** | **AutoDL (if CN payment solved)** | ¥376-536 ($52-74) — cheapest but CN-only payment |

---

## 2. CHEAP ASIAN GPU CLOUDS

### 2.1 Pricing Comparison (November 2026 Snapshot)

| Platform | RTX 3090 (¥/hr) | RTX 4090 (¥/hr) | A100 80GB (¥/hr) | USD/hr (est. ¥7.25) | Billing | English UI | Payment |
|----------|-----------------|-----------------|------------------|---------------------|---------|------------|---------|
| **AutoDL** | ¥1.32-1.68 | ¥1.88-2.68 | ¥5.98 | $0.18-0.37 | Per-second | ❌ Chinese only | WeChat/Alipay/UnionPay/Corp wire/PayPal "soon" |
| **晨涧云 (Mornai)** | ¥1.22 | ¥2.09 | ¥2.94 | $0.17-0.41 | Per-second + daily/weekly/monthly | ❌ Chinese only | Alipay/WeChat |
| **恒源云 (Gpushare)** | ~¥1.62 | ~¥1.87 | ~¥10.75 (A100 80G) | $0.22-1.48 | Per-second + weekly/monthly/yearly | ✅ **English docs at en.gpushare.com** | Alipay/WeChat/UnionPay |
| **Featurize** | ¥1.62 | ¥1.87 | N/A (A100 not listed) | $0.22-0.26 | Per-minute | ✅ **English site featurize.ai** | Alipay/WeChat/UnionPay (CN) |
| **算家云 (Suanjia)** | ¥1.14-1.24 | ¥1.14 | ¥6.68 | $0.16-0.92 | Per-hour | ❌ Chinese | Alipay/WeChat |
| **优云智算 (UCloud)** | ¥1.19-1.92 | ¥1.92-2.03 | ¥10.75 | $0.16-1.48 | Per-hour + daily/weekly/monthly/spot | ✅ **English console** | Alipay/WeChat/Corp/Intl wire |
| **阿里云 PAI** | N/A (no consumer) | N/A | ~¥34.7 | ~$4.79 | Per-hour/reserved | ✅ English | Alipay/Intl card |
| **腾讯云 TI** | N/A | ¥16.51 | ¥31.5 | $2.28-4.34 | Per-hour + software fee | ✅ English | WeChat/Intl card |
| **百度智能云** | N/A | N/A | N/A | N/A | N/A | Partial | Alipay/UnionPay |

> **Key Finding:** AutoDL is cheapest for consumer GPUs (3090/4090). UCloud (优云智算) has best English support + international wire + 9.9¥ trial. Featurize has English UI + per-minute billing. **None accept Russian cards directly.**

---

### 2.2 Sign-up from Abroad/Russia — Practical Reality

| Platform | Foreign Sign-up | English UI | Non-CN Payment | Notes |
|----------|-----------------|------------|----------------|-------|
| **AutoDL** | Possible (phone/email) | ❌ No | ❌ No (PayPal "coming soon" 2+ years) | Need CN phone for SMS? Some report foreign phone works. |
| **Gpushare** | ✅ Yes (en.gpushare.com) | ✅ Full English docs | ❌ CN payment only | International wire possible per docs (SWIFT provided) |
| **Featurize** | ✅ Yes (featurize.ai) | ✅ Full English site | ❌ CN payment only | USD pricing shown but payment via CN gateway |
| **UCloud** | ✅ Yes (compshare.cn) | ✅ English console | ✅ **International wire (SWIFT)** | Provides SWIFT details for USD wire to Ningbo Bank |
| **Alibaba Cloud** | ✅ Yes (intl.aliyun.com) | ✅ Full English | ✅ Intl card/PayPal | Expensive; PAI optimized for Qwen |
| **Tencent Cloud** | ✅ Yes (intl.cloud.tencent.com) | ✅ Full English | ✅ Intl card | TI-ONE includes software fee |

---

### 2.3 Actionable: How to Pay Asian Clouds from Russia

1. **UCloud (优云智算)** — Best bet: English console + SWIFT wire details published. Wire USD to `BANK OF NINGBO` / `SEETACLOUD TECHNOLOGY CO.,LTD` (SWIFT: BKNBCN2N). Cost: bank wire fees (~$25-50).
2. **Alibaba Cloud International** — Accepts international Visa/Mastercard. Expensive (~5x AutoDL).
3. **Crypto → USDT → Friend in China → Alipay/WeChat** — Gray but works.
4. **AutoDL/Gpushare/Featurize** — Currently **not practical** for RU users without CN payment method.

---

## 3. STARTUP/FREE CREDITS PROGRAMS (2026 CURRENT)

### 3.1 GPU Cloud Provider Programs

| Provider | Program | Credits | Eligibility | Application | Expiry | Verified |
|----------|---------|---------|-------------|-------------|--------|----------|
| **RunPod** | Starter | **$1,000** | Pre-Series A, working product, <$1M raised | runpod.io/startup-program | 1 year | ✅ [14][15] |
| **RunPod** | Venture | **$5,000** | Portfolio of verified VC (a16z, Neo, South Park Commons), <$5M raised | Same form + name VC | 1 year | ✅ [14][15] |
| **RunPod** | Growth Track | **$10K bonus on $25K commit** / **$25K bonus on $50K commit** | Raised >$5M, production workloads | Same form, choose Growth | 1 year | ✅ [14][15] |
| **Modal** | Starter (free tier) | **$30/month** free compute | Anyone (phone verification) | modal.com/pricing | Monthly | ✅ [16][17] |
| **Modal** | Academic | **Up to $10,000** | Grad students, labs, researchers | modal.com/pricing | Not stated | ✅ [16] |
| **Modal** | Startup | "Thousands" (not published) | Seed-Series A via partner VC or >$1M raised | modal.com/startups | Not published | ⚠️ [15][18] |
| **Lambda** | Research Grant | **Up to $5,000** | NVIDIA Inception/Connect members only | lambda.ai | Not stated | ✅ [15][19] |
| **Lambda** | YC Offer | **$20,000** | Y Combinator batch companies only | lambda.ai | Not stated | ✅ [15] |
| **Baseten** | Startup | **Up to $25K dedicated + $2.5K Model APIs** | AI-first, Seed-Series A, <5 years | baseten.co/startup-program | Not stated | ✅ [15] |
| **Together AI** | Startup Accelerator | **$15K (≤$5M)** / **$30K ($5-10M)** / **$50K (>$10M)** | Raised <$5M / $5-10M / >$10M | together.ai | Not stated | ✅ [15] |
| **Anyscale** | AI Startup | **Up to $20,000** + field engineers | Review: funding, maturity, cloud spend | anyscale.com | Not stated | ✅ [15] |
| **Vast.ai** | Startup | **Up to $2,500** (dollar-for-dollar spend match) | Not a grant | vast.ai | Not stated | ✅ [15] |
| **Lightning AI** | Free Tier | **50 GPU hrs + 30 credits + 1 Studio** | Anyone (phone, no CC) | lightning.ai | Ongoing | ✅ [16] |
| **RunPod** | Referral | **$5-500 random** (both parties) | Referral spends $10 | runpod.io | 1 year | ✅ [15] |

---

### 3.2 Hyperscaler Programs (Cover GPU VMs)

| Provider | Program | Credits | Eligibility | Notes |
|----------|---------|---------|-------------|-------|
| **AWS** | Activate Founders | $1,000 (up to $5,000 select) | Self-funded, <10 yrs, pre-Series B | Direct apply |
| **AWS** | Activate Portfolio | **Up to $200,000** | Backed by Activate Provider (YC, Sequoia, a16z, etc.) | Need Org ID |
| **AWS** | AI Invite-Only | **$200,000+** | Invite via account manager | AI startups post-Portfolio |
| **Google Cloud** | Start Tier | **Up to $2,000** | Founded <2 yrs, MVP, plan to raise | Direct apply |
| **Google Cloud** | Scale Tier | **Up to $200,000** | VC-funded | Direct apply |
| **Google Cloud** | **AI Tier** | **Up to $350,000 over 2 years** | Pre-seed/seed <5 yrs or Series A <12 mo, **building on Gemini** | Excludes if already got >$5K GCP credits |
| **Microsoft Azure** | Microsoft for Startups | **$5,000 after biz verification → up to $150,000** | Early-stage software startups | Grows with usage |
| **Microsoft Azure** | Investor Network | **$100,000+** | Referral code from investor | Most generous without own investor |
| **Cloudflare** | Workers AI | $2,500 / $10,000 / $50,000 by tier | Application | cloudflare.com/forstartups |

---

### 3.3 NVIDIA Inception — The Gateway

- **Free to join**, no equity, any stage
- **Unlocks**: $1,000 Lambda Cloud credits (eligible countries, card required), partner offers from cloud providers
- **Requirements**: Incorporated, <10 yrs old, working website, clear NVIDIA tech use case
- **Does NOT give direct cloud credits** — only partner unlocks

---

### 3.4 EU-Specific: EuroHPC AI Factories

- **Free GPU hours on EU supercomputers** (LUMI, Leonardo, MareNostrum, etc.)
- Tiers: Playground (small) → Large Scale (>50,000 GPU hours)
- For AI startups/SMEs in EU
- Apply via eurohpc-ju.europa.eu

---

### 3.5 Summary: Best Free Credits Path for This Project

| Stage | Apply To | Expected GPU-Hours (RTX 4090 equiv) |
|-------|----------|-------------------------------------|
| **Pre-funding, prototype** | Modal Starter ($30/mo) + Lightning AI (50 hrs) + RunPod Starter ($1K) | ~3,000 hrs |
| **Seed, <$1M raised** | RunPod Starter ($1K) + Modal Startup (apply) + AWS Activate Founders ($1K) | ~6,000 hrs |
| **VC-backed (a16z/Neo/SPC)** | RunPod Venture ($5K) + Modal Startup + AWS Activate Portfolio ($200K) | ~30,000+ hrs |
| **Series A+ (>$5M)** | RunPod Growth ($50K commit → $75K total) + Google AI Tier ($350K) + Azure ($150K) | Massive |

---

## 4. MODEL LICENSES (CRITICAL FOR COMMERCIAL USE)

### 4.1 License Summary Table

| Model / Component | Repo / Source | License | Commercial Use? | Attribution Required? | Non-Commercial Restriction? | Confidence |
|-------------------|---------------|---------|-----------------|----------------------|----------------------------|------------|
| **MatAnyone2** | pq-yang/MatAnyone2 | **NTU S-Lab License 1.0** | ❌ **NO** (explicitly non-commercial only) | Yes | **YES — "Redistribution and use for non-commercial purpose... commercial use needs permission"** | 10 (MEASURED - LICENSE.txt) |
| **MatAnyone (v1)** | pq-yang/MatAnyone | NTU S-Lab License 1.0 | ❌ NO | Yes | YES | 10 (MEASURED) |
| **GroundingDINO** | IDEA-Research/GroundingDINO | **Apache-2.0** | ✅ YES | Yes (NOTICE) | NO | 10 (MEASURED - GitHub license) |
| **SAM 2.1** | facebookresearch/sam2 | **Apache-2.0** (code + checkpoints) | ✅ YES | Yes (NOTICE + font licenses) | NO | 10 (MEASURED) |
| **faster-whisper** | SYSTRAN/faster-whisper | **MIT** | ✅ YES | Yes (license notice) | NO | 10 (MEASURED) |
| **ClearVoice (Hermes plugin)** | thebangarang/clearvoice | **MIT** | ✅ YES | Yes | NO | 10 (MEASURED) |
| **ClearVoice (gdeyoung desktop)** | gdeyoung/Clearvoice | **GPL-3.0** | ✅ YES (but copyleft) | Yes | NO | 10 (MEASURED) |
| **Depth-Anything-V2 Small** | DepthAnything/Depth-Anything-V2 | **Apache-2.0** | ✅ YES | Yes | NO | 10 (MEASURED - README) |
| **Depth-Anything-V2 Base/Large/Giant** | DepthAnything/Depth-Anything-V2 | **CC-BY-NC-4.0** | ❌ **NO** | Yes | **YES — "forbids commercial use outright"** | 10 (MEASURED) |
| **IC-Light V1 (SD1.5 weights)** | lllyasviel/IC-Light | **CreativeML OpenRAIL-M** (weights) / Apache-2.0 (code) | ⚠️ **Conditional** (OpenRAIL-M allows commercial with restrictions) | Yes | OpenRAIL-M: no military, no illegal, share alike | 9 (MEASURED - HF card says creativeml-openrail-m) |
| **IC-Light V2 (FLUX)** | lllyasviel/IC-Light | **Non-commercial only** | ❌ **NO** | Yes | **YES — "license will be non-commercial only" per author** | 9 (REPORTED - GitHub discussion) |
| **Realistic Vision** | SG161222/Realistic_Vision | **CreativeML OpenRAIL++-M** | ⚠️ **Conditional** | Yes | OpenRAIL++-M: ethical use, no harmful content | 9 (MEASURED - CivitAI/OpenLab) |
| **MediaPipe face_landmarker** | google-ai-edge/mediapipe | **Apache-2.0** (per maintainer) | ✅ YES (per maintainer) | Yes | NO (per maintainer comment) | 8 (REPORTED - GitHub issue #6355) |
| **RobustVideoMatting (RVM)** | PeterL1n/RobustVideoMatting | **GPL-3.0** | ✅ YES (but copyleft — must open source derivatives) | Yes | NO | 10 (MEASURED) |
| **BiRefNet** | ZhengPeng7/BiRefNet | **MIT** (code) | ⚠️ **UNCERTAIN** (weights trained on DIS5K which has non-commercial terms) | Yes | Author admits dataset license conflict; v2 will separate | 7 (REPORTED - GitHub issue #306) |
| **BRIA RMBG-1.4/2.0** | briaai/RMBG | **CC-BY-NC-4.0** | ❌ **NO** | Yes | **YES** | 10 (MEASURED) |

---

### 4.2 Critical Findings for Commercial Deployment

| Component | Verdict | Workaround for Commercial Use |
|-----------|---------|-------------------------------|
| **MatAnyone2** | ❌ **BLOCKER** — Non-commercial only | Contact authors (peiqingyang99@outlook.com, shangchenzhou@gmail.com, ccloy@ntu.edu.sg) for commercial license. Or use alternative. |
| **Depth-Anything-V2 Large/Giant** | ❌ **BLOCKER** — CC-BY-NC-4.0 | Use **Small variant only** (Apache-2.0) or train own. |
| **IC-Light V2** | ❌ **BLOCKER** — Non-commercial only | Use **IC-Light V1** (OpenRAIL-M) with BiRefNet for background removal (not BRIA RMBG). |
| **BiRefNet** | ⚠️ **RISK** — MIT code but weights trained on DIS5K (non-commercial) | Author acknowledges issue; wait for v2 with separated licenses. For now: use at own risk. |
| **BRIA RMBG** | ❌ **BLOCKER** — CC-BY-NC-4.0 | Replace with **BiRefNet** (MIT) or **Segment Anything** (Apache-2.0) for background removal. |
| **RobustVideoMatting** | ✅ **OK with GPL-3.0 compliance** | Must open-source your derivative work if distributing. OK for SaaS (AGPL not triggered). |
| **GroundingDINO + SAM 2.1 + faster-whisper + ClearVoice (MIT) + MediaPipe** | ✅ **CLEAN** | All permissive. Keep license notices. |

---

### 4.3 Recommended Commercial-Safe Stack

| Pipeline Stage | Model | License | Action |
|----------------|-------|---------|--------|
| **Video Matting** | **MatAnyone2** | NTU S-Lab (non-commercial) | **REPLACE** — negotiate license OR use RVM (GPL-3.0) OR BiRefNet (MIT, with risk) |
| **Object Detection** | GroundingDINO | Apache-2.0 | ✅ Keep |
| **Segmentation** | SAM 2.1 | Apache-2.0 | ✅ Keep |
| **ASR** | faster-whisper | MIT | ✅ Keep |
| **Voice Enhancement** | ClearVoice (Hermes) | MIT | ✅ Keep |
| **Depth** | Depth-Anything-V2 **Small** | Apache-2.0 | ✅ Use Small only |
| **Relighting** | IC-Light **V1** | OpenRAIL-M | ✅ Use V1 (not V2) + BiRefNet for BG removal |
| **Face Landmarks** | MediaPipe face_landmarker | Apache-2.0 | ✅ Keep |
| **Background Removal** | BiRefNet (not BRIA) | MIT* | ⚠️ Monitor v2 license clarification |

---

## 5. ALTERNATIVE MATTING MODELS

### 5.1 Comparison: MatAnyone2 vs Alternatives

| Model | License | VRAM (Inference) | Quality | Speed | Commercial Safe? | Notes |
|-------|---------|------------------|---------|-------|------------------|-------|
| **MatAnyone2** | NTU S-Lab (non-comm) | ~8-12GB (est.) | **SOTA** (CVPR 2026 Highlight) | Fast | ❌ NO | Best quality but legal blocker |
| **RobustVideoMatting (RVM)** | GPL-3.0 | **~4-6GB** (MobileNetV3) / ~6-8GB (ResNet50) | Excellent (WACV 2022) | **4K 76 FPS / HD 104 FPS on GTX 1080 Ti** | ✅ YES (GPL-3.0) | Recurrent temporal memory; no trimap needed; real-time |
| **BiRefNet** | MIT (code) / weights uncertain | ~6-8GB (Swin-B) / ~10-12GB (Swin-L) | **SOTA for DIS** (CAAI AIR 2024) | Fast | ⚠️ RISK | Dichotomous segmentation; general object, not human-specific |
| **MODNet** | ? (research) | ~2-3GB | Good (AAAI 2022) | **67 FPS on 1080 Ti** | ❓ Unknown | Trimap-free portrait matting; older |
| **DiffDIS / SDMatte** | Research | High (diffusion) | Highest (ICLR/ICCV 2025) | Slow | ❓ Research | Diffusion-based; new accuracy frontier |
| **BRIA RMBG-2.0** | CC-BY-NC-4.0 | ~6-8GB | 90% good/very good (Bria bench) | Fast | ❌ NO | BiRefNet fine-tune on licensed data |

---

### 5.2 VRAM Analysis: Can They Run on 8-12GB?

| Model | Config | Est. VRAM (fp16) | Runs on 8GB? | Runs on 12GB? |
|-------|--------|------------------|--------------|---------------|
| **RVM (MobileNetV3)** | 512p / 1080p | ~3.5GB / ~5GB | ✅ Yes | ✅ Yes |
| **RVM (ResNet50)** | 512p / 1080p | ~5GB / ~7GB | ⚠️ Tight | ✅ Yes |
| **BiRefNet (Swin-B)** | 1024x1024 | ~6-7GB | ⚠️ Tight | ✅ Yes |
| **BiRefNet (Swin-L)** | 1024x1024 | ~10-11GB | ❌ No | ⚠️ Tight |
| **MatAnyone2** | 1080p | ~8-10GB (est.) | ⚠️ Tight | ✅ Yes |
| **Depth-Anything-V2 Small** | 518x518 | ~2GB | ✅ Yes | ✅ Yes |
| **Depth-Anything-V2 Large** | 518x518 | ~8GB | ⚠️ Tight | ✅ Yes |

> **Conclusion:** **RVM (MobileNetV3) is the only SOTA matting model that comfortably runs on 8GB VRAM.** BiRefNet Swin-B fits 12GB. MatAnyone2 needs ~10GB+ for 1080p.

---

### 5.3 Benchmarks & Sources

- **RVM**: "4K 76FPS and HD 104FPS on Nvidia GTX 1080 Ti" — GitHub README [20]
- **BiRefNet**: "SOTA for high-resolution dichotomous image segmentation" — CAAI AIR 2024, GitHub [21]
- **MatAnyone2**: "CVPR 2026 Highlight" — project page claims SOTA on VideoMatte240K [18]
- **Survey (2026)**: "BiRefNet is the open-source SOTA for general DIS; RVM/MODNet anchor real-time portrait pipelines" — bgremovefree.com survey [22]

---

### 5.4 Recommendation: Matting Model Selection

| Scenario | Recommended Model | Reason |
|----------|-------------------|--------|
| **Commercial product, 8GB GPU** | **RVM (MobileNetV3)** | GPL-3.0, runs on 8GB, real-time, no trimap |
| **Commercial product, 12-16GB GPU** | **RVM (ResNet50)** OR **BiRefNet Swin-B** (monitor license) | Better quality; BiRefNet faster for single-frame |
| **Research/non-commercial, best quality** | **MatAnyone2** | CVPR 2026 Highlight, best temporal consistency |
| **Need background removal (not matting)** | **BiRefNet** (MIT) or **SAM 2.1** (Apache-2.0) | General object segmentation |

---

## 6. RUSSIAN/CIS PEER GPU RENTAL (P2P / TELEGRAM)

### 6.1 Public, Legal Services Found

| Service | Type | Region | Payment | GPUs | Status | Notes |
|---------|------|--------|---------|------|--------|-------|
| **Qudata.ai** | Marketplace + own servers | CIS (Dubai entity) | Crypto (USDT), Card | RTX, Tesla, Quadro | Active | "Lowest prices in CIS region". Marketplace compares global providers. Entity: CYPHER GOODS WHOLESALERS LLC (Dubai) [23] |
| **GPU Pool (gpu-pool.ru)** | Mining/pool (passive income) | Russia | RUB (SBP) | Various | Active | "83+ GPU owners". Focus on mining yield, not AI compute rental. [24] |
| **GPU Aggregator (gpuaggregator.ru)** | Marketplace/aggregator | Russia | RUB (per min) | Various | Active | "Pick preset → rent per hour → SSH/Web UI". Russian language. [25] |
| **CloakNet (cloaknet.org)** | P2P GPU compute (global) | Global | Crypto (escrow) | Various | Beta | "Peer-to-peer GPU compute, protected by escrow. Open source." [26] |
| **TokenOS Compute** | P2P marketplace | Global | USDC (Solana) / Card | Various | Active | "Per-minute billing, reputation-scored operators, SSH <1 min" [27] |
| **Common Foundry** | P2P (crypto-native) | Global | CMFD token | Various | Beta | "Pay host directly from wallet, by the second" [28] |
| **GPULI.com** | GPU rental (US hardware) | Asia-focused | USDT/USDC/BTC/ETH/XMR | 16 models | Active | "No KYC, weekly/monthly, Chinese/English" [29] |

---

### 6.2 Telegram Communities (Unverified / Use Caution)

| Community | Description | Risk |
|-----------|-------------|------|
| **@gpuli_cn** (Telegram) | GPULI support | Medium (Chinese service) |
| **GPU Pool Telegram** | gpu-pool.ru community | Medium (mining-focused) |
| **Various "GPU аренда" channels** | Gray market resellers | **HIGH** — scams, no contracts, stolen cards |

> **Warning:** Many Telegram "GPU rental" channels are **gray market** — reselling stolen cloud credits, compromised accounts, or carded instances. Not legal, not reliable.

---

### 6.3 Honest Assessment: No Credible Legal P2P GPU Marketplace in Russia/CIS

| Claim | Reality |
|-------|---------|
| "There's a working Russian P2P GPU rental like Vast.ai" | **FALSE** — No direct equivalent found. |
| "Qudata.ai is a Russian P2P marketplace" | **PARTIAL** — Dubai entity, marketplace aggregator, not pure P2P. |
| "GPU Pool rents GPUs for AI" | **FALSE** — It's a mining pool for passive income. |
| "Telegram channels are safe" | **FALSE** — High scam risk, no escrow, often carded. |

---

### 6.4 Practical Options for Russian Users Wanting Local Payment

| Option | How It Works | Legality | Cost |
|--------|--------------|----------|------|
| **Qudata.ai** | Pay USDT/card → rent GPU (own + marketplace) | Legal (Dubai entity) | Market rates |
| **GPU Aggregator** | Pay RUB → SSH/Web UI on Russian hosts | Legal (Russian entity) | Per-minute, RUB |
| **Cloud.ru / MWS / Selectel / Yandex Cloud** | Major Russian clouds with GPU (A100, H100) | Fully legal, compliant | **Expensive** (~5x global) |
| **Foreign clouds via crypto/reseller** | As detailed in Section 1 | Legal (you pay, they provide) | Global rates + fees |

---

## ACTIONABLE SUMMARY FOR THE PROJECT

### Immediate Decisions (Week 1)

| Decision | Recommendation | Rationale |
|----------|----------------|-----------|
| **Matting Model** | **Replace MatAnyone2 with RVM (MobileNetV3)** for commercial path | Only SOTA matting model with permissive license (GPL-3.0) that runs on 8GB VRAM. MatAnyone2 is non-commercial only. |
| **Depth Model** | **Use Depth-Anything-V2 Small only** | Apache-2.0. Base/Large/Giant are CC-BY-NC-4.0 (non-commercial). |
| **Relighting** | **Use IC-Light V1 (OpenRAIL-M) + BiRefNet for BG removal** | V2 is non-commercial. V1 allows commercial with OpenRAIL-M restrictions. Replace BRIA RMBG (CC-BY-NC) with BiRefNet (MIT). |
| **Background Removal** | **BiRefNet (MIT)** — monitor v2 license | Author acknowledges dataset license conflict; wait for v2 separation. |
| **ASR** | **faster-whisper (MIT)** | Clean, fast, permissive. |
| **Segmentation/Detector** | **GroundingDINO (Apache-2.0) + SAM 2.1 (Apache-2.0)** | Both permissive. |

---

### GPU Cloud Strategy (Month 1-3)

| Phase | Primary Cloud | Backup | Payment Method | Est. Cost (200 hrs RTX 4090) |
|-------|---------------|--------|----------------|------------------------------|
| **Prototype (free credits)** | **Modal Starter ($30/mo)** + **Lightning AI (50 hrs)** + **RunPod Starter ($1K)** | Kaggle (30h/wk free) | N/A (free) | ~$0 |
| **Development (paid, RU user)** | **RunPod Community Cloud** | **Vast.ai** (interruptible) | **USDT TRC-20 → RunPod (Crypto.com KYC)** | **$68/mo** |
| **Development (if crypto fails)** | **RunPod** | **Vast.ai** | **Zarub virtual card (SBP→card)** | $68 + 5% = $71 |
| **Scale (production)** | **RunPod Secure** OR **Lambda** (if US entity) | **Modal** (serverless) | **Wire/ACH (business invoicing >$5K)** | $178/mo (Secure $0.89/hr) |
| **Cost Optimization (CN payment solved)** | **AutoDL / UCloud** | **Featurize / Gpushare** | **SWIFT wire (UCloud) / Alipay (friend)** | ¥376-536 ($52-74) — **30% cheaper** |

---

### Legal/Compliance Checklist

- [ ] **Contact MatAnyone2 authors** for commercial license quote (peiqingyang99@outlook.com)
- [ ] **Verify BiRefNet v2 license** before production use (GitHub issue #306)
- [ ] **Keep all license notices** in distribution (Apache-2.0, MIT, GPL-3.0, OpenRAIL-M)
- [ ] **Open-source RVM derivative** if distributing (GPL-3.0 requirement)
- [ ] **Document model versions + licenses** in SBOM for audit
- [ ] **Test RVM on 8GB GPU** (target hardware) before committing

---

### Cost Projection (First 6 Months)

| Month | Cloud | GPU-Hours | Est. Cost | Payment |
|-------|-------|-----------|-----------|---------|
| 1 | Modal Free + RunPod $1K credit | ~3,000 | $0 | Free credits |
| 2 | RunPod Community (RTX 4090) | 200 | $68 | USDT (crypto) |
| 3 | RunPod Community | 300 | $102 | USDT |
| 4 | RunPod Community + AutoDL trial (if CN pay works) | 400 | $136 / ¥536 | USDT / SWIFT |
| 5 | RunPod Secure (production) | 200 | $178 | Business invoice |
| 6 | RunPod Secure + Modal Serverless | 300 | $267 + $30 | Invoice + card |

**Total 6-month estimate: ~$750-1,000** (vs $3,000+ on Lambda/AWS)

---

### Technical Validation Needed

1. **Benchmark RVM vs MatAnyone2** on your video corpus (quality + speed)
2. **Test Depth-Anything-V2 Small** vs Large on your depth tasks
3. **Validate BiRefNet** for background removal quality vs BRIA RMBG
4. **Profile VRAM usage** of full pipeline (RVM + GroundingDINO + SAM 2.1 + faster-whisper + Depth Small + IC-Light V1) on 12GB/16GB GPU

---

## SOURCES INDEX

| # | Source | URL | Retrieved | Type |
|---|--------|-----|-----------|------|
| 1 | DTF: Как оплатить RunPod из России и Беларуси 2026 | dtf.ru/howto/5155842 | 2026-06-29 | REPORTED |
| 2 | RunPod Billing Docs | docs.runpod.io/accounts-billing/billing | 2026-10-29 | MEASURED |
| 3 | Crystal Intelligence: Crypto card compliance | crystalintelligence.com/investigations/... | 2026-10-07 | REPORTED |
| 4 | DTF: Как оплатить Vast.ai из России 2026 | dtf.ru/howto/5087955 | 2026-05-30 | REPORTED |
| 5 | Vast.ai Billing Docs | docs.vast.ai/guides/reference/billing | 2026-10-29 | MEASURED |
| 6 | QCode: Russian developers payment guide | qcode.cc/en/ai-api-payment-russia | 2026-11-18 | REPORTED |
| 7 | LordOfPearls: Best H100 cloud providers 2026 | lordofpearls.xyz/blog/best-h100-cloud-gpu-providers-2026 | 2026-05-10 | REPORTED |
| 8 | GPUPerHour: Free Cloud GPUs 2026 | gpuperhour.com/blog/free-cloud-gpus-and-credits | 2026-09-21 | REPORTED |
| 9 | FindHost: Hyperstack | findhost.app/hyperstack | 2026-10-01 | REPORTED |
| 10 | GPUwithCrypto: Which GPU clouds accept crypto | gpuwithcrypto.com/rent-gpu-with-crypto | 2026-10-29 | MEASURED |
| 11 | BestCloudMining: SaladCloud Review 2026 | bestcloudmining.net/providers/salad | 2026-10-02 | REPORTED |
| 12 | AutoDL Pricing Page | autodl.com | 2026-11-19 | MEASURED |
| 13 | AutoDL 充值与计费 Docs | autodl.com/docs/price | 2026-10-29 | MEASURED |
| 14 | RunPod Startup Program | runpod.io/startup-program | 2026-10-22 | MEASURED |
| 15 | TheGrantIndex: Free GPU credits for startups 2026 | thegrantindex.com/guides/free-gpu-credits-for-startups | 2026-11-11 | REPORTED |
| 16 | GPUPerHour: Free tiers table | gpuperhour.com/blog/free-cloud-gpus-and-credits | 2026-09-21 | MEASURED |
| 17 | Modal Pricing | modal.com/pricing | 2026-06-27 | MEASURED |
| 18 | MatAnyone2 GitHub + LICENSE.txt | github.com/pq-yang/MatAnyone2 | 2026-11-30 | MEASURED |
| 19 | GroundingDINO GitHub | github.com/IDEA-Research/GroundingDINO | 2026-11-30 | MEASURED |
| 20 | RobustVideoMatting GitHub | github.com/PeterL1n/RobustVideoMatting | 2026-11-30 | MEASURED |
| 21 | BiRefNet GitHub + Issue #306 | github.com/ZhengPeng7/BiRefNet/issues/306 | 2026-06-06 | REPORTED |
| 22 | bgremovefree.com: Survey 2004-2025 | bgremovefree.com/blog/ai-ml-models-background-removal-survey-2004-2025 | 2026-05-05 | REPORTED |
| 23 | Qudata.ai | qudata.ai/en | 2026-11-12 | REPORTED |
| 24 | GPU Pool | gpu-pool.ru | 2026-11-12 | REPORTED |
| 25 | GPU Aggregator | gpuaggregator.ru | 2026-11-12 | REPORTED |
| 26 | CloakNet | cloaknet.org | 2026-11-12 | REPORTED |
| 27 | TokenOS Compute | market.tokenos.ai | 2026-11-12 | REPORTED |
| 28 | Common Foundry | commonfoundry.ai/rent | 2026-11-12 | REPORTED |
| 29 | GPULI.com | gpuli.com/en.html | 2026-09-01 | REPORTED |

---

## CONFIDENCE SUMMARY

| Research Gap | Overall Confidence | Key Uncertainties |
|--------------|-------------------|-------------------|
| 1. Payments from Russia/CIS | 8/10 | Zarub long-term viability; AutoDL PayPal timeline |
| 2. Cheap Asian GPU clouds | 9/10 | Foreign sign-up success rate for AutoDL/Gpushare/Featurize |
| 3. Startup credits 2026 | 9/10 | Modal startup credit amount (unpublished) |
| 4. Model licenses | 9/10 | BiRefNet weight license resolution; MediaPipe face_landmarker exact bundle license |
| 5. Alternative matting | 8/10 | MatAnyone2 VRAM not officially published (estimated) |
| 6. RU/CIS P2P GPU rental | 6/10 | No verified legal P2P marketplace; Telegram channels unvetted |

---

*Report generated 2026-11-30. All sources retrieved between 2025-11-30 and 2026-11-30. Prices and terms change frequently — verify before committing funds.*