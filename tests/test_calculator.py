#!/usr/bin/env python3
"""Tests for the browser calculator's data contract, via the Python core."""

import json
import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "scripts"))
from cost_calculator import estimate, load_data, vram_rule

class TestCalculatorContract(unittest.TestCase):
    def test_data_keys(self):
        d = load_data()
        for key in ["stage_factors", "resolution_factor", "precision_factor", "vram_rules", "gpu_price_per_hour_usd", "speed_multiplier", "ide_targets"]:
            self.assertIn(key, d)

    def test_stage_factors_sum(self):
        d = load_data()
        self.assertAlmostEqual(sum(d["stage_factors"].values()), 1.0)

    def test_ide_targets_count(self):
        d = load_data()
        self.assertGreaterEqual(len(d["ide_targets"]), 13)

    def test_monotonic_cost(self):
        d = load_data()
        short = estimate(d, "RTX 4090 24GB (RunPod Secure)", 10, "1080p")
        long = estimate(d, "RTX 4090 24GB (RunPod Secure)", 60, "1080p")
        self.assertGreater(long["estimated_cost_usd"], short["estimated_cost_usd"])

    def test_free_tier_zero(self):
        d = load_data()
        self.assertEqual(estimate(d, "T4 16GB (Kaggle free)", 30, "1080p")["estimated_cost_usd"], 0.0)

if __name__ == "__main__":
    unittest.main()
