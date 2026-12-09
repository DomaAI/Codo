"""Codo 0.32.6: poprawki po przeglądzie skanera kodu (29.11.2026). Offline, bez backendu i bez modeli."""
import importlib.machinery
import importlib.util
import os
import ssl
import stat
import tempfile
import time
import unittest
from pathlib import Path
import sys as _sys  # noqa: E402
_sys.path.insert(0, str(Path(__file__).resolve().parent))
import izolacja  # noqa: E402,F401  pusty HOME i DOMA_CONFIG_DIR przed załadowaniem codo (#60)
from unittest.mock import patch

os.environ["CODO_MADDLABS_DIRECT"] = "1"
os.environ["DOMA_CONFIG_DIR"] = tempfile.mkdtemp(prefix="codo-test-cfg-")
os.environ["DOMA_API_URL"] = "http://127.0.0.1:9"
os.environ["DOMA_NO_SYNC"] = "1"
os.environ.setdefault("CODO_LANG", "pl")
loader = importlib.machinery.SourceFileLoader(
    "codo_bezp_2911", str(Path(os.environ.get("CODO_FILE") or Path(__file__).resolve().parents[1] / "static/cli/doma")))
spec = importlib.util.spec_from_loader(loader.name, loader)
cli = importlib.util.module_from_spec(spec)
loader.exec_module(cli)

POSIX = os.name != "nt"


