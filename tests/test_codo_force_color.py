"""FORCE_COLOR (issue #23): keep ANSI colours on when stdout is not a TTY.
NO_COLOR keeps priority, and animations stay off without a TTY."""
import importlib.machinery
import importlib.util
import os
import tempfile
import unittest
from pathlib import Path
import sys as _sys  # noqa: E402
_sys.path.insert(0, str(Path(__file__).resolve().parent))
import izolacja  # noqa: E402,F401  pusty HOME i DOMA_CONFIG_DIR przed załadowaniem codo (#60)
from unittest.mock import patch

os.environ["DOMA_CONFIG_DIR"] = tempfile.mkdtemp(prefix="codo-test-force-color-")
os.environ["DOMA_API_URL"] = "http://127.0.0.1:9"
os.environ["DOMA_NO_SYNC"] = "1"
loader = importlib.machinery.SourceFileLoader(
    "codo_force_color", str(Path(os.environ.get("CODO_FILE") or Path(__file__).resolve().parents[1] / "static/cli/doma")))
spec = importlib.util.spec_from_loader(loader.name, loader)
cli = importlib.util.module_from_spec(spec)
loader.exec_module(cli)


class _Stream:
    def __init__(self, tty):
        self._tty = tty
        self.encoding = "utf-8"

    def isatty(self):
        return self._tty

    def write(self, text):
        pass

    def flush(self):
        pass


class ForceColor(unittest.TestCase):
    def env(self, **values):
        base = dict(os.environ)
        for key in ("NO_COLOR", "FORCE_COLOR", "TERM"):
            base.pop(key, None)
        base.update(values)
        return patch.dict(os.environ, base, clear=True)

    def test_no_tty_stays_plain_by_default(self):
        with self.env(), patch.object(cli.sys, "stdout", _Stream(False)):
            self.assertEqual(cli.green("x"), "x")
            self.assertEqual(cli._shimmer("ab", 0), "ab")
            self.assertEqual(cli._prompt(), "> ")
            self.assertFalse(any("\033[" in row for row in cli._logo_rows()))

    def test_force_color_enables_colours_without_tty(self):
        with self.env(FORCE_COLOR="1"), patch.object(cli.sys, "stdout", _Stream(False)):
            self.assertEqual(cli.green("x"), "\033[32mx\033[0m")
            self.assertIn("\033[", cli._shimmer("ab", 0))
            self.assertIn("\033[", cli._prompt())
            self.assertIn("\033[", cli._diff_line("+", 1, "x", 40, []))
            self.assertTrue(any("\033[" in row for row in cli._logo_rows()))

    def test_force_color_values(self):
        for value in ("0", ""):
            with self.env(FORCE_COLOR=value), patch.object(cli.sys, "stdout", _Stream(False)):
                self.assertEqual(cli.green("x"), "x", value)
        with self.env(FORCE_COLOR="true"), patch.object(cli.sys, "stdout", _Stream(False)):
            self.assertEqual(cli.green("x"), "\033[32mx\033[0m")

    def test_no_color_keeps_priority(self):
        with self.env(FORCE_COLOR="1", NO_COLOR="1"), patch.object(cli.sys, "stdout", _Stream(False)):
            self.assertEqual(cli.green("x"), "x")
            self.assertEqual(cli._shimmer("ab", 0), "ab")
            self.assertEqual(cli._prompt(), "> ")
            self.assertFalse(any("\033[" in row for row in cli._logo_rows()))

    def test_term_dumb_stays_plain(self):
        with self.env(FORCE_COLOR="1", TERM="dumb"), patch.object(cli.sys, "stdout", _Stream(False)):
            self.assertEqual(cli.green("x"), "x")

    def test_tty_behaviour_unchanged(self):
        for force in (None, "0"):
            values = {} if force is None else {"FORCE_COLOR": force}
            with self.env(**values), patch.object(cli.sys, "stdout", _Stream(True)):
                self.assertEqual(cli.green("x"), "\033[32mx\033[0m")


if __name__ == "__main__":
    unittest.main()
