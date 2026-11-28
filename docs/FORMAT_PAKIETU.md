# Format pakietu arkusza – Egzamin HGT

Pakiet arkusza to plik `.zip` (kodowanie plików JSON: UTF-8). Ten sam format służy do treningu, do oceniania
i do trybu egzaminacyjnego.

| Plik | Wymagany | Opis |
|---|---|---|
| `zadanie.json` | tak | treść arkusza: polecenie, materiały, druki do wypełnienia |
| `klucz.json` | tylko w programie nauczyciela | zasady oceniania (kryteria) |
| `arkusz.pdf` | nie | arkusz do druku (generowany z `zadanie.json`) |
| `klucz.pdf` | nie | zasady oceniania do druku |

- **Pakiet ucznia / egzaminacyjny:** `zadanie.json` (+ `arkusz.pdf`). Program ucznia nigdy nie zapisuje `klucz.json`.
- **Pakiet nauczyciela:** wszystkie pliki; program nauczyciela odrzuca pakiet bez `klucz.json`.
- **Pakiet „tylko druki”:** sam `zadanie.json` z pustą listą `materialy` i `"tylko_druki": true` – do trybu egzaminacyjnego,
  gdy zdający ma treść zadania i materiały w arkuszu papierowym, a w programie wypełnia tylko druki. Tworzy go edytor
  (przycisk „Tylko druki (.zip)”).

Arkusz można przygotować w **edytorze arkusza** (program nauczyciela) – zob. [TWORZENIE_ARKUSZA.md](TWORZENIE_ARKUSZA.md). Autorzy zadań w repozytorium mogą tworzyć pakiety jako moduły Pythona w `zadania_src/<kwalifikacja>/zNN_nazwa.py` (funkcja `build()` zwraca
`(zadanie, klucz)`) i budować poleceniem `python tools/build_zadania.py` – narzędzie liczy wartości w kluczu, sprawdza spójność
i tworzy pliki PDF oraz ZIP.

## 1. `zadanie.json`

```json
{
  "id": "hgt08-p01-torun",                 // [a-z0-9-_], unikalny; zalecany prefiks kwalifikacji
  "numer": "P01",
  "tytul": "Wycieczka szkolna do Torunia – …",
  "kwalifikacja": "HGT.08",
  "nazwa_kwalifikacji": "Obsługa klienta oraz rozliczanie imprez i usług turystycznych",
  "czas_min": 180,
  "instrukcja": ["…", "…"],                // instrukcja dla zdającego (strona tytułowa)
  "polecenie": "Korzystając z …, sporządź:",
  "rezultaty": [{"id": "R1", "nazwa": "umowę o udział w imprezie turystycznej"}, …],
  "uwagi_polecenia": ["Druki niezbędne do sporządzenia dokumentów znajdują się w arkuszu egzaminacyjnym."],
  "materialy": [ … ],                      // może być pusta lista
  "druki": [ … ],                          // jeden druk na rezultat, id druku = id rezultatu
  "tylko_druki": false                     // opcjonalnie: true – pakiet egzaminacyjny bez materiałów (materiały na papierze)
}
```

### 1.1. Materiały

```json
{"tytul": "Oferta hotelu (fragment)", "nowa_strona": true, "jezyk": "en", "bloki": [ … ]}
```

`jezyk` (opcjonalnie) – kod języka materiału obcojęzycznego (`en`, `de`, `es`, `fr`); program blokuje dla niego tłumaczenie. Bloki:

| `typ` | Pola | Opis |
|---|---|---|
| `h3` | `tekst` | śródtytuł |
| `p` | `tekst`, `klasa` (np. `podpis`) | akapit |
| `ul` | `pozycje[]` | lista punktowana |
| `tabela` | `naglowki[]`, `wiersze[][]`, `tytul` | tabela |
| `dwukol` | `lewa[]`, `prawa[]` | dwie kolumny (nadawca / adresat) |
| `uwaga` | `tekst` | wyróżniona ramka |

W tekstach: `**pogrubienie**`, `<br>` – nowa linia. Inny HTML jest wyświetlany jako tekst.

### 1.2. Druki

```json
{"id": "R2", "tytul": "Kalkulacja ceny imprezy turystycznej", "elementy": [ … ]}
```

Każdy element ma `typ` i `id` (unikalne w druku). Klucz pola odpowiedzi ma postać `<druk>.<element>.<…>`.

| `typ` | Pola | Klucze odpowiedzi |
|---|---|---|
| `pola` | `pola[]`: `{id, etykieta, wiersze}`, `tytul` | `R3.dane.zamawiajacy` |
| `tabela` | `kolumny[]`: `{id, naglowek, typ: "tekst"|"x"}`; `wiersze` (liczba wolnych wierszy) **albo** `stale[]` (etykiety pierwszej kolumny); `razem[]`: `{id, etykieta}`; `tytul` | `R2.noclegi.0.cena`, `R2.noclegi.razem`; kolumna `x` – wartość `"X"` |
| `program` | `dni`, `wiersze` | `R1.program.d1.data`, `R1.program.d1.0.czas`, `R1.program.d1.0.opis` |
| `ramowy` | `dni`, `daty[]` (opcjonalnie – drukowane w nagłówkach), `wiersze` | `R1.ramowy.d1.tresc` (+ `R1.ramowy.d1.data`, gdy brak `daty`) |
| `luki` | `akapity[]`, `tytul`, `etykiety{}` | `R1.umowa.koszt` |
| `tekst` | `tekst` | – (objaśnienie w druku) |

