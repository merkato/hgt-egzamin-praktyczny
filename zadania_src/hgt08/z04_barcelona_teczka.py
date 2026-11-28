from common import *

ID = "hgt08-p04-barcelona"


def build():
    U, P = 20, 1                                 # uczestnicy, pilot
    KURS = D("4.30")
    CENA = D("3900.00")
    przychod = r2(U * CENA)
    hotel_eur = 10 * 4 * D("110") + 1 * 4 * D("85")          # 10 DBL HB + 1 SGL pilota, 4 noce
    hotel = r2(hotel_eur * KURS)
    przelot = r2((U + P) * D("950"))
    transfer = r2(D("600") * KURS)
    wyc_eur = D("250") + (U + P) * D("26")
    wyc = r2(wyc_eur * KURS)
    ubezp = r2((U + P) * 5 * D("9"))
    pilot = r2(5 * D("450"))
    koszty = hotel + przelot + transfer + wyc + ubezp + pilot
    zaliczka = r2(przychod * D("0.30"))
    reszta = przychod - zaliczka

    zad = {
        "id": ID,
        "numer": "P04",
        "tytul": "Barcelona i Costa Brava – teczka imprezy, umowa i faktura",
        "kwalifikacja": "HGT.08",
        "nazwa_kwalifikacji": "Obsługa klienta oraz rozliczanie imprez i usług turystycznych",
        "czas_min": 180,
        "instrukcja": INSTRUKCJA_08,
        "polecenie": ("Korzystając z zamówienia klienta, informacji o organizatorze turystyki, potwierdzeń usługodawców, oferty hotelu "
                      "i opisu wycieczki w języku hiszpańskim, zasad obowiązujących w biurze oraz kursu walut, sporządź:"),
        "rezultaty": [
            {"id": "R1", "nazwa": "teczkę imprezy turystycznej (fragment)"},
            {"id": "R2", "nazwa": "umowę o udział w imprezie turystycznej (fragment)"},
            {"id": "R3", "nazwa": "fakturę – procedura marży dla biur podróży"},
            {"id": "R4", "nazwa": "informację dla uczestników o wycieczce po Barcelonie"},
        ],
        "uwagi_polecenia": ["Druki niezbędne do sporządzenia dokumentów znajdują się w arkuszu egzaminacyjnym.",
                            "Wszystkie dokumenty należy sporządzić w języku polskim."],
        "materialy": [
            material("Zamówienie klienta",
                dwukol(["Klub Turystyczny Wędrowiec", "ul. Świdnicka 20", "50-068 Wrocław", "NIP 897 300 40 50"],
                       ["Wrocław, 03.05.2027 r.", "", "Biuro Podróży Odra Travel sp. z o.o.", "ul. Ruska 5", "50-079 Wrocław"]),
                p("Zamawiamy imprezę **„Barcelona i Costa Brava”** w terminie **14–18.10.2027 r.** dla **20 członków klubu** "
                  "(osoby dorosłe, pokoje dwuosobowe) zgodnie z ofertą: cena **3 900,00 zł za osobę**. Prosimy o przelot czarterowy "
                  "z Wrocławia, zakwaterowanie w Lloret de Mar ze śniadaniami i kolacjami, transfery, opiekę pilota, ubezpieczenie "
                  "kosztów leczenia i NNW oraz całodniową wycieczkę do Barcelony z przewodnikiem i wstępem do Sagrada Família."),
                p("Umowę w imieniu klubu podpisze prezes – **Joanna Kruk**. Fakturę prosimy wystawić na klub.", "podpis"),
            ),
            material("Informacje o organizatorze i zasady obowiązujące w biurze",
                tab(["Dane", ""],
                    [["Nazwa", "Biuro Podróży Odra Travel sp. z o.o."], ["Adres", "ul. Ruska 5, 50-079 Wrocław"], ["NIP", "896 200 70 80"],
                     ["Rachunek", "29 1240 6670 1111 0010 5566 7788"],
                     ["Wpis do rejestru", "nr 301/2015, Marszałek Województwa Dolnośląskiego"],
                     ["Prezes zarządu", "Adam Wrona"], ["Specjalista ds. imprez (prowadzi teczkę)", "Ewa Sowa"],
                     ["Pilot", "Michał Bielski, tel. +48 604 100 200"]]),
                ul("kod imprezy: **BCN/10/2027**; umowa nr **88/2027** zawarta 10.05.2027 r. we Wrocławiu,",
                   "zaliczka 30% ceny całkowitej płatna w ciągu 7 dni od zawarcia umowy; pozostała kwota – najpóźniej 30 dni przed wyjazdem,",
                   "fakturę w procedurze marży na całą kwotę wystawia się w dniu zawarcia umowy; ostatnia faktura w maju 2027 r. miała numer 17/05/2027,",
                   "koszty w euro przelicza się po kursie **1 EUR = 4,30 zł** (zaokrąglenie do grosza)."),
            ),
            material("Potwierdzenia usługodawców (fragment)",
                tab(["Usługodawca", "Usługa", "Koszt"],
                    [["SkyCharter sp. z o.o., ul. Skarżyńskiego 36, 54-530 Wrocław", "przelot czarterowy Wrocław – Barcelona – Wrocław, 21 osób", "950,00 zł za osobę"],
                     ["Hotel Mar Azul, Lloret de Mar (Hiszpania)", "zgodnie z ofertą w języku hiszpańskim – 10 pokoi dwuosobowych i 1 jednoosobowy (pilot), 4 noce", "w euro – wg oferty"],
                     ["Autocares Costa, Girona (Hiszpania)", "transfer lotnisko Barcelona – hotel – lotnisko", "600,00 EUR za grupę"],
                     ["Visitas Barcelona S.L.", "wycieczka do Barcelony – przewodnik i bilety – wg opisu w języku hiszpańskim", "w euro – wg opisu"],
                     ["TU Bezpieczny Turysta S.A., ul. Prosta 1, 00-850 Warszawa", "ubezpieczenie KL i NNW, 21 osób, 5 dni", "9,00 zł za osobę za dzień"],
                     ["Michał Bielski", "usługa pilota, 5 dni", "450,00 zł brutto za dzień"]]),
            ),
            material("Oferta Hotelu Mar Azul",
                p("**Hotel Mar Azul** (hotel de cuatro estrellas) – Avinguda de la Mar 12, 17310 Lloret de Mar, España. A 100 metros de la playa, piscina exterior, "
                  "wifi gratuito."),
                tab(["Habitación", "Precio por noche (media pensión)"],
                    [["habitación doble (2 personas)", "110,00 EUR por habitación"], ["habitación individual", "85,00 EUR por habitación"]]),
                ul("media pensión: desayuno buffet (7:30–10:30) y cena (19:30–22:00),",
                   "entrada a partir de las 14:00, salida hasta las 12:00,",
                   "grupos: un tiempo de pago de 30 días antes de la llegada."),
                jezyk="es"),
            material("Excursión a Barcelona – Visitas Barcelona S.L.",
                p("Excursión de día completo con guía de habla polaca. Precio del guía: **250,00 EUR por grupo**. "
                  "Entrada a la Sagrada Família: **26,00 EUR por persona** (obligatoria la reserva de grupo)."),
                h3("Sagrada Família"),
                p("Basílica diseñada por Antoni Gaudí; las obras empezaron en 1882 y todavía continúan. Visita interior de 1,5 horas."),
                h3("Park Güell"),
                p("Parque con mosaicos de colores y vistas a toda la ciudad. Entrada libre a la zona exterior; 1 hora de paseo."),
                h3("La Rambla y el Mercado de la Boquería"),
                p("Paseo por la calle más famosa de Barcelona y visita al mercado de alimentos. Tiempo libre para el almuerzo (no incluido en el precio)."),
                jezyk="es"),
        ],
        "druki": [
            druk("R1", "Teczka imprezy turystycznej (fragment)",
                pola("impreza", ("kod", "Kod imprezy"), ("nazwa", "Nazwa imprezy"), ("termin", "Termin"), ("klient", "Klient (nazwa, adres)", 2),
                     ("umowa", "Nr i data umowy"), ("uczestnicy", "Liczba uczestników / pilot"), ("prowadzi", "Teczkę prowadzi (imię i nazwisko)"),
                     tytul="Dane imprezy"),
                tabela("uslugi", [kol("dostawca", "Usługodawca"), kol("zakres", "Zakres usługi"), kol("koszt", "Koszt [zł]")],
                       stale=["zakwaterowanie z wyżywieniem", "przelot", "transfery", "wycieczka do Barcelony", "ubezpieczenie", "pilot"],
                       razem=[("suma", "Suma kosztów imprezy [zł]")], tytul="Usługodawcy i koszty"),
                tabela("platnosci", [kol("rodzaj", "Płatność klienta"), kol("kwota", "Kwota [zł]"), kol("termin", "Termin")],
                       stale=["zaliczka 30%", "pozostała kwota"], razem=[("razem", "Cena całkowita imprezy [zł]")], tytul="Harmonogram płatności klienta"),
            ),
            druk("R2", "Umowa o udział w imprezie turystycznej (fragment)",
                luki("umowa",
                     "##UMOWA O UDZIAŁ W IMPREZIE TURYSTYCZNEJ nr {{nr:10}}",
                     "zawarta w dniu {{data:12}} we Wrocławiu pomiędzy Biurem Podróży Odra Travel sp. z o.o., ul. Ruska 5, 50-079 Wrocław, "
                     "reprezentowanym przez {{org_osoba:30}}, a {{klient:56:2}} reprezentowanym przez {{klient_osoba:30}}.",
                     "§ 1.",
                     "Organizator zobowiązuje się zorganizować imprezę {{nazwa:30}} w terminie {{termin:16}} dla {{uczestnicy:4}} uczestników.",
                     "§ 2.",
                     "W cenie: przelot {{przelot:40}}; zakwaterowanie: {{hotel:50}}; wyżywienie: {{wyzywienie:40}}; transfery; "
                     "wycieczka {{wycieczka:50}}; ubezpieczenie {{ubezpieczenie:30}}; opieka pilota.",
                     "§ 3.",
                     "Cena za osobę 3 900,00 zł; cena całkowita {{cena:12}} zł. Zaliczka {{zaliczka:12}} zł płatna do dnia {{termin_zaliczki:12}}, "
                     "pozostała kwota {{reszta:12}} zł płatna do dnia {{termin_reszty:12}} na rachunek {{konto:36}}.",
                     etykiety={"nr": "numer umowy", "data": "data zawarcia", "org_osoba": "reprezentant Organizatora", "klient": "Klient",
                               "klient_osoba": "reprezentant Klienta", "nazwa": "nazwa imprezy", "termin": "termin", "uczestnicy": "liczba uczestników",
                               "przelot": "przelot", "hotel": "zakwaterowanie", "wyzywienie": "wyżywienie", "wycieczka": "wycieczka",
                               "ubezpieczenie": "ubezpieczenie", "cena": "cena całkowita", "zaliczka": "zaliczka", "termin_zaliczki": "termin zaliczki",
                               "reszta": "pozostała kwota", "termin_reszty": "termin pozostałej kwoty", "konto": "rachunek"}),
            ),
            druk("R3", "Faktura – procedura marży dla biur podróży",
                pola("naglowek", ("nr", "Faktura nr"), ("miejsce_data", "Miejscowość, data wystawienia"),
                     ("sprzedawca", "Sprzedawca (nazwa, adres, NIP)", 3), ("nabywca", "Nabywca (nazwa, adres, NIP)", 3)),
                tabela("pozycje", [kol("nazwa", "Nazwa usługi"), kol("jm", "J.m."), kol("ilosc", "Ilość"), kol("cena", "Cena jednostkowa [zł]"),
                                   kol("wartosc", "Wartość [zł]")], wiersze=1, razem=[("razem", "Razem do zapłaty [zł]")]),
                pola("platnosc", ("slownie", "Słownie"), ("termin", "Termin i forma płatności", 2), ("adnotacja", "Adnotacja"),
                     ("wystawca", "Wystawił (imię i nazwisko)")),
            ),
            druk("R4", "Informacja dla uczestników o wycieczce po Barcelonie",
                tabela("atrakcje", [kol("nazwa", "Atrakcja"), kol("opis", "Opis (po polsku)"), kol("czas", "Czas zwiedzania / uwagi")],
                       stale=["Sagrada Família", "Park Güell", "La Rambla i targ La Boqueria"]),
                pola("info", ("przewodnik", "Przewodnik"), ("w_cenie", "W cenie / poza ceną", 2)),
            ),
        ],
    }

    ko = "Zasada konsekwencji: punkt przyznaje się także wtedy, gdy wartość jest poprawnie obliczona na podstawie błędnych danych wpisanych wcześniej."
    klucz = {
        "zadanie": ID,
        "prog_procent": 75,
        "rezultaty": [
            rezultat("R1", "Teczka imprezy turystycznej",
                kryt("R.1.1", "Kod BCN/10/2027; „Barcelona i Costa Brava”; 14–18.10.2027"),
                kryt("R.1.2", "Klient: Klub Turystyczny Wędrowiec, ul. Świdnicka 20, 50-068 Wrocław; umowa nr 88/2027 z 10.05.2027"),
                kryt("R.1.3", "20 uczestników + pilot; teczkę prowadzi Ewa Sowa"),
                kryt("R.1.4", f"Zakwaterowanie: Hotel Mar Azul, Lloret de Mar – 10 DBL i 1 SGL, 4 noce, HB; koszt {zl(hotel_eur)} EUR × 4,30 = {zl(hotel)} zł"),
                kryt("R.1.5", f"Przelot: SkyCharter sp. z o.o. – Wrocław – Barcelona – Wrocław, 21 os. × 950,00 zł = {zl(przelot)} zł"),
                kryt("R.1.6", f"Transfery: Autocares Costa – 600,00 EUR = {zl(transfer)} zł"),
                kryt("R.1.7", f"Wycieczka: Visitas Barcelona S.L. – przewodnik 250 EUR + 21 × 26 EUR = {zl(wyc_eur)} EUR = {zl(wyc)} zł"),
                kryt("R.1.8", f"Ubezpieczenie: TU Bezpieczny Turysta – 21 × 5 × 9,00 zł = {zl(ubezp)} zł; pilot: Michał Bielski 5 × 450,00 zł = {zl(pilot)} zł"),
                kryt("R.1.9", f"Suma kosztów: {zl(koszty)} zł", ko),
                kryt("R.1.10", f"Zaliczka {zl(zaliczka)} zł do 17.05.2027; pozostała kwota {zl(reszta)} zł do 14.09.2027; cena całkowita {zl(przychod)} zł"),
            ),
            rezultat("R2", "Umowa o udział w imprezie turystycznej",
                kryt("R.2.1", "Nr 88/2027; data 10.05.2027; Organizator reprezentowany przez Adama Wronę – Prezesa Zarządu"),
                kryt("R.2.2", "Klient: Klub Turystyczny Wędrowiec, ul. Świdnicka 20, 50-068 Wrocław; reprezentowany przez Joannę Kruk – Prezesa"),
                kryt("R.2.3", "Impreza „Barcelona i Costa Brava”; 14–18.10.2027; 20 uczestników"),
                kryt("R.2.4", "Przelot czarterowy Wrocław – Barcelona – Wrocław; Hotel Mar Azul**** w Lloret de Mar, pokoje dwuosobowe, 4 noclegi"),
                kryt("R.2.5", "Wyżywienie: śniadania i kolacje (HB); wycieczka do Barcelony z przewodnikiem (Sagrada Família); ubezpieczenie KL i NNW"),
                kryt("R.2.6", f"Cena całkowita {zl(przychod)} zł; zaliczka {zl(zaliczka)} zł do 17.05.2027", ko),
                kryt("R.2.7", f"Pozostała kwota {zl(reszta)} zł do 14.09.2027; rachunek 29 1240 6670 1111 0010 5566 7788", ko),
            ),
            rezultat("R3", "Faktura – procedura marży",
                kryt("R.3.1", "Nr 18/05/2027; Wrocław, 10.05.2027"),
                kryt("R.3.2", "Sprzedawca: Biuro Podróży Odra Travel sp. z o.o., ul. Ruska 5, 50-079 Wrocław, NIP 896 200 70 80"),
                kryt("R.3.3", "Nabywca: Klub Turystyczny Wędrowiec, ul. Świdnicka 20, 50-068 Wrocław, NIP 897 300 40 50"),
                kryt("R.3.4", "Usługa: impreza turystyczna „Barcelona i Costa Brava”, 14–18.10.2027; j.m. osoba; ilość 20"),
                kryt("R.3.5", f"Cena 3 900,00 zł; wartość i razem {zl(przychod)} zł; słownie: siedemdziesiąt osiem tysięcy złotych 00/100"),
                kryt("R.3.6", "Termin i forma: przelew – zaliczka do 17.05.2027, reszta do 14.09.2027 (lub zgodnie z umową)"),
                kryt("R.3.7", "Adnotacja „procedura marży dla biur podróży”, bez kwoty VAT; wystawił: Ewa Sowa"),
            ),
            rezultat("R4", "Informacja o wycieczce po Barcelonie",
                kryt("R.4.1", "Sagrada Família: bazylika projektu Antonio Gaudíego, budowa od 1882 r. i nadal trwa"),
                kryt("R.4.2", "Sagrada Família: zwiedzanie wnętrza 1,5 h (rezerwacja grupowa obowiązkowa)"),
                kryt("R.4.3", "Park Güell: park z kolorowymi mozaikami i widokiem na całe miasto"),
                kryt("R.4.4", "Park Güell: wstęp wolny do części zewnętrznej; spacer 1 h"),
                kryt("R.4.5", "La Rambla i La Boqueria: spacer najsłynniejszą ulicą Barcelony i wizyta na targu spożywczym"),
                kryt("R.4.6", "La Rambla: czas wolny na obiad – obiad poza ceną"),
                kryt("R.4.7", "Przewodnik mówiący po polsku; w cenie: przewodnik i wstęp do Sagrada Família; poza ceną: obiad"),
            ),
        ],
    }
    return zad, klucz


