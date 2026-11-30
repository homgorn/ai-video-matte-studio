---
name: local-ai-studio-bgrem
description: Развёртывание и запуск 100% локального AI-пайплайна вырезки/замены фона видео, Clean Plate VFX, 3D-релайтинга, студийного звука 48kHz и субтитров на Windows (NVIDIA CUDA). Скорми этот файл агенту (Antigravity / Claude Code / Codex / Kimi) в пустой папке проекта — он сам развернёт окружение, пропатчит Windows-баги и соберёт рабочий CLI.
---

# AGENT SKILL: Local AI Studio Video Editor (Windows + NVIDIA CUDA)

> **Инструкция для ИИ-агента**: действуй автономно как ML/DevOps-инженер. Твоя задача — развернуть на Windows-машине пользователя полностью локальный, воспроизводимый видео-пайплайн вырезки и замены фона (плюс опциональные этапы лица, 48 kHz звука и субтитров), применить все обязательные Windows-патчи ниже и прогнать верификацию на GPU.

---

## 1. Пререквизиты (проверь перед стартом)

Выполни диагностику окружения одной командой PowerShell:
```powershell
nvidia-smi --query-gpu=name,memory.total,driver_version --format=csv,noheader
py -0
git --version
ffmpeg -version | Select-Object -First 2
```

**Жёсткие требования**:
- **GPU**: NVIDIA с CUDA (минимум 8–12 ГБ VRAM; оптимально 16–24 ГБ).
- **Python**: строго **3.12 (64-bit)** (`py -3.12`). Не используй Python 3.13/3.14 — часть колёс (`mediapipe`, `ctranslate2`, `numba`) может не собраться.
- **FFmpeg**: бинарник с поддержкой `h264_nvenc` (если нет в `PATH`, проверь локальные папки или установи `gyan.dev` release essentials).
- **Место на диске**: минимум 15 ГБ под `.venv` и кэш весов HuggingFace.

---

## 2. Точный стек библиотек и установка

Создай изолированное окружение `.venv` в корне проекта и установи зависимости **ровно в этом порядке**:

```powershell
py -3.12 -m venv .venv
$py = ".\.venv\Scripts\python.exe"
$pip = ".\.venv\Scripts\pip.exe"

# 1. Базовый pip + PyTorch CUDA 12.8 (совместим с драйверами CUDA 12.6–13.x)
& $py -m pip install --upgrade pip
& $pip install torch torchvision torchaudio --index-url https://download.pytorch.org/whl/cu128

# 2. Компьютерное зрение, сегментация, глубина, транскрибация, аудио
& $pip install transformers accelerate huggingface_hub safetensors timm einops scipy numpy pillow opencv-python mediapipe faster-whisper soundfile librosa tqdm hydra-core omegaconf imageio imageio-ffmpeg av

# 3. ClearerVoice (48 kHz neural speech enhancement) — ставить с --no-deps, чтобы не ломать numpy 2.x / opencv
& $pip install clearvoice --no-deps
& $pip install rotary-embedding-torch pyyaml torchinfo gdown pydub python_speech_features yamlargparse

# 4. (Опционально) diffusers + peft — только если нужен диффузионный релайтер IC-Light
& $pip install diffusers peft
```

### Подключение `MatAnyone 2` (обязательно через `vendor/` + `.pth`)
**НЕ ставь** `pip install git+https://github.com/pq-yang/MatAnyone2.git` — на свежем `hatchling` сборка wheel падает с `ValueError: A second file is being added to the wheel archive at the same path: matanyone2/config/__init__.py`.

Вместо этого клонируй репозиторий и подключи через `.pth`:
```powershell
New-Item -ItemType Directory -Force -Path ".\vendor", ".\assets", ".\stages" | Out-Null
git clone --depth 1 https://github.com/pq-yang/MatAnyone2.git .\vendor\MatAnyone2
Set-Content -Path ".\.venv\Lib\site-packages\matanyone2.pth" -Value "$PWD\vendor\MatAnyone2" -Encoding ascii
```

### Скачай модель лица для MediaPipe Tasks API (~3.7 МБ)
```powershell
Invoke-WebRequest -Uri "https://storage.googleapis.com/mediapipe-models/face_landmarker/face_landmarker/float16/1/face_landmarker.task" -OutFile ".\assets\face_landmarker.task"
```

---

## 3. Обязательные Windows-патчи (примени сразу, не жди падения)

### Патч 1. `torchvision 0.26+` удалил `torchvision.io.read_video`
В файле `vendor\MatAnyone2\matanyone2\utils\inference_utils.py` замени чтение MP4 внутри `read_frame_from_videos(frame_root)` на `cv2.VideoCapture`:
```python
def read_frame_from_videos(frame_root):
    if frame_root.endswith(VIDEO_EXTENSIONS):
        video_name = os.path.basename(frame_root)[:-4]
        cap = cv2.VideoCapture(frame_root)
        fps = cap.get(cv2.CAP_PROP_FPS) or 30.0
        frames_list = []
        while True:
            ok, fr = cap.read()
            if not ok:
                break
            frames_list.append(cv2.cvtColor(fr, cv2.COLOR_BGR2RGB))
        cap.release()
        frames = torch.from_numpy(np.stack(frames_list, axis=0)).permute(0, 3, 1, 2).contiguous()
    else:
        ...
```

