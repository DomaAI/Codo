"""Offline tests for the machine-readable version report."""
import contextlib
import importlib.machinery
import importlib.util
import io
import json
import os
import platform
import sys
import unittest
from pathlib import Path
from unittest.mock import patch

sys.path.insert(0, str(Path(__file__).resolve().parent))
import izolacja  # noqa: E402,F401

loader = importlib.machinery.SourceFileLoader(
    "codo_version", os.environ.get("CODO_FILE") or str(Path(__file__).resolve().parents[1] / "codo")
)
spec = importlib.util.spec_from_loader(loader.name, loader)
cli = importlib.util.module_from_spec(spec)
loader.exec_module(cli)


def run_main(*argv):
    out = io.StringIO()
    with patch.object(cli.sys, "argv", ["codo", *argv]), contextlib.redirect_stdout(out):
        code = cli.main()
    return code, out.getvalue()


class VersionJson(unittest.TestCase):
    def test_one_object_with_stable_fields_and_no_network(self):
        with patch.object(cli, "_http", side_effect=AssertionError("version JSON should not use the network")), \
                patch.object(cli, "_latest_release_version", side_effect=AssertionError("no release check")):
            code, out = run_main("version", "--json")
        self.assertEqual(code, 0)
        self.assertEqual(json.loads(out), {
            "version": cli.VERSION,
            "python": platform.python_version(),
            "platform": sys.platform,
            "frozen": cli.FROZEN,
            "api": cli.API_URL,
        })

    def test_flag_form_prints_the_same_report(self):
        code, out = run_main("--version", "--json")
        self.assertEqual(code, 0)
        self.assertEqual(json.loads(out)["version"], cli.VERSION)

    def test_plain_version_stays_one_line_for_installers(self):
        for argv in (("version",), ("--version",)):
            with self.subTest(argv=argv):
                code, out = run_main(*argv)
                self.assertEqual(code, 0)
                self.assertEqual(out.count("\n"), 1)
                self.assertEqual(out.split()[1], cli.VERSION)   # install.sh/install.ps1 czytają pole 2
                with self.assertRaises(json.JSONDecodeError):
                    json.loads(out)


if __name__ == "__main__":
    unittest.main()
