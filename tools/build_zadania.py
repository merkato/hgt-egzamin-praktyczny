"""Buduje pakiety zadań: JSON + PDF (arkusz, klucz) + ZIP.

Źródła: zadania_src/<kwalifikacja>/zNN_*.py (np. zadania_src/hgt07/z01_mazury.py), każdy moduł ma build() -> (zadanie, klucz).
Użycie:  python tools/build_zadania.py [--bez-pdf] [fragment_nazwy ...]
Wynik:   build/zadania/<id>/{zadanie.json, klucz.json, arkusz.pdf, klucz.pdf}
         dist/pakiety_zadan/<id>.zip      – pakiet do wczytania w aplikacji (Importuj pakiet)
         dist/arkusze_pdf/*.pdf           – arkusze do druku
         dist/dla_nauczyciela/klucze_pdf/*.pdf – zasady oceniania
"""
import importlib
import json
import os
import subprocess
import sys
import zipfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SRC = ROOT / "zadania_src"
WEB = ROOT / "app" / "web"
BUILD = ROOT / "build" / "zadania"
TMP = ROOT / "build" / "tmp"
DIST = ROOT / "dist"
sys.path.insert(0, str(SRC))

EDGE_PATHS = [
    r"C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe",
    r"C:\Program Files\Microsoft\Edge\Application\msedge.exe",
]


def waliduj(z, k):
    bledy = []
    ids_r = [r["id"] for r in z["rezultaty"]]
    ids_d = [d["id"] for d in z["druki"]]
    ids_k = [r["id"] for r in k["rezultaty"]]
    if ids_r != ids_d or ids_r != ids_k:
        bledy.append(f"Niezgodne identyfikatory rezultatów: {ids_r} / druki {ids_d} / klucz {ids_k}")
    kryt = [c["id"] for r in k["rezultaty"] for c in r["kryteria"]]
    if len(kryt) != len(set(kryt)):
        bledy.append("Powtórzone identyfikatory kryteriów")
    for d in z["druki"]:
        el = [e["id"] for e in d["elementy"] if "id" in e]
        if len(el) != len(set(el)):
            bledy.append(f"Powtórzone id elementów w druku {d['id']}")
    for m in z["materialy"]:
        if not m.get("bloki"):
            bledy.append(f"Pusty materiał: {m['tytul']}")
    return bledy


def klucze_pol(z):
    """Wszystkie klucze pól druków (jak HGT.etykiety w render.js)."""
    out = []
    for d in z["druki"]:
        for e in d["elementy"]:
            k0 = f"{d['id']}.{e.get('id')}."
            if e["typ"] == "pola":
                out += [k0 + f["id"] for f in e["pola"]]
            elif e["typ"] == "tabela":
                n = len(e["stale"]) if e.get("stale") else e["wiersze"]
                for i in range(n):
                    out += [f"{k0}{i}.{c['id']}" for j, c in enumerate(e["kolumny"]) if not (e.get("stale") and j == 0)]
                out += [k0 + r["id"] for r in e.get("razem", [])]
            elif e["typ"] == "ramowy":
                for di in range(1, e["dni"] + 1):
                    if not (e.get("daty") and len(e["daty"]) >= di and e["daty"][di - 1]):
                        out.append(f"{k0}d{di}.data")
                    out.append(f"{k0}d{di}.tresc")
            elif e["typ"] == "luki":
                for a in e["akapity"]:
                    out += [k0 + m.group(1) for m in LUKA_RE.finditer(a)]
            elif e["typ"] == "program":
                for di in range(1, e["dni"] + 1):
                    out.append(f"{k0}d{di}.data")
                    for i in range(e["wiersze"]):
                        out += [f"{k0}d{di}.{i}.czas", f"{k0}d{di}.{i}.opis"]
    return out


LUKA_RE = __import__("re").compile(r"\{\{([a-z0-9_]+)(?::(\d+))?(?::(\d+))?\}\}")


def pasuje(wzor, klucz):
    w, k = wzor.split("."), klucz.split(".")
    if len(w) > len(k):
        return False
    for a, b in zip(w, k):
        if a == "*" or a == b or (a == "#" and b.isdigit()):
            continue
        return False
    return True


def dodaj_mape_pol(z, k, mapa_modulu=None):
    """Uzupełnia kryteria o 'pola' (wzorce pól): POLA z modułu albo mapa_pol.MAPA; program R1 – automatycznie z opisu."""
    import re
    from mapa_pol import MAPA
    mapa = mapa_modulu or MAPA.get(z["id"], {})
    el_prog = {d["id"]: e for d in z["druki"] for e in d["elementy"] if e["typ"] in ("program", "ramowy")}
    klucze = klucze_pol(z)
    bledy = []
    for r in k["rezultaty"]:
        for c in r["kryteria"]:
            wz = mapa.get(c["id"])
            if wz is None and r["id"] in el_prog:
                ep = f"{r['id']}.{el_prog[r['id']]['id']}"
                m = re.match(r"Dzie[nń] (\d+)(?: i (\d+))?[:.]", c["opis"])
                if m:
                    wz = [f"{ep}.d{x}" for x in m.groups() if x]
                elif "daty" in c["opis"]:
                    wz = [f"{ep}.*.data"]
                else:
                    wz = [ep]
            if wz is None:
                bledy.append(f"{c['id']}: brak powiązania z polami")
                continue
            for w in wz:
                if w != r["id"] and not any(pasuje(w, x) for x in klucze):
                    bledy.append(f"{c['id']}: wzorzec {w} nie pasuje do żadnego pola")
            c["pola"] = wz
    return bledy


