#!/usr/bin/env python3
"""Deterministic contract tests for the GitHub Pages site."""

from pathlib import Path
import unittest

SITE = Path(__file__).resolve().parent.parent / "site"

class TestSite(unittest.TestCase):
    def test_required_files(self):
        for name in ["index.html", "calculator.html", "workflows.html", "research.html", "faq.html",
                     "style.css", "robots.txt", "sitemap.xml", "llms.txt", ".nojekyll"]:
            self.assertTrue((SITE / name).exists(), name)

    def test_answer_first_and_seo(self):
        for html in SITE.glob("*.html"):
            text = html.read_text(encoding="utf-8")
            self.assertIn('<meta name="description"', text, f"{html.name}: meta description")
            self.assertIn('class="answer"', text, f"{html.name}: answer-first block")
            self.assertIn('<h1>', text, f"{html.name}: H1")
            self.assertIn('application/ld+json', text, f"{html.name}: JSON-LD")

    def test_llms_key_facts(self):
        llms = (SITE / "llms.txt").read_text(encoding="utf-8")
        for token in ["16-24 GB VRAM", "MatAnyone2", "PROVISIONAL", "research.html"]:
            self.assertIn(token, llms)

    def test_sitemap_pages(self):
        sitemap = (SITE / "sitemap.xml").read_text(encoding="utf-8")
        for loc in ["ai-video-matte-studio/", "calculator.html", "workflows.html", "research.html", "faq.html"]:
            self.assertIn(loc, sitemap)

if __name__ == "__main__":
    unittest.main()