POLA = {
    "R.1.1": ["R1.impreza.kod", "R1.impreza.nazwa", "R1.impreza.termin"], "R.1.2": ["R1.impreza.klient", "R1.impreza.umowa"],
    "R.1.3": ["R1.impreza.uczestnicy", "R1.impreza.prowadzi"], "R.1.4": ["R1.uslugi.0"], "R.1.5": ["R1.uslugi.1"], "R.1.6": ["R1.uslugi.2"],
    "R.1.7": ["R1.uslugi.3"], "R.1.8": ["R1.uslugi.4", "R1.uslugi.5"], "R.1.9": ["R1.uslugi.suma"], "R.1.10": ["R1.platnosci"],
    "R.2.1": ["R2.umowa.nr", "R2.umowa.data", "R2.umowa.org_osoba"], "R.2.2": ["R2.umowa.klient", "R2.umowa.klient_osoba"],
    "R.2.3": ["R2.umowa.nazwa", "R2.umowa.termin", "R2.umowa.uczestnicy"], "R.2.4": ["R2.umowa.przelot", "R2.umowa.hotel"],
    "R.2.5": ["R2.umowa.wyzywienie", "R2.umowa.wycieczka", "R2.umowa.ubezpieczenie"],
    "R.2.6": ["R2.umowa.cena", "R2.umowa.zaliczka", "R2.umowa.termin_zaliczki"], "R.2.7": ["R2.umowa.reszta", "R2.umowa.termin_reszty", "R2.umowa.konto"],
    "R.3.1": ["R3.naglowek.nr", "R3.naglowek.miejsce_data"], "R.3.2": ["R3.naglowek.sprzedawca"], "R.3.3": ["R3.naglowek.nabywca"],
    "R.3.4": ["R3.pozycje.0.nazwa", "R3.pozycje.0.jm", "R3.pozycje.0.ilosc"],
    "R.3.5": ["R3.pozycje.0.cena", "R3.pozycje.0.wartosc", "R3.pozycje.razem", "R3.platnosc.slownie"], "R.3.6": ["R3.platnosc.termin"],
    "R.3.7": ["R3.platnosc.adnotacja", "R3.platnosc.wystawca"],
    "R.4.1": ["R4.atrakcje.0.opis"], "R.4.2": ["R4.atrakcje.0.czas"], "R.4.3": ["R4.atrakcje.1.opis"], "R.4.4": ["R4.atrakcje.1.czas"],
    "R.4.5": ["R4.atrakcje.2.opis"], "R.4.6": ["R4.atrakcje.2.czas"], "R.4.7": ["R4.info"],
}
