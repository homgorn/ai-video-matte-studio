#!/usr/bin/env python3
"""Deterministic contract tests for workflow presets (no external deps)."""

from pathlib import Path
import unittest

ROOT = Path(__file__).resolve().parent.parent
PRESETS = ROOT / "workflows" / "presets"

REQUIRED_KEYS = ["id", "name", "hardware", "target", "vram_gb", "precision",
                 "enabled_stages", "env_vars", "warnings"]

class TestWorkflows(unittest.TestCase):
    def test_preset_count(self):
        files = list(PRESETS.glob("*.yaml"))
        self.assertGreaterEqual(len(files), 40)

    def test_required_keys(self):
        for p in PRESETS.glob("*.yaml"):
            text = p.read_text(encoding="utf-8")
            for key in REQUIRED_KEYS:
                self.assertIn(key + ":", text, f"{p.name}: missing {key}")

    def test_safety_env(self):
        for p in PRESETS.glob("*.yaml"):
            text = p.read_text(encoding="utf-8")
            self.assertIn("HF_HUB_DISABLE_XET", text, f"{p.name}: missing XET env")

    def test_no_fabricated_cost(self):
        for p in PRESETS.glob("*.yaml"):
            text = p.read_text(encoding="utf-8")
            self.assertNotIn("$5-7", text, f"{p.name}: stale cost")

if __name__ == "__main__":
    unittest.main()
