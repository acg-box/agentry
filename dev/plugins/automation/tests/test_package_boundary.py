"""Check the directories installed from this marketplace."""

import json
from pathlib import Path
import re
import unittest

ROOT = Path(__file__).resolve().parents[4]


class PackageBoundaryTests(unittest.TestCase):
    def test_marketplace_installs_self_contained_plugins(self):
        catalog = json.loads((ROOT / ".agents/plugins/marketplace.json").read_text())
        version = (ROOT / "VERSION").read_text().strip()
        self.assertCountEqual(
            [p.name for p in (ROOT / "plugins").iterdir() if p.is_dir()],
            [entry["name"] for entry in catalog["plugins"]],
        )
        for entry in catalog["plugins"]:
            with self.subTest(plugin=entry["name"]):
                runtime = ROOT / entry["source"]["path"]
                self.assertEqual(runtime, ROOT / "plugins" / entry["name"])
                self.assertFalse(runtime.is_symlink())
                manifest = json.loads((runtime / ".codex-plugin/plugin.json").read_text())
                self.assertEqual(manifest["name"], entry["name"])
                self.assertEqual(manifest["version"], version)
                self.assertNotIn("package", manifest)
                self.assertFalse({"hooks", "mcpServers", "apps", "scripts"} & manifest.keys())
                self.assertTrue(any((runtime / manifest["skills"]).glob("*/SKILL.md")))
                for path in runtime.rglob("*"):
                    self.assertFalse(path.is_symlink(), path)
                    self.assertNotIn(path.name, {"dev", "tests", "__pycache__"}, path)
                    self.assertNotEqual(path.suffix, ".pyc", path)
                    if path.suffix != ".md":
                        continue
                    for link in re.findall(r"\]\(([^)]+)\)", path.read_text()):
                        if link.startswith(("https://", "#")):
                            continue
                        target = (path.parent / link.split("#")[0]).resolve()
                        self.assertTrue(target.is_relative_to(runtime), link)
                        self.assertTrue(target.is_file(), target)
