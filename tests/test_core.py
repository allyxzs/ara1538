import copy
import os
import re
import sys
import unittest

sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "src"))
from health_plan_rights.core import DEMO, analyze, chart_svg
from health_plan_rights.web import PAGE

ROOT = os.path.join(os.path.dirname(__file__), "..")

class TestCore(unittest.TestCase):
    def test_demo_deadline(self):
        s = analyze(DEMO)
        self.assertEqual(s["headline"], "20d")
        self.assertEqual(s["status"], "in_progress")
        self.assertIn({"label": "Appeal deadline", "value": "2027-01-07"}, s["metrics"])
    def test_urgent_and_overdue(self):
        d = copy.deepcopy(DEMO); d["referenceDate"] = "2027-01-03"
        self.assertEqual(analyze(d)["status"], "urgent")
        d["referenceDate"] = "2027-01-20"
        self.assertEqual(analyze(d)["status"], "overdue")
    def test_ready_when_documents_complete(self):
        d = copy.deepcopy(DEMO)
        for doc in d["documents"]:
            doc["done"] = True
        self.assertEqual(analyze(d)["status"], "ready")
    def test_missing_first_and_outline(self):
        s = analyze(DEMO)
        self.assertEqual(s["rows"][0]["status"], "missing")
        self.assertTrue(any("appeal outline" in r["detail"] for r in s["rows"]))
    def test_invalid_rejected(self):
        with self.assertRaises(ValueError):
            analyze({**DEMO, "documents": []})
        with self.assertRaises(ValueError):
            analyze({**DEMO, "denialDate": "08/12/2026"})
    def test_chart_deterministic(self):
        self.assertEqual(chart_svg(analyze(DEMO)), chart_svg(analyze(DEMO)))

class TestI18n(unittest.TestCase):
    def test_selector_and_preference(self):
        for want in ('data-lang="en"', 'data-lang="pt"', 'data-lang="es"', "localStorage", "ara1538-lang"):
            self.assertIn(want, PAGE)
    def test_same_keys(self):
        before, after = PAGE.split('"pt": {', 1)
        pt, es = after.split('"es": {', 1)
        keys = lambda seg: set(re.findall(r'"([a-z_]+)":', seg))
        for k in keys(before):
            if k in ("en", "pt", "es"):
                continue
            self.assertIn(k, keys(pt), k)
            self.assertIn(k, keys(es), k)
    def test_readmes_link(self):
        for f in ("README.md", "README.pt-BR.md", "README.es.md"):
            with open(os.path.join(ROOT, f)) as fh:
                text = fh.read()
            for link in ("README.md", "README.pt-BR.md", "README.es.md", "assets/demo.gif"):
                self.assertIn(link, text)

if __name__ == "__main__":
    unittest.main()
