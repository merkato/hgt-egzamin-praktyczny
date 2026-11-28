from common import *

ID = "hgt07-p02-bieszczady"

NNW = material("Oferta ubezpieczenia NNW (fragment)",
    tab(["Pakiet", "Cena", "Dla kogo", "Zakres"],
        [["„Junior”", "4,00 zł/dzień/osoba", "dzieci i młodzież w wieku 7–18 lat", "NNW, ratownictwo, OC w życiu prywatnym"],
         ["„Standard”", "6,00 zł/dzień/osoba", "osoby w wieku 19–64 lata", "NNW, ratownictwo, bagaż"],
         ["„Senior”", "8,00 zł/dzień/osoba", "osoby w wieku powyżej 64 lat", "NNW, ratownictwo, koszty leczenia"]]))


def build():
    S61, S65, P = 8, 22, 1
    UCZ = S61 + S65            # 30 uczestników
    OS = UCZ + P               # 31 osób
    n2_w, n2_n = r2(15 * 220), r2(15 * 180)       # noc 15/16 – sezon wysoki, 16/17 – niski
    n1_w, n1_n = D("140.00"), D("110.00")
    nocl = n2_w + n2_n + n1_w + n1_n
    sn = r2(2 * 35 * OS)
    ob = r2(1 * 50 * OS)
    ko = r2(2 * 37 * OS)
    reg = r2(1 * 85 * OS)
    wyz = sn + ob + ko + reg
    kolej = r2(UCZ * 35)                              # pilot bezpłatnie (1 na 20 płatnych)
    rej_u, rej_n = r2(S65 * 30), r2((S61 + P) * 40)
    sk_u, sk_n, sk_p = r2(UCZ * 22), D("30.00"), D("180.00")
    bil = kolej + rej_u + rej_n + sk_u + sk_n + sk_p
    ub_s, ub_sr = r2((S61 + P) * 3 * 6), r2(S65 * 3 * 8)
    ub = ub_s + ub_sr
    pil = r2(3 * 380)
    suma, marza, vat, cena = licz_podsumowanie(nocl + wyz + bil + ub + pil, 20)
    cena_os = ceil_to(cena / UCZ, 10)

    zad = {
        "id": ID, "numer": "P02", "tytul": "Wyjazd seniorów w Bieszczady – Cisna",
        "kwalifikacja": "HGT.07", "nazwa_kwalifikacji": "Przygotowanie imprez i usług turystycznych",
        "czas_min": 180, "instrukcja": INSTRUKCJA,
        "polecenie": ("Korzystając z zamówienia imprezy turystycznej, informacji niezbędnych do jej realizacji, oferty pensjonatu, "
                      "oferty karczmy regionalnej, opisu wybranych atrakcji turystycznych Bieszczadów w języku obcym oraz oferty "
                      "ubezpieczenia NNW, sporządź:"),
        "rezultaty": [
            {"id": "R1", "nazwa": "szczegółowy program imprezy turystycznej"},
            {"id": "R2", "nazwa": "kalkulację ceny imprezy turystycznej"},
            {"id": "R3", "nazwa": "formularz zamówienia noclegów i wyżywienia w Pensjonacie Pod Połoniną"},
            {"id": "R4", "nazwa": "rezerwację biletów na przejazd Bieszczadzką Kolejką Leśną"},
            {"id": "R5", "nazwa": "menu uroczystego obiadu regionalnego"},
        ],
        "uwagi_polecenia": ["Druki niezbędne do sporządzenia dokumentów znajdują się w arkuszu egzaminacyjnym.",
                            "Wszystkie dokumenty należy sporządzić w języku polskim."],
        "materialy": [
            material("Zamówienie imprezy turystycznej",
                dwukol(["Klub Seniora „Złota Jesień”", "ul. Okulickiego 5", "35-206 Rzeszów", "tel. +48 17 862 11 90",
                        "e-mail: zlotajesien@klubseniora.pl"],
                       ["Rzeszów, 10.06.2027 r.", "", "Biuro Turystyczne Bieszczadzkie Ścieżki", "ul. 3 Maja 15", "35-030 Rzeszów"]),
                p("Zwracam się z prośbą o zorganizowanie wyjazdu do **Cisnej w Bieszczadach** dla **30 członków naszego klubu** "
                  "(8 osób w wieku 61–64 lata oraz 22 osoby w wieku 65–78 lat), w terminie **15–17.09.2027 r.** (środa–piątek). "
                  "Wszyscy uczestnicy posiadają legitymacje emeryta lub rencisty."),
                p("Przyjedziemy własnym autokarem – koszty autokaru i kierowcy pokrywa klub, dlatego proszę ich nie uwzględniać "
                  "w kalkulacji. Wyjazd z Rzeszowa 15.09.2027 r. o godzinie 9:00 sprzed siedziby klubu."),
                p("Podczas organizacji imprezy proszę uwzględnić:"),
                ul("2 noclegi w Pensjonacie Pod Połoniną w Cisnej w pokojach dwuosobowych,",
                   "wyżywienie w wersji lekkostrawnej w pensjonacie od obiadu w dniu przyjazdu do śniadania w dniu wyjazdu, "
                   "z wyjątkiem obiadu drugiego dnia,",
                   "drugiego dnia uroczysty obiad regionalny w Karczmie Łemkowyna – wyłącznie dania kuchni łemkowskiej i bojkowskiej, "
                   "bez potraw smażonych i grillowanych,",
                   "ubezpieczenie NNW wszystkich uczestników,",
                   "pierwszego dnia: obiad bezpośrednio po przyjeździe, następnie zakwaterowanie i 1,5-godzinny spacer z pilotem po Cisnej,",
                   "drugiego dnia: po śniadaniu przejazd Bieszczadzką Kolejką Leśną na trasie Majdan – Przysłup – Majdan, następnie "
                   "obiad regionalny, a po obiedzie rejs statkiem po Jeziorze Solińskim,",
                   "trzeciego dnia: po śniadaniu i wykwaterowaniu, w drodze powrotnej, zwiedzanie Muzeum Budownictwa Ludowego "
                   "w Sanoku z przewodnikiem, a następnie powrót do Rzeszowa,",
                   "opiekę pilota wycieczek podczas całej imprezy,",
                   "nieuwzględnianie w programie dodatkowych atrakcji."),
                p("Proszę o przesłanie szczegółowego programu, ceny imprezy za jednego uczestnika oraz propozycji menu obiadu regionalnego."),
                p("Z poważaniem<br>Halina Kowal<br>przewodnicząca Klubu Seniora", klasa="podpis"),
            ),
            material("Informacje niezbędne do organizacji imprezy turystycznej (fragment)",
                h3("Dane biura podróży"),
                p("Biuro Turystyczne Bieszczadzkie Ścieżki, ul. 3 Maja 15, 35-030 Rzeszów<br>tel. +48 17 852 40 40, "
                  "e-mail: biuro@bieszczadzkiesciezki.pl<br>NIP: 813-200-44-55<br>nr rachunku bankowego: 12 1020 4391 0000 0000 7788 9900"),
                h3("Informacje, które należy uwzględnić podczas organizacji imprezy"),
                ul("pilot wycieczek: Jan Sowa (42 lata); wynagrodzenie pilota: 380,00 zł/dzień; pilot rozpoczyna i kończy pracę w Rzeszowie,",
                   "pilot korzysta ze wszystkich świadczeń razem z grupą (również z wyżywienia lekkostrawnego), jest zakwaterowany "
                   "w pokoju jednoosobowym, kupuje bilety normalne, chyba że przysługuje mu bilet bezpłatny,",
                   "pilot jest objęty ubezpieczeniem NNW odpowiednim dla swojego wieku,",
                   "odległości i czasy przejazdu autokarem: Rzeszów – Cisna 140 km (3 godziny), Cisna – Majdan (stacja kolejki) "
                   "2 km (5 minut), Cisna – Solina (przystań) 50 km (1 godzina), Cisna – Sanok 70 km (1 godzina 20 minut), "
                   "Sanok – Rzeszów 70 km (1 godzina 15 minut),",
                   "Karczma Łemkowyna znajduje się 300 m od pensjonatu,",
                   "zakładana marża biura podróży: 20% sumy kosztów świadczeń, podatek VAT: 23% liczony od marży,",
                   "wszystkie podane ceny są cenami brutto,",
                   "cenę za jednego uczestnika oblicza się, dzieląc cenę całkowitą imprezy przez liczbę uczestników (bez pilota); "
                   "wynik należy zaokrąglić w górę do pełnych dziesiątek złotych,",
                   "referent odpowiedzialny za organizację imprezy: Monika Jodła,",
                   "data sporządzenia formularza zamówienia i rezerwacji biletów: 20.06.2027 r."),
            ),
            material("Oferta Pensjonatu Pod Połoniną (fragment)",
                p("**Pensjonat Pod Połoniną**, ul. Lipowa 3, 38-607 Cisna, tel. +48 13 468 50 50, e-mail: rezerwacje@podpolonina.pl<br>"
                  "Osoba odpowiedzialna za przyjmowanie zamówień: Ewa Buk"),
                tab(["Rodzaj pokoju", "Sezon wysoki 1.07–15.09 [zł/pokój/doba]", "Sezon niski 16.09–30.06 [zł/pokój/doba]"],
                    [["pokój jednoosobowy", "140,00", "110,00"],
                     ["pokój dwuosobowy", "220,00", "180,00"],
                     ["pokój trzyosobowy", "290,00", "240,00"]], tytul="Cennik noclegów 2027"),
                uwaga("O cenie noclegu decyduje data rozpoczęcia doby hotelowej. Doba hotelowa trwa od godziny 14:00 do godziny 11:00."),
                tab(["Posiłek", "Cena [zł/osoba]", "Godziny wydawania"],
                    [["śniadanie", "30,00", "8:00–10:00"], ["obiad", "45,00", "12:00–15:00"], ["kolacja", "32,00", "18:00–20:00"]],
                    tytul="Cennik wyżywienia"),
                p("Przygotowujemy posiłki w wersji standardowej, lekkostrawnej i wegetariańskiej. Za posiłki w wersji lekkostrawnej "
                  "i wegetariańskiej pobieramy dopłatę w wysokości **5,00 zł do każdego posiłku**."),
            ),
            material("Oferta Karczmy Łemkowyna (fragment)",
                p("**Karczma Łemkowyna**, ul. Bieszczadzka 10, 38-607 Cisna, tel. +48 13 468 60 60"),
                p("Proponujemy uroczysty obiad regionalny dla grup w cenie **85,00 zł/osoba**. Cena obejmuje: zupę, danie główne, deser "
                  "i napój – po jednej wybranej pozycji z każdego rodzaju potrawy. Obiady dla grup serwujemy w godzinach 13:00–16:00, "
                  "czas trwania obiadu: 1,5 godziny."),
                tab(["Rodzaj potrawy", "Nazwa dania z opisem"],
                    [["Zupa", "Barszcz łemkowski – czerwony barszcz gotowany na zakwasie z buraków, z fasolą i ziemniakami"],
                     ["Zupa", "Żurek śląski z białą kiełbasą i jajkiem"],
                     ["Zupa", "Zupa grzybowa po bieszczadzku – gotowana z suszonych grzybów leśnych, z łazankami"],
                     ["Zupa", "Kwaśnica podhalańska na żeberkach"],
                     ["Danie główne", "Hreczanyki – kotlety z kaszy gryczanej i mięsa mielonego, smażone na smalcu"],
                     ["Danie główne", "Gołąbki łemkowskie – liście kapusty faszerowane kaszą gryczaną i ziemniakami, duszone w sosie grzybowym"],
                     ["Danie główne", "Pstrąg z grilla z masłem czosnkowym"],
                     ["Danie główne", "Pierogi bieszczadzkie – nadziewane kaszą gryczaną, ziemniakami i bryndzą, gotowane, polane masłem"],
                     ["Danie główne", "Kotlet schabowy z ziemniakami i surówką z kapusty"],
                     ["Deser", "Knysze – pieczone bułeczki z ciasta drożdżowego z nadzieniem z twarogu"],
                     ["Deser", "Pampuchy – pączki drożdżowe smażone w głębokim tłuszczu, z powidłami"],
                     ["Deser", "Sernik wiedeński z polewą czekoladową"],
                     ["Napój", "Uzwar – tradycyjny łemkowski napój z suszonych śliwek, gruszek i jabłek"],
                     ["Napój", "Herbata z bieszczadzkich ziół – mięta, macierzanka, dziurawiec"],
                     ["Napój", "Napój gazowany typu cola"]]),
            ),
            material("Opis wybranych atrakcji turystycznych Bieszczadów w języku angielskim",
                h3("Bieszczady Forest Railway"),
                p("The narrow-gauge railway was built at the end of the 19th century to transport wood. Today, tourist trains run "
                  "from Majdan station near Cisna through the forests of the Bieszczady Mountains."),
                p("Route Majdan – Przysłup – Majdan: 3 hours (including a 45-minute stop at Przysłup). Departures in September: "
                  "10:00 AM and 1:30 PM. Route Majdan – Balnica – Majdan: 4 hours. Departure in September: 10:30 AM."),
                p("Ticket prices: Majdan – Przysłup – Majdan: regular 45.00 PLN, reduced 35.00 PLN; Majdan – Balnica – Majdan: regular "
                  "60.00 PLN, reduced 48.00 PLN. Reduced tickets: pupils, students, retirees and pensioners with a valid ID."),
                p("Groups with at least 20 paid tickets receive one free ticket for the group leader. Group bookings must be made in "
                  "writing at least 7 days in advance. Groups pay in cash at the ticket office before departure."),
                h3("Cruises on Lake Solina"),
                p("Lake Solina is the largest artificial lake in Poland. Cruises start from the port next to the Solina Dam. "
                  "Duration: 1 hour. Departures in September: 11:00 AM, 1:00 PM, 3:00 PM, 4:30 PM. No booking required – tickets are "
                  "sold at the port."),
                p("Ticket prices: regular 40.00 PLN, reduced 30.00 PLN (children aged 4–15 and seniors over 65 with an ID)."),
                h3("Museum of Folk Architecture in Sanok"),
                p("One of the largest open-air museums in Poland, presenting over 100 historic wooden buildings of the Boyko, Lemko "
                  "and Pogórzanie peoples. Opening hours (May – September): daily 8:00 AM – 6:00 PM. Groups visit the museum with "
                  "a museum guide only: 2 hours, 180.00 PLN per group (up to 35 people)."),
                p("Ticket prices: regular 30.00 PLN, reduced 22.00 PLN (pupils, students, retirees and pensioners with a valid ID)."),
                jezyk="en"),
            material("Opis wybranych atrakcji turystycznych Bieszczadów w języku niemieckim",
                h3("Bieszczady-Waldbahn"),
                p("Die Schmalspurbahn wurde Ende des 19. Jahrhunderts für den Holztransport gebaut. Heute fahren Touristenzüge vom "
                  "Bahnhof Majdan bei Cisna durch die Wälder der Bieszczady."),
                p("Strecke Majdan – Przysłup – Majdan: 3 Stunden (mit 45 Minuten Aufenthalt in Przysłup). Abfahrten im September: "
                  "10:00 und 13:30 Uhr. Strecke Majdan – Balnica – Majdan: 4 Stunden. Abfahrt im September: 10:30 Uhr."),
                p("Fahrpreise: Majdan – Przysłup – Majdan: normal 45,00 PLN, ermäßigt 35,00 PLN; Majdan – Balnica – Majdan: normal "
                  "60,00 PLN, ermäßigt 48,00 PLN. Ermäßigung: Schüler, Studierende, Rentner und Pensionäre mit gültigem Ausweis."),
                p("Gruppen mit mindestens 20 bezahlten Fahrkarten erhalten eine Freikarte für den Gruppenleiter. Gruppenreservierungen "
                  "müssen mindestens 7 Tage im Voraus schriftlich erfolgen. Gruppen bezahlen bar an der Kasse vor der Abfahrt."),
                h3("Schiffsfahrten auf dem Solina-See"),
                p("Der Solina-See ist der größte Stausee Polens. Die Fahrten beginnen am Hafen neben der Staumauer. Dauer: 1 Stunde. "
                  "Abfahrten im September: 11:00, 13:00, 15:00, 16:30 Uhr. Keine Reservierung nötig – Fahrkarten gibt es am Hafen."),
                p("Fahrpreise: normal 40,00 PLN, ermäßigt 30,00 PLN (Kinder von 4–15 Jahren und Senioren über 65 Jahre mit Ausweis)."),
                h3("Freilichtmuseum für Volksarchitektur in Sanok"),
                p("Eines der größten Freilichtmuseen Polens mit über 100 historischen Holzgebäuden der Bojken, Lemken und Pogórzanie. "
                  "Öffnungszeiten (Mai – September): täglich 8:00–18:00 Uhr. Gruppen besichtigen das Museum nur mit einem Museumsführer: "
                  "2 Stunden, 180,00 PLN pro Gruppe (bis 35 Personen)."),
                p("Eintrittspreise: normal 30,00 PLN, ermäßigt 22,00 PLN (Schüler, Studierende, Rentner und Pensionäre mit gültigem Ausweis)."),
                jezyk="de"),
            NNW,
        ],
        "druki": [
            druk("R1", "Szczegółowy program imprezy turystycznej", program(3)),
            druk("R2", "Kalkulacja ceny imprezy turystycznej",
                pola("naglowek", ("termin", "Termin imprezy"), ("uczestnicy", "Liczba uczestników")),
                tabela("noclegi", [kol("rodzaj", "Rodzaj pokoju"), kol("pokoje", "Liczba pokoi"),
                                   kol("cena", "Cena jednostkowa brutto [zł/pokój/doba]"), kol("noce", "Liczba noclegów"),
                                   kol("wartosc", "Wartość brutto [zł]")], wiersze=4,
                       razem=[("razem", "Razem wartość brutto noclegów [zł]")], tytul="Noclegi"),
                tabela("wyzywienie", [kol("rodzaj", "Rodzaj posiłku"), kol("liczba", "Liczba posiłków"),
                                      kol("cena", "Cena jednostkowa brutto [zł]"), kol("osoby", "Liczba osób"),
                                      kol("wartosc", "Wartość brutto [zł]")], wiersze=4,
                       razem=[("razem", "Razem wartość brutto wyżywienia [zł]")], tytul="Wyżywienie"),
                tabela("bilety", [kol("obiekt", "Nazwa obiektu / usługi"), kol("rodzaj", "Rodzaj biletu / usługi"),
                                  kol("liczba", "Liczba"), kol("cena", "Cena jednostkowa brutto [zł]"),
                                  kol("wartosc", "Wartość brutto [zł]")], wiersze=7,
                       razem=[("razem", "Razem wartość brutto biletów i usług przewodnickich [zł]")],
                       tytul="Bilety wstępu i usługi przewodnickie"),
                tabela("ubezpieczenie", [kol("pakiet", "Nazwa pakietu"), kol("dni", "Liczba dni"),
                                         kol("cena", "Cena jednostkowa brutto [zł]"), kol("osoby", "Liczba osób"),
                                         kol("wartosc", "Wartość brutto [zł]")], wiersze=2,
                       razem=[("razem", "Razem wartość brutto ubezpieczenia [zł]")], tytul="Ubezpieczenie"),
                tabela("pilot", [kol("cena", "Cena jednostkowa brutto [zł/dzień]"), kol("dni", "Liczba dni"),
                                 kol("wartosc", "Wartość brutto [zł]")], wiersze=1, tytul="Usługa pilota wycieczek"),
                podsumowanie_kalkulacji(20, 23, [("cena_os", "Cena imprezy za jednego uczestnika po zaokrągleniu w górę do pełnych dziesiątek złotych [zł]")]),
            ),
            druk("R3", "Formularz zamówienia noclegów i wyżywienia – Pensjonat Pod Połoniną",
                pola("dane", ("zamawiajacy", "Dane zamawiającego (nazwa, adres, telefon, e-mail)", 3),
                     ("termin", "Termin pobytu"), ("osoby", "Liczba osób")),
                tabela("pokoje", [kol("rodzaj", "Zamawiane pokoje"), kol("x", "Właściwe zaznaczyć X", "x"),
                                  kol("liczba", "Liczba pokoi"), kol("termin", "Termin wynajęcia")],
                       stale=["pokój jednoosobowy", "pokój dwuosobowy", "pokój trzyosobowy"], tytul="Usługi noclegowe"),
                tabela("posilki", [kol("rodzaj", "Zamawiane posiłki"), kol("x", "Właściwe zaznaczyć X", "x"),
                                   kol("osoby", "Liczba osób"), kol("daty", "Daty wydania posiłków")],
                       stale=["śniadanie", "obiad", "kolacja"], tytul="Usługi gastronomiczne"),
                tabela("dieta", [kol("rodzaj", "Wersja posiłków"), kol("x", "Właściwe zaznaczyć X", "x")],
                       stale=["standardowa", "lekkostrawna", "wegetariańska"], tytul="Wersja posiłków"),
                pola("podpis", ("osoba", "Imię i nazwisko osoby sporządzającej formularz"), ("miejsce_data", "Miejscowość, data")),
            ),
            druk("R4", "Rezerwacja biletów – Bieszczadzka Kolejka Leśna",
                pola("dane", ("rezerwujacy", "Dane rezerwującego (nazwa biura podróży, adres, telefon)", 3)),
                tabela("trasa", [kol("trasa", "Trasa przejazdu"), kol("x", "Właściwe zaznaczyć X", "x")],
                       stale=["Majdan – Przysłup – Majdan", "Majdan – Balnica – Majdan"], tytul="Trasa"),
                pola("termin", ("data", "Data przejazdu"), ("godzina", "Godzina odjazdu z Majdanu")),
                tabela("bilety", [kol("rodzaj", "Rodzaj biletu"), kol("liczba", "Liczba biletów")],
                       stale=["normalne", "ulgowe", "bezpłatne"], tytul="Liczba biletów"),
                tabela("platnosc", [kol("sposob", "Sposób zapłaty"), kol("x", "Właściwe zaznaczyć X", "x")],
                       stale=["gotówka w kasie przed odjazdem", "przelew"], tytul="Sposób zapłaty"),
                pola("koniec", ("osoba", "Imię i nazwisko osoby rezerwującej"), ("miejsce_data", "Miejscowość, data")),
            ),
            druk("R5", "Menu uroczystego obiadu regionalnego – Karczma Łemkowyna",
                pola("info", ("data", "Data i godzina obiadu"), ("osoby", "Liczba osób")),
                tabela("menu", [kol("rodzaj", "Rodzaj potrawy"), kol("nazwa", "Nazwa dania z opisem")],
                       stale=["Zupa", "Danie główne", "Deser", "Napój"]),
            ),
        ],
    }

    klucz = {
        "zadanie": ID, "prog_procent": 75,
        "rezultaty": [
            rezultat("R1", "Szczegółowy program imprezy turystycznej",
                kryt("R.1.1", "Program zawiera daty: 15.09.2027, 16.09.2027, 17.09.2027"),
                kryt("R.1.2", "Dzień 1: wyjazd z Rzeszowa o 9:00 sprzed Klubu Seniora (ul. Okulickiego 5) i przyjazd do Cisnej ok. 12:00 (przejazd 3 h)"),
                kryt("R.1.3", "Dzień 1: obiad bezpośrednio po przyjeździe, w godzinach 12:00–15:00, przed zakwaterowaniem"),
                kryt("R.1.4", "Dzień 1: zakwaterowanie nie wcześniej niż o 14:00, potem 1,5-godzinny spacer z pilotem po Cisnej"),
                kryt("R.1.5", "Dzień 1 i 2: kolacja w pensjonacie w godzinach 18:00–20:00"),
                kryt("R.1.6", "Dzień 2: śniadanie w godzinach 8:00–10:00 i przejazd autokarem do Majdanu (5 min) przed odjazdem kolejki"),
                kryt("R.1.7", "Dzień 2: przejazd kolejką leśną Majdan – Przysłup – Majdan o 10:00, trwający 3 h (z postojem w Przysłupie)"),
                kryt("R.1.8", "Dzień 2: obiad regionalny w Karczmie Łemkowyna trwający 1,5 h, w godzinach 13:00–16:00, po powrocie z kolejki"),
                kryt("R.1.9", "Dzień 2: przejazd do Soliny (1 h) i rejs po Jeziorze Solińskim o 16:30 (1 h), z powrotem do pensjonatu przed końcem wydawania kolacji"),
                kryt("R.1.10", "Dzień 3: śniadanie w godzinach 8:00–10:00 i wykwaterowanie do 11:00"),
                kryt("R.1.11", "Dzień 3: przejazd do Sanoka (1 h 20 min) i zwiedzanie Muzeum Budownictwa Ludowego z przewodnikiem (2 h)"),
                kryt("R.1.12", "Dzień 3: powrót do Rzeszowa (1 h 15 min) z godziną przyjazdu wynikającą z programu; program bez dodatkowych atrakcji i bez nakładania się godzin"),
            ),
            rezultat("R2", "Kalkulacja ceny imprezy turystycznej",
                kryt("R.2.1", f"Pokoje dwuosobowe – nocleg 15/16.09 (sezon wysoki): 15 pokoi × 220,00 zł × 1 = {zl(n2_w)} zł"),
                kryt("R.2.2", f"Pokoje dwuosobowe – nocleg 16/17.09 (sezon niski): 15 pokoi × 180,00 zł × 1 = {zl(n2_n)} zł"),
                kryt("R.2.3", f"Pokój jednoosobowy pilota: 140,00 zł × 1 + 110,00 zł × 1 (łącznie {zl(n1_w + n1_n)} zł)"),
                kryt("R.2.4", f"Razem wartość noclegów: {zl(nocl)} zł", KONSEKWENCJA),
                kryt("R.2.5", f"Śniadania lekkostrawne: 2 × 35,00 zł (30,00 + 5,00) × 31 osób = {zl(sn)} zł"),
                kryt("R.2.6", f"Obiad lekkostrawny w pensjonacie: 1 × 50,00 zł (45,00 + 5,00) × 31 osób = {zl(ob)} zł"),
                kryt("R.2.7", f"Kolacje lekkostrawne: 2 × 37,00 zł (32,00 + 5,00) × 31 osób = {zl(ko)} zł"),
                kryt("R.2.8", f"Obiad regionalny w karczmie: 1 × 85,00 zł × 31 osób = {zl(reg)} zł"),
                kryt("R.2.9", f"Razem wartość wyżywienia: {zl(wyz)} zł", KONSEKWENCJA),
                kryt("R.2.10", f"Kolejka leśna Majdan – Przysłup – Majdan: 30 biletów ulgowych × 35,00 zł = {zl(kolej)} zł (pilot – bilet bezpłatny)"),
                kryt("R.2.11", f"Rejs po Jeziorze Solińskim: 22 bilety ulgowe × 30,00 zł = {zl(rej_u)} zł oraz 9 biletów normalnych × 40,00 zł = {zl(rej_n)} zł"),
                kryt("R.2.12", f"Muzeum w Sanoku: 30 biletów ulgowych × 22,00 zł = {zl(sk_u)} zł, 1 bilet normalny 30,00 zł, przewodnik 180,00 zł"),
                kryt("R.2.13", f"Razem wartość biletów i usług przewodnickich: {zl(bil)} zł", KONSEKWENCJA),
                kryt("R.2.14", f"Ubezpieczenie: „Standard” 3 dni × 6,00 zł × 9 osób = {zl(ub_s)} zł oraz „Senior” 3 dni × 8,00 zł × 22 osoby = {zl(ub_sr)} zł; razem {zl(ub)} zł"),
                kryt("R.2.15", f"Usługa pilota: 380,00 zł × 3 dni = {zl(pil)} zł"),
                kryt("R.2.16", f"Suma kosztów świadczeń: {zl(suma)} zł", KONSEKWENCJA),
                kryt("R.2.17", f"Marża (20%): {zl(marza)} zł oraz VAT (23% od marży): {zl(vat)} zł", KONSEKWENCJA),
                kryt("R.2.18", f"Cena całkowita imprezy: {zl(cena)} zł", KONSEKWENCJA),
                kryt("R.2.19", f"Cena za jednego uczestnika po zaokrągleniu w górę do pełnych dziesiątek złotych: {zl(cena_os)} zł", KONSEKWENCJA),
            ),
            rezultat("R3", "Formularz zamówienia noclegów i wyżywienia",
                kryt("R.3.1", "Dane zamawiającego: Biuro Turystyczne Bieszczadzkie Ścieżki, ul. 3 Maja 15, 35-030 Rzeszów, tel. +48 17 852 40 40, biuro@bieszczadzkiesciezki.pl"),
                kryt("R.3.2", "Termin pobytu: 15–17.09.2027 oraz liczba osób: 31"),
                kryt("R.3.3", "Zaznaczono pokój dwuosobowy: 15 pokoi, 15–17.09.2027"),
                kryt("R.3.4", "Zaznaczono pokój jednoosobowy: 1 pokój, 15–17.09.2027"),
                kryt("R.3.5", "Zaznaczono śniadanie: 31 osób, 16.09.2027 i 17.09.2027"),
                kryt("R.3.6", "Zaznaczono obiad: 31 osób, tylko 15.09.2027"),
                kryt("R.3.7", "Zaznaczono kolację: 31 osób, 15.09.2027 i 16.09.2027"),
                kryt("R.3.8", "Zaznaczono wersję posiłków: lekkostrawna"),
                kryt("R.3.9", "Osoba sporządzająca: Monika Jodła; miejscowość i data: Rzeszów, 20.06.2027"),
            ),
            rezultat("R4", "Rezerwacja biletów – Bieszczadzka Kolejka Leśna",
                kryt("R.4.1", "Dane rezerwującego: Biuro Turystyczne Bieszczadzkie Ścieżki, ul. 3 Maja 15, 35-030 Rzeszów, tel. +48 17 852 40 40"),
                kryt("R.4.2", "Zaznaczono trasę Majdan – Przysłup – Majdan"),
                kryt("R.4.3", "Data przejazdu: 16.09.2027 oraz godzina odjazdu: 10:00"),
                kryt("R.4.4", "Bilety ulgowe: 30"),
                kryt("R.4.5", "Bilety bezpłatne: 1 oraz bilety normalne: 0 (brak)"),
                kryt("R.4.6", "Zaznaczono sposób zapłaty: gotówka w kasie przed odjazdem"),
                kryt("R.4.7", "Osoba rezerwująca: Monika Jodła; Rzeszów, 20.06.2027"),
            ),
            rezultat("R5", "Menu uroczystego obiadu regionalnego",
                kryt("R.5.1", "Data i godzina obiadu: 16.09.2027, godzina zgodna z programem (w przedziale 13:00–16:00) oraz liczba osób: 31"),
                kryt("R.5.2", "Zupa: barszcz łemkowski albo zupa grzybowa po bieszczadzku – nazwa z opisem"),
                kryt("R.5.3", "Danie główne: gołąbki łemkowskie albo pierogi bieszczadzkie – nazwa z opisem"),
                kryt("R.5.4", "Deser: knysze – nazwa z opisem"),
                kryt("R.5.5", "Napój: uzwar albo herbata z bieszczadzkich ziół – nazwa z opisem"),
                kryt("R.5.6", "Menu nie zawiera potraw smażonych ani grillowanych oraz dań spoza kuchni łemkowskiej i bojkowskiej (np. żurek śląski, kwaśnica podhalańska, schabowy, sernik wiedeński, cola)"),
            ),
        ],
    }
    return zad, klucz
