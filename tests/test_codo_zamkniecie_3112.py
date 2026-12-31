"""0.39.4: powód zamknięcia codo ui, nohup, przeglądarka, która się nie otwiera, błędy JS i wyniki narzędzi po angielsku."""
import importlib.machinery
import importlib.util
import os
import re
import shutil
import signal
import subprocess
import sys
import tempfile
import time
import unittest
import urllib.request
from pathlib import Path
from unittest.mock import patch

sys.path.insert(0, str(Path(__file__).resolve().parent))
import izolacja  # noqa: E402,F401

PLIK = os.path.abspath(os.environ.get("CODO_FILE") or Path(__file__).resolve().parents[1] / "static/cli/doma")
loader = importlib.machinery.SourceFileLoader("codo_zamkniecie_3112", PLIK)
spec = importlib.util.spec_from_loader(loader.name, loader)
cli = importlib.util.module_from_spec(spec)
loader.exec_module(cli)


@unittest.skipIf(os.name == "nt", "sygnały POSIX")
class Zamkniecie(unittest.TestCase):
    def setUp(self):
        self.dir = Path(tempfile.mkdtemp())
        self.addCleanup(shutil.rmtree, self.dir, ignore_errors=True)

    def start(self, *args, przed=(), **env):
        self.log = self.dir / "log.txt"
        e = {**os.environ, "HOME": str(self.dir), "DOMA_CONFIG_DIR": str(self.dir / "cfg"), "CODO_LANG": "en",
             "CODO_NO_UPDATE": "1", **env}
        with open(self.log, "wb") as out:
            p = subprocess.Popen([*przed, sys.executable, PLIK, "ui", *args], cwd=self.dir, env=e,
                                 stdin=subprocess.DEVNULL, stdout=out, stderr=out, start_new_session=True,
                                 # CI bywa uruchomione przez nohup, a ignorowanie SIGHUP przechodzi na potomne procesy
                                 preexec_fn=lambda: signal.signal(signal.SIGHUP, signal.SIG_DFL))
        self.addCleanup(self.dobij, p)
        self.czekaj(p, "http://")
        time.sleep(1)     # obsługa sygnałów staje tuż po wydrukowaniu adresu
        return p

    @staticmethod
    def dobij(p):
        if p.poll() is None:
            p.kill()
        p.wait(10)

    def czekaj(self, p, tekst, ile=30):
        koniec = time.time() + ile
        while time.time() < koniec and tekst not in self.tekst():
            self.assertIsNone(p.poll(), self.tekst())
            time.sleep(0.1)
        self.assertIn(tekst, self.tekst())

    def tekst(self):
        return re.sub(r"\x1b\[[0-9;]*m", "", self.log.read_text(encoding="utf-8"))

    def test_sygnal_mowi_dlaczego(self):
        for sig, slowo in ((signal.SIGHUP, "(SIGHUP)"), (signal.SIGTERM, "received SIGTERM")):
            p = self.start("--no-browser")
            p.send_signal(sig)
            self.assertEqual(p.wait(20), 0)
            self.assertIn("Codo in the browser closed: ", self.tekst())
            self.assertIn(slowo, self.tekst())
            self.assertIn("No browser had connected yet", self.tekst())
            self.assertNotIn("Traceback", self.tekst())

    def test_nohup_przezywa_koniec_powloki(self):
        p = self.start("--no-browser", przed=("nohup",))
        p.send_signal(signal.SIGHUP)
        time.sleep(2)
        self.assertIsNone(p.poll(), self.tekst())
        url = re.search(r"http://\S+", self.tekst()).group(0)
        with urllib.request.urlopen(url, timeout=5) as r:
            self.assertEqual(r.status, 200)
        p.terminate()
        self.assertEqual(p.wait(20), 0)

    def test_przegladarka_z_bledem_to_nie_okno(self):
        for kod, okno in ((1, False), (0, True)):
            with patch.object(cli, "_app_window_browser", return_value="chrome"), \
                    patch.object(cli, "_app_window_cmd", return_value=[sys.executable, "-c", f"raise SystemExit({kod})"]):
                self.assertIs(cli._open_app_window("http://127.0.0.1:1/"), okno)


class Wyniki(unittest.TestCase):
    def test_blad_js_a_nie_wersja_node(self):
        out = "/p/zly.js:12\nconst a = ;\n          ^\n\nSyntaxError: Unexpected token ';'\n    at x (node:internal:1:2)\n\nNode.js v26.13.1\n"
        self.assertEqual(cli._node_error(out), ":12: SyntaxError: Unexpected token ';'")
        self.assertEqual(cli._node_error(""), ": błąd składni JS")

    def test_wyniki_po_angielsku_tylko_na_ekranie(self):
        with patch.object(cli, "ui_lang", return_value="en"):
            ekran = lambda n, t: cli._wynik_na_ekran(n, t)
            self.assertEqual(ekran("check", "Sprawdzono 3 plików. Brak błędów składni ✓"), "Checked 3 files. No syntax errors ✓")
            self.assertEqual(ekran("check", "Sprawdzono 2 plików. ZNALEZIONO 1 błędów:\na.py:1: x"),
                             "Checked 2 files. FOUND 1 errors:\na.py:1: x")
            self.assertEqual(ekran("run_command", "ODRZUCONE przez użytkownika — zaproponuj inne podejście albo zapytaj."), "Declined by you.")
            self.assertEqual(ekran("run_tests", "pytest -q → BŁĘDY (exit=1)\nżółw"), "pytest -q → FAILED (exit=1)\nżółw")
            self.assertEqual(ekran("read_file", "Sprawdzono 3 plików. x"), "Sprawdzono 3 plików. x")
            self.assertIn("ERROR: ", "".join(cli._result_lines("grep", "BŁĄD: xyz")))
        with patch.object(cli, "ui_lang", return_value="pl"):
            self.assertEqual(cli._wynik_na_ekran("check", "Brak błędów składni ✓"), "Brak błędów składni ✓")

    def test_tlumaczenia_wynikow_pasuja_do_kodu(self):
        import ast
        src = Path(PLIK).read_text(encoding="utf-8")
        glowna = src[:src.index("\n_EN_WYNIK = {")]
        w_kodzie = {n.value for n in ast.walk(ast.parse(glowna)) if isinstance(n, ast.Constant) and isinstance(n.value, str)}
        self.assertFalse([k for k in cli._EN_WYNIK if k not in w_kodzie])


if __name__ == "__main__":
    unittest.main()
