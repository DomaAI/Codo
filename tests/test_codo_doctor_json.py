"""codo doctor --json (issue #38): one JSON object, same checks and exit code.
Offline: the connection check is pointed at a dead local port."""
import contextlib
import importlib.machinery
import importlib.util
import io
import json
import os
import tempfile
import unittest
from pathlib import Path
import sys as _sys  # noqa: E402
_sys.path.insert(0, str(Path(__file__).resolve().parent))
import izolacja  # noqa: E402,F401  pusty HOME i DOMA_CONFIG_DIR przed załadowaniem codo (#60)
from unittest.mock import patch

os.environ["DOMA_CONFIG_DIR"] = tempfile.mkdtemp(prefix="codo-test-cfg-")
os.environ["DOMA_API_URL"] = "http://127.0.0.1:9"
os.environ["DOMA_NO_SYNC"] = "1"
loader = importlib.machinery.SourceFileLoader(
    "codo_doctor", str(Path(os.environ.get("CODO_FILE") or Path(__file__).resolve().parents[1] / "codo")))
spec = importlib.util.spec_from_loader(loader.name, loader)
cli = importlib.util.module_from_spec(spec)
loader.exec_module(cli)


def run_main(*argv):
    out, err = io.StringIO(), io.StringIO()
    with patch.object(cli.sys, "argv", ["codo", *argv]), \
            contextlib.redirect_stdout(out), contextlib.redirect_stderr(err):
        code = cli.main()
    return code, out.getvalue(), err.getvalue()


class DoctorJson(unittest.TestCase):
    def test_json_is_one_object_with_checks_and_fix_commands(self):
        code, out, _ = run_main("doctor", "--json")
        payload = json.loads(out)  # exactly one JSON object, nothing else
        self.assertEqual(payload["version"], cli.VERSION)
        self.assertIs(payload["ok"], code == 0)
        self.assertTrue(payload["checks"])
        for check in payload["checks"]:
            self.assertEqual(set(check), {"id", "name", "ok", "detail", "fix"})
            self.assertRegex(check["id"], r"^[a-z][a-z0-9-]*$", check)   # stały identyfikator dla skryptów
            self.assertIn(check["ok"], (True, False, None))
        # Dead API + no login in the temp config: failures carry fix commands.
        self.assertEqual(code, 1)
        self.assertFalse(payload["ok"])
        by_id = {c["id"]: c for c in payload["checks"]}
        self.assertEqual((by_id["account"]["ok"], by_id["account"]["fix"]), (False, "codo login"))
        self.assertFalse(by_id["connection"]["ok"])
        self.assertIn("python", by_id)

    def test_plain_doctor_stays_text_with_same_exit_code(self):
        code, out, _ = run_main("doctor")
        self.assertEqual(code, 1)
        self.assertIn("✓", out)
        with self.assertRaises(json.JSONDecodeError):
            json.loads(out)


if __name__ == "__main__":
    unittest.main()
