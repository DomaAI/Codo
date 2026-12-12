"""Codo działa tylko z kontem DomaAI (11.12.2026): bramka w terminalu i logowanie kodem z maila."""
import contextlib
import importlib.machinery
import importlib.util
import io
import json
import os
import sys
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

sys.path.insert(0, str(Path(__file__).resolve().parent))
import izolacja  # noqa: E402,F401

loader = importlib.machinery.SourceFileLoader(
    "codo_konto_wymagane", os.environ.get("CODO_FILE") or str(Path(__file__).resolve().parents[1] / "static/cli/doma")
)
spec = importlib.util.spec_from_loader(loader.name, loader)
cli = importlib.util.module_from_spec(spec)
loader.exec_module(cli)


class _NotTty(io.StringIO):
    def isatty(self):
        return False


class _Tty(io.StringIO):
    def isatty(self):
        return True


def run_main(*argv, stdin=None):
    out, err = io.StringIO(), io.StringIO()
    with patch.object(cli.sys, "argv", ["codo", *argv]), patch.object(cli.sys, "stdin", stdin or _NotTty()), \
            patch.object(cli, "_ensure_codo_command", return_value=False), patch.object(cli, "trust_workspace", return_value=True), \
            contextlib.redirect_stdout(out), contextlib.redirect_stderr(err):
        code = cli.main()
    return code, out.getvalue(), err.getvalue()


class Base(unittest.TestCase):
    def setUp(self):
        self.tmp = Path(tempfile.mkdtemp(prefix="codo-konto-"))
        files = {"CRED_FILE": "credentials.json", "DEVICE_FILE": "device.json", "ACCOUNT_FILE": "account.json",
                 "MADDLABS_FILE": "maddlabs.json"}
        self.patches = [patch.object(cli, k, self.tmp / v) for k, v in files.items()]
        self.patches.append(patch.object(cli, "agents_available", return_value=[]))
        for p in self.patches:
            p.start()

    def tearDown(self):
        for p in self.patches:
            p.stop()
        import shutil
        shutil.rmtree(self.tmp, ignore_errors=True)

    def konto(self, plan="free"):
        (self.tmp / "account.json").write_text(json.dumps({"email": "ala@example.com", "plan": plan}), encoding="utf-8")


class Bramka(Base):
    def test_bez_konta_praca_odmowiona_bez_terminala(self):
        with patch.object(cli, "print_mode", side_effect=AssertionError("bez konta nie wolno pracować")):
            code, out, err = run_main("-p", "zadanie")
        self.assertEqual(code, 1)
        self.assertIn("codo login", err)
        self.assertNotIn("codo login", out)   # stdout zostaje czysty dla skryptów i MCP

    def test_bez_konta_zespol_i_mcp_odmowione(self):
        with patch.object(cli, "cmd_team", side_effect=AssertionError), patch.object(cli, "mcp_server", side_effect=AssertionError):
            self.assertEqual(run_main("team", "run", "cel")[0], 1)
            code, out, _err = run_main("mcp")
            self.assertEqual(code, 1)
            self.assertEqual(out, "")

    def test_mcp_zespolu_bez_bramki(self):
        with patch.object(cli, "mcp_server", return_value=0) as srv:
            self.assertEqual(run_main("mcp", "--zespol", "/tmp/x", "--czlonek", "a")[0], 0)
        srv.assert_called_once()

    def test_komendy_bez_konta_dzialaja(self):
        for argv in (("version",), ("help",), ("status", "--json")):
            code, out, _err = run_main(*argv)
            self.assertEqual(code, 0, argv)
            self.assertTrue(out, argv)

    def test_konto_free_z_wlasnym_kluczem_przechodzi(self):
        self.konto()
        with patch.object(cli, "load_endpoint", return_value={"base_url": "http://x/v1"}), \
                patch.object(cli, "print_mode", return_value=0) as pm:
            code, _out, _err = run_main("-p", "zadanie")
        self.assertEqual(code, 0)
        pm.assert_called_once()

    def test_konto_free_bez_modeli_prosi_o_wybor(self):
        self.konto()
        with patch.object(cli, "load_endpoint", return_value=None), patch.object(cli, "print_mode", side_effect=AssertionError):
            code, out, _err = run_main("-p", "zadanie")
        self.assertEqual(code, 1)
        self.assertIn("codo login", out)

    def test_w_terminalu_bez_konta_prowadzi_przez_logowanie(self):
        def zaloguj():
            self.konto()
            return 0
        with patch.object(cli, "login_konto_domaai", side_effect=zaloguj) as lg, \
                patch.object(cli, "load_endpoint", return_value={"base_url": "http://x/v1"}), \
                patch.object(cli, "print_mode", return_value=0):
            code, _out, _err = run_main("-p", "zadanie", stdin=_Tty())
        self.assertEqual(code, 0)
        lg.assert_called_once()

    def test_wylogowanie_usuwa_konto(self):
        self.konto()
        self.assertTrue(cli.domaai_konto())
        with contextlib.redirect_stdout(io.StringIO()):
            cli.logout()
        self.assertFalse(cli.domaai_konto())


