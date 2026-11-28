# Egzamin HGT – trening części praktycznej egzaminu zawodowego

Program na Windows do ćwiczenia części praktycznej egzaminu zawodowego w kwalifikacjach z obszaru turystyki:

- **HGT.07** Przygotowanie imprez i usług turystycznych,
- **HGT.08** Obsługa klienta oraz rozliczanie imprez i usług turystycznych.

Zadania są przygotowane na wzór arkuszy CKE (program szczegółowy i ramowy, kalkulacje, umowy, faktury w procedurze marży,
reklamacje, dokumenty kasowe). Uczeń wypełnia druki na komputerze – **program niczego nie podlicza** – a nauczyciel ocenia
pracę według klucza i drukuje „sprawdzony” arkusz. Program ucznia ma też **tryb egzaminacyjny** dla egzaminu jednoosobowego.

> **Ważne – niezależność od CKE.** Program nie jest w żaden sposób związany z Centralną Komisją Egzaminacyjną (CKE) ani z okręgowymi komisjami egzaminacyjnymi, nie jest aplikacją oficjalną i nie jest zatwierdzony do użytku podczas egzaminu.
>
> **Arkusze.** Arkusze są autorskie – jedynie wzorowane na arkuszach egzaminacyjnych z lat ubiegłych; nie są materiałami CKE i nie stanowią oficjalnych rekomendacji. Nazwy firm, osoby, ceny i dane kontaktowe są fikcyjne.

## Dwa programy

| Program | Dla kogo | Co robi |
|---|---|---|
| `HGT_Egzamin_Uczen.exe` | uczeń | zadania do wypełniania, import pakietów, zapis pliku odpowiedzi dla nauczyciela, **tryb egzaminacyjny**; nie zawiera kluczy |
| `HGT_Egzamin_Nauczyciel.exe` | nauczyciel | wczytywanie odpowiedzi uczniów, ocenianie według klucza, czerwone zaznaczanie sekcji za 0 pkt, uwagi do pól, wydruk „po sprawdzeniu”, **edytor arkusza** |

