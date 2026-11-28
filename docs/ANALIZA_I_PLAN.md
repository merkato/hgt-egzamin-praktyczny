# Analiza i plan rozwoju – Egzamin HGT

Stan na: listopad 2026, wersja **0.1.1**. Dokument opisuje kierunki rozwoju programu do ćwiczenia części praktycznej egzaminu zawodowego
w kwalifikacjach z obszaru HGT (turystyka), tryb egzaminacyjny oraz publikację w GitHub.

> **Niezależność od CKE.** Program nie jest w żaden sposób związany z Centralną Komisją Egzaminacyjną (CKE) ani z okręgowymi komisjami
> egzaminacyjnymi, nie jest aplikacją oficjalną i nie jest zatwierdzony do użytku podczas egzaminu.
>
> **Arkusze.** Arkusze są autorskie – jedynie wzorowane na arkuszach egzaminacyjnych z lat ubiegłych; nie są materiałami CKE
> i nie stanowią oficjalnych rekomendacji.

## 1. Punkt wyjścia (wersja wstępna)

- Program dla ucznia (trening HGT.07, 5 zadań ze szczegółowym programem imprezy) i osobny program dla nauczyciela
  (ocenianie według klucza, uwagi do pól, czerwone zaznaczanie sekcji za 0 pkt, wydruk „po sprawdzeniu”).
- Technologia: Python (serwer HTTP tylko na 127.0.0.1) + okno Microsoft Edge w trybie aplikacji, jeden plik EXE (PyInstaller).
  Bez instalacji, bez internetu.
- Zadania pisane jako moduły Pythona – kalkulacje w kluczu liczy kod (Decimal), więc klucz nie zawiera błędów rachunkowych.

## 2. Analiza arkuszy z lat ubiegłych

Przejrzane arkusze i klucze z sesji 2022–2025 (publicznie dostępne archiwa arkuszy). Arkusze nie są publikowane w repozytorium –
posłużyły wyłącznie do ustalenia typowych rodzajów dokumentów i sposobu formułowania kryteriów.

### HGT.07 – program ramowy

- Większość arkuszy HGT.07 wymaga **szczegółowego programu** (godziny, kolejne punkty).
- Arkusz ze stycznia 2023 r. (obóz sportowy) wymaga **ramowego programu**: druk to siatka dni („Dzień 1. – data”, „Dzień 2. – data”…)
  z wolnym polem na główne punkty dnia, bez przedziałów czasowych.
- Kryteria oceny programu ramowego dotyczą tego, **w którym dniu** i **w jakiej kolejności względem posiłków** („po obiedzie”,
  „między śniadaniem a obiadem”) występują punkty programu, a nie godzin.

**Wniosek:** element druku `ramowy` (siatka dni) – zrealizowany; zadania HGT.07-P06 i HGT.07-P07.

### HGT.08 – Obsługa klienta oraz rozliczanie imprez i usług turystycznych

Przejrzane arkusze: 2022-06, 2023-01, 2023-06, 2024-01, 2024-06, 2025-01, 2025-06. Typowe rezultaty:

| Rodzaj dokumentu | Wystąpienia (przykłady) |
|---|---|
| umowa o udział w imprezie turystycznej (często fragment, z lukami) | 2022-06, 2023-01, 2023-06, 2024-01, 2025-01 |
| faktura w procedurze marży: zaliczkowa / korygująca | 2023-01, 2024-01, 2024-06, 2025-01 |
| odpowiedź na reklamację | 2024-06, 2025-01 |
| dowód wpłaty KP, polecenie przelewu | 2023-01, 2024-06, 2025-06 |
| umowa zlecenia z pilotem | 2025-01 |
| karta rozliczenia imprezy, teczka imprezy | 2024-06, 2025-06 |
| informacja dla klienta / ulotka / broszura (z materiału obcojęzycznego) | 2022-06, 2023-01, 2023-06, 2024-06 |
| voucher, bilet, faktura za prowizję agencyjną, deklaracja składki na TFG | 2022-06, 2023-06, 2025-06 |

Cechy wspólne: dokumenty z lukami, kryteria wskazujące konkretne pozycje dokumentu, rozliczenia w **procedurze marży**
(VAT = marża brutto × 23/123), faktury korygujące „przed korektą / po korekcie”, zasada konsekwencji.

**Wniosek:** element `luki` (dokument z lukami w tekście) – zrealizowany; zadania HGT.08-P01…P05.

## 3. Zakres wersji 0.1.0

| Obszar | Zawartość |
|---|---|
| Programy | `HGT_Egzamin_Uczen.exe` (bez kluczy; trening, import pakietów, tryb egzaminacyjny) i `HGT_Egzamin_Nauczyciel.exe` (ocenianie, wydruk „po sprawdzeniu”, edytor arkusza). |
| Kwalifikacje | HGT.07 i HGT.08; zadania pogrupowane według kwalifikacji. |
| Druki | pola, tabele (wolne/stałe wiersze, kolumna „X”), program szczegółowy, program ramowy, dokument z lukami. |
| Zadania | 12: HGT.07-P01…P07, HGT.08-P01…P05. Materiały obcojęzyczne: **angielski, niemiecki, hiszpański**. |
| Tryb egzaminacyjny | egzamin jednoosobowy, jeden arkusz wgrany przez nauczyciela, wariant „tylko druki”, wydruk rezultatów z sumą kontrolną, ocenianie tradycyjne – [TRYB_EGZAMINACYJNY.md](TRYB_EGZAMINACYJNY.md). |
| Tworzenie arkuszy | edytor w programie nauczyciela; opis krok po kroku – [TWORZENIE_ARKUSZA.md](TWORZENIE_ARKUSZA.md); format – [FORMAT_PAKIETU.md](FORMAT_PAKIETU.md). |
| Jakość | testy automatyczne (pytest) uruchamiane w GitHub Actions przy każdej zmianie. |

