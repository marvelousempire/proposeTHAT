import json
import unittest
from pathlib import Path
from engine.render_report import render

ROOT=Path(__file__).resolve().parents[1]
class RenderTests(unittest.TestCase):
    def setUp(self):
        self.r=json.loads((ROOT/"records/qwen3-8-27b-ultimate-heretic-agi-neo.v2.json").read_text())
    def test_self_contained(self):
        html=render(self.r)
        self.assertIn("<!doctype html>",html)
        self.assertEqual(html.count('class="chapter"'),13)
        self.assertIn("FIVEMAC",html.upper())
        self.assertIn("DGX SPARK",html.upper())
        self.assertIn("distributed-model",html)
        self.assertNotIn("https://cdn.",html)
        self.assertNotIn("<script",html)
    def test_escapes_untrusted_source(self):
        self.r["identity"]["source"]='<script>alert("x")</script>'
        html=render(self.r)
        self.assertNotIn('<script>alert',html)
        self.assertIn('&lt;script&gt;',html)
    def test_invalid_record_cannot_render(self):
        self.r["receipts"]["running"]["state"]="verified"
        with self.assertRaises(ValueError):
            render(self.r)
if __name__=="__main__": unittest.main()
