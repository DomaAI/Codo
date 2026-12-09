"""Rój (potok botów) zapisuje pliki prosto w folderze: tylko boty, które mogą pisać i działają bez pytania."""
import importlib.machinery
import importlib.util
import os
import tempfile
import unittest
from pathlib import Path
import sys as _sys  # noqa: E402
_sys.path.insert(0, str(Path(__file__).resolve().parent))
import izolacja  # noqa: E402,F401  pusty HOME i DOMA_CONFIG_DIR przed załadowaniem codo (#60)

_CFG = tempfile.mkdtemp(prefix="codo-roj-")
os.environ.setdefault("DOMA_CONFIG_DIR", _CFG)
os.environ.setdefault("CODO_LANG", "pl")
_SRC = Path(os.environ.get("CODO_FILE") or Path(__file__).resolve().parents[1] / "static" / "cli" / "doma")
_loader = importlib.machinery.SourceFileLoader("codo_roj_pisze", str(_SRC))
_spec = importlib.util.spec_from_loader("codo_roj_pisze", _loader)
cli = importlib.util.module_from_spec(_spec)
_loader.exec_module(cli)


def _grupa(strategy="pipeline", files="direct", **czlonek):
    m = {"name": "Budowniczy", "writes": True, "auto": True}
    m.update(czlonek)
    g, err = cli._group_check({"name": "Rój", "strategy": strategy, "files": files,
                               "members": [m, {"name": "Czytelnik"}]})
    assert g, err
    return g


class RojPisze(unittest.TestCase):
    def _bieg(self, g):
        notes = []
        run = cli.GroupRun.__new__(cli.GroupRun)
        run.g, run.copies, run.cwd = g, {}, Path(_CFG)
        run.ev = lambda kind, **kw: notes.append((kind, kw))
        return run, notes

    def test_roj_z_okna_i_gospodarza_prosi_o_pisanie_w_folderze(self):
        bots = [{"id": "b1", "name": "Budowniczy", "writes": True, "agentAuto": True},
                {"id": "b2", "name": "Pisarz", "writes": True}]
        s = {"name": "Strona", "seats": [{"id": "s1", "bot": "b1", "y": 0}, {"id": "s2", "bot": "b2", "y": 1}]}
        g = cli._swarm_group(s, bots)
        self.assertEqual(g["files"], "direct")
        self.assertEqual([(m["writes"], m["auto"]) for m in g["members"]], [(True, True), (True, False)])

    def test_bot_ktory_pisze_bez_pytania_dostaje_zapis(self):
        g = _grupa()
        run, _ = self._bieg(g)
        self.assertEqual(run.mode_of(g["members"][0]["id"], True), "auto")

    def test_bot_ktory_pyta_o_zgode_w_roju_tylko_czyta_i_jest_o_tym_notka(self):
        g = _grupa(auto=False)
        run, notes = self._bieg(g)
        self.assertEqual(run.mode_of(g["members"][0]["id"], True), "read")
        run.place()
        self.assertTrue(any(k == "group_note" and "Budowniczy" in kw["tekst"] for k, kw in notes))

    def test_bot_tylko_do_odczytu_nie_pisze(self):
        g = _grupa()
        run, _ = self._bieg(g)
        self.assertEqual(run.mode_of(g["members"][1]["id"], True), "read")
        self.assertEqual(run.mode_of(g["members"][0]["id"], False), "read")

    def test_pisanie_w_folderze_tylko_dla_krokow_po_kolei(self):
        for strategy in ("parallel", "chat", "vote", "split", "review"):
            self.assertEqual(_grupa(strategy=strategy)["files"], "read", strategy)

    def test_zwykla_grupa_bez_kopii_dalej_tylko_czyta(self):
        g = _grupa(files="read")
        run, _ = self._bieg(g)
        self.assertEqual(run.mode_of(g["members"][0]["id"], True), "read")


if __name__ == "__main__":
    unittest.main()
