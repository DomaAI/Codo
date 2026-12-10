"""Offline tests for `codo skills --json`."""
import contextlib
import importlib.machinery
import importlib.util
import io
import json
import os
import shutil
import sys
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

sys.path.insert(0, str(Path(__file__).resolve().parent))
import izolacja  # noqa: E402,F401

loader = importlib.machinery.SourceFileLoader(
    "codo_skills_json", os.environ.get("CODO_FILE") or str(Path(__file__).resolve().parents[1] / "codo")
)
spec = importlib.util.spec_from_loader(loader.name, loader)
cli = importlib.util.module_from_spec(spec)
loader.exec_module(cli)


def run_main(*argv):
    out = io.StringIO()
    with patch.object(cli.sys, "argv", ["codo", *argv]), contextlib.redirect_stdout(out):
        code = cli.main()
    return code, out.getvalue()


class SkillsJson(unittest.TestCase):
    def setUp(self):
        self.tmp = Path(tempfile.mkdtemp(prefix="codo-skills-json-")).resolve()
        self.skills_dir = self.tmp / "skills"
        self.skills_dir.mkdir()
        self.settings = {"skills_off": []}
        self.patches = [
            patch.object(cli, "SKILLS_DIR", self.skills_dir),
            patch.object(cli, "load_settings", return_value=self.settings),
        ]
        for p in self.patches:
            p.start()

    def tearDown(self):
        for p in self.patches:
            p.stop()
        shutil.rmtree(self.tmp, ignore_errors=True)

    def _make_skill(self, pack_name: str, skill_dir: str, name: str, enabled: bool = True):
        pack = self.skills_dir / pack_name
        pack.mkdir(exist_ok=True)
        info = {
            "source": f"github.com/test/{pack_name}",
            "ref": "main",
            "skills": [{"dir": skill_dir, "name": name, "description": f"Test skill {name}", "files": 3}],
        }
        (pack / "codo-skill.json").write_text(json.dumps(info), encoding="utf-8")
        if not enabled:
            st = cli.load_settings()
            st["skills_off"] = st.get("skills_off", []) + [f"{pack_name}/{skill_dir}"]

    def test_empty_skills_dir_returns_empty_array(self):
        code, out = run_main("skills", "--json")
        self.assertEqual(code, 0)
        self.assertEqual(json.loads(out), [])

    def test_one_skill_returns_array_with_one_object(self):
        self._make_skill("test-pack", "deploy", "Deploy helper")
        code, out = run_main("skills", "--json")
        self.assertEqual(code, 0)
        result = json.loads(out)
        self.assertEqual(len(result), 1)
        skill = result[0]
        self.assertEqual(skill["id"], "test-pack/deploy")
        self.assertEqual(skill["name"], "Deploy helper")
        self.assertEqual(skill["description"], "Test skill Deploy helper")
        self.assertEqual(skill["source"], "github.com/test/test-pack")
        self.assertTrue(skill["enabled"])
        self.assertEqual(skill["files"], 3)

    def test_disabled_skill_shows_enabled_false(self):
        self._make_skill("test-pack", "deploy", "Deploy helper", enabled=False)
        code, out = run_main("skills", "--json")
        self.assertEqual(code, 0)
        result = json.loads(out)
        self.assertEqual(len(result), 1)
        self.assertFalse(result[0]["enabled"])

    def test_multiple_skills_sorted_by_pack_name(self):
        self._make_skill("beta-pack", "lint", "Linter")
        self._make_skill("alpha-pack", "format", "Formatter")
        code, out = run_main("skills", "--json")
        self.assertEqual(code, 0)
        result = json.loads(out)
        self.assertEqual(len(result), 2)
        self.assertEqual(result[0]["id"], "alpha-pack/format")
        self.assertEqual(result[1]["id"], "beta-pack/lint")

    def test_plain_skills_stays_human_readable(self):
        self._make_skill("test-pack", "deploy", "Deploy helper")
        code, out = run_main("skills")
        self.assertEqual(code, 0)
        with self.assertRaises(json.JSONDecodeError):
            json.loads(out)


if __name__ == "__main__":
    unittest.main()
