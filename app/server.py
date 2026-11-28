"""Egzamin HGT – trening i tryb egzaminacyjny części praktycznej egzaminu zawodowego (kwalifikacje HGT, np. HGT.07, HGT.08).
Aplikacja lokalna: serwer HTTP (tylko 127.0.0.1) + okno Microsoft Edge w trybie aplikacji. Bez połączeń z internetem.
Dane użytkownika:  %USERPROFILE%\\Documents\\EgzaminHGT\\
    zadania\\<id>\\        – zaimportowane pakiety
    odpowiedzi\\<id>\\     – odpowiedzi ucznia (JSON)
    oceny\\<id>\\          – oceny nauczyciela/rodzica (JSON)
    egzamin\\             – tryb egzaminacyjny (stan.json, pakiet\\ – jeden arkusz bez klucza)
    zadania_nauczyciela\\ – pełne pakiety (z kluczem) zaimportowane w programie nauczyciela
    wydruki\\             – PDF „po sprawdzeniu” (program nauczyciela)
Dwa programy z jednego kodu: wersja ucznia (port 47807, bez kluczy) i nauczyciela (port 47808) – tryb w tryb.txt / HGT_TRYB.
Pakiety zadań wczytywane są także z folderu „zadania” obok pliku EXE (pliki .zip lub foldery).
"""
import hashlib
import io
import json
import secrets
import os
import re
import shutil
import socket
import subprocess
import sys
import threading
import time
import traceback
import webbrowser
import zipfile
from datetime import datetime
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
from urllib.parse import unquote, urlparse

APP_NAME = "EgzaminHGT"
APP_NAME_STARY = "EgzaminHGT07"   # folder danych wersji 1 – przenoszony przy pierwszym uruchomieniu
FROZEN = getattr(sys, "frozen", False)
BUNDLE = Path(getattr(sys, "_MEIPASS", Path(__file__).resolve().parent))
WEB = BUNDLE / "web"


def _tryb():
    """'uczen' – rozwiązywanie zadań; 'nauczyciel' – ocenianie i wydruki. Zapisany w EXE (tryb.txt) albo w HGT_TRYB."""
    t = os.environ.get("HGT_TRYB", "")
    if not t and (BUNDLE / "tryb.txt").exists():
        t = (BUNDLE / "tryb.txt").read_text(encoding="utf-8").strip()
    return "nauczyciel" if t == "nauczyciel" else "uczen"


TRYB = _tryb()


def _wersja():
    for p in (BUNDLE / "VERSION", Path(__file__).resolve().parent.parent / "VERSION"):
        if p.exists():
            return p.read_text(encoding="utf-8").strip()
    return "dev"


WERSJA = _wersja()
UCZEN = TRYB == "uczen"
PORT = 47807 if UCZEN else 47808
_ROOT = Path(__file__).resolve().parent.parent
BUNDLED_ZADANIA = BUNDLE / "zadania" if FROZEN else _ROOT / "build" / ("zadania_ucznia" if UCZEN else "zadania")
EXE_DIR = Path(sys.executable).resolve().parent if FROZEN else Path(__file__).resolve().parent.parent / "dist"


def documents_dir() -> Path:
    try:
        import ctypes
        from ctypes import wintypes
        buf = ctypes.create_unicode_buffer(wintypes.MAX_PATH)
        if ctypes.windll.shell32.SHGetFolderPathW(None, 5, None, 0, buf) == 0 and buf.value:
            return Path(buf.value)
    except Exception:
        pass
    return Path.home() / "Documents"


def _folder_danych() -> Path:
    if os.environ.get("HGT_DATA"):
        return Path(os.environ["HGT_DATA"])
    nowy, stary = documents_dir() / APP_NAME, documents_dir() / APP_NAME_STARY
    if stary.is_dir() and not nowy.exists():
        try:
            stary.rename(nowy)
        except OSError:
            return stary
    return nowy


DATA = _folder_danych()
EGZ = DATA / "egzamin"            # tryb egzaminacyjny: stan.json + pakiet/
for sub in ("zadania", "odpowiedzi", "oceny", "zadania_nauczyciela"):
    (DATA / sub).mkdir(parents=True, exist_ok=True)
LOG = DATA / "log.txt"
ID_RE = re.compile(r"^[a-z0-9][a-z0-9\-_]{1,80}$")
LAST_PING = [time.time()]
MIME = {".html": "text/html; charset=utf-8", ".js": "text/javascript; charset=utf-8", ".css": "text/css; charset=utf-8",
        ".json": "application/json; charset=utf-8", ".pdf": "application/pdf", ".png": "image/png", ".ico": "image/x-icon",
        ".svg": "image/svg+xml"}


