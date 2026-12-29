import json
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest

from qa_tools import load_demo, locate, submit


class CitationTests(unittest.TestCase):
    def setUp(self):
        self.demo = demo = load_demo()
        self.segments = demo["segments"]
        self.candidate = {
            "human_review": "pending",
            "findings": [
                {"claim_id": key, "status": "REVIEW", "assessment": "Test finding",
                 "citations": [{"segment_id": segment, "quote": quote}]}
                for key, segment, quote in [
                    ("display", "A", "paper moons"), ("workshop", "B", "silver kite")
                ]
            ],
        }

    def test_example(self):
        self.assertEqual(submit(self.demo, self.candidate),
                         {"verified_citations": 2, "human_review": "pending"})

    def test_exact_segment_and_wording(self):
        for key, quote in [("C", "four"), ("B", "four"), ("A", "Four"),
                           ("A", " "), ("A", None)]:
            with self.subTest(key=key, quote=quote), self.assertRaises(ValueError):
                locate(self.segments, key, quote)

    def test_length_boundary(self):
        source = {"A": "x" * 101}
        self.assertEqual(locate(source, "A", "x" * 100), 0)
        with self.assertRaises(ValueError):
            locate(source, "A", "x" * 101)

    def test_checks_every_citation(self):
        self.candidate["findings"][-1]["citations"][-1]["quote"] = "blue kite"
        with self.assertRaises(ValueError):
            submit(self.demo, self.candidate)

    def test_missing_citations(self):
        self.candidate["findings"][-1]["citations"] = []
        with self.assertRaises(ValueError):
            submit(self.demo, self.candidate)

    def test_no_self_approval(self):
        self.candidate["human_review"] = "approved"
        with self.assertRaises(ValueError):
            submit(self.demo, self.candidate)
    def run_submit(self, content):
        with tempfile.TemporaryDirectory(dir=Path(__file__).parent) as directory:
            path = Path(directory) / "alternate report.json"
            path.write_text(content, encoding="utf-8")
            return subprocess.run(
                [sys.executable, str(Path(__file__).with_name("qa_tools.py")),
                 "submit", str(path)], capture_output=True, text=True, check=False)

    def test_dynamic_path(self):
        self.candidate["findings"][0]["citations"].append(
            {"segment_id": "A", "quote": "ticket desk"})
        result = self.run_submit(json.dumps(self.candidate))
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertEqual(json.loads(result.stdout),
                         {"verified_citations": 3, "human_review": "pending"})

    def test_cli_rejects_bad_citations(self):
        for quote in ("paper moons", "gold kite", ""):
            with self.subTest(quote=quote):
                self.candidate["findings"][1]["citations"][0]["quote"] = quote
                result = self.run_submit(json.dumps(self.candidate))
                self.assertEqual(result.returncode, 2)
                self.assertNotIn("Traceback", result.stderr)

    def test_malformed_file(self):
        self.assertEqual(self.run_submit("{").returncode, 2)

    def test_incomplete_or_duplicate_claims(self):
        first = self.candidate["findings"][0]
        for findings in ([first], [first, first]):
            self.candidate["findings"] = findings
            with self.assertRaises(ValueError):
                submit(self.demo, self.candidate)
