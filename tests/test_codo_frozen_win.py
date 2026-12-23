"""Codo jako pojedynczy plik (PyInstaller, codo-windows-x64.exe) i dwuklik na Windows (26.11.2026).
Offline, bez backendu i bez modeli."""
import importlib.machinery
import importlib.util
import os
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
os.environ.setdefault("CODO_LANG", "pl")
loader = importlib.machinery.SourceFileLoader(
    "codo_frozen_win", str(Path(os.environ.get("CODO_FILE") or Path(__file__).resolve().parents[1] / "static/cli/doma")))
spec = importlib.util.spec_from_loader(loader.name, loader)
cli = importlib.util.module_from_spec(spec)
loader.exec_module(cli)


class Frozen(unittest.TestCase):
    def test_frozen_exe_restarts_itself_without_script(self):
        with patch.object(cli, "FROZEN", True), patch.object(sys, "executable", "C:\\Codo\\codo.exe"):
            self.assertEqual(cli._self_cmd("C:\\tmp\\_MEI\\codo_main.py"), ["C:\\Codo\\codo.exe"])
            self.assertEqual(cli._self_cmd(), ["C:\\Codo\\codo.exe"])

    def test_script_restarts_with_python_and_script(self):
        with patch.object(cli, "FROZEN", False):
            self.assertEqual(cli._self_cmd("/x/codo"), [sys.executable, "/x/codo"])

    def test_python_for_foreign_code_is_not_the_exe(self):
        with patch.object(cli, "FROZEN", True), patch.object(sys, "executable", "/opt/codo/codo-linux-x64"):
            self.assertNotEqual(cli._python_cmd(), "/opt/codo/codo-linux-x64")
        with patch.object(cli, "FROZEN", False):
            self.assertEqual(cli._python_cmd(), sys.executable)

    def test_double_click_only_on_windows(self):
        with patch.object(cli, "IS_WIN", False):
            self.assertFalse(cli._win_own_console())


class OdlaczoneCodo(unittest.TestCase):
    """23.12.2026: Codo, które przeżywa swojego rodzica, dostaje własny katalog bibliotek (PyInstaller _MEI)."""

    def test_srodowisko_z_wlasnym_katalogiem_tylko_w_pojedynczym_pliku(self):
        with patch.dict(os.environ):
            os.environ.pop("PYINSTALLER_RESET_ENVIRONMENT", None)
            with patch.object(cli, "FROZEN", True):
                env = cli._env_nowego_codo(CODO_OKNO="1")
            self.assertEqual((env["PYINSTALLER_RESET_ENVIRONMENT"], env["CODO_OKNO"]), ("1", "1"))
            with patch.object(cli, "FROZEN", False):
                self.assertNotIn("PYINSTALLER_RESET_ENVIRONMENT", cli._env_nowego_codo())

    def test_okno_bez_konsoli_nie_dzieli_katalogu_z_konsola(self):
        with patch.object(cli, "FROZEN", True), patch.object(cli.subprocess, "Popen") as popen:
            self.assertTrue(cli._win_relaunch_bez_konsoli())
        self.assertEqual(popen.call_args.kwargs["env"]["PYINSTALLER_RESET_ENVIRONMENT"], "1")

    def test_restart_po_starej_wersji_wstaje_raz_jeszcze(self):
        argv = ["codo.exe", "ui", "--no-browser", "--port", "5000"]
        with patch.object(cli, "FROZEN", True), patch.object(sys, "argv", argv), \
                patch.dict(os.environ, {"CODO_UI_RESTART": "1", "CODO_UI_TOKEN": "t"}), \
                patch.object(cli.subprocess, "Popen") as popen:
            os.environ.pop("CODO_UI_CZYSTE", None)
            self.assertTrue(cli._restart_po_starej_wersji())
            env = popen.call_args.kwargs["env"]
            self.assertEqual(popen.call_args.args[0][1:], argv[1:])
            self.assertEqual((env["CODO_UI_TOKEN"], env["CODO_UI_RESTART"], env["PYINSTALLER_RESET_ENVIRONMENT"]),
                             ("t", "1", "1"))
            os.environ["CODO_UI_CZYSTE"] = env["CODO_UI_CZYSTE"]   # drugi start: już z własnym katalogiem
            self.assertFalse(cli._restart_po_starej_wersji())
            self.assertEqual(popen.call_count, 1)


