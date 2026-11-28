from common import *

ID = "hgt07-p06-ustka"

DATY = ["05.07.2027", "06.07.2027", "07.07.2027", "08.07.2027", "09.07.2027", "10.07.2027", "11.07.2027"]


def build():
    # ---------------- obliczenia klucza ----------------
    U, K, T = 24, 1, 2                   # uczestnicy, kierownik, trenerzy
    OS = U + K + T                       # 27 osób
    N = 6                                # noclegów
    p4, p2, p1 = 6, 1, 1                 # pokoje: 4-os. (uczestnicy), 2-os. (trenerzy), 1-os. (kierownik)
    n4, n2, n1 = r2(p4 * D("240") * N), r2(p2 * D("150") * N), r2(p1 * D("100") * N)
    nocl = n4 + n2 + n1
    sn = r2(6 * D("22") * OS)            # śniadania dni 2–7
    ob = r2(5 * D("30") * OS)            # obiady dni 1–6 bez dnia 4 (wycieczka)
    ko = r2(6 * D("24") * OS)            # kolacje dni 1–6
    sp = r2(2 * D("18") * OS)            # suchy prowiant: dzień 4 i droga powrotna
    wyz = sn + ob + ko + sp
    tr_tam, tr_pow, tr_wyc = D("1500"), D("1500"), D("900")
    trans = tr_tam + tr_pow + tr_wyc
    kier = r2(K * D("180") * 7)
    tren = r2(T * D("150") * 7)
    rat = r2(3 * D("200"))               # ratownik: plażowanie w dniach 2, 3 i 6
    kadra = kier + tren + rat
    boisko = r2(4 * 2 * D("80"))         # treningi 2 h w dniach 2, 3, 5, 6
    spn_u, spn_n, przew = r2(U * D("6")), r2((K + T) * D("12")), D("350")
    rej_u, rej_n = r2(U * D("35")), r2(1 * D("45"))   # 2 opiekunów bezpłatnie (1 na 10 biletów ulgowych)
    ognisko = D("300")
    uslugi = boisko + spn_u + spn_n + przew + rej_u + rej_n + ognisko
    ub = r2(OS * 7 * D("3.50"))
    suma, marza, vat, cena = licz_podsumowanie(nocl + wyz + trans + kadra + uslugi + ub, 12)
    cena_os = ceil_to(cena / U, 1)
    zaliczka = r2(cena_os * U * D("0.3"))

    zad = {
        "id": ID,
        "numer": "P06",
        "tytul": "Obóz sportowy nad morzem – Ustka (program ramowy)",
        "kwalifikacja": "HGT.07",
        "nazwa_kwalifikacji": "Przygotowanie imprez i usług turystycznych",
        "czas_min": 180,
        "instrukcja": INSTRUKCJA,
        "polecenie": ("Korzystając z zamówienia na organizację obozu sportowego, informacji o biurze podróży, informacji niezbędnych "
                      "do kalkulacji ceny obozu, oferty ośrodka wypoczynkowego, oferty przewoźnika oraz oferty atrakcji turystycznych "
                      "w języku obcym, sporządź:"),
        "rezultaty": [
            {"id": "R1", "nazwa": "ramowy program obozu sportowego"},
            {"id": "R2", "nazwa": "kalkulację ceny imprezy turystycznej"},
            {"id": "R3", "nazwa": "potwierdzenie przyjęcia zamówienia"},
            {"id": "R4", "nazwa": "zgłoszenie wypoczynku dzieci i młodzieży do kuratorium oświaty"},
        ],
        "uwagi_polecenia": ["Druki niezbędne do sporządzenia dokumentów znajdują się w arkuszu egzaminacyjnym.",
                            "Wszystkie dokumenty należy sporządzić w języku polskim.",
                            "Program ramowy zawiera główne punkty programu w kolejnych dniach – bez godzin."],
        "materialy": [
            material("Zamówienie na organizację obozu sportowego",
                dwukol(["Uczniowski Klub Sportowy Orlik", "ul. Toruńska 112", "85-844 Bydgoszcz", "tel. +48 52 340 12 12"],
                       ["Bydgoszcz, 15.02.2027 r.", "", "Biuro Turystyczne Kujawiak", "ul. Gdańska 40", "85-005 Bydgoszcz"]),
                p("Proszę o zorganizowanie **obozu piłkarskiego w Ustce** w terminie **05–11.07.2027 r.** dla **24 zawodników** "
                  "naszego klubu (chłopcy w wieku 11–14 lat), **kierownika obozu** oraz **2 trenerów**, którzy pełnią także funkcję wychowawców."),
                p("Podczas organizacji obozu proszę uwzględnić:"),
                ul("przejazd autokarem z Bydgoszczy do Ustki i z powrotem oraz na wycieczkę całodniową,",
                   "zakwaterowanie w Ośrodku Wypoczynkowym Bałtycka Fala w Ustce: zawodnicy w pokojach 4-osobowych, trenerzy "
                   "w pokoju 2-osobowym, kierownik w pokoju 1-osobowym,",
                   "wyżywienie od obiadu w dniu przyjazdu do śniadania w dniu wyjazdu; podczas wycieczki całodniowej oraz na drogę "
                   "powrotną – suchy prowiant zamiast obiadu,",
                   "w drugim, trzecim, piątym i szóstym dniu obozu – 2-godzinny trening na boisku ośrodka przed obiadem,",
                   "w drugim, trzecim i szóstym dniu – plażowanie po obiedzie pod opieką ratownika wodnego,",
                   "w czwartym dniu – całodniową wycieczkę do Łeby: ruchome wydmy w Słowińskim Parku Narodowym z przewodnikiem,",
                   "w piątym dniu po obiedzie – rejs statkiem z portu w Ustce,",
                   "w szóstym dniu po kolacji – ognisko pożegnalne,",
                   "w pierwszym dniu po obiedzie – spacer zapoznawczy po Ustce z kierownikiem obozu,",
                   "ubezpieczenie NNW wszystkich uczestników i kadry,",
                   "nieuwzględnianie innych atrakcji."),
                p("Koszty kadry proszę wliczyć w cenę obozu dla zawodników. Proszę o przesłanie potwierdzenia przyjęcia zamówienia, "
                  "ramowego programu obozu oraz ceny za jednego uczestnika."),
                p("Kierownik obozu: **Paweł Grabowski**, tel. +48 601 220 330.", "podpis"),
                p("Z poważaniem<br>Marek Lis – Prezes UKS Orlik", "podpis"),
            ),
            material("Informacje o biurze podróży",
                tab(["Dane", "Biuro Turystyczne Kujawiak"],
                    [["Adres", "ul. Gdańska 40, 85-005 Bydgoszcz"], ["Telefon / e-mail", "+48 52 321 44 00, biuro@kujawiak-tour.pl"],
                     ["NIP", "554 210 33 44"], ["Wpis do rejestru organizatorów turystyki", "nr 112/2019, Marszałek Województwa Kujawsko-Pomorskiego"],
                     ["Osoba przygotowująca dokumenty", "Anna Wierzbicka – specjalista ds. turystyki"],
                     ["Konto bankowe", "PKO BP 21 1020 1026 0000 1102 0333 4455"]]),
                h3("Zasady obowiązujące w biurze"),
                ul("potwierdzenie przyjęcia zamówienia wysyła się w ciągu 7 dni od daty otrzymania zamówienia,",
                   "zaliczka wynosi 30% ceny całkowitej obozu (cena za uczestnika × liczba uczestników) i jest płatna w terminie 14 dni "
                   "od daty potwierdzenia przyjęcia zamówienia,",
                   "wypoczynek dzieci i młodzieży biuro zgłasza do kuratorium oświaty właściwego ze względu na **siedzibę organizatora** – "
                   "Kuratorium Oświaty w Bydgoszczy, ul. Konarskiego 1–3, 85-066 Bydgoszcz."),
            ),
            material("Informacje niezbędne do kalkulacji ceny obozu",
                ul("marża biura: **12%** sumy kosztów świadczeń, podatek VAT: 23% od marży,",
                   "cenę za jednego uczestnika (zawodnika) zaokrągla się w górę do pełnych złotych,",
                   "wynagrodzenie kierownika obozu: 180,00 zł brutto za dzień; trenera – wychowawcy: 150,00 zł brutto za dzień "
                   "(wynagrodzenie za każdy dzień obozu),",
                   "ratownik wodny: 200,00 zł brutto za dzień plażowania,",
                   "ubezpieczenie NNW: 3,50 zł za osobę za dzień (zawodnicy i kadra),",
                   "ognisko pożegnalne (drewno, kiełbaski, napoje): 300,00 zł za grupę."),
            ),
            material("Oferta Ośrodka Wypoczynkowego Bałtycka Fala w Ustce (fragment)",
                p("Ośrodek Wypoczynkowy Bałtycka Fala, ul. Wczasowa 7, 76-270 Ustka – 300 m od plaży, boisko piłkarskie ze sztuczną "
                  "nawierzchnią, świetlica, miejsce na ognisko."),
                tab(["Pokój", "Cena za pokój za noc (brutto)"],
                    [["1-osobowy", "100,00 zł"], ["2-osobowy", "150,00 zł"], ["3-osobowy", "200,00 zł"], ["4-osobowy", "240,00 zł"]],
                    tytul="Noclegi"),
                tab(["Posiłek", "Godziny", "Cena za osobę (brutto)"],
                    [["śniadanie", "8:00–9:30", "22,00 zł"], ["obiad", "13:00–14:30", "30,00 zł"], ["kolacja", "18:00–19:30", "24,00 zł"],
                     ["suchy prowiant", "wydawany przy śniadaniu", "18,00 zł"]], tytul="Wyżywienie"),
                ul("doba hotelowa: 14:00–10:00,", "wynajem boiska: 80,00 zł za godzinę,",
                   "grupy zorganizowane: obowiązkowe zgłoszenie godzin korzystania z boiska."),
            ),
            material("Oferta przewoźnika – Kujawy Bus (fragment)",
                tab(["Usługa (autokar 35-miejscowy)", "Cena brutto"],
                    [["przejazd Bydgoszcz – Ustka (jednorazowy)", "1 500,00 zł"], ["przejazd Ustka – Bydgoszcz (jednorazowy)", "1 500,00 zł"],
                     ["wycieczka całodniowa z Ustki (do 150 km, do 10 h)", "900,00 zł"], ["wycieczka całodniowa z Ustki (powyżej 150 km)", "1 300,00 zł"]]),
                p("Odległość Ustka – Łeba ok. 65 km (w jedną stronę)."),
            ),
            material("Tourist attractions – Ustka and Łeba",
                h3("Słowiński National Park – the moving dunes (Łeba)"),
                p("The moving dunes near Łeba are the largest in Europe – up to 42 m high. The dunes move up to 10 metres a year. "
                  "The route to the Łącka Góra dune starts at the Rąbka entrance (5.5 km)."),
                p("Opening hours: 8:00–20:00. Tickets: regular 12,00 PLN, reduced 6,00 PLN (pupils and students). "
                  "Guided tour for groups (max. 30 persons, 4 hours): 350,00 PLN per group."),
                h3("Pirate Ship Cruise – Port of Ustka"),
                p("A 1-hour cruise along the coast on a replica of a 17th-century sailing ship. Departures: 11:00, 15:00 and 17:00."),
                p("Tickets: regular 45,00 PLN, reduced 35,00 PLN (children and youth up to 18). For groups: one free ticket "
                  "for a carer for every 10 reduced tickets."),
                jezyk="en"),
        ],
        "druki": [
            druk("R1", "Ramowy program obozu sportowego", ramowy(7, DATY, wiersze=7)),
            druk("R2", "Kalkulacja ceny imprezy turystycznej",
                tabela("noclegi", [kol("rodzaj", "Rodzaj pokoju"), kol("pokoje", "Liczba pokoi"), kol("cena", "Cena za pokój za noc brutto [zł]"),
                                   kol("noce", "Liczba noclegów"), kol("wartosc", "Wartość brutto [zł]")], wiersze=4,
                       razem=[("razem", "Razem wartość brutto noclegów [zł]")], tytul="Noclegi"),
                tabela("wyzywienie", [kol("rodzaj", "Rodzaj posiłku"), kol("liczba", "Liczba posiłków"), kol("cena", "Cena jednostkowa brutto [zł]"),
                                      kol("osoby", "Liczba osób"), kol("wartosc", "Wartość brutto [zł]")], wiersze=4,
                       razem=[("razem", "Razem wartość brutto wyżywienia [zł]")], tytul="Wyżywienie"),
                tabela("transport", [kol("usluga", "Usługa przewozowa"), kol("wartosc", "Wartość brutto [zł]")], wiersze=3,
                       razem=[("razem", "Razem wartość brutto transportu [zł]")], tytul="Transport"),
                tabela("kadra", [kol("funkcja", "Funkcja"), kol("osoby", "Liczba osób"), kol("stawka", "Stawka brutto za dzień [zł]"),
                                 kol("dni", "Liczba dni"), kol("wartosc", "Wartość brutto [zł]")], wiersze=3,
                       razem=[("razem", "Razem wartość brutto wynagrodzeń kadry [zł]")], tytul="Wynagrodzenie kadry"),
                tabela("uslugi", [kol("nazwa", "Usługa / bilet"), kol("liczba", "Liczba"), kol("cena", "Cena jednostkowa brutto [zł]"),
                                  kol("wartosc", "Wartość brutto [zł]")], wiersze=7,
                       razem=[("razem", "Razem wartość brutto pozostałych usług [zł]")], tytul="Bilety i pozostałe usługi"),
                tabela("ubezpieczenie", [kol("osoby", "Liczba osób"), kol("dni", "Liczba dni"), kol("cena", "Cena za osobę za dzień [zł]"),
                                         kol("wartosc", "Wartość brutto [zł]")], wiersze=1, tytul="Ubezpieczenie NNW"),
                podsumowanie_kalkulacji(12, 23, [("cena_os", "Cena obozu za jednego uczestnika po zaokrągleniu w górę do pełnych złotych [zł]")]),
            ),
            druk("R3", "Potwierdzenie przyjęcia zamówienia",
                luki("pismo",
                     ">>{{miejsce:14}}, {{data:12}}",
                     "Biuro Turystyczne Kujawiak, ul. Gdańska 40, 85-005 Bydgoszcz",
                     "Szanowni Państwo, {{klient:60:2}}",
                     "potwierdzamy przyjęcie zamówienia na organizację obozu sportowego w miejscowości {{miejsce_obozu:16}} "
                     "w terminie {{termin:18}} dla {{uczestnicy:4}} uczestników oraz {{kadra:3}} osób kadry.",
                     "Zakwaterowanie: {{obiekt:44}}; liczba noclegów: {{noclegi:4}}; pokoje: {{pokoje:50:2}}",
                     "Wyżywienie (rodzaj posiłków i daty): {{wyzywienie:60:3}}",
                     "Transport: {{transport:60:2}}",
                     "Cena obozu za jednego uczestnika: {{cena:10}} zł. Zaliczka (30% ceny całkowitej): {{zaliczka:12}} zł, "
                     "płatna do dnia {{termin_zaliczki:12}} na rachunek {{konto:36}}.",
                     ">>{{podpis:30}}",
                     tytul="POTWIERDZENIE PRZYJĘCIA ZAMÓWIENIA",
                     etykiety={"miejsce": "miejscowość", "data": "data", "klient": "nazwa i adres klienta",
                               "miejsce_obozu": "miejscowość obozu", "termin": "termin obozu", "uczestnicy": "liczba uczestników",
                               "kadra": "liczba osób kadry", "obiekt": "obiekt zakwaterowania", "noclegi": "liczba noclegów",
                               "pokoje": "rodzaj i liczba pokoi", "wyzywienie": "wyżywienie", "transport": "transport",
                               "cena": "cena za uczestnika", "zaliczka": "kwota zaliczki", "termin_zaliczki": "termin zaliczki",
                               "konto": "rachunek bankowy", "podpis": "imię i nazwisko osoby sporządzającej"}),
            ),
            druk("R4", "Zgłoszenie wypoczynku dzieci i młodzieży (fragment)",
                pola("dane",
                     ("kuratorium", "Kuratorium oświaty, do którego składane jest zgłoszenie", 2),
                     ("organizator", "Organizator wypoczynku (nazwa, adres, nr wpisu do rejestru)", 3),
                     ("forma", "Forma wypoczynku"),
                     ("termin", "Termin wypoczynku"),
                     ("miejsce", "Adres miejsca wypoczynku (nazwa obiektu, adres)", 2),
                     ("liczba", "Liczba uczestników"),
                     ("wiek", "Wiek uczestników"),
                     ("kierownik", "Kierownik wypoczynku (imię i nazwisko, telefon)"),
                     ("wychowawcy", "Liczba wychowawców"),
                     ("zajecia", "Program wypoczynku – główne rodzaje zajęć", 3),
                     ("transport", "Środek transportu"),
                     ("miejsce_data", "Miejscowość, data sporządzenia zgłoszenia")),
            ),
        ],
    }

    ko_txt = "Zasada konsekwencji: punkt przyznaje się także wtedy, gdy wartość jest poprawnie obliczona na podstawie błędnych danych wpisanych wcześniej."
    klucz = {
        "zadanie": ID,
        "prog_procent": 75,
        "rezultaty": [
            rezultat("R1", "Ramowy program obozu sportowego",
                kryt("R.1.1", "Dzień 1: przejazd Bydgoszcz – Ustka, zakwaterowanie w Ośrodku Wypoczynkowym Bałtycka Fala, obiad jako pierwszy posiłek"),
                kryt("R.1.2", "Dzień 1: spacer zapoznawczy po Ustce z kierownikiem obozu (po obiedzie), kolacja"),
                kryt("R.1.3", "Treningi na boisku przed obiadem wyłącznie w dniach 2, 3, 5 i 6"),
                kryt("R.1.4", "Plażowanie pod opieką ratownika po obiedzie wyłącznie w dniach 2, 3 i 6"),
                kryt("R.1.5", "Dzień 4: całodniowa wycieczka do Łeby – ruchome wydmy w Słowińskim Parku Narodowym z przewodnikiem"),
                kryt("R.1.6", "Dzień 4: suchy prowiant zamiast obiadu, kolacja w ośrodku"),
                kryt("R.1.7", "Dzień 5: rejs statkiem z portu w Ustce po obiedzie"),
                kryt("R.1.8", "Dzień 6: ognisko pożegnalne po kolacji"),
                kryt("R.1.9", "Dzień 7: śniadanie jako ostatni posiłek w ośrodku, wykwaterowanie, przejazd Ustka – Bydgoszcz (suchy prowiant na drogę)"),
                kryt("R.1.10", "Śniadania w dniach 2–7 i kolacje w dniach 1–6; program nie zawiera innych atrakcji",
                     "Program ramowy nie wymaga podawania godzin."),
            ),
            rezultat("R2", "Kalkulacja ceny imprezy turystycznej",
                kryt("R.2.1", f"Noclegi: pokoje 4-osobowe {p4} × 240,00 zł × {N} = {zl(n4)} zł; 2-osobowy 1 × 150,00 zł × {N} = {zl(n2)} zł; "
                              f"1-osobowy 1 × 100,00 zł × {N} = {zl(n1)} zł"),
                kryt("R.2.2", f"Razem wartość noclegów: {zl(nocl)} zł", ko_txt),
                kryt("R.2.3", f"Śniadania: 6 × 22,00 zł × {OS} os. = {zl(sn)} zł; kolacje: 6 × 24,00 zł × {OS} os. = {zl(ko)} zł"),
                kryt("R.2.4", f"Obiady: 5 × 30,00 zł × {OS} os. = {zl(ob)} zł; suchy prowiant: 2 × 18,00 zł × {OS} os. = {zl(sp)} zł"),
                kryt("R.2.5", f"Razem wartość wyżywienia: {zl(wyz)} zł", ko_txt),
                kryt("R.2.6", f"Transport: 1 500,00 zł + 1 500,00 zł + wycieczka do 150 km 900,00 zł = {zl(trans)} zł"),
                kryt("R.2.7", f"Kadra: kierownik 1 × 180,00 zł × 7 = {zl(kier)} zł; trenerzy 2 × 150,00 zł × 7 = {zl(tren)} zł"),
                kryt("R.2.8", f"Ratownik wodny: 3 dni × 200,00 zł = {zl(rat)} zł; razem kadra {zl(kadra)} zł"),
                kryt("R.2.9", f"Boisko: 8 h × 80,00 zł = {zl(boisko)} zł"),
                kryt("R.2.10", f"Słowiński Park Narodowy: 24 bilety ulgowe × 6,00 zł = {zl(spn_u)} zł, 3 normalne × 12,00 zł = {zl(spn_n)} zł, "
                               f"przewodnik 350,00 zł"),
                kryt("R.2.11", f"Rejs: 24 bilety ulgowe × 35,00 zł = {zl(rej_u)} zł oraz 1 normalny 45,00 zł (2 bilety bezpłatne); ognisko 300,00 zł"),
                kryt("R.2.12", f"Ubezpieczenie NNW: 27 osób × 7 dni × 3,50 zł = {zl(ub)} zł"),
                kryt("R.2.13", f"Suma kosztów: {zl(suma)} zł", ko_txt),
                kryt("R.2.14", f"Marża 12%: {zl(marza)} zł oraz VAT 23% od marży: {zl(vat)} zł", ko_txt),
                kryt("R.2.15", f"Cena całkowita: {zl(cena)} zł; cena za uczestnika po zaokrągleniu w górę: {zl(cena_os)} zł", ko_txt),
            ),
            rezultat("R3", "Potwierdzenie przyjęcia zamówienia",
                kryt("R.3.1", "Miejscowość: Bydgoszcz; data od 15.02.2027 do 22.02.2027 r. (7 dni od otrzymania zamówienia)"),
                kryt("R.3.2", "Klient: Uczniowski Klub Sportowy Orlik, ul. Toruńska 112, 85-844 Bydgoszcz"),
                kryt("R.3.3", "Miejscowość Ustka; termin 05–11.07.2027; 24 uczestników i 3 osoby kadry"),
                kryt("R.3.4", "Ośrodek Wypoczynkowy Bałtycka Fala, ul. Wczasowa 7, Ustka; 6 noclegów; 6 pokoi 4-os., 1 pokój 2-os., 1 pokój 1-os."),
                kryt("R.3.5", "Wyżywienie: śniadania 06–11.07, obiady 05, 06, 07, 09, 10.07, kolacje 05–10.07, suchy prowiant 08.07 i 11.07"),
                kryt("R.3.6", "Transport: autokar – przejazd Bydgoszcz – Ustka – Bydgoszcz oraz wycieczka do Łeby"),
                kryt("R.3.7", f"Cena za uczestnika: {zl(cena_os)} zł; zaliczka: {zl(zaliczka)} zł", ko_txt),
                kryt("R.3.8", "Termin zaliczki: 14 dni od daty potwierdzenia; rachunek 21 1020 1026 0000 1102 0333 4455; podpis: Anna Wierzbicka"),
            ),
            rezultat("R4", "Zgłoszenie wypoczynku dzieci i młodzieży",
                kryt("R.4.1", "Kuratorium Oświaty w Bydgoszczy (właściwe dla siedziby organizatora)"),
                kryt("R.4.2", "Organizator: Biuro Turystyczne Kujawiak, ul. Gdańska 40, 85-005 Bydgoszcz, wpis nr 112/2019"),
                kryt("R.4.3", "Forma: obóz (sportowy / piłkarski); termin 05–11.07.2027"),
                kryt("R.4.4", "Miejsce: Ośrodek Wypoczynkowy Bałtycka Fala, ul. Wczasowa 7, 76-270 Ustka"),
                kryt("R.4.5", "Liczba uczestników: 24; wiek: 11–14 lat"),
                kryt("R.4.6", "Kierownik: Paweł Grabowski, tel. +48 601 220 330; liczba wychowawców: 2"),
                kryt("R.4.7", "Zajęcia: treningi piłkarskie, plażowanie pod opieką ratownika, wycieczka do Słowińskiego PN, rejs statkiem, ognisko"),
                kryt("R.4.8", "Transport: autokar; miejscowość i data: Bydgoszcz, data sporządzenia"),
            ),
        ],
    }
    return zad, klucz