**Element `luki`** – tekst dokumentu z polami w miejscach kropek: `{{id:szerokość}}` (szerokość w znakach) albo
`{{id:szerokość:wiersze}}` (pole wielowierszowe). Akapit zaczynający się od `##` – tytuł dokumentu, od `§` – wyśrodkowany
nagłówek paragrafu, od `>>` – akapit wyrównany do prawej (miejscowość i data, podpis). `etykiety` – czytelne nazwy pól
(trafiają do pliku odpowiedzi).

```json
{"typ": "luki", "id": "umowa", "akapity": [
  "##UMOWA O UDZIAŁ W IMPREZIE TURYSTYCZNEJ nr {{nr:10}}",
  "zawarta w dniu {{data:14}} pomiędzy …",
  "§ 1.",
  "Klient zamawia organizację imprezy: {{rodzaj:24}} …"
], "etykiety": {"nr": "numer umowy", "data": "data zawarcia"}}
```

## 2. `klucz.json`

```json
{
  "zadanie": "hgt08-p01-torun",
  "prog_procent": 75,
  "rezultaty": [
    {"id": "R1", "nazwa": "Umowa o udział w imprezie turystycznej", "uwagi": "…",
     "kryteria": [
       {"id": "R.1.1", "opis": "Nr 18/2027; data zawarcia 08.03.2027 r. …", "uwaga": "Dopuszcza się …",
        "pola": ["R1.umowa.nr", "R1.umowa.data"]}
     ]}
  ]
}
```

- Za każde kryterium 1 pkt; wynik pozytywny od `prog_procent` (domyślnie 75%).
- `pola` – wzorce kluczy pól, których dotyczy kryterium (program nauczyciela zaznacza je na czerwono, gdy kryterium oceniono na 0 pkt).
  Wzorzec to klucz pola albo jego początek; `#` – dowolny numer wiersza, `*` – dowolny segment; wzorzec równy samemu id druku
  (np. `"R1"`) nie podświetla pól. Przykłady: `R2.noclegi.#` (wiersze tabeli bez pól „razem”), `R1.program.*.data`, `R3.dane`.
- Narzędzie budujące sprawdza, czy każde kryterium ma powiązanie i czy wzorce pasują do pól druków.

## 3. Plik odpowiedzi (`hgt-odpowiedz/1`)

Zapisywany przez program ucznia w `Dokumenty\EgzaminHGT\odpowiedzi\<id zadania>\<id podejścia>.json`.

```json
{
  "format": "hgt-odpowiedz/1",
  "zadanie_id": "hgt08-p01-torun", "zadanie_tytul": "…", "kwalifikacja": "HGT.08",
  "podejscie_id": "2027-04-20T09-00-00",
  "uczen": "Jan Kowalski",                  // w trybie egzaminacyjnym: "zdający (tryb egzaminacyjny)"
  "tryb_egzaminacyjny": false,
  "rozpoczeto": "2027-04-20T07:00:00.000Z", "zakonczono": "2027-04-20T09:55:00.000Z", "zapisano": "…",
  "czas_s": 10500, "czas_limit_s": 10800,
  "odpowiedzi": {"R1.umowa.nr": "18/2027", "R3.pojazd.1.x": "X"},
  "czytelnie": [{"pole": "R1.umowa.nr", "etykieta": "R1 / numer umowy", "wartosc": "18/2027"}]
}
```

Program nauczyciela przyjmuje także pliki w formacie wersji 1 (`hgt07-odpowiedz/1`).

## 4. Plik oceny (`hgt-ocena/1`)

Zapisywany przez program nauczyciela w `Dokumenty\EgzaminHGT\oceny\<id zadania>\<id podejścia>.json`.

```json
{
  "format": "hgt-ocena/1", "zadanie_id": "…", "podejscie_id": "…", "oceniajacy": "nauczyciel",
  "punkty": {"R.1.1": 1, "R.1.2": 0},
  "komentarze": {"R.1.2": "brak nazwy klienta"},
  "uwagi_pola": {"R1.umowa.klient": "pełna nazwa gminy"},
  "suma": 31, "max": 37, "procent": 83.8, "wynik": "zdany",
  "wg_rezultatow": {"R1": {"s": 9, "max": 10}},
  "wydruk": {"imie_nazwisko": "…", "klasa": "…", "szkola": "…", "egzaminator": "…", "materialy": true, "karta": true, "pismo": true}
}
```

## 5. Tryb egzaminacyjny – pliki stanu

`Dokumenty\EgzaminHGT\egzamin\stan.json` – `aktywny`, `zadanie_id`, `kod_arkusza`, `tytul`, `wlaczono`, `podejscie_id`,
`sol`, `kod_hash` (PBKDF2-SHA256, 100 000 iteracji); `egzamin\pakiet\` – rozpakowany arkusz (bez klucza).
Szczegóły: [TRYB_EGZAMINACYJNY.md](TRYB_EGZAMINACYJNY.md).
