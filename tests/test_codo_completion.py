"""Podpowiedzi Tab w powłoce: codo completion bash|zsh|fish|powershell (issue #5, #21) i wartości z
`codo __complete` (issue #24). Offline, bez backendu i bez modeli."""
import json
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
import sys as _sys  # noqa: E402
_sys.path.insert(0, str(Path(__file__).resolve().parent))
import izolacja  # noqa: E402,F401  pusty HOME i DOMA_CONFIG_DIR przed załadowaniem codo (#60)
from unittest.mock import patch

os.environ["DOMA_CONFIG_DIR"] = tempfile.mkdtemp(prefix="codo-test-cfg-")
os.environ["DOMA_API_URL"] = "http://127.0.0.1:9"
os.environ["DOMA_NO_SYNC"] = "1"
loader = importlib.machinery.SourceFileLoader(
    "codo_completion", str(Path(os.environ.get("CODO_FILE") or Path(__file__).resolve().parents[1] / "static/cli/doma")))
spec = importlib.util.spec_from_loader(loader.name, loader)
cli = importlib.util.module_from_spec(spec)
loader.exec_module(cli)

SHELLS = ("bash", "zsh", "fish", "powershell", "nu")
CODO_FILE = Path(loader.path)


def write_models_cache(ids):
    cli.CONFIG_DIR.mkdir(parents=True, exist_ok=True)
    (cli.CONFIG_DIR / "modele-cache.json").write_text(
        json.dumps({"domaai": {"models": [{"id": i} for i in ids]}}), encoding="utf-8")


def shell_env(folder: Path) -> dict:
    """PATH z atrapą codo i ten sam katalog ustawień co ten moduł (inne testy w procesie mogą zmienić env)."""
    return {**os.environ, "PATH": f"{folder}{os.pathsep}{os.environ.get('PATH', '')}",
            "DOMA_CONFIG_DIR": str(cli.CONFIG_DIR)}


def fake_codo(folder: Path) -> None:
    """`codo` w PATH dla powłok: uruchamia testowany plik tym samym Pythonem."""
    if sys.platform == "win32":
        (folder / "codo.cmd").write_text(f'@"{sys.executable}" "{CODO_FILE}" %*\r\n', encoding="utf-8")
    else:
        (folder / "codo").write_text(f'#!/bin/sh\nexec "{sys.executable}" "{CODO_FILE}" "$@"\n', encoding="utf-8")
        (folder / "codo").chmod(0o755)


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
        self.assertIsNone(cli.completion_script("tcsh"))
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
            self.assertIn("bash|zsh|fish|powershell|nu", err)

    def test_nu_script_defines_externs_and_dynamic_completers(self):
        script = cli.completion_script("nu")

        self.assertIn('extern "codo"', script)
        for kind in ("model", "skills", "agents"):
            self.assertIn(f"__complete {kind}", script)
        for command, subs in cli._COMPLETION_SUBS.items():
            self.assertIn(f'extern "codo {command}"', script)
            for sub in subs:
                if sub.startswith("--"):
                    signature = script.split(f'extern "codo {command}" [', 1)[1].split("\n]", 1)[0]
                    self.assertIn(f"\n    {sub}", signature)
                else:
                    self.assertIn(f'"{sub}"', script)
        for kind in cli._COMPLETION_DYNAMIC.values():
            self.assertIn(kind, script)

    def test_json_options_are_in_generated_completions(self):
        commands = ("agents", "doctor", "version")
        for shell, fragments in {
            "bash": ("{cmd}) COMPREPLY=",),
            "zsh": ("{cmd}) compadd --",),
            "fish": ("__fish_seen_subcommand_from {cmd};", "-l json"),
            "powershell": ("'{cmd}' = @(", "'--json'"),
        }.items():
            script = cli.completion_script(shell)
            for command in commands:
                with self.subTest(shell=shell, command=command):
                    self.assertTrue(any(
                        all(f.format(cmd=command) in line for f in fragments) and
                        ("--json" in line or shell == "fish")
                        for line in script.splitlines()
                    ))
        script = cli.completion_script("nu")
        for command in commands:
            with self.subTest(shell="nu", command=command):
                self.assertIn(f'extern "codo {command}" [', script)
                signature = script.split(f'extern "codo {command}" [', 1)[1].split("\n]", 1)[0]
                self.assertIn("\n    --json", signature)
                self.assertEqual("subcommand?" in signature, command == "agents")

    def test_help_lists_json_options_in_both_languages(self):
        with tempfile.TemporaryDirectory() as tmp:
            for language, agents in (("pl", "agenci"), ("en", "agents")):
                with self.subTest(language=language):
                    env = {**os.environ, "CODO_LANG": language, "DOMA_CONFIG_DIR": tmp}
                    result = subprocess.run([sys.executable, str(CODO_FILE), "help"],
                                            text=True, capture_output=True, env=env, timeout=20)
                    self.assertEqual(result.returncode, 0, result.stderr)
                    for command in (agents, "doctor", "version"):
                        self.assertIn(f"codo {command} [--json]", result.stdout)

    def test_every_dynamic_position_is_a_real_subcommand(self):
        for key, kind in cli._COMPLETION_DYNAMIC.items():
            self.assertIn(key[0], dict(cli._COMPLETION_CMDS))
            if len(key) == 2:
                self.assertIn(key[1], cli._COMPLETION_SUBS[key[0]])
            self.assertIn(kind, ("model", "skills", "agents"))

    def test_powershell_quotes_and_names(self):
        script = cli.completion_script("powershell")
        self.assertIn("Register-ArgumentCompleter -Native -CommandName codo, domaai, doma", script)
        self.assertIn("__complete", script)
        self.assertEqual(script.count("{"), script.count("}"))


