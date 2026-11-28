from common import *

ID = "hgt08-p05-rozliczenie"


def build():
    KURS = D("4.30")
    # impreza A – Berlin (koszty z faktur w języku niemieckim)
    A_U, A_C = 40, D("1150.00")
    bus_eur, hotel_eur, fuhr_eur, mus_eur = D("2400"), r2(20 * 2 * D("95")), r2(2 * D("180")), r2(A_U * D("12"))
    eur = bus_eur + hotel_eur + fuhr_eur + mus_eur
    bus, hotel, fuhr, mus = (r2(x * KURS) for x in (bus_eur, hotel_eur, fuhr_eur, mus_eur))
    zagr = bus + hotel + fuhr + mus
    pilot, ubezp = r2(3 * D("400")), r2((A_U + 1) * 3 * D("6"))
    A_k = zagr + pilot + ubezp
    imprezy = [("Berlin – weekend w stolicy Niemiec, 15–17.10.2027", A_U, A_C, A_k),
               ("Zakopane – złota jesień, 22–24.10.2027", 30, D("690.00"), D("16180.00")),
               ("Kraków – wycieczka szkolna, 27–28.10.2027", 45, D("380.00"), D("14905.00"))]
    wiersze = []
    for n, u, c, k in imprezy:
        przych = r2(u * c)
        mb = przych - k
        v = vat_od_marzy(mb)
        wiersze.append((n, u, przych, k, mb, v, mb - v))
    S = lambda i: sum((w[i] for w in wiersze), D("0"))
    tfg = r2(A_U * D("2.00"))           # tylko impreza zagraniczna z transportem lądowym

    zad = {
        "id": ID,
        "numer": "P05",
        "tytul": "Rozliczenie imprez za październik, deklaracja składki na TFG",
        "kwalifikacja": "HGT.08",
        "nazwa_kwalifikacji": "Obsługa klienta oraz rozliczanie imprez i usług turystycznych",
        "czas_min": 180,
        "instrukcja": INSTRUKCJA_08,
        "polecenie": ("Korzystając z informacji o organizatorze turystyki, zestawienia imprez zrealizowanych w październiku 2027 r., "
                      "faktur od usługodawców w języku niemieckim, kursu walut oraz informacji o składce na Turystyczny Fundusz Gwarancyjny, sporządź:"),
        "rezultaty": [
            {"id": "R1", "nazwa": "zestawienie kosztów imprezy „Berlin – weekend w stolicy Niemiec”"},
            {"id": "R2", "nazwa": "kartę rozliczenia imprez zrealizowanych w październiku 2027 r."},
            {"id": "R3", "nazwa": "deklarację składki na Turystyczny Fundusz Gwarancyjny (fragment)"},
            {"id": "R4", "nazwa": "polecenie przelewu składki"},
        ],
        "uwagi_polecenia": ["Druki niezbędne do sporządzenia dokumentów znajdują się w arkuszu egzaminacyjnym.",
                            "Wszystkie dokumenty należy sporządzić w języku polskim. Kwoty zaokrąglaj do grosza."],
        "materialy": [
            material("Informacje o organizatorze turystyki",
                tab(["Dane", ""],
                    [["Nazwa", "Biuro Podróży Bałtyk Tour sp. z o.o."], ["Adres", "ul. Długa 50, 80-831 Gdańsk"], ["NIP", "583 100 20 30"],
                     ["Rachunek", "60 1160 2202 0000 0003 1122 3344"], ["Wpis do rejestru", "nr 77/2016, Marszałek Województwa Pomorskiego"],
                     ["Główna księgowa (sporządza rozliczenia)", "Iwona Mak"], ["Prezes zarządu", "Krzysztof Lis"]]),
                ul("koszty w euro przelicza się po kursie **1 EUR = 4,30 zł**; kwoty zaokrągla się do grosza,",
                   "rozliczenie każdej imprezy: marża brutto = przychód – koszty; VAT od marży = marża brutto × 23/123; marża netto = marża brutto – VAT,",
                   "pilot imprezy do Berlina: 3 dni × 400,00 zł brutto; ubezpieczenie KL i NNW: 41 osób × 3 dni × 6,00 zł."),
            ),
            material("Imprezy zrealizowane w październiku 2027 r.",
                tab(["Impreza", "Rodzaj", "Liczba uczestników (klientów)", "Cena za osobę", "Koszty"],
                    [["Berlin – weekend w stolicy Niemiec, 15–17.10.2027", "zagraniczna, transport autokarowy", "40", "1 150,00 zł", "wg faktur niemieckich + pilot i ubezpieczenie"],
                     ["Zakopane – złota jesień, 22–24.10.2027", "krajowa, transport autokarowy", "30", "690,00 zł", "16 180,00 zł"],
                     ["Kraków – wycieczka szkolna, 27–28.10.2027", "krajowa, transport autokarowy", "45", "380,00 zł", "14 905,00 zł"]]),
            ),
            material("Rechnung – Berliner Busreisen GmbH",
                dwukol(["Berliner Busreisen GmbH", "Seestraße 40, 13353 Berlin"], ["Rechnung Nr. 2027/1088", "Datum: 18.10.2027"]),
                tab(["Leistung", "Menge", "Preis", "Betrag"],
                    [["Reisebus 49 Plätze, Danzig – Berlin – Danzig, 15.–17.10.2027", "1", "2.400,00 EUR", "2.400,00 EUR"],
                     ["Stadtführung Berlin (3 Stunden), polnischsprachiger Führer", "2", "180,00 EUR", "360,00 EUR"]]),
                p("Zahlbar innerhalb von 14 Tagen ohne Abzug."),
                jezyk="de"),
            material("Rechnung – Hotel am Spreeufer",
                dwukol(["Hotel am Spreeufer***", "Holzmarktstraße 8, 10179 Berlin"], ["Rechnung Nr. H-5521", "Datum: 17.10.2027"]),
                tab(["Leistung", "Menge", "Preis", "Betrag"],
                    [["Doppelzimmer mit Frühstück, 15.–17.10.2027 (2 Nächte)", "20 Zimmer × 2 Nächte", "95,00 EUR", "3.800,00 EUR"],
                     ["Einzelzimmer Reiseleiter", "1 × 2 Nächte", "0,00 EUR (Freiplatz)", "0,00 EUR"]]),
                p("Gruppenticket Museumsinsel: 40 Personen × 12,00 EUR = 480,00 EUR (Reiseleiter frei) – im Hotel bezahlt, separat abgerechnet."),
                jezyk="de"),
            material("Składka na Turystyczny Fundusz Gwarancyjny – dane do zadania",
                uwaga("Stawki i dane poniżej są **umowne, przyjęte wyłącznie na potrzeby zadania treningowego**. Rzeczywiste stawki "
                      "i zasady określają aktualne przepisy."),
                tab(["Rodzaj imprezy", "Stawka za każdego klienta (dane do zadania)"],
                    [["impreza krajowa", "0,00 zł"], ["impreza zagraniczna z transportem innym niż lotniczy", "2,00 zł"],
                     ["impreza zagraniczna z transportem lotniczym", "13,00 zł"]]),
                ul("deklarację sporządza się za miesiąc, w którym rozpoczęły się imprezy; termin wpłaty – do 15. dnia następnego miesiąca,",
                   "odbiorca składki: Ubezpieczeniowy Fundusz Gwarancyjny; rachunek do zadania (fikcyjny): 11 1130 1017 0019 9999 0000 0011,",
                   "tytuł przelewu: „Składka TFG – <miesiąc i rok> – <nazwa organizatora>”."),
            ),
        ],
        "druki": [
            druk("R1", "Zestawienie kosztów imprezy „Berlin – weekend w stolicy Niemiec”",
                tabela("faktury", [kol("pozycja", "Pozycja kosztów"), kol("dok", "Dokument (nr faktury)"), kol("eur", "Kwota [EUR]"), kol("pln", "Kwota [zł]")],
                       stale=["autokar Gdańsk – Berlin – Gdańsk", "hotel – pokoje ze śniadaniem", "przewodnik po Berlinie", "bilety – Wyspa Muzeów"],
                       razem=[("razem_eur", "Razem koszty zagraniczne [EUR]"), ("razem_pln", "Razem koszty zagraniczne [zł]")]),
                pola("krajowe", ("pilot", "Wynagrodzenie pilota [zł]"), ("ubezp", "Ubezpieczenie [zł]"), ("suma", "Suma kosztów imprezy [zł]")),
            ),
            druk("R2", "Karta rozliczenia imprez – październik 2027 r.",
                tabela("imprezy", [kol("impreza", "Impreza"), kol("przychod", "Przychód [zł]"), kol("koszty", "Koszty [zł]"), kol("marza_b", "Marża brutto [zł]"),
                                   kol("vat", "VAT od marży [zł]"), kol("marza_n", "Marża netto [zł]")],
                       stale=["Berlin – weekend w stolicy Niemiec", "Zakopane – złota jesień", "Kraków – wycieczka szkolna"],
                       razem=[("s_przychod", "Razem przychód [zł]"), ("s_marza_b", "Razem marża brutto [zł]"), ("s_vat", "Razem VAT od marży [zł]"),
                              ("s_marza_n", "Razem marża netto [zł]")]),
                pola("podpis", ("sporzadzil", "Sporządził (imię i nazwisko, funkcja)")),
            ),
            druk("R3", "Deklaracja składki na Turystyczny Fundusz Gwarancyjny (fragment)",
                pola("dane", ("organizator", "Organizator (nazwa, adres, NIP)", 3), ("wpis", "Nr wpisu do rejestru i organ prowadzący"),
                     ("okres", "Miesiąc i rok, za który składana jest deklaracja")),
                tabela("skladka", [kol("rodzaj", "Rodzaj imprezy"), kol("klienci", "Liczba klientów"), kol("stawka", "Stawka [zł]"), kol("kwota", "Kwota składki [zł]")],
                       stale=["impreza krajowa", "zagraniczna – transport inny niż lotniczy", "zagraniczna – transport lotniczy"],
                       razem=[("razem", "Razem składka do zapłaty [zł]")]),
                pola("koniec", ("termin", "Termin wpłaty"), ("osoba", "Sporządził (imię i nazwisko)")),
            ),
            druk("R4", "Polecenie przelewu",
                pola("przelew", ("nadawca", "Nazwa i adres zleceniodawcy", 2), ("rach_nadawcy", "Rachunek zleceniodawcy"), ("odbiorca", "Odbiorca"),
                     ("rach_odbiorcy", "Rachunek odbiorcy"), ("kwota", "Kwota [zł]"), ("tytul", "Tytuł przelewu", 2), ("data", "Data realizacji (najpóźniej)")),
            ),
        ],
    }

    ko = "Zasada konsekwencji: punkt przyznaje się także wtedy, gdy wartość jest poprawnie obliczona na podstawie błędnych danych wpisanych wcześniej."
    w = wiersze
    klucz = {
        "zadanie": ID,
        "prog_procent": 75,
        "rezultaty": [
            rezultat("R1", "Zestawienie kosztów imprezy do Berlina",
                kryt("R.1.1", f"Autokar: Rechnung Nr. 2027/1088; 2 400,00 EUR; {zl(bus)} zł"),
                kryt("R.1.2", f"Hotel: Rechnung Nr. H-5521; 20 pokoi × 2 noce × 95,00 EUR = {zl(hotel_eur)} EUR; {zl(hotel)} zł",
                     "Pokój pilota bezpłatny (Freiplatz)."),
                kryt("R.1.3", f"Przewodnik: 2 × 180,00 EUR = {zl(fuhr_eur)} EUR (Rechnung Nr. 2027/1088); {zl(fuhr)} zł"),
                kryt("R.1.4", f"Bilety Wyspa Muzeów: 40 × 12,00 EUR = {zl(mus_eur)} EUR; {zl(mus)} zł", "Pilot bezpłatnie."),
                kryt("R.1.5", f"Razem: {zl(eur)} EUR; {zl(zagr)} zł", ko),
                kryt("R.1.6", f"Pilot {zl(pilot)} zł; ubezpieczenie {zl(ubezp)} zł; suma kosztów imprezy {zl(A_k)} zł", ko),
            ),
            rezultat("R2", "Karta rozliczenia imprez – październik 2027",
                kryt("R.2.1", f"Berlin: przychód {zl(w[0][2])} zł; koszty {zl(w[0][3])} zł", ko),
                kryt("R.2.2", f"Berlin: marża brutto {zl(w[0][4])} zł; VAT {zl(w[0][5])} zł; marża netto {zl(w[0][6])} zł", ko),
                kryt("R.2.3", f"Zakopane: przychód {zl(w[1][2])} zł; koszty {zl(w[1][3])} zł"),
                kryt("R.2.4", f"Zakopane: marża brutto {zl(w[1][4])} zł; VAT {zl(w[1][5])} zł; marża netto {zl(w[1][6])} zł", ko),
                kryt("R.2.5", f"Kraków: przychód {zl(w[2][2])} zł; koszty {zl(w[2][3])} zł"),
                kryt("R.2.6", f"Kraków: marża brutto {zl(w[2][4])} zł; VAT {zl(w[2][5])} zł; marża netto {zl(w[2][6])} zł", ko),
                kryt("R.2.7", f"Razem przychód {zl(S(2))} zł; razem marża brutto {zl(S(4))} zł", ko),
                kryt("R.2.8", f"Razem VAT {zl(S(5))} zł; razem marża netto {zl(S(6))} zł; sporządził: Iwona Mak – główna księgowa", ko),
            ),
            rezultat("R3", "Deklaracja składki na TFG",
                kryt("R.3.1", "Organizator: Biuro Podróży Bałtyk Tour sp. z o.o., ul. Długa 50, 80-831 Gdańsk, NIP 583 100 20 30"),
                kryt("R.3.2", "Wpis nr 77/2016, Marszałek Województwa Pomorskiego; okres: październik 2027"),
                kryt("R.3.3", "Krajowe: 75 klientów × 0,00 zł = 0,00 zł"),
                kryt("R.3.4", f"Zagraniczna – transport inny niż lotniczy: 40 klientów × 2,00 zł = {zl(tfg)} zł; lotnicza: 0 klientów, 0,00 zł"),
                kryt("R.3.5", f"Razem składka: {zl(tfg)} zł", ko),
                kryt("R.3.6", "Termin wpłaty: 15.11.2027; sporządził: Iwona Mak"),
            ),
            rezultat("R4", "Polecenie przelewu",
                kryt("R.4.1", "Zleceniodawca: Biuro Podróży Bałtyk Tour sp. z o.o., ul. Długa 50, 80-831 Gdańsk; rachunek 60 1160 2202 0000 0003 1122 3344"),
                kryt("R.4.2", "Odbiorca: Ubezpieczeniowy Fundusz Gwarancyjny; rachunek 11 1130 1017 0019 9999 0000 0011"),
                kryt("R.4.3", f"Kwota: {zl(tfg)} zł", "Zgodnie z kwotą ocenianą w R.3.5."),
                kryt("R.4.4", "Tytuł: Składka TFG – październik 2027 – Biuro Podróży Bałtyk Tour sp. z o.o.; data realizacji najpóźniej 15.11.2027"),
            ),
        ],
    }
    return zad, klucz


