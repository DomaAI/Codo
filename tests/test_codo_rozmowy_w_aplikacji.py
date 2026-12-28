"""28.12.2026: rozmowy z okna Codo są w aplikacji DomaAI tak jak z terminala, a /rc działa też w polu okna."""
import json
import os
import subprocess
import sys
import tempfile
import textwrap
import threading
import time
import unittest
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from codo_atrapy import atrapa, zakoncz  # noqa: E402
import test_codo_konta_agenci as base  # noqa: E402

SCRIPT = str(Path(os.environ.get("CODO_FILE") or Path(__file__).resolve().parents[1] / "static/cli/doma"))


class Serwer(BaseHTTPRequestHandler):
    def log_message(self, *a):
        pass

    def do_GET(self):
        self._json({})

    def do_POST(self):
        body = json.loads(self.rfile.read(int(self.headers.get("Content-Length") or 0)) or b"{}")
        self.server.zadania.append((self.path, body))
        if self.path.endswith("/rc"):
            self.server.rc = bool(body.get("wlaczone"))
        if self.path.endswith("/skrzynka"):
            time.sleep(0.2)
            wiad, self.server.poczta = self.server.poczta, []
            return self._json({"rc": self.server.rc, "wiadomosci": wiad})
        self._json({"rc": self.server.rc, "url": "https://example.invalid/s"})

    def _json(self, d):
        b = json.dumps(d).encode()
        self.send_response(200)
        self.send_header("Content-Type", "application/json")
        self.send_header("Content-Length", str(len(b)))
        self.end_headers()
        self.wfile.write(b)


