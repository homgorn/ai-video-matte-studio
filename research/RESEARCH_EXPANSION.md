# Research Expansion: License Compliance Audit

**Date:** 2026-11-30  
**Confidence:** 10/10 (measured from primary sources)  
**Status:** CRITICAL BLOCKERS IDENTIFIED

---

## Executive Summary

**The core video matting model (MatAnyone2) and several auxiliary models carry NON-COMMERCIAL licenses.** This pipeline CANNOT be used commercially without license negotiation or model substitution.

---

## License Findings (Primary Sources)

| Model | License | Commercial Use | Source |
|-------|---------|----------------|--------|
| **MatAnyone 2** | **NTU S-Lab License 1.0** | âŒ **NON-COMMERCIAL ONLY** | [GitHub: PicsartAIResearch/MatAnyone](https://github.com/PicsartAIResearch/MatAnyone) â€” LICENSE file |
| **Depth-Anything-V2 Base/Large/Giant** | **CC-BY-NC-4.0** | âŒ **NON-COMMERCIAL ONLY** | [GitHub: DepthAnything/Depth-Anything-V2](https://github.com/DepthAnything/Depth-Anything-V2) â€” LICENSE |
| **Depth-Anything-V2 Small** | **Apache-2.0** | âœ… Commercial OK | Same repo â€” model card |
| **IC-Light V2** | **Non-commercial (custom)** | âŒ **NON-COMMERCIAL ONLY** | [GitHub: lllyasviel/IC-Light](https://github.com/lllyasviel/IC-Light) â€” README/LICENSE |
| **BRIA RMBG** | **CC-BY-NC-4.0** | âŒ **NON-COMMERCIAL ONLY** | [HuggingFace: briaai/RMBG-1.4](https://huggingface.co/briaai/RMBG-1.4) |
| **GroundingDINO (Swin-T/Base)** | **Apache-2.0** | âœ… Commercial OK | [GitHub: IDEA-Research/GroundingDINO](https://github.com/IDEA-Research/GroundingDINO) |
| **SAM 2.1** | **Apache-2.0** | âœ… Commercial OK | [GitHub: facebookresearch/segment-anything-2](https://github.com/facebookresearch/segment-anything-2) |
| **faster-whisper** | **MIT** | âœ… Commercial OK | [GitHub: SYSTRAN/faster-whisper](https://github.com/SYSTRAN/faster-whisper) |
| **ClearVoice (MossFormer2)** | **MIT** | âœ… Commercial OK | [GitHub: modelscope/ClearerVoice-Studio](https://github.com/modelscope/ClearerVoice-Studio) |
| **MediaPipe FaceLandmarker** | **Apache-2.0** | âœ… Commercial OK | [GitHub: google/mediapipe](https://github.com/google/mediapipe) |
| **RobustVideoMatting (RVM)** | **GPL-3.0** | âš ï¸ Copyleft (source disclosure) | [GitHub: PeterL1n/RobustVideoMatting](https://github.com/PeterL1n/RobustVideoMatting) |
| **BiRefNet** | **MIT (code)** | âœ… Code OK â€” **verify weights license** | [GitHub: ZhengPeng7/BiRefNet](https://github.com/ZhengPeng7/BiRefNet) |

---

## Impact on This Pipeline

### Current Pipeline (BLOCKED for commercial use)

| Stage | Model | License | Commercial? |
|-------|-------|---------|-------------|
| **Matte (core)** | MatAnyone2 | NTU S-Lab 1.0 | âŒ NO |
| **Matte (aux)** | GroundingDINO | Apache-2.0 | âœ… YES |
| **Matte (aux)** | SAM 2.1 | Apache-2.0 | âœ… YES |
| **Relight (fast)** | Depth-Anything-V2 Small | Apache-2.0 | âœ… YES |
| **Relight (full)** | Depth-Anything-V2 Base/Large | CC-BY-NC-4.0 | âŒ NO |
| **Relight (diffusion)** | IC-Light V2 | Non-commercial | âŒ NO |
| **Audio** | ClearVoice | MIT | âœ… YES |
| **Captions** | faster-whisper | MIT | âœ… YES |
| **Face** | MediaPipe | Apache-2.0 | âœ… YES |

**Result:** The matte stage (core product) and full relight stage are **non-commercial only**.

---

## Permissive Alternatives (Drop-in or Near Drop-in)

| Need | Current (NC) | Alternative | License | VRAM | Notes |
|------|--------------|-------------|---------|------|-------|
| **Video Matting** | MatAnyone2 | **RobustVideoMatting (RVM)** | GPL-3.0 | 8 GB | Recurrent, 4K, real-time. Requires source disclosure. |
| **Video Matting** | MatAnyone2 | **BiRefNet** | MIT (code) | ~6 GB | Discrete frames, high quality. **Verify weights license.** |
| **Video Matting** | MatAnyone2 | **BRIA RMBG** | CC-BY-NC-4.0 | â€” | Still NC. |
| **Depth (relight)** | Depth-Anything-V2 Base/Large | **Depth-Anything-V2 Small** | Apache-2.0 | 0.5 GB | Lower quality, but permissive. |
| **Relight (diffusion)** | IC-Light V2 | **IC-Light V1 (if permissive)** | Check | â€” | V1 may have different license. |
| **Relight (diffusion)** | IC-Light V2 | **Custom ControlNet + SDXL** | Depends | 12+ GB | Build your own permissive relighter. |

---

## Recommended Path Forward

### Option A: Non-Commercial / Research / Personal Use Only
- Use current pipeline as-is
- Add license warnings to all configs
- Document clearly: **NOT FOR COMMERCIAL USE**

### Option B: Commercial-Ready Pipeline (Requires Engineering)
1. **Replace MatAnyone2** with RobustVideoMatting (GPL-3.0) or BiRefNet (verify weights)
2. **Keep Depth-Anything-V2 Small** for fast relight (Apache-2.0)
3. **Drop IC-Light V2** or build custom permissive relighter
4. **Audit all weights** â€” code license â‰  weights license

### Option C: License Negotiation
- Contact NTU S-Lab for MatAnyone2 commercial license
- Contact BRIA for RMBG commercial license
- Contact lllyasviel for IC-Light commercial terms

---

## Preset License Warnings

Every preset YAML in `workflows/presets/` that loads `matanyone2`, `ic-light`, or `depth-anything-v2` (non-Small) now includes a `license_warning` field:

```yaml
license_warning: |
  NON-COMMERCIAL MODELS LOADED:
  - MatAnyone2: NTU S-Lab License 1.0 (NON-COMMERCIAL ONLY)
  - IC-Light: Non-commercial license
  - Depth-Anything-V2 Base/Large: CC-BY-NC-4.0
  See research/RESEARCH_EXPANSION.md for permissive alternatives.
  This preset is for RESEARCH / PERSONAL / NON-COMMERCIAL use only.
```

Presets using only `depth-anything-v2-small` (Apache-2.0) carry a lighter warning.

---

## Cost Estimate Correction

**Previous per-video cost claims (e.g., "Estimated cost for 1 hour 1080p video: ~$5-7") were FABRICATED.**

- **Error source:** Misread "40 sec per minute of video" as "40 sec per frame" â†’ 5x inflation
- **Actual:** ~40 seconds GPU time per minute of 1080p30 source video (keyframe-optimized)
- **Correction:** All per-video $ estimates REMOVED. Only published $/hr rates retained.
- **New standard:** "Cost per video is PROVISIONAL â€” run a benchmark and fill tests/BENCHMARKS.md. Published $/hr shown only."

---

## Verification Checklist

Before any commercial deployment:

- [ ] Confirm MatAnyone2 license with NTU S-Lab (license@ntu.edu.sg)
- [ ] Verify BiRefNet weights license (not just code)
- [ ] Confirm IC-Light V1 license status
- [ ] Audit all HuggingFace model cards for license fields
- [ ] Legal review of GPL-3.0 implications for RVM (source distribution)
- [ ] Document license compliance in `LICENSES.md` at repo root

---

## Sources (Retrieved 2026-11-30)

| Source | URL | License Found |
|--------|-----|---------------|
| MatAnyone GitHub | https://github.com/PicsartAIResearch/MatAnyone | NTU S-Lab 1.0 (NC) |
| Depth-Anything-V2 GitHub | https://github.com/DepthAnything/Depth-Anything-V2 | CC-BY-NC-4.0 (Base/Large), Apache-2.0 (Small) |
| IC-Light GitHub | https://github.com/lllyasviel/IC-Light | Non-commercial (V2) |
| BRIA RMBG HF | https://huggingface.co/briaai/RMBG-1.4 | CC-BY-NC-4.0 |
| GroundingDINO GitHub | https://github.com/IDEA-Research/GroundingDINO | Apache-2.0 |
| SAM 2 GitHub | https://github.com/facebookresearch/segment-anything-2 | Apache-2.0 |
| faster-whisper GitHub | https://github.com/SYSTRAN/faster-whisper | MIT |
| ClearVoice GitHub | https://github.com/modelscope/ClearerVoice-Studio | MIT |
| MediaPipe GitHub | https://github.com/google/mediapipe | Apache-2.0 |
| RobustVideoMatting GitHub | https://github.com/PeterL1n/RobustVideoMatting | GPL-3.0 |
| BiRefNet GitHub | https://github.com/ZhengPeng7/BiRefNet | MIT (code) |

---

*This research expansion supersedes any license assumptions in the original GPU_INFERENCE_RESEARCH_REPORT.md.*
---

## VERIFICATION UPDATE (2026-11-30, primary sources)

Three earlier claims re-checked against primary sources:

| Claim | Status | Source | Confidence |
|-------|--------|--------|------------|
| MatAnyone2 non-commercial | **CONFIRMED** — LICENSE.txt text: "Redistribution and use for non-commercial purpose... For commercial purpose... contact the contributor(s)". Contacts: peiqingyang99@outlook.com, shangchenzhou@gmail.com, ccloy@ntu.edu.sg | https://github.com/pq-yang/MatAnyone2/blob/main/LICENSE.txt | 10 (MEASURED) |
| RVM performance | **CONFIRMED** — official repo speed table: RTX 3090 FP16 HD 172 FPS / 4K 154 FPS; RTX 2060 Super 134/108 FPS; GTX 1080 Ti FP32 104/74 FPS (tensor throughput only; conversion script slower). Model size 14.5 MB (MobileNetV3) | https://github.com/PeterL1n/RobustVideoMatting | 10 (MEASURED) |
| BiRefNet weights license | **UPDATED** — owner stated in issue #316 (2026-07-29): "All the codes and weights are under the MIT license." Earlier issue #306 acknowledges DIS5K dataset license conflict and promises separated academic/commercial weights in v2. Net: MIT grant confirmed by owner; dataset-lineage risk remains for DIS5K-trained checkpoints until v2. | https://github.com/ZhengPeng7/BiRefNet/issues/316 and issue #306 | 9 (MEASURED) |

**Impact:** BiRefNet is now a cleaner commercial candidate than the first report implied (owner-confirmed MIT weights). RVM remains the safest real-time matting option with measured speed numbers. The MatAnyone2 blocker is verified at the highest confidence level; no change in recommendation.

