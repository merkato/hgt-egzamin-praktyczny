from common import *

ID = "hgt07-p04-karpacz"


def build():
    DOR, DZ6, DZ8 = 16, 2, 6     # dorośli, dzieci 6 lat, dzieci 8–12 lat
    DZ = DZ6 + DZ8
    UCZ = DOR + DZ               # 24 uczestników
    AD = DOR + 1                 # dorośli + pilot
    OS = UCZ + 1                 # 25 osób
    n_rodz, n_1 = r2(8 * 390 * 2), r2(1 * 210 * 2)
    nocl = n_rodz + n_1
    sn_d, sn_k = r2(2 * 40 * AD), r2(2 * 20 * DZ)
    ok_d, ok_k = r2(2 * 65 * AD), r2(2 * 35 * DZ)
    wyz = sn_d + sn_k + ok_d + ok_k
    park = r2(8 * 25 * 2)
    kopa_r, kopa_n = r2(8 * 160), D("60.00")
    kpn_n, kpn_u = r2(AD * 10), r2(DZ8 * 5)
    przew = D("350.00")
    wang_n, wang_u = r2(AD * 15), r2(DZ8 * 10)
    bil = kopa_r + kopa_n + kpn_n + kpn_u + przew + wang_n + wang_u
    sanie = 3
    kul_s, kul_k = r2(sanie * 450), r2(OS * 20)
    kul = kul_s + kul_k
    ub_s, ub_j, ub_m = r2(AD * 3 * 6), r2(DZ8 * 3 * 4), r2(DZ6 * 3 * 3)
    ub = ub_s + ub_j + ub_m
    pil = r2(3 * 360)
    suma, marza, vat, cena = licz_podsumowanie(nocl + wyz + park + bil + kul + ub + pil, 20)
    cena_os = ceil_to(cena / UCZ, 1)
    gotowka = kpn_n + kpn_u + wang_n + wang_u

    zad = {
        "id": ID, "numer": "P04", "tytul": "Zimowy weekend rodzinny w Karpaczu",
        "kwalifikacja": "HGT.07", "nazwa_kwalifikacji": "Przygotowanie imprez i usług turystycznych",
        "czas_min": 180, "instrukcja": INSTRUKCJA,
        "polecenie": ("Korzystając z zamówienia imprezy turystycznej, informacji niezbędnych do jej realizacji, oferty hotelu, "
                      "oferty usług dodatkowych, opisu wybranych atrakcji turystycznych Karpacza w języku obcym oraz oferty "
                      "ubezpieczenia NNW, sporządź:"),
        "rezultaty": [
            {"id": "R1", "nazwa": "szczegółowy program imprezy turystycznej"},
            {"id": "R2", "nazwa": "kalkulację ceny imprezy turystycznej"},
            {"id": "R3", "nazwa": "formularz zamówienia usług w Hotelu Śnieżne Kotły***"},
            {"id": "R4", "nazwa": "rezerwację biletów na kolej linową na Kopę"},
            {"id": "R5", "nazwa": "zlecenie dla pilota wycieczek"},
        ],
        "uwagi_polecenia": ["Druki niezbędne do sporządzenia dokumentów znajdują się w arkuszu egzaminacyjnym.",
                            "Wszystkie dokumenty należy sporządzić w języku polskim."],
        "materialy": [
            material("Zamówienie imprezy turystycznej",
                dwukol(["Sudety-Tech sp. z o.o.", "ul. Fabryczna 2", "58-500 Jelenia Góra", "tel. +48 75 640 10 00",
                        "e-mail: kadry@sudetytech.pl"],
                       ["Jelenia Góra, 4.01.2027 r.", "", "Biuro Podróży Karkonoski Szlak", "ul. Bankowa 5", "58-500 Jelenia Góra"]),
                p("Proszę o zorganizowanie zimowego weekendu w **Karpaczu** dla **8 rodzin naszych pracowników** – 16 osób dorosłych "
                  "(w wieku 30–45 lat) oraz 8 dzieci (2 dzieci w wieku 6 lat i 6 dzieci w wieku 8–12 lat) – w terminie "
                  "**12–14.02.2027 r.** (piątek–niedziela). Każda rodzina to 2 osoby dorosłe i 1 dziecko."),
                p("Uczestnicy przyjadą do hotelu własnymi samochodami (8 samochodów) 12.02.2027 r. około godziny 14:00 – w hotelu "
                  "rozpoczyna się impreza. Podczas organizacji proszę uwzględnić:"),
                ul("2 noclegi w Hotelu Śnieżne Kotły*** – każda rodzina w osobnym pokoju rodzinnym,",
                   "miejsca parkingowe dla wszystkich samochodów na czas pobytu,",
                   "wyżywienie w hotelu: śniadania i obiadokolacje, od obiadokolacji w dniu przyjazdu do śniadania w dniu wyjazdu,",
                   "ubezpieczenie NNW wszystkich uczestników,",
                   "pierwszego dnia: po zakwaterowaniu 2-godzinny pobyt na basenie hotelowym,",
                   "drugiego dnia: po śniadaniu wjazd koleją linową na Kopę, 3-godzinny zimowy spacer z przewodnikiem sudeckim po "
                   "Karkonoskim Parku Narodowym i zjazd koleją, wieczorem po obiadokolacji 2-godzinny kulig konny z ogniskiem "
                   "i pieczeniem kiełbasek,",
                   "trzeciego dnia: po śniadaniu i wykwaterowaniu zwiedzanie Świątyni Wang z pilotem (1 godzina) i zakończenie imprezy przy świątyni,",
                   "wybór najkorzystniejszych cenowo biletów,",
                   "opiekę pilota wycieczek podczas całej imprezy; bez dodatkowych atrakcji."),
                p("Proszę o szczegółowy program i cenę imprezy za jednego uczestnika."),
                p("Z poważaniem<br>Marta Cis<br>kierownik działu kadr", klasa="podpis"),
            ),
            material("Informacje niezbędne do organizacji imprezy turystycznej (fragment)",
                h3("Dane biura podróży"),
                p("Biuro Podróży Karkonoski Szlak, ul. Bankowa 5, 58-500 Jelenia Góra<br>tel. +48 75 752 30 30, "
                  "e-mail: biuro@karkonoskiszlak.pl<br>NIP: 611-400-66-77"),
                h3("Informacje, które należy uwzględnić podczas organizacji imprezy"),
                ul("pilot wycieczek: Ewa Sarna, tel. +48 602 515 818; wynagrodzenie pilota: 360,00 zł/dzień,",
                   "pilot dojeżdża do hotelu komunikacją publiczną (nie potrzebuje miejsca parkingowego), jest zakwaterowany w pokoju "
                   "jednoosobowym, korzysta ze wszystkich świadczeń razem z grupą, kupuje bilety normalne i jest objęty ubezpieczeniem "
                   "„Standard”,",
                   "przewodnik sudecki: Piotr Głaz, tel. +48 603 900 100 – spotkanie z grupą przy górnej stacji kolei na Kopę,",
                   "bilety wstępu do Karkonoskiego Parku Narodowego i do Świątyni Wang kupuje pilot na miejscu, gotówką – kwotę na te "
                   "opłaty należy przekazać pilotowi,",
                   "czasy dojścia i dojazdu: hotel – dolna stacja kolei na Kopę 10 minut pieszo; hotel – Świątynia Wang 10 minut samochodem; "
                   "wjazd i zjazd koleją trwa po 15 minut,",
                   "zakładana marża biura podróży: 20% sumy kosztów świadczeń, podatek VAT: 23% liczony od marży,",
                   "wszystkie podane ceny są cenami brutto,",
                   "cenę za jednego uczestnika oblicza się, dzieląc cenę całkowitą przez liczbę uczestników (dorosłych i dzieci, bez pilota); "
                   "wynik należy zaokrąglić w górę do pełnych złotych,",
                   "referent odpowiedzialny za organizację imprezy: Robert Jeleń; data sporządzenia dokumentów: 11.01.2027 r."),
            ),
            material("Oferta Hotelu Śnieżne Kotły*** (fragment)",
                p("**Hotel Śnieżne Kotły*****, ul. Konstytucji 3 Maja 50, 58-540 Karpacz, tel. +48 75 761 20 20, e-mail: recepcja@sniezne-kotly.pl"),
                tab(["Rodzaj pokoju", "Sezon zimowy 20.12–31.03 [zł/pokój/doba]", "Pozostały okres [zł/pokój/doba]"],
                    [["pokój jednoosobowy", "210,00", "170,00"], ["pokój dwuosobowy", "300,00", "250,00"],
                     ["pokój rodzinny (2 osoby dorosłe + 1–2 dzieci)", "390,00", "320,00"],
                     ["apartament 4-osobowy", "520,00", "430,00"]], tytul="Cennik noclegów (ceny nie obejmują wyżywienia)"),
                uwaga("Doba hotelowa trwa od godziny 15:00 do godziny 11:00. Parking hotelowy: 25,00 zł za dobę hotelową za samochód."),
                tab(["Posiłek", "Osoba dorosła [zł]", "Dziecko 4–12 lat [zł]", "Godziny wydawania"],
                    [["śniadanie (bufet)", "40,00", "20,00", "7:30–10:00"],
                     ["obiadokolacja", "65,00", "35,00", "18:00–20:00"]], tytul="Cennik wyżywienia"),
                p("Dzieci do lat 4 – posiłki bezpłatne. Basen hotelowy czynny w godzinach 7:00–21:00 – bezpłatny dla gości hotelu."),
            ),
            material("Oferta usług dodatkowych (fragment)",
                p("**Stajnia Pod Śnieżką**, Karpacz, tel. +48 604 300 200"),
                ul("kulig konny z ogniskiem – czas trwania 2 godziny, w godzinach 16:00–22:00, odbiór grupy sprzed hotelu,",
                   "cena: 450,00 zł za jedne sanie; jedne sanie mieszczą maksymalnie 10 osób (dorosłych lub dzieci),",
                   "kiełbaski, pieczywo i gorąca herbata przy ognisku: 20,00 zł/osoba (dorośli i dzieci)."),
                p("**Koło Przewodników Sudeckich** – usługa przewodnicka w Karkonoskim Parku Narodowym: 350,00 zł za 3 godziny, "
                  "grupa do 25 osób. Przewodnik wchodzi do parku bezpłatnie."),
            ),
            material("Opis wybranych atrakcji turystycznych Karpacza w języku angielskim",
                h3("Kopa Chairlift"),
                p("The chairlift takes visitors from Karpacz to Kopa (1,377 m) in 15 minutes. Winter opening hours: daily 8:30 AM – 4:00 PM."),
                p("Return tickets: regular 60.00 PLN, reduced 45.00 PLN (children aged 4–15), children under 4 free of charge. "
                  "Family return ticket (2 adults + 1 or 2 children aged 4–15): 160.00 PLN. One-way tickets: regular 40.00 PLN, reduced 30.00 PLN."),
                p("Groups of more than 15 people must book in writing at least 7 days in advance, stating the date and time of the ride. "
                  "Groups pay in cash at the ticket office on the day of the ride."),
                h3("Karkonosze National Park"),
                p("Entrance tickets: regular 10.00 PLN, reduced 5.00 PLN (children from 7 years, pupils and students). Children under 7 "
                  "enter free of charge. Tickets are sold at the park entrances (cash only)."),
                h3("Wang Temple"),
                p("A Norwegian wooden church from the 12th century, moved to Karpacz in 1842. Opening hours: Monday – Saturday 9:00 AM – 5:00 PM, "
                  "Sunday 11:30 AM – 5:00 PM (in the morning, the church is closed to visitors because of services). Visit: about 1 hour."),
                p("Tickets: regular 15.00 PLN, reduced 10.00 PLN (children and young people aged 7–18). Children under 7 free. Payment in cash at the entrance."),
                jezyk="en"),
            material("Opis wybranych atrakcji turystycznych Karpacza w języku niemieckim",
                h3("Sessellift auf die Kopa"),
                p("Der Sessellift bringt die Besucher in 15 Minuten von Karpacz auf die Kopa (1377 m). Öffnungszeiten im Winter: täglich 8:30–16:00 Uhr."),
                p("Berg- und Talfahrt: normal 60,00 PLN, ermäßigt 45,00 PLN (Kinder von 4–15 Jahren), Kinder unter 4 Jahren frei. "
                  "Familienkarte Berg- und Talfahrt (2 Erwachsene + 1 oder 2 Kinder von 4–15 Jahren): 160,00 PLN. Einzelfahrt: normal 40,00 PLN, ermäßigt 30,00 PLN."),
                p("Gruppen über 15 Personen müssen mindestens 7 Tage im Voraus schriftlich reservieren und Datum sowie Uhrzeit der Fahrt "
                  "angeben. Gruppen bezahlen am Tag der Fahrt bar an der Kasse."),
                h3("Nationalpark Riesengebirge"),
                p("Eintritt: normal 10,00 PLN, ermäßigt 5,00 PLN (Kinder ab 7 Jahren, Schüler und Studierende). Kinder unter 7 Jahren frei. "
                  "Eintrittskarten an den Parkeingängen (nur bar)."),
                h3("Stabkirche Wang"),
                p("Eine norwegische Holzkirche aus dem 12. Jahrhundert, die 1842 nach Karpacz versetzt wurde. Öffnungszeiten: Montag – Samstag "
                  "9:00–17:00 Uhr, Sonntag 11:30–17:00 Uhr (vormittags ist die Kirche wegen der Gottesdienste für Besucher geschlossen). "
                  "Besichtigung: etwa 1 Stunde."),
                p("Eintritt: normal 15,00 PLN, ermäßigt 10,00 PLN (Kinder und Jugendliche von 7–18 Jahren). Kinder unter 7 Jahren frei. Bezahlung bar am Eingang."),
                jezyk="de"),
            material("Oferta ubezpieczenia NNW (fragment)",
                tab(["Pakiet", "Cena", "Dla kogo", "Zakres"],
                    [["„Maluch”", "3,00 zł/dzień/osoba", "dzieci w wieku 0–6 lat", "NNW, koszty leczenia"],
                     ["„Junior”", "4,00 zł/dzień/osoba", "dzieci i młodzież w wieku 7–18 lat", "NNW, ratownictwo, OC w życiu prywatnym"],
                     ["„Standard”", "6,00 zł/dzień/osoba", "osoby w wieku 19–64 lata", "NNW, ratownictwo, bagaż"],
                     ["„Senior”", "8,00 zł/dzień/osoba", "osoby w wieku powyżej 64 lat", "NNW, ratownictwo, koszty leczenia"]])),
        ],
        "druki": [
            druk("R1", "Szczegółowy program imprezy turystycznej", program(3)),
            druk("R2", "Kalkulacja ceny imprezy turystycznej",
                pola("naglowek", ("termin", "Termin imprezy"), ("uczestnicy", "Liczba uczestników (dorośli / dzieci)")),
                tabela("noclegi", [kol("rodzaj", "Rodzaj pokoju"), kol("pokoje", "Liczba pokoi"),
                                   kol("cena", "Cena jednostkowa brutto [zł/pokój/doba]"), kol("noce", "Liczba noclegów"),
                                   kol("wartosc", "Wartość brutto [zł]")], wiersze=2,
                       razem=[("razem", "Razem wartość brutto noclegów [zł]")], tytul="Noclegi"),
                tabela("wyzywienie", [kol("rodzaj", "Rodzaj posiłku / grupa osób"), kol("liczba", "Liczba posiłków"),
                                      kol("cena", "Cena jednostkowa brutto [zł]"), kol("osoby", "Liczba osób"),
                                      kol("wartosc", "Wartość brutto [zł]")], wiersze=4,
                       razem=[("razem", "Razem wartość brutto wyżywienia [zł]")], tytul="Wyżywienie"),
                tabela("parking", [kol("auta", "Liczba samochodów"), kol("cena", "Cena jednostkowa brutto [zł/doba]"),
                                   kol("doby", "Liczba dób"), kol("wartosc", "Wartość brutto [zł]")], wiersze=1, tytul="Parking"),
                tabela("bilety", [kol("obiekt", "Nazwa obiektu / usługi"), kol("rodzaj", "Rodzaj biletu / usługi"),
                                  kol("liczba", "Liczba"), kol("cena", "Cena jednostkowa brutto [zł]"),
                                  kol("wartosc", "Wartość brutto [zł]")], wiersze=8,
                       razem=[("razem", "Razem wartość brutto biletów i usług przewodnickich [zł]")],
                       tytul="Bilety i usługi przewodnickie"),
                tabela("kulig", [kol("nazwa", "Nazwa usługi"), kol("liczba", "Liczba"), kol("cena", "Cena jednostkowa brutto [zł]"),
                                 kol("wartosc", "Wartość brutto [zł]")], wiersze=2,
                       razem=[("razem", "Razem wartość brutto kuligu [zł]")], tytul="Kulig"),
                tabela("ubezpieczenie", [kol("pakiet", "Nazwa pakietu"), kol("dni", "Liczba dni"),
                                         kol("cena", "Cena jednostkowa brutto [zł]"), kol("osoby", "Liczba osób"),
                                         kol("wartosc", "Wartość brutto [zł]")], wiersze=3,
                       razem=[("razem", "Razem wartość brutto ubezpieczenia [zł]")], tytul="Ubezpieczenie"),
                tabela("pilot", [kol("cena", "Cena jednostkowa brutto [zł/dzień]"), kol("dni", "Liczba dni"),
                                 kol("wartosc", "Wartość brutto [zł]")], wiersze=1, tytul="Usługa pilota wycieczek"),
                podsumowanie_kalkulacji(20, 23, [("cena_os", "Cena za jednego uczestnika po zaokrągleniu w górę do pełnych złotych [zł]")]),
            ),
            druk("R3", "Formularz zamówienia usług – Hotel Śnieżne Kotły***",
                pola("dane", ("zamawiajacy", "Dane zamawiającego (nazwa, adres, telefon, e-mail)", 3),
                     ("termin", "Termin pobytu"), ("goscie", "Liczba gości (dorośli / dzieci)")),
                tabela("pokoje", [kol("rodzaj", "Rodzaj pokoju"), kol("x", "Właściwe zaznaczyć X", "x"),
                                  kol("liczba", "Liczba pokoi"), kol("termin", "Termin wynajęcia")],
                       stale=["pokój jednoosobowy", "pokój dwuosobowy", "pokój rodzinny", "apartament 4-osobowy"], tytul="Usługi noclegowe"),
                tabela("posilki", [kol("rodzaj", "Posiłek"), kol("x", "Właściwe zaznaczyć X", "x"), kol("dorosli", "Liczba osób dorosłych"),
                                   kol("dzieci", "Liczba dzieci 4–12 lat"), kol("daty", "Daty wydania")],
                       stale=["śniadanie", "obiadokolacja"], tytul="Usługi gastronomiczne"),
                tabela("parking", [kol("usluga", "Usługa"), kol("x", "Właściwe zaznaczyć X", "x"), kol("liczba", "Liczba miejsc"),
                                   kol("termin", "Termin")], stale=["parking hotelowy"], tytul="Pozostałe usługi"),
                pola("podpis", ("osoba", "Imię i nazwisko osoby sporządzającej formularz"), ("miejsce_data", "Miejscowość, data")),
            ),
            druk("R4", "Rezerwacja biletów – kolej linowa na Kopę",
                pola("dane", ("rezerwujacy", "Dane rezerwującego (nazwa biura podróży, adres, telefon)", 3),
                     ("data", "Data przejazdu"), ("godzina", "Godzina wjazdu")),
                tabela("rodzaj", [kol("rodzaj", "Rodzaj przejazdu"), kol("x", "Właściwe zaznaczyć X", "x")],
                       stale=["w jedną stronę", "w obie strony"], tytul="Rodzaj przejazdu"),
                tabela("bilety", [kol("rodzaj", "Rodzaj biletu"), kol("liczba", "Liczba biletów")],
                       stale=["rodzinne", "normalne", "ulgowe", "bezpłatne"], tytul="Liczba biletów"),
                tabela("platnosc", [kol("sposob", "Sposób zapłaty"), kol("x", "Właściwe zaznaczyć X", "x")],
                       stale=["gotówka w kasie w dniu przejazdu", "przelew przed przejazdem"], tytul="Sposób zapłaty"),
                pola("koniec", ("osoba", "Imię i nazwisko osoby rezerwującej"), ("miejsce_data", "Miejscowość, data")),
            ),
            druk("R5", "Zlecenie dla pilota wycieczek",
                pola("naglowek", ("zleceniodawca", "Zleceniodawca (biuro podróży)", 2), ("pilot", "Pilot wycieczek (imię, nazwisko, telefon)"),
                     ("impreza", "Nazwa i termin imprezy", 2), ("grupa", "Liczba uczestników (dorośli / dzieci)"),
                     ("klient", "Zamawiający imprezę")),
                pola("przebieg", ("rozpoczecie", "Miejsce i godzina rozpoczęcia imprezy"),
                     ("zakwaterowanie", "Zakwaterowanie (obiekt, adres, telefon, liczba i rodzaj pokoi)", 3),
                     ("wyzywienie", "Wyżywienie (miejsce, rodzaj posiłków, godziny)", 3),
                     ("przewodnik", "Usługa przewodnicka (przewodnik, telefon, miejsce i godzina spotkania)", 2),
                     ("kulig", "Kulig (wykonawca, liczba sań, miejsce i godzina odbioru grupy)", 2),
                     ("oplaty", "Opłaty dokonywane przez pilota na miejscu (rodzaj biletów, liczba, kwota)", 4),
                     ("kwota", "Kwota przekazana pilotowi na opłaty [zł]"),
                     ("zakonczenie", "Miejsce i godzina zakończenia imprezy"), tytul="Przebieg imprezy i świadczenia"),
                pola("podpis", ("osoba", "Imię i nazwisko osoby wystawiającej zlecenie"), ("miejsce_data", "Miejscowość, data")),
            ),
        ],
    }

    klucz = {
        "zadanie": ID, "prog_procent": 75,
        "rezultaty": [
            rezultat("R1", "Szczegółowy program imprezy turystycznej",
                kryt("R.1.1", "Program zawiera daty: 12.02.2027, 13.02.2027, 14.02.2027"),
                kryt("R.1.2", "Dzień 1: przyjazd uczestników do hotelu ok. 14:00 i zakwaterowanie nie wcześniej niż o 15:00"),
                kryt("R.1.3", "Dzień 1: 2-godzinny pobyt na basenie hotelowym po zakwaterowaniu (w godzinach otwarcia 7:00–21:00), niekolidujący z obiadokolacją"),
                kryt("R.1.4", "Dzień 1 i 2: obiadokolacja w godzinach 18:00–20:00"),
                kryt("R.1.5", "Dzień 2: śniadanie w godzinach 7:30–10:00 i dojście do dolnej stacji kolei (10 min), wjazd na Kopę nie wcześniej niż o 8:30"),
                kryt("R.1.6", "Dzień 2: spotkanie z przewodnikiem przy górnej stacji kolei i 3-godzinny spacer po Karkonoskim Parku Narodowym"),
                kryt("R.1.7", "Dzień 2: zjazd koleją (15 min) przed 16:00 i powrót do hotelu"),
                kryt("R.1.8", "Dzień 2: 2-godzinny kulig z ogniskiem po obiadokolacji, w godzinach 16:00–22:00, z odbiorem sprzed hotelu"),
                kryt("R.1.9", "Dzień 3: śniadanie w godzinach 7:30–10:00 i wykwaterowanie do 11:00"),
                kryt("R.1.10", "Dzień 3: przejazd do Świątyni Wang (10 min) i zwiedzanie (1 h) nie wcześniej niż o 11:30 (niedziela)"),
                kryt("R.1.11", "Dzień 3: zakończenie imprezy przy Świątyni Wang po zwiedzaniu; program bez dodatkowych atrakcji i bez nakładania się godzin"),
            ),
            rezultat("R2", "Kalkulacja ceny imprezy turystycznej",
                kryt("R.2.1", f"Pokoje rodzinne: 8 pokoi × 390,00 zł × 2 noclegi = {zl(n_rodz)} zł"),
                kryt("R.2.2", f"Pokój jednoosobowy pilota: 1 × 210,00 zł × 2 noclegi = {zl(n_1)} zł; razem noclegi {zl(nocl)} zł", KONSEKWENCJA),
                kryt("R.2.3", f"Śniadania: dorośli 2 × 40,00 zł × 17 osób = {zl(sn_d)} zł; dzieci 2 × 20,00 zł × 8 = {zl(sn_k)} zł"),
                kryt("R.2.4", f"Obiadokolacje: dorośli 2 × 65,00 zł × 17 osób = {zl(ok_d)} zł; dzieci 2 × 35,00 zł × 8 = {zl(ok_k)} zł"),
                kryt("R.2.5", f"Razem wartość wyżywienia: {zl(wyz)} zł", KONSEKWENCJA),
                kryt("R.2.6", f"Parking: 8 samochodów × 25,00 zł × 2 doby = {zl(park)} zł"),
                kryt("R.2.7", f"Kolej linowa: 8 biletów rodzinnych × 160,00 zł = {zl(kopa_r)} zł oraz 1 bilet normalny (pilot) 60,00 zł"),
                kryt("R.2.8", f"Karkonoski Park Narodowy: 17 biletów normalnych × 10,00 zł = {zl(kpn_n)} zł, 6 ulgowych × 5,00 zł = {zl(kpn_u)} zł (2 dzieci w wieku 6 lat bezpłatnie)"),
                kryt("R.2.9", "Usługa przewodnika sudeckiego: 350,00 zł"),
                kryt("R.2.10", f"Świątynia Wang: 17 biletów normalnych × 15,00 zł = {zl(wang_n)} zł, 6 ulgowych × 10,00 zł = {zl(wang_u)} zł"),
                kryt("R.2.11", f"Razem wartość biletów i usług przewodnickich: {zl(bil)} zł", KONSEKWENCJA),
                kryt("R.2.12", f"Kulig: 3 sanie × 450,00 zł = {zl(kul_s)} zł oraz kiełbaski 25 osób × 20,00 zł = {zl(kul_k)} zł"),
                kryt("R.2.13", f"Ubezpieczenie: „Standard” 3 × 6,00 × 17 = {zl(ub_s)} zł, „Junior” 3 × 4,00 × 6 = {zl(ub_j)} zł, „Maluch” 3 × 3,00 × 2 = {zl(ub_m)} zł"),
                kryt("R.2.14", f"Usługa pilota: 360,00 zł × 3 dni = {zl(pil)} zł"),
                kryt("R.2.15", f"Suma kosztów świadczeń: {zl(suma)} zł", KONSEKWENCJA),
                kryt("R.2.16", f"Marża (20%): {zl(marza)} zł oraz VAT (23% od marży): {zl(vat)} zł", KONSEKWENCJA),
                kryt("R.2.17", f"Cena całkowita imprezy: {zl(cena)} zł", KONSEKWENCJA),
                kryt("R.2.18", f"Cena za jednego uczestnika po zaokrągleniu w górę do pełnych złotych: {zl(cena_os)} zł", KONSEKWENCJA),
            ),
            rezultat("R3", "Formularz zamówienia usług w hotelu",
                kryt("R.3.1", "Dane zamawiającego: Biuro Podróży Karkonoski Szlak, ul. Bankowa 5, 58-500 Jelenia Góra, tel. +48 75 752 30 30, biuro@karkonoskiszlak.pl"),
                kryt("R.3.2", "Termin pobytu: 12–14.02.2027 oraz liczba gości: 17 dorosłych (z pilotem) i 8 dzieci"),
                kryt("R.3.3", "Zaznaczono pokój rodzinny: 8 pokoi, 12–14.02.2027"),
                kryt("R.3.4", "Zaznaczono pokój jednoosobowy: 1 pokój, 12–14.02.2027"),
                kryt("R.3.5", "Zaznaczono śniadanie: 17 dorosłych, 8 dzieci, 13.02.2027 i 14.02.2027"),
                kryt("R.3.6", "Zaznaczono obiadokolację: 17 dorosłych, 8 dzieci, 12.02.2027 i 13.02.2027"),
                kryt("R.3.7", "Zaznaczono parking: 8 miejsc, 12–14.02.2027"),
                kryt("R.3.8", "Osoba sporządzająca: Robert Jeleń; Jelenia Góra, 11.01.2027"),
            ),
            rezultat("R4", "Rezerwacja biletów na kolej linową",
                kryt("R.4.1", "Dane rezerwującego: Biuro Podróży Karkonoski Szlak, ul. Bankowa 5, 58-500 Jelenia Góra, tel. +48 75 752 30 30"),
                kryt("R.4.2", "Data przejazdu: 13.02.2027 oraz godzina wjazdu zgodna z programem (nie wcześniej niż 8:30)"),
                kryt("R.4.3", "Zaznaczono przejazd w obie strony"),
                kryt("R.4.4", "Bilety rodzinne: 8"),
                kryt("R.4.5", "Bilety normalne: 1; ulgowe i bezpłatne: 0 (brak)"),
                kryt("R.4.6", "Zaznaczono sposób zapłaty: gotówka w kasie w dniu przejazdu"),
                kryt("R.4.7", "Osoba rezerwująca: Robert Jeleń; Jelenia Góra, 11.01.2027"),
            ),
            rezultat("R5", "Zlecenie dla pilota wycieczek",
                kryt("R.5.1", "Zleceniodawca: Biuro Podróży Karkonoski Szlak (adres); pilot: Ewa Sarna, tel. +48 602 515 818"),
                kryt("R.5.2", "Nazwa i termin: zimowy weekend rodzinny w Karpaczu, 12–14.02.2027; uczestnicy: 16 dorosłych i 8 dzieci; zamawiający: Sudety-Tech sp. z o.o."),
                kryt("R.5.3", "Rozpoczęcie: 12.02.2027 ok. 14:00 w Hotelu Śnieżne Kotły***, Karpacz"),
                kryt("R.5.4", "Zakwaterowanie: Hotel Śnieżne Kotły***, ul. Konstytucji 3 Maja 50, 58-540 Karpacz, tel. +48 75 761 20 20; 8 pokoi rodzinnych i 1 pokój jednoosobowy"),
                kryt("R.5.5", "Wyżywienie w hotelu: 2 śniadania (7:30–10:00) i 2 obiadokolacje (18:00–20:00) z godzinami zgodnymi z programem"),
                kryt("R.5.6", "Przewodnik: Piotr Głaz, tel. +48 603 900 100, spotkanie przy górnej stacji kolei na Kopie, 13.02.2027, godzina zgodna z programem"),
                kryt("R.5.7", "Kulig: Stajnia Pod Śnieżką, 3 sanie, odbiór sprzed hotelu 13.02.2027 o godzinie zgodnej z programem"),
                kryt("R.5.8", "Opłaty pilota: bilety do KPN (17 normalnych, 6 ulgowych) i do Świątyni Wang (17 normalnych, 6 ulgowych)"),
                kryt("R.5.9", f"Kwota przekazana pilotowi: {zl(gotowka)} zł", KONSEKWENCJA),
                kryt("R.5.10", "Zakończenie: 14.02.2027 przy Świątyni Wang, godzina zgodna z programem; wystawiający: Robert Jeleń, Jelenia Góra, 11.01.2027"),
            ),
        ],
    }
    return zad, klucz
