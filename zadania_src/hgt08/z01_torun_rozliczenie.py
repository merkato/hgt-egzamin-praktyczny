from common import *

ID = "hgt08-p01-torun"


def build():
    # ---------------- obliczenia klucza ----------------
    PL, OP = 25, 3                      # uczniowie płacący, opiekunowie bezpłatnie
    OS = PL + OP
    CENA = D("420.00")
    przychod = r2(PL * CENA)            # 10 500,00
    zal_os = r2(CENA * D("0.30"))       # 126,00
    zaliczka = r2(PL * zal_os)          # 3 150,00
    reszta = przychod - zaliczka        # 7 350,00
    pilot = r2(2 * D("380"))            # 760,00
    k_nocl = r2(OS * D("60"))
    k_wyz = r2(OS * (D("28") + D("22") + D("20") + D("15")))
    k_tr = D("2100.00")
    k_bil = r2(PL * D("15") + PL * D("18") + PL * D("24"))
    k_ub = r2(OS * 2 * D("4"))
    koszty = k_nocl + k_wyz + k_tr + k_bil + pilot + k_ub
    marza_b = przychod - koszty
    vat = vat_od_marzy(marza_b)
    marza_n = marza_b - vat

    zad = {
        "id": ID,
        "numer": "P01",
        "tytul": "Wycieczka szkolna do Torunia – umowy, dokumenty finansowe i rozliczenie",
        "kwalifikacja": "HGT.08",
        "nazwa_kwalifikacji": "Obsługa klienta oraz rozliczanie imprez i usług turystycznych",
        "czas_min": 180,
        "instrukcja": INSTRUKCJA_08,
        "polecenie": ("Korzystając z zamówienia wycieczki szkolnej, informacji o organizatorze turystyki, danych pilota wycieczek, "
                      "informacji o płatnościach, zestawienia faktur od usługodawców, opisu atrakcji Torunia w języku obcym "
                      "oraz informacji o zasadach rozliczania imprez w procedurze marży, sporządź:"),
        "rezultaty": [
            {"id": "R1", "nazwa": "umowę o udział w imprezie turystycznej (fragment)"},
            {"id": "R2", "nazwa": "umowę zlecenia zawartą z pilotem wycieczek"},
            {"id": "R3", "nazwa": "fakturę zaliczkową – procedura marży dla biur podróży"},
            {"id": "R4", "nazwa": "dowód wpłaty KP"},
            {"id": "R5", "nazwa": "kartę rozliczenia imprezy turystycznej"},
        ],
        "uwagi_polecenia": ["Druki niezbędne do sporządzenia dokumentów znajdują się w arkuszu egzaminacyjnym.",
                            "Wszystkie dokumenty należy sporządzić w języku polskim."],
        "materialy": [
            material("Zamówienie wycieczki szkolnej (wiadomość e-mail)",
                tab(["", ""], [["Od", "sekretariat@sp12plock.edu.pl"], ["Do", "biuro@koperniktour.pl"], ["Data", "02.03.2027 r."],
                               ["Temat", "Zamówienie wycieczki – Toruń"]]),
                p("Dzień dobry, w imieniu Szkoły Podstawowej nr 12 im. Janusza Korczaka w Płocku zamawiam **wycieczkę edukacyjną "
                  "„Toruń – miasto Kopernika”** w terminie **26–27.04.2027 r.** dla **25 uczniów klas 6** oraz **3 opiekunów** "
                  "(opiekunowie bezpłatnie). Akceptujemy cenę **420,00 zł za ucznia** zgodnie z ofertą."),
                ul("zakwaterowanie w Schronisku Młodzieżowym Toruńskie: uczniowie w 5 pokojach 5-osobowych, opiekunowie w pokoju 3-osobowym,",
                   "wyżywienie: od obiadu 26.04.2027 r. do śniadania 27.04.2027 r. oraz suchy prowiant na drogę powrotną 27.04.2027 r.,",
                   "transport: autokar o podwyższonym standardzie z klimatyzacją i WC, trasa Płock – Toruń – Płock,",
                   "opieka pilota wycieczek, ubezpieczenie NNW,",
                   "atrakcje: Dom Mikołaja Kopernika, Planetarium Orbitarium oraz Żywe Muzeum Piernika."),
                p("Fakturę proszę wystawić na: **Gmina Miasto Płock, Stary Rynek 1, 09-400 Płock, NIP 774 000 11 22**; odbiorca: "
                  "Szkoła Podstawowa nr 12 im. Janusza Korczaka, ul. Kolegialna 5, 09-402 Płock. Umowę w imieniu szkoły podpisze "
                  "dyrektor – **Agnieszka Zielińska**."),
            ),
            material("Informacje o organizatorze turystyki",
                tab(["Dane", ""],
                    [["Nazwa", "Biuro Podróży Kopernik Tour sp. z o.o."], ["Adres", "ul. Szeroka 10, 87-100 Toruń"],
                     ["NIP", "956 200 11 22"], ["Telefon / e-mail", "+48 56 622 40 40, biuro@koperniktour.pl"],
                     ["Rachunek bankowy", "55 1090 1014 0000 0001 2345 6789"],
                     ["Wpis do rejestru organizatorów turystyki", "nr 45/2018, prowadzony przez Marszałka Województwa Kujawsko-Pomorskiego"],
                     ["Dyrektor", "Jan Nowicki"], ["Kasjer", "Barbara Lipińska"], ["Księgowa", "Renata Sowa"]]),
                h3("Zasady obowiązujące w biurze"),
                ul("umowę o udział w imprezie zawarto **08.03.2027 r.** w 2 egzemplarzach; nadano jej numer **18/2027**,",
                   "zaliczka wynosi **30% ceny imprezy** i jest płatna przelewem w ciągu 7 dni od zawarcia umowy; pozostała kwota – "
                   "najpóźniej 14 dni przed rozpoczęciem imprezy,",
                   "faktury zaliczkowe wystawia się w dniu otrzymania zaliczki; numeracja faktur: kolejny numer/miesiąc/rok – "
                   "ostatnia faktura w marcu 2027 r. miała numer 11/03/2027,",
                   "dowody KP numeruje się kolejno – ostatni dowód w kwietniu 2027 r. miał numer 40/2027,",
                   "umowę zlecenia z pilotem zawiera się w Toruniu na 6 dni przed rozpoczęciem imprezy; umowy zlecenia mają numery "
                   "kolejne – ostatnia umowa miała numer 6/2027."),
            ),
            material("Dane pilota wycieczek i informacje o płatnościach",
                tab(["Pilot wycieczek", ""],
                    [["Imię i nazwisko", "Katarzyna Wiśniewska"], ["Dowód osobisty", "seria i nr CAB 482915"],
                     ["Adres zamieszkania", "ul. Lelewela 8/3, 87-100 Toruń"], ["Rachunek bankowy", "71 1140 2004 0000 3402 7766 1199"],
                     ["Wynagrodzenie", "380,00 zł brutto za dzień"]]),
                tab(["Data", "Operacja"],
                    [["12.03.2027", "wpływ na rachunek biura: 3 150,00 zł – zaliczka za wycieczkę wg umowy nr 18/2027, nadawca: Gmina Miasto Płock"],
                     ["09.04.2027", "dyrektor szkoły Agnieszka Zielińska wpłaciła w kasie biura gotówką pozostałą kwotę za wycieczkę"]]),
            ),
            material("Zestawienie faktur od usługodawców (koszty imprezy)",
                tab(["Usługodawca", "Usługa", "Kwota brutto"],
                    [["Schronisko Młodzieżowe Toruńskie", "28 noclegów × 60,00 zł", "1 680,00 zł"],
                     ["Schronisko Młodzieżowe Toruńskie", "wyżywienie: 28 os. × (obiad 28,00 + kolacja 22,00 + śniadanie 20,00 + suchy prowiant 15,00 zł)", "2 380,00 zł"],
                     ["Przewozy Wisła-Bus", "autokar Płock – Toruń – Płock, 2 dni", "2 100,00 zł"],
                     ["Muzeum Okręgowe w Toruniu", "Dom Mikołaja Kopernika – 25 biletów ulgowych × 15,00 zł (opiekunowie bezpłatnie)", "375,00 zł"],
                     ["Centrum Badań Kosmicznych Orbitarium", "Planetarium – 25 biletów ulgowych × 18,00 zł", "450,00 zł"],
                     ["Żywe Muzeum Piernika", "warsztaty – 25 biletów × 24,00 zł", "600,00 zł"],
                     ["TU Bezpieczny Turysta", "NNW 28 os. × 2 dni × 4,00 zł", "224,00 zł"]]),
                p("Koszt wynagrodzenia pilota wynika z umowy zlecenia."),
            ),
            material("Zasady rozliczania imprezy w procedurze marży (fragment)",
                ul("przychód ze sprzedaży imprezy = cena za uczestnika płacącego × liczba uczestników płacących,",
                   "marża brutto = przychód ze sprzedaży – koszty usług nabytych dla bezpośredniej korzyści turysty (suma kosztów brutto),",
                   "podatek VAT należny od marży = marża brutto × 23/123 (zaokrąglenie do grosza),",
                   "marża netto = marża brutto – podatek VAT należny,",
                   "na fakturze w procedurze marży nie wykazuje się kwoty podatku VAT; faktura zawiera wyrazy "
                   "„procedura marży dla biur podróży”."),
            ),
            material("Toruń – places to visit (fragment)",
                h3("Nicolaus Copernicus House"), p("A Gothic tenement house where the astronomer was born in 1473. Exhibition about his life and work. Visiting time: 1 hour."),
                h3("Orbitarium Planetarium"), p("A modern planetarium with a dome screen. The show takes 45 minutes."),
                h3("Living Museum of Gingerbread"), p("Interactive workshops: participants bake their own gingerbread using traditional methods. Duration: 1 hour."),
                h3("Leaning Tower"), p("A medieval tower leaning about 1.5 m from the vertical – free entry to the courtyard."),
                jezyk="en"),
        ],
        "druki": [
            druk("R1", "Umowa o udział w imprezie turystycznej (fragment)",
                luki("umowa",
                     "##UMOWA O UDZIAŁ W IMPREZIE TURYSTYCZNEJ nr {{nr:10}}",
                     "zawarta w dniu {{data:14}} pomiędzy Biurem Podróży Kopernik Tour sp. z o.o., ul. Szeroka 10, 87-100 Toruń, "
                     "reprezentowanym przez {{org_osoba:30}}, zwanym dalej Organizatorem, a {{klient:60:2}} reprezentowaną przez "
                     "{{klient_osoba:34}}, zwaną dalej Klientem.",
                     "§ 1.",
                     "Klient zamawia organizację imprezy turystycznej: rodzaj imprezy: {{rodzaj:24}} pod hasłem {{haslo:28}}, "
                     "w terminie {{termin:16}}, na trasie {{trasa:26}}.",
                     "§ 2.",
                     "W cenie imprezy uwzględniono: 1. zakwaterowanie – rodzaj, nazwa obiektu: {{obiekt:44}}; liczba i rodzaje pokoi: {{pokoje:40}}",
                     "2. wyżywienie: od {{wyz_od:30}} do {{wyz_do:30}} oraz {{wyz_oraz:30}}",
                     "3. transport – rodzaj i standard: {{transport:30}}; wyposażenie: {{wyposazenie:20}}",
                     "4. ubezpieczenie NNW, 5. opiekę pilota wycieczek, 6. atrakcje: {{atrakcje:60:2}}",
                     "§ 3.",
                     "Cena imprezy dla 1 uczestnika: 420,00 zł; całkowity koszt dla grupy: {{koszt:12}} zł, przy założeniu {{uczestnicy:4}} uczestników, "
                     "w tym {{placacy:4}} osób płacących i {{opiekunowie:4}} opiekunów bezpłatnie. Zaliczka 30%: {{zaliczka:10}} zł płatna do dnia "
                     "{{termin_zaliczki:12}}; pozostała kwota płatna najpóźniej do dnia {{termin_reszty:12}}.",
                     "§ 4.",
                     "Organizator posiada wpis do rejestru organizatorów turystyki nr {{wpis:10}} prowadzonego przez {{rejestr:44}}.",
                     "Umowę sporządzono w {{egzemplarze:4}} jednobrzmiących egzemplarzach, po jednym dla każdej ze stron.",
                     etykiety={"nr": "numer umowy", "data": "data zawarcia", "org_osoba": "osoba reprezentująca Organizatora (imię, nazwisko – funkcja)",
                               "klient": "Klient (nazwa, adres)", "klient_osoba": "osoba reprezentująca Klienta", "rodzaj": "rodzaj imprezy",
                               "haslo": "hasło imprezy", "termin": "termin", "trasa": "trasa", "obiekt": "obiekt zakwaterowania", "pokoje": "pokoje",
                               "wyz_od": "wyżywienie od", "wyz_do": "wyżywienie do", "wyz_oraz": "wyżywienie oraz", "transport": "transport",
                               "wyposazenie": "wyposażenie autokaru", "atrakcje": "atrakcje", "koszt": "całkowity koszt", "uczestnicy": "liczba uczestników",
                               "placacy": "osoby płacące", "opiekunowie": "opiekunowie bezpłatnie", "zaliczka": "zaliczka",
                               "termin_zaliczki": "termin zaliczki", "termin_reszty": "termin pozostałej kwoty", "wpis": "nr wpisu",
                               "rejestr": "organ prowadzący rejestr", "egzemplarze": "liczba egzemplarzy"}),
            ),
            druk("R2", "Umowa zlecenia zawarta z pilotem wycieczek",
                luki("umowa",
                     "##UMOWA ZLECENIA nr {{nr:8}}",
                     "zawarta w {{miejsce:14}} w dniu {{data:12}} pomiędzy {{zleceniodawca:60:2}} reprezentowanym przez {{osoba:30}}, "
                     "zwanym dalej Zleceniodawcą, a {{zleceniobiorca:28}} legitymującą się dowodem osobistym seria i nr {{dowod:12}}, "
                     "zamieszkałą w {{adres:36}}, zwaną dalej Zleceniobiorcą.",
                     "§ 1.",
                     "Zleceniodawca zleca, a Zleceniobiorca zobowiązuje się wykonać usługę {{usluga:16}} podczas wycieczki szkolnej na trasie "
                     "{{trasa:26}} w terminie {{termin:16}}.",
                     "§ 2.",
                     "Wynagrodzenie brutto: 380,00 zł/dzień, tj. łącznie {{kwota:10}} zł (słownie: {{slownie:50}}), przekazane na konto {{konto:36}}.",
                     "§ 3.",
                     "Umowę sporządzono w 2 jednobrzmiących egzemplarzach po {{egz:3}} dla każdej ze stron.",
                     ">>Zleceniodawca: {{podpis_zl:24}}    Zleceniobiorca: {{podpis_zb:24}}",
                     etykiety={"nr": "numer umowy", "miejsce": "miejscowość", "data": "data zawarcia", "zleceniodawca": "Zleceniodawca",
                               "osoba": "osoba reprezentująca", "zleceniobiorca": "Zleceniobiorca", "dowod": "dowód osobisty", "adres": "adres",
                               "usluga": "usługa", "trasa": "trasa", "termin": "termin", "kwota": "wynagrodzenie łącznie", "slownie": "słownie",
                               "konto": "konto Zleceniobiorcy", "egz": "egzemplarze dla strony", "podpis_zl": "podpis Zleceniodawcy",
                               "podpis_zb": "podpis Zleceniobiorcy"}),
            ),
            druk("R3", "Faktura zaliczkowa – procedura marży dla biur podróży",
                pola("naglowek", ("nr", "Numer faktury"), ("miejsce", "Miejscowość wystawienia"), ("data", "Data wystawienia"),
                     ("data_zaliczki", "Data otrzymania zaliczki"), ("sprzedawca", "Sprzedawca (nazwa, adres, NIP)", 3),
                     ("nabywca", "Nabywca (nazwa, adres, NIP)", 3), ("odbiorca", "Odbiorca (nazwa, adres)", 2)),
                tabela("pozycje", [kol("nazwa", "Nazwa usługi"), kol("jm", "J.m."), kol("ilosc", "Ilość"), kol("cena", "Cena jednostkowa [zł]"),
                                   kol("wartosc", "Wartość [zł]")], wiersze=1, razem=[("razem", "Razem do zapłaty [zł]")]),
                pola("platnosc", ("slownie", "Słownie"), ("forma", "Forma zapłaty"), ("zaplacono", "Zapłacono [zł]"),
                     ("adnotacja", "Adnotacja wymagana na fakturze"), ("wystawca", "Imię i nazwisko wystawcy")),
            ),
            druk("R4", "Dowód wpłaty – pokwitowanie KP",
                pola("kp", ("firma", "Dane firmy (pełna nazwa, adres)", 2), ("nr", "Nr dowodu KP"), ("data", "Data"),
                     ("od_kogo", "Od kogo (pełna nazwa, adres)", 2), ("za_co", "Za co", 2), ("kwota", "Kwota [zł]"),
                     ("slownie", "Słownie"), ("kasjer", "Kwotę powyższą otrzymałem – kasjer (imię i nazwisko)")),
            ),
            druk("R5", "Karta rozliczenia imprezy turystycznej",
                pola("impreza", ("nazwa", "Impreza (nazwa, termin)"), ("klient", "Klient"), ("umowa", "Nr umowy")),
                tabela("koszty", [kol("pozycja", "Koszt"), kol("kwota", "Kwota brutto [zł]")],
                       stale=["noclegi", "wyżywienie", "transport", "bilety wstępu i warsztaty", "wynagrodzenie pilota", "ubezpieczenie NNW"],
                       razem=[("suma", "Suma kosztów [zł]")], tytul="Koszty imprezy"),
                pola("wynik", ("przychod", "Przychód ze sprzedaży imprezy [zł]"), ("marza_b", "Marża brutto [zł]"),
                     ("vat", "Podatek VAT należny od marży [zł]"), ("marza_n", "Marża netto [zł]"), ("sporzadzil", "Sporządził (imię i nazwisko)"),
                     tytul="Wynik imprezy"),
            ),
        ],
    }

    ko_txt = "Zasada konsekwencji: punkt przyznaje się także wtedy, gdy wartość jest poprawnie obliczona na podstawie błędnych danych wpisanych wcześniej."
    klucz = {
        "zadanie": ID,
        "prog_procent": 75,
        "rezultaty": [
            rezultat("R1", "Umowa o udział w imprezie turystycznej",
                kryt("R.1.1", "Nr 18/2027; data zawarcia 08.03.2027 r.; Organizator reprezentowany przez: Jan Nowicki – Dyrektor"),
                kryt("R.1.2", "Klient: Gmina Miasto Płock (Stary Rynek 1, 09-400 Płock) – Szkoła Podstawowa nr 12 w Płocku; reprezentowana przez Agnieszkę Zielińską – dyrektor szkoły",
                     "Dopuszcza się zapis: Szkoła Podstawowa nr 12 im. Janusza Korczaka, ul. Kolegialna 5, 09-402 Płock."),
                kryt("R.1.3", "Rodzaj: wycieczka szkolna / edukacyjna; hasło: „Toruń – miasto Kopernika”; termin 26–27.04.2027; trasa Płock – Toruń – Płock"),
                kryt("R.1.4", "Zakwaterowanie: Schronisko Młodzieżowe Toruńskie w Toruniu; 5 pokoi 5-osobowych i 1 pokój 3-osobowy"),
                kryt("R.1.5", "Wyżywienie: od obiadu 26.04.2027 do śniadania 27.04.2027 oraz suchy prowiant 27.04.2027"),
                kryt("R.1.6", "Transport: autokar o podwyższonym standardzie; wyposażenie: klimatyzacja, WC"),
                kryt("R.1.7", "Atrakcje: Dom Mikołaja Kopernika, Planetarium Orbitarium, Żywe Muzeum Piernika (bez innych atrakcji)"),
                kryt("R.1.8", f"Całkowity koszt {zl(przychod)} zł; 28 uczestników, 25 płacących, 3 opiekunów bezpłatnie"),
                kryt("R.1.9", f"Zaliczka {zl(zaliczka)} zł do 15.03.2027 r.; pozostała kwota do 12.04.2027 r.", ko_txt),
                kryt("R.1.10", "Wpis nr 45/2018, Marszałek Województwa Kujawsko-Pomorskiego; 2 egzemplarze"),
            ),
            rezultat("R2", "Umowa zlecenia zawarta z pilotem wycieczek",
                kryt("R.2.1", "Nr 7/2027; zawarta w Toruniu w dniu 20.04.2027 r."),
                kryt("R.2.2", "Zleceniodawca: Biuro Podróży Kopernik Tour sp. z o.o., ul. Szeroka 10, 87-100 Toruń; reprezentowany przez Jana Nowickiego – Dyrektora"),
                kryt("R.2.3", "Zleceniobiorca: Katarzyna Wiśniewska; dowód CAB 482915; zamieszkała: ul. Lelewela 8/3, 87-100 Toruń"),
                kryt("R.2.4", "Usługa: pilotażu (pilota wycieczek); trasa Płock – Toruń – Płock; termin 26–27.04.2027"),
                kryt("R.2.5", f"Wynagrodzenie łącznie: {zl(pilot)} zł; słownie: siedemset sześćdziesiąt złotych 00/100"),
                kryt("R.2.6", "Konto: 71 1140 2004 0000 3402 7766 1199; egzemplarze po 1; podpisy: Jan Nowicki, Katarzyna Wiśniewska"),
            ),
            rezultat("R3", "Faktura zaliczkowa – procedura marży",
                kryt("R.3.1", "Nr 12/03/2027; Toruń; data wystawienia i data otrzymania zaliczki: 12.03.2027 r."),
                kryt("R.3.2", "Sprzedawca: Biuro Podróży Kopernik Tour sp. z o.o., ul. Szeroka 10, 87-100 Toruń, NIP 956 200 11 22"),
                kryt("R.3.3", "Nabywca: Gmina Miasto Płock, Stary Rynek 1, 09-400 Płock, NIP 774 000 11 22; odbiorca: Szkoła Podstawowa nr 12, ul. Kolegialna 5, 09-402 Płock"),
                kryt("R.3.4", "Nazwa usługi: zaliczka na wycieczkę szkolną do Torunia 26–27.04.2027 (wg umowy 18/2027); j.m. osoba; ilość 25"),
                kryt("R.3.5", f"Cena jednostkowa {zl(zal_os)} zł; wartość i razem {zl(zaliczka)} zł; słownie: trzy tysiące sto pięćdziesiąt złotych 00/100"),
                kryt("R.3.6", f"Forma zapłaty: przelew; zapłacono: {zl(zaliczka)} zł"),
                kryt("R.3.7", "Adnotacja: „procedura marży dla biur podróży”; brak kwoty VAT na fakturze; wystawca: Renata Sowa",
                     "Dopuszcza się wystawcę: Jan Nowicki."),
            ),
            rezultat("R4", "Dowód wpłaty KP",
                kryt("R.4.1", "Firma: Biuro Podróży Kopernik Tour sp. z o.o., ul. Szeroka 10, 87-100 Toruń"),
                kryt("R.4.2", "Nr KP 41/2027; data 09.04.2027 r."),
                kryt("R.4.3", "Od kogo: Szkoła Podstawowa nr 12 w Płocku (Gmina Miasto Płock) – wpłacająca Agnieszka Zielińska"),
                kryt("R.4.4", "Za co: pozostała kwota (dopłata) za wycieczkę szkolną do Torunia 26–27.04.2027 wg umowy nr 18/2027"),
                kryt("R.4.5", f"Kwota {zl(reszta)} zł; słownie: siedem tysięcy trzysta pięćdziesiąt złotych 00/100", ko_txt),
                kryt("R.4.6", "Kasjer: Barbara Lipińska"),
            ),
            rezultat("R5", "Karta rozliczenia imprezy turystycznej",
                kryt("R.5.1", "Impreza: wycieczka szkolna „Toruń – miasto Kopernika”, 26–27.04.2027; klient SP nr 12 w Płocku; umowa 18/2027"),
                kryt("R.5.2", f"Noclegi {zl(k_nocl)} zł; wyżywienie {zl(k_wyz)} zł; transport {zl(k_tr)} zł"),
                kryt("R.5.3", f"Bilety wstępu i warsztaty {zl(k_bil)} zł; pilot {zl(pilot)} zł; ubezpieczenie {zl(k_ub)} zł"),
                kryt("R.5.4", f"Suma kosztów: {zl(koszty)} zł", ko_txt),
                kryt("R.5.5", f"Przychód ze sprzedaży: {zl(przychod)} zł"),
                kryt("R.5.6", f"Marża brutto: {zl(marza_b)} zł", ko_txt),
                kryt("R.5.7", f"VAT od marży (23/123): {zl(vat)} zł", ko_txt),
                kryt("R.5.8", f"Marża netto: {zl(marza_n)} zł", ko_txt),
            ),
        ],
    }
    return zad, klucz


