# Tryb egzaminacyjny – egzamin jednoosobowy

Specyfikacja i procedura użycia programu **Egzamin HGT – program ucznia** (`HGT_Egzamin_Uczen.exe`) podczas części praktycznej
egzaminu zawodowego przeprowadzanej dla **jednego zdającego**, na **jednym komputerze**, przy **stałej obecności członka
zespołu nadzorującego (nauczyciela)**. Rezultaty są drukowane, a ocenianie odbywa się **w sposób tradycyjny** – egzaminator
ocenia wydruk według zasad oceniania, bez udziału programu.

> **Niezależność od CKE.** Program nie jest w żaden sposób związany z Centralną Komisją Egzaminacyjną (CKE) ani z okręgowymi komisjami egzaminacyjnymi, nie jest aplikacją oficjalną i nie jest zatwierdzony do użytku podczas egzaminu.
>
> **Cel.** Tryb egzaminacyjny powstaje z myślą o zdającym, który posiada **orzeczenie o potrzebie kształcenia specjalnego** ze wskazanym **dostosowaniem formy egzaminu** (np. wykonywanie zadania na komputerze zamiast pisania ręcznego). O dostosowaniu warunków i formy przeprowadzania egzaminu decydują uprawnione organy na zasadach określonych w przepisach i komunikatach dyrektora CKE – ten dokument opisuje wyłącznie działanie programu i nie stanowi interpretacji przepisów.

## 1. Zakres funkcji w trybie egzaminacyjnym

| Funkcja | W trybie egzaminacyjnym |
|---|---|
| Wybór zadania | **Brak** – dostępny jest tylko jeden arkusz wgrany przez nauczyciela |
| Import pakietów zadań | **Zablokowany** (serwer odrzuca żądanie) |
| Inne zadania, wcześniejsze prace ucznia | **Niewidoczne** |
| Klucz odpowiedzi, ocenianie | **Nie istnieją** w programie ucznia; pakiet arkusza jest zapisywany bez klucza, nawet jeśli go zawiera |
| Obliczenia, podpowiedzi, sprawdzanie pisowni | **Brak** – wszystkie pola to zwykłe pola tekstowe; sprawdzanie pisowni wyłączone |
| Tłumacz przeglądarki | **Wyłączony** (materiały obcojęzyczne pozostają w języku oryginału) |
| Internet | **Niepotrzebny**; serwer programu nasłuchuje wyłącznie na adresie 127.0.0.1, program nie wysyła danych na zewnątrz |
| Zapis odpowiedzi | Automatyczny co kilka sekund (plik JSON na dysku lokalnym); po awarii lub zamknięciu okna praca jest wznawiana |
| Zakończenie pracy | Przycisk „Zakończ egzamin” – po zakończeniu odpowiedzi są tylko do odczytu |
| Wydruk rezultatów | PDF z wypełnionymi drukami, stroną tytułową i sumą kontrolną SHA-256 |
| Wyjście z trybu | Wyłącznie po podaniu **kodu nauczyciela** ustalonego przy włączeniu trybu |

## 2. Wymagania techniczne

- Windows 10 lub 11, Microsoft Edge (instalowany razem z systemem), drukarka (lub drukarka PDF).
- Konto użytkownika bez uprawnień administratora jest wystarczające. Program nie wymaga instalacji.
- Zalecane: komputer bez dostępu do sieci w czasie egzaminu (np. wyłączona karta sieciowa), wyłączone powiadomienia systemu.
- Rozdzielczość ekranu co najmniej 1366×768.

## 3. Pakiet arkusza

Arkusz to plik `.zip` w formacie opisanym w [FORMAT_PAKIETU.md](FORMAT_PAKIETU.md) – plik `zadanie.json` (treść, materiały, druki)
i opcjonalnie `arkusz.pdf`. Pakiet egzaminacyjny **nie powinien zawierać** pliku `klucz.json` – a jeśli go zawiera, program go pomija.

Wariant **„tylko druki”** (edytor → „Tylko druki (.zip)”) zawiera wyłącznie druki – bez materiałów i bez arkusza PDF.
Stosuje się go, gdy zdający otrzymuje arkusz papierowy z treścią zadania i materiałami, a w programie jedynie wypełnia druki
(rezultaty); program wyświetla wtedy informację, że materiały są w arkuszu papierowym.

Pakiet przechowuje nauczyciel (np. na nośniku przekazanym przez przewodniczącego zespołu egzaminacyjnego) i wgrywa go dopiero
w chwili rozpoczęcia egzaminu.

## 4. Procedura

### Przed egzaminem (nauczyciel)

1. Sprawdzić komputer: data i godzina systemowa, działanie drukarki, brak otwartych innych programów.
2. Uruchomić `HGT_Egzamin_Uczen.exe`, na ekranie głównym wybrać **„Tryb egzaminacyjny (dla nauczyciela)…”**.
3. Wskazać pakiet arkusza (.zip), ustalić **kod zakończenia** (co najmniej 4 znaki, wpisany dwukrotnie) i włączyć tryb.
   Kod zna tylko nauczyciel. Program zapisuje jedynie skrót kodu (PBKDF2-SHA256 z solą).
4. Na ekranie pojawia się czerwony pasek „TRYB EGZAMINACYJNY · egzamin jednoosobowy” z kodem arkusza.

### Przebieg (zdający, nauczyciel obecny)

