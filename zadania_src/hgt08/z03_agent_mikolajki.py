from common import *

ID = "hgt08-p03-agent"


def build():
    DOR, DZ = D("960.00"), D("600.00")
    krawczyk = 2 * DOR + DZ                       # 2 520,00
    sprzedaz = krawczyk + D("3360.00") + D("4120.00")
    prow_netto = r2(sprzedaz * D("0.10"))
    prow_vat = r2(prow_netto * D("0.23"))
    prow_brutto = prow_netto + prow_vat
    b_norm = D("110.00")
    b_ulg = r2(b_norm * (1 - D("0.37")))          # ulga 37% dla dziecka
    bilet = 2 * b_norm + b_ulg

    zad = {
        "id": ID,
        "numer": "P03",
        "tytul": "Agent turystyczny – voucher, bilet autokarowy, ulotka i faktura za prowizję",
        "kwalifikacja": "HGT.08",
        "nazwa_kwalifikacji": "Obsługa klienta oraz rozliczanie imprez i usług turystycznych",
        "czas_min": 180,
        "instrukcja": INSTRUKCJA_08,
        "polecenie": ("Agencja Turystyczna Nad Wartą z Poznania sprzedaje imprezy organizatora Mazury Travel. Korzystając z danych agenta, "
                      "organizatora i klientów, oferty imprezy „Majówka w Mikołajkach”, rozkładu jazdy i cennika przewoźnika, informacji "
                      "o usługach hotelu w języku obcym oraz fragmentu umowy agencyjnej, sporządź:"),
        "rezultaty": [
            {"id": "R1", "nazwa": "voucher uprawniający do świadczeń hotelu dla rodziny Krawczyków"},
            {"id": "R2", "nazwa": "bilet na przejazd autokarem rejsowym"},
            {"id": "R3", "nazwa": "ulotkę informacyjną o imprezie „Majówka w Mikołajkach”"},
            {"id": "R4", "nazwa": "fakturę za prowizję agencyjną"},
        ],
        "uwagi_polecenia": ["Druki niezbędne do sporządzenia dokumentów znajdują się w arkuszu egzaminacyjnym.",
                            "Wszystkie dokumenty należy sporządzić w języku polskim."],
        "materialy": [
            material("Dane agenta, organizatora i klientów",
                tab(["", "Agent", "Organizator"],
                    [["Nazwa", "Agencja Turystyczna Nad Wartą", "Biuro Podróży Mazury Travel sp. z o.o."],
                     ["Adres", "ul. Półwiejska 30, 61-888 Poznań", "ul. Kajki 12, 11-730 Mikołajki"],
                     ["NIP", "783 400 12 34", "849 100 22 33"], ["Rachunek", "38 1160 2202 0000 0004 4455 6677", "—"],
                     ["Osoba", "Alicja Mróz – agent (wystawia dokumenty)", "Robert Sikora – dyrektor"]]),
                p("Klienci: **Zofia Krawczyk** i **Adam Krawczyk** z córką **Leną (10 lat)**, ul. Grunwaldzka 50/4, 60-311 Poznań. "
                  "Umowę o udział w imprezie zawarto w agencji 12.04.2027 r. Klienci dojeżdżają do Mikołajek autokarem rejsowym "
                  "(bilety kupują w agencji tego samego dnia)."),
                p("Vouchery agencja numeruje: kolejny numer/rok – ostatni voucher w 2027 r. miał numer 27/2027."),
            ),
            material("Oferta imprezy „Majówka w Mikołajkach” (organizator Mazury Travel)",
                ul("termin: **01–03.05.2027 r.**, 2 noclegi w Hotelu Mazurski Brzeg***, ul. Plac Wolności 3, 11-730 Mikołajki, tel. +48 87 421 50 50,",
                   "pokoje: rodzinne 3-osobowe lub dwuosobowe; wyżywienie HB – śniadania i obiadokolacje, od obiadokolacji pierwszego dnia "
                   "do śniadania ostatniego dnia,",
                   "program: 1.05 – zakwaterowanie od 15:00, wieczorny spacer po porcie; 2.05 – rejs statkiem po jeziorze Śniardwy (3 h), "
                   "ognisko z muzyką szantową; 3.05 – wykwaterowanie do 11:00,",
                   "cena: **960,00 zł** za osobę dorosłą, **600,00 zł** za dziecko do 12 lat (dojazd we własnym zakresie),",
                   "w cenie: noclegi, wyżywienie HB, rejs, ognisko, ubezpieczenie NNW, opieka rezydenta (Marta Las, tel. +48 501 600 700)."),
            ),
            material("Rozkład jazdy i cennik – Mazurskie Linie Autobusowe (fragment)",
                tab(["Kurs", "Poznań, Dworzec Autobusowy", "Olsztyn", "Mikołajki, ul. Kolejowa"],
                    [["MLA 210 (codziennie)", "6:10", "11:40", "13:20"], ["MLA 214 (codziennie)", "9:30", "15:00", "16:40"],
                     ["MLA 218 (oprócz niedziel i świąt)", "13:00", "18:30", "20:10"]]),
                ul("bilet normalny Poznań – Mikołajki: 110,00 zł, ulga dla dziecka w wieku 4–16 lat: 37%,",
                   "klienci wybierają kurs, który pozwala dojechać jak najwcześniej po rozpoczęciu doby hotelowej, ale nie przed nią;",
                   "bilet zawiera: przewoźnika, relację, datę i godzinę odjazdu i przyjazdu, nr kursu, rodzaj i liczbę biletów, cenę."),
                p("Uwaga: 1.05.2027 r. to sobota (dzień świąteczny)."),
            ),
            material("Hotel Mazurski Brzeg – services for guests",
                p("Indoor swimming pool with sauna: open daily 7:00–22:00, free for hotel guests. Bike rental: 15 PLN per hour. "
                  "Kids' club for children aged 4–12: 16:00–19:00, free of charge. Guarded car park: 30 PLN per day. "
                  "Breakfast is served 7:30–10:30, dinner 18:00–20:30. Pets are not allowed."),
                jezyk="en"),
            material("Umowa agencyjna (fragment) i sprzedaż w kwietniu 2027 r.",
                p("§ 6. Agentowi przysługuje prowizja w wysokości **10% wartości brutto sprzedanych imprez**. Prowizja jest kwotą netto, "
                  "do której agent dolicza podatek VAT 23%. Agent wystawia fakturę za prowizję ostatniego dnia miesiąca, w którym zawarto umowy; "
                  "termin płatności – 14 dni, przelewem."),
                tab(["Umowa", "Klient", "Wartość imprezy brutto"],
                    [["MT/A/31/2027 z 12.04.2027", "Zofia i Adam Krawczyk z córką", "wynika z oferty (2 dorosłych, 1 dziecko)"],
                     ["MT/A/32/2027 z 19.04.2027", "Ewa Wójcik", "3 360,00 zł"], ["MT/A/33/2027 z 27.04.2027", "Szymańscy", "4 120,00 zł"]]),
                p("Faktury agencji w kwietniu 2027 r.: ostatnia miała numer FV/14/04/2027."),
            ),
        ],
        "druki": [
            druk("R1", "Voucher",
                pola("voucher", ("nr", "Voucher nr"), ("wystawca", "Wystawca (nazwa, adres)", 2), ("obiekt", "Obiekt (nazwa, adres, telefon)", 2),
                     ("goscie", "Imiona i nazwiska gości", 2), ("termin", "Termin pobytu"), ("noclegi", "Liczba noclegów"), ("pokoj", "Rodzaj pokoju"),
                     ("wyzywienie", "Wyżywienie (rodzaj, pierwsze i ostatnie świadczenie)", 2), ("dodatkowe", "Świadczenia dodatkowe w cenie", 2),
                     ("miejsce_data", "Miejscowość i data wystawienia"), ("podpis", "Podpis wystawcy (imię i nazwisko)")),
            ),
            druk("R2", "Bilet na przejazd autokarem rejsowym",
                pola("bilet", ("przewoznik", "Przewoźnik"), ("relacja", "Relacja"), ("kurs", "Nr kursu"), ("data", "Data przejazdu"),
                     ("odjazd", "Godzina odjazdu"), ("przyjazd", "Godzina przyjazdu"), ("pasazerowie", "Pasażerowie", 2)),
                tabela("ceny", [kol("rodzaj", "Rodzaj biletu"), kol("liczba", "Liczba"), kol("cena", "Cena jednostkowa [zł]"), kol("wartosc", "Wartość [zł]")],
                       stale=["normalny", "ulgowy 37%"], razem=[("razem", "Razem do zapłaty [zł]")]),
            ),
            druk("R3", "Ulotka informacyjna – „Majówka w Mikołajkach”",
                pola("ulotka", ("nazwa_termin", "Nazwa imprezy i termin"), ("hotel", "Zakwaterowanie"), ("program", "Program w skrócie", 4),
                     ("swiadczenia", "Świadczenia w cenie", 3), ("hotel_uslugi", "Usługi hotelu dostępne dla gości (bezpłatne i płatne)", 3),
                     ("ceny", "Ceny"), ("dojazd", "Dojazd"), ("kontakt", "Sprzedaż i informacja – agent (nazwa, adres)", 2)),
            ),
            druk("R4", "Faktura za prowizję agencyjną",
                pola("naglowek", ("nr", "Faktura nr"), ("miejsce_data", "Miejscowość i data wystawienia"), ("sprzedawca", "Sprzedawca (nazwa, adres, NIP)", 3),
                     ("nabywca", "Nabywca (nazwa, adres, NIP)", 3)),
                tabela("pozycje", [kol("nazwa", "Nazwa usługi"), kol("netto", "Wartość netto [zł]"), kol("stawka", "Stawka VAT"),
                                   kol("vat", "Kwota VAT [zł]"), kol("brutto", "Wartość brutto [zł]")], wiersze=1),
                pola("platnosc", ("slownie", "Do zapłaty słownie"), ("termin", "Termin i forma płatności"), ("konto", "Rachunek do zapłaty"),
                     ("wystawca", "Wystawił (imię i nazwisko)")),
            ),
        ],
    }

    klucz = {
        "zadanie": ID,
        "prog_procent": 75,
        "rezultaty": [
            rezultat("R1", "Voucher",
                kryt("R.1.1", "Nr 28/2027; wystawca: Agencja Turystyczna Nad Wartą, ul. Półwiejska 30, 61-888 Poznań"),
                kryt("R.1.2", "Obiekt: Hotel Mazurski Brzeg***, ul. Plac Wolności 3, 11-730 Mikołajki, tel. +48 87 421 50 50"),
                kryt("R.1.3", "Goście: Zofia Krawczyk, Adam Krawczyk, Lena Krawczyk"),
                kryt("R.1.4", "Termin 01–03.05.2027; 2 noclegi; pokój rodzinny 3-osobowy"),
                kryt("R.1.5", "Wyżywienie HB: od obiadokolacji 01.05.2027 do śniadania 03.05.2027"),
                kryt("R.1.6", "Świadczenia dodatkowe: rejs po jeziorze Śniardwy, ognisko (ubezpieczenie NNW, opieka rezydenta)"),
                kryt("R.1.7", "Poznań, 12.04.2027; podpis: Alicja Mróz"),
            ),
            rezultat("R2", "Bilet na przejazd autokarem rejsowym",
                kryt("R.2.1", "Przewoźnik: Mazurskie Linie Autobusowe; relacja Poznań – Mikołajki"),
                kryt("R.2.2", "Kurs MLA 214; data 01.05.2027", "Kurs MLA 218 nie kursuje w święta; MLA 210 przyjeżdża przed rozpoczęciem doby hotelowej."),
                kryt("R.2.3", "Odjazd 9:30 (Poznań, Dworzec Autobusowy); przyjazd 16:40 (Mikołajki, ul. Kolejowa)"),
                kryt("R.2.4", "Pasażerowie: Zofia Krawczyk, Adam Krawczyk, Lena Krawczyk"),
                kryt("R.2.5", f"Normalne: 2 × 110,00 zł = 220,00 zł; ulgowy: 1 × {zl(b_ulg)} zł"),
                kryt("R.2.6", f"Razem: {zl(bilet)} zł", "Zasada konsekwencji."),
            ),
            rezultat("R3", "Ulotka informacyjna",
                kryt("R.3.1", "„Majówka w Mikołajkach”, 01–03.05.2027; Hotel Mazurski Brzeg***, Mikołajki"),
                kryt("R.3.2", "Program: spacer po porcie (1.05), rejs po Śniardwach 3 h i ognisko z szantami (2.05), wykwaterowanie (3.05)"),
                kryt("R.3.3", "Świadczenia: 2 noclegi, HB, rejs, ognisko, NNW, opieka rezydenta"),
                kryt("R.3.4", "Bezpłatnie: basen z sauną 7:00–22:00, klub dla dzieci 4–12 lat 16:00–19:00"),
                kryt("R.3.5", "Płatnie: wypożyczalnia rowerów 15 zł/h, parking strzeżony 30 zł/doba; zwierzęta niedozwolone"),
                kryt("R.3.6", "Ceny: 960,00 zł dorosły, 600,00 zł dziecko do 12 lat; dojazd własny"),
                kryt("R.3.7", "Sprzedaż: Agencja Turystyczna Nad Wartą, ul. Półwiejska 30, 61-888 Poznań"),
            ),
            rezultat("R4", "Faktura za prowizję agencyjną",
                kryt("R.4.1", "Nr FV/15/04/2027; Poznań, 30.04.2027"),
                kryt("R.4.2", "Sprzedawca: Agencja Turystyczna Nad Wartą, ul. Półwiejska 30, 61-888 Poznań, NIP 783 400 12 34"),
                kryt("R.4.3", "Nabywca: Biuro Podróży Mazury Travel sp. z o.o., ul. Kajki 12, 11-730 Mikołajki, NIP 849 100 22 33"),
                kryt("R.4.4", f"Usługa: prowizja agencyjna za sprzedaż imprez w kwietniu 2027 (umowy MT/A/31–33/2027) – wartość sprzedaży {zl(sprzedaz)} zł"),
                kryt("R.4.5", f"Netto {zl(prow_netto)} zł; VAT 23% {zl(prow_vat)} zł; brutto {zl(prow_brutto)} zł"),
                kryt("R.4.6", "Słownie: tysiąc dwieście trzydzieści złotych 00/100"),
                kryt("R.4.7", "Termin: 14 dni (do 14.05.2027), przelew; rachunek 38 1160 2202 0000 0004 4455 6677; wystawił: Alicja Mróz"),
            ),
        ],
    }
    return zad, klucz


