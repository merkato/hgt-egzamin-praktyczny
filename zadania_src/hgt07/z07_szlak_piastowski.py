from common import *

ID = "hgt07-p07-szlak-piastowski"

DATY = ["18.05.2027", "19.05.2027", "20.05.2027", "21.05.2027"]


def build():
    # ---------------- obliczenia klucza ----------------
    U, P = 30, 1                          # seniorzy, pilot
    OS = U + P
    dbl, sgl, N = 15, 1, 3
    n_dbl, n_sgl = r2(dbl * D("260") * N), r2(sgl * D("180") * N)
    nocl = n_dbl + n_sgl
    sn = r2(3 * D("35") * OS)
    obk = r2(3 * D("55") * OS)
    ob_poz = r2(1 * D("45") * OS)
    ob_tor = r2(1 * D("50") * OS)
    wyz = sn + obk + ob_poz + ob_tor
    km = 215 + 50 + 80 + 90 + 85 + 175
    trans = r2(km * D("3.50"))
    b_ichot = r2(U * D("20"))
    b_kat = r2(U * D("15"))
    b_muz = r2(U * D("18"))
    b_bisk = r2(U * D("20"))
    przew = D("250")
    b_strz = r2(U * D("10"))
    b_mysia = r2(U * D("8"))
    b_kop = r2(U * D("25"))
    bil = b_ichot + b_kat + b_muz + b_bisk + przew + b_strz + b_mysia + b_kop
    ub_s, ub_p = r2(U * 4 * D("9")), r2(P * 4 * D("5"))
    ub = ub_s + ub_p
    pil = r2(4 * D("400"))
    suma, marza, vat, cena = licz_podsumowanie(nocl + wyz + trans + bil + ub + pil, 15)
    cena_os = ceil_to(cena / U, 10)

    zad = {
        "id": ID,
        "numer": "P07",
        "tytul": "Szlakiem Piastowskim – wycieczka objazdowa dla seniorów (program ramowy)",
        "kwalifikacja": "HGT.07",
        "nazwa_kwalifikacji": "Przygotowanie imprez i usług turystycznych",
        "czas_min": 180,
        "instrukcja": INSTRUKCJA,
        "polecenie": ("Korzystając z zamówienia wycieczki objazdowej, informacji o biurze podróży, cennika usług przewozowych z tabelą "
                      "odległości, oferty hotelu, informacji o atrakcjach turystycznych Szlaku Piastowskiego (w tym w języku obcym) "
                      "oraz oferty ubezpieczenia, sporządź:"),
        "rezultaty": [
            {"id": "R1", "nazwa": "ramowy program wycieczki objazdowej"},
            {"id": "R2", "nazwa": "kalkulację ceny wycieczki"},
            {"id": "R3", "nazwa": "formularz rezerwacji usług hotelowych"},
            {"id": "R4", "nazwa": "informację dla uczestników wycieczki"},
        ],
        "uwagi_polecenia": ["Druki niezbędne do sporządzenia dokumentów znajdują się w arkuszu egzaminacyjnym.",
                            "Wszystkie dokumenty należy sporządzić w języku polskim.",
                            "Program ramowy zawiera główne punkty programu w kolejnych dniach – bez godzin."],
        "materialy": [
            material("Zamówienie wycieczki objazdowej",
                dwukol(["Klub Seniora Złota Jesień", "ul. Piotrkowska 200", "90-369 Łódź", "tel. +48 42 630 11 22"],
                       ["Łódź, 10.01.2027 r.", "", "Biuro Podróży Łódzkie Szlaki", "al. Kościuszki 15", "90-418 Łódź"]),
                p("Prosimy o przygotowanie **4-dniowej wycieczki objazdowej Szlakiem Piastowskim** w terminie **18–21.05.2027 r.** "
                  "dla **30 seniorów** (wiek 60–75 lat) – członków naszego klubu, pod opieką pilota wycieczek."),
                ul("wyjazd 18.05.2027 r. o godz. 7:00 sprzed siedziby klubu, powrót w to samo miejsce ostatniego dnia,",
                   "3 noclegi w Hotelu Pod Koroną w Gnieźnie w pokojach dwuosobowych (DBL), pilot w pokoju jednoosobowym,",
                   "wyżywienie w hotelu: śniadania i obiadokolacje; pierwszego dnia obiad w Poznaniu, ostatniego dnia obiad w Toruniu,",
                   "dzień 1: Poznań – zwiedzanie Bramy Poznania (ICHOT), obiad, przejazd do Gniezna, zakwaterowanie,",
                   "dzień 2: Gniezno – Katedra z Drzwiami Gnieźnieńskimi i Muzeum Początków Państwa Polskiego; po południu "
                   "Rezerwat Archeologiczny w Biskupinie z przewodnikiem,",
                   "dzień 3: Strzelno – rotunda św. Prokopa i Kruszwica – Mysia Wieża,",
                   "dzień 4: po wykwaterowaniu przejazd do Torunia – Dom Mikołaja Kopernika, obiad, powrót do Łodzi,",
                   "ubezpieczenie NNW wszystkich uczestników, nieuwzględnianie innych atrakcji."),
                p("Z poważaniem<br>Halina Kowalczyk – Przewodnicząca Klubu", "podpis"),
            ),
            material("Informacje o biurze podróży i zasady kalkulacji",
                tab(["Dane", "Biuro Podróży Łódzkie Szlaki"],
                    [["Adres", "al. Kościuszki 15, 90-418 Łódź, tel. +48 42 636 50 50"],
                     ["Osoba rezerwująca usługi", "Tomasz Brzozowski"], ["Pilot wycieczki", "Ewa Malinowska, tel. +48 605 300 700 (pilot-przewodnik)"]]),
                ul("marża biura: **15%** sumy kosztów, VAT 23% od marży,",
                   "cenę za jednego uczestnika zaokrągla się **w górę do pełnych dziesiątek złotych**,",
                   "koszty pilota (nocleg, wyżywienie, ubezpieczenie, wynagrodzenie) wlicza się w cenę dla uczestników,",
                   "wynagrodzenie pilota-przewodnika: 400,00 zł brutto za dzień; pilot-przewodnik wchodzi do zwiedzanych obiektów bezpłatnie."),
            ),
            material("Cennik przewoźnika i tabela odległości",
                p("Autokar 35-miejscowy: **3,50 zł brutto za 1 km** (opłaty parkingowe i drogowe w cenie)."),
                tab(["Odcinek", "Odległość"],
                    [["Łódź – Poznań", "215 km"], ["Poznań – Gniezno", "50 km"], ["Gniezno – Biskupin", "40 km"],
                     ["Gniezno – Strzelno – Kruszwica – Gniezno (pętla)", "90 km"], ["Gniezno – Toruń", "85 km"], ["Toruń – Łódź", "175 km"]]),
            ),
            material("Oferta Hotelu Pod Koroną w Gnieźnie (fragment)",
                p("Hotel Pod Koroną***, ul. Chrobrego 20, 62-200 Gniezno, tel. +48 61 426 10 10 – 300 m od Katedry. Parking dla autokaru."),
                tab(["Usługa", "Cena brutto"],
                    [["pokój jednoosobowy (SGL)", "180,00 zł za noc"], ["pokój dwuosobowy (DBL – łóżko małżeńskie)", "240,00 zł za noc"],
                     ["pokój dwuosobowy (TWIN – dwa łóżka)", "260,00 zł za noc"], ["śniadanie (7:00–10:00)", "35,00 zł / os."],
                     ["obiadokolacja (18:00–20:00)", "55,00 zł / os."], ["parking dla autokaru", "bezpłatnie"]]),
                uwaga("Grupa seniorów prosi o pokoje dwuosobowe z dwoma oddzielnymi łóżkami."),
            ),
            material("Atrakcje turystyczne Szlaku Piastowskiego (fragment)",
                tab(["Obiekt", "Bilet normalny", "Bilet ulgowy (seniorzy 60+)", "Uwagi"],
                    [["Brama Poznania ICHOT, Poznań", "30,00 zł", "20,00 zł", "zwiedzanie ok. 1,5 h"],
                     ["Katedra Gnieźnieńska z Drzwiami Gnieźnieńskimi", "20,00 zł", "15,00 zł", "zwiedzanie ok. 1 h"],
                     ["Muzeum Początków Państwa Polskiego, Gniezno", "25,00 zł", "18,00 zł", "zwiedzanie ok. 1,5 h"],
                     ["Rotunda św. Prokopa, Strzelno", "15,00 zł", "10,00 zł", "zwiedzanie ok. 45 min"],
                     ["Mysia Wieża, Kruszwica", "12,00 zł", "8,00 zł", "wejście na wieżę"],
                     ["Dom Mikołaja Kopernika, Toruń", "35,00 zł", "25,00 zł", "zwiedzanie ok. 1 h"]]),
                p("Restauracja Stary Rynek, Poznań – obiad dla grup: 45,00 zł / os. Restauracja Pierniczek, Toruń – obiad dla grup: 50,00 zł / os."),
            ),
            material("Archaeological Reserve in Biskupin",
                p("The reconstructed fortified settlement from the early Iron Age (about 2,700 years old) is one of the most famous "
                  "archaeological sites in Europe. Visitors can see houses, the gate and the rampart, and take part in demonstrations "
                  "of ancient crafts."),
                p("Opening hours: 9:00–18:00. Tickets: regular 28,00 PLN, reduced 20,00 PLN (seniors over 60, students). "
                  "Licensed tour guides enter free of charge. Guided tour in Polish for groups up to 35 persons (2 hours): 250,00 PLN."),
                jezyk="en"),
            material("Oferta ubezpieczenia NNW (fragment)",
                tab(["Pakiet", "Dla kogo", "Cena za osobę za dzień"],
                    [["„Standard”", "osoby w wieku do 59 lat", "5,00 zł"], ["„Senior”", "osoby w wieku 60–80 lat", "9,00 zł"]]),
                p("Pilot Ewa Malinowska ma 42 lata."),
            ),
        ],
        "druki": [
            druk("R1", "Ramowy program wycieczki objazdowej", ramowy(4, DATY, wiersze=8)),
            druk("R2", "Kalkulacja ceny wycieczki",
                tabela("noclegi", [kol("rodzaj", "Rodzaj pokoju"), kol("pokoje", "Liczba pokoi"), kol("cena", "Cena za pokój za noc brutto [zł]"),
                                   kol("noce", "Liczba noclegów"), kol("wartosc", "Wartość brutto [zł]")], wiersze=3,
                       razem=[("razem", "Razem wartość brutto noclegów [zł]")], tytul="Noclegi"),
                tabela("wyzywienie", [kol("rodzaj", "Rodzaj posiłku / miejsce"), kol("liczba", "Liczba posiłków"), kol("cena", "Cena jednostkowa brutto [zł]"),
                                      kol("osoby", "Liczba osób"), kol("wartosc", "Wartość brutto [zł]")], wiersze=4,
                       razem=[("razem", "Razem wartość brutto wyżywienia [zł]")], tytul="Wyżywienie"),
                tabela("transport", [kol("km", "Łączna liczba km"), kol("cena", "Cena za 1 km brutto [zł]"), kol("wartosc", "Wartość brutto [zł]")],
                       wiersze=1, tytul="Transport"),
                tabela("bilety", [kol("obiekt", "Obiekt / usługa"), kol("liczba", "Liczba biletów / usług"), kol("cena", "Cena jednostkowa brutto [zł]"),
                                  kol("wartosc", "Wartość brutto [zł]")], wiersze=8,
                       razem=[("razem", "Razem wartość brutto biletów i usług przewodnickich [zł]")], tytul="Bilety wstępu i usługi przewodnickie"),
                tabela("ubezpieczenie", [kol("pakiet", "Pakiet"), kol("osoby", "Liczba osób"), kol("dni", "Liczba dni"), kol("cena", "Cena za osobę za dzień [zł]"),
                                         kol("wartosc", "Wartość brutto [zł]")], wiersze=2,
                       razem=[("razem", "Razem wartość brutto ubezpieczenia [zł]")], tytul="Ubezpieczenie NNW"),
                tabela("pilot", [kol("cena", "Wynagrodzenie brutto za dzień [zł]"), kol("dni", "Liczba dni"), kol("wartosc", "Wartość brutto [zł]")],
                       wiersze=1, tytul="Usługa pilota-przewodnika"),
                podsumowanie_kalkulacji(15, 23, [("cena_os", "Cena za jednego uczestnika po zaokrągleniu w górę do pełnych dziesiątek złotych [zł]")]),
            ),
            druk("R3", "Formularz rezerwacji usług hotelowych – Hotel Pod Koroną",
                pola("dane", ("zamawiajacy", "Zamawiający (nazwa, adres, telefon)", 2), ("termin", "Termin pobytu (data przyjazdu – data wyjazdu)"),
                     ("noce", "Liczba noclegów"), ("goscie", "Liczba gości")),
                tabela("pokoje", [kol("rodzaj", "Rodzaj pokoju"), kol("x", "Właściwe zaznaczyć X", "x"), kol("liczba", "Liczba pokoi")],
                       stale=["SGL – jednoosobowy", "DBL – dwuosobowy, łóżko małżeńskie", "TWIN – dwuosobowy, dwa łóżka"], tytul="Pokoje"),
                tabela("posilki", [kol("rodzaj", "Posiłek"), kol("x", "Właściwe zaznaczyć X", "x"), kol("osoby", "Liczba osób"), kol("daty", "Daty")],
                       stale=["śniadanie", "obiad", "obiadokolacja"], tytul="Wyżywienie"),
                tabela("parking", [kol("usluga", "Usługa dodatkowa"), kol("x", "Właściwe zaznaczyć X", "x")], stale=["parking dla autokaru"]),
                pola("podpis", ("osoba", "Imię i nazwisko osoby rezerwującej"), ("miejsce_data", "Miejscowość, data")),
            ),
            druk("R4", "Informacja dla uczestników wycieczki",
                pola("info", ("termin", "Termin wycieczki"), ("zbiorka", "Miejsce, data i godzina zbiórki", 2),
                     ("trasa", "Zwiedzane miejscowości i obiekty", 4), ("zakwaterowanie", "Zakwaterowanie (nazwa i adres hotelu, rodzaj pokoi)", 2),
                     ("swiadczenia", "Świadczenia zawarte w cenie", 4), ("cena", "Cena wycieczki za osobę [zł]"),
                     ("zabrac", "Co należy zabrać", 2), ("pilot", "Pilot wycieczki – imię, nazwisko, telefon"),
                     ("organizator", "Organizator (nazwa, adres, telefon)", 2)),
            ),
        ],
    }

    ko_txt = "Zasada konsekwencji: punkt przyznaje się także wtedy, gdy wartość jest poprawnie obliczona na podstawie błędnych danych wpisanych wcześniej."
    klucz = {
        "zadanie": ID,
        "prog_procent": 75,
        "rezultaty": [
            rezultat("R1", "Ramowy program wycieczki objazdowej",
                kryt("R.1.1", "Dzień 1: wyjazd z Łodzi sprzed Klubu Seniora (ul. Piotrkowska 200), przejazd do Poznania"),
                kryt("R.1.2", "Dzień 1: zwiedzanie Bramy Poznania (ICHOT) i obiad w Poznaniu"),
                kryt("R.1.3", "Dzień 1: przejazd do Gniezna, zakwaterowanie w Hotelu Pod Koroną, obiadokolacja"),
                kryt("R.1.4", "Dzień 2: śniadanie, Katedra Gnieźnieńska z Drzwiami Gnieźnieńskimi, Muzeum Początków Państwa Polskiego"),
                kryt("R.1.5", "Dzień 2: po południu Rezerwat Archeologiczny w Biskupinie z przewodnikiem, obiadokolacja w hotelu"),
                kryt("R.1.6", "Dzień 3: śniadanie, Strzelno – rotunda św. Prokopa, Kruszwica – Mysia Wieża, obiadokolacja w hotelu"),
                kryt("R.1.7", "Dzień 4: śniadanie, wykwaterowanie, przejazd do Torunia, Dom Mikołaja Kopernika"),
                kryt("R.1.8", "Dzień 4: obiad w Toruniu i powrót do Łodzi pod siedzibę klubu"),
                kryt("R.1.9", "Program bez dodatkowych atrakcji; kolejność punktów logiczna (posiłki i przejazdy na właściwych miejscach)"),
            ),
            rezultat("R2", "Kalkulacja ceny wycieczki",
                kryt("R.2.1", f"Noclegi: TWIN 15 pokoi × 260,00 zł × 3 = {zl(n_dbl)} zł; SGL 1 × 180,00 zł × 3 = {zl(n_sgl)} zł; razem {zl(nocl)} zł",
                     "Pokoje TWIN – grupa prosi o dwa oddzielne łóżka."),
                kryt("R.2.2", f"Śniadania: 3 × 35,00 zł × 31 os. = {zl(sn)} zł; obiadokolacje: 3 × 55,00 zł × 31 os. = {zl(obk)} zł"),
                kryt("R.2.3", f"Obiady: Poznań 45,00 zł × 31 = {zl(ob_poz)} zł, Toruń 50,00 zł × 31 = {zl(ob_tor)} zł; razem wyżywienie {zl(wyz)} zł"),
                kryt("R.2.4", f"Transport: {km} km × 3,50 zł = {zl(trans)} zł"),
                kryt("R.2.5", f"Bilety ulgowe dla 30 seniorów: ICHOT {zl(b_ichot)} zł, Katedra {zl(b_kat)} zł, Muzeum {zl(b_muz)} zł"),
                kryt("R.2.6", f"Biskupin: 30 × 20,00 zł = {zl(b_bisk)} zł oraz przewodnik 250,00 zł"),
                kryt("R.2.7", f"Strzelno {zl(b_strz)} zł, Mysia Wieża {zl(b_mysia)} zł, Dom Kopernika {zl(b_kop)} zł; razem bilety i usługi {zl(bil)} zł",
                     "Pilot-przewodnik wchodzi bezpłatnie."),
                kryt("R.2.8", f"Ubezpieczenie: Senior 30 × 4 × 9,00 zł = {zl(ub_s)} zł, Standard 1 × 4 × 5,00 zł = {zl(ub_p)} zł; razem {zl(ub)} zł"),
                kryt("R.2.9", f"Pilot: 4 dni × 400,00 zł = {zl(pil)} zł"),
                kryt("R.2.10", f"Suma kosztów: {zl(suma)} zł", ko_txt),
                kryt("R.2.11", f"Marża 15%: {zl(marza)} zł oraz VAT: {zl(vat)} zł", ko_txt),
                kryt("R.2.12", f"Cena całkowita: {zl(cena)} zł; cena za uczestnika po zaokrągleniu w górę do dziesiątek: {zl(cena_os)} zł", ko_txt),
            ),
            rezultat("R3", "Formularz rezerwacji usług hotelowych",
                kryt("R.3.1", "Zamawiający: Biuro Podróży Łódzkie Szlaki, al. Kościuszki 15, 90-418 Łódź, tel. +48 42 636 50 50"),
                kryt("R.3.2", "Termin: 18–21.05.2027; 3 noclegi; 31 gości"),
                kryt("R.3.3", "Zaznaczono TWIN – 15 pokoi oraz SGL – 1 pokój (DBL bez zaznaczenia)"),
                kryt("R.3.4", "Zaznaczono śniadanie: 31 osób, 19, 20 i 21.05.2027"),
                kryt("R.3.5", "Zaznaczono obiadokolację: 31 osób, 18, 19 i 20.05.2027 (obiad bez zaznaczenia)"),
                kryt("R.3.6", "Zaznaczono parking dla autokaru"),
                kryt("R.3.7", "Osoba rezerwująca: Tomasz Brzozowski; Łódź, data"),
            ),
            rezultat("R4", "Informacja dla uczestników wycieczki",
                kryt("R.4.1", "Termin 18–21.05.2027; zbiórka 18.05.2027 przed godz. 7:00, ul. Piotrkowska 200 w Łodzi"),
                kryt("R.4.2", "Trasa: Poznań (Brama Poznania), Gniezno (Katedra, Muzeum), Biskupin, Strzelno, Kruszwica, Toruń (Dom Kopernika)"),
                kryt("R.4.3", "Hotel Pod Koroną***, ul. Chrobrego 20, 62-200 Gniezno; pokoje dwuosobowe z dwoma łóżkami"),
                kryt("R.4.4", "Świadczenia: transport autokarem, 3 noclegi, 3 śniadania, 3 obiadokolacje, 2 obiady, bilety wstępu, przewodnik w Biskupinie, pilot, ubezpieczenie NNW"),
                kryt("R.4.5", f"Cena za osobę: {zl(cena_os)} zł", ko_txt),
                kryt("R.4.6", "Co zabrać: dokument uprawniający do biletów ulgowych dla seniorów (np. dowód osobisty / legitymacja emeryta)"),
                kryt("R.4.7", "Pilot: Ewa Malinowska, tel. +48 605 300 700; organizator: Biuro Podróży Łódzkie Szlaki, adres, telefon"),
            ),
        ],
    }
    return zad, klucz