def log(msg):
    try:
        with open(LOG, "a", encoding="utf-8") as f:
            f.write(f"{datetime.now():%Y-%m-%d %H:%M:%S} {msg}\n")
    except Exception:
        pass


# ---------------- pakiety zadań ----------------

def _zip_pakiet(path: Path):
    with zipfile.ZipFile(path) as zf:
        z = json.loads(zf.read("zadanie.json").decode("utf-8"))
    return z


def zrodla():
    """Zwraca dict id -> opis źródła {'typ': 'dir'|'zip', 'path': Path, 'zrodlo': str}. Późniejsze nadpisują wcześniejsze."""
    out = {}
    if egz_aktywny():
        z = json.loads((EGZ / "pakiet" / "zadanie.json").read_text(encoding="utf-8"))
        return {z["id"]: {"typ": "dir", "path": EGZ / "pakiet", "zrodlo": "arkusz egzaminacyjny"}}

    def dodaj_dir(d: Path, etyk):
        if not d.is_dir():
            return
        for sub in sorted(d.iterdir()):
            try:
                if sub.is_dir() and (sub / "zadanie.json").exists():
                    z = json.loads((sub / "zadanie.json").read_text(encoding="utf-8"))
                    out[z["id"]] = {"typ": "dir", "path": sub, "zrodlo": etyk}
                elif sub.suffix.lower() == ".zip":
                    z = _zip_pakiet(sub)
                    out[z["id"]] = {"typ": "zip", "path": sub, "zrodlo": etyk}
            except Exception as e:
                log(f"Pominięto pakiet {sub}: {e}")

    dodaj_dir(BUNDLED_ZADANIA, "wbudowane")
    dodaj_dir(EXE_DIR / "zadania", "folder obok programu")
    dodaj_dir(DATA / "zadania", "zaimportowane")
    if not UCZEN:
        dodaj_dir(DATA / "zadania_nauczyciela", "zaimportowane (z kluczem)")
    return out


def czytaj_plik(zrodlo, nazwa):
    if zrodlo["typ"] == "dir":
        p = zrodlo["path"] / nazwa
        return p.read_bytes() if p.exists() else None
    with zipfile.ZipFile(zrodlo["path"]) as zf:
        try:
            return zf.read(nazwa)
        except KeyError:
            return None


def podejscia(zid):
    d = DATA / "odpowiedzi" / zid
    out = []
    if d.is_dir():
        for f in sorted(d.glob("*.json")):
            try:
                a = json.loads(f.read_text(encoding="utf-8"))
                out.append({"id": a.get("podejscie_id", f.stem), "rozpoczeto": a.get("rozpoczeto"),
                            "zakonczono": a.get("zakonczono"), "czas_s": a.get("czas_s", 0), "uczen": a.get("uczen", ""),
                            "oceniono": (DATA / "oceny" / zid / f.name).exists()})
            except Exception:
                pass
    return out


# ---------------- edytor arkusza (program nauczyciela) ----------------

def waliduj_pakiet(z: dict, k: dict | None):
    """Podstawowa walidacja pakietu (pełna – w edytorze i w tools/build_zadania.py). Zwraca listę błędów."""
    bledy = []
    if not ID_RE.match(str(z.get("id", ""))):
        bledy.append("Identyfikator zadania: tylko małe litery, cyfry, „-” i „_” (np. hgt08-p04-gdansk).")
    for pole in ("numer", "tytul", "kwalifikacja", "polecenie"):
        if not str(z.get(pole, "")).strip():
            bledy.append(f"Brak pola „{pole}”.")
    rez = [r.get("id") for r in z.get("rezultaty", [])]
    dr = [d.get("id") for d in z.get("druki", [])]
    if not rez:
        bledy.append("Arkusz musi mieć co najmniej jeden rezultat.")
    if rez != dr:
        bledy.append(f"Rezultaty {rez} i druki {dr} muszą mieć te same identyfikatory w tej samej kolejności.")
    if k is not None and [r.get("id") for r in k.get("rezultaty", [])] != rez:
        bledy.append("Klucz musi mieć rezultaty o tych samych identyfikatorach co arkusz.")
    return bledy


def zapisz_pakiet_edytora(z: dict, k: dict, pdf=True):
    """Zapisuje pakiet nauczyciela w Dokumenty\\EgzaminHGT\\zadania_nauczyciela\\<id>\\ i tworzy PDF arkusza oraz klucza."""
    cel = DATA / "zadania_nauczyciela" / z["id"]
    cel.mkdir(parents=True, exist_ok=True)
    (cel / "zadanie.json").write_text(json.dumps(z, ensure_ascii=False, indent=1), encoding="utf-8")
    (cel / "klucz.json").write_text(json.dumps(k, ensure_ascii=False, indent=1), encoding="utf-8")
    if pdf:
        for nazwa, wyw in (("arkusz", "HGT.arkusz(D.z)"), ("klucz", "HGT.klucz(D.k,D.z)")):
            plik = drukuj_wydruk({"z": z, "k": k}, f"_edytor_{nazwa}", wyw, "pdf")
            shutil.move(str(plik), str(cel / f"{nazwa}.pdf"))
    log(f"Edytor: zapisano {z['id']}")
    return cel