class CompleteValues(unittest.TestCase):
    def tearDown(self):
        (cli.CONFIG_DIR / "modele-cache.json").unlink(missing_ok=True)

    def test_models_from_cache_and_accounts_without_network(self):
        write_models_cache(["vendor:model-a", "lopus", "lopus", "with space"])
        with patch.object(cli, "endpoint_accounts", return_value={"moje": {"model": "llama3"}}), \
                patch.object(cli, "agents_available", return_value=[("claude", "/x/claude")]), \
                patch.object(cli, "api_call", side_effect=AssertionError("network")):
            values = cli.completion_values("model")
        self.assertEqual(values, ["vendor:model-a", "lopus", "@moje/llama3", "agent:claude"])

    def test_skills_and_agents(self):
        with patch.object(cli, "own_skills_list", return_value=[{"name": "recenzja"}]), \
                patch.object(cli, "skills_list", return_value=[{"id": "pakiet/pdf"}]):
            self.assertEqual(cli.completion_values("skills"), ["recenzja", "pakiet/pdf"])
        self.assertTrue(set(cli.completion_values("agents")) <= set(cli._AGENTS))

    def test_errors_and_unknown_kinds_print_nothing(self):
        with patch.object(cli, "_models_cache_get", side_effect=RuntimeError("broken")):
            self.assertEqual(cli.completion_values("model"), [])
        for argv in (("__complete",), ("__complete", "nothing")):
            code, out, err = run_main(*argv)
            self.assertEqual((code, out, err), (0, "", ""))

    def test_main_prints_one_value_per_line(self):
        write_models_cache(["m-1", "m-2"])
        with patch.object(cli, "agents_available", return_value=[]), patch.object(cli, "endpoint_accounts", return_value={}):
            code, out, err = run_main("__complete", "model")
        self.assertEqual((code, out, err), (0, "m-1\nm-2\n", ""))


@unittest.skipUnless(shutil.which("pwsh"), "pwsh not installed")
class RealPowerShell(unittest.TestCase):
    def test_script_parses_and_completes(self):
        tmp = Path(tempfile.mkdtemp(prefix="codo-pwsh-"))
        fake_codo(tmp)
        write_models_cache(["vendor-model-a"])
        (tmp / "c.ps1").write_text(cli.completion_script("powershell") + "\n" + (
            "function show($line) { (TabExpansion2 -inputScript $line -cursorColumn $line.Length).CompletionMatches |"
            " ForEach-Object { $_.CompletionText } | Join-String -Separator ' ' }\n"
            "'1:' + (show 'codo comp')\n"
            "'2:' + (show 'codo completion p')\n"
            "'3:' + (show 'doma work s')\n"
            "'4:' + (show 'codo model vendor')\n"), encoding="utf-8")
        env = shell_env(tmp)
        res = subprocess.run(["pwsh", "-NoProfile", "-NonInteractive", "-File", str(tmp / "c.ps1")],
                             text=True, capture_output=True, env=env, timeout=120)
        self.assertEqual(res.returncode, 0, res.stderr)
        self.assertEqual(res.stdout.splitlines(),
                         ["1:company completion", "2:powershell", "3:status stop", "4:vendor-model-a"], res.stderr)


