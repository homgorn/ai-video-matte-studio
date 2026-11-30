#!/usr/bin/env python3
"""Check that generated IDE plugins contain the mandatory safety/patch content."""

import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "scripts"))
from cost_calculator import load_data, estimate, generate_plugin

class TestPlugins(unittest.TestCase):
    def setUp(self):
        self.data = load_data()
        self.result = estimate(self.data, "RTX 3090 24GB (RunPod Secure)", 30, "1080p")

    def test_all_ide_targets_generate(self):
        with tempfile.TemporaryDirectory() as tmp:
            for ide in self.data["ide_targets"]:
                p = generate_plugin(ide, self.result, "comfortable-preset", Path(tmp) / ide)
                self.assertTrue(p.exists(), ide)
                text = p.read_text(encoding="utf-8")
                self.assertIn("NEVER delete files", text)
                self.assertIn("max_size", text)

    def test_safety_rules_present(self):
        with tempfile.TemporaryDirectory() as tmp:
            p = generate_plugin("claude-code", self.result, "test", Path(tmp) / "claude-code")
            text = p.read_text(encoding="utf-8")
            for token in ["NEVER hardcode", "untrusted", "ensure_cuda_dlls", "HF_HUB_DISABLE_XET"]:
                self.assertIn(token, text)

if __name__ == "__main__":
    unittest.main()
