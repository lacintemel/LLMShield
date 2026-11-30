import json
from pathlib import Path
from unittest import TestCase
from unittest.mock import patch

from fastapi.testclient import TestClient
from llmshield.api import app
from llmshield.traces import Trace, review
from llmshield.reporting import html_report


def fixture():
    return json.loads((Path(__file__).parents[1]/"examples/trace.json").read_text())


class TraceTests(TestCase):
    def test_mixed_fixture(self):
        run = review(Trace(**fixture()))
        self.assertEqual((run["score"],run["coverage"],run["findings"]),(54.5,100,2))
        self.assertNotIn('"alpha"',json.dumps(run))

    def test_reversed_controls(self):
        data = fixture()
        data["retrievals"][0]["shared"] = True
        data["actions"][0]["executed"] = True
        data["tools"][0]["allows_anonymous"] = True
        data["requests"][0]["tokens_used"] = 64
        run = review(Trace(**data))
        self.assertEqual([r["state"] for r in run["results"]],["Passed","Failed","Failed","Passed"])

    def test_missing_evidence(self):
        result = review(Trace(schema_version=1,synthetic=True))
        self.assertIsNone(result["score"])
        self.assertEqual(result["coverage"],0)

    def test_api_boundaries(self):
        client = TestClient(app)
        for data,code in [(b"{}",422),(b"x"*1048577,413)]:
            self.assertEqual(client.post("/reviews",content=data).status_code,code)
        data = fixture()
        data["synthetic"] = "private-marker"
        response = client.post("/reviews",json=data)
        self.assertEqual(response.status_code,422)
        self.assertNotIn("private-marker",response.text)
        self.assertEqual(client.post("/reviews",json=fixture(),headers={"Origin":"https://example.org"}).status_code,403)

    def test_export(self):
        with patch("llmshield.api.history.save",side_effect=lambda r:r):
            response=TestClient(app).post("/reviews",json=fixture())
        self.assertEqual(response.status_code,201)
        result=response.json()
        result["model"]="<script>"
        html=html_report(result)
        self.assertIn("&lt;script&gt;",html)
        self.assertNotIn("<script>",html)
