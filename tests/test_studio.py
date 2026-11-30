#!/usr/bin/env python3
"""Contract tests for studio.py scaffold."""
import subprocess
import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent

class TestStudio(unittest.TestCase):
    def test_preflight_json(self):
        r = subprocess.run([sys.executable, str(ROOT / "studio.py"), "--preflight"],
                           capture_output=True, text=True, timeout=30)
        self.assertEqual(r.returncode, 0, r.stderr)
        import json
        data = json.loads(r.stdout)
        self.assertIn("python", data)
        self.assertIn("cuda_available", data)
        self.assertIn("stages_available", data)

    def test_unknown_stage_fails(self):
        r = subprocess.run([sys.executable, str(ROOT / "studio.py"), "--stages", "bogus",
                            "--input", "x.mp4", "--output", "out"],
                           capture_output=True, text=True, timeout=30)
        self.assertNotEqual(r.returncode, 0)

    def test_missing_stage_is_loud(self):
        r = subprocess.run([sys.executable, str(ROOT / "studio.py"), "--stages", "matte",
                            "--input", "x.mp4", "--output", "out"],
                           capture_output=True, text=True, timeout=30)
        self.assertNotEqual(r.returncode, 0)
        self.assertIn("not implemented", r.stderr)

if __name__ == "__main__":
    unittest.main()