POLA = {
    "R.1.1": ["R1.voucher.nr", "R1.voucher.wystawca"], "R.1.2": ["R1.voucher.obiekt"], "R.1.3": ["R1.voucher.goscie"],
    "R.1.4": ["R1.voucher.termin", "R1.voucher.noclegi", "R1.voucher.pokoj"], "R.1.5": ["R1.voucher.wyzywienie"],
    "R.1.6": ["R1.voucher.dodatkowe"], "R.1.7": ["R1.voucher.miejsce_data", "R1.voucher.podpis"],
    "R.2.1": ["R2.bilet.przewoznik", "R2.bilet.relacja"], "R.2.2": ["R2.bilet.kurs", "R2.bilet.data"],
    "R.2.3": ["R2.bilet.odjazd", "R2.bilet.przyjazd"], "R.2.4": ["R2.bilet.pasazerowie"], "R.2.5": ["R2.ceny.#"], "R.2.6": ["R2.ceny.razem"],
    "R.3.1": ["R3.ulotka.nazwa_termin", "R3.ulotka.hotel"], "R.3.2": ["R3.ulotka.program"], "R.3.3": ["R3.ulotka.swiadczenia"],
    "R.3.4": ["R3.ulotka.hotel_uslugi"], "R.3.5": ["R3.ulotka.hotel_uslugi"], "R.3.6": ["R3.ulotka.ceny", "R3.ulotka.dojazd"],
    "R.3.7": ["R3.ulotka.kontakt"],
    "R.4.1": ["R4.naglowek.nr", "R4.naglowek.miejsce_data"], "R.4.2": ["R4.naglowek.sprzedawca"], "R.4.3": ["R4.naglowek.nabywca"],
    "R.4.4": ["R4.pozycje.0.nazwa"], "R.4.5": ["R4.pozycje.0.netto", "R4.pozycje.0.stawka", "R4.pozycje.0.vat", "R4.pozycje.0.brutto"],
    "R.4.6": ["R4.platnosc.slownie"], "R.4.7": ["R4.platnosc.termin", "R4.platnosc.konto", "R4.platnosc.wystawca"],
}
