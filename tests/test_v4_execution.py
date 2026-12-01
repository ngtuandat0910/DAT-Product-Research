import importlib.util
import json
from pathlib import Path
import tempfile
import unittest
from scripts.build_plugin import ROOT

P=ROOT/"plugin/dat-product-research"
spec=importlib.util.spec_from_file_location("dat_execute",P/"skills/dat-report-runtime/scripts/dat_execute.py")
e=importlib.util.module_from_spec(spec);spec.loader.exec_module(e)

class ExecutionTests(unittest.TestCase):
    def test_independent_actual_subprocess_and_missing_report(self):
        with tempfile.TemporaryDirectory() as d:
            p=Path(d);j=p/"jobs.json"
            j.write_text(json.dumps({"jobs":[{"mode":"normalize","request":{"value":"22","unit":"kW","field_id":"rated_power"}}]}))
            r=e.execute(P,p/"run",jobs=j)
            self.assertEqual(r["components"]["engineering"]["status"],"EXECUTED_NOT_APPROVED")
            job=r["components"]["engineering"]["jobs"][0]
            self.assertEqual(job["exit_code"],0)
            self.assertTrue(job["result_sha256"])
            self.assertEqual(r["components"]["validation"]["status"],"BLOCKED")
            self.assertIn("report.json missing",r["components"]["pdf"]["reason"])
    def test_unavailable_gateway_is_not_pass(self):
        with tempfile.TemporaryDirectory() as d:
            p=Path(d)
            r=e.execute(p,p/"out")
            self.assertTrue(all(x["status"]=="BLOCKED" for x in r["components"].values()))
    def test_no_pdf_optout_and_invalid_report(self):
        with tempfile.TemporaryDirectory() as d:
            p=Path(d);report=p/"r.json";report.write_text("{}")
            r=e.execute(P,p/"out",report=report,no_pdf=True)
            self.assertNotEqual(r["components"]["validation"]["status"],"VALID_STRUCTURAL")
            self.assertEqual(r["components"]["pdf"]["status"],"NOT_APPLICABLE")