5. Na polecenie nauczyciela zdający klika **„Rozpocznij pracę z arkuszem”** (okno przechodzi na pełny ekran).
   Czas rozpoczęcia i zakończenia zapisuje nauczyciel – tak jak na egzaminie papierowym; licznik w programie ma charakter pomocniczy.
6. Zdający pracuje: po lewej polecenie i materiały, po prawej druki do wypełnienia. Odpowiedzi zapisują się automatycznie.
7. W razie awarii (zamknięcie okna, restart komputera) ponowne uruchomienie programu przywraca tryb egzaminacyjny
   i zapisaną pracę („Wróć do arkusza”). Nauczyciel odnotowuje zdarzenie w protokole.

### Zakończenie

8. Zdający klika **„Zakończ egzamin”** i potwierdza. Odpowiedzi stają się tylko do odczytu.
9. Program tworzy **wydruk rezultatów (PDF)** i otwiera go w nowym oknie – nauczyciel drukuje go (Ctrl+P).
   Kolejne wydruki tego samego rezultatu są możliwe przyciskiem „Drukuj rezultaty (PDF)”.
10. Zdający wpisuje na stronie tytułowej wydruku **numer PESEL** (kratki) i podpisuje się; nauczyciel podpisuje wydruk.
11. Wydruk dołącza się do arkusza egzaminacyjnego. Ocenia egzaminator według zasad oceniania (karta oceny) – **bez programu**.
12. Nauczyciel wyłącza tryb: **„Zakończ tryb egzaminacyjny (kod nauczyciela)…”**. Plik odpowiedzi (JSON) i wydruk (PDF) pozostają w folderze
    `Dokumenty\EgzaminHGT\odpowiedzi\` i `Dokumenty\EgzaminHGT\wydruki\` – zgodnie z decyzją przewodniczącego zespołu egzaminacyjnego
    można je skopiować na nośnik i usunąć z komputera.

## 5. Wydruk rezultatów – zawartość

- **Strona tytułowa:** nazwa i symbol kwalifikacji, numer zadania, kod arkusza, tytuł zadania, forma egzaminu (jednoosobowy),
  data egzaminu, godzina rozpoczęcia i zakończenia pracy w programie, czas pracy, data i godzina wydruku,
  **suma kontrolna SHA-256** odpowiedzi, kratki na numer PESEL (wypełniane ręcznie), miejsca na podpisy zdającego
  i członka zespołu nadzorującego.
- **Druki** (rezultaty R.1…R.n) z odpowiedziami zdającego, każdy od nowej strony, z nagłówkiem: kod arkusza i początek sumy kontrolnej.
- Stopka: „Strona X z Y”.
- Wydruk **nie zawiera** punktów, klucza ani żadnej oceny.

### Suma kontrolna

Suma kontrolna to skrót SHA-256 z odpowiedzi zapisanych w pliku JSON (kanoniczny zapis: klucze posortowane, bez pustych pól).
Pozwala sprawdzić, czy wydruk odpowiada plikowi odpowiedzi pozostawionemu na komputerze, np. poleceniem:

```powershell
python -c "import json,hashlib,sys; a=json.load(open(sys.argv[1],encoding='utf-8'))['odpowiedzi']; t=json.dumps({k:v for k,v in sorted(a.items()) if str(v).strip()},ensure_ascii=False,sort_keys=True,separators=(',',':')); print(hashlib.sha256(t.encode()).hexdigest())" odpowiedz.json
```

## 6. Dane i prywatność

- Program nie zbiera danych osobowych zdającego. W trybie egzaminacyjnym zdający nie wpisuje imienia ani nazwiska w programie;
  numer PESEL wpisuje ręcznie na wydruku.
- Wszystkie dane pozostają na komputerze, w folderze `Dokumenty\EgzaminHGT\`; program nie łączy się z internetem.
- Pliki: `egzamin\stan.json` (stan trybu, skrót kodu), `egzamin\pakiet\` (arkusz bez klucza), `odpowiedzi\<zadanie>\<data>.json`,
  `wydruki\egzamin_<data>.pdf`, `log.txt` (zdarzenia: włączenie/wyłączenie trybu, wydruk).

## 7. Znane ograniczenia

- Zdający ma dostęp do systemu operacyjnego (np. Alt+Tab). Zabezpieczeniem jest **stała obecność nauczyciela**;
  dodatkowo można uruchomić program na koncie systemowym z ograniczeniami (np. tryb kiosku Windows / „dostęp przypisany”).
- Program nie weryfikuje tożsamości zdającego – odpowiada za to zespół nadzorujący.
- Licznik czasu w programie liczy czas aktywnego okna; obowiązujący czas egzaminu mierzy i zapisuje nauczyciel.
- Wymagany Microsoft Edge do utworzenia wydruku PDF.

## 8. Lista kontrolna dla nauczyciela

- [ ] komputer i drukarka sprawdzone, sieć wyłączona
- [ ] pakiet arkusza wgrany, kod arkusza na pasku zgodny z arkuszem
- [ ] kod zakończenia ustalony i znany tylko nauczycielowi
- [ ] godzina rozpoczęcia zapisana
- [ ] po zakończeniu: wydruk wykonany, liczba stron zgodna ze stopką, PESEL i podpisy na stronie tytułowej
- [ ] tryb egzaminacyjny wyłączony kodem; pliki zabezpieczone zgodnie z decyzją przewodniczącego zespołu egzaminacyjnego