POLA = {
    "R.1.9": ["R1.ramowy"],
    "R.2.1": ["R2.noclegi"], "R.2.2": ["R2.wyzywienie.#"], "R.2.3": ["R2.wyzywienie"], "R.2.4": ["R2.transport"],
    "R.2.5": ["R2.bilety.#"], "R.2.6": ["R2.bilety.#"], "R.2.7": ["R2.bilety"], "R.2.8": ["R2.ubezpieczenie"], "R.2.9": ["R2.pilot"],
    "R.2.10": ["R2.podsumowanie.suma"], "R.2.11": ["R2.podsumowanie.marza", "R2.podsumowanie.vat"],
    "R.2.12": ["R2.podsumowanie.cena", "R2.podsumowanie.cena_os"],
    "R.3.1": ["R3.dane.zamawiajacy"], "R.3.2": ["R3.dane.termin", "R3.dane.noce", "R3.dane.goscie"], "R.3.3": ["R3.pokoje"],
    "R.3.4": ["R3.posilki.0"], "R.3.5": ["R3.posilki.1", "R3.posilki.2"], "R.3.6": ["R3.parking"], "R.3.7": ["R3.podpis"],
    "R.4.1": ["R4.info.termin", "R4.info.zbiorka"], "R.4.2": ["R4.info.trasa"], "R.4.3": ["R4.info.zakwaterowanie"],
    "R.4.4": ["R4.info.swiadczenia"], "R.4.5": ["R4.info.cena"], "R.4.6": ["R4.info.zabrac"], "R.4.7": ["R4.info.pilot", "R4.info.organizator"],
}
