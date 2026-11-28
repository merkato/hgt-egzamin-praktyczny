"""Testy API programów: ucznia (bez kluczy, tryb egzaminacyjny) i nauczyciela (ocenianie, import, edytor)."""
import base64
import io
import json
import zipfile

from conftest import ROOT

ZID = "hgt08-p01-torun"


def _zip(pliki):
    buf = io.BytesIO()
    with zipfile.ZipFile(buf, "w") as zf:
        for n, t in pliki.items():
            zf.writestr(n, t)
    return buf.getvalue()


def _pakiet(zid, z_kluczem=True):
    d = ROOT / "build" / "zadania" / zid
    p = {"zadanie.json": (d / "zadanie.json").read_text(encoding="utf-8")}
    if z_kluczem:
        p["klucz.json"] = (d / "klucz.json").read_text(encoding="utf-8")
    return _zip(p)


def test_wersja_i_lista(uczen, nauczyciel):
    for kl, tryb in ((uczen, "uczen"), (nauczyciel, "nauczyciel")):
        s, r = kl.get("/api/zadania")
        assert s == 200 and r["tryb"] == tryb
        assert r["wersja"] == (ROOT / "VERSION").read_text(encoding="utf-8").strip()
        assert {z["kwalifikacja"] for z in r["zadania"]} >= {"HGT.07", "HGT.08"}


def test_uczen_nie_ma_dostepu_do_klucza(uczen, nauczyciel):
    assert uczen.get(f"/api/klucz/{ZID}")[0] == 403
    assert uczen.get(f"/api/plik/{ZID}/klucz.pdf")[0] == 403
    assert uczen.get(f"/api/ocena/{ZID}/2027-01-01T10-00-00")[0] == 403
    assert uczen.post("/api/edytor/zapisz", {})[0] == 403
    assert nauczyciel.get(f"/api/klucz/{ZID}")[0] == 200


def test_import_u_ucznia_pomija_klucz(uczen, dane):
    s, r = uczen.post("/api/import", surowe=_pakiet("hgt08-p03-agent"))
    assert s == 200
    assert not (dane / "zadania" / "hgt08-p03-agent" / "klucz.json").exists()


def test_nauczyciel_odrzuca_pakiet_bez_klucza(nauczyciel):
    s, r = nauczyciel.post("/api/import", surowe=_pakiet("hgt08-p03-agent", z_kluczem=False))
    assert s == 400 and "klucz" in r["blad"]


def test_odpowiedz_ocena_i_import(uczen, nauczyciel):
    pid = "2027-04-20T09-00-00"
    a = {"format": "hgt-odpowiedz/1", "zadanie_id": ZID, "podejscie_id": pid, "uczen": "Test",
         "rozpoczeto": "2027-04-20T07:00:00Z", "zakonczono": "2027-04-20T09:00:00Z", "czas_s": 7200,
         "odpowiedzi": {"R1.umowa.nr": "18/2027"}}
    assert uczen.put(f"/api/odpowiedz/{ZID}/{pid}", a)[0] == 200
    s, r = nauczyciel.post("/api/import-odpowiedzi", a)
    assert s == 200 and r["ok"]
    assert nauczyciel.post("/api/import-odpowiedzi", {"format": "inny"})[0] == 400
    o = {"format": "hgt-ocena/1", "punkty": {"R.1.1": 1}, "komentarze": {}}
    assert nauczyciel.put(f"/api/ocena/{ZID}/{pid}", o)[0] == 200
    assert nauczyciel.get(f"/api/ocena/{ZID}/{pid}")[1]["punkty"] == {"R.1.1": 1}


def test_tryb_egzaminacyjny(uczen, dane):
    pak = base64.b64encode(_pakiet("hgt07-p06-ustka")).decode()
    assert uczen.post("/api/egzamin/start", {"pakiet_b64": pak, "kod": "12"})[0] == 400      # za krótki kod
    s, st = uczen.post("/api/egzamin/start", {"pakiet_b64": pak, "kod": "4321"})
    assert s == 200 and st["aktywny"] and st["zadanie_id"] == "hgt07-p06-ustka"
    try:
        assert [z["id"] for z in uczen.get("/api/zadania")[1]["zadania"]] == ["hgt07-p06-ustka"]
        assert not (dane / "egzamin" / "pakiet" / "klucz.json").exists()
        assert uczen.post("/api/import", surowe=_pakiet("hgt08-p02-reklamacja"))[0] == 403
        assert uczen.post("/api/egzamin/start", {"pakiet_b64": pak, "kod": "4321"})[0] == 400   # już włączony
        assert uczen.post("/api/egzamin/koniec", {"kod": "0000"})[0] == 403
    finally:
        assert uczen.post("/api/egzamin/koniec", {"kod": "4321"})[0] == 200
    assert uczen.get("/api/egzamin")[1] == {"aktywny": False}