def zip_pakietu(zid: str, wariant: str) -> bytes:
    """wariant: 'nauczyciel' (z kluczem), 'uczen' (bez klucza), 'druki' – pakiet egzaminacyjny tylko z drukami:
    bez materiałów i bez arkusza PDF (zdający ma treść zadania i materiały w arkuszu papierowym)."""
    src = DATA / "zadania_nauczyciela" / zid
    if not (src / "zadanie.json").exists():
        raise ValueError("Najpierw zapisz arkusz w programie.")
    buf = io.BytesIO()
    if wariant == "druki":
        z = json.loads((src / "zadanie.json").read_text(encoding="utf-8"))
        z["materialy"], z["tylko_druki"] = [], True
        with zipfile.ZipFile(buf, "w", zipfile.ZIP_DEFLATED) as zf:
            zf.writestr("zadanie.json", json.dumps(z, ensure_ascii=False, indent=1))
        return buf.getvalue()
    pliki = ("zadanie.json", "arkusz.pdf") if wariant == "uczen" else ("zadanie.json", "klucz.json", "arkusz.pdf", "klucz.pdf")
    with zipfile.ZipFile(buf, "w", zipfile.ZIP_DEFLATED) as zf:
        for n in pliki:
            if (src / n).exists():
                zf.write(src / n, n)
    return buf.getvalue()


def import_zip(data: bytes):
    zf = zipfile.ZipFile(io.BytesIO(data))
    names = set(zf.namelist())
    if "zadanie.json" not in names:
        raise ValueError("Pakiet musi zawierać plik zadanie.json.")
    if not UCZEN and "klucz.json" not in names:
        raise ValueError("To pakiet ucznia (bez klucza). Do oceniania potrzebny jest pełny pakiet z plikiem klucz.json.")
    z = json.loads(zf.read("zadanie.json").decode("utf-8"))
    if "klucz.json" in names:
        json.loads(zf.read("klucz.json").decode("utf-8"))
    zid = z.get("id", "")
    if not ID_RE.match(zid):
        raise ValueError("Nieprawidłowy identyfikator zadania w pakiecie.")
    for k in ("tytul", "rezultaty", "materialy", "druki"):
        if k not in z:
            raise ValueError(f"W zadanie.json brakuje pola „{k}”.")
    cel = DATA / ("zadania" if UCZEN else "zadania_nauczyciela") / zid
    if cel.exists():
        shutil.rmtree(cel)
    cel.mkdir(parents=True)
    # wersja ucznia nie zapisuje klucza, nawet jeśli jest w pakiecie
    for n in (("zadanie.json", "arkusz.pdf") if UCZEN else ("zadanie.json", "klucz.json", "arkusz.pdf", "klucz.pdf")):
        if n in names:
            (cel / n).write_bytes(zf.read(n))
    return z


# ---------------- tryb egzaminacyjny (tylko program ucznia) ----------------
# Egzamin jednoosobowy: jeden zdający, jeden komputer, nauczyciel (członek zespołu nadzorującego) stale obecny.
# Nauczyciel wgrywa JEDEN pakiet arkusza i ustala kod zakończenia. Do czasu zakończenia kodem program pokazuje tylko ten arkusz,
# nie pozwala importować innych zadań ani otwierać innych prac. Po zakończeniu pracy zdający drukuje rezultaty (PDF).

def egz_stan():
    try:
        return json.loads((EGZ / "stan.json").read_text(encoding="utf-8"))
    except Exception:
        return {}


def egz_aktywny():
    return UCZEN and bool(egz_stan().get("aktywny"))


def egz_zapisz(st):
    EGZ.mkdir(parents=True, exist_ok=True)
    tmp = EGZ / "stan.tmp"
    tmp.write_text(json.dumps(st, ensure_ascii=False, indent=1), encoding="utf-8")
    os.replace(tmp, EGZ / "stan.json")


def egz_hash_kodu(kod, sol):
    return hashlib.pbkdf2_hmac("sha256", kod.encode("utf-8"), bytes.fromhex(sol), 100_000).hex()


