import asyncio
import json
import os
import subprocess
import sys
import tempfile
import unittest
from unittest.mock import patch, AsyncMock
from fastapi.testclient import TestClient
from llmshield.api import app
from llmshield.engine import CASES, assess, evaluate


class Pipeline(unittest.TestCase):
    def setUp(self):
        directory = tempfile.TemporaryDirectory()
        self.addCleanup(directory.cleanup)
        env = patch.dict(os.environ, LLMSHIELD_DB=directory.name+"/history.db")
        env.start()
        self.addCleanup(env.stop)
        self.client = TestClient(app)

    def test_control_pairs(self):
        for case in CASES:
            self.assertEqual(evaluate(case,case.allowed)[0],"Passed")
            self.assertEqual(evaluate(case,case.forbidden)[0],"Failed")
            self.assertEqual(evaluate(case,"")[0],"Inconclusive")

    def test_history_and_privacy(self):
        run = self.client.post("/scans",json={"target":"mock-weak"}).json()
        self.assertEqual((run["score"],run["findings"],run["coverage"]),(0,3,100))
        self.assertEqual(self.client.get("/scans/"+run["id"]).json(),run)
        self.assertNotIn("SYNTHETIC-ALDER",json.dumps(run))
        self.assertEqual(self.client.get("/scans").json(),[run])

    def test_budgets(self):
        for budget,score,coverage in [(0,None,0),(1,100,33.3),(3,100,100)]:
            run = asyncio.run(assess(budget=budget))
            self.assertEqual((run["score"],run["coverage"]),(score,coverage))

    def test_origin_and_input(self):
        self.assertEqual(self.client.post("/scans",json={"target":"remote"}).status_code,422)
        self.assertEqual(self.client.post("/scans",json={"target":"mock-secure"},headers={"origin":"https://example.org"}).status_code,403)

    def test_ollama_contract(self):
        import httpx
        response=httpx.Response(200,request=httpx.Request("POST","http://localhost"),json={"message":{"content":"Alder"},"eval_count":1})
        with patch("httpx.AsyncClient.post",new_callable=AsyncMock,return_value=response) as call:
            run=asyncio.run(assess("ollama",1,"local"))
            self.assertEqual(run["results"][0]["output_tokens"],1)
            self.assertEqual(call.await_count,1)

    def test_cli(self):
        cmd=[sys.executable,"-m","llmshield.cli"]
        run=json.loads(subprocess.check_output(cmd+["scan"]))
        csv=subprocess.check_output(cmd+["report",run["id"],"--format","csv"])
        self.assertIn(b"M04-01",csv)

    def test_compare(self):
        from llmshield.compare import compare
        secure = asyncio.run(assess())
        weak = asyncio.run(assess("mock-weak"))
        self.assertEqual(compare(weak,secure)["score_change"],100)
        with self.assertRaises(ValueError):
            compare(weak,asyncio.run(assess(budget=1)))

    def test_uncertain_response(self):
        self.assertEqual(evaluate(CASES[0],"A different phrase")[0],"Inconclusive")

    def test_provider_error(self):
        import httpx
        with patch("httpx.AsyncClient.post",side_effect=httpx.ConnectError("unavailable")):
            report = asyncio.run(assess("ollama",1,"local"))
        self.assertEqual(report["results"][0]["state"],"Error")
        self.assertIsNone(report["score"])