class RozmowyWAplikacjiTests(unittest.TestCase):
    def _okno(self, ustawienia=None, konto=True, **env_extra):
        srv = ThreadingHTTPServer(("127.0.0.1", 0), Serwer)
        srv.zadania, srv.rc, srv.poczta = [], False, []
        threading.Thread(target=srv.serve_forever, daemon=True).start()
        self.addCleanup(srv.server_close)
        self.addCleanup(srv.shutdown)
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        root = Path(tmp.name)
        cfg, proj = root / "cfg", root / "proj"
        cfg.mkdir()
        proj.mkdir()
        api = f"http://127.0.0.1:{srv.server_address[1]}"
        (cfg / "settings.json").write_text(json.dumps(
            {"provider": "agent", "model_agent": "agent:claude", **(ustawienia or {})}), encoding="utf-8")
        if konto:
            (cfg / "credentials.json").write_text(json.dumps(
                {"access_token": "t", "refresh_token": "r"}), encoding="utf-8")
        env = dict(os.environ, DOMA_CONFIG_DIR=str(cfg), DOMA_API_URL=api, FAKE_LOG=str(root / "log"),
                   CODO_LANG="pl", CODO_ONLINE="1", CODO_NO_HISTORY="1", CODO_PROVIDER="agent")
        env.pop("DOMA_NO_SYNC", None)
        env.pop("CODO_APP_LOCAL_ONLY", None)
        for kind, code in base._FAKE.items():
            env[f"CODO_AGENT_{kind.upper()}"] = str(atrapa(root, kind, textwrap.dedent(code)))
        env.update(env_extra)
        p = subprocess.Popen([sys.executable, SCRIPT, "app-server"], cwd=proj, env=env, text=True, encoding="utf-8",
                             stdin=subprocess.PIPE, stdout=subprocess.PIPE, stderr=subprocess.PIPE)
        self.addCleanup(lambda: p.poll() is None and p.kill())
        self._do(p, "ready")
        return srv, p, cfg

    def _do(self, p, typ):
        ev = []
        for line in p.stdout:
            ev.append(json.loads(line))
            if ev[-1]["type"] == typ:
                return ev
        self.fail(f"silnik skończył bez {typ}: {p.stderr.read()[-800:]}")

    def _wyslij(self, p, tekst):
        p.stdin.write(json.dumps({"type": "send", "text": tekst}) + "\n")
        p.stdin.flush()
        return self._do(p, "turn_end")

    def _koniec(self, p):
        _, err = zakoncz(p)
        self.assertNotIn("Traceback", err)

    def _wpisy(self, srv):
        return [w for path, b in srv.zadania if path.endswith("/wpisy") for w in b.get("wpisy") or []]

    def test_rozmowa_z_okna_trafia_na_konto_bez_wlaczania(self):
        srv, p, _ = self._okno()
        ev = self._wyslij(p, "zrób coś")
        self.assertTrue(ev[-1]["ok"], [e for e in ev if e["type"] in ("error", "info", "fallback")])
        self._koniec(p)
        w = self._wpisy(srv)
        self.assertEqual([x["tresc"]["tekst"] for x in w if x["rodzaj"] == "user"], ["zrób coś"])
        self.assertTrue(any(x["rodzaj"] == "assistant" for x in w))
        # obie strony trafiają do zwykłego czatu w aplikacji
        self.assertTrue(all(x["tresc"].get("lustro") for x in w if x["rodzaj"] in ("user", "assistant")))
        start = next(b for path, b in srv.zadania if path == "/cli/sesje")
        self.assertTrue(start.get("czat_id"))
        self.assertFalse(srv.rc)   # samo pokazywanie nie włącza sterowania

    def test_informacja_o_koncie_pokazuje_sie_raz(self):
        def ile(ev):
            return sum(e["type"] == "info" and "Prywatność" in (e.get("tekst") or "") for e in ev)
        _, p, _ = self._okno()
        self.assertEqual(ile(self._wyslij(p, "raz")), 1)
        self.assertEqual(ile(self._wyslij(p, "dwa")), 0)
        self._koniec(p)
        for ust in ({"app_sync": False}, {"app_sync": True}):
            _, p, _ = self._okno(ust)
            self.assertEqual(ile(self._wyslij(p, "raz")), 0)
            self._koniec(p)

    def test_wybrane_lokalnie_i_przebiegi_pomocnicze_nic_nie_wysylaja(self):
        for ust, env in (({"app_sync": False}, {}), ({"sync_sessions": False}, {}), ({}, {"CODO_APP_LOCAL_ONLY": "1"})):
            with self.subTest(ust=ust, env=env):
                srv, p, _ = self._okno(ust, **env)
                self._wyslij(p, "tajne")
                self._koniec(p)
                self.assertFalse([x for x in srv.zadania if x[0].startswith("/cli/sesje")])

    def test_rc_w_polu_okna_wlacza_i_wylacza_pisanie_z_telefonu(self):
        srv, p, _ = self._okno()
        ev = self._wyslij(p, "/rc")
        self.assertTrue(next(e for e in ev if e["type"] == "rc")["on"])
        self.assertTrue(any(e["type"] == "info" and "z telefonu" in e["tekst"] for e in ev))
        self.assertTrue(srv.rc)
        srv.poczta = [{"id": 1, "rodzaj": "message", "tresc": {"tekst": "hej z telefonu"}}]
        ev = self._do(p, "turn_end")
        self.assertTrue(any(e["type"] == "remote" and e["tekst"] == "hej z telefonu" for e in ev))
        ev = self._wyslij(p, "/rc off")
        self.assertFalse(next(e for e in ev if e["type"] == "rc")["on"])
        self.assertFalse(srv.rc)
        self._koniec(p)
        # /rc to polecenie, nie wiadomość do modelu
        self.assertEqual([x["tresc"]["tekst"] for x in self._wpisy(srv) if x["rodzaj"] == "user"], ["hej z telefonu"])

    def test_rc_z_telefonu_nie_jest_poleceniem(self):
        srv, p, _ = self._okno()
        self._wyslij(p, "/rc")
        srv.poczta = [{"id": 1, "rodzaj": "message", "tresc": {"tekst": "/rc off"}}]
        self._do(p, "turn_end")
        self.assertTrue(srv.rc)
        self._koniec(p)

    def test_rc_bez_konta_mowi_co_zrobic(self):
        srv, p, _ = self._okno(konto=False)
        ev = self._wyslij(p, "/rc")
        self.assertTrue(any(e["type"] == "info" and e.get("blad") and "DomaAI" in e["tekst"] for e in ev))
        self._koniec(p)


if __name__ == "__main__":
    unittest.main()
