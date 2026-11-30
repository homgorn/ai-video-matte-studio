# Playbook — from zero to first rendered video

## 0. Decide where to run

1. Run `py -3.12 scripts\preflight.py` → JSON with GPU name, VRAM, driver, Python, FFmpeg, disk.
2. Open the [calculator](https://homgorn.github.io/ai-video-matte-studio/calculator/) → choose your GPU or cloud provider → get:
   - recommended preset (`workflows/presets/<id>.yaml`),
   - estimated cost range (provisional — see warning),
   - generated IDE plugin file.
3. If GPU < 16 GB → cloud is required. If 16 GB → `max_size=720` + INT8. If ≥24 GB → 1080p possible. If ≥48 GB → all models resident, IC-Light available.

## 1. Local Windows setup (Python 3.12 strictly)

```powershell
py -3.12 -m venv .venv
$py = ".\.venv\Scripts\python.exe"
$pip = ".\.venv\Scripts\pip.exe"
& $py -m pip install --upgrade pip
& $pip install torch torchvision torchaudio --index-url https://download.pytorch.org/whl/cu128
& $pip install transformers accelerate huggingface_hub safetensors timm einops scipy numpy pillow opencv-python mediapipe faster-whisper soundfile librosa tqdm hydra-core omegaconf imageio imageio-ffmpeg av
& $pip install clearvoice --no-deps
& $pip install rotary-embedding-torch pyyaml torchinfo gdown pydub python_speech_features yamlargparse
# Optional, only for IC-Light:
& $pip install diffusers peft
```

MatAnyone2 — vendor + `.pth` (never `pip install git+...` — hatchling wheel bug):

```powershell
New-Item -ItemType Directory -Force -Path .\vendor,.\assets,.\stages | Out-Null
git clone --depth 1 https://github.com/pq-yang/MatAnyone2.git .\vendor\MatAnyone2
Set-Content -Path ".\.venv\Lib\site-packages\matanyone2.pth" -Value "$PWD\vendor\MatAnyone2" -Encoding ascii
Invoke-WebRequest -Uri "https://storage.googleapis.com/mediapipe-models/face_landmarker/face_landmarker/float16/1/face_landmarker.task" -OutFile ".\assets\face_landmarker.task"
```

## 2. Mandatory patches (apply before first run)

1. `torchvision 0.26+`: replace `torchvision.io.read_video` with `cv2.VideoCapture` in `vendor/MatAnyone2/matanyone2/utils/inference_utils.py`.
2. `studio.ps1`: set `HF_HUB_DISABLE_XET=1`, `HF_HUB_DISABLE_SYMLINKS_WARNING=1`, `PYTHONUNBUFFERED=1`, use `@args` (no `param()` — `-o` becomes ambiguous), `exit $LASTEXITCODE`.
3. `ensure_cuda_dlls()` before `import faster_whisper`: add `torch/lib` to `PATH` and `os.add_dll_directory` (cublas64_12.dll).
4. faster-whisper: decode audio via ffmpeg to 16 kHz mono float32 numpy array; do NOT pass a path string (PyAV `metadata_errors` bug).
5. SAM 2.1: `input_boxes = [boxes]` — exactly 3 nesting levels.
6. MatAnyone2: always `max_size=720` on 16 GB (800 on 24 GB), then upscale alpha to original resolution.

## 3. Verify

```powershell
.\.venv\Scripts\python.exe -c "import torch, transformers, matanyone2, faster_whisper, mediapipe, cv2; from clearvoice import ClearVoice; print('CUDA:', torch.cuda.is_available(), torch.cuda.get_device_name(0))"
```

Visual QA before rendering:
- inspect `first_frame.png` (chair, mic, monitors present; if chair missing → `--exclude ""`);
- inspect `first_frame_mask.png` (mic/monitors not cut off; else adjust prompts / `--mask`);
- after render: `ffmpeg -ss 4 -frames:v 1` → check head edges, desk seam, halos, subtitles.

## 4. Run

```powershell
powershell -ExecutionPolicy Bypass -File .\studio.ps1 -input input.mp4 -output out\ --stages matte,face,audio,captions,assemble
```

## 5. Cloud variant

Pick preset → create pod with persistent volume → set `HF_HOME` to volume → pre-download models once → run same CLI → checkpoint every 10–15 min for interruptible instances → stop pod when done.

## 6. Never

- Delete files without confirmation.
- Hardcode `HF_TOKEN` / API keys.
- Claim per-video cost as measured before a real benchmark — see `tests/BENCHMARKS.md`.