POLA = {
    "R.1.1": ["R1.umowa.nr", "R1.umowa.data", "R1.umowa.org_osoba"], "R.1.2": ["R1.umowa.klient", "R1.umowa.klient_osoba"],
    "R.1.3": ["R1.umowa.rodzaj", "R1.umowa.haslo", "R1.umowa.termin", "R1.umowa.trasa"], "R.1.4": ["R1.umowa.obiekt", "R1.umowa.pokoje"],
    "R.1.5": ["R1.umowa.wyz_od", "R1.umowa.wyz_do", "R1.umowa.wyz_oraz"], "R.1.6": ["R1.umowa.transport", "R1.umowa.wyposazenie"],
    "R.1.7": ["R1.umowa.atrakcje"], "R.1.8": ["R1.umowa.koszt", "R1.umowa.uczestnicy", "R1.umowa.placacy", "R1.umowa.opiekunowie"],
    "R.1.9": ["R1.umowa.zaliczka", "R1.umowa.termin_zaliczki", "R1.umowa.termin_reszty"], "R.1.10": ["R1.umowa.wpis", "R1.umowa.rejestr", "R1.umowa.egzemplarze"],
    "R.2.1": ["R2.umowa.nr", "R2.umowa.miejsce", "R2.umowa.data"], "R.2.2": ["R2.umowa.zleceniodawca", "R2.umowa.osoba"],
    "R.2.3": ["R2.umowa.zleceniobiorca", "R2.umowa.dowod", "R2.umowa.adres"], "R.2.4": ["R2.umowa.usluga", "R2.umowa.trasa", "R2.umowa.termin"],
    "R.2.5": ["R2.umowa.kwota", "R2.umowa.slownie"], "R.2.6": ["R2.umowa.konto", "R2.umowa.egz", "R2.umowa.podpis_zl", "R2.umowa.podpis_zb"],
    "R.3.1": ["R3.naglowek.nr", "R3.naglowek.miejsce", "R3.naglowek.data", "R3.naglowek.data_zaliczki"], "R.3.2": ["R3.naglowek.sprzedawca"],
    "R.3.3": ["R3.naglowek.nabywca", "R3.naglowek.odbiorca"], "R.3.4": ["R3.pozycje.0.nazwa", "R3.pozycje.0.jm", "R3.pozycje.0.ilosc"],
    "R.3.5": ["R3.pozycje.0.cena", "R3.pozycje.0.wartosc", "R3.pozycje.razem", "R3.platnosc.slownie"],
    "R.3.6": ["R3.platnosc.forma", "R3.platnosc.zaplacono"], "R.3.7": ["R3.platnosc.adnotacja", "R3.platnosc.wystawca"],
    "R.4.1": ["R4.kp.firma"], "R.4.2": ["R4.kp.nr", "R4.kp.data"], "R.4.3": ["R4.kp.od_kogo"], "R.4.4": ["R4.kp.za_co"],
    "R.4.5": ["R4.kp.kwota", "R4.kp.slownie"], "R.4.6": ["R4.kp.kasjer"],
    "R.5.1": ["R5.impreza"], "R.5.2": ["R5.koszty.0", "R5.koszty.1", "R5.koszty.2"], "R.5.3": ["R5.koszty.3", "R5.koszty.4", "R5.koszty.5"],
    "R.5.4": ["R5.koszty.suma"], "R.5.5": ["R5.wynik.przychod"], "R.5.6": ["R5.wynik.marza_b"], "R.5.7": ["R5.wynik.vat"], "R.5.8": ["R5.wynik.marza_n"],
}