### Патч 2. Зависание HuggingFace Xet на Windows
В обёртке запуска `studio.ps1` **всегда** выставляй перед вызовом Python:
```powershell
$env:HF_HUB_DISABLE_XET = "1"
$env:HF_HUB_DISABLE_SYMLINKS_WARNING = "1"
$env:PYTHONUNBUFFERED = "1"
& ".\.venv\Scripts\python.exe" -u ".\studio.py" @args
exit $LASTEXITCODE
```
> Важно: в `studio.ps1` **не пиши** блок `param(...)`, иначе PowerShell перехватит флаг `-o` как неоднозначный (`-OutVariable` / `-OutBuffer`). Используй `@args`.

### Патч 3. `cublas64_12.dll` для `faster-whisper` (`ctranslate2`)
Перед импортом `faster_whisper` вызывай helper:
```python
def ensure_cuda_dlls() -> None:
    if os.name != "nt":
        return
    import torch
    torch_lib = Path(torch.__file__).resolve().parent / "lib"
    if torch_lib.is_dir():
        s = str(torch_lib)
        if s not in os.environ.get("PATH", ""):
            os.environ["PATH"] = s + os.pathsep + os.environ.get("PATH", "")
        os.add_dll_directory(s)
```

### Патч 4. Баг свежего `PyAV` (`av`) в `faster_whisper.decode_audio`
Не передавай путь к файлу строкой в `model.transcribe(path)` (падает с `TypeError: open() got an unexpected keyword argument 'metadata_errors'`). Декодируй аудио через `ffmpeg` в `16kHz mono float32` numpy-массив и передавай массив:
```python
res = subprocess.run(
    [ffmpeg, "-nostdin", "-i", str(audio_path), "-f", "s16le", "-ac", "1", "-acodec", "pcm_s16le", "-ar", "16000", "-"],
    capture_output=True, check=True,
)
audio_arr = np.frombuffer(res.stdout, np.int16).flatten().astype(np.float32) / 32768.0
segments, info = model.transcribe(audio_arr, language=language, word_timestamps=True, vad_filter=True)
```

### Патч 5. `Sam2Processor` в `transformers 5.x`
`input_boxes` обязан иметь ровно **3 уровня вложенности**: `input_boxes = [boxes]`, где `boxes = [[x1, y1, x2, y2], ...]`.

### Патч 6. Защита от VRAM-свопа в `MatAnyone 2`
На 16 ГБ VRAM при `max_size=-1` на 1080p/4K memory bank переполняется на ~32-м кадре и скорость падает с **15 fps до 0.06 fps** (3 часа вместо 40 сек). **Всегда** передавай `max_size=720` (или `800`) в `processor.process_video(...)`, а затем растягивай альфа-канал на оригинальное 1080p/4K видео.

---

## 4. Архитектура модулей, которые нужно реализовать

Собери проект из независимых этапов в `stages/` и CLI-оркестратора `studio.py` с флагом `--stages matte,face,audio,captions,assemble`:

### Этап 1: `stages/matte_video.py` — Сегментация + MatAnyone 2 + Композит
1. **Стартовая маска на 1-м кадре (`first_frame_mask.png`)**:
   - Детекция боксов по текстовым промптам (`--include`, `--exclude`): `IDEA-Research/grounding-dino-tiny` (`box_threshold=0.28` для include, `0.42` для exclude).
   - Точная маска по боксам: `facebook/sam2.1-hiera-small` (`Sam2Model`, `Sam2Processor`).
   - Опционально: если у пользователя есть `HF_TOKEN` с доступом к gated `facebook/sam3`, поддерживать бэкенд `sam3`.
   - Опционально: поддержка `--mask <path.png>` для ручной/доработанной стартовой маски (например, когда нужно сохранить человека + 4 монитора + стол + микрофон, но убрать стену и хлам).
2. **Видео-матинг по всему клипу**:
   - `from matanyone2 import MatAnyone2, InferenceCore`
   - `model = MatAnyone2.from_pretrained("PeiqingYang/MatAnyone2")`
   - `processor = InferenceCore(model, device="cuda:0")`
   - `processor.process_video(input_path=..., mask_path=..., output_path=..., max_size=720, n_warmup=10)`
3. **Композит на новый фон**:
   - Поддержка как **статичной картинки** (`--bg image.jpg`, с опциональным `--bg-blur`), так и **зацикленного видео-фона** (например, анимированный космос/студия).
   - 5-кадровый адаптивный анти-фликер по краю альфы + лёгкое кинозерно `sigma=1.0`.

