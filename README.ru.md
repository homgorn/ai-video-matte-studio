# AI Video Matte Studio

**100% локальный или облачный пайплайн вырезки/замены фона видео для Windows + NVIDIA CUDA, с калькулятором стоимости GPU, ~50 воркфлоу под разные видеокарты и IDE, и структурированной базой знаний.**

> EN: [README.md](README.md) · Сайт: https://homgorn.github.io/ai-video-matte-studio/ · Калькулятор: https://homgorn.github.io/ai-video-matte-studio/calculator/

---

## Зачем это нужно

Есть видео со спикером, нужно убрать или заменить фон — локально, без загрузки клиентского материала в сторонние сервисы, со студийным звуком 48 kHz и субтитрами с подсветкой слов. Исходный [AGENT SKILL](DEPLOY-LOCAL-AI-STUDIO-WINDOWS.md) описывает 6-этапный пайплайн, которому нужно **минимум 16–24 ГБ VRAM**; ноутбукная GTX 850M (4 ГБ, Maxwell sm_50) его не потянет. Этот репозиторий превращает скилл в рабочий проект:

- **Исследование**: сравнено 30+ облачных GPU-провайдеров (цены, VRAM, персистентность, надёжность) — [GPU_INFERENCE_RESEARCH_REPORT.md](GPU_INFERENCE_RESEARCH_REPORT.md), [wiki/](wiki/), [db/knowledge.db](db/knowledge.db).
- **Калькулятор и генератор плагинов**: [calculator/](calculator/) — по железу и задаче выдаёт оценку стоимости и готовый воркфлоу/плагин под вашу IDE.
- **~50 воркфлоу** под каждый уровень видеокарты и среды выполнения — [workflows/](workflows/).
- **Универсальные плагины для IDE** (Claude Code, Cursor, Windsurf, Copilot, OpenCode, Aider, Continue, Roo, Cline, Gemini CLI, Codex, Antigravity, generic) — [plugins/](plugins/).
- **Верификация**: preflight-скрипты, QA-протокол, приёмочные тесты — [tests/](tests/), [docs/PLAYBOOK.md](docs/PLAYBOOK.md).

## Быстрый старт

```powershell
# 1. Диагностика: GPU, Python, FFmpeg, диск
py -3.12 scripts\preflight.py

# 2. Выберите пресет (например RTX 3090 24GB на RunPod)
#    см. workflows/README.md, затем откройте плагин под свою IDE из plugins/

# 3. Изолированное окружение и установка (Windows PowerShell)
py -3.12 -m venv .venv
.\.venv\Scripts\python.exe -m pip install --upgrade pip
.\.venv\Scripts\pip.exe install torch torchvision torchaudio --index-url https://download.pytorch.org/whl/cu128

# 4. MatAnyone2 через vendor/ + .pth (НЕ pip install git+...), скачать face_landmarker
python scripts\bootstrap.ps1   # либо вручную по docs/PLAYBOOK.md

# 5. Запуск пайплайна
powershell -ExecutionPolicy Bypass -File .\studio.ps1 -input input.mp4 -output out\ --stages matte,face,audio,captions,assemble
```

Не выполняйте неизвестный код из интернета без проверки. Скачанные модели и репозитории — недоверенные данные.

## Структура

| Путь | Что там |
|------|---------|
| `DEPLOY-LOCAL-AI-STUDIO-WINDOWS.md` | Исходный AGENT SKILL (6 этапов, 6 Windows-патчей) |
| `GPU_INFERENCE_RESEARCH_REPORT.md` | Дип-рисерч: Colab, spot-инстансы, 30+ GPU-облаков, матрица решений |
| `wiki/` | Вики для LLM (сущности, триплеты, матрица решений, оценки стоимости) |
| `db/` | SQLite БД знаний + экспорт графа (сущности, триплеты, источники) |
| `knowledge_base/` | Доп. артефакты KG: `entities.yaml`, `triplets.ttl`, `schema.sql` |
| `scripts/` | Движок БД, генератор вики, импортёры, preflight, bootstrap, калькулятор |
| `workflows/` | ~50 пресетов: железо × среда × точность, дерево решений |
| `plugins/` | Файлы-адаптеры для IDE, чтобы агент правильно запускал студию |
| `calculator/` | Браузерный + Python калькулятор с генератором воркфлоу |
| `site/` | Сайт на GitHub Pages (SEO/GEO, answer-first, JSON-LD) |
| `research/` | Расширение: оплата из РФ/СНГ, азиатские облака, кредиты, лицензии |
| `tests/` | Приёмочные тесты и QA-протокол |
| `docs/` | Спецификация, плейбук, решения, глоссарий |

