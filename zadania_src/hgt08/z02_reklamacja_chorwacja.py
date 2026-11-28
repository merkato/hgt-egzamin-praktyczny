from common import *

ID = "hgt08-p02-reklamacja"


def build():
    OS = 2
    CENA = D("3400.00")
    przed = r2(OS * CENA)
    obnizka_os = r2(CENA * D("0.15"))
    po_cena = CENA - obnizka_os
    po = r2(OS * po_cena)
    zwrot = przed - po

    zad = {
        "id": ID,
        "numer": "P02",
        "tytul": "Reklamacja wczasów w Chorwacji – odpowiedź, faktura korygująca, zwrot",
        "kwalifikacja": "HGT.08",
        "nazwa_kwalifikacji": "Obsługa klienta oraz rozliczanie imprez i usług turystycznych",
        "czas_min": 180,
        "instrukcja": INSTRUKCJA_08,
        "polecenie": ("Korzystając z informacji o organizatorze turystyki, umowy i faktury dla klientów, reklamacji złożonej przez klientkę, "
                      "decyzji dyrektora biura, fragmentu warunków uczestnictwa oraz informacji o atrakcjach Makarskiej w języku obcym, sporządź:"),
        "rezultaty": [
            {"id": "R1", "nazwa": "informację dla klienta o atrakcjach turystycznych Makarskiej"},
            {"id": "R2", "nazwa": "odpowiedź na reklamację"},
            {"id": "R3", "nazwa": "fakturę korygującą – procedura marży dla biur podróży"},
            {"id": "R4", "nazwa": "polecenie przelewu – zwrot należności dla klientki"},
        ],
        "uwagi_polecenia": ["Druki niezbędne do sporządzenia dokumentów znajdują się w arkuszu egzaminacyjnym.",
                            "Wszystkie dokumenty należy sporządzić w języku polskim."],
        "materialy": [
            material("Informacje o organizatorze turystyki",
                tab(["Dane", ""],
                    [["Nazwa", "Biuro Podróży Adriatyk sp. z o.o."], ["Adres", "ul. Mariacka 15, 40-014 Katowice"], ["NIP", "634 210 55 66"],
                     ["Telefon / e-mail", "+48 32 255 10 10, reklamacje@adriatyk-bp.pl"],
                     ["Rachunek bankowy", "ING 18 1050 1214 1000 0090 3030 4040"], ["Dyrektor", "Piotr Kamiński"],
                     ["Specjalista ds. obsługi klienta", "Magdalena Duda"]]),
                ul("faktury korygujące numeruje się: kolejny numer/K/miesiąc/rok – w lipcu 2027 r. nie wystawiono jeszcze żadnej faktury korygującej,",
                   "odpowiedź na reklamację biuro wysyła w terminie 14 dni od daty otrzymania reklamacji; tego samego dnia wystawia fakturę korygującą "
                   "i zleca przelew zwrotu."),
            ),
            material("Umowa i faktura klientów (fragmenty)",
                tab(["Dokument", "Dane"],
                    [["Umowa o udział w imprezie turystycznej", "nr 233/2027 z dnia 10.06.2027 r.; klienci: Jadwiga Nowak i Marek Nowak, "
                      "ul. Słoneczna 4, 40-750 Katowice"],
                     ["Impreza", "wczasy „Słoneczna Makarska”, Chorwacja, 05–12.07.2027 r., Hotel Biokovo View****, pokój dwuosobowy "
                      "**z widokiem na morze**, klimatyzacja, wyżywienie HB"],
                     ["Cena", "3 400,00 zł za osobę, 2 osoby"],
                     ["Faktura – procedura marży dla biur podróży", "nr 41/06/2027 z dnia 10.06.2027 r., nabywca: Jadwiga Nowak, "
                      "ul. Słoneczna 4, 40-750 Katowice; usługa: wczasy „Słoneczna Makarska” 05–12.07.2027; 2 os. × 3 400,00 zł; zapłacono przelewem"]]),
            ),
            material("Reklamacja klientki",
                dwukol(["Jadwiga Nowak", "ul. Słoneczna 4", "40-750 Katowice", "tel. +48 600 111 222"],
                       ["Katowice, 15.07.2027 r.", "", "Biuro Podróży Adriatyk sp. z o.o.", "ul. Mariacka 15", "40-014 Katowice"]),
                p("Składam reklamację dotyczącą wczasów „Słoneczna Makarska” w terminie 05–12.07.2027 r. (umowa nr 233/2027). "
                  "Mimo zapisu w umowie otrzymaliśmy pokój **bez widoku na morze**, z oknem na parking, a przez pierwsze 3 dni "
                  "**nie działała klimatyzacja**. Rezydent nie zaproponował zmiany pokoju. Wnoszę o obniżenie ceny imprezy."),
                p("Zwrot proszę przekazać na rachunek: **PKO BP 64 1020 2313 0000 3302 0011 2233**.", "podpis"),
                p("Jadwiga Nowak", "podpis"),
                p("Data wpływu reklamacji do biura: **16.07.2027 r.** Nadano numer reklamacji: **R/19/2027**."),
            ),
            material("Decyzja dyrektora i warunki uczestnictwa (fragment)",
                uwaga("Decyzja: reklamacja uzasadniona – potwierdzona w raporcie rezydenta. Obniżenie ceny o **15%** ceny imprezy dla każdej "
                      "z osób. Dodatkowo klienci otrzymują bon rabatowy o wartości 200,00 zł na kolejną imprezę. — Piotr Kamiński"),
                p("§ 12 Warunków uczestnictwa: reklamację rozpatruje się w terminie 14 dni od jej otrzymania. W przypadku uznania reklamacji "
                  "organizator obniża cenę imprezy i zwraca różnicę przelewem na rachunek wskazany przez klienta, na podstawie faktury korygującej. "
                  "Fakturę korygującą wystawia się na nabywcę z faktury pierwotnej; przyczyna korekty: obniżenie ceny – uznanie reklamacji."),
            ),
            material("Makarska – tourist attractions",
                h3("Biokovo Nature Park and Skywalk"),
                p("The mountain massif rises directly above Makarska. The Skywalk is a glass horseshoe platform at 1,228 m above sea level "
                  "with views of the islands. Open 7:00–20:00; entrance ticket 25 EUR per person (includes the park road)."),
                h3("Franciscan Monastery and Malacological Museum"),
                p("The 16th-century monastery houses one of the largest collections of shells in the world – over 3,000 species. "
                  "Open 10:00–12:00 and 17:00–21:00; ticket 5 EUR."),
                h3("Kačić Square and St. Mark's Church"),
                p("The main square of the old town with the baroque church of St. Mark and the monument to the poet Andrija Kačić Miošić. "
                  "Free entry; evening concerts in July and August at 21:00."),
                h3("Nugal Beach"),
                p("A secluded pebble beach surrounded by cliffs, 30 minutes on foot from the centre along a forest path. No facilities – "
                  "take water and sturdy shoes."),
                jezyk="en"),
        ],
        "druki": [
            druk("R1", "Informacja dla klienta o atrakcjach turystycznych Makarskiej",
                tabela("atrakcje", [kol("nazwa", "Atrakcja"), kol("opis", "Opis atrakcji (po polsku)"), kol("info", "Godziny otwarcia / cena / uwagi")],
                       stale=["Park Przyrody Biokovo i Skywalk", "Klasztor Franciszkanów z Muzeum Muszli", "Plac Kačicia i kościół św. Marka", "Plaża Nugal"]),
            ),
            druk("R2", "Odpowiedź na reklamację",
                luki("pismo",
                     ">>Katowice, {{data:12}}",
                     "Biuro Podróży Adriatyk sp. z o.o., ul. Mariacka 15, 40-014 Katowice, tel. +48 32 255 10 10",
                     "{{adresat:50:2}}",
                     "W odpowiedzi na reklamację nr {{nr_reklamacji:10}} złożoną przez Panią {{klientka:24}}, która wpłynęła do naszego biura w dniu "
                     "{{data_wplywu:12}} i dotyczy wczasów {{impreza:28}} w terminie {{termin:16}} (umowa nr {{umowa:10}}), uprzejmie informujemy, "
                     "że reklamacja została uznana. Organizator potwierdza nieprawidłowości w zakresie: {{nieprawidlowosci:60:2}}",
                     "Biuro obniża cenę imprezy o {{procent:4}}%, tj. o {{kwota_os:10}} zł za osobę, łącznie {{kwota:10}} zł. Kwota zostanie zwrócona "
                     "przelewem na rachunek {{konto:36}} na podstawie faktury korygującej nr {{nr_korekty:14}}. "
                     "Dodatkowo przekazujemy bon rabatowy o wartości {{bon:8}} zł.",
                     ">>Z poważaniem, {{podpis:28}} – Dyrektor",
                     etykiety={"data": "data pisma", "adresat": "adresat", "nr_reklamacji": "nr reklamacji", "klientka": "klientka",
                               "data_wplywu": "data wpływu", "impreza": "impreza", "termin": "termin", "umowa": "nr umowy",
                               "nieprawidlowosci": "nieprawidłowości", "procent": "procent obniżki", "kwota_os": "kwota za osobę",
                               "kwota": "kwota łącznie", "konto": "rachunek klientki", "nr_korekty": "nr faktury korygującej",
                               "bon": "wartość bonu", "podpis": "podpis"}),
            ),
            druk("R3", "Faktura korygująca – procedura marży dla biur podróży",
                pola("naglowek", ("nr", "Faktura korygująca nr"), ("do_faktury", "Do faktury nr / z dnia"), ("miejsce_data", "Miejscowość, data wystawienia"),
                     ("sprzedawca", "Sprzedawca (nazwa, adres, NIP)", 3), ("nabywca", "Nabywca (imię i nazwisko, adres)", 2)),
                tabela("korekta", [kol("stan", "Pozycja"), kol("nazwa", "Nazwa usługi"), kol("ilosc", "Ilość"), kol("cena", "Cena jednostkowa brutto [zł]"),
                                   kol("wartosc", "Wartość brutto [zł]")], stale=["przed korektą", "po korekcie"]),
                pola("rozliczenie", ("do_zwrotu", "Kwota korekty – do zwrotu [zł]"), ("slownie", "Słownie"), ("przyczyna", "Przyczyna korekty", 2),
                     ("adnotacja", "Adnotacja wymagana na fakturze"), ("wystawca", "Wystawił (imię i nazwisko)")),
            ),
            druk("R4", "Polecenie przelewu",
                pola("przelew", ("nadawca", "Nazwa i adres zleceniodawcy", 2), ("rach_nadawcy", "Rachunek zleceniodawcy"),
                     ("odbiorca", "Nazwa i adres odbiorcy", 2), ("rach_odbiorcy", "Rachunek odbiorcy"), ("kwota", "Kwota [zł]"),
                     ("tytul", "Tytuł przelewu", 2), ("data", "Data realizacji")),
            ),
        ],
    }

    klucz = {
        "zadanie": ID,
        "prog_procent": 75,
        "rezultaty": [
            rezultat("R1", "Informacja dla klienta o atrakcjach Makarskiej",
                kryt("R.1.1", "Biokovo: masyw górski nad Makarską; Skywalk – szklana platforma w kształcie podkowy na wys. 1228 m n.p.m. z widokiem na wyspy"),
                kryt("R.1.2", "Biokovo: czynne 7:00–20:00; bilet 25 EUR za osobę (z drogą w parku)"),
                kryt("R.1.3", "Klasztor: XVI w.; jedna z największych na świecie kolekcji muszli – ponad 3000 gatunków"),
                kryt("R.1.4", "Klasztor: czynne 10:00–12:00 i 17:00–21:00; bilet 5 EUR"),
                kryt("R.1.5", "Plac Kačicia: główny plac starego miasta, barokowy kościół św. Marka, pomnik poety Andrii Kačicia Miošicia"),
                kryt("R.1.6", "Plac Kačicia: wstęp bezpłatny; koncerty wieczorne w lipcu i sierpniu o 21:00"),
                kryt("R.1.7", "Nugal: ustronna kamienista plaża wśród klifów, 30 minut pieszo leśną ścieżką od centrum"),
                kryt("R.1.8", "Nugal: brak infrastruktury – zabrać wodę i wygodne / mocne obuwie"),
            ),
            rezultat("R2", "Odpowiedź na reklamację",
                kryt("R.2.1", "Data: od 16.07.2027 r. do 30.07.2027 r. (14 dni od wpływu reklamacji)",
                     "Data musi być zgodna z datą faktury korygującej ocenianą w R.3.1."),
                kryt("R.2.2", "Adresat: Jadwiga Nowak, ul. Słoneczna 4, 40-750 Katowice"),
                kryt("R.2.3", "Reklamacja nr R/19/2027; klientka Jadwiga Nowak; data wpływu 16.07.2027"),
                kryt("R.2.4", "Wczasy „Słoneczna Makarska”, 05–12.07.2027; umowa nr 233/2027"),
                kryt("R.2.5", "Nieprawidłowości: pokój bez widoku na morze (zakwaterowanie niezgodne z umową) i niedziałająca klimatyzacja przez 3 dni"),
                kryt("R.2.6", f"Obniżka 15%, tj. {zl(obnizka_os)} zł za osobę, łącznie {zl(zwrot)} zł"),
                kryt("R.2.7", "Rachunek: 64 1020 2313 0000 3302 0011 2233; faktura korygująca nr 1/K/07/2027; bon 200,00 zł"),
                kryt("R.2.8", "Podpis: Piotr Kamiński"),
            ),
            rezultat("R3", "Faktura korygująca – procedura marży",
                kryt("R.3.1", "Nr 1/K/07/2027; do faktury nr 41/06/2027 z 10.06.2027; Katowice, data zgodna z odpowiedzią na reklamację"),
                kryt("R.3.2", "Sprzedawca: Biuro Podróży Adriatyk sp. z o.o., ul. Mariacka 15, 40-014 Katowice, NIP 634 210 55 66"),
                kryt("R.3.3", "Nabywca: Jadwiga Nowak, ul. Słoneczna 4, 40-750 Katowice"),
                kryt("R.3.4", f"Przed korektą: wczasy „Słoneczna Makarska” 05–12.07.2027, ilość 2, cena 3 400,00 zł, wartość {zl(przed)} zł"),
                kryt("R.3.5", f"Po korekcie: ilość 2, cena {zl(po_cena)} zł, wartość {zl(po)} zł"),
                kryt("R.3.6", f"Do zwrotu: {zl(zwrot)} zł; słownie: tysiąc dwadzieścia złotych 00/100"),
                kryt("R.3.7", "Przyczyna: obniżenie ceny – uznanie reklamacji (nr R/19/2027)"),
                kryt("R.3.8", "Adnotacja: „procedura marży dla biur podróży”; wystawił: Magdalena Duda",
                     "Dopuszcza się wystawcę: Piotr Kamiński."),
            ),
            rezultat("R4", "Polecenie przelewu",
                kryt("R.4.1", "Zleceniodawca: Biuro Podróży Adriatyk sp. z o.o., ul. Mariacka 15, 40-014 Katowice"),
                kryt("R.4.2", "Rachunek zleceniodawcy: 18 1050 1214 1000 0090 3030 4040"),
                kryt("R.4.3", "Odbiorca: Jadwiga Nowak, ul. Słoneczna 4, 40-750 Katowice"),
                kryt("R.4.4", "Rachunek odbiorcy: 64 1020 2313 0000 3302 0011 2233"),
                kryt("R.4.5", f"Kwota: {zl(zwrot)} zł",
                     "Zasada konsekwencji: zgodnie z kwotą do zwrotu ocenianą w R.3.6."),
                kryt("R.4.6", "Tytuł: zwrot – obniżenie ceny wczasów wg faktury korygującej nr 1/K/07/2027 (reklamacja R/19/2027); data zgodna z R.3.1"),
            ),
        ],
    }
    return zad, klucz


