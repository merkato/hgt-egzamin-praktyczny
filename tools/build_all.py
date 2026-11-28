"""Buduje wszystko: pakiety zadań (JSON + PDF + ZIP), dwa programy EXE i paczki do przekazania.

    python tools/build_all.py            # zadania + EXE + paczki (folder dist/ jest tworzony od nowa)
    python tools/build_all.py --bez-zadan

Wynik (dist/):
    HGT_Egzamin_Uczen.exe        – trening, import pakietów, tryb egzaminacyjny (egzamin jednoosobowy); BEZ kluczy
    HGT_Egzamin_Nauczyciel.exe   – ocenianie, klucze, wydruk po sprawdzeniu, wczytywanie odpowiedzi uczniów
    paczki/HGT_Egzamin_uczen.zip, paczki/HGT_Egzamin_nauczyciel.zip
Wymaga: Python 3.12, PyInstaller, Microsoft Edge (PDF).
"""
import subprocess
import sys
import zipfile
from pathlib import Path

R = Path(__file__).resolve().parent.parent
DIST, BUILD = R / "dist", R / "build"
DOCS = R / "docs"
EXE_U, EXE_N = "HGT_Egzamin_Uczen", "HGT_Egzamin_Nauczyciel"


def exe(tryb, nazwa, zadania):
    tmp = BUILD / f"tryb_{tryb}"
    tmp.mkdir(parents=True, exist_ok=True)
    (tmp / "tryb.txt").write_text(tryb, encoding="utf-8")
    cmd = [sys.executable, "-m", "PyInstaller", "--noconfirm", "--onefile", "--windowed", "--name", nazwa,
           "--add-data", f"{R / 'app' / 'web'};web", "--add-data", f"{zadania};zadania", "--add-data", f"{tmp / 'tryb.txt'};.", "--add-data", f"{R / 'VERSION'};.",
           "--distpath", str(DIST), "--workpath", str(BUILD / "pyi" / tryb), "--specpath", str(BUILD), str(R / "app" / "server.py")]
    with open(BUILD / f"pyi_{tryb}.log", "w", encoding="utf-8") as log:
        subprocess.run(cmd, check=True, stdout=log, stderr=subprocess.STDOUT)
    print("OK ", DIST / f"{nazwa}.exe")


def paczki():
    (DIST / "paczki").mkdir(exist_ok=True)
    with zipfile.ZipFile(DIST / "paczki" / "HGT_Egzamin_uczen.zip", "w", zipfile.ZIP_DEFLATED) as z:
        z.write(DIST / f"{EXE_U}.exe", f"HGT_Egzamin_uczen/{EXE_U}.exe")
        z.write(DOCS / "INSTRUKCJA_ucznia.txt", "HGT_Egzamin_uczen/INSTRUKCJA.txt")
        for f in sorted((DIST / "arkusze_pdf").glob("*.pdf")):
            z.write(f, "HGT_Egzamin_uczen/arkusze_pdf/" + f.name)
    with zipfile.ZipFile(DIST / "paczki" / "HGT_Egzamin_nauczyciel.zip", "w", zipfile.ZIP_DEFLATED) as z:
        z.write(DIST / f"{EXE_N}.exe", f"HGT_Egzamin_nauczyciel/{EXE_N}.exe")
        z.write(DOCS / "INSTRUKCJA_nauczyciela.txt", "HGT_Egzamin_nauczyciel/INSTRUKCJA.txt")
        z.write(R / "README.md", "HGT_Egzamin_nauczyciel/README.md")
        for d in sorted(DOCS.glob("*.md")):
            z.write(d, "HGT_Egzamin_nauczyciel/docs/" + d.name)
        for f in sorted((DIST / "dla_nauczyciela" / "klucze_pdf").glob("*.pdf")):
            z.write(f, "HGT_Egzamin_nauczyciel/klucze_pdf/" + f.name)
        for f in sorted((DIST / "arkusze_pdf").glob("*.pdf")):
            z.write(f, "HGT_Egzamin_nauczyciel/arkusze_pdf/" + f.name)
        for f in sorted((DIST / "pakiety_zadan").glob("*.zip")):
            z.write(f, "HGT_Egzamin_nauczyciel/pakiety_zadan_z_kluczem/" + f.name)
        for f in sorted((DIST / "pakiety_zadan_ucznia").glob("*.zip")):
            z.write(f, "HGT_Egzamin_nauczyciel/pakiety_dla_ucznia/" + f.name)
    for n in ("HGT_Egzamin_uczen.zip", "HGT_Egzamin_nauczyciel.zip"):
        print("OK ", DIST / "paczki" / n, f"{(DIST / 'paczki' / n).stat().st_size / 1e6:.1f} MB")


def wyczysc_dist():
    import shutil
    if DIST.exists():
        shutil.rmtree(DIST)
    for d in (BUILD / "zadania", BUILD / "zadania_ucznia"):
        if d.exists():
            shutil.rmtree(d)


def main():
    if "--bez-zadan" not in sys.argv:
        wyczysc_dist()
        subprocess.run([sys.executable, str(R / "tools" / "build_zadania.py")], check=True)
    exe("uczen", EXE_U, BUILD / "zadania_ucznia")
    exe("nauczyciel", EXE_N, BUILD / "zadania")
    paczki()


if __name__ == "__main__":
    main()
