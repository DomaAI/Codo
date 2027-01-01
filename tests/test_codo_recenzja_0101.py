"""0.39.5 (recenzja 31.12.2026): prawa nowych plików, koszt tury Lopusa, limit zapytań, zespół bez pustych tur,
angielskie szablony, koniec Qwen4 i MaddLabs."""
import contextlib
import importlib.machinery
import importlib.util
import io
import json
import os
import re
import stat
import sys
import tempfile
import threading
import unittest
from pathlib import Path
from unittest.mock import patch

sys.path.insert(0, str(Path(__file__).resolve().parent))
import izolacja  # noqa: E402,F401

PLIK = os.path.abspath(os.environ.get("CODO_FILE") or Path(__file__).resolve().parents[1] / "static/cli/doma")
_loader = importlib.machinery.SourceFileLoader("codo_recenzja_0101", PLIK)
_spec = importlib.util.spec_from_loader(_loader.name, _loader)
cli = importlib.util.module_from_spec(_spec)
_loader.exec_module(cli)


def sse(*frames) -> bytes:
    return b"".join(f"event: {k}\ndata: {json.dumps(d)}\n\n".encode() for k, d in frames)


class Most:
    id = "daemon-1"

    def __init__(self, *_a, **_k):
        import queue
        self.errors, self.jobs, self.stop = queue.Queue(), queue.Queue(), threading.Event()

    def close(self):
        pass


@unittest.skipIf(os.name == "nt", "prawa POSIX")
class PrawaPlikow(unittest.TestCase):
    def setUp(self):
        self.d = Path(tempfile.mkdtemp()).resolve()   # macOS: /var to dowiązanie do /private/var

    def mode(self, p):
        return stat.S_IMODE(p.stat().st_mode)

    def test_nowy_plik_projektu_wedlug_umask(self):
        for umask, want in ((0o022, 0o644), (0o027, 0o640), (0o077, 0o600)):
            with patch.object(cli, "_UMASK", umask):
                p = self.d / f"n{umask}.py"
                cli._atomic_write(p, b"x")
                self.assertEqual(self.mode(p), want)

    def test_istniejacy_zachowuje_prawa_a_ustawienia_zostaja_prywatne(self):
        p = self.d / "run.sh"
        p.write_text("a")
        p.chmod(0o755)
        cli._atomic_write(p, b"b")
        self.assertEqual(self.mode(p), 0o755)
        with patch.object(cli, "CONFIG_DIR", self.d / "cfg"), patch.object(cli, "_UMASK", 0o022):
            q = self.d / "cfg" / "hive.json"
            cli._atomic_write(q, b"{}")
            self.assertEqual(self.mode(q), 0o600)
            # folder ustawień jako dowiązanie i folder o podobnej nazwie
            (self.d / "link").symlink_to(self.d / "cfg")
            with patch.object(cli, "CONFIG_DIR", self.d / "link"):
                for base in ("link", "cfg"):
                    z = self.d / base / f"{base}.json"
                    cli._atomic_write(z, b"{}")
                    self.assertEqual(self.mode(z), 0o600)
            o = self.d / "cfg-inne" / "a.txt"
            cli._atomic_write(o, b"x")
            self.assertEqual(self.mode(o), 0o644)


