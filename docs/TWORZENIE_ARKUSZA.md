# Jak przygotować arkusz – krok po kroku

Arkusz w programie Egzamin HGT to **pakiet**: treść (`zadanie.json`) i zasady oceniania (`klucz.json`). Można go przygotować na trzy sposoby:

| Sposób | Dla kogo | Zalety |
|---|---|---|
| **A. Edytor arkusza** (program nauczyciela) | nauczyciel | formularze, podgląd na żywo, sprawdzanie błędów, PDF i pakiety jednym przyciskiem |
| **B. Moduł Pythona** (`zadania_src/`) | autor zadań w repozytorium | kalkulacje w kluczu liczy program – brak pomyłek rachunkowych; budowanie wszystkich zadań naraz |
| **C. Ręcznie w JSON** | każdy, kto zna format | wystarczy edytor tekstu; pełna kontrola |

Format plików opisuje [FORMAT_PAKIETU.md](FORMAT_PAKIETU.md). Ten dokument prowadzi przez przygotowanie arkusza od pomysłu do pakietu.

---

## 1. Zaplanuj arkusz (niezależnie od sposobu)

Zanim zaczniesz pisać, przygotuj na kartce cztery listy – tak buduje się arkusze CKE:

1. **Rezultaty** – dokumenty, które sporządza zdający (zwykle 4–6), np. „umowa o udział w imprezie turystycznej”,
   „faktura korygująca – procedura marży”. Każdy rezultat = jeden **druk** = jedna grupa **kryteriów**.
2. **Dane wyjściowe** – wszystkie wartości, które mają się znaleźć w dokumentach: nazwy, adresy, daty, ceny, liczby osób.
   Ustal je najpierw i **policz wyniki** (kalkulacje, marże, VAT, terminy), bo z nich powstanie klucz.
3. **Materiały** – z czego zdający ma te dane odczytać: zamówienie klienta, oferta obiektu, cennik, zasady obowiązujące w biurze,
   tekst w języku obcym. Każda wartość z klucza musi wynikać z materiałów (wprost albo z obliczeń/zasad).
4. **Pułapki** – 3–6 miejsc, w których trzeba pomyśleć: bilet bezpłatny dla opiekuna, sezon wysoki i niski, kolacja zastąpiona ogniskiem,
   kurs autobusu niekursujący w święto, VAT od marży 23/123 zamiast 23%. To one różnicują wyniki.

Zasady, które warto zachować:

- daty i dni tygodnia muszą się zgadzać z kalendarzem; terminy liczone „X dni od…” – policz i zapisz w kluczu,
- firmy, osoby, numery kont i NIP – **fikcyjne**,
- liczba kryteriów: ok. 25–60; każde kryterium = 1 punkt i dotyczy jednej, sprawdzalnej rzeczy,
- przy wartościach wynikających z wcześniejszych obliczeń dopisz **zasadę konsekwencji** (punkt także za poprawne obliczenie na błędnych danych).

## 2. Dobierz typ druku do dokumentu

| Dokument w arkuszu CKE | Element w programie | Uwagi |
|---|---|---|
| program szczegółowy (godziny) | `program` | dni × wiersze; kolumny „przedział czasowy” i „punkty programu” |
| program ramowy (dni, bez godzin) | `ramowy` | siatka dni; daty można wydrukować w nagłówkach |
| kalkulacja ceny | kilka elementów `tabela` (noclegi, wyżywienie, transport, bilety…) + `pola` (suma, marża, VAT, cena) | wolne wiersze – zdający sam wpisuje pozycje |
| formularz zamówienia / rezerwacji | `pola` + `tabela` ze **stałymi wierszami** i kolumną `x` | kolumna `x` – kratka „właściwe zaznaczyć X” |
| umowa, odpowiedź na reklamację, pismo, potwierdzenie | `luki` | tekst dokumentu z polami w miejscu kropek |
| faktura, faktura korygująca | `pola` (nagłówek, strony) + `tabela` (pozycje; „przed korektą / po korekcie” jako stałe wiersze) + `pola` (słownie, forma zapłaty) | |
| KP, polecenie przelewu, voucher, bilet | `pola` | |
| karta rozliczenia imprezy | `tabela` ze stałymi wierszami (pozycje kosztów) i polem „razem” + `pola` (przychód, marża, VAT) | |
| informacja dla klienta z tekstu obcojęzycznego | `tabela` ze stałymi wierszami (nazwy atrakcji) i kolumnami opisowymi | materiał z `jezyk: "en"` |

