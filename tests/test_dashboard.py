import os
import json
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest
from unittest.mock import patch

from fastapi.testclient import TestClient
from llmshield.api import app


class DashboardTests(unittest.TestCase):
    def setUp(self):
        directory = tempfile.TemporaryDirectory()
        self.addCleanup(directory.cleanup)
        override = patch.dict(os.environ, LLMSHIELD_DB=str(Path(directory.name)/"history.db"))
        override.start()
        self.addCleanup(override.stop)
        self.client = TestClient(app)

    def scan(self, target, budget=3):
        response = self.client.post("/scans", json={"target": target, "budget": budget})
        self.assertEqual(response.status_code, 201)
        return response.json()["id"]

    def compare(self, first, second):
        return self.client.get("/comparisons", params={"first": first, "second": second})

    def test_asset_delivery(self):
        index = self.client.get("/").text
        for name, mime in [("dashboard.css", "text/css"), ("dashboard.js", "text/javascript")]:
            url = "/assets/" + name
            self.assertIn(url, index)
            response = self.client.get(url)
            self.assertEqual(response.status_code, 200)
            self.assertIn(mime, response.headers["content-type"])
        self.assertEqual(self.client.get("/assets/history.py").status_code, 422)

    def test_cli_and_api_agree(self):
        weak, secure = self.scan("mock-weak"), self.scan("mock-secure")
        response = self.compare(weak, secure)
        self.assertEqual(response.status_code, 200)
        result = response.json()
        command = [sys.executable, "-m", "llmshield.cli", "compare", weak, secure]
        self.assertEqual(json.loads(subprocess.check_output(command)), result)
        self.assertEqual(result["score_change"], 100)
        self.assertEqual([(r["before"], r["after"]) for r in result["controls"]],
                         [("Failed", "Passed")] * 3)

    def test_incompatible_and_unknown(self):
        first = self.scan("mock-secure")
        self.assertEqual(self.compare(first, self.scan("mock-weak", 1)).status_code, 409)
        self.assertEqual(self.compare("absent", first).status_code, 404)

    def test_history_pages_are_stable_across_inserts(self):
        ids = [self.scan("mock-secure") for _ in range(52)]
        first = self.client.get("/scans")
        self.assertEqual([r["id"] for r in first.json()], ids[:1:-1])
        cursor = first.headers["X-Next-Before"]
        self.assertEqual(cursor, ids[2])
        self.scan("mock-weak")
        older = self.client.get("/scans", params={"before": cursor})
        self.assertEqual([r["id"] for r in older.json()], ids[1::-1])
        self.assertNotIn("X-Next-Before", older.headers)
        command = [sys.executable, "-m", "llmshield.cli", "history", "--before"]
        self.assertEqual(json.loads(subprocess.check_output(command + [cursor])), older.json())
        self.assertEqual(self.client.get("/scans", params={"before": ids[0]}).json(), [])
        self.assertEqual(self.client.get("/scans?before=missing").status_code, 404)
        invalid = subprocess.run(command + ["missing"], capture_output=True, text=True)
        self.assertEqual(invalid.returncode, 2)
        self.assertIn("Unknown history cursor", invalid.stderr)