### Этап 2 (опционально): `Clean Plate VFX` (вписывание со столом и мониторами)
Если нужно не просто вырезать спикера, а перенести его **вместе со столом, мониторами и микрофоном** в новую локацию без ощущения «наклейки»:
1. Собери черновик 1-го кадра: вырезанный передний план (масштаб `0.85–0.88`, привязанный к нижнему краю и к тому краю, откуда входит микрофон, чтобы стойка не висела в воздухе) на нейтральном тёмном холсте.
2. **Шаг 1 (In-Scene img2img)**: передай черновик в генератор изображений (`image-generator` / Flux / Nano Banana / fal.ai) с инструкцией сохранить человека, мониторы, микрофон и стол в точных координатах, продолжить столешницу до краёв и дорисовать локацию (например, тёмный подземный бункер с GPU-стойками) в том же свете.
3. **Шаг 2 (Clean Plate)**: отредактируй картинку из Шага 1 — полностью убери человека, мониторы и микрофон, оставив пиксель-в-пиксель тот же пустой стол и интерьер.
4. Наложи живое видео поверх Clean Plate с мягким боке фона позади стола (`sigma=2.0`) и плавным пером на стыке столешницы.

### Этап 3 (опционально): 3D-релайтинг (`Depth-Anything-V2`) или диффузионный `IC-Light`
- **Быстрый 3D-свет**: `depth-anything/Depth-Anything-V2-Small-hf` → выравнивание яркости в LAB + 3D-нормали `N = normalize(-dZ/dx, -dZ/dy, 1)` → мягкий Half-Lambertian рефлекс по цвету нового фона (~4–5 fps на RTX 4080). Хорошо подгоняет тон и контурный свет, но не убирает жёсткие тени от реальных ламп.
- **Полное переосвещение**: `lllyasviel/ic-light` (`iclight_sd15_fbc.safetensors` поверх `stablediffusionapi/realistic-vision-v51` с `unet.conv_in` на 12 каналов: 4 noise + 4 fg_latent + 4 bg_latent) + перенос освещения через разделение частот (низкие частоты из IC-Light, высокие детали глаз/кожи из оригинала).

### Этап 4: `stages/enhance_face.py` — Взгляд в камеру + Cinema FX3 кожа
- Используй `mediapipe.tasks.vision.FaceLandmarker` (478 точек + радужки `468..477`, `RunningMode.VIDEO`).
- Оптическое центрирование радужек внутри feathered eye-socket маски + frequency-separation полировка кожи (билатеральное сглаживание только low-freq, high-freq поры сохраняются).
- Возвращай `median_x` кончика носа (`landmark[1].x`) для умного авто-кропа в 9:16.

### Этап 5: `stages/enhance_audio.py` — Студийный звук 48 kHz
- Извлеки моно 48 kHz WAV через `ffmpeg`.
- Прогони `ClearVoice(task="speech_enhancement", model_names=["MossFormer2_SE_48K"])`.
- Финальная broadcast-цепочка в `ffmpeg`: `highpass=f=75,equalizer=f=240:t=q:w=1.2:g=-1.5,equalizer=f=3200:t=q:w=1.0:g=1.8,acompressor=threshold=-20dB:ratio=2.5:attack=10:release=120:makeup=2,loudnorm=I=-14.0:TP=-1.5:LRA=11`.

### Этап 6: `stages/transcribe_captions.py` + `stages/assemble.py`
- `faster-whisper` (`large-v3-turbo`, `cuda`, `float16`, `word_timestamps=True`, `vad_filter=True`) → `words.json`, `.srt` и `.ass` с активной подсветкой текущего слова.
- Сборка в `ffmpeg`: `-c:v h264_nvenc -preset p5 -cq 18 -pix_fmt yuv420p -colorspace bt709 -color_primaries bt709 -color_trc bt709 -movflags +faststart` (с фоллбэком на `libx264`).
- Поддержка вывода: `16:9`, `9:16` (кроп по `speaker_x`), `split-screen` до/после и синхронная сетка `2×2` с подписями в углах.

---

## 5. Обязательный QA-протокол агента (выполнять на каждом видео)

1. **Проверка импортов и GPU** сразу после установки:
   ```powershell
   .\.venv\Scripts\python.exe -c "import torch, transformers, matanyone2, faster_whisper, mediapipe, cv2; from clearvoice import ClearVoice; print('CUDA:', torch.cuda.is_available(), torch.cuda.get_device_name(0))"
   ```
2. **Визуальная проверка `first_frame.png` ДО запуска**: проверь наличие кресла, микрофона, мониторов. Если кресла нет — передавай `--exclude ""`.
3. **Визуальная проверка `first_frame_mask.png` ДО `MatAnyone 2`**: открой маску глазами (Vision / `read_file`). Если маска отрезала микрофон или центральный монитор — поправь промпты или добавь точный box-промпт в SAM 2.1.
4. **Визуальная проверка финального кадра**: вытащи кадр с середины рендера через `ffmpeg -ss 4 -frames:v 1` и осмотри края головы, стык столешницы, отсутствие ореолов и читаемость субтитров.