## 4. Tryb egzaminacyjny a dostosowanie warunków egzaminu

**Z taką ideą program jest tworzony:** dla zdającego, który posiada **orzeczenie o potrzebie kształcenia specjalnego**
ze wskazanym **dostosowaniem formy egzaminu** – np. wykonywanie zadania praktycznego na komputerze zamiast pisania ręcznego.

Założenia trybu egzaminacyjnego wynikają z tego celu:
- **egzamin jednoosobowy** – jeden zdający, jeden komputer, członek zespołu nadzorującego stale obecny,
- arkusz wgrywa nauczyciel w chwili rozpoczęcia egzaminu (pełny pakiet albo wariant **„tylko druki”** – gdy zdający ma treść
  zadania i materiały w arkuszu papierowym, a na komputerze jedynie wypełnia druki),
- program niczego nie podpowiada ani nie liczy, nie ma klucza i nie ocenia,
- rezultaty są **drukowane** (wydruk z sumą kontrolną, miejsce na PESEL i podpisy), a egzaminator ocenia wydruk **tradycyjnie**, według zasad oceniania.

Ograniczenia i zastrzeżenia:
- O dostosowaniu warunków i formy przeprowadzania egzaminu decydują **uprawnione organy** na zasadach określonych w przepisach
  i corocznych komunikatach dyrektora CKE. Program nie jest zatwierdzony do użytku podczas egzaminu – jego ewentualne zastosowanie
  zależy wyłącznie od decyzji tych organów.
- Arkusze egzaminacyjne są niejawne do chwili rozpoczęcia egzaminu; przygotowanie pakietu w formacie programu wymagałoby decyzji
  i udziału uprawnionych osób. Format jest opisany publicznie ([FORMAT_PAKIETU.md](FORMAT_PAKIETU.md)), a wariant „tylko druki”
  ogranicza zakres przenoszonych treści do samych druków.
- Dokumentacja programu nie stanowi interpretacji przepisów.

## 5. Plan prac

| Etap | Zakres | Stan |
|---|---|---|
| 1 | Program ramowy, element `luki`, zadania HGT.07 P06–P07 i HGT.08 P01–P03 | zrobione |
| 2 | Tryb egzaminacyjny (egzamin jednoosobowy) + dokumentacja | zrobione |
| 3 | Porządek w repozytorium, `.gitignore`, licencja, dokumentacja formatu | zrobione |
| 3a | Edytor arkusza w programie nauczyciela + opis tworzenia arkusza | zrobione |
| 4 | Publikacja w GitHub: repozytorium `hgt-egzamin-praktyczny`, wydanie **0.1.0** z paczkami EXE w GitHub Releases | zrobione |
| 5 | Podpis cyfrowy EXE (eliminuje ostrzeżenie SmartScreen) – certyfikat code signing | do decyzji (koszt) |
| 6 | Kolejne zadania HGT.08: teczka imprezy (P04), deklaracja składki na TFG i karta rozliczenia wielu imprez (P05); materiały w języku angielskim, niemieckim i hiszpańskim | zrobione |
| 7 | Wariant pakietu „tylko druki” (bez materiałów) na potrzeby egzaminu z arkuszem papierowym | zrobione |
| 8 | Testy automatyczne (spójność pakietów, kalkulacje w kluczach, API serwera) w GitHub Actions | zrobione |
| 9 | Kolejne zadania (HGT.07 i HGT.08), kolejne języki materiałów | propozycja |
| 10 | Automatyczne budowanie EXE i wydań w GitHub Actions (po tagu wersji) | propozycja |

## 6. Ryzyka i zastrzeżenia

- **Brak związku z CKE:** program nie jest w żaden sposób związany z CKE ani z okręgowymi komisjami egzaminacyjnymi,
  nie jest aplikacją oficjalną i nie jest zatwierdzony do użytku podczas egzaminu. Informacja ta jest umieszczona w programie
  (ekrany startowe), na wszystkich wydrukach PDF, w README i w dokumentacji.
- **Arkusze:** wszystkie arkusze są autorskie, jedynie wzorowane na arkuszach egzaminacyjnych z lat ubiegłych; nie są materiałami CKE
  i nie stanowią oficjalnych rekomendacji. Firmy, osoby, ceny i dane kontaktowe są fikcyjne; dane „do zadania” (np. stawki składki na TFG)
  są umowne i oznaczone jako takie.
- **Prawo autorskie:** arkusze CKE nie są publikowane w repozytorium.
- **Bezpieczeństwo kluczy:** program ucznia nie zawiera kluczy; program nauczyciela nie ma hasła – nie instalować go u ucznia.
- **Środowisko:** wymagany Microsoft Edge (Windows 10/11); bez Edge program otwiera domyślną przeglądarkę, a wydruk PDF nie działa.
- **Pliki EXE niepodpisane:** SmartScreen wyświetla ostrzeżenie przy pierwszym uruchomieniu.
