"""Codo 26.12.2026: wylogowanie działa od razu (także w trakcie tury i przy wolnym serwerze), nic nie przywraca
konta po wyjściu, a katalog umiejętności DomaAI i stan subskrypcji dochodzą do okna."""
import importlib.machinery
import importlib.util
import io
import json
import os
import sys
import threading
import time
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import izolacja  # noqa: E402,F401  pusty HOME i DOMA_CONFIG_DIR przed załadowaniem codo (#60)
from codo_atrapy import jako_unittest, pytest  # noqa: E402

loader = importlib.machinery.SourceFileLoader(
    "doma_cli_wylogowanie", str(Path(os.environ.get("CODO_FILE") or Path(__file__).resolve().parents[1] / "static/cli/doma")))
spec = importlib.util.spec_from_loader(loader.name, loader)
cli = importlib.util.module_from_spec(spec)
loader.exec_module(cli)


@pytest.fixture
def okno(tmp_path, monkeypatch):
    for nazwa, plik in (("CRED_FILE", "c.json"), ("DEVICE_FILE", "d.json"), ("AGENT_FILE", "a.json"), ("ACCOUNT_FILE", "k.json")):
        monkeypatch.setattr(cli, nazwa, tmp_path / plik)
    (tmp_path / "d.json").write_text(json.dumps({"device_id": "d1", "device_secret": "s", "api_url": cli.API_URL if hasattr(cli, "API_URL") else ""}))
    (tmp_path / "k.json").write_text(json.dumps({"email": "ala@example.com", "name": "Ala", "plan": "plus"}))
    zd = []
    monkeypatch.setattr(cli, "_app_emit", lambda typ, **d: zd.append((typ, d)))
    for f in ("_app_status", "_app_catalog", "_app_models"):
        monkeypatch.setattr(cli, f, lambda: None)
    monkeypatch.setattr(cli, "load_device", lambda: json.loads((tmp_path / "d.json").read_text()) if (tmp_path / "d.json").exists() else None)
    return tmp_path, zd


def _czytaj(monkeypatch, *wiadomosci):
    monkeypatch.setattr(sys, "stdin", io.StringIO("".join(json.dumps(w) + "\n" for w in wiadomosci)))
    monkeypatch.setitem(cli._APP, "wyjdz_po_eof", False)
    skrzynka = []
    cli._app_reader(skrzynka, threading.Event())
    return skrzynka


def _czekaj(warunek, s=3.0):
    koniec = time.monotonic() + s
    while time.monotonic() < koniec and not warunek():
        time.sleep(0.01)
    return warunek()


def test_wylogowanie_nie_czeka_na_serwer_ani_na_ture(okno, monkeypatch):
    kat, zd = okno
    serwer = threading.Event()
    monkeypatch.setattr(cli, "_http", lambda *a, **k: (serwer.wait(5), {"access_token": "t"})[1])
    skrzynka = _czytaj(monkeypatch, {"type": "login", "provider": "logout", "target": "domaai"})
    try:
        assert _czekaj(lambda: any(t == "login" and d.get("signed_out") for t, d in zd))
        assert not (kat / "d.json").exists() and not (kat / "k.json").exists()
        assert not any(w.get("type") == "login" for w in skrzynka)   # nie stoi w kolejce za turą agenta
    finally:
        serwer.set()


def test_brak_sieci_i_tak_wylogowuje(okno, monkeypatch):
    kat, zd = okno

    def pada(*a, **k):
        raise OSError("brak sieci")
    monkeypatch.setattr(cli, "_http", pada)
    cli._app_signout()
    assert not (kat / "d.json").exists()
    assert [t for t, _ in zd] == ["login", "signout_unconfirmed"]


def test_inne_wylogowania_ida_kolejka(okno, monkeypatch):
    skrzynka = _czytaj(monkeypatch, {"type": "login", "provider": "logout", "target": "acct:moje"})
    assert skrzynka[0]["target"] == "acct:moje"


def test_katalog_umiejetnosci(okno, monkeypatch):
    _, zd = okno
    wolania = []

    def api(creds, sciezka, cialo, method="POST"):
        wolania.append((sciezka, cialo))
        if sciezka == "/cli/skills":
            return {"kategorie": [{"id": "prawo", "nazwa": "Prawo", "ikona": "scalemass"}],
                    "wtyczki": [{"id": "umowy", "nazwa": "umowy", "tytul": "Umowy", "opis": "o", "kategoria": "prawo", "wlaczona": True,
                                 "ocena": {"srednia": 4.5, "liczba": 2}, "umiejetnosci": [{"id": "u1", "nazwa": "u1", "opis": "x"}]}]}
        if sciezka == "/cli/skills/rate":
            return {"srednia": 4.7, "liczba": 3, "moja": cialo["stars"]}
        return {"wlaczona": cialo.get("enabled"), "content": "treść"}
    monkeypatch.setattr(cli, "api_call", api)
    cli._app_domaai_skills({"action": "list"})
    z = zd[-1][1]["sets"][0]
    assert (z["title"], z["on"], z["votes"], z["skills"][0]["id"]) == ("Umowy", True, 2, "u1")
    cli._app_domaai_skills({"action": "set", "plugin": "umowy", "on": False})
    assert zd[-1][1]["on"] is False and wolania[-1] == ("/cli/skills/set", {"plugin": "umowy", "enabled": False})
    cli._app_domaai_skills({"action": "rate", "plugin": "umowy", "stars": 5})
    assert (zd[-1][1]["rating"], zd[-1][1]["votes"], zd[-1][1]["mine"]) == (4.7, 3, 5)
    cli._app_domaai_skills({"action": "use", "plugin": "umowy", "skill": "u1"})
    assert "treść" in cli._SKILL_CONTEXT and zd[-1][1]["on"] is True
    cli._SKILL_CONTEXT = ""