POLA = {
    "R.1.1": ["R1.faktury.0"], "R.1.2": ["R1.faktury.1"], "R.1.3": ["R1.faktury.2"], "R.1.4": ["R1.faktury.3"],
    "R.1.5": ["R1.faktury.razem_eur", "R1.faktury.razem_pln"], "R.1.6": ["R1.krajowe"],
    "R.2.1": ["R2.imprezy.0.przychod", "R2.imprezy.0.koszty"], "R.2.2": ["R2.imprezy.0.marza_b", "R2.imprezy.0.vat", "R2.imprezy.0.marza_n"],
    "R.2.3": ["R2.imprezy.1.przychod", "R2.imprezy.1.koszty"], "R.2.4": ["R2.imprezy.1.marza_b", "R2.imprezy.1.vat", "R2.imprezy.1.marza_n"],
    "R.2.5": ["R2.imprezy.2.przychod", "R2.imprezy.2.koszty"], "R.2.6": ["R2.imprezy.2.marza_b", "R2.imprezy.2.vat", "R2.imprezy.2.marza_n"],
    "R.2.7": ["R2.imprezy.s_przychod", "R2.imprezy.s_marza_b"], "R.2.8": ["R2.imprezy.s_vat", "R2.imprezy.s_marza_n", "R2.podpis"],
    "R.3.1": ["R3.dane.organizator"], "R.3.2": ["R3.dane.wpis", "R3.dane.okres"], "R.3.3": ["R3.skladka.0"], "R.3.4": ["R3.skladka.1", "R3.skladka.2"],
    "R.3.5": ["R3.skladka.razem"], "R.3.6": ["R3.koniec"],
    "R.4.1": ["R4.przelew.nadawca", "R4.przelew.rach_nadawcy"], "R.4.2": ["R4.przelew.odbiorca", "R4.przelew.rach_odbiorcy"],
    "R.4.3": ["R4.przelew.kwota"], "R.4.4": ["R4.przelew.tytul", "R4.przelew.data"],
}