## 3. Sposób A – edytor arkusza (zalecany)

Program nauczyciela → **„Edytor arkusza…”** (nowy arkusz) albo przy zadaniu **„Edytuj”** (na podstawie istniejącego).
Okno ma trzy kolumny: **nawigacja** (dane, materiały, rezultaty, lista błędów) · **formularz** · **podgląd**.

### Krok 1. Dane arkusza

- **Identyfikator** – unikalny, np. `hgt08-p04-gdansk` (małe litery, cyfry, „-”). Ten sam identyfikator = nadpisanie zadania.
- **Numer**, **tytuł**, **kwalifikacja** (HGT.07 / HGT.08 / inna), **czas**.
- **Polecenie** – sam wstęp („Korzystając z …, sporządź:”). Listę dokumentów program dopisze z nazw rezultatów.
- Instrukcja dla zdającego i uwagi pod poleceniem – gotowe, można zmienić. **Próg** – domyślnie 75%.

### Krok 2. Materiały

„+” przy **Materiały** dodaje materiał. W materiale dodajesz bloki: akapit, śródtytuł, lista, tabela, dwie kolumny (nadawca/adresat), ramka.
Zapis w polach wielowierszowych:

- lista – **jedna pozycja w wierszu**,
- tabela – nagłówki oddzielone `|`, a każdy wiersz tabeli w osobnej linii, komórki oddzielone `|`:
  ```
  Pokój | Cena za noc
  1-osobowy | 100,00 zł
  2-osobowy | 150,00 zł
  ```
- w tekście: `**pogrubienie**`, `<br>` – nowa linia.

Materiał w języku obcym oznacz w polu **Język obcy** – program wyłączy dla niego tłumaczenie.

### Krok 3. Rezultaty i druki

„+” przy **Rezultaty** dodaje rezultat (R1, R2…). W rezultacie: **nazwa w poleceniu** (biernik: „umowę o udział…”),
**tytuł druku**, a w zakładce **Druk – elementy** – elementy druku. Zapis w formularzach elementów:

**Pola formularza** – w każdym wierszu `id | etykieta | liczba wierszy` (liczba wierszy opcjonalnie):
```
nr | Numer faktury
nabywca | Nabywca (nazwa, adres, NIP) | 3
```
Puste `id` (np. ` | Termin płatności`) – program utworzy je z etykiety.

**Tabela** – kolumny `id | nagłówek | x` (trzecia część `x` = kolumna do zaznaczania); potem **liczba wolnych wierszy**
albo **wiersze stałe** (etykiety pierwszej kolumny, jedna w wierszu – wtedy pierwsza kolumna jest opisem, nie polem);
**pola „razem”** – `id | etykieta`:
```
rodzaj | Rodzaj pokoju
liczba | Liczba pokoi
wartosc | Wartość brutto [zł]
```

**Dokument z lukami** – każdy akapit w osobnej linii; pole to `{{id:szerokość}}` albo `{{id:szerokość:wiersze}}`:
```
##UMOWA ZLECENIA nr {{nr:8}}
>>{{miejsce:14}}, {{data:12}}
zawarta pomiędzy {{zleceniodawca:60:2}} a {{zleceniobiorca:30}}
§ 1.
Zleceniobiorca wykona usługę {{usluga:16}} w terminie {{termin:16}}.
```
`##` – tytuł dokumentu, `§` – wyśrodkowany nagłówek paragrafu, `>>` – akapit do prawej (miejscowość i data, podpis).
W polu **Nazwy pól** wpisz czytelne nazwy (`nr | numer umowy`) – trafią do pliku odpowiedzi i ułatwią ocenianie.

**Program szczegółowy** – liczba dni i wierszy. **Program ramowy** – liczba dni, wysokość pola, opcjonalnie daty (jedna w wierszu).
**Objaśnienie** – krótki tekst w druku (np. „Wypełnia biuro podróży”).

