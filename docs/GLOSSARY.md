# Glossary

| Term | Definition |
|------|-----------|
| **Matte / Alpha matte** | Per-pixel transparency mask separating foreground (speaker) from background |
| **Clean Plate** | Generated empty version of the new location (same desk/lighting, no person), used to avoid a "pasted on" look |
| **VRAM** | GPU video memory; the binding constraint for loading multiple AI models |
| **sm_50 / sm_70 / sm_80** | CUDA compute capability ("streaming multiprocessor version"); modern PyTorch needs sm_70+ |
| **max_size** | MatAnyone2 internal processing resolution; 720 on 16 GB avoids memory-bank swap (skill patch 6) |
| **INT8 / FP16** | Model precision; INT8 halves VRAM, FP16 is default on modern GPUs |
| **Spot / Preemptible / Interruptible** | Cloud GPU that can be reclaimed with short notice; 50–90% cheaper |
| **Per-second billing** | Charging only for actual compute seconds (RunPod, Modal, Lambda, Beam) |
| **Network volume** | Persistent disk that survives pod termination (RunPod, Vast.ai) |
| **HF_TOKEN** | Hugging Face access token for gated models (e.g. SAM 3) |
| **GEO** | Generative Engine Optimization — making content citable by AI search engines |
| **Answer-First** | Putting the direct factual answer in the first 150–300 characters under a heading |
| **Triplet** | Knowledge-graph edge: subject → predicate → object |
| **Preset** | YAML file describing hardware + precision + stages + provider for one environment |
| **Adapter / Plugin** | IDE-specific instruction file that teaches an agent how to run this studio correctly |