def egz_start(dane: dict):
    if egz_aktywny():
        raise ValueError("Tryb egzaminacyjny jest już włączony.")
    kod = str(dane.get("kod", ""))
    if len(kod) < 4:
        raise ValueError("Kod zakończenia musi mieć co najmniej 4 znaki.")
    import base64
    zf = zipfile.ZipFile(io.BytesIO(base64.b64decode(dane.get("pakiet_b64", ""))))
    names = set(zf.namelist())
    if "zadanie.json" not in names:
        raise ValueError("Pakiet musi zawierać plik zadanie.json.")
    z = json.loads(zf.read("zadanie.json").decode("utf-8"))
    if not ID_RE.match(z.get("id", "")) or not all(k in z for k in ("tytul", "rezultaty", "materialy", "druki")):
        raise ValueError("Nieprawidłowy pakiet arkusza.")
    pak = EGZ / "pakiet"
    if pak.exists():
        shutil.rmtree(pak)
    pak.mkdir(parents=True)
    for n in ("zadanie.json", "arkusz.pdf"):          # klucza nigdy nie zapisujemy na stanowisku
        if n in names:
            (pak / n).write_bytes(zf.read(n))
    sol = secrets.token_hex(16)
    teraz = datetime.now()
    st = {"aktywny": True, "zadanie_id": z["id"], "kod_arkusza": f"{z.get('kwalifikacja', '')}-{z.get('numer', '')}",
          "tytul": z.get("tytul", ""), "wlaczono": teraz.isoformat(timespec="seconds"),
          "podejscie_id": teraz.strftime("%Y-%m-%dT%H-%M-%S"), "sol": sol, "kod_hash": egz_hash_kodu(kod, sol)}
    egz_zapisz(st)
    log(f"Tryb egzaminacyjny (egzamin jednoosobowy): start {st['kod_arkusza']}")
    return st


def egz_publiczny(st):
    return {k: st.get(k) for k in ("aktywny", "zadanie_id", "kod_arkusza", "tytul", "wlaczono", "podejscie_id")}


def suma_kontrolna(odpowiedzi: dict) -> str:
    """Skrót SHA-256 odpowiedzi (kanoniczny JSON) – drukowany na wydruku, pozwala porównać wydruk z plikiem."""
    txt = json.dumps({k: v for k, v in sorted(odpowiedzi.items()) if str(v).strip()}, ensure_ascii=False, sort_keys=True, separators=(",", ":"))
    return hashlib.sha256(txt.encode("utf-8")).hexdigest()


# ---------------- HTTP ----------------

