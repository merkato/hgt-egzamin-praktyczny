from common import *

ID = "hgt07-p05-bialowieza"


def build():
    ST, OP, P = 28, 2, 1
    DOR = OP + P                 # osoby kupujące bilety normalne
    OS = ST + OP + P             # 31
    n_st, n_1 = r2(ST * 75 * 2), r2(DOR * 140 * 2)
    nocl = n_st + n_1
    sn, ob, ko, reg = r2(2 * 28 * OS), r2(3 * 42 * OS), r2(1 * 30 * OS), r2(1 * 120 * OS)
    wyz = sn + ob + ko + reg
    mu_u, mu_n = r2(ST * 12), r2(DOR * 20)
    os_u, os_n, os_p = r2(ST * 6), r2(DOR * 12), r2(2 * 330)
    rz_u, rz_n = r2(ST * 8), r2(DOR * 15)
    bil = mu_u + mu_n + os_u + os_n + os_p + rz_u + rz_n
    ub_st, ub_s = r2(ST * 3 * D("4.50")), r2(DOR * 3 * 6)
    ub = ub_st + ub_s
    pil = r2(3 * 340)
    suma, marza, vat, cena = licz_podsumowanie(nocl + wyz + bil + ub + pil, 22)
    cena_st = ceil_to(cena / ST, 1)

    zad = {
        "id": ID, "numer": "P05", "tytul": "Obóz naukowy studentów w Puszczy Białowieskiej",
        "kwalifikacja": "HGT.07", "nazwa_kwalifikacji": "Przygotowanie imprez i usług turystycznych",
        "czas_min": 180, "instrukcja": INSTRUKCJA,
        "polecenie": ("Korzystając z zamówienia imprezy turystycznej, informacji niezbędnych do jej realizacji, oferty pensjonatu, "
                      "oferty gastronomicznej karczmy, opisu wybranych atrakcji turystycznych Białowieży w języku obcym oraz oferty "
                      "ubezpieczenia NNW, sporządź:"),
        "rezultaty": [
            {"id": "R1", "nazwa": "szczegółowy program imprezy turystycznej"},
            {"id": "R2", "nazwa": "kalkulację ceny imprezy turystycznej"},
            {"id": "R3", "nazwa": "zamówienie usługi przewodnickiej w Białowieskim Parku Narodowym"},
            {"id": "R4", "nazwa": "rezerwację zwiedzania Muzeum Przyrodniczo-Leśnego"},
            {"id": "R5", "nazwa": "menu uroczystej kolacji regionalnej z daniami kuchni podlaskiej"},
        ],
        "uwagi_polecenia": ["Druki niezbędne do sporządzenia dokumentów znajdują się w arkuszu egzaminacyjnym.",
                            "Wszystkie dokumenty należy sporządzić w języku polskim."],
        "materialy": [
            material("Zamówienie imprezy turystycznej",
                dwukol(["Akademia Przyrodnicza w Lublinie", "Koło Naukowe Biologów", "ul. Przyrodnicza 7", "20-001 Lublin",
                        "tel. +48 81 445 60 00, e-mail: kolo.biologow@ap-lublin.edu.pl"],
                       ["Lublin, 10.03.2027 r.", "", "Biuro Podróży Podlaskie Ostępy", "ul. Lipowa 20", "15-424 Białystok"]),
                p("Zwracam się z prośbą o zorganizowanie obozu naukowego w **Białowieży** dla **28 studentów** (w wieku 20–24 lata, "
                  "wszyscy posiadają ważne legitymacje studenckie) oraz **2 pracowników naukowych** – opiekunów grupy (w wieku 41 i 56 lat), "
                  "w terminie **21–23.04.2027 r.** (środa–piątek)."),
                p("Przyjedziemy do Białowieży autokarem uczelni 21.04.2027 r. około godziny 12:00 – koszty przejazdu pokrywa uczelnia. "
                  "Wyjazd z Białowieży 23.04.2027 r. o godzinie 14:00. Podczas organizacji proszę uwzględnić:"),
                ul("2 noclegi w Pensjonacie Puszczański Dwór – studenci w pokojach czteroosobowych, opiekunowie w pokojach jednoosobowych,",
                   "pełne wyżywienie w pensjonacie od obiadu w dniu przyjazdu do obiadu w dniu wyjazdu,",
                   "drugiego dnia uroczystą kolację regionalną w Karczmie Pod Żubrem (zamiast kolacji w pensjonacie) – wyłącznie z daniami kuchni podlaskiej,",
                   "ubezpieczenie NNW wszystkich uczestników,",
                   "pierwszego dnia: po obiedzie i zakwaterowaniu zwiedzanie Muzeum Przyrodniczo-Leśnego BPN,",
                   "drugiego dnia: po śniadaniu 3-godzinną wycieczkę z przewodnikiem po Obszarze Ochrony Ścisłej Białowieskiego Parku "
                   "Narodowego, po obiedzie zwiedzanie Rezerwatu Pokazowego Żubrów,",
                   "trzeciego dnia: po śniadaniu i wykwaterowaniu 2-godzinny spacer z pilotem ścieżką edukacyjną „Żebra Żubra”, następnie obiad,",
                   "opiekę pilota wycieczek podczas całej imprezy; bez dodatkowych atrakcji."),
                p("Koszty pobytu opiekunów proszę wliczyć w cenę dla studentów. Proszę o program, kalkulację ceny za jednego studenta oraz "
                  "propozycję menu kolacji regionalnej."),
                p("Z poważaniem<br>dr Tomasz Grab<br>opiekun Koła Naukowego Biologów", klasa="podpis"),
            ),
            material("Informacje niezbędne do organizacji imprezy turystycznej (fragment)",
                h3("Dane biura podróży"),
                p("Biuro Podróży Podlaskie Ostępy, ul. Lipowa 20, 15-424 Białystok<br>tel. +48 85 744 10 10, "
                  "e-mail: biuro@podlaskieostepy.pl<br>NIP: 542-500-77-88"),
                h3("Informacje, które należy uwzględnić podczas organizacji imprezy"),
                ul("pilot wycieczek: Kamil Ryś (35 lat), tel. +48 605 707 909; wynagrodzenie pilota: 340,00 zł/dzień,",
                   "pilot korzysta ze wszystkich świadczeń razem z grupą, jest zakwaterowany w pokoju jednoosobowym, kupuje bilety normalne "
                   "i jest objęty ubezpieczeniem „Standard”; opiekunowie również kupują bilety normalne,",
                   "czasy dojścia od pensjonatu: Muzeum Przyrodniczo-Leśne i Biuro Obsługi Ruchu Turystycznego BPN – 10 minut, "
                   "Karczma Pod Żubrem – 15 minut, początek ścieżki „Żebra Żubra” – 15 minut; do Rezerwatu Pokazowego Żubrów grupa "
                   "dojeżdża autokarem uczelni (10 minut),",
                   "zakładana marża biura podróży: 22% sumy kosztów świadczeń, podatek VAT: 23% liczony od marży,",
                   "wszystkie podane ceny są cenami brutto,",
                   "cenę za jednego studenta oblicza się, dzieląc cenę całkowitą przez liczbę studentów; wynik zaokrągla się w górę do pełnych złotych,",
                   "referent odpowiedzialny za organizację imprezy: Joanna Wilk; data sporządzenia zamówienia i rezerwacji: 25.03.2027 r."),
            ),
            material("Oferta Pensjonatu Puszczański Dwór (fragment)",
                p("**Pensjonat Puszczański Dwór**, ul. Waszkiewicza 30, 17-230 Białowieża, tel. +48 85 681 20 20, e-mail: dwor@puszczanski.pl"),
                tab(["Rodzaj pokoju", "Cena [zł/osoba/noc]"],
                    [["miejsce w pokoju czteroosobowym", "75,00"], ["miejsce w pokoju dwuosobowym", "95,00"],
                     ["pokój jednoosobowy", "140,00"]], tytul="Cennik noclegów 2027"),
                uwaga("Doba hotelowa trwa od godziny 14:00 do godziny 11:00."),
                tab(["Posiłek", "Cena [zł/osoba]", "Godziny wydawania"],
                    [["śniadanie", "28,00", "7:00–9:00"], ["obiad", "42,00", "13:00–15:00"], ["kolacja", "30,00", "18:00–20:00"]],
                    tytul="Cennik wyżywienia"),
            ),
            material("Oferta gastronomiczna Karczmy Pod Żubrem (fragment)",
                p("**Karczma Pod Żubrem**, ul. Olgi Gabiec 5, 17-230 Białowieża"),
                p("Proponujemy 3-godzinną uroczystą kolację regionalną w cenie **120,00 zł/osoba** (5 dań – po jednym daniu z każdego rodzaju "
                  "potrawy, oraz kawa, herbata, woda i soki bez ograniczeń). Kolacja dla grup rozpoczyna się między 18:00 a 19:00."),
                tab(["Rodzaj potrawy", "Nazwa dania z opisem"],
                    [["Przekąska zimna", "Ser koryciński swojski z ziołami, podawany z chlebem na zakwasie"],
                     ["Przekąska zimna", "Oscypek wędzony z żurawiną"],
                     ["Przekąska zimna", "Śledź po kaszubsku w sosie pomidorowym"],
                     ["Przekąska gorąca", "Kiszka ziemniaczana – zapiekane w jelicie tarte ziemniaki z boczkiem i cebulą"],
                     ["Przekąska gorąca", "Golonka po bawarsku z musztardą"],
                     ["Przekąska gorąca", "Pierogi biłgorajskie z kaszą gryczaną i twarogiem"],
                     ["Zupa", "Kołduny w rosole – małe pierożki z mięsem baranim w aromatycznym rosole"],
                     ["Zupa", "Wodzionka – zupa na czerstwym chlebie z czosnkiem i skwarkami"],
                     ["Zupa", "Kwaśnica góralska na wędzonych żeberkach"],
                     ["Danie główne", "Kartacze – duże pyzy z tartych ziemniaków z nadzieniem mięsnym, polane skwarkami"],
                     ["Danie główne", "Babka ziemniaczana z boczkiem, podawana ze śmietaną"],
                     ["Danie główne", "Rolada śląska z kluskami i modrą kapustą"],
                     ["Deser", "Sękacz – ciasto pieczone warstwowo na rożnie nad ogniem"],
                     ["Deser", "Mrowisko – faworki ułożone w kopiec, polane miodem i posypane makiem"],
                     ["Deser", "Kołacz śląski z serem i kruszonką"]]),
            ),
            material("Opis wybranych atrakcji turystycznych Białowieży w języku angielskim",
                h3("Strict Protection Area of Białowieża National Park"),
                p("The Strict Protection Area protects the last fragments of primeval lowland forest in Europe. It may be entered only with "
                  "a licensed guide of the Białowieża National Park. One guide may lead a group of no more than 25 people."),
                p("Guided trail (3 hours): 330.00 PLN per guide. Guides start trails daily from 8:00 AM at the Tourist Service Office of the park. "
                  "Entrance tickets: regular 12.00 PLN, reduced 6.00 PLN (pupils and students up to 26 years with a valid ID). "
                  "Guides must be booked in writing at least 14 days in advance; payment by bank transfer after booking confirmation."),
                h3("Natural and Forest Museum of Białowieża National Park"),
                p("The exhibition presents the ecosystem of the Białowieża Forest. Opening hours: Tuesday – Sunday 9:00 AM – 4:30 PM; groups enter "
                  "with a museum guide every full hour between 9:00 AM and 3:00 PM. Visit: 1.5 hours. Group bookings at least 7 days in advance."),
                p("Tickets: regular 20.00 PLN, reduced 12.00 PLN (pupils and students up to 26 years). Groups pay in cash at the ticket office before the visit."),
                h3("European Bison Show Reserve"),
                p("Visitors can see European bison, wild horses, elks and wolves. Opening hours (April – October): daily 9:00 AM – 5:00 PM. "
                  "Visit: 1.5 hours. No booking required. Tickets: regular 15.00 PLN, reduced 8.00 PLN (pupils and students)."),
                h3("„Żebra Żubra” nature trail"),
                p("A 4-kilometre educational trail through the forest with wooden footbridges. Free of charge; can be walked without a guide."),
                jezyk="en"),
            material("Opis wybranych atrakcji turystycznych Białowieży w języku niemieckim",
                h3("Streng geschütztes Gebiet des Nationalparks Białowieża"),
                p("Das streng geschützte Gebiet schützt die letzten Fragmente des Tieflandurwaldes in Europa. Es darf nur mit einem lizenzierten "
                  "Führer des Nationalparks betreten werden. Ein Führer darf eine Gruppe von höchstens 25 Personen führen."),
                p("Geführte Wanderung (3 Stunden): 330,00 PLN pro Führer. Die Führungen beginnen täglich ab 8:00 Uhr am Touristenbüro des Parks. "
                  "Eintritt: normal 12,00 PLN, ermäßigt 6,00 PLN (Schüler und Studierende bis 26 Jahre mit gültigem Ausweis). Führer müssen "
                  "mindestens 14 Tage im Voraus schriftlich gebucht werden; Bezahlung per Überweisung nach der Buchungsbestätigung."),
                h3("Natur- und Forstmuseum des Nationalparks Białowieża"),
                p("Die Ausstellung zeigt das Ökosystem des Białowieża-Urwaldes. Öffnungszeiten: Dienstag – Sonntag 9:00–16:30 Uhr; Gruppen besichtigen "
                  "mit einem Museumsführer zu jeder vollen Stunde zwischen 9:00 und 15:00 Uhr. Dauer: 1,5 Stunden. Gruppenreservierung mindestens 7 Tage im Voraus."),
                p("Eintritt: normal 20,00 PLN, ermäßigt 12,00 PLN (Schüler und Studierende bis 26 Jahre). Gruppen bezahlen bar an der Kasse vor der Besichtigung."),
                h3("Wisent-Schaugehege"),
                p("Hier sieht man Wisente, Wildpferde, Elche und Wölfe. Öffnungszeiten (April – Oktober): täglich 9:00–17:00 Uhr. Dauer: 1,5 Stunden. "
                  "Keine Reservierung nötig. Eintritt: normal 15,00 PLN, ermäßigt 8,00 PLN (Schüler und Studierende)."),
                h3("Naturlehrpfad „Żebra Żubra”"),
                p("Ein 4 Kilometer langer Lehrpfad durch den Wald mit Holzstegen. Kostenlos; ohne Führer begehbar."),
                jezyk="de"),
            material("Oferta ubezpieczenia NNW (fragment)",
                tab(["Pakiet", "Cena", "Dla kogo", "Zakres"],
                    [["„Junior”", "4,00 zł/dzień/osoba", "dzieci i młodzież w wieku 7–18 lat", "NNW, ratownictwo, OC w życiu prywatnym"],
                     ["„Student”", "4,50 zł/dzień/osoba", "studenci do 26 lat z ważną legitymacją", "NNW, ratownictwo, OC w życiu prywatnym"],
                     ["„Standard”", "6,00 zł/dzień/osoba", "osoby w wieku 19–64 lata", "NNW, ratownictwo, bagaż"],
                     ["„Senior”", "8,00 zł/dzień/osoba", "osoby w wieku powyżej 64 lat", "NNW, ratownictwo, koszty leczenia"]])),
        ],
        "druki": [
            druk("R1", "Szczegółowy program imprezy turystycznej", program(3)),
            druk("R2", "Kalkulacja ceny imprezy turystycznej",
                pola("naglowek", ("termin", "Termin imprezy"), ("uczestnicy", "Liczba studentów / opiekunów")),
                tabela("noclegi", [kol("rodzaj", "Rodzaj pokoju"), kol("osoby", "Liczba osób"),
                                   kol("cena", "Cena jednostkowa brutto [zł/os./noc]"), kol("noce", "Liczba noclegów"),
                                   kol("wartosc", "Wartość brutto [zł]")], wiersze=3,
                       razem=[("razem", "Razem wartość brutto noclegów [zł]")], tytul="Noclegi"),
                tabela("wyzywienie", [kol("rodzaj", "Rodzaj posiłku"), kol("liczba", "Liczba posiłków"),
                                      kol("cena", "Cena jednostkowa brutto [zł]"), kol("osoby", "Liczba osób"),
                                      kol("wartosc", "Wartość brutto [zł]")], wiersze=4,
                       razem=[("razem", "Razem wartość brutto wyżywienia [zł]")], tytul="Wyżywienie"),
                tabela("bilety", [kol("obiekt", "Nazwa obiektu / usługi"), kol("rodzaj", "Rodzaj biletu / usługi"),
                                  kol("liczba", "Liczba"), kol("cena", "Cena jednostkowa brutto [zł]"),
                                  kol("wartosc", "Wartość brutto [zł]")], wiersze=8,
                       razem=[("razem", "Razem wartość brutto biletów i usług przewodnickich [zł]")],
                       tytul="Bilety wstępu i usługi przewodnickie"),
                tabela("ubezpieczenie", [kol("pakiet", "Nazwa pakietu"), kol("dni", "Liczba dni"),
                                         kol("cena", "Cena jednostkowa brutto [zł]"), kol("osoby", "Liczba osób"),
                                         kol("wartosc", "Wartość brutto [zł]")], wiersze=2,
                       razem=[("razem", "Razem wartość brutto ubezpieczenia [zł]")], tytul="Ubezpieczenie"),
                tabela("pilot", [kol("cena", "Cena jednostkowa brutto [zł/dzień]"), kol("dni", "Liczba dni"),
                                 kol("wartosc", "Wartość brutto [zł]")], wiersze=1, tytul="Usługa pilota wycieczek"),
                podsumowanie_kalkulacji(22, 23, [("cena_st", "Cena za jednego studenta po zaokrągleniu w górę do pełnych złotych [zł]")]),
            ),
            druk("R3", "Zamówienie usługi przewodnickiej – Białowieski Park Narodowy, Biuro Obsługi Ruchu Turystycznego",
                pola("dane", ("zamawiajacy", "Dane zamawiającego (nazwa, adres, telefon, e-mail)", 3),
                     ("data", "Data wycieczki"), ("godzina", "Godzina rozpoczęcia"), ("osoby", "Liczba osób w grupie (łącznie z opiekunami i pilotem)"),
                     ("przewodnicy", "Liczba przewodników")),
                tabela("trasa", [kol("trasa", "Trasa"), kol("x", "Właściwe zaznaczyć X", "x")],
                       stale=["Obszar Ochrony Ścisłej (3 h)", "Rezerwat Pokazowy Żubrów (1,5 h)", "ścieżka „Żebra Żubra” (2 h)"], tytul="Trasa wycieczki"),
                tabela("bilety", [kol("rodzaj", "Rodzaj biletu do Obszaru Ochrony Ścisłej"), kol("liczba", "Liczba biletów")],
                       stale=["normalne", "ulgowe"], tytul="Bilety wstępu"),
                tabela("platnosc", [kol("sposob", "Sposób zapłaty"), kol("x", "Właściwe zaznaczyć X", "x")],
                       stale=["gotówka przed wyjściem na trasę", "przelew po potwierdzeniu rezerwacji"], tytul="Sposób zapłaty"),
                pola("podpis", ("osoba", "Imię i nazwisko osoby zamawiającej"), ("miejsce_data", "Miejscowość, data")),
            ),
            druk("R4", "Rezerwacja zwiedzania – Muzeum Przyrodniczo-Leśne BPN",
                pola("dane", ("rezerwujacy", "Dane rezerwującego (nazwa biura podróży, adres, telefon)", 3),
                     ("data", "Data zwiedzania"), ("godzina", "Godzina rozpoczęcia zwiedzania")),
                tabela("bilety", [kol("rodzaj", "Rodzaj biletu"), kol("liczba", "Liczba biletów")],
                       stale=["normalne", "ulgowe"], tytul="Liczba biletów"),
                tabela("platnosc", [kol("sposob", "Sposób zapłaty"), kol("x", "Właściwe zaznaczyć X", "x")],
                       stale=["gotówka w kasie przed zwiedzaniem", "przelew"], tytul="Sposób zapłaty"),
                pola("koniec", ("osoba", "Imię i nazwisko osoby rezerwującej"), ("miejsce_data", "Miejscowość, data")),
            ),
            druk("R5", "Menu uroczystej kolacji regionalnej z daniami kuchni podlaskiej",
                pola("info", ("data", "Data i godzina rozpoczęcia kolacji"), ("osoby", "Liczba osób")),
                tabela("menu", [kol("rodzaj", "Rodzaj potrawy"), kol("nazwa", "Nazwa dania z opisem")],
                       stale=["Przekąska zimna", "Przekąska gorąca", "Zupa", "Danie główne", "Deser"]),
            ),
        ],
    }

    klucz = {
        "zadanie": ID, "prog_procent": 75,
        "rezultaty": [
            rezultat("R1", "Szczegółowy program imprezy turystycznej",
                kryt("R.1.1", "Program zawiera daty: 21.04.2027, 22.04.2027, 23.04.2027"),
                kryt("R.1.2", "Dzień 1: przyjazd do Pensjonatu Puszczański Dwór ok. 12:00 i obiad w godzinach 13:00–15:00"),
                kryt("R.1.3", "Dzień 1: zakwaterowanie nie wcześniej niż o 14:00"),
                kryt("R.1.4", "Dzień 1: zwiedzanie Muzeum Przyrodniczo-Leśnego (1,5 h) o pełnej godzinie, najpóźniej o 15:00, po obiedzie i zakwaterowaniu"),
                kryt("R.1.5", "Dzień 1: kolacja w pensjonacie w godzinach 18:00–20:00"),
                kryt("R.1.6", "Dzień 2: śniadanie w godzinach 7:00–9:00, dojście do Biura Obsługi Ruchu Turystycznego (10 min) i 3-godzinna wycieczka z przewodnikami po Obszarze Ochrony Ścisłej (nie wcześniej niż od 8:00)"),
                kryt("R.1.7", "Dzień 2: obiad w godzinach 13:00–15:00, po nim przejazd autokarem (10 min) i zwiedzanie Rezerwatu Pokazowego Żubrów (1,5 h) w godzinach 9:00–17:00"),
                kryt("R.1.8", "Dzień 2: uroczysta kolacja regionalna w Karczmie Pod Żubrem (3 h) rozpoczęta między 18:00 a 19:00, zamiast kolacji w pensjonacie"),
                kryt("R.1.9", "Dzień 3: śniadanie w godzinach 7:00–9:00 i wykwaterowanie do 11:00, przed spacerem"),
                kryt("R.1.10", "Dzień 3: 2-godzinny spacer z pilotem ścieżką „Żebra Żubra” (z dojściem 15 min), a następnie obiad w godzinach 13:00–15:00"),
                kryt("R.1.11", "Dzień 3: wyjazd z Białowieży o 14:00; program bez dodatkowych atrakcji i bez nakładania się godzin"),
            ),
            rezultat("R2", "Kalkulacja ceny imprezy turystycznej",
                kryt("R.2.1", f"Noclegi studentów: miejsce w pokoju czteroosobowym, 28 osób × 75,00 zł × 2 noclegi = {zl(n_st)} zł"),
                kryt("R.2.2", f"Noclegi opiekunów i pilota: pokój jednoosobowy, 3 osoby × 140,00 zł × 2 noclegi = {zl(n_1)} zł; razem {zl(nocl)} zł", KONSEKWENCJA),
                kryt("R.2.3", f"Śniadania: 2 × 28,00 zł × 31 osób = {zl(sn)} zł"),
                kryt("R.2.4", f"Obiady: 3 × 42,00 zł × 31 osób = {zl(ob)} zł"),
                kryt("R.2.5", f"Kolacja w pensjonacie: 1 × 30,00 zł × 31 osób = {zl(ko)} zł oraz kolacja regionalna: 1 × 120,00 zł × 31 osób = {zl(reg)} zł"),
                kryt("R.2.6", f"Razem wartość wyżywienia: {zl(wyz)} zł", KONSEKWENCJA),
                kryt("R.2.7", f"Muzeum Przyrodniczo-Leśne: 28 biletów ulgowych × 12,00 zł = {zl(mu_u)} zł oraz 3 normalne × 20,00 zł = {zl(mu_n)} zł"),
                kryt("R.2.8", f"Obszar Ochrony Ścisłej: 28 biletów ulgowych × 6,00 zł = {zl(os_u)} zł oraz 3 normalne × 12,00 zł = {zl(os_n)} zł"),
                kryt("R.2.9", f"Usługa przewodnicka: 2 przewodników × 330,00 zł = {zl(os_p)} zł"),
                kryt("R.2.10", f"Rezerwat Pokazowy Żubrów: 28 biletów ulgowych × 8,00 zł = {zl(rz_u)} zł oraz 3 normalne × 15,00 zł = {zl(rz_n)} zł"),
                kryt("R.2.11", f"Razem wartość biletów i usług przewodnickich: {zl(bil)} zł", KONSEKWENCJA),
                kryt("R.2.12", f"Ubezpieczenie: „Student” 3 dni × 4,50 zł × 28 osób = {zl(ub_st)} zł oraz „Standard” 3 dni × 6,00 zł × 3 osoby = {zl(ub_s)} zł"),
                kryt("R.2.13", f"Usługa pilota: 340,00 zł × 3 dni = {zl(pil)} zł"),
                kryt("R.2.14", f"Suma kosztów świadczeń: {zl(suma)} zł", KONSEKWENCJA),
                kryt("R.2.15", f"Marża (22%): {zl(marza)} zł oraz VAT (23% od marży): {zl(vat)} zł", KONSEKWENCJA),
                kryt("R.2.16", f"Cena całkowita imprezy: {zl(cena)} zł", KONSEKWENCJA),
                kryt("R.2.17", f"Cena za jednego studenta po zaokrągleniu w górę do pełnych złotych: {zl(cena_st)} zł", KONSEKWENCJA),
            ),
            rezultat("R3", "Zamówienie usługi przewodnickiej w BPN",
                kryt("R.3.1", "Dane zamawiającego: Biuro Podróży Podlaskie Ostępy, ul. Lipowa 20, 15-424 Białystok, tel. +48 85 744 10 10, biuro@podlaskieostepy.pl"),
                kryt("R.3.2", "Data wycieczki: 22.04.2027 oraz godzina rozpoczęcia zgodna z programem (nie wcześniej niż 8:00)"),
                kryt("R.3.3", "Liczba osób w grupie: 31"),
                kryt("R.3.4", "Liczba przewodników: 2 (jeden przewodnik prowadzi maksymalnie 25 osób)"),
                kryt("R.3.5", "Zaznaczono trasę: Obszar Ochrony Ścisłej (3 h)"),
                kryt("R.3.6", "Bilety ulgowe: 28 oraz bilety normalne: 3"),
                kryt("R.3.7", "Zaznaczono sposób zapłaty: przelew po potwierdzeniu rezerwacji"),
                kryt("R.3.8", "Osoba zamawiająca: Joanna Wilk; Białystok, 25.03.2027"),
            ),
            rezultat("R4", "Rezerwacja zwiedzania Muzeum Przyrodniczo-Leśnego",
                kryt("R.4.1", "Dane rezerwującego: Biuro Podróży Podlaskie Ostępy, ul. Lipowa 20, 15-424 Białystok, tel. +48 85 744 10 10"),
                kryt("R.4.2", "Data zwiedzania: 21.04.2027"),
                kryt("R.4.3", "Godzina rozpoczęcia: pełna godzina zgodna z programem, najpóźniej 15:00"),
                kryt("R.4.4", "Bilety ulgowe: 28 oraz bilety normalne: 3"),
                kryt("R.4.5", "Zaznaczono sposób zapłaty: gotówka w kasie przed zwiedzaniem"),
                kryt("R.4.6", "Osoba rezerwująca: Joanna Wilk; Białystok, 25.03.2027"),
            ),
            rezultat("R5", "Menu uroczystej kolacji regionalnej",
                kryt("R.5.1", "Data i godzina: 22.04.2027, rozpoczęcie między 18:00 a 19:00 zgodnie z programem; liczba osób: 31"),
                kryt("R.5.2", "Przekąska zimna: ser koryciński swojski z ziołami – z opisem"),
                kryt("R.5.3", "Przekąska gorąca: kiszka ziemniaczana – z opisem"),
                kryt("R.5.4", "Zupa: kołduny w rosole – z opisem"),
                kryt("R.5.5", "Danie główne: kartacze albo babka ziemniaczana – z opisem"),
                kryt("R.5.6", "Deser: sękacz albo mrowisko – z opisem"),
                kryt("R.5.7", "Menu nie zawiera dań spoza kuchni podlaskiej (np. oscypek, śledź po kaszubsku, wodzionka, kwaśnica, rolada śląska, kołacz śląski)"),
            ),
        ],
    }
    return zad, klucz
