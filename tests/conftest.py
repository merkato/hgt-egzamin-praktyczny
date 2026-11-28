"""Wspólne przygotowanie testów: zbudowanie pakietów zadań (bez PDF) i uruchamianie serwera programu w trybie ucznia/nauczyciela."""
import json
import os
import socket
import subprocess
import sys
import time
import urllib.error
import urllib.request
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "zadania_src"))
sys.path.insert(0, str(ROOT / "tools"))


@pytest.fixture(scope="session", autouse=True)
def pakiety():
    """build/zadania i build/zadania_ucznia – źródło zadań wbudowanych dla serwera uruchamianego z kodu."""
    subprocess.run([sys.executable, str(ROOT / "tools" / "build_zadania.py"), "--bez-pdf"], check=True,
                   env=dict(os.environ, PYTHONIOENCODING="utf-8"), capture_output=True)
    return ROOT / "build" / "zadania"


class Klient:
    def __init__(self, port):
        self.base = f"http://127.0.0.1:{port}"

    def req(self, metoda, sciezka, dane=None, surowe=None):
        body = surowe if surowe is not None else (json.dumps(dane).encode("utf-8") if dane is not None else None)
        r = urllib.request.Request(self.base + sciezka, data=body, method=metoda,
                                   headers={"Content-Type": "application/octet-stream" if surowe is not None else "application/json"})
        try:
            with urllib.request.urlopen(r, timeout=60) as f:
                tresc = f.read()
                typ = f.headers.get("Content-Type", "")
                return f.status, (json.loads(tresc) if "json" in typ else tresc)
        except urllib.error.HTTPError as e:
            return e.code, json.loads(e.read() or b"{}")

    def get(self, s):
        return self.req("GET", s)

    def post(self, s, d=None, surowe=None):
        return self.req("POST", s, d, surowe)

    def put(self, s, d):
        return self.req("PUT", s, d)


def _serwer(tryb, port, dane, pakiety):
    try:                                   # zajęty port = testy trafiłyby do innego, już działającego programu
        with socket.create_connection(("127.0.0.1", port), timeout=0.5):
            pytest.exit(f"Port {port} jest zajęty przez inny program HGT – zamknij go przed uruchomieniem testów.", returncode=3)
    except OSError:
        pass
    env = dict(os.environ, HGT_NO_WINDOW="1", HGT_TRYB=tryb, HGT_DATA=str(dane), PYTHONIOENCODING="utf-8")
    proc = subprocess.Popen([sys.executable, str(ROOT / "app" / "server.py")], env=env,
                            stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
    koniec = time.time() + 30
    while time.time() < koniec:
        try:
            with socket.create_connection(("127.0.0.1", port), timeout=0.5):
                break
        except OSError:
            time.sleep(0.2)
    else:
        proc.kill()
        raise RuntimeError(f"Serwer {tryb} nie wystartował")
    return proc


@pytest.fixture(scope="session")
def dane(tmp_path_factory):
    return tmp_path_factory.mktemp("dane")


@pytest.fixture(scope="session")
def uczen(dane, pakiety):
    p = _serwer("uczen", 47807, dane, pakiety)
    yield Klient(47807)
    p.kill()


@pytest.fixture(scope="session")
def nauczyciel(dane, pakiety):
    p = _serwer("nauczyciel", 47808, dane, pakiety)
    yield Klient(47808)
    p.kill()
