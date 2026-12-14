"""Offline tests for `codo accounts --json` (#79): connected API accounts for scripts, never the keys."""
import contextlib
import importlib.machinery
import importlib.util
import io
import json
import os
import shutil
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

sys.path.insert(0, str(Path(__file__).resolve().parent))
import izolacja  # noqa: E402,F401

CODO = os.environ.get("CODO_FILE") or str(Path(__file__).resolve().parents[1] / "codo")
loader = importlib.machinery.SourceFileLoader("codo_accounts_json", CODO)
spec = importlib.util.spec_from_loader(loader.name, loader)
cli = importlib.util.module_from_spec(spec)
loader.exec_module(cli)

XAI_KEY = "xai-Q7zP9wXk2mN4vB8rTj5H"
OPENAI_KEY = "sk-proj-Lm3Yc8Rd1Wq6Zs0Fg"
ACCOUNTS = {
    "konta": {
        "xai": {"base_url": "https://api.x.ai/v1", "api_key": XAI_KEY, "name": "xAI", "model": "grok-4"},
        "openai": {"base_url": "https://api.openai.com/v1", "api_key": OPENAI_KEY, "name": "OpenAI",
                   "model": "gpt-5", "max_tokens": 4096},
        "ollama": {"base_url": "http://127.0.0.1:11434/v1", "api_key": "", "name": "Ollama", "model": "llama3"},
    },
    "aktywne": "openai",
}


def run_main(*argv):
    out = io.StringIO()
    with patch.object(cli.sys, "argv", ["codo", *argv]), contextlib.redirect_stdout(out):
        code = cli.main()
    return code, out.getvalue()