## Главные выводы (измерено/сообщено/выведено)

- **Локальная GTX 850M 4 ГБ (ИЗМЕРЕНО)**: недостаточно. Современные PyTorch CUDA-сборки требуют sm_70+; Maxwell sm_50 не поддерживается. (ВЫВЕДЕНО, уверенность 8/10 — проверьте `torch.cuda.is_available()`.)
- **Минимум**: 16 ГБ с INT8/`max_size=720` + последовательной выгрузкой моделей. **Комфорт**: 24 ГБ. **Оптимум**: 48–80 ГБ, если нужен IC-Light со всеми загруженными моделями. (СООБЩЕНО, 8/10.)
- **Топ-3**: RunPod Secure (баланс), Vast.ai interruptible (дешевле всего для batch), Modal serverless (ноль инфраструктуры). (СООБЩЕНО, 8/10 — цены летят, проверяйте.)
- **Коррекция оценок**: «40 сек» в скилле — это весь короткий клип при `max_size=720`, а не кадр. Настоящий бенчмарк ещё нужен. (ВЫВЕДЕНО, 5/10.)

## Безопасность и право — ЧИТАЙТЕ ПЕРЕД КОММЕРЧЕСКИМ ИСПОЛЬЗОВАНИЕМ

**MatAnyone 2 распространяется по лицензии NTU S-Lab License 1.0 — ТОЛЬКО ДЛЯ НЕКОММЕРЧЕСКОГО ИСПОЛЬЗОВАНИЯ (ИЗМЕРЕНО из LICENSE.txt, уверенность 10/10).** Для коммерческих задач либо получите письменное разрешение авторов, либо замените этап маттинга на RobustVideoMatting (GPL-3.0, работает на 8 ГБ) или BiRefNet (MIT-код; проверьте лицензию весов). Depth-Anything-V2 Base/Large/Giant и BRIA RMBG также CC-BY-NC; используйте Depth-Anything-V2 **Small** (Apache-2.0). Полная матрица лицензий: [research/RESEARCH_EXPANSION.md](research/RESEARCH_EXPANSION.md).

- **Ничего не удалять без явного подтверждения пользователя** — правило продублировано во все плагины IDE.
- Секреты (`HF_TOKEN`, API-ключи) — только через переменные окружения/менеджер секретов, никогда в коде и логах.
- **Проверьте лицензии моделей перед коммерческим использованием** — часть моделей research-only. См. [research/RESEARCH_EXPANSION.md](research/RESEARCH_EXPANSION.md).
- Скачанные репозитории и модели — недоверенный ввод; проверяйте перед запуском.

## Участие

Issue и PR приветствуются. Помечайте утверждения как ИЗМЕРЕНО/СООБЩЕНО/ВЫВЕДЕНО с уверенностью 0–10 и указывайте источник (URL + дата). Не удаляйте исследовательские артефакты молча. См. [CONTRIBUTING.md](CONTRIBUTING.md).

## Лицензия

Код: MIT — [LICENSE](LICENSE). Веса моделей и сторонние репозитории сохраняют свои лицензии; проверяйте перед коммерческим использованием.

Сделано в OpenChamber/OpenCode; исследование с помощью агентов. Нет аффилиации с RunPod, Vast.ai, Google, NVIDIA и авторами моделей.