Oba to pojedyncze pliki EXE (ok. 10 MB): bez instalacji, bez internetu. Okno programu to Microsoft Edge w trybie aplikacji.
Pliki do pobrania: zakładka **[Releases](https://github.com/merkato/hgt-egzamin-praktyczny/releases)** – wersja **0.1.0** (paczki `HGT_Egzamin_uczen.zip` i `HGT_Egzamin_nauczyciel.zip`). Historia zmian: [CHANGELOG.md](CHANGELOG.md).

## Jak to wygląda

Zrzuty ekranu z wersji 0.1.0 (zdający i dane są fikcyjne).

**Program ucznia – lista zadań.** Zadania pogrupowane według kwalifikacji; przy zadaniu podejścia zakończone i w toku.

![Program ucznia – lista zadań](docs/img/01_uczen_zadania.png)

**Praca z arkuszem.** Po lewej polecenie i materiały źródłowe, po prawej druki do wypełnienia. Czas biegnie, odpowiedzi zapisują się
automatycznie, a wszystkie wartości kalkulacji uczeń oblicza sam.

![Praca z arkuszem – materiały i kalkulacja](docs/img/02_uczen_arkusz.png)

**HGT.08 – dokument z lukami i materiał obcojęzyczny.** Umowa o udział w imprezie do uzupełnienia, obok oferta hotelu po hiszpańsku.

![HGT.08 – umowa z lukami i materiał po hiszpańsku](docs/img/03_uczen_hgt08_luki.png)

**Program nauczyciela – prace do sprawdzenia.**

![Program nauczyciela – lista prac](docs/img/04_nauczyciel_prace.png)

**Ocenianie według klucza.** Kryteria 1/0 z komentarzem, uwagi do pojedynczych pól; kryterium za 0 pkt zaznacza na czerwono sekcję druku, której dotyczy.

![Ocenianie – kryteria, uwagi i czerwone sekcje](docs/img/05_nauczyciel_ocena.png)

**Wydruk po sprawdzeniu (PDF).** Odpowiedzi „długopisem”, uwagi egzaminatora „odręcznie” na czerwono, sekcje z błędami zaznaczone.

<img src="docs/img/06_wydruk_po_sprawdzeniu.png" alt="Wydruk arkusza po sprawdzeniu" width="640">

**Edytor arkusza.** Materiały, druki i kryteria oceniania w formularzach, podgląd na żywo i sprawdzanie błędów; eksport pakietu
dla nauczyciela, dla ucznia albo w wariancie „tylko druki”.

![Edytor arkusza – dokument z lukami i podgląd](docs/img/07_edytor_arkusza.png)

**Tryb egzaminacyjny (egzamin jednoosobowy).** Jeden arkusz wgrany przez nauczyciela, stały pasek trybu, brak dostępu do innych zadań.

![Tryb egzaminacyjny – ekran startowy](docs/img/08_tryb_egzaminacyjny_start.png)

![Tryb egzaminacyjny – program ramowy](docs/img/09_tryb_egzaminacyjny_arkusz.png)

Zrzuty można odtworzyć poleceniem `python tools\zrzuty_ekranu.py` (po `python tools\build_zadania.py --bez-pdf`).

## Zadania

| Zadanie | Temat | Rezultaty | Kryteria |
|---|---|---|---|
| HGT.07-P01 | Wycieczka szkolna – Giżycko | program szczegółowy, kalkulacja, zamówienie autokaru, rezerwacja rejsu, informacja dla rodziców | 58 |
| HGT.07-P02 | Seniorzy – Cisna, Bieszczady | program szczegółowy, kalkulacja, formularz noclegów i wyżywienia, rezerwacja kolejki, menu | 53 |
| HGT.07-P03 | Grupa z Niemiec – Kraków | program szczegółowy, kalkulacja (EUR), formularz hotelu, rezerwacja Wieliczki, umowa | 55 |
| HGT.07-P04 | Rodziny – Karpacz zimą | program szczegółowy, kalkulacja, formularz hotelu, rezerwacja kolei linowej, zlecenie dla pilota | 54 |
| HGT.07-P05 | Studenci – Białowieża | program szczegółowy, kalkulacja, zamówienie przewodników, rezerwacja muzeum, menu | 49 |
| HGT.07-P06 | Obóz sportowy – Ustka | **program ramowy**, kalkulacja, potwierdzenie zamówienia, zgłoszenie wypoczynku do kuratorium | 41 |
| HGT.07-P07 | Szlak Piastowski – seniorzy | **program ramowy**, kalkulacja, rezerwacja hotelu, informacja dla uczestników | 35 |
| HGT.08-P01 | Wycieczka do Torunia | umowa o udział, umowa zlecenia z pilotem, faktura zaliczkowa (marża), KP, karta rozliczenia | 37 |
| HGT.08-P02 | Reklamacja – Makarska | informacja z tekstu EN, odpowiedź na reklamację, faktura korygująca (marża), polecenie przelewu | 30 |
| HGT.08-P03 | Agent turystyczny – Mikołajki | voucher, bilet autokarowy, ulotka, faktura za prowizję agencyjną | 27 |
| HGT.08-P04 | Barcelona i Costa Brava | **teczka imprezy**, umowa o udział, faktura (marża), informacja z tekstu **hiszpańskiego** | 31 |
| HGT.08-P05 | Rozliczenie października | zestawienie kosztów z faktur **niemieckich**, **karta rozliczenia wielu imprez**, **deklaracja składki na TFG**, przelew | 24 |

## Jak to działa

**Uczeń:** wpisuje imię i nazwisko, wybiera zadanie → po lewej polecenie i materiały, po prawej druki → „Zakończ egzamin” →
„Zapisz plik dla nauczyciela” (plik `.json` w folderze Pobrane). Odpowiedzi zapisują się automatycznie.

**Nauczyciel:** „Wczytaj odpowiedzi ucznia (.json)” → „Oceń” → dla każdego kryterium 1/0 i komentarz. Kryterium za 0 pkt zaznacza
na czerwono sekcję arkusza, której dotyczy. „Wydruk po sprawdzeniu” tworzy PDF jak sprawdzony arkusz (rubryki strony tytułowej,
odpowiedzi „długopisem”, uwagi „odręczne” na czerwono, punkty przy drukach, karta oceny).

**Tryb egzaminacyjny (egzamin jednoosobowy):** nauczyciel wgrywa jeden arkusz i ustala kod; uczeń widzi tylko ten arkusz;
po zakończeniu drukuje się wydruk rezultatów z sumą kontrolną, a ocenianie jest tradycyjne. Opis: [docs/TRYB_EGZAMINACYJNY.md](docs/TRYB_EGZAMINACYJNY.md).

## Dokumentacja

- [docs/ANALIZA_I_PLAN.md](docs/ANALIZA_I_PLAN.md) – analiza arkuszy CKE, kierunki rozwoju, plan prac
- [docs/TRYB_EGZAMINACYJNY.md](docs/TRYB_EGZAMINACYJNY.md) – specyfikacja i procedura trybu egzaminacyjnego
- [docs/TWORZENIE_ARKUSZA.md](docs/TWORZENIE_ARKUSZA.md) – jak przygotować arkusz krok po kroku (edytor, moduł Pythona, ręcznie w JSON)
- [docs/FORMAT_PAKIETU.md](docs/FORMAT_PAKIETU.md) – format pakietu arkusza, pliku odpowiedzi i pliku oceny
- [docs/INSTRUKCJA_ucznia.txt](docs/INSTRUKCJA_ucznia.txt), [docs/INSTRUKCJA_nauczyciela.txt](docs/INSTRUKCJA_nauczyciela.txt)

## Struktura repozytorium

```
app/                serwer (server.py) i interfejs (web/: index.html, app.js, edytor.js, render.js, style.css)
zadania_src/        zadania jako moduły Pythona: hgt07/zNN_*.py, hgt08/zNN_*.py; common.py – wspólne funkcje; mapa_pol.py
tools/              build_zadania.py (pakiety + PDF), build_all.py (zadania + EXE + paczki), raport_odpowiedzi.py,
                    zrzuty_ekranu.py (ilustracje do README, dane demonstracyjne w tools/demo/)
tests/              testy automatyczne (pytest)
docs/               dokumentacja i instrukcje; docs/img/ – zrzuty ekranu
build/, dist/       pliki tworzone podczas budowania (poza repozytorium)
```

## Budowanie

Wymagania: Windows, Python 3.12, `pip install pyinstaller`, Microsoft Edge (generowanie PDF).

```powershell
python tools\build_all.py
```

Wynik w `dist/`: dwa programy EXE, arkusze i klucze PDF, pakiety zadań (z kluczem i dla ucznia) oraz paczki ZIP.

Uruchomienie bez okna (testy): ustaw `HGT_NO_WINDOW=1`, `HGT_TRYB=uczen` albo `nauczyciel`, `HGT_DATA=<folder danych>`
i uruchom `python app\server.py` (uczeń: http://127.0.0.1:47807, nauczyciel: http://127.0.0.1:47808).

## Testy

```powershell
python -m pip install -r requirements-dev.txt
python tools\build_zadania.py --bez-pdf
python -m pytest
```

Testy (spójność pakietów, wartości w kluczach, API programu ucznia i nauczyciela, tryb egzaminacyjny, edytor) uruchamiają się też
automatycznie w GitHub Actions przy każdej zmianie.

## Nowe zadanie

Najprościej: program nauczyciela → **„Edytor arkusza…”** (formularze, podgląd, sprawdzanie błędów, PDF, pakiety ucznia i nauczyciela).
W repozytorium: skopiuj moduł z `zadania_src/hgt07/` lub `zadania_src/hgt08/`, zmień `ID`, treść, druki i klucz; powiązania kryteriów z polami
zapisz w słowniku `POLA` w module. `python tools\build_zadania.py <fragment nazwy>` sprawdza spójność i buduje pakiet. Szczegóły: [docs/TWORZENIE_ARKUSZA.md](docs/TWORZENIE_ARKUSZA.md).

## Dane na komputerze

`%USERPROFILE%\Documents\EgzaminHGT\` – `odpowiedzi\`, `oceny\`, `zadania\`, `zadania_nauczyciela\`, `wydruki\`, `egzamin\`, `log.txt`.
Dane wersji 1 (`Documents\EgzaminHGT07`) są przenoszone automatycznie.

## Ograniczenia

- Program nauczyciela nie ma hasła – chroni go to, że uczeń go nie dostaje. Na komputerze ucznia instaluj tylko program ucznia.
- Pliki EXE nie są podpisane cyfrowo – Windows SmartScreen wyświetla ostrzeżenie przy pierwszym uruchomieniu.
- Materiały obcojęzyczne w zadaniach: angielski, niemiecki, hiszpański.
- Tryb egzaminacyjny nie jest zatwierdzony przez CKE ani przez żaden inny organ. Powstaje z myślą o zdającym z orzeczeniem o potrzebie kształcenia specjalnego, któremu wskazano dostosowanie formy egzaminu – jego użycie zależy wyłącznie od decyzji uprawnionych organów; zob. [analiza](docs/ANALIZA_I_PLAN.md#4-tryb-egzaminacyjny-a-dostosowanie-warunków-egzaminu).

## Licencja

[MIT](LICENSE)
