"""Zrzuty ekranu do README (docs/img/*.png).

Uruchamia oba programy (sam serwer, bez okna) na danych demonstracyjnych z fikcyjnym zdającym, steruje Microsoft Edge
w trybie headless przez protokół DevTools (bez dodatkowych bibliotek) i zapisuje zrzuty ekranu.

    python tools/build_zadania.py --bez-pdf
    python tools/zrzuty_ekranu.py
"""
import base64
import io
import json
import os
import shutil
import socket
import struct
import subprocess
import sys
import time
import urllib.request
import zipfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
OUT = ROOT / "docs" / "img"
WORK = ROOT / "build" / "zrzuty"
SRC = ROOT / "build" / "zadania"
EDGE = r"C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe"
PORT_CDP = 9333
UCZEN = "Jan Kowalski"          # fikcyjny zdający


# ---------------- minimalny klient WebSocket / DevTools ----------------
class CDP:
    def __init__(self, ws_url):
        host, rest = ws_url[len("ws://"):].split("/", 1)
        h, p = host.split(":")
        self.s = socket.create_connection((h, int(p)), timeout=60)
        key = base64.b64encode(os.urandom(16)).decode()
        self.s.sendall((f"GET /{rest} HTTP/1.1\r\nHost: {host}\r\nUpgrade: websocket\r\nConnection: Upgrade\r\n"
                        f"Sec-WebSocket-Key: {key}\r\nSec-WebSocket-Version: 13\r\n\r\n").encode())
        buf = b""
        while b"\r\n\r\n" not in buf:
            buf += self.s.recv(4096)
        assert b" 101 " in buf.split(b"\r\n")[0], buf
        self.reszta = buf.split(b"\r\n\r\n", 1)[1]
        self.nr = 0

    def _czytaj(self, n):
        while len(self.reszta) < n:
            d = self.s.recv(1 << 20)
            if not d:
                raise ConnectionError("połączenie zamknięte")
            self.reszta += d
        d, self.reszta = self.reszta[:n], self.reszta[n:]
        return d

    def _ramka(self):
        dane = b""
        while True:
            b1, b2 = self._czytaj(2)
            n = b2 & 0x7F
            if n == 126:
                n = struct.unpack(">H", self._czytaj(2))[0]
            elif n == 127:
                n = struct.unpack(">Q", self._czytaj(8))[0]
            dane += self._czytaj(n)
            if b1 & 0x80:
                return dane

    def wywolaj(self, metoda, **params):
        self.nr += 1
        tresc = json.dumps({"id": self.nr, "method": metoda, "params": params}).encode()
        maska = os.urandom(4)
        n = len(tresc)
        nagl = bytes([0x81]) + (bytes([0x80 | n]) if n < 126 else bytes([0x80 | 126]) + struct.pack(">H", n) if n < 65536
                                 else bytes([0x80 | 127]) + struct.pack(">Q", n))
        self.s.sendall(nagl + maska + bytes(b ^ maska[i % 4] for i, b in enumerate(tresc)))
        while True:
            m = json.loads(self._ramka())
            if m.get("id") == self.nr:
                if "error" in m:
                    raise RuntimeError(f"{metoda}: {m['error']}")
                return m.get("result", {})

    def js(self, wyr):
        r = self.wywolaj("Runtime.evaluate", expression=wyr, awaitPromise=True, returnByValue=True)
        if "exceptionDetails" in r:
            raise RuntimeError(f"JS: {r['exceptionDetails']}")
        return r.get("result", {}).get("value")

    def czekaj(self, wyr, limit=20):
        koniec = time.time() + limit
        while time.time() < koniec:
            try:
                if self.js(f"!!({wyr})"):
                    time.sleep(0.4)
                    return
            except RuntimeError:
                pass
            time.sleep(0.2)
        raise TimeoutError(wyr + ' | strona: ' + str(self.js('document.body.innerText.slice(0,300)+(document.body.innerText.match(/Mazury[^]{0,500}/)||[''])[0]')))

    def idz(self, url, gotowe="document.querySelector('#app') && document.querySelector('#app').children.length"):
        self.wywolaj("Page.navigate", url=url)
        time.sleep(0.5)
        self.czekaj(gotowe)

    def ekran(self, w, h):
        self.wywolaj("Emulation.setDeviceMetricsOverride", width=w, height=h, deviceScaleFactor=1, mobile=False)

    def zrzut(self, nazwa, clip=None):
        p = {"format": "png"}
        if clip:
            p["clip"] = dict(clip, scale=1)
            p["captureBeyondViewport"] = True
        dane = base64.b64decode(self.wywolaj("Page.captureScreenshot", **p)["data"])
        (OUT / nazwa).write_bytes(dane)
        print(f"  {nazwa}  {len(dane) // 1024} KB")


