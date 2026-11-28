/* Egzamin HGT – edytor arkusza (program nauczyciela).
   Arkusz = zadanie.json + klucz.json (format: docs/FORMAT_PAKIETU.md). Formularze dla kolejnych elementów, podgląd na żywo,
   walidacja, zapis w programie (z PDF arkusza i klucza) oraz eksport pakietu nauczyciela i pakietu ucznia. */
(function () {
  'use strict';
  var esc = HGT.esc;
  var A = function () { return window.HGTApp; };
  var ED = null;                       // {z, k, sel: {t:'dane'|'mat'|'rez', i, tab:'druk'|'kryt'}, brudny, zapisany}
  var SZKIC = 'hgt-edytor-szkic';
  var KWALIFIKACJE = {
    'HGT.07': 'Przygotowanie imprez i usług turystycznych',
    'HGT.08': 'Obsługa klienta oraz rozliczanie imprez i usług turystycznych'
  };
  var INSTRUKCJA = [
    'Sprawdź, czy arkusz egzaminacyjny jest kompletny (treść zadania, materiały źródłowe, druki).',
    'Zapoznaj się z treścią zadania i materiałami.',
    'Wykonaj zadanie samodzielnie. Wartości obliczaj sam – aplikacja niczego nie podlicza.',
    'Wszystkie dokumenty sporządź w języku polskim.',
    'Odpowiedzi zapisują się automatycznie. Po zakończeniu pracy naciśnij „Zakończ egzamin”.'
  ];

  // ---------------- pomocnicze: zapis wierszowy „a | b | c” ----------------
  function linie(t) { return String(t || '').split('\n').map(function (x) { return x.trim(); }).filter(Boolean); }
  function rury(l) { return l.split('|').map(function (x) { return x.trim(); }); }
  function naLinie(arr, f) { return (arr || []).map(f || function (x) { return x; }).join('\n'); }
  function slug(t) {
    return String(t || '').toLowerCase().replace(/ł/g, 'l').normalize('NFD').replace(/[̀-ͯ]/g, '')
      .replace(/[^a-z0-9]+/g, '_').replace(/^_+|_+$/g, '').slice(0, 30) || 'pole';
  }
  function kopia(o) { return JSON.parse(JSON.stringify(o)); }

  function nowy() {
    return {
      z: {
        id: 'hgt07-p99-nowy', numer: 'P99', tytul: 'Nowy arkusz', kwalifikacja: 'HGT.07', nazwa_kwalifikacji: KWALIFIKACJE['HGT.07'],
        czas_min: 180, instrukcja: INSTRUKCJA.slice(), polecenie: 'Korzystając z …, sporządź:',
        rezultaty: [{ id: 'R1', nazwa: 'pierwszy dokument' }],
        uwagi_polecenia: ['Druki niezbędne do sporządzenia dokumentów znajdują się w arkuszu egzaminacyjnym.', 'Wszystkie dokumenty należy sporządzić w języku polskim.'],
        materialy: [{ tytul: 'Materiał 1', nowa_strona: true, bloki: [{ typ: 'p', tekst: 'Treść materiału.' }] }],
        druki: [{ id: 'R1', tytul: 'Pierwszy dokument', elementy: [{ typ: 'pola', id: 'dane', pola: [{ id: 'nazwa', etykieta: 'Nazwa', wiersze: 1 }] }] }]
      },
      k: { zadanie: 'hgt07-p99-nowy', prog_procent: 75, rezultaty: [{ id: 'R1', nazwa: 'Pierwszy dokument', kryteria: [{ id: 'R.1.1', opis: 'Opis kryterium', pola: ['R1.dane.nazwa'] }] }] }
    };
  }

  // ---------------- otwarcie ----------------
  function otworz(z, k) {
    if (!z) {
      var sz = null; try { sz = JSON.parse(localStorage.getItem(SZKIC) || 'null'); } catch (e) { /* brak */ }
      if (sz && sz.z && confirm('Znaleziono niezapisany szkic arkusza „' + (sz.z.tytul || '') + '”. Otworzyć go?')) { z = sz.z; k = sz.k; }
      else { var n = nowy(); z = n.z; k = n.k; }
    }
    k = k || { zadanie: z.id, prog_procent: 75, rezultaty: [] };
    z.rezultaty.forEach(function (r, i) {             // klucz zawsze ma rezultaty zgodne z arkuszem
      if (!k.rezultaty[i]) k.rezultaty[i] = { id: r.id, nazwa: (z.druki[i] || {}).tytul || r.nazwa, kryteria: [] };
    });
    ED = { z: kopia(z), k: kopia(k), sel: { t: 'dane', i: 0, tab: 'druk' }, brudny: false, zapisany: false };
    rysuj();
  }

  function zmiana() {
    ED.brudny = true; ED.zapisany = false;
    try { localStorage.setItem(SZKIC, JSON.stringify({ z: ED.z, k: ED.k })); } catch (e) { /* brak */ }
    podgladOpozn(); rysujWalidacje();
  }

  // ---------------- układ ----------------
  function rysuj() {
    var $app = document.getElementById('app');
    $app.innerHTML = '<div class="egzamin"><div class="top"><button class="btn small" data-ed="wroc">← Prace</button>' +
      '<div class="tytul">Edytor arkusza · <span id="ed-tytul"></span></div>' +
      '<button class="btn small" data-ed="nowy">Nowy</button><button class="btn small" data-ed="wczytaj">Wczytaj pakiet (.zip)</button>' +
      '<button class="btn small primary" data-ed="zapisz">Zapisz w programie</button>' +
      '<button class="btn small" data-ed="eks-n">Pakiet nauczyciela (.zip)</button><button class="btn small" data-ed="eks-u">Pakiet ucznia (.zip)</button>' +
      '<button class="btn small" data-ed="eks-d" title="Pakiet egzaminacyjny bez materiałów – treść i materiały zdający ma na papierze">Tylko druki (.zip)</button>' +
      '<input type="file" accept=".zip" id="ed-plik" hidden></div>' +
      '<div class="ed-uklad"><nav class="ed-nav" id="ed-nav"></nav><div class="ed-form przewijak" id="ed-form"></div>' +
      '<div class="ed-podglad przewijak" id="ed-podglad"></div></div></div>';
    $app.querySelectorAll('[data-ed]').forEach(function (b) { b.onclick = function () { akcja(b.getAttribute('data-ed')); }; });
    var pl = document.getElementById('ed-plik');
    pl.onchange = function () { if (pl.files[0]) wczytajZip(pl.files[0]); pl.value = ''; };
    rysujNav(); rysujForm(); podglad(); rysujWalidacje();
  }

  function rysujNav() {
    var z = ED.z, s = ED.sel;
    document.getElementById('ed-tytul').textContent = z.kwalifikacja + '-' + z.numer + ' · ' + z.tytul;
    var h = '<button class="' + (s.t === 'dane' ? 'on' : '') + '" data-n="dane|0">Dane arkusza i polecenie</button>' +
      '<div class="ed-nagl">Materiały <button class="btn small" data-dodaj="mat" title="Dodaj materiał">+</button></div>';
    z.materialy.forEach(function (m, i) {
      h += '<button class="' + (s.t === 'mat' && s.i === i ? 'on' : '') + '" data-n="mat|' + i + '">' + esc((i + 1) + '. ' + m.tytul) + '</button>';
    });
    h += '<div class="ed-nagl">Rezultaty (druki i kryteria) <button class="btn small" data-dodaj="rez" title="Dodaj rezultat">+</button></div>';
    z.druki.forEach(function (d, i) {
      var nk = (ED.k.rezultaty[i] || { kryteria: [] }).kryteria.length;
      h += '<button class="' + (s.t === 'rez' && s.i === i ? 'on' : '') + '" data-n="rez|' + i + '">' + esc(d.id.replace('R', 'R.') + ' ' + d.tytul) +
        ' <small>(' + nk + ' kr.)</small></button>';
    });
    h += '<div class="ed-nagl">Sprawdzenie</div><div id="ed-walidacja" class="ed-walidacja"></div>';
    var nav = document.getElementById('ed-nav');
    nav.innerHTML = h;
    nav.querySelectorAll('[data-n]').forEach(function (b) {
      b.onclick = function () { var a = b.getAttribute('data-n').split('|'); ED.sel = { t: a[0], i: +a[1], tab: ED.sel.tab }; rysujNav(); rysujForm(); podglad(); rysujWalidacje(); };
    });
    nav.querySelectorAll('[data-dodaj]').forEach(function (b) {
      b.onclick = function () {
        if (b.getAttribute('data-dodaj') === 'mat') {
          ED.z.materialy.push({ tytul: 'Nowy materiał', nowa_strona: true, bloki: [{ typ: 'p', tekst: '' }] });
          ED.sel = { t: 'mat', i: ED.z.materialy.length - 1 };
        } else {
          var n = ED.z.druki.length + 1, id = 'R' + n;
          ED.z.rezultaty.push({ id: id, nazwa: 'nowy dokument' });
          ED.z.druki.push({ id: id, tytul: 'Nowy dokument', elementy: [{ typ: 'pola', id: 'dane', pola: [{ id: 'pole1', etykieta: 'Pole', wiersze: 1 }] }] });
          ED.k.rezultaty.push({ id: id, nazwa: 'Nowy dokument', kryteria: [] });
          ED.sel = { t: 'rez', i: n - 1, tab: 'druk' };
        }
        zmiana(); rysujNav(); rysujForm(); podglad();
      };
    });
  }

  // ---------------- formularze ----------------
  function f(et, nazwa, wart, opc) {
    opc = opc || {};
    var pole = opc.wiersze ? '<textarea data-f="' + nazwa + '" rows="' + opc.wiersze + '">' + esc(wart == null ? '' : wart) + '</textarea>'
      : opc.select ? '<select data-f="' + nazwa + '">' + opc.select.map(function (o) {
        return '<option value="' + esc(o[0]) + '"' + (String(o[0]) === String(wart) ? ' selected' : '') + '>' + esc(o[1]) + '</option>'; }).join('') + '</select>'
      : opc.check ? '<input type="checkbox" data-f="' + nazwa + '"' + (wart ? ' checked' : '') + '>'
      : '<input data-f="' + nazwa + '" value="' + esc(wart == null ? '' : wart) + '"' + (opc.num ? ' type="number" min="1"' : '') + '>';
    return '<label class="ed-pole' + (opc.check ? ' chk' : '') + '"><span>' + et + (opc.pomoc ? ' <i>' + opc.pomoc + '</i>' : '') + '</span>' + pole + '</label>';
  }
  function zbierz(el) {
    var o = {};
    el.querySelectorAll('[data-f]').forEach(function (x) { o[x.getAttribute('data-f')] = x.type === 'checkbox' ? x.checked : x.value; });
    return o;
  }
  function narzedzia(i, n) {
    return '<span class="ed-narz"><button class="btn small" data-ruch="-1" ' + (i === 0 ? 'disabled' : '') + ' title="W górę">↑</button>' +
      '<button class="btn small" data-ruch="1" ' + (i === n - 1 ? 'disabled' : '') + ' title="W dół">↓</button>' +
      '<button class="btn small danger" data-usun title="Usuń">✕</button></span>';
  }
  function przesun(arr, i, d) { var j = i + d; if (j < 0 || j >= arr.length) return; var t = arr[i]; arr[i] = arr[j]; arr[j] = t; }

  function rysujForm() {
    var el = document.getElementById('ed-form'), s = ED.sel;
    if (s.t === 'dane') el.innerHTML = formDane();
    else if (s.t === 'mat') el.innerHTML = formMaterial(ED.z.materialy[s.i], s.i);
    else el.innerHTML = formRezultat(s.i);
    podepnijForm(el);
  }

  function formDane() {
    var z = ED.z;
    var kw = Object.keys(KWALIFIKACJE).map(function (k) { return [k, k]; }).concat([['inna', 'inna…']]);
    return '<h2>Dane arkusza</h2><div class="ed-karta" data-blok="dane">' +
      f('Identyfikator zadania', 'id', z.id, { pomoc: 'małe litery, cyfry i „-”, np. hgt08-p04-gdansk; musi być unikalny' }) +
      '<div class="ed-2">' + f('Numer zadania', 'numer', z.numer) + f('Czas [min]', 'czas_min', z.czas_min, { num: true }) + '</div>' +
      f('Tytuł zadania', 'tytul', z.tytul) +
      '<div class="ed-2">' + f('Kwalifikacja', 'kwal_wybor', KWALIFIKACJE[z.kwalifikacja] ? z.kwalifikacja : 'inna', { select: kw }) +
      f('Symbol (gdy „inna”)', 'kwalifikacja', z.kwalifikacja) + '</div>' +
      f('Nazwa kwalifikacji', 'nazwa_kwalifikacji', z.nazwa_kwalifikacji) +
      f('Polecenie (wstęp)', 'polecenie', z.polecenie, { wiersze: 4, pomoc: 'lista rezultatów dopisze się automatycznie z nazw rezultatów' }) +
      f('Uwagi pod poleceniem', 'uwagi_polecenia', naLinie(z.uwagi_polecenia), { wiersze: 3, pomoc: 'jedna uwaga w wierszu' }) +
      f('Instrukcja dla zdającego (strona tytułowa)', 'instrukcja', naLinie(z.instrukcja), { wiersze: 5, pomoc: 'jeden punkt w wierszu' }) +
      f('Próg zaliczenia [%]', 'prog_procent', ED.k.prog_procent, { num: true }) + '</div>';
  }

  var BLOKI = [['p', 'akapit'], ['h3', 'śródtytuł'], ['ul', 'lista punktowana'], ['tabela', 'tabela'], ['dwukol', 'dwie kolumny (nadawca / adresat)'], ['uwaga', 'ramka – uwaga']];
  function formMaterial(m, mi) {
    var h = '<h2>Materiał ' + (mi + 1) + narzedzia(mi, ED.z.materialy.length).replace('<span class="ed-narz">', '<span class="ed-narz" data-mat-narz>') + '</h2>' +
      '<div class="ed-karta" data-blok="mat">' + f('Tytuł materiału', 'tytul', m.tytul) +
      '<div class="ed-2">' + f('Język obcy', 'jezyk', m.jezyk || '', { select: [['', 'polski'], ['en', 'angielski'], ['de', 'niemiecki'], ['es', 'hiszpański'], ['fr', 'francuski']] }) +
      f('Od nowej strony (PDF)', 'nowa_strona', m.nowa_strona !== false, { check: true }) + '</div></div>';
    m.bloki.forEach(function (b, i) {
      h += '<div class="ed-karta" data-bl="' + i + '"><div class="ed-kn"><b>' + esc((BLOKI.find(function (x) { return x[0] === b.typ; }) || [0, b.typ])[1]) + '</b>' +
        narzedzia(i, m.bloki.length) + '</div>' + formBlok(b) + '</div>';
    });
    h += '<div class="ed-dodaj">Dodaj blok: ' + BLOKI.map(function (b) { return '<button class="btn small" data-nowy-blok="' + b[0] + '">' + b[1] + '</button>'; }).join('') + '</div>';
    return h;
  }
  function formBlok(b) {
    switch (b.typ) {
      case 'p': return f('Tekst', 'tekst', b.tekst, { wiersze: 4, pomoc: '**pogrubienie**, &lt;br&gt; – nowa linia' }) +
        f('Wyrównanie', 'klasa', b.klasa || '', { select: [['', 'zwykły akapit'], ['podpis', 'do prawej (podpis)']] });
      case 'h3': case 'uwaga': return f('Tekst', 'tekst', b.tekst, { wiersze: b.typ === 'uwaga' ? 3 : 1 });
      case 'ul': return f('Pozycje', 'pozycje', naLinie(b.pozycje), { wiersze: 6, pomoc: 'jedna pozycja w wierszu' });
      case 'tabela': return f('Tytuł tabeli', 'tytul', b.tytul || '') + f('Nagłówki', 'naglowki', (b.naglowki || []).join(' | '), { pomoc: 'oddzielone znakiem |' }) +
        f('Wiersze', 'wiersze', naLinie(b.wiersze, function (w) { return w.join(' | '); }), { wiersze: 6, pomoc: 'jeden wiersz tabeli w wierszu, komórki oddzielone |' });
      case 'dwukol': return '<div class="ed-2">' + f('Lewa kolumna', 'lewa', naLinie(b.lewa), { wiersze: 5 }) + f('Prawa kolumna', 'prawa', naLinie(b.prawa), { wiersze: 5 }) + '</div>';
      default: return '';
    }
  }
  function zBlok(typ, o) {
    switch (typ) {
      case 'p': var p = { typ: 'p', tekst: o.tekst }; if (o.klasa) p.klasa = o.klasa; return p;
      case 'h3': case 'uwaga': return { typ: typ, tekst: o.tekst };
      case 'ul': return { typ: 'ul', pozycje: linie(o.pozycje) };
      case 'tabela': var t = { typ: 'tabela', naglowki: rury(o.naglowki || ''), wiersze: linie(o.wiersze).map(rury) }; if (o.tytul) t.tytul = o.tytul; return t;
      case 'dwukol': return { typ: 'dwukol', lewa: String(o.lewa || '').split('\n'), prawa: String(o.prawa || '').split('\n') };
    }
  }

  var ELEMENTY = [['pola', 'pola formularza (etykieta – wartość)'], ['tabela', 'tabela'], ['luki', 'dokument z lukami (umowa, pismo)'],
    ['program', 'program szczegółowy (godziny)'], ['ramowy', 'program ramowy (dni)'], ['tekst', 'objaśnienie (tekst)']];
  function formRezultat(i) {
    var d = ED.z.druki[i], r = ED.z.rezultaty[i], kr = ED.k.rezultaty[i], tab = ED.sel.tab || 'druk';
    var h = '<h2>' + esc(d.id.replace('R', 'R.')) + narzedzia(i, ED.z.druki.length).replace('<span class="ed-narz">', '<span class="ed-narz" data-rez-narz>') + '</h2>' +
      '<div class="ed-karta" data-blok="rez">' + f('Nazwa rezultatu w poleceniu', 'nazwa', r.nazwa, { pomoc: 'np. „kalkulację ceny imprezy” (biernik)' }) +
      f('Tytuł druku', 'tytul', d.tytul) + '</div>' +
      '<div class="ed-zakl"><button class="' + (tab === 'druk' ? 'on' : '') + '" data-tab="druk">Druk – elementy (' + d.elementy.length + ')</button>' +
      '<button class="' + (tab === 'kryt' ? 'on' : '') + '" data-tab="kryt">Kryteria oceniania (' + kr.kryteria.length + ')</button></div>';
    if (tab === 'druk') {
      d.elementy.forEach(function (e, j) {
        h += '<div class="ed-karta" data-el="' + j + '"><div class="ed-kn"><b>' + esc((ELEMENTY.find(function (x) { return x[0] === e.typ; }) || [0, e.typ])[1]) + '</b>' +
          narzedzia(j, d.elementy.length) + '</div>' + formElement(e) + '</div>';
      });
      h += '<div class="ed-dodaj">Dodaj element: ' + ELEMENTY.map(function (e) { return '<button class="btn small" data-nowy-el="' + e[0] + '">' + e[1] + '</button>'; }).join('') + '</div>';
    } else {
      h += '<p class="info">Za każde kryterium 1 pkt. „Pola” – których pól dotyczy kryterium (czerwone zaznaczenie przy 0 pkt). ' +
        'Wzorce oddzielaj przecinkami: <code>R2.noclegi.#</code> – wiersze tabeli, <code>R2.noclegi.razem</code>, <code>R3.dane</code> – cały element.</p>';
      kr.kryteria.forEach(function (c, j) {
        h += '<div class="ed-karta" data-kr="' + j + '"><div class="ed-kn"><b>' + esc(c.id) + '</b>' + narzedzia(j, kr.kryteria.length) + '</div>' +
          f('Opis kryterium (wartość oczekiwana)', 'opis', c.opis, { wiersze: 2 }) +
          f('Uwaga dla oceniającego', 'uwaga', c.uwaga || '', { pomoc: 'np. zasada konsekwencji, dopuszczalne zapisy' }) +
          '<div class="ed-pola-wiersz">' + f('Pola', 'pola', (c.pola || []).join(', ')) + '<button class="btn small" data-wybierz-pola>Wybierz…</button></div></div>';
      });
      h += '<div class="ed-dodaj"><button class="btn small" data-nowe-kr>Dodaj kryterium</button>' +
        '<button class="btn small" data-konsekw>Wstaw zasadę konsekwencji do zaznaczonego</button></div>' +
        f('Uwagi do rezultatu (pod tabelą kryteriów w kluczu)', 'r_uwagi', kr.uwagi || '', { wiersze: 2 });
    }
    return h;
  }

  function formElement(e) {
    switch (e.typ) {
      case 'pola': return '<div class="ed-2">' + f('Id elementu', 'id', e.id) + f('Tytuł (opcjonalnie)', 'tytul', e.tytul || '') + '</div>' +
        f('Pola', 'pola', naLinie(e.pola, function (p) { return p.id + ' | ' + p.etykieta + (p.wiersze > 1 ? ' | ' + p.wiersze : ''); }),
          { wiersze: 6, pomoc: 'w wierszu: id | etykieta | liczba wierszy (opcjonalnie); id może zostać puste – utworzy się z etykiety' });
      case 'tabela': return '<div class="ed-2">' + f('Id elementu', 'id', e.id) + f('Tytuł (opcjonalnie)', 'tytul', e.tytul || '') + '</div>' +
        f('Kolumny', 'kolumny', naLinie(e.kolumny, function (c) { return c.id + ' | ' + c.naglowek + (c.typ === 'x' ? ' | x' : ''); }),
          { wiersze: 5, pomoc: 'w wierszu: id | nagłówek | x (kolumna do zaznaczania X)' }) +
        '<div class="ed-2">' + f('Liczba wolnych wierszy', 'wiersze', e.stale ? '' : e.wiersze, { num: true }) +
        f('Wiersze stałe (zamiast wolnych)', 'stale', naLinie(e.stale), { wiersze: 4, pomoc: 'etykiety 1. kolumny, jedna w wierszu' }) + '</div>' +
        f('Pola „razem” pod tabelą', 'razem', naLinie(e.razem, function (r) { return r.id + ' | ' + r.etykieta; }), { wiersze: 2, pomoc: 'w wierszu: id | etykieta' });
      case 'luki': return '<div class="ed-2">' + f('Id elementu', 'id', e.id) + f('Tytuł nad dokumentem (opcjonalnie)', 'tytul', e.tytul || '') + '</div>' +
        f('Treść dokumentu', 'akapity', naLinie(e.akapity), { wiersze: 12, pomoc: 'akapit w wierszu; pole: {{id:szerokość}} lub {{id:szerokość:wiersze}}; ' +
          '## tytuł, § nagłówek paragrafu, &gt;&gt; do prawej' }) +
        f('Nazwy pól (do pliku odpowiedzi)', 'etykiety', Object.keys(e.etykiety || {}).map(function (k) { return k + ' | ' + e.etykiety[k]; }).join('\n'),
          { wiersze: 4, pomoc: 'w wierszu: id | nazwa' });
      case 'program': return '<div class="ed-2">' + f('Liczba dni', 'dni', e.dni, { num: true }) + f('Wierszy na dzień', 'wiersze', e.wiersze, { num: true }) + '</div>';
      case 'ramowy': return '<div class="ed-2">' + f('Liczba dni', 'dni', e.dni, { num: true }) + f('Wierszy w polu dnia', 'wiersze', e.wiersze, { num: true }) + '</div>' +
        f('Daty dni (opcjonalnie)', 'daty', naLinie(e.daty), { wiersze: 4, pomoc: 'jedna data w wierszu; bez dat – zdający wpisuje datę' });
      case 'tekst': return f('Tekst', 'tekst', e.tekst, { wiersze: 3 });
    }
    return '';
  }
  function zElement(typ, o, stary) {
    switch (typ) {
      case 'pola':
        var e = { typ: 'pola', id: o.id || 'dane', pola: linie(o.pola).map(function (l) {
          var a = rury(l); return { id: a[0] || slug(a[1]), etykieta: a[1] || a[0], wiersze: Math.max(1, +a[2] || 1) }; }) };
        if (o.tytul) e.tytul = o.tytul; return e;
      case 'tabela':
        var t = { typ: 'tabela', id: o.id || 'tabela', kolumny: linie(o.kolumny).map(function (l) {
          var a = rury(l); return { id: a[0] || slug(a[1]), naglowek: a[1] || a[0], typ: (a[2] || '').toLowerCase() === 'x' ? 'x' : 'tekst' }; }) };
        var st = linie(o.stale);
        if (st.length) t.stale = st; else t.wiersze = Math.max(1, +o.wiersze || 3);
        var rz = linie(o.razem).map(function (l) { var a = rury(l); return { id: a[0] || slug(a[1]), etykieta: a[1] || a[0] }; });
        if (rz.length) t.razem = rz;
        if (o.tytul) t.tytul = o.tytul; return t;
      case 'luki':
        var et = {}; linie(o.etykiety).forEach(function (l) { var a = rury(l); if (a[0]) et[a[0]] = a[1] || a[0]; });
        var lk = { typ: 'luki', id: o.id || 'dokument', akapity: linie(o.akapity) };
        if (o.tytul) lk.tytul = o.tytul; if (Object.keys(et).length) lk.etykiety = et; return lk;
      case 'program': return { typ: 'program', id: 'program', dni: Math.max(1, +o.dni || 1), wiersze: Math.max(1, +o.wiersze || 14) };
      case 'ramowy':
        var r = { typ: 'ramowy', id: 'ramowy', dni: Math.max(1, +o.dni || 1), wiersze: Math.max(2, +o.wiersze || 6) };
        var dt = linie(o.daty); if (dt.length) r.daty = dt; return r;
      case 'tekst': return { typ: 'tekst', id: stary.id || 'tekst', tekst: o.tekst };
    }
  }
  var NOWE_EL = {
    pola: { typ: 'pola', id: 'dane', pola: [{ id: 'pole1', etykieta: 'Pole', wiersze: 1 }] },
    tabela: { typ: 'tabela', id: 'tabela', kolumny: [{ id: 'nazwa', naglowek: 'Nazwa', typ: 'tekst' }, { id: 'wartosc', naglowek: 'Wartość [zł]', typ: 'tekst' }], wiersze: 3 },
    luki: { typ: 'luki', id: 'dokument', akapity: ['##TYTUŁ DOKUMENTU', '>>{{miejsce:14}}, {{data:12}}', 'Treść z polem {{pole1:20}}.'] },
    program: { typ: 'program', id: 'program', dni: 2, wiersze: 14 },
    ramowy: { typ: 'ramowy', id: 'ramowy', dni: 3, wiersze: 6 },
    tekst: { typ: 'tekst', id: 'tekst', tekst: 'Objaśnienie.' }
  };

  function unikalneId(elementy, baza) {
    var ids = elementy.map(function (e) { return e.id; }), id = baza, n = 2;
    while (ids.indexOf(id) >= 0) id = baza + n++;
    return id;
  }
  function numerujKryteria(i) {
    var kr = ED.k.rezultaty[i], nr = ED.z.druki[i].id.replace(/\D/g, '') || (i + 1);
    kr.id = ED.z.druki[i].id;
    kr.kryteria.forEach(function (c, j) { c.id = 'R.' + nr + '.' + (j + 1); });
  }

  function podepnijForm(el) {
    var s = ED.sel;
    el.oninput = el.onchange = function (ev) {
      var t = ev.target; if (!t.getAttribute || !t.getAttribute('data-f')) return;
      var karta = t.closest('.ed-karta'); if (!karta) { if (t.getAttribute('data-f') === 'r_uwagi') { ED.k.rezultaty[s.i].uwagi = t.value || undefined; zmiana(); } return; }
      var o = zbierz(karta);
      if (karta.getAttribute('data-blok') === 'dane') {
        var z = ED.z;
        z.id = o.id.trim(); z.numer = o.numer; z.czas_min = +o.czas_min || 180; z.tytul = o.tytul; z.polecenie = o.polecenie;
        if (o.kwal_wybor !== 'inna') {
          if (z.kwalifikacja !== o.kwal_wybor) { z.kwalifikacja = o.kwal_wybor; z.nazwa_kwalifikacji = KWALIFIKACJE[o.kwal_wybor];
            karta.querySelector('[data-f="kwalifikacja"]').value = z.kwalifikacja; karta.querySelector('[data-f="nazwa_kwalifikacji"]').value = z.nazwa_kwalifikacji; }
          else z.nazwa_kwalifikacji = o.nazwa_kwalifikacji;
        } else { z.kwalifikacja = o.kwalifikacja; z.nazwa_kwalifikacji = o.nazwa_kwalifikacji; }
        z.uwagi_polecenia = linie(o.uwagi_polecenia); z.instrukcja = linie(o.instrukcja);
        ED.k.prog_procent = +o.prog_procent || 75; ED.k.zadanie = z.id;
        document.getElementById('ed-tytul').textContent = z.kwalifikacja + '-' + z.numer + ' · ' + z.tytul;
      } else if (karta.getAttribute('data-blok') === 'mat') {
        var m = ED.z.materialy[s.i]; m.tytul = o.tytul; m.nowa_strona = o.nowa_strona; if (o.jezyk) m.jezyk = o.jezyk; else delete m.jezyk;
        var nb = document.querySelector('#ed-nav [data-n="mat|' + s.i + '"]'); if (nb) nb.textContent = (s.i + 1) + '. ' + m.tytul;
      } else if (karta.hasAttribute('data-bl')) {
        var bi = +karta.getAttribute('data-bl'), mb = ED.z.materialy[s.i].bloki;
        mb[bi] = zBlok(mb[bi].typ, o);
      } else if (karta.getAttribute('data-blok') === 'rez') {
        ED.z.rezultaty[s.i].nazwa = o.nazwa; ED.z.druki[s.i].tytul = o.tytul; ED.k.rezultaty[s.i].nazwa = o.tytul;
      } else if (karta.hasAttribute('data-el')) {
        var ei = +karta.getAttribute('data-el'), els = ED.z.druki[s.i].elementy;
        els[ei] = zElement(els[ei].typ, o, els[ei]);
      } else if (karta.hasAttribute('data-kr')) {
        var c = ED.k.rezultaty[s.i].kryteria[+karta.getAttribute('data-kr')];
        c.opis = o.opis; if (o.uwaga) c.uwaga = o.uwaga; else delete c.uwaga;
        var pw = String(o.pola || '').split(',').map(function (x) { return x.trim(); }).filter(Boolean);
        if (pw.length) c.pola = pw; else delete c.pola;
        ED.krAktywne = c;
      }
      zmiana();
    };
    el.onfocusin = function (ev) {
      var karta = ev.target.closest && ev.target.closest('[data-kr]');
      if (karta) { ED.krAktywne = ED.k.rezultaty[s.i].kryteria[+karta.getAttribute('data-kr')]; podglad(); }
    };
    el.onclick = function (ev) {
      var b = ev.target.closest('button'); if (!b) return;
      var karta = b.closest('.ed-karta'), lista = null, idx = -1;
      if (b.hasAttribute('data-tab')) { ED.sel.tab = b.getAttribute('data-tab'); rysujForm(); podglad(); return; }
      if (b.closest('[data-mat-narz]')) { lista = ED.z.materialy; idx = s.i; }
      else if (b.closest('[data-rez-narz]')) { return ruchRezultatu(b); }
      else if (karta && karta.hasAttribute('data-bl')) { lista = ED.z.materialy[s.i].bloki; idx = +karta.getAttribute('data-bl'); }
      else if (karta && karta.hasAttribute('data-el')) { lista = ED.z.druki[s.i].elementy; idx = +karta.getAttribute('data-el'); }
      else if (karta && karta.hasAttribute('data-kr')) {
        if (b.hasAttribute('data-wybierz-pola')) return wybierzPola(+karta.getAttribute('data-kr'));
        lista = ED.k.rezultaty[s.i].kryteria; idx = +karta.getAttribute('data-kr');
      }
      if (b.hasAttribute('data-nowy-blok')) { var nt = b.getAttribute('data-nowy-blok'); ED.z.materialy[s.i].bloki.push(zBlok(nt, { tekst: '', pozycje: '', naglowki: 'Kolumna 1 | Kolumna 2', wiersze: '', lewa: '', prawa: '' })); }
      else if (b.hasAttribute('data-nowy-el')) { var ne = kopia(NOWE_EL[b.getAttribute('data-nowy-el')]), els = ED.z.druki[s.i].elementy;
        if (ne.typ === 'program' || ne.typ === 'ramowy') { if (els.some(function (x) { return x.id === ne.id; })) { A().info('Uwaga', 'Druk ma już element tego typu.'); return; } }
        else ne.id = unikalneId(els, ne.id);
        els.push(ne); }
      else if (b.hasAttribute('data-nowe-kr')) ED.k.rezultaty[s.i].kryteria.push({ id: '', opis: '' });
      else if (b.hasAttribute('data-konsekw')) {
        var ka = ED.krAktywne; if (!ka) { A().info('Zasada konsekwencji', 'Najpierw kliknij w kryterium, do którego dodać zasadę.'); return; }
        ka.uwaga = 'Zasada konsekwencji: punkt przyznaje się także wtedy, gdy wartość jest poprawnie obliczona na podstawie błędnych danych wpisanych wcześniej.';
      }
      else if (lista && b.hasAttribute('data-ruch')) przesun(lista, idx, +b.getAttribute('data-ruch'));
      else if (lista && b.hasAttribute('data-usun')) {
        if (!confirm('Usunąć ten element?')) return;
        lista.splice(idx, 1);
        if (lista === ED.z.materialy) ED.sel = ED.z.materialy.length ? { t: 'mat', i: Math.max(0, idx - 1) } : { t: 'dane', i: 0 };
      } else return;
      if (s.t === 'rez') numerujKryteria(s.i);
      zmiana(); rysujNav(); rysujForm(); podglad();
    };
  }

  function ruchRezultatu(b) {
    var i = ED.sel.i, z = ED.z, k = ED.k;
    if (b.hasAttribute('data-usun')) {
      if (z.druki.length === 1) { A().info('Uwaga', 'Arkusz musi mieć co najmniej jeden rezultat.'); return; }
      if (!confirm('Usunąć rezultat ' + z.druki[i].id + ' razem z drukiem i kryteriami?')) return;
      z.druki.splice(i, 1); z.rezultaty.splice(i, 1); k.rezultaty.splice(i, 1);
      ED.sel = { t: 'rez', i: Math.max(0, i - 1), tab: 'druk' };
    } else {
      var d = +b.getAttribute('data-ruch'); przesun(z.druki, i, d); przesun(z.rezultaty, i, d); przesun(k.rezultaty, i, d); ED.sel.i = i + d;
    }
    // nowe identyfikatory R1..Rn; klucze pól w kryteriach przenumerowane razem z drukami
    var mapa = {};
    z.druki.forEach(function (dr, j) { mapa[dr.id] = 'R' + (j + 1); });
    z.druki.forEach(function (dr, j) {
      var nowe = 'R' + (j + 1);
      k.rezultaty[j].kryteria.forEach(function (c) { c.pola = (c.pola || []).map(function (w) { var p = w.split('.'); if (mapa[p[0]]) p[0] = mapa[p[0]]; return p.join('.'); }); });
      dr.id = nowe; z.rezultaty[j].id = nowe; numerujKryteria(j);
    });
    zmiana(); rysujNav(); rysujForm(); podglad();
  }

  function wybierzPola(j) {
    var d = ED.z.druki[ED.sel.i], c = ED.k.rezultaty[ED.sel.i].kryteria[j];
    var et = HGT.etykiety({ druki: [d] });
    var elem = d.elementy.filter(function (e) { return e.typ !== 'tekst'; }).map(function (e) {
      var w = [[d.id + '.' + e.id, 'cały element „' + (e.tytul || e.id) + '”']];
      if (e.typ === 'tabela' && !e.stale) w.push([d.id + '.' + e.id + '.#', 'wszystkie wiersze tabeli „' + (e.tytul || e.id) + '” (bez pól razem)']);
      if (e.typ === 'program' || e.typ === 'ramowy') for (var x = 1; x <= e.dni; x++) w.push([d.id + '.' + e.id + '.d' + x, 'dzień ' + x]);
      return w;
    }).reduce(function (a, b) { return a.concat(b); }, []);
    var wyb = (c.pola || []).slice();
    var lista = elem.concat(et.map(function (x) { return [x[0], x[1].split(' / ').slice(1).join(' / ')]; }));
    A().modal('<h3>Pola kryterium ' + esc(c.id) + '</h3><div class="ed-wybor">' + lista.map(function (x) {
      return '<label class="chk"><input type="checkbox" value="' + esc(x[0]) + '"' + (wyb.indexOf(x[0]) >= 0 ? ' checked' : '') + '> <code>' + esc(x[0]) + '</code> ' + esc(x[1]) + '</label>';
    }).join('') + '</div><div class="akcje"><button class="btn" data-a>Anuluj</button><button class="btn primary" data-ok>Zastosuj</button></div>', function (t, zam) {
      t.querySelector('.modal').classList.add('szeroki');
      t.querySelector('[data-a]').onclick = zam;
      t.querySelector('[data-ok]').onclick = function () {
        var p = Array.prototype.map.call(t.querySelectorAll('input:checked'), function (x) { return x.value; });
        if (p.length) c.pola = p; else delete c.pola;
        ED.krAktywne = c; zam(); zmiana(); rysujForm(); podglad();
      };
    });
  }

  // ---------------- podgląd ----------------
  var opozn = null;
  function podgladOpozn() { clearTimeout(opozn); opozn = setTimeout(podglad, 250); }
  function podglad() {
    var el = document.getElementById('ed-podglad'); if (!el) return;
    var s = ED.sel, z = ED.z, h = '';
    try {
      if (s.t === 'dane') h = HGT.polecenie(z) + '<hr>' + HGT.okladka(z);
      else if (s.t === 'mat') h = HGT.materialy({ materialy: [z.materialy[s.i]] });
      else if (s.tab === 'kryt') {
        var kr = ED.k.rezultaty[s.i], akt = ED.krAktywne && kr.kryteria.indexOf(ED.krAktywne) >= 0 ? [ED.krAktywne] : [];
        h = '<p class="info">Podgląd zaznaczenia: kliknij kryterium – na czerwono jego pola (tak zobaczy je oceniający przy 0 pkt).</p>' +
          HGT.druk(z.druki[s.i], 'view', {}, {}, { bledy: akt });
      } else h = '<p class="info">Podgląd – tak druk zobaczy zdający (pola można wypełniać na próbę).</p>' + HGT.druk(z.druki[s.i], 'edit', {});
    } catch (e) { h = '<p class="blad">Błąd podglądu: ' + esc(e.message) + '</p>'; }
    el.innerHTML = '<div class="ed-podglad-nagl">Podgląd</div>' + h;
  }

  // ---------------- walidacja ----------------
  function waliduj() {
    var z = ED.z, k = ED.k, b = [], o = [];
    if (!/^[a-z0-9][a-z0-9\-_]{1,80}$/.test(z.id || '')) b.push('Identyfikator: małe litery, cyfry, „-” i „_”.');
    ['numer', 'tytul', 'kwalifikacja', 'polecenie'].forEach(function (p) { if (!String(z[p] || '').trim()) b.push('Brak pola „' + p + '”.'); });
    if (!z.materialy.length) o.push('Brak materiałów (dopuszczalne, gdy materiały są na papierze).');
    z.materialy.forEach(function (m, i) { if (!m.bloki.length) o.push('Materiał ' + (i + 1) + ' jest pusty.'); });
    z.druki.forEach(function (d, i) {
      var r = d.id.replace('R', 'R.'), ids = {};
      d.elementy.forEach(function (e) {
        if (ids[e.id]) b.push(r + ': powtórzony id elementu „' + e.id + '”.'); ids[e.id] = 1;
        if (!/^[a-z0-9_]+$/.test(e.id || '')) b.push(r + ': id elementu „' + e.id + '” – tylko małe litery, cyfry i „_”.');
        var kl = {};
        (e.pola || []).forEach(function (p) { if (kl[p.id]) b.push(r + ': powtórzony id pola „' + p.id + '”.'); kl[p.id] = 1; });
        (e.kolumny || []).forEach(function (c) { if (kl[c.id]) b.push(r + ': powtórzony id kolumny „' + c.id + '”.'); kl[c.id] = 1; });
        if (e.typ === 'tabela' && !(e.kolumny || []).length) b.push(r + ': tabela „' + e.id + '” nie ma kolumn.');
        if (e.typ === 'luki') {
          var lk = {}, n = 0;
          e.akapity.forEach(function (a) { (a.match(/\{\{([a-z0-9_]+)/g) || []).forEach(function (m) { var id = m.slice(2); n++; if (lk[id]) b.push(r + ': pole „' + id + '” występuje w dokumencie dwa razy.'); lk[id] = 1; }); });
          if (!n) o.push(r + ': dokument „' + e.id + '” nie ma pól {{…}}.');
          if (/\{\{[^}]*[A-ZĄĆĘŁŃÓŚŹŻ \-][^}]*\}\}/.test(e.akapity.join(' '))) b.push(r + ': w {{…}} używaj tylko małych liter, cyfr i „_”.');
        }
      });
      var klucze = HGT.etykiety({ druki: [d] }).map(function (x) { return x[0]; });
      var kr = k.rezultaty[i];
      if (!kr || !kr.kryteria.length) o.push(r + ': brak kryteriów oceniania.');
      (kr ? kr.kryteria : []).forEach(function (c) {
        if (!String(c.opis || '').trim()) b.push(c.id + ': pusty opis kryterium.');
        if (!(c.pola || []).length) o.push(c.id + ': brak powiązania z polami (bez czerwonego zaznaczania).');
        (c.pola || []).forEach(function (w) {
          if (w.indexOf('.') < 0) return;
          if (!klucze.some(function (x) { return HGT.pasuje(w, x); })) b.push(c.id + ': wzorzec „' + w + '” nie pasuje do żadnego pola druku ' + r + '.');
        });
      });
    });
    return { bledy: b, ostrzezenia: o };
  }
  function rysujWalidacje() {
    var el = document.getElementById('ed-walidacja'); if (!el) return;
    var w = waliduj();
    var h = w.bledy.length ? '<div class="blad">Błędy (' + w.bledy.length + '):</div><ul>' + w.bledy.slice(0, 12).map(function (x) { return '<li>' + esc(x) + '</li>'; }).join('') + '</ul>' : '<div class="ok">✓ Brak błędów</div>';
    if (w.ostrzezenia.length) h += '<div class="ostrz">Uwagi (' + w.ostrzezenia.length + '):</div><ul>' + w.ostrzezenia.slice(0, 8).map(function (x) { return '<li>' + esc(x) + '</li>'; }).join('') + '</ul>';
    h += '<div class="info">' + (ED.zapisany ? 'Zapisano w programie.' : ED.brudny ? 'Niezapisane zmiany (szkic chroniony automatycznie).' : '') + '</div>';
    el.innerHTML = h;
  }

  // ---------------- akcje ----------------
  function akcja(a) {
    if (a === 'wroc') { if (ED.brudny && !confirm('Są niezapisane zmiany (szkic zostaje w pamięci). Wyjść z edytora?')) return; A().start(); return; }
    if (a === 'nowy') { if (ED.brudny && !confirm('Porzucić bieżący arkusz i zacząć nowy?')) return; var n = nowy(); otworz(n.z, n.k); return; }
    if (a === 'wczytaj') { document.getElementById('ed-plik').click(); return; }
    if (a === 'zapisz') return zapisz();
    if (a === 'eks-n' || a === 'eks-u' || a === 'eks-d') {
      if (!ED.zapisany) { A().info('Najpierw zapisz', 'Pakiet tworzy się z arkusza zapisanego w programie – kliknij „Zapisz w programie”.'); return; }
      var war = a === 'eks-n' ? 'nauczyciel' : a === 'eks-d' ? 'druki' : 'uczen';
      fetch('/api/edytor/eksport/' + ED.z.id + '/' + war).then(function (r) {
        if (!r.ok) return r.json().then(function (j) { throw new Error(j.blad || 'Błąd'); });
        return r.blob();
      }).then(function (bl) {
        var n = ED.z.id + ({ uczen: '_uczen', druki: '_tylko_druki', nauczyciel: '_z_kluczem' })[war] + '.zip';
        A().pobierzBlob(n, bl);
        A().info('Pakiet zapisany', 'Plik <b>' + esc(n) + '</b> jest w folderze Pobrane.' + (war === 'nauczyciel' ? ' <b>Nie przekazuj go uczniom</b> – zawiera klucz.' : war === 'druki'
          ? ' Pakiet zawiera tylko druki (bez materiałów i klucza) – do trybu egzaminacyjnego, gdy zdający ma arkusz papierowy.'
          : ' Pakiet ucznia nie zawiera klucza.'));
      }).catch(function (e) { A().info('Błąd', esc(e.message)); });
    }
  }

  function zapisz() {
    var w = waliduj();
    if (w.bledy.length) { A().info('Arkusz ma błędy', 'Popraw błędy z listy „Sprawdzenie” (po lewej):<br>' + w.bledy.slice(0, 6).map(esc).join('<br>')); return; }
    var zam = A().modal('<h3>Zapisuję arkusz…</h3><p>Tworzę PDF arkusza i klucza – to potrwa kilka sekund.</p>');
    ED.z.druki.forEach(function (d, i) { numerujKryteria(i); });
    A().api('POST', '/api/edytor/zapisz', { zadanie: ED.z, klucz: ED.k }).then(function (r) {
      zam(); ED.brudny = false; ED.zapisany = true;
      try { localStorage.removeItem(SZKIC); } catch (e) { /* brak */ }
      rysujWalidacje();
      A().info('Zapisano', 'Arkusz jest dostępny w programie nauczyciela (lista prac).<br>Folder: <code style="word-break:break-all">' + esc(r.folder) + '</code><br>' +
        'Teraz możesz utworzyć pakiet ucznia (.zip) do przekazania uczniom lub do trybu egzaminacyjnego.');
    }).catch(function (e) { zam(); A().info('Błąd zapisu', esc(e.message)); });
  }

  function wczytajZip(plik) {
    plik.arrayBuffer().then(function (buf) {
      var b = new Uint8Array(buf), txt = '';
      for (var i = 0; i < b.length; i += 0x8000) txt += String.fromCharCode.apply(null, b.subarray(i, i + 0x8000));
      return A().api('POST', '/api/edytor/wczytaj', { pakiet_b64: btoa(txt) });
    }).then(function (r) {
      if (!r.klucz) A().info('Pakiet bez klucza', 'To pakiet ucznia – kryteria oceniania trzeba będzie dopisać.');
      otworz(r.zadanie, r.klucz);
    }).catch(function (e) { A().info('Błąd', esc(e.message)); });
  }

  window.HGTEdytor = { otworz: otworz };
})();
