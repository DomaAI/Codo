"""Codo 0.29.2: aktualizacje same, dla skryptu i dla pojedynczego pliku (26.11.2026). Offline."""
import hashlib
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
os.environ.pop("CI", None)
loader = importlib.machinery.SourceFileLoader(
    "codo_auto_update", str(Path(os.environ.get("CODO_FILE") or Path(__file__).resolve().parents[1] / "static/cli/doma")))
spec = importlib.util.spec_from_loader(loader.name, loader)
cli = importlib.util.module_from_spec(spec)
loader.exec_module(cli)


class Pojedynczy(unittest.TestCase):
    def setUp(self):
        self.dir = Path(tempfile.mkdtemp())
        self.exe = self.dir / "codo-linux-x64"
        self.exe.write_bytes(b"stary")

    def _sums(self, data, name="codo-linux-x64"):
        return f"{hashlib.sha256(data).hexdigest()}  {name}\n".encode()

    def test_ten_sam_plik_nic_nie_robi(self):
        def dl(url, timeout=0):
            return self._sums(b"stary")
        with patch.object(cli, "FROZEN", True), patch.object(cli, "_update_target", return_value=self.exe), \
                patch.object(cli, "_frozen_asset_name", return_value="codo-linux-x64"), patch.object(cli, "_download", dl):
            self.assertEqual(cli._fetch_update(), (b"", None))

    def test_nowy_plik_sprawdzony_i_podmieniony(self):
        def dl(url, timeout=0):
            return self._sums(b"nowy") if url.endswith("SHA256SUMS") else b"nowy"
        with patch.object(cli, "FROZEN", True), patch.object(cli, "IS_WIN", False), \
                patch.object(cli, "_update_target", return_value=self.exe), \
                patch.object(cli, "_frozen_asset_name", return_value="codo-linux-x64"), patch.object(cli, "_download", dl):
            data, _ = cli._fetch_update()
            cli._install_update(data)
        self.assertEqual(self.exe.read_bytes(), b"nowy")
        self.assertTrue(os.access(self.exe, os.X_OK))

    def test_zla_suma_nie_podmienia(self):
        def dl(url, timeout=0):
            return self._sums(b"inny") if url.endswith("SHA256SUMS") else b"podrobiony"
        with patch.object(cli, "FROZEN", True), patch.object(cli, "_update_target", return_value=self.exe), \
                patch.object(cli, "_frozen_asset_name", return_value="codo-linux-x64"), patch.object(cli, "_download", dl):
            with self.assertRaises(RuntimeError):
                cli._fetch_update()
        self.assertEqual(self.exe.read_bytes(), b"stary")


class Zgoda(unittest.TestCase):
    def test_wylaczone_w_aplikacji_na_maca_i_w_repo(self):
        for p in ("/Applications/Codo.app/Contents/Resources/codo", "/x/doma/static/cli/doma"):
            with patch.object(cli, "_update_target", return_value=Path(p)):
                self.assertFalse(cli._auto_update_allowed())

    def test_wylaczone_zmienna_i_ustawieniem(self):
        with patch.dict(os.environ, {"CODO_NO_AUTO_UPDATE": "1"}):
            self.assertFalse(cli._auto_update_allowed())
        with patch.object(cli, "load_settings", return_value={"auto_update": False}):
            self.assertFalse(cli._auto_update_allowed())

    def test_komunikat_po_aktualizacji(self):
        saved = {}
        with patch.object(cli, "load_settings", return_value={"auto_updated_to": cli.VERSION}), \
                patch.object(cli, "save_settings", side_effect=lambda st: saved.update(st)), \
                patch.object(cli, "_auto_update_allowed", return_value=False), \
                patch("builtins.print") as pr:
            cli.auto_update_start()
        self.assertIn(cli.VERSION, str(pr.call_args))
        self.assertNotIn("auto_updated_to", saved)


