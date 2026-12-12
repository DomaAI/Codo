"""Okno Codo (Windows, Linux) jak aplikacja na Maca: imię w powitaniu z konta DomaAI, nie nazwa komputera."""
import importlib.machinery
import importlib.util
import json
import os
import sys
import unittest
from pathlib import Path
from unittest.mock import patch

sys.path.insert(0, str(Path(__file__).resolve().parent))
import izolacja  # noqa: E402,F401  pusty HOME i DOMA_CONFIG_DIR przed załadowaniem codo (#60)

SCRIPT = str(Path(os.environ.get("CODO_FILE") or Path(__file__).resolve().parents[1] / "static/cli/doma"))
_loader = importlib.machinery.SourceFileLoader("codo_okno_jak_mac", SCRIPT)
_spec = importlib.util.spec_from_loader("codo_okno_jak_mac", _loader)
cli = importlib.util.module_from_spec(_spec)
_loader.exec_module(cli)


class ImieDoPowitania(unittest.TestCase):
    def setUp(self):
        self.acc = cli.ACCOUNT_FILE
        self.acc.parent.mkdir(parents=True, exist_ok=True)
        self.addCleanup(lambda: self.acc.unlink(missing_ok=True))

    def test_imie_z_konta_domaai(self):
        self.acc.write_text(json.dumps({"email": "a@example.com", "name": "Marcin Kowalski", "plan": "free"}), encoding="utf-8")
        self.assertEqual(cli._user_first_name(), "Marcin")

    def test_email_zamiast_imienia_nie_jest_imieniem(self):
        self.acc.write_text(json.dumps({"email": "a@example.com", "name": "a@example.com", "plan": "free"}), encoding="utf-8")
        with patch.object(cli, "load_creds", return_value=None):
            name = cli._user_first_name()
        self.assertNotIn("@", name)

    def test_bez_konta_imie_z_systemu_albo_puste(self):
        self.acc.unlink(missing_ok=True)
        with patch.object(cli, "load_creds", return_value=None):
            name = cli._user_first_name()
        self.assertIsInstance(name, str)
        self.assertNotIn(" ", name)


if __name__ == "__main__":
    unittest.main()
