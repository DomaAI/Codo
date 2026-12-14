"""Offline tests for `codo model --json` (#81): the model list for scripts, no network, no questions."""
import contextlib
import importlib.machinery
import importlib.util
import io
import json
import os
import sys
import unittest
import urllib.error
from pathlib import Path
from unittest.mock import patch

sys.path.insert(0, str(Path(__file__).resolve().parent))
import izolacja  # noqa: E402,F401

loader = importlib.machinery.SourceFileLoader(
    "codo_model_json", os.environ.get("CODO_FILE") or str(Path(__file__).resolve().parents[1] / "codo")
)
spec = importlib.util.spec_from_loader(loader.name, loader)
cli = importlib.util.module_from_spec(spec)
loader.exec_module(cli)

MODELS = [("vendor-model-a", "Model A", "free"), ("vendor-model-b", "Model B", "pro"),
          ("agent:codex", "Codex", "free")]


def run_main(*argv):
    out = io.StringIO()
    with patch.object(cli.sys, "argv", ["codo", *argv]), contextlib.redirect_stdout(out):
        code = cli.main()
    return code, out.getvalue()


def no_questions(*_a, **_k):
    raise AssertionError("codo model --json must never ask anything")


class ModelJson(unittest.TestCase):
    def setUp(self):
        # A terminal on both ends: --json still must not open the picker or read stdin.
        for name, value in (("_tty", lambda: True), ("_choose_model", no_questions), ("input", no_questions),
                            ("save_settings", no_questions)):
            p = patch.object(cli, name, value, create=True)
            p.start()
            self.addCleanup(p.stop)

    def test_one_object_with_models_default_and_chosen(self):
        with patch.object(cli, "fetch_models", return_value=(MODELS, "vendor-model-a")), \
                patch.object(cli, "provider", return_value="domaai"), \
                patch.object(cli, "load_settings", return_value={"model": "vendor-model-b", "api_key": "sk-test-secret"}):
            code, out = run_main("model", "--json")
        self.assertEqual(code, 0)
        self.assertEqual(json.loads(out), {
            "models": [{"id": "vendor-model-a", "label": "Model A"},
                       {"id": "vendor-model-b", "label": "Model B"},
                       {"id": "agent:codex", "label": "Codex"}],
            "default": "vendor-model-a",
            "chosen": "vendor-model-b",
        })
        self.assertEqual(len(out.strip().splitlines()), 1)
        self.assertNotIn("sk-test-secret", out)

    def test_chosen_is_null_without_a_saved_model(self):
        with patch.object(cli, "fetch_models", return_value=(MODELS, "vendor-model-a")), \
                patch.object(cli, "provider", return_value="domaai"), \
                patch.object(cli, "load_settings", return_value={}):
            code, out = run_main("model", "--json")
        self.assertEqual(code, 0)
        data = json.loads(out)
        self.assertIsNone(data["chosen"])
        self.assertEqual(data["default"], "vendor-model-a")

    def test_chosen_uses_the_key_of_the_current_provider(self):
        st = {"model": "vendor-model-a", "model_endpoint": "@moje/llama3"}
        with patch.object(cli, "fetch_models", return_value=([("@moje/llama3", "llama3", "free")], "@moje/llama3")), \
                patch.object(cli, "provider", return_value="endpoint"), \
                patch.object(cli, "load_settings", return_value=st):
            code, out = run_main("model", "--json")
        self.assertEqual(code, 0)
        self.assertEqual(json.loads(out)["chosen"], "@moje/llama3")

    def test_network_error_is_json_on_stdout_and_exit_1(self):
        with patch.object(cli, "fetch_models", side_effect=urllib.error.URLError("offline")):
            code, out = run_main("model", "--json")
        self.assertEqual(code, 1)
        data = json.loads(out)
        self.assertEqual(list(data), ["error"])
        self.assertTrue(data["error"])
        self.assertNotIn("offline", out)  # a fixed message, never the raw error text
        self.assertNotIn("\x1b[", data["error"])

    def test_account_error_is_json_and_secrets_are_masked(self):
        err = cli.ApiError(401, "Bearer abcdefghijklmnopqrstuvwxyz0123 api_key=sk-live-abcdefghijklmnop")
        with patch.object(cli, "fetch_models", side_effect=err):
            code, out = run_main("model", "--json")
        self.assertEqual(code, 1)
        data = json.loads(out)
        self.assertIn("error", data)
        self.assertEqual(data["status"], 401)
        self.assertIn("codo login", data["error"])
        self.assertNotIn("abcdefghijklmnopqrstuvwxyz0123", out)
        self.assertNotIn("sk-live-abcdefghijklmnop", out)

    def test_empty_list_is_an_error(self):
        with patch.object(cli, "fetch_models", return_value=([], None)):
            code, out = run_main("model", "--json")
        self.assertEqual(code, 1)
        self.assertEqual(list(json.loads(out)), ["error"])

    def test_model_id_still_saves_the_choice(self):
        with patch.object(cli, "cmd_model", return_value=0) as cmd_model:
            code, _ = run_main("model", "vendor-model-b")
        self.assertEqual(code, 0)
        cmd_model.assert_called_once_with("vendor-model-b")

    def test_completion_offers_json_after_model(self):
        self.assertIn("--json", cli._COMPLETION_SUBS["model"])
        self.assertIn('model) _codo_values model; COMPREPLY+=($(compgen -W "--json"', cli.completion_script("bash"))
        self.assertIn("compadd -- --json", cli.completion_script("zsh"))
        self.assertIn("__fish_seen_subcommand_from model; and test (count (commandline -opc)) -eq 2' -l json",
                      cli.completion_script("fish"))
        self.assertIn("'model' = @('--json')", cli.completion_script("powershell"))
        nu = cli.completion_script("nu").split('extern "codo model" [', 1)[1].split("\n]", 1)[0]
        self.assertIn('value?: string@"nu-complete codo model"', nu)
        self.assertIn("\n    --json", nu)


if __name__ == "__main__":
    unittest.main()