class PrywatnyZapis(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.dir = Path(self.tmp.name)

    def tearDown(self):
        self.tmp.cleanup()

    def tryb(self, p) -> int:
        return stat.S_IMODE(os.stat(p).st_mode)

    def test_tekst_i_bajty(self):
        cli._write_private(self.dir / "a.json", '{"zażółć": 1}\n')
        self.assertEqual((self.dir / "a.json").read_bytes(), '{"zażółć": 1}\n'.encode("utf-8"))
        cli._write_private(self.dir / "b.bin", b"\r\n\x00\n")
        self.assertEqual((self.dir / "b.bin").read_bytes(), b"\r\n\x00\n")     # bez zamiany końców linii (Windows)
        cli._write_private(self.dir / "a.json", "x")                          # nadpisanie obcina stary plik
        self.assertEqual((self.dir / "a.json").read_text(), "x")

    @unittest.skipUnless(POSIX, "prawa POSIX")
    def test_plik_od_razu_tylko_dla_wlasciciela(self):
        """Prawa 0600 ma już pusty plik w chwili utworzenia, nie dopiero po zapisie treści."""
        widziane = []
        prawdziwe = os.fdopen

        def podgladaj(fd, *a, **k):
            widziane.append(stat.S_IMODE(os.fstat(fd).st_mode))
            return prawdziwe(fd, *a, **k)
        stara = os.umask(0o022)
        try:
            with patch.object(cli.os, "fdopen", podgladaj):
                cli._write_private(self.dir / "sekret.json", "token")
        finally:
            os.umask(stara)
        self.assertEqual(widziane, [0o600])
        self.assertEqual(self.tryb(self.dir / "sekret.json"), 0o600)

    @unittest.skipUnless(POSIX, "prawa POSIX")
    def test_stary_plik_z_szerokimi_prawami_zostaje_zwezony(self):
        p = self.dir / "stary.tmp"
        p.write_text("stare")
        os.chmod(p, 0o644)
        cli._write_private(p, "nowe")
        self.assertEqual(self.tryb(p), 0o600)

    @unittest.skipUnless(POSIX, "prawa POSIX")
    def test_pliki_gospodarza(self):
        with patch.object(cli, "HOST_DIR", self.dir / "host"):
            cli._host_save("telegram.json", {"token": "123:abc"})
            self.assertEqual(cli._host_load("telegram.json", {}), {"token": "123:abc"})
            self.assertEqual(self.tryb(self.dir / "host" / "telegram.json"), 0o600)
            self.assertFalse((self.dir / "host" / "telegram.json.tmp").exists())
        cli._host_write_private(self.dir / "p" / "klucz", "abc")
        self.assertEqual(self.tryb(self.dir / "p" / "klucz"), 0o600)
        self.assertEqual((self.dir / "p" / "klucz").read_text(), "abc")


class HostZdalnegoRepo(unittest.TestCase):
    def test_host(self):
        for adres, host in (("https://github.com/DomaAI/Codo.git", "github.com"),
                            ("https://user:tok@GitHub.com/a/b", "github.com"),
                            ("git@github.com:DomaAI/Codo.git", "github.com"),
                            ("ssh://git@github.com:22/a/b.git", "github.com"),
                            ("github-domaai:DomaAI/Codo.git", "github-domaai"),
                            ("https://github.com.example.org/a/b", "github.com.example.org"),
                            ("https://example.org/github.com/a", "example.org"),
                            ("git@example.org:github.com/a.git", "example.org"),
                            ("https://evilgithub.com/a/b", "evilgithub.com"),
                            ("/srv/git/github.com/repo.git", ""),
                            ("", "")):
            self.assertEqual(cli._git_remote_host(adres), host, adres)

    def test_pr_status_tylko_prawdziwy_github(self):
        def git_dla(remote):
            def _git(*a):
                if a[:2] == ("remote", "get-url"):
                    return 0, remote, ""
                if a[0] == "rev-parse" and "--is-inside-work-tree" in a:
                    return 0, "true", ""
                return 1, "", ""
            return _git
        for remote, github in (("git@github.com:a/b.git", True), ("https://github.com/a/b", True),
                               ("https://github.com.example.org/a/b", False), ("https://example.org/github.com", False)):
            with patch.object(cli, "_git", git_dla(remote)), patch("shutil.which", lambda *a, **k: None):
                self.assertEqual(cli.pr_status()["github"], github, remote)


class Tls(unittest.TestCase):
    def test_kontekst_bez_starych_wersji_i_z_weryfikacja(self):
        ctx = cli._ssl_ctx()
        self.assertGreaterEqual(ctx.minimum_version, ssl.TLSVersion.TLSv1_2)
        self.assertEqual(ctx.verify_mode, ssl.CERT_REQUIRED)
        self.assertTrue(ctx.check_hostname)

    def test_gniazdo_wss_i_poczta_biora_wspolny_kontekst(self):
        zrodlo = Path(loader.path).read_text(encoding="utf-8")
        self.assertEqual(zrodlo.count("ssl.create_default_context()"), 1)      # tylko wewnątrz _ssl_ctx


class PdfBezZawieszenia(unittest.TestCase):
    def test_zwykly_pdf_dalej_czytany(self):
        pdf = (b"%PDF-1.4\n1 0 obj\n<< /Type /Catalog /Pages 2 0 R >>\nendobj\n"
               b"2 0 obj\n<< /Type /Pages /Kids [3 0 R] /Count 1 >>\nendobj\n"
               b"3 0 obj\n<< /Type /Page /Parent 2 0 R /Contents 4 0 R >>\nendobj\n"
               b"4 0 obj\n<< /Length 30 >>\nstream\nBT (Dzien dobry) Tj ET\nendstream\nendobj\n%%EOF")
        self.assertIn("Dzien dobry", cli._office_pdf_text(pdf) or "")

    def test_spreparowany_plik_nie_wiesza(self):
        for zly in (b"%PDF-1.4\n" + b"1" * 400_000,
                    b"%PDF-1.4\n" + b"1 0 obj " * 60_000,
                    b"%PDF-1.4\n" + b"1 " * 200_000 + b"obj",
                    b"%PDF-1.4\n1" + b" " * 300_000 + b"0 obj"):
            start = time.monotonic()
            cli._office_pdf_text(zly)
            self.assertLess(time.monotonic() - start, 5.0, zly[:24])


if __name__ == "__main__":
    unittest.main()