Kolejność elementów zmieniasz strzałkami ↑ ↓, usuwasz przyciskiem ✕. Podgląd pokazuje druk tak, jak zobaczy go zdający
(można go wypełnić na próbę).

### Krok 4. Kryteria oceniania

Zakładka **Kryteria oceniania** w rezultacie:

1. **Dodaj kryterium**; numer (R.2.5) nadaje się automatycznie i przenumerowuje przy przesuwaniu.
2. **Opis** – wartość oczekiwana tak, jak w kluczu CKE: „Marża 15%: 4 862,63 zł oraz VAT 23% od marży: 1 118,40 zł”.
3. **Uwaga** – dopuszczalne zapisy, zasada konsekwencji (przycisk **„Wstaw zasadę konsekwencji do zaznaczonego”**).
4. **Pola** – przycisk **„Wybierz…”** pokazuje wszystkie pola druku; zaznacz te, których dotyczy kryterium
   (albo cały element, wszystkie wiersze tabeli, dzień programu). Kliknięte kryterium podświetla swoje pola w podglądzie –
   tak oceniający zobaczy czerwone zaznaczenie przy 0 pkt.

### Krok 5. Sprawdzenie, zapis i pakiety

- Lista **Sprawdzenie** (po lewej) pokazuje **błędy** (blokują zapis: puste opisy, powtórzone identyfikatory, wzorce pól
  niepasujące do druku…) i **uwagi** (np. kryterium bez powiązania z polami).
