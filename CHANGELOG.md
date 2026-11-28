# Historia zmian

## 0.1.1 – 2026-11-28

Poprawka wydruku PDF.

- Naprawiony błąd „Edge nie utworzył pliku PDF” przy wydruku po sprawdzeniu i wydruku egzaminacyjnym. Wszystkie wydruki
  korzystały z jednego profilu Edge; gdy z wcześniejszego wydruku pozostał w tle proces Edge, kolejny wydruk kończył się błędem.
  Teraz każdy wydruk ma własny, tymczasowy profil, Edge jest zamykany razem z procesami potomnymi, nieudany wydruk jest
  ponawiany automatycznie, a szczegóły błędu trafiają do `log.txt`.
- Test automatyczny tworzący prawdziwy PDF (dwa wydruki z rzędu); testy przerywają się, gdy port programu jest zajęty.
- README: ilustracje w różnych trybach programu.

## 0.1.0 – 2026-11-28

Pierwsze publiczne wydanie.

- Dwa programy: `HGT_Egzamin_Uczen.exe` (bez kluczy) i `HGT_Egzamin_Nauczyciel.exe`.
- 12 zadań treningowych: HGT.07-P01…P07 (w tym 2 z programem ramowym), HGT.08-P01…P05
  (umowy, faktury w procedurze marży, reklamacja, KP, przelewy, teczka imprezy, karta rozliczenia wielu imprez, deklaracja składki na TFG).
  Materiały obcojęzyczne: angielski, niemiecki, hiszpański.
- Druki: pola, tabele, program szczegółowy, program ramowy, dokument z lukami.
- Ocenianie według klucza, czerwone zaznaczanie sekcji za kryteria ocenione na 0 pkt, uwagi do pól, wydruk „po sprawdzeniu” (PDF).
- Tryb egzaminacyjny (egzamin jednoosobowy): jeden arkusz, wariant „tylko druki”, wydruk rezultatów z sumą kontrolną.
- Edytor arkusza w programie nauczyciela; dokumentacja tworzenia arkusza i formatu pakietu.
- Testy automatyczne w GitHub Actions.

Program nie jest w żaden sposób związany z CKE, nie jest aplikacją oficjalną i nie jest zatwierdzony do użytku podczas egzaminu.
Arkusze są autorskie, jedynie wzorowane na arkuszach z lat ubiegłych, i nie stanowią oficjalnych rekomendacji.
