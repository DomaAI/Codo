"""Recenzja z 30.12.2026: zgoda na zmiany plików w trybie manual, język dla serwera, biblioteki z pojedynczego pliku."""
import importlib.machinery
import importlib.util
import os
import sys
import unittest
from pathlib import Path
from unittest.mock import patch

sys.path.insert(0, str(Path(__file__).resolve().parent))
import izolacja  # noqa: E402,F401

loader = importlib.machinery.SourceFileLoader(
    "codo_recenzja_3112", os.environ.get("CODO_FILE") or str(Path(__file__).resolve().parents[1] / "static/cli/doma"))
spec = importlib.util.spec_from_loader(loader.name, loader)
cli = importlib.util.module_from_spec(spec)
loader.exec_module(cli)


class ZgodaNaZmiany(unittest.TestCase):
    def setUp(self):
        self._session = dict(cli.SESSION)
        cli.SESSION.pop("tryb_auto", None)
        cli.SESSION.pop("noninteractive", None)

    def tearDown(self):
        cli.SESSION.clear()
        cli.SESSION.update(self._session)

    def test_kopia_zespolu_nie_pyta_a_projekt_pyta(self):
        import tempfile
        stary = os.getcwd()
        with tempfile.TemporaryDirectory() as d:
            kopia, projekt = Path(d) / ".codo/kopie/projekt/run--b", Path(d) / "projekt"
            kopia.mkdir(parents=True)
            projekt.mkdir()
            try:
                with patch.object(cli.Path, "home", return_value=Path(d)):
                    os.chdir(kopia)
                    self.assertTrue(cli._w_kopii_projektu())
                    os.chdir(projekt)
                    self.assertFalse(cli._w_kopii_projektu())
            finally:
                os.chdir(stary)

    def pytaj(self, name, args, auto=False, zgoda=True, terminal=True):
        with patch.object(cli, "_can_ask_outside", return_value=terminal), \
                patch.object(cli, "_confirm_action", return_value=zgoda) as ask:
            return cli._zgoda_na_zmiane(name, args, auto), ask

    def test_manual_pyta_o_kazde_narzedzie_zapisu(self):
        for name in sorted(cli._ZMIENIA_PLIKI):
            wynik, ask = self.pytaj(name, {"path": "a.py"})
            self.assertEqual(wynik, "", name)
            ask.assert_called_once()

    def test_odmowa_zatrzymuje_ture(self):
        wynik, _ = self.pytaj("write_file", {"path": "a.py"}, zgoda=False)
        self.assertTrue(wynik.startswith("ODRZUCONE przez użytkownika"))

    def test_bez_pytania(self):
        for name, args, kw in (("read_file", {"path": "a"}, {}), ("write_file", {"path": "a", "dry_run": True}, {}),
                               ("write_file", {"path": "a"}, {"auto": True}),
                               ("write_file", {"path": "a"}, {"terminal": False}),
                               ("file_op", {"action": "delete", "path": "a"}, {})):
            wynik, ask = self.pytaj(name, args, **kw)
            self.assertEqual(wynik, "")
            ask.assert_not_called()

    def test_tryb_auto_i_codo_p_nie_pytaja(self):
        for klucz in ("tryb_auto", "noninteractive"):
            cli.SESSION[klucz] = True
            wynik, ask = self.pytaj("edit_file", {"path": "a"})
            cli.SESSION.pop(klucz)
            self.assertEqual(wynik, "")
            ask.assert_not_called()

    def test_jedna_zgoda_na_folder(self):
        zakresy = []
        with patch.object(cli, "_can_ask_outside", return_value=True), \
                patch.object(cli, "_confirm_action", side_effect=lambda q, d, scope, reason="": zakresy.append(scope) or True):
            cli._zgoda_na_zmiane("write_file", {"path": "a"}, False)
            cli._zgoda_na_zmiane("edit_file", {"path": "b"}, False)
        self.assertEqual(zakresy, [["edits"], ["edits"]])


class JezykDlaSerwera(unittest.TestCase):
    def naglowek(self, kod):
        stare = cli._LANG[0]
        cli._LANG[0] = None
        try:
            with patch.dict(os.environ, {"CODO_LANG": kod}):
                return cli._naglowki_jezyka()
        finally:
            cli._LANG[0] = stare

    def test_kody(self):
        for kod in ("en", "pl", "de", "pt-BR"):
            self.assertEqual(self.naglowek(kod), {"Accept-Language": kod})


class BibliotekiPojedynczegoPliku(unittest.TestCase):
    def po(self, env, frozen=True):
        with patch.object(cli.os, "name", "posix"):
            cli._przywroc_sciezki_bibliotek(env, frozen)
        return env

    def test_przywraca(self):
        self.assertEqual(self.po({"LD_LIBRARY_PATH": "/tmp/_MEI1"}), {})
        self.assertEqual(self.po({"LD_LIBRARY_PATH": "/tmp/_MEI1:/opt/l", "LD_LIBRARY_PATH_ORIG": "/opt/l"}),
                         {"LD_LIBRARY_PATH": "/opt/l"})

    def test_cudze_zostaje(self):
        self.assertEqual(self.po({"LD_LIBRARY_PATH": "/opt/cuda"}), {"LD_LIBRARY_PATH": "/opt/cuda"})
        self.assertEqual(self.po({"LD_LIBRARY_PATH": "/tmp/_MEI1"}, frozen=False), {"LD_LIBRARY_PATH": "/tmp/_MEI1"})


if __name__ == "__main__":
    unittest.main()