- **Zapisz w programie** – arkusz pojawia się na liście prac programu nauczyciela; program tworzy też PDF arkusza i klucza
  (`Dokumenty\EgzaminHGT\zadania_nauczyciela\<id>\`).
- **Pakiet ucznia (.zip)** – bez klucza: do importu w programie ucznia albo do **trybu egzaminacyjnego**.
- **Tylko druki (.zip)** – pakiet egzaminacyjny bez materiałów (materiały i polecenie zdający ma na papierze).
- **Pakiet nauczyciela (.zip)** – z kluczem: kopia zapasowa, przekazanie innemu nauczycielowi. Nie dawaj go uczniom.
- Niezapisane zmiany są chronione szkicem – po ponownym otwarciu edytora program zaproponuje jego przywrócenie.

## 4. Sposób B – moduł Pythona

1. Skopiuj podobne zadanie, np. `zadania_src/hgt08/z01_torun_rozliczenie.py` → `zadania_src/hgt08/z04_gdansk.py`.
2. Zmień `ID` (np. `hgt08-p04-gdansk`). Na początku `build()` policz wartości klucza w `Decimal` (`D("420.00")`, `r2()`, `ceil_to()`,
   `vat_od_marzy()`, `licz_podsumowanie()` – zob. `zadania_src/common.py`).
3. Zbuduj treść funkcjami: materiały – `material(tytul, h3(), p(), ul(), tab(), dwukol(), uwaga(), jezyk="en")`;
   druki – `druk(id, tytul, pola(), tabela(kol(), …), luki(), program(), ramowy())`.
4. Klucz: `rezultat("R1", nazwa, kryt("R.1.1", f"… {zl(wartosc)} zł", KONSEKWENCJA), …)` – wartości wstawiaj z obliczeń (`zl()` formatuje „1 234,56”).
5. Na końcu modułu słownik `POLA = {"R.1.1": ["R1.umowa.nr", …]}` – powiązanie kryteriów z polami
   (kryteria programu R1 typu „Dzień 2: …” program przypisze sam).
6. `python tools\build_zadania.py gdansk` – sprawdza spójność (identyfikatory, wzorce pól) i tworzy `build/zadania/<id>/`
   (JSON, PDF) oraz pakiety w `dist/`. `python tools\build_all.py` buduje wszystko z programami EXE.

## 5. Sposób C – ręcznie w JSON

1. Utwórz folder z plikami `zadanie.json` i `klucz.json` (UTF-8). Najkrótszy poprawny przykład:

```json
{
  "id": "hgt08-p91-kp", "numer": "P91", "tytul": "Dowód wpłaty KP", "kwalifikacja": "HGT.08",
  "nazwa_kwalifikacji": "Obsługa klienta oraz rozliczanie imprez i usług turystycznych", "czas_min": 60,
  "instrukcja": ["Wykonaj zadanie samodzielnie."],
  "polecenie": "Korzystając z informacji o wpłacie, sporządź:",
  "rezultaty": [{"id": "R1", "nazwa": "dowód wpłaty KP"}],
  "uwagi_polecenia": [],
  "materialy": [{"tytul": "Informacja o wpłacie", "nowa_strona": false, "bloki": [
    {"typ": "p", "tekst": "09.04.2027 r. Anna Lis wpłaciła w kasie biura **350,00 zł** za wycieczkę do Torunia."}]}],
  "druki": [{"id": "R1", "tytul": "Dowód wpłaty KP", "elementy": [
    {"typ": "pola", "id": "kp", "pola": [
      {"id": "data", "etykieta": "Data", "wiersze": 1},
      {"id": "od_kogo", "etykieta": "Od kogo", "wiersze": 2},
      {"id": "kwota", "etykieta": "Kwota [zł]", "wiersze": 1}]}]}]
}
```

```json
{
  "zadanie": "hgt08-p91-kp", "prog_procent": 75,
  "rezultaty": [{"id": "R1", "nazwa": "Dowód wpłaty KP", "kryteria": [
    {"id": "R.1.1", "opis": "Data: 09.04.2027 r.", "pola": ["R1.kp.data"]},
    {"id": "R.1.2", "opis": "Od kogo: Anna Lis", "pola": ["R1.kp.od_kogo"]},
    {"id": "R.1.3", "opis": "Kwota: 350,00 zł", "pola": ["R1.kp.kwota"]}]}]
}
```

2. Spakuj oba pliki do `.zip` (pliki w katalogu głównym archiwum, nie w podfolderze).
3. Wczytaj pakiet w edytorze (**„Wczytaj pakiet (.zip)”**) – lista **Sprawdzenie** wskaże błędy; **„Zapisz w programie”** utworzy PDF.
   Możesz też zaimportować pakiet przyciskiem „Importuj pakiet zadania (.zip)” (bez sprawdzenia i bez PDF).

Klucze pól powstają według schematu `<druk>.<element>.<pole>` – tabela: `<druk>.<element>.<nr wiersza od 0>.<kolumna>`,
pole „razem”: `<druk>.<element>.<id>`, program: `<druk>.program.d<dzień>.<wiersz>.czas|opis`, program ramowy: `<druk>.ramowy.d<dzień>.tresc`.

## 6. Test przed przekazaniem

1. **Rozwiąż arkusz sam** w programie ucznia (zaimportuj pakiet ucznia) – czy wszystkie dane są w materiałach? czy pola mieszczą odpowiedzi?
2. Zapisz plik odpowiedzi i **oceń go** w programie nauczyciela – czy każde kryterium da się jednoznacznie ocenić 1/0?
3. Oceń celowo jedno kryterium na 0 – czy czerwone zaznaczenie wskazuje właściwą sekcję?
4. Sprawdź PDF arkusza (strona tytułowa, materiały, druki) i PDF klucza.
5. W trybie egzaminacyjnym używaj wyłącznie **pakietu ucznia** (bez klucza).

## 7. Najczęstsze błędy

| Komunikat / objaw | Przyczyna | Rozwiązanie |
|---|---|---|
| „wzorzec … nie pasuje do żadnego pola” | literówka w id pola albo pole usunięte z druku | „Wybierz…” w kryterium i zaznacz pola od nowa |
| „Rezultaty … i druki … muszą mieć te same identyfikatory” | ręczna edycja JSON | w `rezultaty`, `druki` i w kluczu ta sama kolejność R1, R2… |
| pole `{{…}}` wyświetla się jako tekst | wielkie litery, spacja lub myślnik w id | id pól: małe litery, cyfry i `_` |
| zdający nie ma skąd wziąć wartości | brak danych w materiałach | każdą wartość z klucza sprawdź w materiałach |
| różne wyniki u ucznia i w kluczu przy poprawnym toku | zaokrąglenia | w materiałach napisz zasadę zaokrąglania (do grosza, w górę do pełnych złotych…) |
