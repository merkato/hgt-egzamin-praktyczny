from common import *

ID = "hgt07-p01-mazury"


def build():
    # ---------------- obliczenia klucza ----------------
    U, O, P = 24, 2, 1          # uczniowie, opiekunowie, pilot
    OS = U + O + P              # 27 osób korzysta ze świadczeń
    nocl_u = r2(U * D("70.00") * 2)
    nocl_o = r2((O + P) * D("120.00") * 2)
    nocl = nocl_u + nocl_o
    sn = r2(2 * D("25.00") * OS)
    ob = r2(2 * D("35.00") * OS)
    ko = r2(1 * D("28.00") * OS)
    sp = r2(1 * D("18.00") * OS)
    wyz = sn + ob + ko + sp
    km = 110 + 30 + 30 + 110
    trans = r2(km * D("4.00"))
    tb_u, tb_n, tb_p = r2(U * 15), r2((O + P) * 20), D("150.00")
    ws_u, ws_n, ws_p = r2(U * 20), r2((O + P) * 30), D("200.00")
    rej_u, rej_n = r2(U * 30), r2(1 * 45)   # 2 bilety bezpłatne (1 na 10 płatnych ulgowych)
    bil = tb_u + tb_n + tb_p + ws_u + ws_n + ws_p + rej_u + rej_n
    og_os, og_m = r2(OS * 25), D("100.00")
    og = og_os + og_m
    ub_j, ub_s = r2(U * 3 * 4), r2((O + P) * 3 * 6)
    ub = ub_j + ub_s
    pil = r2(3 * 350)
    suma, marza, vat, cena = licz_podsumowanie(nocl + wyz + trans + bil + og + ub + pil, 15)
    cena_ucz = ceil_to(cena / U, 1)

    zad = {
        "id": ID,
        "numer": "P01",
        "tytul": "Wycieczka szkolna na Mazury – Giżycko",
        "kwalifikacja": "HGT.07",
        "nazwa_kwalifikacji": "Przygotowanie imprez i usług turystycznych",
        "czas_min": 180,
        "instrukcja": INSTRUKCJA,
        "polecenie": ("Korzystając z zamówienia wycieczki szkolnej, informacji niezbędnych do jej realizacji, "
                      "oferty ośrodka wypoczynkowego, oferty przewoźnika, opisu wybranych atrakcji turystycznych "
                      "Giżycka i okolic w języku obcym oraz oferty ubezpieczenia NNW, sporządź:"),
        "rezultaty": [
            {"id": "R1", "nazwa": "szczegółowy program wycieczki szkolnej"},
            {"id": "R2", "nazwa": "kalkulację ceny wycieczki szkolnej"},
            {"id": "R3", "nazwa": "zamówienie usługi przewozowej"},
            {"id": "R4", "nazwa": "rezerwację rejsu statkiem"},
            {"id": "R5", "nazwa": "informację o wycieczce dla rodziców uczniów"},
        ],
        "uwagi_polecenia": ["Druki niezbędne do sporządzenia dokumentów znajdują się w arkuszu egzaminacyjnym.",
                            "Wszystkie dokumenty należy sporządzić w języku polskim."],
        "materialy": [
            material("Zamówienie wycieczki szkolnej",
                dwukol(["Szkoła Podstawowa nr 3 im. Marii Konopnickiej", "ul. Polna 8", "18-400 Łomża",
                        "tel. +48 86 216 40 50", "e-mail: sekretariat@sp3lomza.edu.pl"],
                       ["Łomża, 1.03.2027 r.", "", "Biuro Podróży Narew Travel", "ul. Długa 12", "18-400 Łomża"]),
                p("Zwracam się z prośbą o zorganizowanie wycieczki edukacyjnej do **Giżycka** dla **24 uczniów klasy 7** "
                  "(w wieku 13–14 lat) oraz **2 nauczycieli – opiekunów** (w wieku 35 i 48 lat), w terminie "
                  "**12–14.05.2027 r.** (środa–piątek)."),
                p("Podczas organizacji wycieczki proszę uwzględnić:"),
                ul("przejazd autokarem z Łomży do Giżycka i z powrotem oraz na wszystkie atrakcje położone poza Giżyckiem; "
                   "wyjazd 12.05.2027 r. o godzinie 8:00 sprzed budynku szkoły, zbiórka uczestników 30 minut przed wyjazdem,",
                   "2 noclegi w Ośrodku Wypoczynkowym Mazurska Przystań w Giżycku – uczniowie w pokojach wieloosobowych, "
                   "opiekunowie w pokojach jednoosobowych,",
                   "wyżywienie w ośrodku od obiadu w dniu przyjazdu do śniadania w dniu wyjazdu oraz suchy prowiant na drogę powrotną,",
                   "ubezpieczenie NNW wszystkich uczestników,",
                   "pierwszego dnia: bezpośrednio po przyjeździe zwiedzanie Twierdzy Boyen z przewodnikiem, po obiedzie "
                   "2-godzinne zajęcia sportowe na boisku ośrodka,",
                   "drugiego dnia: po śniadaniu zwiedzanie Wilczego Szańca w Gierłoży z przewodnikiem, po obiedzie rejs "
                   "statkiem po jeziorze Niegocin, a **zamiast kolacji** ognisko z pieczeniem kiełbasek,",
                   "trzeciego dnia: po śniadaniu i wykwaterowaniu 2-godzinny spacer po Giżycku z pilotem (m.in. most obrotowy "
                   "na Kanale Łuczańskim), a następnie powrót do Łomży,",
                   "opiekę pilota wycieczek podczas całej wycieczki,",
                   "nieuwzględnianie w programie dodatkowych atrakcji."),
                p("Koszty pobytu opiekunów proszę wliczyć w cenę wycieczki dla uczniów. Proszę o przesłanie szczegółowego "
                  "programu, ceny wycieczki za jednego ucznia oraz informacji o wycieczce, którą przekażemy rodzicom."),
                p("Z poważaniem<br>Anna Grabowska<br>dyrektor szkoły", klasa="podpis"),
            ),
            material("Informacje niezbędne do organizacji wycieczki (fragment)",
                h3("Dane biura podróży"),
                p("Biuro Podróży Narew Travel, ul. Długa 12, 18-400 Łomża<br>tel. +48 86 215 33 10, "
                  "e-mail: biuro@narewtravel.pl<br>NIP: 718-100-22-33<br>nr rachunku bankowego: "
                  "45 1240 1037 0000 0000 2233 4455"),
                h3("Informacje, które należy uwzględnić podczas organizacji wycieczki"),
                ul("pilot wycieczek: Marek Wiatr, tel. +48 600 412 733; wynagrodzenie pilota: 350,00 zł/dzień,",
                   "pilot korzysta ze wszystkich świadczeń razem z grupą, jest zakwaterowany w pokoju jednoosobowym, "
                   "kupuje bilety normalne i jest objęty takim samym ubezpieczeniem jak opiekunowie,",
                   "zakładana marża biura podróży: 15% sumy kosztów świadczeń,",
                   "podatek VAT: 23% liczony od marży,",
                   "wszystkie podane ceny są cenami brutto,",
                   "cenę za jednego ucznia oblicza się, dzieląc cenę całkowitą imprezy przez liczbę uczniów; wynik "
                   "należy zaokrąglić w górę do pełnych złotych,",
                   "rodzice wpłacają należność przelewem na rachunek biura podróży do 20.04.2027 r.,",
                   "Twierdza Boyen i przystań statków znajdują się w odległości 15 minut spacerem od ośrodka,",
                   "referent odpowiedzialny za organizację wycieczki: Karolina Las,",
                   "data sporządzenia zamówienia usługi przewozowej i rezerwacji rejsu: 15.03.2027 r."),
            ),
            material("Oferta ośrodka wypoczynkowego (fragment)",
                p("**Ośrodek Wypoczynkowy Mazurska Przystań**, ul. Moniuszki 22, 11-500 Giżycko, tel. +48 87 428 10 10, "
                  "e-mail: recepcja@mazurskaprzystan.pl"),
                p("Ośrodek położony nad jeziorem Niegocin oferuje 120 miejsc noclegowych, boisko wielofunkcyjne "
                  "(bezpłatne dla gości), miejsce na ognisko oraz bezpłatną przechowalnię bagażu."),
                tab(["Rodzaj pokoju", "1.05–30.06 oraz 1.09–30.09 [zł/osoba/noc]", "1.07–31.08 [zł/osoba/noc]"],
                    [["pokój wieloosobowy (3–4 osoby)", "70,00", "90,00"],
                     ["pokój dwuosobowy", "90,00", "110,00"],
                     ["pokój jednoosobowy", "120,00", "150,00"]],
                    tytul="Cennik noclegów 2027 (fragment)"),
                uwaga("Doba hotelowa rozpoczyna się o godzinie 12:00, a kończy o godzinie 10:00."),
                tab(["Rodzaj posiłku", "Cena [zł/osoba]", "Godziny wydawania posiłków dla grup"],
                    [["śniadanie", "25,00", "7:00–9:00"],
                     ["obiad", "35,00", "13:00–15:00"],
                     ["kolacja", "28,00", "18:00–20:00"],
                     ["suchy prowiant", "18,00", "wydawany podczas śniadania"]],
                    tytul="Cennik wyżywienia (fragment)"),
                tab(["Usługa", "Cena [zł]", "Uwagi"],
                    [["ognisko z pieczeniem kiełbasek (kiełbaski, pieczywo, musztarda, herbata)", "25,00 zł/osoba",
                      "w godzinach 18:00–22:00, czas trwania 2 godziny"],
                     ["przygotowanie miejsca na ognisko (drewno, kije, obsługa)", "100,00 zł/ognisko", ""]],
                    tytul="Usługi dodatkowe (fragment)"),
            ),
            material("Oferta przewoźnika (fragment)",
                p("**Przewozy Autokarowe Bóbr-Trans**, ul. Szosa Zambrowska 40, 18-400 Łomża, tel. +48 86 218 77 00, "
                  "e-mail: zamowienia@bobrtrans.pl"),
                tab(["Typ pojazdu", "Liczba miejsc dla pasażerów", "Cena [zł/km]"],
                    [["bus", "20", "3,20"], ["autokar", "35", "4,00"], ["autokar", "49", "4,80"]],
                    tytul="Cennik usług przewozowych 2027"),
                ul("w cenie: paliwo, opłaty drogowe i parkingowe, wynagrodzenie, nocleg i wyżywienie kierowcy,",
                   "rozliczenie według liczby przejechanych kilometrów z pasażerami,",
                   "odległość Łomża – Giżycko: 110 km (czas przejazdu 2 godziny),",
                   "odległość Giżycko – Gierłoż (Wilczy Szaniec): 30 km (czas przejazdu 40 minut)."),
            ),
            material("Opis wybranych atrakcji turystycznych Giżycka i okolic w języku angielskim",
                h3("Boyen Fortress, Giżycko"),
                p("Boyen Fortress was built by the Prussians in 1844–1856 on the isthmus between lakes Niegocin and Kisajno. "
                  "It is one of the best-preserved 19th-century fortifications in Europe."),
                p("Opening hours (May – September): daily 9:00 AM – 6:00 PM. Groups may visit the fortress only with a "
                  "fortress guide. Guided tour: 2 hours, 150.00 PLN per group (up to 30 people)."),
                p("Ticket prices: regular 20.00 PLN, reduced 15.00 PLN (pupils and students with a valid ID card)."),
                h3("Wolf's Lair (Wilczy Szaniec), Gierłoż"),
                p("The former military headquarters from the Second World War is located in the forest near Kętrzyn. "
                  "Today it is a historical site with the remains of about 80 bunkers and buildings."),
                p("Opening hours: daily 8:00 AM – 6:00 PM. A guided tour is obligatory for organised groups: "
                  "2 hours, 200.00 PLN per group (up to 30 people). Ticket prices: regular 30.00 PLN, reduced 20.00 PLN "
                  "(pupils with a valid school ID)."),
                h3("Cruises on Lake Niegocin – Niegocin Shipping Company"),
                p("Cruises start from the passenger port in Giżycko. Lake Niegocin cruise (1.5 hours) – departures: "
                  "10:00 AM, 12:30 PM, 3:00 PM, 5:30 PM. Giżycko – Mikołajki cruise (4 hours) – departure: 9:00 AM."),
                p("Ticket prices: Lake Niegocin cruise – regular 45.00 PLN, reduced 30.00 PLN; Giżycko – Mikołajki cruise – "
                  "regular 90.00 PLN, reduced 70.00 PLN. Reduced tickets: pupils with a valid school ID."),
                p("School groups receive one free ticket for an accompanying adult for every 10 paid reduced tickets. "
                  "Group bookings must be made in writing at least 14 days before the cruise. Payment by bank transfer "
                  "no later than 7 days before the cruise."),
            ),
            material("Opis wybranych atrakcji turystycznych Giżycka i okolic w języku niemieckim",
                h3("Festung Boyen, Giżycko"),
                p("Die Festung Boyen wurde in den Jahren 1844–1856 von den Preußen auf der Landenge zwischen dem Niegocin- "
                  "und dem Kisajno-See errichtet. Sie gehört zu den am besten erhaltenen Festungsanlagen des 19. Jahrhunderts in Europa."),
                p("Öffnungszeiten (Mai – September): täglich 9:00–18:00 Uhr. Gruppen dürfen die Festung nur mit einem "
                  "Festungsführer besichtigen. Führung: 2 Stunden, 150,00 PLN pro Gruppe (bis 30 Personen)."),
                p("Eintrittspreise: normal 20,00 PLN, ermäßigt 15,00 PLN (Schüler und Studierende mit gültigem Ausweis)."),
                h3("Wolfsschanze (Wilczy Szaniec), Gierłoż"),
                p("Das ehemalige militärische Hauptquartier aus dem Zweiten Weltkrieg liegt im Wald bei Kętrzyn. Heute ist es "
                  "ein historischer Ort mit den Überresten von etwa 80 Bunkern und Gebäuden."),
                p("Öffnungszeiten: täglich 8:00–18:00 Uhr. Für organisierte Gruppen ist eine Führung Pflicht: 2 Stunden, "
                  "200,00 PLN pro Gruppe (bis 30 Personen). Eintrittspreise: normal 30,00 PLN, ermäßigt 20,00 PLN "
                  "(Schüler mit gültigem Schülerausweis)."),
                h3("Schiffsfahrten auf dem Niegocin-See – Reederei Niegocin"),
                p("Die Fahrten beginnen im Passagierhafen in Giżycko. Rundfahrt auf dem Niegocin-See (1,5 Stunden) – Abfahrten: "
                  "10:00, 12:30, 15:00, 17:30 Uhr. Fahrt Giżycko – Mikołajki (4 Stunden) – Abfahrt: 9:00 Uhr."),
                p("Preise: Rundfahrt Niegocin-See – normal 45,00 PLN, ermäßigt 30,00 PLN; Fahrt Giżycko – Mikołajki – normal "
                  "90,00 PLN, ermäßigt 70,00 PLN. Ermäßigung: Schüler mit gültigem Schülerausweis."),
                p("Schulgruppen erhalten für je 10 bezahlte ermäßigte Fahrkarten eine Freikarte für einen erwachsenen Betreuer. "
                  "Gruppenreservierungen müssen spätestens 14 Tage vor der Fahrt schriftlich erfolgen. Bezahlung per "
                  "Banküberweisung spätestens 7 Tage vor der Fahrt."),
            ),
            material("Oferta ubezpieczenia NNW (fragment)",
                tab(["Pakiet", "Cena", "Dla kogo", "Zakres"],
                    [["„Junior”", "4,00 zł/dzień/osoba", "dzieci i młodzież w wieku 7–18 lat", "NNW, ratownictwo, OC w życiu prywatnym"],
                     ["„Standard”", "6,00 zł/dzień/osoba", "osoby w wieku 19–64 lata", "NNW, ratownictwo, bagaż"],
                     ["„Senior”", "8,00 zł/dzień/osoba", "osoby w wieku powyżej 64 lat", "NNW, ratownictwo, koszty leczenia"]]),
            ),
        ],
        "druki": [
            druk("R1", "Szczegółowy program wycieczki szkolnej", program(3)),
            druk("R2", "Kalkulacja ceny wycieczki szkolnej",
                pola("naglowek", ("termin", "Termin imprezy"), ("uczestnicy", "Liczba uczniów / opiekunów")),
                tabela("noclegi", [kol("rodzaj", "Rodzaj pokoju"), kol("osoby", "Liczba osób"),
                                   kol("cena", "Cena jednostkowa brutto [zł/os./noc]"), kol("noce", "Liczba noclegów"),
                                   kol("wartosc", "Wartość brutto [zł]")], wiersze=3,
                       razem=[("razem", "Razem wartość brutto noclegów [zł]")], tytul="Noclegi"),
                tabela("wyzywienie", [kol("rodzaj", "Rodzaj posiłku"), kol("liczba", "Liczba posiłków"),
                                      kol("cena", "Cena jednostkowa brutto [zł]"), kol("osoby", "Liczba osób"),
                                      kol("wartosc", "Wartość brutto [zł]")], wiersze=5,
                       razem=[("razem", "Razem wartość brutto wyżywienia [zł]")], tytul="Wyżywienie"),
                tabela("transport", [kol("pojazd", "Typ pojazdu (liczba miejsc)"), kol("km", "Liczba km"),
                                     kol("cena", "Cena za 1 km brutto [zł]"), kol("wartosc", "Wartość brutto [zł]")],
                       wiersze=1, tytul="Transport"),
                tabela("bilety", [kol("obiekt", "Nazwa obiektu / usługi"), kol("rodzaj", "Rodzaj biletu / usługi"),
                                  kol("liczba", "Liczba"), kol("cena", "Cena jednostkowa brutto [zł]"),
                                  kol("wartosc", "Wartość brutto [zł]")], wiersze=9,
                       razem=[("razem", "Razem wartość brutto biletów i usług przewodnickich [zł]")],
                       tytul="Bilety wstępu i usługi przewodnickie"),
                tabela("dodatkowe", [kol("nazwa", "Nazwa usługi"), kol("liczba", "Liczba"),
                                     kol("cena", "Cena jednostkowa brutto [zł]"), kol("wartosc", "Wartość brutto [zł]")],
                       wiersze=2, razem=[("razem", "Razem wartość brutto usług dodatkowych [zł]")],
                       tytul="Usługi dodatkowe w ośrodku"),
                tabela("ubezpieczenie", [kol("pakiet", "Nazwa pakietu"), kol("dni", "Liczba dni"),
                                         kol("cena", "Cena jednostkowa brutto [zł]"), kol("osoby", "Liczba osób"),
                                         kol("wartosc", "Wartość brutto [zł]")], wiersze=2,
                       razem=[("razem", "Razem wartość brutto ubezpieczenia [zł]")], tytul="Ubezpieczenie"),
                tabela("pilot", [kol("cena", "Cena jednostkowa brutto [zł/dzień]"), kol("dni", "Liczba dni"),
                                 kol("wartosc", "Wartość brutto [zł]")], wiersze=1, tytul="Usługa pilota wycieczek"),
                podsumowanie_kalkulacji(15, 23, [("cena_uczen", "Cena wycieczki za jednego ucznia po zaokrągleniu w górę do pełnych złotych [zł]")]),
            ),
            druk("R3", "Zamówienie usługi przewozowej",
                pola("dane", ("zamawiajacy", "Dane zamawiającego (nazwa, adres, telefon, e-mail)", 3),
                     ("przewoznik", "Przewoźnik (nazwa, adres)", 2),
                     ("termin", "Termin usługi"), ("pasazerowie", "Liczba pasażerów")),
                tabela("pojazd", [kol("typ", "Typ pojazdu"), kol("x", "Właściwe zaznaczyć X", "x")],
                       stale=["bus – 20 miejsc", "autokar – 35 miejsc", "autokar – 49 miejsc"], tytul="Zamawiany pojazd"),
                tabela("przejazdy", [kol("data", "Data"), kol("godzina", "Godzina odjazdu"),
                                     kol("skad", "Miejsce odjazdu"), kol("dokad", "Miejsce przyjazdu"),
                                     kol("km", "Liczba km")], wiersze=6,
                       razem=[("km_razem", "Łączna liczba km"), ("cena", "Należność za usługę [zł]")],
                       tytul="Harmonogram przejazdów"),
                pola("podpis", ("osoba", "Imię i nazwisko osoby sporządzającej zamówienie"),
                     ("miejsce_data", "Miejscowość, data")),
            ),
            druk("R4", "Rezerwacja rejsu statkiem – Żegluga Niegocin",
                pola("dane", ("rezerwujacy", "Dane rezerwującego (nazwa biura podróży, adres, telefon)", 3)),
                tabela("trasa", [kol("trasa", "Trasa rejsu"), kol("x", "Właściwe zaznaczyć X", "x")],
                       stale=["rejs po jeziorze Niegocin (1,5 h)", "rejs Giżycko – Mikołajki (4 h)"], tytul="Trasa rejsu"),
                pola("termin", ("data", "Data rejsu"), ("godzina", "Godzina rozpoczęcia rejsu")),
                tabela("bilety", [kol("rodzaj", "Rodzaj biletu"), kol("liczba", "Liczba biletów")],
                       stale=["normalne", "ulgowe", "bezpłatne"], tytul="Liczba biletów"),
                tabela("platnosc", [kol("sposob", "Sposób zapłaty"), kol("x", "Właściwe zaznaczyć X", "x")],
                       stale=["gotówka w kasie przed rejsem", "przelew"], tytul="Sposób zapłaty"),
                pola("koniec", ("termin_platnosci", "Termin zapłaty"),
                     ("osoba", "Imię i nazwisko osoby rezerwującej usługę")),
            ),
            druk("R5", "Informacja o wycieczce dla rodziców uczniów",
                pola("info", ("nazwa", "Cel i termin wycieczki", 2),
                     ("zbiorka", "Miejsce i godzina zbiórki", 2),
                     ("powrot", "Planowany powrót (miejsce, data, godzina)", 2),
                     ("zakwaterowanie", "Miejsce zakwaterowania (nazwa, adres)", 2),
                     ("swiadczenia", "Świadczenia zawarte w cenie wycieczki", 6),
                     ("cena", "Cena wycieczki za jednego ucznia [zł]"),
                     ("wplata", "Termin i sposób wpłaty", 2),
                     ("zabrac", "Co należy zabrać", 4),
                     ("kontakt", "Kontakt z pilotem wycieczki", 1),
                     ("organizator", "Organizator wycieczki (nazwa, adres, telefon)", 2)),
            ),
        ],
    }

    klucz = {
        "zadanie": ID,
        "prog_procent": 75,
        "rezultaty": [
            rezultat("R1", "Szczegółowy program wycieczki szkolnej",
                kryt("R.1.1", "Program zawiera daty trzech dni wycieczki: 12.05.2027, 13.05.2027, 14.05.2027"),
                kryt("R.1.2", "Dzień 1: zbiórka o 7:30 i wyjazd o 8:00 sprzed Szkoły Podstawowej nr 3, ul. Polna 8 w Łomży; przyjazd do ośrodka w Giżycku ok. 10:00 (przejazd 2 h)"),
                kryt("R.1.3", "Dzień 1: pozostawienie bagażu w przechowalni ośrodka i zwiedzanie Twierdzy Boyen z przewodnikiem (2 h) bezpośrednio po przyjeździe, przed obiadem"),
                kryt("R.1.4", "Dzień 1: zakwaterowanie nie wcześniej niż o 12:00, a obiad w godzinach 13:00–15:00"),
                kryt("R.1.5", "Dzień 1: 2-godzinne zajęcia sportowe na boisku ośrodka po obiedzie oraz kolacja w godzinach 18:00–20:00"),
                kryt("R.1.6", "Dzień 2: śniadanie w godzinach 7:00–9:00, przejazd autokarem do Gierłoży (40 min) i zwiedzanie Wilczego Szańca z przewodnikiem (2 h) – nie wcześniej niż od 8:00, z powrotem przed obiadem"),
                kryt("R.1.7", "Dzień 2: obiad w godzinach 13:00–15:00, a po nim rejs po jeziorze Niegocin trwający 1,5 h o godzinie zgodnej z rozkładem (15:00 lub 17:30), z uwzględnieniem dojścia do przystani"),
                kryt("R.1.8", "Dzień 2: ognisko z pieczeniem kiełbasek zamiast kolacji, trwające 2 h, w godzinach 18:00–22:00, niekolidujące z rejsem"),
                kryt("R.1.9", "Dzień 3: śniadanie w godzinach 7:00–9:00 z wydaniem suchego prowiantu oraz wykwaterowanie do godziny 10:00"),
                kryt("R.1.10", "Dzień 3: 2-godzinny spacer po Giżycku z pilotem (m.in. most obrotowy na Kanale Łuczańskim) po wykwaterowaniu, a następnie wyjazd do Łomży i przyjazd ok. 2 h później pod budynek szkoły"),
                kryt("R.1.11", "Program nie zawiera dodatkowych atrakcji, a punkty programu są ułożone w logicznej kolejności, bez nakładania się godzin"),
            ),
            rezultat("R2", "Kalkulacja ceny wycieczki szkolnej",
                kryt("R.2.1", f"Noclegi uczniów: pokój wieloosobowy, 24 osoby, 70,00 zł, 2 noclegi, {zl(nocl_u)} zł"),
                kryt("R.2.2", f"Noclegi opiekunów i pilota: pokój jednoosobowy, 3 osoby, 120,00 zł, 2 noclegi, {zl(nocl_o)} zł"),
                kryt("R.2.3", f"Razem wartość noclegów: {zl(nocl)} zł", KONSEKWENCJA),
                kryt("R.2.4", f"Śniadania: 2 × 25,00 zł × 27 osób = {zl(sn)} zł oraz obiady: 2 × 35,00 zł × 27 osób = {zl(ob)} zł"),
                kryt("R.2.5", f"Kolacja: 1 (tylko pierwszego dnia, drugiego dnia ognisko) × 28,00 zł × 27 osób = {zl(ko)} zł oraz suchy prowiant: 1 × 18,00 zł × 27 osób = {zl(sp)} zł"),
                kryt("R.2.6", f"Razem wartość wyżywienia: {zl(wyz)} zł", KONSEKWENCJA),
                kryt("R.2.7", f"Transport: autokar 35-miejscowy, {km} km, 4,00 zł/km, {zl(trans)} zł"),
                kryt("R.2.8", f"Twierdza Boyen: 24 bilety ulgowe × 15,00 zł = {zl(tb_u)} zł, 3 bilety normalne × 20,00 zł = {zl(tb_n)} zł, przewodnik {zl(tb_p)} zł"),
                kryt("R.2.9", f"Wilczy Szaniec: 24 bilety ulgowe × 20,00 zł = {zl(ws_u)} zł, 3 bilety normalne × 30,00 zł = {zl(ws_n)} zł, przewodnik {zl(ws_p)} zł"),
                kryt("R.2.10", f"Rejs po jeziorze Niegocin: 24 bilety ulgowe × 30,00 zł = {zl(rej_u)} zł oraz 1 bilet normalny × 45,00 zł = {zl(rej_n)} zł (2 bilety bezpłatne)"),
                kryt("R.2.11", f"Razem wartość biletów i usług przewodnickich: {zl(bil)} zł", KONSEKWENCJA),
                kryt("R.2.12", f"Ognisko: 27 osób × 25,00 zł = {zl(og_os)} zł oraz przygotowanie miejsca {zl(og_m)} zł; razem {zl(og)} zł"),
                kryt("R.2.13", f"Ubezpieczenie: pakiet „Junior” 3 dni × 4,00 zł × 24 osoby = {zl(ub_j)} zł oraz pakiet „Standard” 3 dni × 6,00 zł × 3 osoby = {zl(ub_s)} zł; razem {zl(ub)} zł"),
                kryt("R.2.14", f"Usługa pilota: 350,00 zł × 3 dni = {zl(pil)} zł"),
                kryt("R.2.15", f"Suma kosztów świadczeń: {zl(suma)} zł", KONSEKWENCJA),
                kryt("R.2.16", f"Marża (15%): {zl(marza)} zł oraz VAT (23% od marży): {zl(vat)} zł", KONSEKWENCJA),
                kryt("R.2.17", f"Cena całkowita imprezy: {zl(cena)} zł", KONSEKWENCJA),
                kryt("R.2.18", f"Cena za jednego ucznia po zaokrągleniu w górę do pełnych złotych: {zl(cena_ucz)} zł", KONSEKWENCJA),
            ),
            rezultat("R3", "Zamówienie usługi przewozowej",
                kryt("R.3.1", "Dane zamawiającego: Biuro Podróży Narew Travel, ul. Długa 12, 18-400 Łomża, tel. +48 86 215 33 10, biuro@narewtravel.pl"),
                kryt("R.3.2", "Przewoźnik: Przewozy Autokarowe Bóbr-Trans, ul. Szosa Zambrowska 40, 18-400 Łomża"),
                kryt("R.3.3", "Termin usługi: 12–14.05.2027 oraz liczba pasażerów: 27"),
                kryt("R.3.4", "Zaznaczono autokar 35-miejscowy"),
                kryt("R.3.5", "Przejazd 12.05.2027, godz. 8:00: Łomża, ul. Polna 8 (SP nr 3) – Giżycko, Ośrodek Mazurska Przystań, 110 km"),
                kryt("R.3.6", "Przejazd 13.05.2027: Giżycko (ośrodek) – Gierłoż (Wilczy Szaniec), 30 km, z godziną odjazdu zgodną z programem"),
                kryt("R.3.7", "Przejazd 13.05.2027: Gierłoż – Giżycko (ośrodek), 30 km, z godziną odjazdu zgodną z programem"),
                kryt("R.3.8", "Przejazd 14.05.2027: Giżycko (ośrodek) – Łomża, ul. Polna 8, 110 km, z godziną odjazdu zgodną z programem"),
                kryt("R.3.9", f"Łączna liczba km: {km} oraz należność {zl(trans)} zł", KONSEKWENCJA),
                kryt("R.3.10", "Osoba sporządzająca: Karolina Las; miejscowość i data: Łomża, 15.03.2027"),
            ),
            rezultat("R4", "Rezerwacja rejsu statkiem",
                kryt("R.4.1", "Dane rezerwującego: Biuro Podróży Narew Travel, ul. Długa 12, 18-400 Łomża, tel. +48 86 215 33 10"),
                kryt("R.4.2", "Zaznaczono rejs po jeziorze Niegocin (1,5 h)"),
                kryt("R.4.3", "Data rejsu: 13.05.2027"),
                kryt("R.4.4", "Godzina rejsu zgodna z rozkładem i z programem (15:00 lub 17:30)"),
                kryt("R.4.5", "Bilety ulgowe: 24"),
                kryt("R.4.6", "Bilety bezpłatne: 2 oraz bilety normalne: 1"),
                kryt("R.4.7", "Zaznaczono sposób zapłaty: przelew"),
                kryt("R.4.8", "Termin zapłaty: do 6.05.2027 (7 dni przed rejsem)"),
                kryt("R.4.9", "Osoba rezerwująca: Karolina Las"),
            ),
            rezultat("R5", "Informacja o wycieczce dla rodziców uczniów",
                kryt("R.5.1", "Cel i termin: wycieczka do Giżycka (Mazury), 12–14.05.2027"),
                kryt("R.5.2", "Zbiórka: 12.05.2027 o 7:30 przed Szkołą Podstawową nr 3, ul. Polna 8 w Łomży"),
                kryt("R.5.3", "Powrót: 14.05.2027 pod budynek szkoły, o godzinie zgodnej z programem (ok. 14:00)"),
                kryt("R.5.4", "Zakwaterowanie: Ośrodek Wypoczynkowy Mazurska Przystań, ul. Moniuszki 22, 11-500 Giżycko"),
                kryt("R.5.5", "Świadczenia: przejazd autokarem, 2 noclegi, wyżywienie (2 śniadania, 2 obiady, kolacja, ognisko, suchy prowiant), bilety wstępu i przewodnicy (Twierdza Boyen, Wilczy Szaniec), rejs statkiem, ubezpieczenie NNW, opieka pilota – wymienione co najmniej 6 z 7"),
                kryt("R.5.6", "Cena za jednego ucznia zgodna z kalkulacją", KONSEKWENCJA),
                kryt("R.5.7", "Termin i sposób wpłaty: do 20.04.2027, przelewem na rachunek biura nr 45 1240 1037 0000 0000 2233 4455"),
                kryt("R.5.8", "Co zabrać: ważną legitymację szkolną (uprawnia do biletów ulgowych)"),
                kryt("R.5.9", "Co zabrać: strój i obuwie sportowe na zajęcia na boisku"),
                kryt("R.5.10", "Kontakt z pilotem: Marek Wiatr, tel. +48 600 412 733"),
            ),
        ],
    }
    return zad, klucz