POLA = {
    "R.1.1": ["R1.atrakcje.0.opis"], "R.1.2": ["R1.atrakcje.0.info"], "R.1.3": ["R1.atrakcje.1.opis"], "R.1.4": ["R1.atrakcje.1.info"],
    "R.1.5": ["R1.atrakcje.2.opis"], "R.1.6": ["R1.atrakcje.2.info"], "R.1.7": ["R1.atrakcje.3.opis"], "R.1.8": ["R1.atrakcje.3.info"],
    "R.2.1": ["R2.pismo.data"], "R.2.2": ["R2.pismo.adresat"], "R.2.3": ["R2.pismo.nr_reklamacji", "R2.pismo.klientka", "R2.pismo.data_wplywu"],
    "R.2.4": ["R2.pismo.impreza", "R2.pismo.termin", "R2.pismo.umowa"], "R.2.5": ["R2.pismo.nieprawidlowosci"],
    "R.2.6": ["R2.pismo.procent", "R2.pismo.kwota_os", "R2.pismo.kwota"], "R.2.7": ["R2.pismo.konto", "R2.pismo.nr_korekty", "R2.pismo.bon"],
    "R.2.8": ["R2.pismo.podpis"],
    "R.3.1": ["R3.naglowek.nr", "R3.naglowek.do_faktury", "R3.naglowek.miejsce_data"], "R.3.2": ["R3.naglowek.sprzedawca"],
    "R.3.3": ["R3.naglowek.nabywca"], "R.3.4": ["R3.korekta.0"], "R.3.5": ["R3.korekta.1"],
    "R.3.6": ["R3.rozliczenie.do_zwrotu", "R3.rozliczenie.slownie"], "R.3.7": ["R3.rozliczenie.przyczyna"],
    "R.3.8": ["R3.rozliczenie.adnotacja", "R3.rozliczenie.wystawca"],
    "R.4.1": ["R4.przelew.nadawca"], "R.4.2": ["R4.przelew.rach_nadawcy"], "R.4.3": ["R4.przelew.odbiorca"],
    "R.4.4": ["R4.przelew.rach_odbiorcy"], "R.4.5": ["R4.przelew.kwota"], "R.4.6": ["R4.przelew.tytul", "R4.przelew.data"],
}