class H(BaseHTTPRequestHandler):
    server_version = "HGT"

    def log_message(self, *a):
        pass

    def _send(self, code, body=b"", ctype="application/json; charset=utf-8", extra=None):
        if isinstance(body, (dict, list)):
            body = json.dumps(body, ensure_ascii=False).encode("utf-8")
        elif isinstance(body, str):
            body = body.encode("utf-8")
        self.send_response(code)
        self.send_header("Content-Type", ctype)
        self.send_header("Content-Length", str(len(body)))
        self.send_header("Cache-Control", "no-store")
        for k, v in (extra or {}).items():
            self.send_header(k, v)
        self.end_headers()
        self.wfile.write(body)

    def _err(self, code, msg):
        self._send(code, {"blad": msg})

    def _body(self):
        n = int(self.headers.get("Content-Length") or 0)
        return self.rfile.read(n) if n else b""

    def _json(self):
        return json.loads(self._body().decode("utf-8") or "{}")

    def _auth(self):
        return not UCZEN      # część nauczyciela to osobny program – nie wymaga PIN-u; uczeń nie ma dostępu

    def _local_only(self):
        host = (self.headers.get("Host") or "").split(":")[0]
        return host in ("127.0.0.1", "localhost")

    def do_GET(self):
        try:
            self._route("GET")
        except Exception as e:
            log("GET " + self.path + "\n" + traceback.format_exc())
            self._err(500, str(e))

    def do_POST(self):
        try:
            self._route("POST")
        except Exception as e:
            log("POST " + self.path + "\n" + traceback.format_exc())
            self._err(500, str(e))

    def do_PUT(self):
        self.do_POST()

    def _route(self, method):
        if not self._local_only():
            return self._err(403, "Dostęp tylko lokalny")
        path = unquote(urlparse(self.path).path)
        parts = [p for p in path.split("/") if p]

        if not parts or parts[0] != "api":
            rel = "index.html" if not parts else "/".join(parts)
            f = (WEB / rel).resolve()
            if WEB.resolve() not in f.parents and f != WEB.resolve() or not f.is_file():
                return self._err(404, "Nie znaleziono")
            return self._send(200, f.read_bytes(), MIME.get(f.suffix, "application/octet-stream"))

        api = parts[1:]
        if api == ["ping"]:
            LAST_PING[0] = time.time()
            return self._send(200, {"ok": True})

        if api == ["zadania"]:
            lista = []
            for zid, src in sorted(zrodla().items()):
                try:
                    z = json.loads(czytaj_plik(src, "zadanie.json").decode("utf-8"))
                    lista.append({"id": zid, "numer": z.get("numer", ""), "tytul": z.get("tytul", zid),
                                  "kwalifikacja": z.get("kwalifikacja", ""), "nazwa_kwalifikacji": z.get("nazwa_kwalifikacji", ""),
                                  "rezultaty": [r["nazwa"] for r in z.get("rezultaty", [])], "zrodlo": src["zrodlo"],
                                  "ma_pdf": czytaj_plik(src, "arkusz.pdf") is not None, "podejscia": podejscia(zid)})
                except Exception as e:
                    log(f"Błąd listy {zid}: {e}")
            return self._send(200, {"zadania": lista, "folder": str(DATA), "tryb": TRYB, "wersja": WERSJA,
                                    "egzamin": egz_publiczny(egz_stan()) if egz_aktywny() else None})

        # ---- tryb egzaminacyjny ----
        if api[0:1] == ["egzamin"]:
            if not UCZEN:
                return self._err(404, "Tryb egzaminacyjny jest w programie ucznia")
            if api == ["egzamin"] and method == "GET":
                return self._send(200, egz_publiczny(egz_stan()) if egz_aktywny() else {"aktywny": False})
            if api == ["egzamin", "start"] and method == "POST":
                try:
                    st = egz_start(self._json())
                except (ValueError, zipfile.BadZipFile, KeyError, json.JSONDecodeError) as e:
                    return self._err(400, str(e))
                return self._send(200, egz_publiczny(st))
            if api == ["egzamin", "koniec"] and method == "POST":
                st = egz_stan()
                if not st.get("aktywny"):
                    return self._send(200, {"ok": True})
                if egz_hash_kodu(str(self._json().get("kod", "")), st["sol"]) != st["kod_hash"]:
                    time.sleep(1)
                    return self._err(403, "Nieprawidłowy kod zakończenia.")
                st["aktywny"] = False
                st["wylaczono"] = datetime.now().isoformat(timespec="seconds")
                egz_zapisz(st)
                log(f"Tryb egzaminacyjny: koniec {st.get('kod_arkusza')}")
                return self._send(200, {"ok": True})
            if api == ["egzamin", "wydruk"] and method == "POST":
                st = egz_stan()
                if not st.get("aktywny"):
                    return self._err(400, "Tryb egzaminacyjny nie jest włączony.")
                fa = DATA / "odpowiedzi" / st["zadanie_id"] / f"{st['podejscie_id']}.json"
                if not fa.exists():
                    return self._err(404, "Brak zapisanych odpowiedzi.")
                a = json.loads(fa.read_text(encoding="utf-8"))
                info = {"kod_arkusza": st.get("kod_arkusza", ""),
                        "suma": suma_kontrolna(a.get("odpowiedzi", {})), "wydrukowano": datetime.now().isoformat(timespec="seconds")}
                dane = {"z": json.loads((EGZ / "pakiet" / "zadanie.json").read_text(encoding="utf-8")), "a": a, "info": info}
                stem = "egzamin_" + st["podejscie_id"]
                cel = drukuj_wydruk(dane, stem, "HGT.wydrukEgzaminacyjny(D.z,D.a,D.info)", "pdf wynik")
                return self._send(200, {"ok": True, "plik": str(cel), "nazwa": cel.name, "suma": info["suma"]})
            return self._err(404, "Nieznane polecenie")

        if api[0:1] == ["wydruki"] and len(api) == 2 and method == "GET":
            nazwa = api[1]
            if not self._auth() and not nazwa.startswith("egzamin_"):
                return self._err(403, "Dostępne tylko w programie nauczyciela")
            plik = DATA / "wydruki" / nazwa
            if not re.match(r"^[a-z0-9\-_T]+\.pdf$", nazwa) or not plik.is_file():
                return self._err(404, "Brak pliku")
            return self._send(200, plik.read_bytes(), "application/pdf")

        if len(api) >= 2 and api[0] in ("zadanie", "plik", "klucz", "odpowiedz", "ocena", "odpowiedzi", "wydruk"):
            zid = api[1]
            if not ID_RE.match(zid):
                return self._err(400, "Zły identyfikator")
            src = zrodla().get(zid)

            if api[0] == "zadanie" and method == "GET":
                if not src:
                    return self._err(404, "Brak zadania")
                return self._send(200, czytaj_plik(src, "zadanie.json"))

            if api[0] == "plik" and len(api) == 3 and method == "GET":
                nazwa = api[2]
                if nazwa not in ("arkusz.pdf", "klucz.pdf"):
                    return self._err(404, "Nie znaleziono")
                if nazwa == "klucz.pdf" and not self._auth():
                    return self._err(403, "Dostępne tylko w programie nauczyciela")
                data = czytaj_plik(src, nazwa) if src else None
                if not data:
                    return self._err(404, "Brak pliku PDF")
                return self._send(200, data, "application/pdf")

            if api[0] == "klucz" and method == "GET":
                if not self._auth():
                    return self._err(403, "Dostępne tylko w programie nauczyciela")
                data = czytaj_plik(src, "klucz.json") if src else None
                if not data:
                    return self._err(404, "Brak klucza")
                return self._send(200, data)

            if api[0] == "wydruk" and len(api) == 3 and method == "POST":
                if not self._auth():
                    return self._err(403, "Dostępne tylko w programie nauczyciela")
                pid = api[2]
                if not re.match(r"^[0-9T\-]{8,30}$", pid) or not src:
                    return self._err(400, "Zły identyfikator")
                fa = DATA / "odpowiedzi" / zid / f"{pid}.json"
                fo = DATA / "oceny" / zid / f"{pid}.json"
                if not fa.exists():
                    return self._err(404, "Brak odpowiedzi")
                dane = {"z": json.loads(czytaj_plik(src, "zadanie.json").decode("utf-8")),
                        "k": json.loads(czytaj_plik(src, "klucz.json").decode("utf-8")),
                        "a": json.loads(fa.read_text(encoding="utf-8")),
                        "o": json.loads(fo.read_text(encoding="utf-8")) if fo.exists() else {},
                        "opc": self._json()}
                cel = drukuj_wydruk(dane, f"{zid}_{pid}_sprawdzony")
                return self._send(200, {"ok": True, "plik": str(cel), "nazwa": cel.name})

            if api[0] in ("odpowiedz", "ocena") and len(api) == 3:
                pid = api[2]
                if not re.match(r"^[0-9T\-]{8,30}$", pid):
                    return self._err(400, "Zły identyfikator podejścia")
                folder = DATA / ("odpowiedzi" if api[0] == "odpowiedz" else "oceny") / zid
                plik = folder / f"{pid}.json"
                if api[0] == "ocena" and not self._auth():
                    return self._err(403, "Dostępne tylko w programie nauczyciela")
                if method == "GET":
                    if not plik.exists():
                        return self._err(404, "Brak pliku")
                    return self._send(200, plik.read_bytes())
                dane = self._json()
                folder.mkdir(parents=True, exist_ok=True)
                tmp = plik.with_suffix(".tmp")
                tmp.write_text(json.dumps(dane, ensure_ascii=False, indent=1), encoding="utf-8")
                os.replace(tmp, plik)
                return self._send(200, {"ok": True, "plik": str(plik)})

        if api[0:1] == ["edytor"]:
            if UCZEN:
                return self._err(403, "Edytor arkusza jest w programie nauczyciela")
            if api == ["edytor", "wczytaj"] and method == "POST":
                import base64
                try:
                    zf = zipfile.ZipFile(io.BytesIO(base64.b64decode(self._json().get("pakiet_b64", ""))))
                    z = json.loads(zf.read("zadanie.json").decode("utf-8"))
                    k = json.loads(zf.read("klucz.json").decode("utf-8")) if "klucz.json" in zf.namelist() else None
                except (zipfile.BadZipFile, KeyError, json.JSONDecodeError, ValueError) as e:
                    return self._err(400, f"Nie udało się wczytać pakietu: {e}")
                return self._send(200, {"zadanie": z, "klucz": k})
            if api == ["edytor", "zapisz"] and method == "POST":
                d = self._json()
                z, k = d.get("zadanie") or {}, d.get("klucz") or {}
                bledy = waliduj_pakiet(z, k)
                if bledy:
                    return self._err(400, " ".join(bledy))
                cel = zapisz_pakiet_edytora(z, k, pdf=d.get("pdf", True))
                return self._send(200, {"ok": True, "folder": str(cel)})
            if len(api) == 4 and api[1] == "eksport" and method == "GET" and ID_RE.match(api[2]) and api[3] in ("uczen", "nauczyciel", "druki"):
                try:
                    data = zip_pakietu(api[2], api[3])
                except ValueError as e:
                    return self._err(400, str(e))
                return self._send(200, data, "application/zip")
            return self._err(404, "Nieznane polecenie edytora")

        if api == ["import-odpowiedzi"] and method == "POST":
            if not self._auth():
                return self._err(403, "Dostępne tylko w programie nauczyciela")
            try:
                a = self._json()
            except (json.JSONDecodeError, UnicodeDecodeError):
                return self._err(400, "To nie jest plik odpowiedzi (JSON).")
            zid, pid = str(a.get("zadanie_id", "")), str(a.get("podejscie_id", ""))
            if a.get("format") not in ("hgt-odpowiedz/1", "hgt07-odpowiedz/1") or not ID_RE.match(zid) or not re.match(r"^[0-9T\-]{8,30}$", pid):
                return self._err(400, "To nie jest plik odpowiedzi z programu Egzamin HGT.")
            if zid not in zrodla():
                return self._err(400, f"Brak zadania {zid} w programie nauczyciela – najpierw zaimportuj pakiet zadania.")
            folder = DATA / "odpowiedzi" / zid
            folder.mkdir(parents=True, exist_ok=True)
            plik = folder / f"{pid}.json"
            byl = plik.exists()
            plik.write_text(json.dumps(a, ensure_ascii=False, indent=1), encoding="utf-8")
            return self._send(200, {"ok": True, "zadanie_id": zid, "podejscie_id": pid, "uczen": a.get("uczen", ""),
                                    "zakonczono": a.get("zakonczono"), "nadpisano": byl})

        if api == ["import"] and method == "POST":
            if egz_aktywny():
                return self._err(403, "W trybie egzaminacyjnym nie można importować zadań.")
            try:
                z = import_zip(self._body())
            except (ValueError, zipfile.BadZipFile, KeyError, json.JSONDecodeError) as e:
                return self._err(400, f"Nie udało się wczytać pakietu: {e}")
            return self._send(200, {"ok": True, "id": z["id"], "tytul": z.get("tytul")})

        if api == ["otworz-folder"] and method == "POST":
            d = self._json()
            cel = DATA / d.get("podfolder", "")
            cel = cel if cel.resolve().is_relative_to(DATA.resolve()) and cel.exists() else DATA
            os.startfile(str(cel))
            return self._send(200, {"ok": True})

        return self._err(404, "Nieznane polecenie")


