import hashlib
import json
import tempfile
import unittest
import zipfile
from pathlib import Path
from scripts.build_plugin import ROOT, verify, build

class V4PackageTests(unittest.TestCase):
    def test_policy_and_manifest(self):
        self.assertEqual(verify(), (ROOT/"VERSION").read_text().strip())
    def test_zip_reproducibility_and_contents(self):
        with tempfile.TemporaryDirectory() as d:
            root = Path(d)
            a, b = build(root / "a"), build(root / "b")
            self.assertEqual(a.read_bytes(), b.read_bytes())
            self.assertEqual(a.with_suffix(".zip.sha256").read_text().split()[0], hashlib.sha256(a.read_bytes()).hexdigest())
            with zipfile.ZipFile(a) as z:
                self.assertIsNone(z.testzip())
                names = z.namelist()
                self.assertNotIn("mcp.json", names)
                self.assertEqual(len([n for n in names if n.startswith("skills/") and n.endswith("/SKILL.md")]),18)
                self.assertEqual(json.loads(z.read("plugin.json"))["version"], (ROOT/"VERSION").read_text().strip())
                self.assertIn("skills/dat-product-research/references/execution-policy-v4.md",names)
    def test_optional_mcp_separate(self):
        config = json.loads((ROOT / "integrations/mcp/mcp.json").read_text())
        self.assertIn("dat-engineering",config["mcpServers"])

if __name__ == "__main__":
    unittest.main()