class AccountsJson(unittest.TestCase):
    def setUp(self):
        # Własny pusty folder konfiguracji na każdy test, jak DOMA_CONFIG_DIR.
        self.config = Path(tempfile.mkdtemp(prefix="codo-accounts-json-")).resolve()
        self.patches = [
            patch.object(cli, "CONFIG_DIR", self.config),
            patch.object(cli, "ENDPOINTS_FILE", self.config / "konta.json"),
            patch.object(cli, "SETTINGS_FILE", self.config / "settings.json"),
            patch.object(cli, "_ensure_codo_command", side_effect=AssertionError("accounts JSON should be read-only")),
        ]
        for p in self.patches:
            p.start()
        os.environ.pop("CODO_PROVIDER", None)

    def tearDown(self):
        for p in self.patches:
            p.stop()
        shutil.rmtree(self.config, ignore_errors=True)

    def _write(self, accounts=ACCOUNTS, provider="endpoint"):
        (self.config / "konta.json").write_text(json.dumps(accounts), encoding="utf-8")
        (self.config / "settings.json").write_text(json.dumps({"provider": provider}), encoding="utf-8")

    def assertNoKey(self, out):
        for key in (XAI_KEY, OPENAI_KEY):
            for i in range(len(key) - 3):
                self.assertNotIn(key[i:i + 4], out, f"part of an API key leaked: {key[i:i + 4]!r}")

    def test_empty_array_without_accounts(self):
        code, out = run_main("accounts", "--json")
        self.assertEqual(code, 0)
        self.assertEqual(json.loads(out), [])

    def test_accounts_with_active_and_no_keys(self):
        self._write()
        code, out = run_main("accounts", "--json")
        self.assertEqual(code, 0)
        self.assertEqual(json.loads(out), [
            {"id": "xai", "name": "xAI", "model": "grok-4", "base_url": "https://api.x.ai/v1",
             "active": False, "has_key": True},
            {"id": "openai", "name": "OpenAI", "model": "gpt-5", "base_url": "https://api.openai.com/v1",
             "active": True, "has_key": True},
            {"id": "ollama", "name": "Ollama", "model": "llama3", "base_url": "http://127.0.0.1:11434/v1",
             "active": False, "has_key": False},
        ])
        self.assertNoKey(out)
        self.assertNotIn("api_key", out)
        self.assertNotIn("max_tokens", out)

    def test_nothing_active_when_provider_is_not_endpoint(self):
        self._write(provider="domaai")
        code, out = run_main("accounts", "--json")
        self.assertEqual(code, 0)
        self.assertEqual([a["active"] for a in json.loads(out)], [False, False, False])
        self.assertNoKey(out)

    def test_polish_alias(self):
        self._write()
        code, out = run_main("konta", "--json")
        self.assertEqual(code, 0)
        self.assertEqual([a["id"] for a in json.loads(out)], ["xai", "openai", "ollama"])
        self.assertNoKey(out)

    def test_plain_accounts_keeps_the_text_list(self):
        with patch.object(cli, "_ensure_codo_command", return_value=False), \
                patch.object(cli, "cmd_accounts", return_value=0) as text, \
                patch.object(cli, "cmd_accounts_json", side_effect=AssertionError("JSON without --json")):
            code, _out = run_main("accounts")
        self.assertEqual(code, 0)
        text.assert_called_once_with("")

    def test_subcommands_are_not_sent_to_json(self):
        with patch.object(cli, "_ensure_codo_command", return_value=False), \
                patch.object(cli, "cmd_accounts", return_value=0) as text, \
                patch.object(cli, "cmd_accounts_json", side_effect=AssertionError("use is not a listing")):
            code, _out = run_main("accounts", "use", "xai")
        self.assertEqual(code, 0)
        text.assert_called_once_with("use xai")

    def test_completion_offers_subcommands_and_json(self):
        self.assertEqual(cli._COMPLETION_SUBS["accounts"], ("add", "remove", "use", "--json"))
        self.assertIn('accounts) COMPREPLY=($(compgen -W "add remove use --json"', cli.completion_script("bash"))
        self.assertIn("accounts) compadd -- add remove use --json", cli.completion_script("zsh"))
        fish = cli.completion_script("fish")
        self.assertIn("__fish_seen_subcommand_from accounts; and test (count (commandline -opc)) -eq 2' -a 'add remove use'",
                      fish)
        self.assertIn("__fish_seen_subcommand_from accounts; and test (count (commandline -opc)) -eq 2' -l json", fish)
        self.assertIn("'accounts' = @('add', 'remove', 'use', '--json')", cli.completion_script("powershell"))
        nu = cli.completion_script("nu")
        signature = nu.split('extern "codo accounts" [', 1)[1].split("\n]", 1)[0]
        self.assertIn('subcommand?: string@"nu-complete codo subs accounts"', signature)
        self.assertIn("\n    --json", signature)


class AccountsJsonProcess(unittest.TestCase):
    """The real command in a fresh DOMA_CONFIG_DIR: only JSON on stdout, no key anywhere."""

    def test_command_line(self):
        root = Path(tempfile.mkdtemp(prefix="codo-accounts-proc-")).resolve()
        self.addCleanup(shutil.rmtree, root, True)
        config = root / "home" / ".config" / "doma"
        config.mkdir(parents=True)
        (config / "konta.json").write_text(json.dumps(ACCOUNTS), encoding="utf-8")
        (config / "settings.json").write_text(json.dumps({"provider": "endpoint"}), encoding="utf-8")
        env = {**os.environ, "HOME": str(root / "home"), "DOMA_CONFIG_DIR": str(config), "CODO_LANG": "en"}
        env.pop("CODO_PROVIDER", None)
        proc = subprocess.run([sys.executable, CODO, "accounts", "--json"], env=env, cwd=str(root),
                              stdin=subprocess.DEVNULL, capture_output=True, text=True, timeout=60)
        self.assertEqual(proc.returncode, 0, proc.stderr)
        data = json.loads(proc.stdout)
        self.assertEqual([(a["id"], a["active"], a["has_key"]) for a in data],
                         [("xai", False, True), ("openai", True, True), ("ollama", False, False)])
        for key in (XAI_KEY, OPENAI_KEY):
            for i in range(len(key) - 3):
                self.assertNotIn(key[i:i + 4], proc.stdout + proc.stderr)


if __name__ == "__main__":
    unittest.main()