# ---------------- uruchomienie ----------------

def znajdz_edge():
    kandydaci = []
    try:
        import winreg
        for root in (winreg.HKEY_LOCAL_MACHINE, winreg.HKEY_CURRENT_USER):
            try:
                with winreg.OpenKey(root, r"SOFTWARE\Microsoft\Windows\CurrentVersion\App Paths\msedge.exe") as k:
                    kandydaci.append(winreg.QueryValue(k, None))
            except OSError:
                pass
    except ImportError:
        pass
    for env in ("ProgramFiles(x86)", "ProgramFiles", "LOCALAPPDATA"):
        base = os.environ.get(env)
        if base:
            kandydaci.append(os.path.join(base, "Microsoft", "Edge", "Application", "msedge.exe"))
    return next((k for k in kandydaci if k and os.path.exists(k)), None)


def otworz_okno(url):
    edge = znajdz_edge()
    if edge:
        profil = Path(os.environ.get("LOCALAPPDATA", str(DATA))) / APP_NAME / ("edge-profil" if UCZEN else "edge-profil-nauczyciel")
        profil.mkdir(parents=True, exist_ok=True)
        args = [edge, f"--app={url}", f"--user-data-dir={profil}", "--no-first-run", "--no-default-browser-check",
                "--disable-features=Translate,msEdgeTranslate", "--lang=pl", "--window-size=1500,950"]
        return subprocess.Popen(args, creationflags=getattr(subprocess, "CREATE_NO_WINDOW", 0))
    webbrowser.open(url)
    return None