# ---------------- dane demonstracyjne ----------------
def przygotuj_dane():
    shutil.rmtree(WORK, ignore_errors=True)
    for d in ("uczen", "nauczyciel"):
        (WORK / d / "odpowiedzi").mkdir(parents=True)
    wzor = json.loads((ROOT / "tools" / "demo" / "odpowiedz_mazury.json").read_text(encoding="utf-8"))
    ocena = json.loads((ROOT / "tools" / "demo" / "ocena_mazury.json").read_text(encoding="utf-8"))
    zid = wzor["zadanie_id"]

    def zapisz(katalog, pid, a):
        p = WORK / katalog / "odpowiedzi" / zid / f"{pid}.json"
        p.parent.mkdir(parents=True, exist_ok=True)
        p.write_text(json.dumps(dict(a, podejscie_id=pid, uczen=UCZEN), ensure_ascii=False, indent=1), encoding="utf-8")

    # uczeń: jedno podejście zakończone, jedno w toku
    zapisz("uczen", "2027-03-02T09-00-00", wzor)
    zapisz("uczen", "2027-03-09T09-00-00", dict(wzor, zakonczono=None, czas_s=5420, rozpoczeto="2027-03-09T08:00:00.000Z"))
    # nauczyciel: praca oceniona i praca do oceny
    zapisz("nauczyciel", "2027-03-02T09-00-00", wzor)
    zapisz("nauczyciel", "2027-03-09T09-00-00", dict(wzor, zakonczono="2027-03-09T10:52:00.000Z"))
    o = WORK / "nauczyciel" / "oceny" / zid / "2027-03-02T09-00-00.json"
    o.parent.mkdir(parents=True)
    o.write_text(json.dumps(dict(ocena, podejscie_id="2027-03-02T09-00-00"), ensure_ascii=False, indent=1), encoding="utf-8")