class PodmianaPliku(unittest.TestCase):
    """23.12.2026: aktualizacja podmienia .exe działającego Codo."""

    def test_moduly_z_pamieci_po_podmianie(self):
        import types
        d = Path(tempfile.mkdtemp())
        exe = d / "codo.exe"
        exe.write_bytes(b"stara")
        inny = d / "inny"
        inny.write_bytes(b"inny")
        arch = types.ModuleType("pyimod01_archive")
        imp = types.ModuleType("pyimod02_importers")
        imp.pyz_archive = types.SimpleNamespace(_filename=str(exe))
        with patch.object(cli, "FROZEN", True), \
                patch.dict(sys.modules, {"pyimod01_archive": arch, "pyimod02_importers": imp}):
            cli._archiwum_w_pamieci()
        exe.write_bytes(b"nowa!")
        self.assertEqual(arch.open(str(exe), "rb").read(), b"stara")
        with arch.open(str(inny), "rb") as f:
            self.assertEqual(f.read(), b"inny")

    def test_okno_nie_podmienia_pliku_drugim_watkiem(self):
        with patch.object(cli, "_auto_update_allowed", return_value=True), \
                patch.object(cli, "update_hint", return_value="99.0.0") as hint:
            cli.auto_update_start(w_tle=False)
        hint.assert_not_called()

    def test_znacznik_zmienia_sie_po_podmianie(self):
        exe = Path(tempfile.mkdtemp()) / "codo.exe"
        exe.write_bytes(b"stara")
        with patch.object(cli, "FROZEN", True), patch.object(cli, "_update_target", return_value=exe):
            przed = cli._stan_pliku_codo()
            exe.write_bytes(b"nowa wersja")
            self.assertNotEqual(przed, cli._stan_pliku_codo())
            exe.unlink()
            self.assertIsNone(cli._stan_pliku_codo())


class OknoAplikacji(unittest.TestCase):
    def test_okno_z_osobnym_profilem(self):
        cmd = cli._app_window_cmd("C:\\Edge\\msedge.exe", "http://127.0.0.1:5000/?t=x")
        self.assertEqual(cmd[0], "C:\\Edge\\msedge.exe")
        self.assertIn("--app=http://127.0.0.1:5000/?t=x", cmd)
        self.assertTrue(any(a.startswith("--user-data-dir=") and "okno" in a for a in cmd))

    def test_mac_i_wymuszona_karta_bez_okna(self):
        with patch.object(cli, "IS_WIN", False), patch.object(cli.sys, "platform", "darwin"):
            self.assertIsNone(cli._app_window_browser())
        with patch.dict(os.environ, {"CODO_UI_TAB": "1"}):
            self.assertIsNone(cli._app_window_browser())
        with patch.object(cli, "_app_window_browser", return_value=None):
            self.assertFalse(cli._open_app_window("http://127.0.0.1:1/"))

    def test_teksty_okna_po_angielsku(self):
        with patch.object(cli, "ui_lang", return_value="en"):
            self.assertTrue(cli._L("Folder projektów: {0}").startswith("Projects"))


class Kompilacja(unittest.TestCase):
    def test_brak_ostrzezen_skladni(self):
        # 0.29.1: "napis" (f"...") bez + robił z napisu wywołanie i `codo link` padał na Windows
        import warnings
        src = Path(loader.path).read_text(encoding="utf-8")
        with warnings.catch_warnings():
            warnings.simplefilter("error", SyntaxWarning)
            compile(src, "doma", "exec")


if __name__ == "__main__":
    unittest.main()
