#!/usr/bin/env python3
"""Deterministic tests for the knowledge base and calculator."""

import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "scripts"))

from knowledge_base import KnowledgeBase
from cost_calculator import load_data, estimate, vram_rule

class TestKB(unittest.TestCase):
    def setUp(self):
        self.kb = KnowledgeBase()

    def test_entities_exist(self):
        ents = self.kb.find_entities()
        self.assertGreater(len(ents), 100)

    def test_types_present(self):
        types = {e.type for e in self.kb.find_entities()}
        self.assertTrue({"Hardware", "Service", "Model", "Concept"}.issubset(types))

    def test_triplets_exist(self):
        trips = self.kb.get_triplets()
        self.assertGreater(len(trips), 100)

    def test_graph_export(self):
        graph = self.kb.export_knowledge_graph()
        self.assertIn("entities", graph)
        self.assertIn("triplets", graph)

class TestCalculator(unittest.TestCase):
    def setUp(self):
        self.data = load_data()

    def test_vram_rules(self):
        r = vram_rule(self.data, 4)
        self.assertEqual(r["tier"], "unsupported")
        r = vram_rule(self.data, 16)
        self.assertEqual(r["max_size"], 720)
        r = vram_rule(self.data, 24)
        self.assertEqual(r["max_size"], 800)

    def test_estimate_free_gpu(self):
        res = estimate(self.data, "T4 16GB (Kaggle free)", 60, "1080p")
        self.assertEqual(res["estimated_cost_usd"], 0.0)
        self.assertIn("PROVISIONAL", res["status"])

    def test_estimate_paid_gpu(self):
        res = estimate(self.data, "RTX 4090 24GB (RunPod Secure)", 60, "1080p")
        self.assertGreater(res["estimated_cost_usd"], 0)
        self.assertLess(res["estimated_cost_usd"], 200)

if __name__ == "__main__":
    unittest.main()