def html_druku(tresc_js):
    css = (WEB / "style.css").read_text(encoding="utf-8")
    js = (WEB / "render.js").read_text(encoding="utf-8")
    return ("<!doctype html><html lang='pl'><head><meta charset='utf-8'><title>HGT.07</title><style>" + css +
            "</style></head><body class='pdf'><div id='out'></div><script>" + js + "</script><script>" + tresc_js +
            "</script></body></html>")


def drukuj_pdf(html: str, cel: Path):
    edge = next((p for p in EDGE_PATHS if os.path.exists(p)), None)
    if not edge:
        raise SystemExit("Nie znaleziono Microsoft Edge – potrzebny do generowania PDF.")
    TMP.mkdir(parents=True, exist_ok=True)
    src = TMP / (cel.stem + "_" + cel.parent.name + ".html")
    src.write_text(html, encoding="utf-8")
    if cel.exists():
        cel.unlink()
    subprocess.run([edge, "--headless=new", "--disable-gpu", "--no-pdf-header-footer", "--run-all-compositor-stages-before-draw",
                    "--virtual-time-budget=5000", f"--print-to-pdf={cel}", src.as_uri()],
                   check=True, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL, timeout=120)
    if not cel.exists():
        raise SystemExit(f"Nie powstał PDF: {cel}")


def zbuduj(modul, pdf=True):
    m = importlib.import_module(modul)
    z, k = m.build()
    bledy = waliduj(z, k) + dodaj_mape_pol(z, k, getattr(m, "POLA", None))
    if bledy:
        raise SystemExit(f"{modul}: " + "; ".join(bledy))
    out = BUILD / z["id"]
    out.mkdir(parents=True, exist_ok=True)
    (out / "zadanie.json").write_text(json.dumps(z, ensure_ascii=False, indent=1), encoding="utf-8")
    (out / "klucz.json").write_text(json.dumps(k, ensure_ascii=False, indent=1), encoding="utf-8")
    zj = json.dumps(z, ensure_ascii=False)
    kj = json.dumps(k, ensure_ascii=False)
    if pdf:
        drukuj_pdf(html_druku(f"var Z={zj};document.getElementById('out').innerHTML=HGT.arkusz(Z);"), out / "arkusz.pdf")
        drukuj_pdf(html_druku(f"var Z={zj},K={kj};document.getElementById('out').innerHTML=HGT.klucz(K,Z);"), out / "klucz.pdf")

    for d in ("pakiety_zadan", "pakiety_zadan_ucznia", "arkusze_pdf", "dla_nauczyciela/klucze_pdf"):
        (DIST / d).mkdir(parents=True, exist_ok=True)
    # pakiet pełny (nauczyciel: z kluczem) i pakiet ucznia (bez klucza)
    with zipfile.ZipFile(DIST / "pakiety_zadan" / f"{z['id']}.zip", "w", zipfile.ZIP_DEFLATED) as zf:
        for n in ("zadanie.json", "klucz.json", "arkusz.pdf", "klucz.pdf"):
            if (out / n).exists():
                zf.write(out / n, n)
    with zipfile.ZipFile(DIST / "pakiety_zadan_ucznia" / f"{z['id']}.zip", "w", zipfile.ZIP_DEFLATED) as zf:
        for n in ("zadanie.json", "arkusz.pdf"):
            if (out / n).exists():
                zf.write(out / n, n)
    uczen = ROOT / "build" / "zadania_ucznia" / z["id"]
    uczen.mkdir(parents=True, exist_ok=True)
    for n in ("zadanie.json", "arkusz.pdf"):
        if (out / n).exists():
            (uczen / n).write_bytes((out / n).read_bytes())
    if pdf:
        slug = z["id"][:5].upper() + "_" + z["id"][6:]   # hgt07-p01-mazury -> HGT07_p01-mazury
        (DIST / "arkusze_pdf" / f"{slug}_arkusz.pdf").write_bytes((out / "arkusz.pdf").read_bytes())
        (DIST / "dla_nauczyciela" / "klucze_pdf" / f"{slug}_klucz.pdf").write_bytes((out / "klucz.pdf").read_bytes())
    n_kr = sum(len(r["kryteria"]) for r in k["rezultaty"])
    print(f"OK  {z['id']:<28} kryteriów: {n_kr}")


def main():
    """Opcja --bez-pdf: bez generowania PDF (np. w testach automatycznych, bez Microsoft Edge)."""
    pdf = "--bez-pdf" not in sys.argv
    wybrane = [a for a in sys.argv[1:] if not a.startswith("--")]
    moduly = sorted(f"{p.parent.name}.{p.stem}" for p in SRC.glob("hgt*/z[0-9][0-9]_*.py"))
    for mod in moduly:
        if wybrane and not any(w in mod for w in wybrane):
            continue
        zbuduj(mod, pdf)


if __name__ == "__main__":
    main()