class MenuLogowania(Base):
    def test_inne_zrodlo_modeli_najpierw_wymaga_konta(self):
        with patch.object(cli, "login_konto_domaai", return_value=1) as lg, \
                patch.object(cli, "login_maddlabs_key", side_effect=AssertionError):
            self.assertEqual(cli.login_menu("api"), 1)
        lg.assert_called_once()

    def test_z_kontem_menu_idzie_dalej(self):
        self.konto()
        with patch.object(cli, "login_konto_domaai", side_effect=AssertionError), \
                patch.object(cli, "login_maddlabs_key", return_value=0):
            self.assertEqual(cli.login_menu("api"), 0)

    def test_login_email_to_logowanie_kodem(self):
        with patch.object(cli, "login_konto_domaai", return_value=0) as lg:
            self.assertEqual(cli.login_menu("email"), 0)
        lg.assert_called_once()


class LogowanieKodem(Base):
    def przebieg(self, odpowiedzi, wejscie):
        wyslane = []

        def app_account(msg):
            wyslane.append(msg)
            ev = odpowiedzi.pop(0)
            if ev.get("zapisz"):
                self.konto()
            cli._app_emit("account", **{k: v for k, v in ev.items() if k != "zapisz"})
        with patch.object(cli, "_app_account", side_effect=app_account), \
                patch("builtins.input", side_effect=list(wejscie)), contextlib.redirect_stdout(io.StringIO()) as out:
            code = cli.login_konto_domaai()
        return code, wyslane, out.getvalue()

    def test_nowe_konto(self):
        code, wyslane, _ = self.przebieg(
            [{"state": "sent"}, {"state": "new_account"}, {"state": "done", "name": "Ala", "zapisz": True}],
            ["Ala@Example.com", "123456", "Ala", "t"])
        self.assertEqual(code, 0)
        self.assertEqual([m["action"] for m in wyslane], ["send_code", "check_code", "finish"])
        self.assertEqual(wyslane[0]["email"], "ala@example.com")
        self.assertEqual(wyslane[1]["code"], "123456")
        self.assertTrue(wyslane[2]["accepted"])
        self.assertTrue(cli.domaai_konto())
        self.assertIsNone(cli._APP["out"])   # terminal nie zostawia podmienionego wyjścia okna

    def test_bez_zgod_nie_zaklada_konta(self):
        code, wyslane, _ = self.przebieg([{"state": "sent"}, {"state": "new_account"}],
                                         ["ala@example.com", "123456", "Ala", "n"])
        self.assertEqual(code, 1)
        self.assertNotIn("finish", [m["action"] for m in wyslane])

    def test_zly_kod_pyta_ponownie(self):
        code, wyslane, out = self.przebieg(
            [{"state": "sent"}, {"state": "failed", "code": "bad_code", "error": "Nieprawidłowy kod"},
             {"state": "done", "zapisz": True}],
            ["ala@example.com", "111111", "222222"])
        self.assertEqual(code, 0)
        self.assertEqual([m.get("code") for m in wyslane[1:]], ["111111", "222222"])
        self.assertIn("Nieprawidłowy kod", out)

    def test_plan_free_bez_parowania_to_dalej_konto(self):
        code, _w, out = self.przebieg(
            [{"state": "sent"}, {"state": "failed", "code": "plan_required", "signed_in": True,
                                 "required_plan": "base", "zapisz": True}],
            ["ala@example.com", "123456"])
        self.assertEqual(code, 0)
        self.assertIn("Base", out)

    def test_dwa_etapy_2fa(self):
        code, wyslane, _ = self.przebieg(
            [{"state": "sent"}, {"state": "totp"}, {"state": "done", "zapisz": True}],
            ["ala@example.com", "123456", "654321"])
        self.assertEqual(code, 0)
        self.assertEqual(wyslane[2]["totp"], "654321")

    def test_anulowanie(self):
        with patch.object(cli, "_app_account", side_effect=AssertionError), \
                patch("builtins.input", side_effect=EOFError), contextlib.redirect_stdout(io.StringIO()):
            self.assertEqual(cli.login_konto_domaai(), 1)