class ZWydan(unittest.TestCase):
    """0.32.9: aktualizacje z wydań (adres wpisuje eksport do publicznej kopii), serwer jako zapas."""
    REL = "https://wydania.invalid/codo/releases"
    GH = REL + "/latest/download"
    SKRYPT = b'#!/usr/bin/env python3\n# doma\nVERSION = "9.9.9"\n'

    def setUp(self):
        self.dir = Path(tempfile.mkdtemp())
        self.exe = self.dir / "codo-linux-x64"
        self.exe.write_bytes(b"stary")
        self.urls = []

    def _sums(self, data, name):
        return f"{hashlib.sha256(data).hexdigest()}  {name}\n".encode()

    def _gh(self):
        from contextlib import ExitStack
        st = ExitStack()
        st.enter_context(patch.object(cli, "API_URL", cli.DEFAULT_API_URL))
        st.enter_context(patch.object(cli, "RELEASES_URL", self.REL))
        return st

    def test_pojedynczy_plik_z_wydania(self):
        def dl(url, timeout=0):
            self.urls.append(url)
            return self._sums(b"nowy", "codo-linux-x64") if url.endswith("SHA256SUMS") else b"nowy"
        with self._gh(), patch.object(cli, "FROZEN", True), patch.object(cli, "_update_target", return_value=self.exe), \
                patch.object(cli, "_frozen_asset_name", return_value="codo-linux-x64"), patch.object(cli, "_download", dl):
            self.assertEqual(cli._fetch_update(), (b"nowy", None))
        self.assertEqual(self.urls, [self.GH + "/SHA256SUMS", self.GH + "/codo-linux-x64"])

    def test_skrypt_z_wydania_z_wersja(self):
        def dl(url, timeout=0):
            self.urls.append(url)
            return self._sums(self.SKRYPT, "codo") if url.endswith("SHA256SUMS") else self.SKRYPT
        with self._gh(), patch.object(cli, "FROZEN", False), patch.object(cli, "_download", dl):
            self.assertEqual(cli._fetch_update(), (self.SKRYPT, "9.9.9"))
        self.assertEqual(self.urls, [self.GH + "/SHA256SUMS", self.GH + "/codo"])

    def test_wydania_nie_odpowiadaja_to_serwer(self):
        def dl(url, timeout=0):
            self.urls.append(url)
            if url.startswith(self.REL):
                raise OSError("releases down")
            if url.endswith(".sha256"):
                return hashlib.sha256(self.SKRYPT).hexdigest().encode()
            return self.SKRYPT
        with self._gh(), patch.object(cli, "FROZEN", False), patch.object(cli, "_download", dl):
            self.assertEqual(cli._fetch_update(), (self.SKRYPT, "9.9.9"))
        self.assertEqual(self.urls[-2:], [cli.DEFAULT_API_URL + "/cli/doma", cli.DEFAULT_API_URL + "/cli/doma.sha256"])

    def test_podrobiony_z_wydania_i_serwera_nie_przechodzi(self):
        def dl(url, timeout=0):
            if url.endswith("SHA256SUMS") or url.endswith(".sha256"):
                return self._sums(b"inny", "codo")
            return self.SKRYPT
        with self._gh(), patch.object(cli, "FROZEN", False), patch.object(cli, "_download", dl):
            with self.assertRaises(RuntimeError):
                cli._fetch_update()

    def test_bez_adresu_wydan_wlasny_serwer_i_zmienna_tylko_serwer(self):
        self.assertFalse(cli._update_from_releases())   # testy ustawiają DOMA_API_URL
        with self._gh():
            self.assertTrue(cli._update_from_releases())
            with patch.dict(os.environ, {"CODO_UPDATE_FROM": "server"}):
                self.assertFalse(cli._update_from_releases())
        with patch.object(cli, "API_URL", cli.DEFAULT_API_URL), patch.object(cli, "RELEASES_URL", ""):
            self.assertFalse(cli._update_from_releases())   # kopia z serwera nie zna adresu wydań

    def test_wersja_z_przekierowania(self):
        class Odp:
            def __init__(self, url):
                self.url = url
            def geturl(self):
                return self.url
            def __enter__(self):
                return self
            def __exit__(self, *a):
                return False
        with patch.object(cli, "RELEASES_URL", self.REL), patch.object(cli.urllib.request, "urlopen",
                          return_value=Odp("https://wydania.invalid/codo/releases/tag/v0.32.10")):
            self.assertEqual(cli._latest_release_version(), "0.32.10")
        with patch.object(cli.urllib.request, "urlopen", side_effect=OSError("offline")):
            self.assertIsNone(cli._latest_release_version())


if __name__ == "__main__":
    unittest.main()