def test_suma_kontrolna():
    src = (ROOT / "app" / "server.py").read_text(encoding="utf-8")
    ns = {}
    exec(src[src.index("def suma_kontrolna"):src.index("# ---------------- HTTP")], {"json": json, "hashlib": __import__("hashlib")}, ns)
    s1 = ns["suma_kontrolna"]({"b": "2", "a": "1", "c": " "})
    s2 = ns["suma_kontrolna"]({"a": "1", "b": "2"})
    assert s1 == s2 and len(s1) == 64


def test_edytor_zapis_i_eksport(nauczyciel, dane):
    z = json.loads((ROOT / "build" / "zadania" / "hgt08-p03-agent" / "zadanie.json").read_text(encoding="utf-8"))
    k = json.loads((ROOT / "build" / "zadania" / "hgt08-p03-agent" / "klucz.json").read_text(encoding="utf-8"))
    z["id"] = k["zadanie"] = "hgt08-p99-test"
    zly = dict(z, id="Zły Identyfikator")
    assert nauczyciel.post("/api/edytor/zapisz", {"zadanie": zly, "klucz": k, "pdf": False})[0] == 400
    s, r = nauczyciel.post("/api/edytor/zapisz", {"zadanie": z, "klucz": k, "pdf": False})
    assert s == 200 and (dane / "zadania_nauczyciela" / "hgt08-p99-test" / "klucz.json").exists()
    for wariant, oczekiwane in (("uczen", {"zadanie.json"}), ("nauczyciel", {"zadanie.json", "klucz.json"}), ("druki", {"zadanie.json"})):
        s, dane_zip = nauczyciel.get(f"/api/edytor/eksport/hgt08-p99-test/{wariant}")
        assert s == 200
        zf = zipfile.ZipFile(io.BytesIO(dane_zip))
        assert set(zf.namelist()) == oczekiwane
        if wariant == "druki":
            zd = json.loads(zf.read("zadanie.json"))
            assert zd["materialy"] == [] and zd["tylko_druki"] is True and zd["druki"]
    s, w = nauczyciel.post("/api/edytor/wczytaj", {"pakiet_b64": base64.b64encode(_pakiet("hgt08-p03-agent")).decode()})
    assert s == 200 and w["klucz"]["zadanie"] == "hgt08-p03-agent"


def test_tylko_localhost(uczen):
    import urllib.request
    r = urllib.request.Request(uczen.base + "/api/zadania", headers={"Host": "example.com"})
    try:
        urllib.request.urlopen(r, timeout=10)
        assert False, "żądanie z innym nagłówkiem Host powinno być odrzucone"
    except urllib.error.HTTPError as e:
        assert e.code == 403


def test_wydruk_po_sprawdzeniu_pdf(nauczyciel):
    """Prawdziwy wydruk PDF przez Edge headless (tymczasowy profil, zamykanie całego drzewa procesów) – dwa razy z rzędu."""
    import shutil
    from pathlib import Path
    import pytest
    if not any(Path(p).exists() for p in (r"C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe",
                                          r"C:\Program Files\Microsoft\Edge\Application\msedge.exe")) and not shutil.which("msedge"):
        pytest.skip("brak Microsoft Edge")
    zid, pid = "hgt07-p02-bieszczady", "2027-05-11T09-00-00"
    a = {"format": "hgt-odpowiedz/1", "zadanie_id": zid, "podejscie_id": pid, "uczen": "Test",
         "rozpoczeto": "2027-05-11T07:00:00Z", "zakonczono": "2027-05-11T09:00:00Z", "czas_s": 7200,
         "odpowiedzi": {"R1.program.d1.0.czas": "8:00", "R1.program.d1.0.opis": "Zbiórka"}}
    assert nauczyciel.post("/api/import-odpowiedzi", a)[0] == 200
    assert nauczyciel.put(f"/api/ocena/{zid}/{pid}", {"format": "hgt-ocena/1", "punkty": {"R.1.1": 0}, "komentarze": {"R.1.1": "brak"},
                                                       "uwagi_pola": {"R1.program.d1.0.czas": "za wcześnie"}})[0] == 200
    opc = {"imie_nazwisko": "Test", "klasa": "", "szkola": "", "egzaminator": "", "materialy": True, "karta": True, "pismo": True}
    for _ in range(2):                                   # drugi wydruk nie może trafić na zablokowany profil Edge
        s, r = nauczyciel.post(f"/api/wydruk/{zid}/{pid}", opc)
        assert s == 200, r
        pdf = Path(r["plik"])
        assert pdf.read_bytes()[:5] == b"%PDF-" and pdf.stat().st_size > 1000
