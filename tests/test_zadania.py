"""Testy zadań: spójność pakietów, powiązania kryteriów z polami, wartości w kluczach (kalkulacje)."""
import importlib
import json
from decimal import Decimal as D

import pytest

from conftest import ROOT

MODULY = sorted(f"{p.parent.name}.{p.stem}" for p in (ROOT / "zadania_src").glob("hgt*/z[0-9][0-9]_*.py"))


def test_sa_zadania_obu_kwalifikacji():
    assert any(m.startswith("hgt07.") for m in MODULY)
    assert any(m.startswith("hgt08.") for m in MODULY)


@pytest.mark.parametrize("modul", MODULY)
def test_zadanie_spojne(modul):
    import build_zadania as bz
    m = importlib.import_module(modul)
    z, k = m.build()
    assert bz.waliduj(z, k) == []
    assert bz.dodaj_mape_pol(z, k, getattr(m, "POLA", None)) == []
    assert z["id"].startswith(z["kwalifikacja"].replace(".", "").lower() + "-")
    ids = [c["id"] for r in k["rezultaty"] for c in r["kryteria"]]
    assert len(ids) == len(set(ids)) and len(ids) >= 20
    for r in k["rezultaty"]:                       # numeracja R.n.1, R.n.2, …
        nr = r["id"][1:]
        assert [c["id"] for c in r["kryteria"]] == [f"R.{nr}.{i}" for i in range(1, len(r["kryteria"]) + 1)]
    for mat in z["materialy"]:
        assert mat.get("jezyk") in (None, "en", "de", "es")


def test_materialy_w_jezykach_obcych():
    jezyki = set()
    for modul in MODULY:
        z, _ = importlib.import_module(modul).build()
        jezyki |= {m["jezyk"] for m in z["materialy"] if m.get("jezyk")}
    assert {"en", "de", "es"} <= jezyki


def _klucz(zid):
    return json.loads((ROOT / "build" / "zadania" / zid / "klucz.json").read_text(encoding="utf-8"))


def _opis(k, kid):
    return next(c["opis"] for r in k["rezultaty"] for c in r["kryteria"] if c["id"] == kid)


@pytest.mark.parametrize("zid, kid, fragment", [
    ("hgt07-p01-mazury", "R.2.18", "689,00 zł"),
    ("hgt07-p06-ustka", "R.2.15", "1 602,00 zł"),
    ("hgt07-p07-szlak-piastowski", "R.2.12", "1 280,00 zł"),
    ("hgt08-p01-torun", "R.5.7", "361,08 zł"),
    ("hgt08-p02-reklamacja", "R.3.6", "1 020,00 zł"),
    ("hgt08-p03-agent", "R.4.5", "1 230,00 zł"),
    ("hgt08-p04-barcelona", "R.1.9", "49 529,80 zł"),
    ("hgt08-p05-rozliczenie", "R.2.8", "3 834,27 zł"),
])
def test_wartosci_w_kluczu(zid, kid, fragment):
    assert fragment in _opis(_klucz(zid), kid)


def test_funkcje_obliczen():
    from common import ceil_to, licz_podsumowanie, r2, vat_od_marzy, zl
    assert vat_od_marzy(D("1931.00")) == D("361.08")
    assert vat_od_marzy(D("1230")) == D("230.00")
    assert ceil_to(D("688.01"), 1) == D("689") and ceil_to(D("1271"), 10) == D("1280")
    assert licz_podsumowanie(D("1000"), 15) == (D("1000.00"), D("150.00"), D("34.50"), D("1184.50"))
    assert r2(D("2.345")) == D("2.35")
    assert zl(D("12345.6")) == "12 345,60"


def test_wzorce_pol():
    import build_zadania as bz
    assert bz.pasuje("R2.noclegi.#", "R2.noclegi.0.cena")
    assert not bz.pasuje("R2.noclegi.#", "R2.noclegi.razem")
    assert bz.pasuje("R1.program.*.data", "R1.program.d2.data")
    assert not bz.pasuje("R3.dane.x", "R3.dane")