class TuraLopusa(unittest.TestCase):
    def setUp(self):
        for k in ("spent", "turn_spent"):
            cli.SESSION[k] = 0

    def tura(self, *frames):
        with patch.object(cli, "_LopusBridge", Most), patch.object(cli, "device_access_token", lambda force=False: "t"), \
                patch.object(cli, "api_call", lambda *_a, **_k: {}), \
                patch.object(cli.urllib.request, "urlopen", lambda *_a, **_k: io.BytesIO(sse(*frames))), \
                contextlib.redirect_stdout(io.StringIO()):
            return cli.lopus_turn(None, [{"role": "user", "content": "x"}], "lopus-pro", False, "ask")

    def test_koszt_z_serwera_trafia_do_sesji(self):
        self.assertTrue(self.tura(("credit_tick", {"spent": 12}), ("token", {"chunk": "ok"}), ("credit_tick", {"spent": 60}),
                                  ("done", {"answer": "ok"}), ("credit_tick", {"spent": 135}),
                                  ("credit_settled", {"final_spent": 130})))
        self.assertEqual((cli.SESSION["spent"], cli.SESSION["turn_spent"]), (130, 130))
        self.tura(("done", {"answer": "ok"}), ("credit_settled", {"final_spent": 20}))
        self.assertEqual(cli.SESSION["spent"], 150)

    def test_limit_zapytan_czeka_i_zostaje_przy_modelu(self):
        seen, naps = [], []

        def lt(_c, _m, model, *_a):
            seen.append(model)
            if len(seen) < 3:
                raise cli.ApiError(429, "Zbyt wiele zapytań")
            return True
        with patch.object(cli, "lopus_turn", lt), patch("time.sleep", naps.append):
            self.assertTrue(cli._agent_turn(None, [], "lopus-pro", False))
        self.assertEqual((seen, naps), (["lopus-pro"] * 3, [10, 20]))

    def test_inny_blad_bez_czekania(self):
        with patch.object(cli, "lopus_turn", side_effect=cli.ApiError(402, "limit")), \
                patch("time.sleep", side_effect=AssertionError), contextlib.redirect_stdout(io.StringIO()):
            self.assertFalse(cli._agent_turn(None, [], "lopus", False))
        self.assertEqual(cli.SESSION["turn_error"], 402)


class NazwyKrokowSerwera(unittest.TestCase):
    """0.39.6: w angielskim oknie lista kroków pokazywała surową nazwę narzędzia serwera „umiejetnosci”."""

    def naglowki(self, lang, *frames):
        seen = []
        with patch.object(cli, "_LopusBridge", Most), patch.object(cli, "device_access_token", lambda force=False: "t"), \
                patch.object(cli, "api_call", lambda *_a, **_k: {}), patch.object(cli, "_LANG", [lang]), \
                patch.object(cli.LIVE, "tool_begin", lambda header, *_a, **_k: seen.append(cli._plain(header))), \
                patch.object(cli.urllib.request, "urlopen", lambda *_a, **_k: io.BytesIO(sse(*frames))), \
                contextlib.redirect_stdout(io.StringIO()):
            self.assertTrue(cli.lopus_turn(None, [{"role": "user", "content": "x"}], "lopus-pro", False, "ask"))
        return seen

    def test_opis_z_serwera_zamiast_surowej_nazwy(self):
        for lang, opis in (("en", "Checking skills"), ("pl", "Sprawdzam umiejętności")):
            seen = self.naglowki(lang, ("react_tool_call", {"tool": "umiejetnosci", "etykieta": opis}),
                                 ("react_tool_result", {"tool": "umiejetnosci", "result_preview": "{}"}),
                                 ("done", {"answer": "ok"}))
            self.assertEqual(seen, [opis])

    def test_etykieta(self):
        f = cli._server_tool_label
        self.assertEqual(f("sklep_info", {"label": "🛒 Checking the store..."}), "Checking the store")
        self.assertEqual(f("nowe_narzedzie", {}), "nowe narzedzie")
        self.assertEqual(f("nowe_narzedzie", {"label": "nowe_narzedzie"}), "nowe narzedzie")
        self.assertNotIn("\x1b", f("x", {"etykieta": "\x1b[31mReading\x1b[0m"}))
        self.assertEqual(f("web_search", {"etykieta": "inne"}), cli._TOOL_VERBS["web_search"])


class FakeProc:
    def __init__(self, _d, member, q, _mode):
        self.m, self.q, self.sent, self.dead = member, q, [], False

    def spawn(self):
        return 0

    def send(self, text):
        self.sent.append(text)
        return True

    send_raw = send

    def interrupt(self):
        pass

    def alive(self):
        return not self.dead

    def stop(self, wait=5):
        self.dead = True


