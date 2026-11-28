"""Wspólne narzędzia do budowania pakietów zadań HGT.07.

Każde zadanie to moduł z funkcją build() -> (zadanie: dict, klucz: dict).
Wartości kalkulacji liczone są tutaj w Decimal, żeby klucz nie zawierał błędów rachunkowych.
"""
from decimal import Decimal, ROUND_HALF_UP, ROUND_CEILING

D = Decimal


def r2(x) -> Decimal:
    return D(x).quantize(D("0.01"), rounding=ROUND_HALF_UP)


def ceil_to(x, step) -> Decimal:
    x, step = D(x), D(step)
    return (x / step).to_integral_value(rounding=ROUND_CEILING) * step


def zl(x) -> str:
    """Format polski: 1 234,56"""
    x = r2(x)
    s = f"{x:,.2f}".replace(",", " ").replace(".", ",")
    return s


# ---------- bloki materiałów ----------

def h(t):
    return {"typ": "h", "tekst": t}


def h3(t):
    return {"typ": "h3", "tekst": t}


def p(t, klasa=None):
    b = {"typ": "p", "tekst": t}
    if klasa:
        b["klasa"] = klasa
    return b


def ul(*pozycje):
    return {"typ": "ul", "pozycje": list(pozycje)}


def tab(naglowki, wiersze, tytul=None):
    b = {"typ": "tabela", "naglowki": naglowki, "wiersze": wiersze}
    if tytul:
        b["tytul"] = tytul
    return b


def dwukol(lewa, prawa):
    return {"typ": "dwukol", "lewa": lewa, "prawa": prawa}


def uwaga(t):
    return {"typ": "uwaga", "tekst": t}


def material(tytul, *bloki, nowa_strona=True, jezyk=None):
    m = {"tytul": tytul, "bloki": list(bloki), "nowa_strona": nowa_strona}
    if jezyk:
        m["jezyk"] = jezyk
    return m


# ---------- elementy druków ----------

def pola(id_, *pola_, tytul=None):
    """pola_: krotki (id, etykieta[, liczba_wierszy])"""
    out = []
    for f in pola_:
        out.append({"id": f[0], "etykieta": f[1], "wiersze": f[2] if len(f) > 2 else 1})
    e = {"typ": "pola", "id": id_, "pola": out}
    if tytul:
        e["tytul"] = tytul
    return e


def kol(id_, naglowek, typ="tekst", szer=None):
    c = {"id": id_, "naglowek": naglowek, "typ": typ}
    if szer:
        c["szer"] = szer
    return c


def tabela(id_, kolumny, wiersze=None, stale=None, razem=None, tytul=None, etykieta_boczna=None):
    """wiersze: liczba wolnych wierszy; stale: lista etykiet pierwszej kolumny (nieedytowalnej).
    razem: lista krotek (id, etykieta) - pola podsumowania pod tabelą."""
    e = {"typ": "tabela", "id": id_, "kolumny": kolumny}
    if stale is not None:
        e["stale"] = stale
    else:
        e["wiersze"] = wiersze or 3
    if razem:
        e["razem"] = [{"id": a, "etykieta": b} for a, b in razem]
    if tytul:
        e["tytul"] = tytul
    if etykieta_boczna:
        e["etykieta_boczna"] = etykieta_boczna
    return e


def program(dni, wiersze=14):
    return {"typ": "program", "id": "program", "dni": dni, "wiersze": wiersze}


def tekst(t):
    return {"typ": "tekst", "tekst": t}


def druk(id_, tytul, *elementy):
    return {"id": id_, "tytul": tytul, "elementy": list(elementy)}


# ---------- kalkulacja: wspólne podsumowanie ----------

def podsumowanie_kalkulacji(marza_proc, vat_proc, dodatkowe=()):
    pozycje = [
        ("suma", "Suma kosztów świadczeń [zł]"),
        ("marza", f"Zakładana marża biura podróży ({marza_proc}%) [zł]"),
        ("vat", f"Podatek VAT ({vat_proc}% od marży) [zł]"),
        ("cena", "Cena całkowita imprezy turystycznej [zł]"),
    ] + list(dodatkowe)
    return pola("podsumowanie", *[(a, b) for a, b in pozycje], tytul="Podsumowanie kalkulacji")


def licz_podsumowanie(suma, marza_proc, vat_proc=23):
    suma = r2(suma)
    marza = r2(suma * D(marza_proc) / 100)
    vat = r2(marza * D(vat_proc) / 100)
    cena = r2(suma + marza + vat)
    return suma, marza, vat, cena


# ---------- klucz ----------

def kryt(id_, opis, uwaga=None):
    k = {"id": id_, "opis": opis}
    if uwaga:
        k["uwaga"] = uwaga
    return k


def rezultat(id_, nazwa, *kryteria, uwagi=None):
    r = {"id": id_, "nazwa": nazwa, "kryteria": list(kryteria)}
    if uwagi:
        r["uwagi"] = uwagi
    return r


KONSEKWENCJA = ("Zasada konsekwencji: punkt przyznaje się także wtedy, gdy wartość jest poprawnie "
                "obliczona na podstawie błędnych danych wpisanych wcześniej w kalkulacji.")

INSTRUKCJA = [
    "Sprawdź, czy arkusz egzaminacyjny jest kompletny (treść zadania, materiały źródłowe, druki).",
    "Zapoznaj się z treścią zadania i materiałami. Masz na to 10 minut – nie wlicza się ich do czasu egzaminu.",
    "Wykonaj zadanie samodzielnie. Wartości w kalkulacji obliczaj sam – aplikacja niczego nie podlicza.",
    "Wszystkie dokumenty sporządź w języku polskim.",
    "Odpowiedzi zapisują się automatycznie. Po zakończeniu pracy naciśnij „Zakończ egzamin”.",
]


# ---------- nowe elementy druków (v2) ----------

def ramowy(dni, daty=None, wiersze=6, id_="ramowy"):
    """Program ramowy: siatka dni bez godzin. daty – lista dat drukowanych w nagłówkach dni (albo None – zdający wpisuje)."""
    e = {"typ": "ramowy", "id": id_, "dni": dni, "wiersze": wiersze}
    if daty:
        e["daty"] = list(daty)
    return e


def luki(id_, *akapity, tytul=None, etykiety=None):
    """Dokument z lukami (umowa, pismo). W akapitach pola {{id:szerokość[:wiersze]}}.
    Akapit od '##' – tytuł (wyśrodkowany, pogrubiony); od '§' – wyśrodkowany nagłówek paragrafu; od '>>' – do prawej."""
    e = {"typ": "luki", "id": id_, "akapity": list(akapity)}
    if tytul:
        e["tytul"] = tytul
    if etykiety:
        e["etykiety"] = etykiety
    return e


# ---------- HGT.08: procedura marży ----------

def vat_od_marzy(marza_brutto, stawka=23):
    """VAT w procedurze marży dla biur podróży: marża brutto × 23/123."""
    return r2(D(marza_brutto) * D(stawka) / (100 + D(stawka)))


INSTRUKCJA_08 = INSTRUKCJA[:2] + [
    "Wykonaj zadanie samodzielnie. Wartości obliczaj sam – aplikacja niczego nie podlicza.",
    "Wszystkie dokumenty sporządź w języku polskim. Kwoty wpisuj z dokładnością do grosza.",
    INSTRUKCJA[-1],
]
