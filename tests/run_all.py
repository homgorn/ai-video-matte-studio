#!/usr/bin/env python3
"""Run all deterministic tests. Usage: py -3.12 tests/run_all.py"""

import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "scripts"))
sys.path.insert(0, str(ROOT / "tests"))

loader = unittest.TestLoader()
suite = unittest.TestSuite()
for name in ["test_kb", "test_calculator", "test_plugins", "test_site", "test_workflows", "test_studio"]:
    suite.addTests(loader.loadTestsFromName(name))
result = unittest.TextTestRunner(verbosity=2).run(suite)
sys.exit(0 if result.wasSuccessful() else 1)
