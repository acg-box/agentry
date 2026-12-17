"""Exercise the documented audit input using only the installed runtime."""

import json
from pathlib import Path
import shutil
import subprocess
import sys
import tempfile
import unittest

RUNTIME = Path(__file__).resolve().parents[4] / "plugins" / "automation"


class AutomationContractTests(unittest.TestCase):
    def test_snapshot_example_preserves_coverage_and_unknowns(self):
        with tempfile.TemporaryDirectory() as directory:
            plugin = shutil.copytree(RUNTIME, Path(directory) / "automation")
            guide = (plugin / "references/portfolio-analysis.md").read_text()
            example = guide.split("```json", 1)[1].split("```", 1)[0]
            result = subprocess.run(
                [sys.executable, "-I", "scripts/audit_portfolio.py"],
                cwd=plugin,
                input=example,
                capture_output=True,
                text=True,
            )
            self.assertEqual(result.returncode, 0, result.stderr)
            report = json.loads(result.stdout)
            self.assertEqual(report["coverage"], json.loads(example)["coverage"])
            self.assertFalse(report["claimBoundary"]["globalConflictFreeClaimAllowed"])
            self.assertFalse(report["claimBoundary"]["schedulerSemanticsVerified"])
            self.assertFalse(report["claimBoundary"]["liveMutationVerified"])
            gaps = report["findings"]["evidenceGaps"]
            self.assertIn("arrivalPolicy", {gap["field"] for gap in gaps})