def test_katalog_bez_konta(okno):
    kat, zd = okno
    (kat / "d.json").unlink()
    cli._app_domaai_skills({"action": "list"})
    assert zd[-1][1]["signed_out"] is True and zd[-1][1]["error"]


def test_okno_wysyla_nowe_polecenia():
    assert {"domaai_skills", "ui_lang", "login"} <= cli._UI_SEND_TYPES


jako_unittest(globals())


def test_konto_free_ma_umiejetnosci(okno, monkeypatch):
    """30.12.2026: plan Free nie paruje komputera, ale katalog umiejętności działa po zwykłym logowaniu.
    Wcześniej okno po każdym udanym logowaniu znów prosiło o logowanie."""
    kat, zd = okno
    (kat / "d.json").unlink()
    monkeypatch.setattr(cli, "SKILLS_FILE", kat / "s.json")
    monkeypatch.setitem(cli._SKILLS_TOK, "token", None)
    wolania = []

    def http(metoda, sciezka, *, token=None, json_body=None, **k):
        wolania.append((sciezka, token))
        if sciezka == "/cli/pair/self":
            raise cli.ApiError(403, {"code": "PLAN_REQUIRED", "plan": "free", "required_plan": "base"})
        if sciezka == "/cli/pair/skills":
            return {"device_id": "sk1", "device_secret": "x", "name": "mac"}
        if sciezka == "/cli/pair/token":
            assert json_body["device_id"] == "sk1"
            return {"access_token": "tok-sk", "expires_in": 180}
        if sciezka == "/cli/skills":
            return {"kategorie": [], "wtyczki": [{"id": "umowy", "nazwa": "Umowy", "umiejetnosci": []}]}
        return {"ok": True}
    monkeypatch.setattr(cli, "_http", http)
    cli._account_finish("check_code", "ala@example.com", {"access_token": "sesja", "full_name": "Ala"})
    konto = [d for t, d in zd if t == "account"][-1]
    assert konto["code"] == "plan_required" and konto["signed_in"] is True
    sciezki = [s for s, _ in wolania]
    assert sciezki.index("/cli/pair/skills") < sciezki.index("/logout")     # klucz ze świeżej, żywej sesji
    assert cli.skills_ready() and not cli.load_device()
    cli._app_domaai_skills({"action": "list"})
    assert zd[-1][0] == "domaai_skills" and [w["id"] for w in zd[-1][1]["sets"]] == ["umowy"]
    assert ("/cli/skills", "tok-sk") in wolania
    with pytest.raises(cli.ApiError):                                       # reszta zostaje w planach
        cli.api_call(None, "/cli/agent/step", {})
    cli._app_signout()
    assert not (kat / "s.json").exists() and ("/cli/device/logout", "tok-sk") in wolania


def test_klucz_umiejetnosci_odwolany_prosi_o_logowanie(okno, monkeypatch):
    kat, zd = okno
    (kat / "d.json").unlink()
    monkeypatch.setattr(cli, "SKILLS_FILE", kat / "s.json")
    monkeypatch.setitem(cli._SKILLS_TOK, "token", None)
    (kat / "s.json").write_text(json.dumps({"device_id": "sk1", "device_secret": "x", "api_url": cli.API_URL}))

    def http(*a, **k):
        raise cli.ApiError(401, "odparowane")
    monkeypatch.setattr(cli, "_http", http)
    cli._app_domaai_skills({"action": "list"})
    assert zd[-1][1]["signed_out"] is True and not (kat / "s.json").exists()


def test_okno_nie_pyta_o_plan_przy_umiejetnosciach():
    ui = Path(__file__).resolve().parents[1] / "static/cli/ui"
    if not ui.is_dir():
        pytest.skip("źródła okna są tylko w MADD")
    skills = (ui / "92-skills.js").read_text(encoding="utf-8")
    assert "accNeedsPlan" not in skills and "!st.skills" in skills
    ustawienia = (ui / "90-settings.js").read_text(encoding="utf-8")
    assert 0 < ustawienia.index("accNeedsPlan()") < ustawienia.index("Sign in to DomaAI to connect services.")