_DRUK_LOCK = threading.Lock()


def _zabij_drzewo(proc):
    """Zamyka Edge razem z procesami potomnymi – pozostawione procesy blokowałyby profil kolejnego wydruku."""
    if proc.poll() is not None:
        return
    if os.name == "nt":
        subprocess.run(["taskkill", "/F", "/T", "/PID", str(proc.pid)], stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL,
                       creationflags=getattr(subprocess, "CREATE_NO_WINDOW", 0))
    else:
        proc.kill()
    try:
        proc.wait(5)
    except subprocess.TimeoutExpired:
        pass


def _edge_pdf(edge, src: Path, tmp: Path):
    """Jedno uruchomienie Edge headless --print-to-pdf z osobnym, tymczasowym profilem (żaden inny proces Edge go nie trzyma).
    Zwraca (kod wyjścia albo None, czas w sekundach)."""
    import tempfile
    for stary in Path(tempfile.gettempdir()).glob("hgt-druk-*"):     # profile, których Edge nie zwolnił przy poprzednich wydrukach
        try:
            if time.time() - stary.stat().st_mtime > 600:
                shutil.rmtree(stary, ignore_errors=True)
        except OSError:
            pass
    profil = Path(tempfile.mkdtemp(prefix="hgt-druk-"))
    start = time.time()
    try:
        tmp.unlink(missing_ok=True)
        proc = subprocess.Popen([edge, "--headless=new", "--disable-gpu", "--no-pdf-header-footer", "--run-all-compositor-stages-before-draw",
                                 "--virtual-time-budget=5000", f"--user-data-dir={profil}", "--no-first-run", "--no-default-browser-check",
                                 "--disable-extensions", "--disable-sync", f"--print-to-pdf={tmp}", src.as_uri()],
                                stdin=subprocess.DEVNULL, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL,
                                creationflags=getattr(subprocess, "CREATE_NO_WINDOW", 0))
        # Edge bywa, że nie kończy się od razu po zapisaniu PDF – czekamy na proces ALBO na gotowy plik o stałym rozmiarze
        koniec, rozmiar, stabilny = time.time() + 120, -1, 0
        while time.time() < koniec and proc.poll() is None:
            time.sleep(0.5)
            r = tmp.stat().st_size if tmp.exists() else -1
            stabilny = stabilny + 1 if r > 1000 and r == rozmiar else 0
            rozmiar = r
            if stabilny >= 4:
                break
        kod = proc.poll()
        _zabij_drzewo(proc)
        return kod, time.time() - start
    finally:
        for _ in range(10):              # profil bywa chwilę zablokowany po zamknięciu Edge
            shutil.rmtree(profil, ignore_errors=True)
            if not profil.exists():
                break
            time.sleep(0.3)


