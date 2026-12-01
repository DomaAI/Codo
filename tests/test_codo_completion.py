"""Podpowiedzi Tab w powłoce: codo completion bash|zsh|fish (issue #5). Offline, bez backendu i bez modeli."""
import contextlib
import importlib.machinery
import importlib.util
import io
import os
import shutil
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

os.environ["DOMA_CONFIG_DIR"] = tempfile.mkdtemp(prefix="codo-test-cfg-")
os.environ["DOMA_API_URL"] = "http://127.0.0.1:9"
os.environ["DOMA_NO_SYNC"] = "1"
loader = importlib.machinery.SourceFileLoader(
    "codo_completion", str(Path(os.environ.get("CODO_FILE") or Path(__file__).resolve().parents[1] / "static/cli/doma")))
spec = importlib.util.spec_from_loader(loader.name, loader)
cli = importlib.util.module_from_spec(spec)
loader.exec_module(cli)

SHELLS = ("bash", "zsh", "fish")


def run_main(*argv):
    out, err = io.StringIO(), io.StringIO()
    with patch.object(sys, "argv", ["codo", *argv]), contextlib.redirect_stdout(out), contextlib.redirect_stderr(err):
        code = cli.main()
    return code, out.getvalue(), err.getvalue()


class CompletionScripts(unittest.TestCase):
    def test_every_shell_lists_every_command(self):
        for shell in SHELLS:
            script = cli.completion_script(shell)
            for name, _ in cli._COMPLETION_CMDS:
                self.assertIn(name, script, f"{shell}: {name}")
            for alias in cli._COMPLETION_NAMES:
                self.assertIn(alias, script, f"{shell}: {alias}")

    def test_unknown_shell(self):
        self.assertIsNone(cli.completion_script("powershell"))
        self.assertIsNone(cli.completion_script(""))

    def test_main_prints_only_the_script(self):
        code, out, err = run_main("completion", "zsh")
        self.assertEqual(code, 0)
        self.assertEqual(out, cli.completion_script("zsh"))
        self.assertNotIn("\033[", out)
        self.assertEqual(err, "")

    def test_main_without_shell_is_a_usage_error(self):
        for argv in (("completion",), ("completion", "tcsh")):
            code, out, err = run_main(*argv)
            self.assertEqual(code, 2)
            self.assertEqual(out, "")
            self.assertIn("bash|zsh|fish", err)


# Na Windows „bash” to zwykle launcher WSL (bez dystrybucji kończy się kodem 1), więc prawdziwe powłoki
# sprawdzamy tylko na Linuksie i macOS.
@unittest.skipIf(sys.platform == "win32", "POSIX shells only")
class RealShells(unittest.TestCase):
    def check_syntax(self, shell):
        if not shutil.which(shell):
            self.skipTest(f"{shell} not installed")
        res = subprocess.run([shell, "-n"], input=cli.completion_script(shell), text=True, capture_output=True)
        self.assertEqual(res.returncode, 0, res.stderr)

    def test_bash_syntax(self):
        self.check_syntax("bash")

    def test_zsh_syntax(self):
        self.check_syntax("zsh")

    def test_fish_syntax(self):
        self.check_syntax("fish")

    def test_bash_completes_commands_and_subcommands(self):
        if not shutil.which("bash"):
            self.skipTest("bash not installed")
        probe = cli.completion_script("bash") + (
            'COMP_WORDS=(codo wo); COMP_CWORD=1; _codo; echo "1:${COMPREPLY[*]}"\n'
            'COMP_WORDS=(codo work s); COMP_CWORD=2; _codo; echo "2:${COMPREPLY[*]}"\n'
            'COMP_WORDS=(doma completion ""); COMP_CWORD=2; _codo; echo "3:${COMPREPLY[*]}"\n')
        res = subprocess.run(["bash", "--norc", "--noprofile"], input=probe, text=True, capture_output=True)
        self.assertEqual(res.returncode, 0, res.stderr)
        self.assertEqual(res.stdout.splitlines(), ["1:work", "2:status stop", "3:bash zsh fish"])


if __name__ == "__main__":
    unittest.main()