class Zespol(unittest.TestCase):
    def sup(self):
        d = Path(tempfile.mkdtemp())
        m = {"id": "a", "name": "A", "role": "r", "brain": "", "writes": True, "isolation": "shared"}
        t = {"version": 1, "name": "test", "title": "T", "lead": {"brain": ""}, "members": [m], "tasks": [], "policy": {}}
        rd, err = cli._team_create_run(d, "Cel", t, shared=True)
        self.assertEqual(err, "")
        s = cli.TeamSupervisor(rd, proc_factory=FakeProc)
        self.assertTrue(s.boot())
        for p in s.procs.values():
            s.q.put((p, {"type": "ready"}))
        s.tick(0)
        s.run["status"] = "running"
        for rt in s.rt.values():
            rt["busy"] = False
        for p in s.procs.values():
            p.sent.clear()
        return s

    def test_potwierdzenia_nie_uruchamiaja_tur(self):
        s = self.sup()
        s.store.send("a", "lead", "Przyjąłem, nic nie zmieniam.")
        s.store.send("lead", "a", "Dzięki, nic więcej nie trzeba.")
        s._wake_lead()
        self.assertFalse(s._start_job(s.member("a")))
        self.assertEqual([p.sent for p in s.procs.values()], [[], []])
        self.assertIn("Przyjąłem", s._prompt_koniec())       # nic nie ginie: prowadzący czyta je w turze końcowej

    def test_potwierdzenie_nie_blokuje_konca(self):
        s = self.sup()
        s.store.send("a", "lead", "Gotowe.")
        s._maybe_finish()
        self.assertEqual(s.run["status"], "finishing")

    def test_pytanie_i_czlowiek_budza(self):
        s = self.sup()
        s.store.send("a", "lead", "Który plik mam zmienić?")
        s._wake_lead()
        self.assertEqual(len(s.procs["lead"].sent), 1)
        s.store.send("human", "a", "Dodaj jeszcze nagłówek")
        self.assertTrue(s._start_job(s.member("a")))
        self.assertIn("Dodaj jeszcze nagłówek", s.procs["a"].sent[-1])

    def test_szablony_po_angielsku_bez_polskich_slow(self):
        with patch.object(cli, "ui_lang", return_value="en"):
            for t in cli._team_templates_list(Path(tempfile.mkdtemp())):
                txt = json.dumps({k: v for k, v in t.items() if k not in ("name",)}, ensure_ascii=False)
                self.assertNotRegex(txt, r"[ąćęłńóśźż]|Wykonawca|Krytyk|Recenzent ", t["name"])
                self.assertEqual(cli._team_template_check(t)[1], "")
            self.assertEqual(cli._team_template_get("para")[0]["members"][0]["id"], "wykonawca")
            s = self.sup()
            s._send(s.member("a"), "x", "zadanie")
            self.assertIn("LANGUAGE:", s.procs["a"].sent[-1])


class BezQwenaIMaddLabs(unittest.TestCase):
    def test_kod_i_okno_bez_wycofanych_uslug(self):
        src = Path(PLIK).read_text(encoding="utf-8")
        for bad in ("maddlabs.co", "llm.madd.im", "qwen4", "_limit_fallback"):
            self.assertNotIn(bad, src.lower())
        self.assertNotIn("maddlabs", (cli._ui_page() if hasattr(cli, "_ui_page") else "").lower())
        self.assertFalse([k for k, v in cli._EN.items() if re.search("maddlabs|qwen4", k + v, re.I)])

    def test_stare_ustawienia_nie_psuja_startu(self):
        with patch.object(cli, "load_settings", return_value={"provider": "maddlabs", "model": "madd-llm/qwen4-35b-a3b"}), \
                patch.object(cli, "load_endpoint", return_value=None):
            self.assertEqual(cli.provider(), "domaai")
            self.assertIsNone(cli.current_model())
            self.assertEqual(cli.current_model("lopus"), "lopus")


if __name__ == "__main__":
    unittest.main()