def drukuj_wydruk(dane: dict, stem: str, wywolanie="HGT.wydruk(D.z,D.k,D.a,D.o,D.opc)", klasa=None) -> Path:
    """PDF z HTML (render.js + style.css + dane) przez Edge headless.
    Domyślnie: wydruk po sprawdzeniu (program nauczyciela); tryb egzaminacyjny: HGT.wydrukEgzaminacyjny."""
    edge = znajdz_edge()
    if not edge:
        raise RuntimeError("Nie znaleziono Microsoft Edge – potrzebny do utworzenia PDF.")
    out = DATA / "wydruki"
    out.mkdir(parents=True, exist_ok=True)
    js_dane = json.dumps(dane, ensure_ascii=False).replace("</", "<\\/")
    opc = dane.get("opc") or {}
    klasa = klasa or ("pdf wynik" + ("" if opc.get("pismo") is False else " pismo"))
    html = ("<!doctype html><html lang='pl'><head><meta charset='utf-8'><title>Egzamin HGT – wydruk</title><style>" +
            (WEB / "style.css").read_text(encoding="utf-8") + "</style></head><body class='" + klasa + "'><div id='out'></div><script>" +
            (WEB / "render.js").read_text(encoding="utf-8") + "</script><script>var D=" + js_dane +
            ";document.getElementById('out').innerHTML=" + wywolanie + ";</script></body></html>")
    src = out / f"_{stem}.html"
    tmp = out / f"_{stem}.pdf"
    src.write_text(html, encoding="utf-8")
    try:
        with _DRUK_LOCK:                 # jeden wydruk naraz
            for proba in (1, 2):         # druga próba z nowym profilem, gdyby pierwsza się nie udała
                kod, czas = _edge_pdf(edge, src, tmp)
                if tmp.exists() and tmp.stat().st_size >= 1000:
                    break
                log(f"Edge nie utworzył PDF (próba {proba}, kod wyjścia {kod}, {czas:.1f} s)")
            else:
                raise RuntimeError("Edge nie utworzył pliku PDF. Zamknij inne wydruki i spróbuj ponownie; szczegóły w log.txt.")
        cel = out / f"{stem}.pdf"
        try:
            os.replace(tmp, cel)
        except PermissionError:          # poprzedni wydruk otwarty w innym programie
            cel = out / f"{stem}-{datetime.now():%H%M%S}.pdf"
            os.replace(tmp, cel)
    finally:
        src.unlink(missing_ok=True)
    log(f"Wydruk: {cel}")
    return cel


def juz_dziala():
    try:
        with socket.create_connection(("127.0.0.1", PORT), timeout=0.5):
            return True
    except OSError:
        return False


def main():
    url = f"http://127.0.0.1:{PORT}/"
    if juz_dziala():
        otworz_okno(url)
        return
    srv = ThreadingHTTPServer(("127.0.0.1", PORT), H)
    if os.environ.get("HGT_NO_WINDOW"):          # tryb deweloperski: sam serwer
        print(f"Serwer ({TRYB}): {url}  dane: {DATA}", flush=True)
        srv.serve_forever()
        return
    threading.Thread(target=srv.serve_forever, daemon=True).start()
    log(f"Start {WERSJA} ({TRYB}), dane: {DATA}")
    proc = otworz_okno(url)
    LAST_PING[0] = time.time() + 30   # czas na uruchomienie okna
    while True:
        time.sleep(3)
        okno_zamkniete = proc is None or proc.poll() is not None
        if okno_zamkniete and time.time() - LAST_PING[0] > 15:
            break
    srv.shutdown()
    log("Koniec")


if __name__ == "__main__":
    main()
