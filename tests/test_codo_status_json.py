"""Offline tests for the machine-readable status report."""
import contextlib
import importlib.machinery
import importlib.util
import io
import json
import os
import sys
import unittest
from pathlib import Path
from unittest.mock import patch

sys.path.insert(0, str(Path(__file__).resolve().parent))
import izolacja  # noqa: E402,F401

loader = importlib.machinery.SourceFileLoader(
    "codo_status", os.environ.get("CODO_FILE") or str(Path(__file__).resolve().parents[1] / "codo")
)
spec = importlib.util.spec_from_loader(loader.name, loader)
cli = importlib.util.module_from_spec(spec)
loader.exec_module(cli)


def run_main(*argv):
    out = io.StringIO()
    with patch.object(cli.sys, "argv", ["codo", *argv]), contextlib.redirect_stdout(out):
        code = cli.main()
    return code, out.getvalue()


class StatusJson(unittest.TestCase):
    def test_one_object_with_stable_fields_and_no_account_details(self):
        with patch.object(cli, "provider", return_value="domaai"), \
                patch.object(cli, "load_device", return_value={"name": "example name", "token": "example-token"}), \
                patch.object(cli, "agents_available", return_value=[("codex", "/fake/bin/codex")]), \
                patch.object(cli, "_ensure_codo_command", side_effect=AssertionError("status JSON should be read-only")):
            code, out = run_main("status", "--json", "--model", "example-model")
        self.assertEqual(code, 0)
        self.assertEqual(json.loads(out), {
            "version": cli.VERSION,
            "cwd": str(Path.cwd()),
            "model": "example-model",
            "account": {"kind": "domaai"},
            "agents": ["codex"],
        })

    def test_logged_out_defaults(self):
        with patch.object(cli, "provider", return_value="domaai"), \
                patch.object(cli, "load_device", return_value=None), \
                patch.object(cli, "load_creds", return_value=None), \
                patch.object(cli, "load_settings", return_value={}), \
                patch.object(cli, "agents_available", return_value=[]):
            code, out = run_main("status", "--json")
        self.assertEqual(code, 0)
        status = json.loads(out)
        self.assertEqual(status["account"], {"kind": "none"})
        self.assertIsNone(status["model"])
        self.assertEqual(status["agents"], [])

    def test_plain_status_stays_on_existing_path(self):
        with patch.object(cli, "_ensure_codo_command", return_value=False), \
                patch.object(cli, "print_status") as print_status:
            code, _ = run_main("status", "--model", "example-model")
        self.assertEqual(code, 0)
        print_status.assert_called_once_with("example-model")


if __name__ == "__main__":
    unittest.main()