class Gospodarz(Base):
    def test_install_bez_konta_odmowiony(self):
        with patch.object(cli, "_host_service", side_effect=AssertionError):
            code, out, err = run_main("host", "install")
        self.assertEqual(code, 1)
        self.assertIn("codo login", err)

    def test_install_z_kontem(self):
        self.konto()
        with patch.object(cli, "_host_service", return_value="ok") as svc:
            code, _out, _err = run_main("host", "install")
        self.assertEqual(code, 0)
        svc.assert_called_once_with("install")

    def test_run_czeka_na_konto_zamiast_konczyc_usluge(self):
        stan = iter([False, False, False, True])
        with patch.object(cli, "domaai_konto", side_effect=lambda: next(stan)), \
                patch("time.sleep") as sleep, patch.object(cli.AgentHost, "run", return_value=0) as run, \
                contextlib.redirect_stderr(io.StringIO()) as err:
            self.assertEqual(cli.host_main(["run"]), 0)
        self.assertEqual(sleep.call_count, 2)
        run.assert_called_once()
        self.assertIn("codo login", err.getvalue())

    def test_run_z_kontem_rusza_od_razu(self):
        self.konto()
        with patch("time.sleep", side_effect=AssertionError), patch.object(cli.AgentHost, "run", return_value=0):
            self.assertEqual(cli.host_main(["run"]), 0)

    def test_status_mowi_ze_czeka_na_konto(self):
        stan = iter([False, False, True])
        sprawdzone = []

        def konto():
            v = next(stan)
            if not v and sprawdzone.append(1) is None and len(sprawdzone) == 2:   # pierwsze sprawdzenie jest przed znacznikiem
                self.assertTrue(cli._host_czeka_na_konto())
                with patch.object(cli, "_host_call", return_value=None):
                    code, out, _err = run_main("host", "status")
                self.assertEqual(code, 3)
                self.assertIn("codo login", out)
            return v

        with patch.object(cli, "domaai_konto", side_effect=konto), patch("time.sleep"), \
                patch.object(cli.AgentHost, "run", return_value=0), contextlib.redirect_stderr(io.StringIO()):
            self.assertEqual(cli.host_main(["run"]), 0)
        self.assertFalse(cli._host_czeka_na_konto())
        self.assertFalse((cli.HOST_DIR / "czeka-na-konto").exists())

    def test_status_bez_gospodarza(self):
        with patch.object(cli, "_host_call", return_value=None):
            code, out, _err = run_main("host", "status")
        self.assertEqual(code, 1)
        self.assertIn("codo host install", out)


if __name__ == "__main__":
    unittest.main()
