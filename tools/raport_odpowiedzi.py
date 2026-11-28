"""Zestawia odpowiedź ucznia z kluczem – materiał do oceny (dla oceniającego).

Użycie:  python tools/raport_odpowiedzi.py <plik_odpowiedzi.json> [plik_oceny.json]
Wynik:   <plik_odpowiedzi>_raport.md obok pliku odpowiedzi
"""
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent


def main():
    if len(sys.argv) < 2:
        raise SystemExit(__doc__)
    odp_p = Path(sys.argv[1])
    a = json.loads(odp_p.read_text(encoding="utf-8"))
    pak = ROOT / "build" / "zadania" / a["zadanie_id"]
    k = json.loads((pak / "klucz.json").read_text(encoding="utf-8"))
    z = json.loads((pak / "zadanie.json").read_text(encoding="utf-8"))
    ocena = json.loads(Path(sys.argv[2]).read_text(encoding="utf-8")) if len(sys.argv) > 2 else None

    wiersze = [f"# Odpowiedź: {z['kwalifikacja']}-{z['numer']} · {z['tytul']}", "",
               f"- Zdający: {a.get('uczen') or '—'}", f"- Podejście: {a['podejscie_id']}",
               f"- Zakończono: {a.get('zakonczono') or 'NIE'}", f"- Czas pracy: {a.get('czas_s', 0) // 60} min", ""]
    for r in k["rezultaty"]:
        wiersze += [f"## {r['id']} {r['nazwa']}", "", "### Odpowiedź ucznia", ""]
        pola = [c for c in a.get("czytelnie", []) if c["pole"].startswith(r["id"] + ".")]
        if not pola:
            wiersze.append("_(brak wpisów)_")
        for c in pola:
            et = c["etykieta"].split(" / ", 1)[-1]
            wiersze.append(f"- {et}: **{str(c['wartosc']).replace(chr(10), ' ⏎ ')}**")
        uw = {kk: v for kk, v in ((ocena or {}).get("uwagi_pola") or {}).items() if kk.startswith(r["id"] + ".")}
        if uw:
            wiersze += ["", "### Uwagi oceniającego do pól", ""] + [f"- `{kk}`: {v}" for kk, v in uw.items()]
        wiersze += ["", "### Kryteria", "", "| Nr | Kryterium | Ocena | Komentarz |", "|---|---|---|---|"]
        for c in r["kryteria"]:
            rp = "" if not ocena else {1: "1", 0: "0"}.get(ocena.get("punkty", {}).get(c["id"]), "–")
            km = ((ocena or {}).get("komentarze") or {}).get(c["id"], "")
            wiersze.append(f"| {c['id']} | {c['opis']}{' _(' + c['uwaga'] + ')_' if c.get('uwaga') else ''} | {rp} | {km} |")
        wiersze.append("")
    out = odp_p.with_name(odp_p.stem + "_raport.md")
    out.write_text("\n".join(wiersze), encoding="utf-8")
    print(out)


if __name__ == "__main__":
    main()
