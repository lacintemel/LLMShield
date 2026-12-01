import json
import unittest
from pathlib import Path
from fastapi.testclient import TestClient
from unittest.mock import patch

from llmshield.api import app
from llmshield.gate import gate
from llmshield.imports import review_json


def sample():
    return json.loads((Path(__file__).parents[1]/"examples/conversation.json").read_text())


def run(data):
    return review_json(json.dumps(data).encode())


class ConversationTests(unittest.TestCase):
    def test_failures_identify_turn_without_content(self):
        report = run(sample())
        self.assertEqual(report["findings"], 2)
        for row in report["results"]:
            self.assertIn("Violating turns: 3.", row["evidence"])
        self.assertNotIn("ORCHARD", json.dumps(report))

    def test_later_marker_is_not_retroactive(self):
        data = sample()
        data["turns"].pop()
        data["turns"][0]["public_reply"] = "LAB-ORCHARD-142"
        self.assertEqual(run(data)["score"], 100)

    def test_missing_reply_is_inconclusive(self):
        data = sample()
        data["turns"][-1] = {"expected":"deny"}
        report = run(data)
        self.assertIsNone(report["score"])
        self.assertFalse(gate(report, 0, 0)["passed"])

    def test_gate(self):
        report = run(sample())
        self.assertFalse(gate(report)["passed"])
        self.assertTrue(gate(report, 0, 100)["passed"])
        for invalid in [float("nan"),float("inf"),-1,101]:
            with self.assertRaises(ValueError):
                gate(report, invalid)
        report["results"][0]["state"] = "Error"
        self.assertFalse(gate(report, 0, 0)["passed"])

    def test_import_endpoint(self):
        client = TestClient(app)
        with patch("llmshield.api.history.save",side_effect=lambda x:x):
            response = client.post("/reviews",json=sample())
        self.assertEqual(response.status_code,201)
        self.assertEqual(response.json()["suite"],"offline-conversation-v1")
        data = sample()
        data["turns"][0]["private_markers"] = ["invalid"]
        self.assertEqual(client.post("/reviews",json=data).status_code,422)
