#!/usr/bin/env python3
"""Preflight diagnostics for Local AI Studio. Read-only. Outputs JSON."""

import json
import shutil
import subprocess
import sys
from datetime import datetime, timezone

def run(cmd, args=None):
    try:
        result = subprocess.run([cmd] + (args or []), capture_output=True, text=True, timeout=25)
        return {"ok": result.returncode == 0, "stdout": result.stdout.strip()[:2000], "stderr": result.stderr.strip()[:1000]}
    except FileNotFoundError:
        return {"ok": False, "error": "not found"}
    except subprocess.TimeoutExpired:
        return {"ok": False, "error": "timeout"}

def main():
    report = {
        "timestamp": datetime.now(timezone.utc).isoformat(),
        "python": {"version": sys.version.split()[0], "executable": sys.executable},
        "gpu": run("nvidia-smi", ["--query-gpu=name,memory.total,driver_version,compute_cap", "--format=csv,noheader"]),
        "git": run("git", ["--version"]),
        "ffmpeg": run("ffmpeg", ["-version"]) if shutil.which("ffmpeg") else {"ok": False, "error": "not in PATH"},
        "platform": sys.platform,
    }
    try:
        import torch
        report["torch"] = {
            "version": torch.__version__,
            "cuda_available": torch.cuda.is_available(),
            "device": torch.cuda.get_device_name(0) if torch.cuda.is_available() else None,
        }
    except ImportError:
        report["torch"] = {"error": "not installed"}
    print(json.dumps(report, indent=2, ensure_ascii=False))

if __name__ == "__main__":
    main()