POLA = {
    "R.1.3": ["R1.ramowy.d2", "R1.ramowy.d3", "R1.ramowy.d5", "R1.ramowy.d6"],
    "R.1.4": ["R1.ramowy.d2", "R1.ramowy.d3", "R1.ramowy.d6"],
    "R.1.10": ["R1.ramowy"],
    "R.2.1": ["R2.noclegi.#"], "R.2.2": ["R2.noclegi.razem"], "R.2.3": ["R2.wyzywienie.#"], "R.2.4": ["R2.wyzywienie.#"],
    "R.2.5": ["R2.wyzywienie.razem"], "R.2.6": ["R2.transport"], "R.2.7": ["R2.kadra.#"], "R.2.8": ["R2.kadra"],
    "R.2.9": ["R2.uslugi.#"], "R.2.10": ["R2.uslugi.#"], "R.2.11": ["R2.uslugi"], "R.2.12": ["R2.ubezpieczenie"],
    "R.2.13": ["R2.podsumowanie.suma"], "R.2.14": ["R2.podsumowanie.marza", "R2.podsumowanie.vat"],
    "R.2.15": ["R2.podsumowanie.cena", "R2.podsumowanie.cena_os"],
    "R.3.1": ["R3.pismo.miejsce", "R3.pismo.data"], "R.3.2": ["R3.pismo.klient"],
    "R.3.3": ["R3.pismo.miejsce_obozu", "R3.pismo.termin", "R3.pismo.uczestnicy", "R3.pismo.kadra"],
    "R.3.4": ["R3.pismo.obiekt", "R3.pismo.noclegi", "R3.pismo.pokoje"], "R.3.5": ["R3.pismo.wyzywienie"],
    "R.3.6": ["R3.pismo.transport"], "R.3.7": ["R3.pismo.cena", "R3.pismo.zaliczka"],
    "R.3.8": ["R3.pismo.termin_zaliczki", "R3.pismo.konto", "R3.pismo.podpis"],
    "R.4.1": ["R4.dane.kuratorium"], "R.4.2": ["R4.dane.organizator"], "R.4.3": ["R4.dane.forma", "R4.dane.termin"],
    "R.4.4": ["R4.dane.miejsce"], "R.4.5": ["R4.dane.liczba", "R4.dane.wiek"], "R.4.6": ["R4.dane.kierownik", "R4.dane.wychowawcy"],
    "R.4.7": ["R4.dane.zajecia"], "R.4.8": ["R4.dane.transport", "R4.dane.miejsce_data"],
}
