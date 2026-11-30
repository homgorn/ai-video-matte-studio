#!/usr/bin/env python3
"""studio.py — orchestration entry point (scaffold).

STATUS: SCAFFOLD. Stage implementations live in stages/ and are not yet
implemented. This file provides the CLI contract, preflight checks and clear
errors so the documented commands are real and fail loudly rather than
silently doing nothing. See docs/CRITIQUE.md and docs/PLAYBOOK.md.
"""

from __future__ import annotations

import argparse
import json
import os
import shutil
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent
VALID_STAGES = ["matte", "face", "audio", "captions", "assemble", "relight"]
DEFAULT_STAGES = ["matte", "face", "audio", "captions", "assemble"]


def ensure_cuda_dlls() -> None:
    """Windows: make torch's CUDA DLLs discoverable for ctranslate2/faster-whisper."""
    if os.name != "nt":
        return
    try:
        import torch
    except ImportError:
        return
    torch_lib = Path(torch.__file__).resolve().parent / "lib"
    if torch_lib.is_dir():
        s = str(torch_lib)
        if s not in os.environ.get("PATH", ""):
            os.environ["PATH"] = s + os.pathsep + os.environ.get("PATH", "")
        if hasattr(os, "add_dll_directory"):
            os.add_dll_directory(s)


def preflight() -> dict:
    report = {"python": sys.version.split()[0], "ffmpeg": shutil.which("ffmpeg"), "stages_available": []}
    try:
        import torch
        report["torch"] = torch.__version__
        report["cuda_available"] = torch.cuda.is_available()
        report["gpu"] = torch.cuda.get_device_name(0) if report["cuda_available"] else None
    except ImportError:
        report["torch"] = None
        report["cuda_available"] = False
        report["gpu"] = None
    for stage in VALID_STAGES:
        p = ROOT / "stages" / f"{stage}.py"
        if p.exists():
            report["stages_available"].append(stage)
    return report


def run_stage(stage: str, args: argparse.Namespace) -> None:
    module = ROOT / "stages" / f"{stage}.py"
    if not module.exists():
        raise NotImplementedError(
            f"Stage '{stage}' is not implemented yet. Expected file: stages/{stage}.py. "
            "This repository currently ships research, presets and adapters — not the runnable pipeline. "
            "See docs/CRITIQUE.md."
        )
    # Real implementation will import and call the stage's main(args) here.
    raise NotImplementedError(f"Stage '{stage}' exists but dynamic dispatch is not wired yet.")


def main(argv=None) -> int:
    p = argparse.ArgumentParser(description="AI Video Matte Studio orchestrator (scaffold)")
    p.add_argument("--stages", default=",".join(DEFAULT_STAGES), help="comma-separated stage list")
    p.add_argument("--input", "-i", help="input video path")
    p.add_argument("--output", "-o", help="output directory")
    p.add_argument("--preset", help="preset id from workflows/presets/<id>.yaml")
    p.add_argument("--preflight", action="store_true", help="print environment report and exit")
    args = p.parse_args(argv)

    if args.preflight:
        print(json.dumps(preflight(), indent=2, ensure_ascii=False))
        return 0

    stages = [s.strip() for s in args.stages.split(",") if s.strip()]
    bad = [s for s in stages if s not in VALID_STAGES]
    if bad:
        p.error(f"unknown stages: {bad}; valid: {VALID_STAGES}")
    if not args.input or not args.output:
        p.error("--input and --output are required unless --preflight is used")

    # Windows CUDA DLL patch — apply before any faster-whisper import downstream.
    ensure_cuda_dlls()

    report = preflight()
    if not report["cuda_available"]:
        print("WARNING: CUDA unavailable. CPU-only execution is not supported for matte/relight.", file=sys.stderr)

    for stage in stages:
        print(f"[studio] stage={stage} input={args.input} output={args.output}", file=sys.stderr)
        run_stage(stage, args)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