@unittest.skipUnless(shutil.which("nu"), "nu not installed")
class RealNushell(unittest.TestCase):
    """Prawdziwy Nushell: skrypt się wczytuje, a --ide-complete podaje to, co pokazałby Tab."""

    def complete(self, tmp: Path, script: str, line: str) -> list:
        f = tmp / "q.nu"
        f.write_text(script + line, encoding="utf-8")
        res = subprocess.run(["nu", "-n", "--ide-complete", str(len((script + line).encode("utf-8"))), str(f)],
                             text=True, capture_output=True, env=shell_env(tmp), timeout=120)
        self.assertEqual(res.returncode, 0, res.stderr)
        items = json.loads(res.stdout).get("completions") or []
        return sorted(i.get("label") if isinstance(i, dict) else i for i in items)

    def test_script_loads_and_completes(self):
        tmp = Path(tempfile.mkdtemp(prefix="codo-nu-"))
        fake_codo(tmp)
        write_models_cache(["vendor-model-a"])
        script = cli.completion_script("nu")
        self.assertIn("model", self.complete(tmp, script, "codo mod"))
        self.assertEqual(self.complete(tmp, script, "codo completion "), ["bash", "fish", "nu", "powershell", "zsh"])
        self.assertEqual(self.complete(tmp, script, "codo work "), ["add", "log", "status", "stop"])
        self.assertIn("vendor-model-a", self.complete(tmp, script, "codo model "))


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
            'COMP_WORDS=(doma completion ""); COMP_CWORD=2; _codo; echo "3:${COMPREPLY[*]}"\n'
            'COMP_WORDS=(codo agents --j); COMP_CWORD=2; _codo; echo "4:${COMPREPLY[*]}"\n'
            'COMP_WORDS=(codo doctor --j); COMP_CWORD=2; _codo; echo "5:${COMPREPLY[*]}"\n')
        res = subprocess.run(["bash", "--norc", "--noprofile"], input=probe, text=True, capture_output=True)
        self.assertEqual(res.returncode, 0, res.stderr)
        self.assertEqual(res.stdout.splitlines(), ["1:work", "2:status stop", "3:bash zsh fish powershell nu",
                          "4:--json", "5:--json"])

    def test_bash_asks_codo_for_models_and_skills(self):
        if not shutil.which("bash"):
            self.skipTest("bash not installed")
        tmp = Path(tempfile.mkdtemp(prefix="codo-bash-"))
        fake_codo(tmp)
        write_models_cache(["vendor-model-a", "other"])
        probe = cli.completion_script("bash") + (
            'COMP_WORDS=(codo model ven); COMP_CWORD=2; _codo; echo "1:${COMPREPLY[*]}"\n'
            'COMP_WORDS=(codo agents acp cl); COMP_CWORD=3; _codo; echo "2:${COMPREPLY[*]}"\n'
            'COMP_WORDS=(codo model x y); COMP_CWORD=3; _codo; echo "3:${COMPREPLY[*]}"\n')
        env = shell_env(tmp)
        res = subprocess.run(["bash", "--norc", "--noprofile"], input=probe, text=True, capture_output=True, env=env)
        self.assertEqual(res.returncode, 0, res.stderr)
        self.assertEqual(res.stdout.splitlines(), ["1:vendor-model-a", "2:claude", "3:"])

    def test_bash_completion_keeps_colons_in_model_ids(self):
        """With bash-completion loaded, agent:claude is one word, not agent : claude."""
        lib = next((p for p in ("/usr/share/bash-completion/bash_completion",
                                "/opt/homebrew/share/bash-completion/bash_completion") if os.path.exists(p)), None)
        if not lib or not shutil.which("bash"):
            self.skipTest("bash-completion not installed")
        tmp = Path(tempfile.mkdtemp(prefix="codo-bashc-"))
        fake_codo(tmp)
        write_models_cache(["vendor:model-a", "vendor:model-b", "other"])
        probe = f"source {lib}\n" + cli.completion_script("bash") + (
            'COMP_LINE="codo model vendor:model-a"; COMP_POINT=${#COMP_LINE}\n'
            'COMP_WORDS=(codo model vendor : model-a); COMP_CWORD=4; _codo; echo "1:${COMPREPLY[*]}"\n')
        env = shell_env(tmp)
        res = subprocess.run(["bash", "--norc", "--noprofile"], input=probe, text=True, capture_output=True, env=env)
        self.assertEqual(res.returncode, 0, res.stderr)
        self.assertEqual(res.stdout.splitlines(), ["1:model-a"])


if __name__ == "__main__":
    unittest.main()