def serwer(tryb, port):
    env = dict(os.environ, HGT_TRYB=tryb, HGT_DATA=str(WORK / tryb), HGT_NO_WINDOW="1")
    p = subprocess.Popen([sys.executable, str(ROOT / "app" / "server.py")], env=env, cwd=ROOT,
                         stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
    for _ in range(100):
        try:
            urllib.request.urlopen(f"http://127.0.0.1:{port}/api/zadania", timeout=2)
            return p
        except OSError:
            time.sleep(0.2)
    p.kill()
    raise RuntimeError(f"serwer {tryb} nie wystartował")


def pakiet(zid):
    buf = io.BytesIO()
    with zipfile.ZipFile(buf, "w") as zf:
        zf.writestr("zadanie.json", (SRC / zid / "zadanie.json").read_text(encoding="utf-8"))
    return base64.b64encode(buf.getvalue()).decode()


def klik(c, sel):
    c.js(f"document.querySelector({json.dumps(sel)}).click(), true")


def main():
    OUT.mkdir(parents=True, exist_ok=True)
    przygotuj_dane()
    procesy = [serwer("uczen", 47807), serwer("nauczyciel", 47808)]
    profil = WORK / "edge"
    edge = subprocess.Popen([EDGE, "--headless=new", "--disable-gpu", f"--remote-debugging-port={PORT_CDP}", f"--user-data-dir={profil}",
                             "--no-first-run", "--hide-scrollbars", "--lang=pl", "about:blank"],
                            stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
    procesy.append(edge)
    try:
        for _ in range(100):
            try:
                strony = json.load(urllib.request.urlopen(f"http://127.0.0.1:{PORT_CDP}/json/list", timeout=2))
                ws = next(s["webSocketDebuggerUrl"] for s in strony if s["type"] == "page")
                break
            except (OSError, StopIteration):
                time.sleep(0.2)
        c = CDP(ws)
        c.wywolaj("Page.enable")
        c.ekran(1440, 900)
        U, N = "http://127.0.0.1:47807/", "http://127.0.0.1:47808/"

        # 1. Program ucznia – lista zadań
        c.idz(U)
        c.js(f"localStorage.setItem('hgt-uczen', {json.dumps(UCZEN)}); true")
        c.idz(U, "document.querySelector('[data-kont]')")
        c.zrzut("01_uczen_zadania.png")

        # 2. Program ucznia – praca z arkuszem (materiały + druk), podejście w toku
        klik(c, "[data-kont]")
        c.czekaj("document.querySelector('#prawy .druk, #prawy table, #prawy input')")
        c.js("var b=document.querySelectorAll('#zl [data-l]'); b[Math.min(1,b.length-1)].click(); true")
        c.js("var b=document.querySelectorAll('#zp [data-p]'); b[Math.min(1,b.length-1)].click(); true")
        time.sleep(0.6)
        c.zrzut("02_uczen_arkusz.png")

        # 3. HGT.08 – dokument z lukami i materiał po hiszpańsku
        c.idz(U, "document.querySelector('[data-nowe=\"hgt08-p04-barcelona\"]')")
        klik(c, "[data-nowe='hgt08-p04-barcelona']")
        c.czekaj("document.querySelector('#zp [data-p]')")
        c.js("var b=[...document.querySelectorAll('#zl [data-l]')].find(x=>/hiszp|es\\b|Hotel|Cuatro|oferta/i.test(x.textContent+x.title))"
             "||document.querySelectorAll('#zl [data-l]')[1]; b.click(); true")
        c.js("var b=[...document.querySelectorAll('#zp [data-p]')].find(x=>/[Uu]mow/.test(x.title))||document.querySelectorAll('#zp [data-p]')[1];"
             " b.click(); true")
        time.sleep(0.6)
        c.zrzut("03_uczen_hgt08_luki.png")

        # 4. Program nauczyciela – lista prac
        c.idz(N, "document.querySelector('[data-o]')")
        c.zrzut("04_nauczyciel_prace.png")

        # 5. Ocenianie – kryteria, punkty, uwagi do pól
        klik(c, "[data-o$='2027-03-02T09-00-00']")
        c.czekaj("document.querySelector('#zl [data-r]')")
        c.js("var b=[...document.querySelectorAll('#zl [data-r]')].find(x=>/\\((\\d+)\\/(\\d+)\\)/.test(x.textContent) && "
             "x.textContent.match(/\\((\\d+)\\/(\\d+)\\)/)[1]!==x.textContent.match(/\\((\\d+)\\/(\\d+)\\)/)[2]); if(b) b.click(); true")
        time.sleep(0.6)
        c.js("var e=document.querySelector('#lewy .z-uwaga, #lewy .z-blad, #lewy .el-blad'); if(e) e.scrollIntoView({block:'center'}); true")
        time.sleep(0.4)
        c.zrzut("05_nauczyciel_ocena.png")

        # 6. Wydruk po sprawdzeniu (pierwsze strony, tak jak w PDF)
        c.ekran(900, 1200)
        c.js("""(async()=>{const A=HGTApp.api, zid='hgt07-p01-mazury', pid='2027-03-02T09-00-00';
          const [z,k,a,o]=await Promise.all([A('GET','/api/zadanie/'+zid),A('GET','/api/klucz/'+zid),A('GET','/api/odpowiedz/'+zid+'/'+pid),A('GET','/api/ocena/'+zid+'/'+pid)]);
          document.body.className='wynik pismo'; document.body.innerHTML='<div id="out" style="background:#fff;padding:24px 32px">'+HGT.wydruk(z,k,a,o,o.wydruk||{})+'</div>';
          await document.fonts.ready; return true;})()""")
        time.sleep(1.0)
        y = c.js("var e=document.querySelector('#out .el-blad')||document.querySelector('#out .z-blad, #out .z-uwaga'); e? Math.max(0, e.getBoundingClientRect().top+scrollY-60):0")
        c.zrzut("06_wydruk_po_sprawdzeniu.png", {"x": 0, "y": y, "width": 900, "height": 1100})
        c.ekran(1440, 900)

        # 7. Edytor arkusza
        c.idz(N, "document.querySelector('[data-edytuj=\"hgt08-p04-barcelona\"]')")
        klik(c, "[data-edytuj='hgt08-p04-barcelona']")
        c.czekaj("document.querySelector('.ed-podglad, .edytor, [class^=ed-]')")
        c.js("var b=[...document.querySelectorAll('button')].find(x=>x.textContent.trim()==='OK'); if(b) b.click(); true")
        time.sleep(0.4)
        c.js(r"var b=[...document.querySelectorAll('button, a, div')].reverse().find(x=>/^R\.2 Umowa/.test(x.textContent.trim())); if(b) b.click(); true")
        time.sleep(0.8)
        c.zrzut("07_edytor_arkusza.png")

        # 8. Tryb egzaminacyjny (egzamin jednoosobowy) – ekran startowy i praca z arkuszem
        r = urllib.request.Request(U + "api/egzamin/start", data=json.dumps({"pakiet_b64": pakiet("hgt07-p06-ustka"), "kod": "demo-4321"}).encode(),
                                   headers={"Content-Type": "application/json"}, method="POST")
        urllib.request.urlopen(r, timeout=10)
        c.idz(U, "document.querySelector('[data-rozpocznij]')")
        c.zrzut("08_tryb_egzaminacyjny_start.png", {"x": 0, "y": 0, "width": 1440, "height": 400})
        klik(c, "[data-rozpocznij]")
        c.czekaj("document.querySelector('#zp [data-p]')")
        c.js("var b=document.querySelectorAll('#zp [data-p]'); [...b].find(x=>/[Pp]rogram/.test(x.title))?.click(); true")
        time.sleep(0.4)
        c.js(r"""var t=[...document.querySelectorAll('#prawy textarea')], w=[
          'przyjazd do Ustki, zakwaterowanie w ośrodku\nobiad\ntrening na boisku\nkolacja, spotkanie organizacyjne',
          'śniadanie\ntrening na plaży\nobiad\nzwiedzanie latarni morskiej\nkolacja',
          'śniadanie\nwycieczka rowerowa do Orzechowa\nobiad\nzajęcia na basenie\nkolacja, ognisko'];
          w.forEach((v,i)=>{ if(t[i]){ t[i].value=v; t[i].dispatchEvent(new Event('input',{bubbles:true})); } }); true""")
        time.sleep(0.6)
        c.zrzut("09_tryb_egzaminacyjny_arkusz.png")
    finally:
        for p in procesy:
            p.kill()


if __name__ == "__main__":
    main()
