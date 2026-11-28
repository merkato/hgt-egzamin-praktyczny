/* Egzamin HGT – logika aplikacji (program ucznia, tryb egzaminacyjny, program nauczyciela) */
(function () {
  'use strict';
  var $app = document.getElementById('app');
  var esc = HGT.esc;
  var S = { lista: null, folder: '', tryb: 'uczen', egz: null, wersja: '' };
  var STOPKA = '<div class="stopka-prawna"><p><b>Program niezależny.</b> ' + HGT.NIEZALEZNOSC + '</p><p>' + HGT.ARKUSZE + '</p>' +
    '<p>Egzamin HGT – wersja <span class="wersja"></span> · licencja MIT · kod źródłowy: github.com/merkato/hgt-egzamin-praktyczny</p></div>';

  // ---------------- API ----------------
  function api(method, url, body, raw, tekstJson) {
    var opt = { method: method, headers: {} };
    if (tekstJson !== undefined) { opt.body = tekstJson; opt.headers['Content-Type'] = 'application/json'; }
    else if (body !== undefined) {
      if (raw) { opt.body = body; opt.headers['Content-Type'] = 'application/octet-stream'; }
      else { opt.body = JSON.stringify(body); opt.headers['Content-Type'] = 'application/json'; }
    }
    return fetch(url, opt).then(function (r) {
      return r.json().catch(function () { return {}; }).then(function (j) {
        if (!r.ok) { var e = new Error(j.blad || ('Błąd ' + r.status)); e.status = r.status; throw e; }
        return j;
      });
    });
  }
  setInterval(function () { fetch('/api/ping').catch(function () {}); }, 4000);
  fetch('/api/ping').catch(function () {});

  function teraz() { var d = new Date(); d.setMilliseconds(0); return d.toISOString(); }
  function idPodejscia() {
    var d = new Date(), p = function (n) { return (n < 10 ? '0' : '') + n; };
    return d.getFullYear() + '-' + p(d.getMonth() + 1) + '-' + p(d.getDate()) + 'T' + p(d.getHours()) + '-' + p(d.getMinutes()) + '-' + p(d.getSeconds());
  }
  function fmtCzas(s) {
    s = Math.max(0, Math.round(s)); var h = Math.floor(s / 3600), m = Math.floor(s % 3600 / 60), x = s % 60;
    return h + ':' + (m < 10 ? '0' : '') + m + ':' + (x < 10 ? '0' : '') + x;
  }
  function fmtData(iso) {
    if (!iso) return '';
    var d = new Date(iso); return d.toLocaleDateString('pl-PL') + ' ' + d.toLocaleTimeString('pl-PL', { hour: '2-digit', minute: '2-digit' });
  }
  function nazwaPodejscia(p) { return p.id.replace('T', ' ').replace(/-(\d\d)-(\d\d)$/, ':$1:$2'); }

  // ---------------- modal ----------------
  function modal(html, onMount) {
    var tlo = document.createElement('div');
    tlo.className = 'modal-tlo';
    tlo.innerHTML = '<div class="modal">' + html + '</div>';
    document.body.appendChild(tlo);
    var zamknij = function () { tlo.remove(); };
    if (onMount) onMount(tlo, zamknij);
    return zamknij;
  }
  function info(tytul, tresc) {
    modal('<h3>' + esc(tytul) + '</h3><p>' + tresc + '</p><div class="akcje"><button class="btn primary" data-ok>OK</button></div>',
      function (t, z) { t.querySelector('[data-ok]').onclick = z; });
  }

  // ---------------- wspólne: import pakietu, pobranie pliku ----------------
  function importujPakiet(plik) {
    plik.arrayBuffer().then(function (buf) { return api('POST', '/api/import', buf, true); })
      .then(function (r) { info('Zaimportowano', 'Dodano zadanie: <b>' + esc(r.tytul) + '</b>'); start(); })
      .catch(function (e) { info('Błąd importu', esc(e.message)); });
  }
  function pobierzPlik(nazwa, tekst) {
    var a = document.createElement('a');
    a.href = URL.createObjectURL(new Blob([tekst], { type: 'application/json' }));
    a.download = nazwa; document.body.appendChild(a); a.click();
    setTimeout(function () { URL.revokeObjectURL(a.href); a.remove(); }, 2000);
  }
  function pobierzBlob(nazwa, blob) {
    var a = document.createElement('a');
    a.href = URL.createObjectURL(blob); a.download = nazwa; document.body.appendChild(a); a.click();
    setTimeout(function () { URL.revokeObjectURL(a.href); a.remove(); }, 2000);
  }
  function nazwaPliku(s) {
    return String(s || '').replace(/ł/g, 'l').replace(/Ł/g, 'L').normalize('NFD').replace(/[̀-ͯ]/g, '')
      .replace(/[^A-Za-z0-9\-_]+/g, '_').replace(/^_+|_+$/g, '');
  }

  function start() {
    stopEgzamin();
    api('GET', '/api/zadania').then(function (r) {
      S.lista = r.zadania; S.folder = r.folder; S.tryb = r.tryb || 'uczen'; S.egz = r.egzamin || null; S.wersja = r.wersja || '';
      document.title = S.egz ? 'Egzamin HGT – tryb egzaminacyjny' : S.tryb === 'uczen' ? 'Egzamin HGT – uczeń' : 'Egzamin HGT – nauczyciel';
      if (S.egz) startEgzaminacyjny(r); else if (S.tryb === 'uczen') startUczen(r); else startNauczyciel(r);
      document.querySelectorAll('.wersja').forEach(function (x) { x.textContent = S.wersja; });
    }).catch(function (e) { $app.innerHTML = '<div class="start"><h1>Błąd</h1><p>' + esc(e.message) + '</p></div>'; });
  }

  // ---------------- ekran startowy: UCZEŃ ----------------
  function startUczen(r) {
    var uczen = ''; try { uczen = localStorage.getItem('hgt-uczen') || ''; } catch (e) { /* brak */ }
    var h = '<div class="top"><div class="tytul">Egzamin zawodowy – kwalifikacje HGT · trening części praktycznej · wersja dla ucznia</div></div>' +
      '<div class="start"><h1>Zadania egzaminacyjne</h1>' +
      '<p class="lead">Wybierz zadanie. Masz 180 minut. Wartości w kalkulacji obliczasz samodzielnie – aplikacja niczego nie podlicza.</p>' +
      '<p><label>Imię i nazwisko zdającego: <input id="uczen" value="' + esc(uczen) + '" style="font:inherit;padding:4px 8px;border:1px solid var(--line-strong);border-radius:6px;width:260px"></label></p>' +
      '<div>';
    var kwal0 = false;
    if (!r.zadania.length) h += '<p>Brak zadań. Zaimportuj pakiet zadania (.zip) poniżej.</p>';
    var kwal = '';
    r.zadania.forEach(function (z) {
      if (z.kwalifikacja !== kwal) {
        kwal = z.kwalifikacja;
        h += (kwal0 ? '</div>' : '') + '<h2 class="kwal-nagl">' + esc(z.kwalifikacja + ' ' + (z.nazwa_kwalifikacji || '')) + '</h2><div class="karty">';
        kwal0 = true;
      }
      var otwarte = z.podejscia.filter(function (p) { return !p.zakonczono; }).pop();
      var zak = z.podejscia.filter(function (p) { return p.zakonczono; });
      h += '<div class="karta"><div class="num">' + esc(z.numer) + ' · ' + esc(z.zrodlo) + '</div><h3>' + esc(z.tytul) + '</h3>' +
        '<p class="rez">' + z.rezultaty.map(esc).join(' · ') + '</p>' +
        (zak.length ? '<div class="podejscia">' + zak.slice(-3).map(function (p) {
          return '<div><span>Zakończone ' + esc(fmtData(p.zakonczono)) + '</span><span class="pa">' +
            '<button class="btn small" data-podglad="' + esc(z.id) + '|' + esc(p.id) + '">Podgląd</button>' +
            '<button class="btn small" data-eksport="' + esc(z.id) + '|' + esc(p.id) + '" title="Zapisz plik odpowiedzi do przekazania nauczycielowi">Plik dla nauczyciela</button></span></div>';
        }).join('') + '</div>' : '') +
        '<div class="akcje">' +
        (otwarte ? '<button class="btn primary" data-kont="' + esc(z.id) + '|' + esc(otwarte.id) + '">Kontynuuj (' + fmtCzas(otwarte.czas_s) + ')</button>' : '') +
        '<button class="btn' + (otwarte ? '' : ' primary') + '" data-nowe="' + esc(z.id) + '">Rozpocznij' + (otwarte || zak.length ? ' od nowa' : '') + '</button>' +
        (z.ma_pdf ? '<button class="btn" data-pdf="' + esc(z.id) + '">Arkusz PDF</button>' : '') +
        '</div></div>';
    });
    h += '</div><div class="sekcja-rodzic"><h2>Pakiety zadań i odpowiedzi</h2><div class="akcje">' +
      '<button class="btn" data-import>Importuj pakiet zadania (.zip)</button>' +
      '<button class="btn" data-folder>Otwórz folder z odpowiedziami</button>' +
      '<button class="btn" data-egz-start>Tryb egzaminacyjny (dla nauczyciela)…</button>' +
      '</div><p class="info">Po zakończeniu zadania kliknij „Plik dla nauczyciela” – plik .json trafi do folderu Pobrane. ' +
      'Przekaż go nauczycielowi (e-mail, pendrive, dysk). Odpowiedzi zapisują się też w: ' + esc(r.folder) + '.</p>' +
      '<input type="file" accept=".zip" id="plikzip" hidden></div>' + STOPKA + '</div>';
    $app.innerHTML = h;
    $app.querySelector('[data-egz-start]').onclick = oknoTrybuEgzaminacyjnego;
    var inU = document.getElementById('uczen');
    inU.oninput = function () { try { localStorage.setItem('hgt-uczen', inU.value); } catch (e) { /* brak */ } };
    $app.querySelectorAll('[data-nowe]').forEach(function (b) {
      b.onclick = function () {
        var zid = b.getAttribute('data-nowe');
        var z = S.lista.find(function (x) { return x.id === zid; });
        if (!inU.value.trim()) { info('Podaj imię i nazwisko', 'Wpisz imię i nazwisko – nauczyciel zobaczy je przy pracy i na wydruku.'); inU.focus(); return; }
        if (z.podejscia.some(function (p) { return !p.zakonczono; }) &&
          !confirm('Masz niedokończone podejście. Rozpocząć nowe? (Poprzednie zostanie zachowane.)')) return;
        egzamin(zid, null);
      };
    });
    $app.querySelectorAll('[data-kont]').forEach(function (b) {
      b.onclick = function () { var a = b.getAttribute('data-kont').split('|'); egzamin(a[0], a[1]); };
    });
    $app.querySelectorAll('[data-podglad]').forEach(function (b) {
      b.onclick = function () { var a = b.getAttribute('data-podglad').split('|'); egzamin(a[0], a[1]); };
    });
    $app.querySelectorAll('[data-eksport]').forEach(function (b) {
      b.onclick = function () { eksportuj(b.getAttribute('data-eksport').split('|')); };
    });
    $app.querySelectorAll('[data-pdf]').forEach(function (b) {
      b.onclick = function () { window.open('/api/plik/' + b.getAttribute('data-pdf') + '/arkusz.pdf', '_blank'); };
    });
    $app.querySelector('[data-folder]').onclick = function () { api('POST', '/api/otworz-folder', { podfolder: 'odpowiedzi' }); };
    var pz = document.getElementById('plikzip');
    $app.querySelector('[data-import]').onclick = function () { pz.click(); };
    pz.onchange = function () { if (pz.files[0]) importujPakiet(pz.files[0]); };
  }

  // Zapis pliku odpowiedzi do folderu Pobrane (do przekazania nauczycielowi); a = [id zadania, id podejścia]
  function eksportuj(a) {
    var z = (S.lista || []).find(function (x) { return x.id === a[0]; }) || { numer: a[0] };
    api('GET', '/api/odpowiedz/' + a[0] + '/' + a[1]).then(function (o) {
      var n = nazwaPliku((z.kwalifikacja || 'HGT').replace('.', '')) + '_' + nazwaPliku(z.numer) + '_' + nazwaPliku(o.uczen || 'uczen') + '_' + a[1] + '.json';
      pobierzPlik(n, JSON.stringify(o, null, 1));
      info('Plik zapisany', 'Plik <b>' + esc(n) + '</b> jest w folderze <b>Pobrane</b>. Przekaż go nauczycielowi.');
    }).catch(function (e) { info('Błąd', esc(e.message)); });
  }

  // ---------------- ekran startowy: NAUCZYCIEL ----------------
  function startNauczyciel(r) {
    var h = '<div class="top"><div class="tytul">Egzamin zawodowy – kwalifikacje HGT · sprawdzanie prac · wersja dla nauczyciela / rodzica</div></div>' +
      '<div class="start"><h1>Prace do sprawdzenia</h1>' +
      '<p class="lead">Wczytaj pliki odpowiedzi przysłane przez uczniów, oceń je według klucza i utwórz wydruk arkusza po sprawdzeniu.</p>' +
      '<div class="akcje-gora"><button class="btn primary" data-wczytaj>Wczytaj odpowiedzi ucznia (.json)</button>' +
      '<button class="btn" data-import>Importuj pakiet zadania (.zip)</button>' +
      '<button class="btn" data-edytor>Edytor arkusza…</button>' +
      '<button class="btn" data-folder="odpowiedzi">Folder z odpowiedziami</button>' +
      '<button class="btn" data-folder="wydruki">Folder z wydrukami</button></div>' +
      '<input type="file" accept=".json" id="plikjson" multiple hidden><input type="file" accept=".zip" id="plikzip" hidden>';
    var prace = 0, kwal = '';
    r.zadania.forEach(function (z) {
      if (z.kwalifikacja !== kwal) { kwal = z.kwalifikacja; h += '<h2 class="kwal-nagl">' + esc(z.kwalifikacja + ' ' + (z.nazwa_kwalifikacji || '')) + '</h2>'; }
      prace += z.podejscia.length;
      h += '<div class="karta-n"><div class="kn-gora"><div><div class="num">' + esc(z.numer) + ' · ' + esc(z.zrodlo) + '</div><h3>' + esc(z.tytul) + '</h3></div>' +
        '<div class="akcje">' + (z.ma_pdf ? '<button class="btn small" data-pdf="' + esc(z.id) + '|arkusz">Arkusz PDF</button>' : '') +
        '<button class="btn small" data-pdf="' + esc(z.id) + '|klucz">Klucz PDF</button>' +
        '<button class="btn small" data-edytuj="' + esc(z.id) + '">Edytuj</button></div></div>';
      if (!z.podejscia.length) h += '<p class="info">Brak wczytanych prac.</p>';
      else h += '<table class="mat prace"><thead><tr><th>Zdający</th><th>Podejście</th><th>Stan</th><th>Czas pracy</th><th>Ocena</th><th></th></tr></thead><tbody>' +
        z.podejscia.slice().reverse().map(function (p) {
          return '<tr><td>' + esc(p.uczen || '—') + '</td><td>' + esc(nazwaPodejscia(p)) + '</td><td>' + (p.zakonczono ? 'zakończone' : '<b>w toku</b>') +
            '</td><td>' + fmtCzas(p.czas_s) + '</td><td>' + (p.oceniono ? 'ocenione ✓' : '—') + '</td><td><button class="btn small primary" data-o="' +
            esc(z.id) + '|' + esc(p.id) + '">' + (p.oceniono ? 'Pokaż ocenę' : 'Oceń') + '</button></td></tr>';
        }).join('') + '</tbody></table>';
      h += '</div>';
    });
    h += '<p class="info">Dane: ' + esc(r.folder) + (prace ? '' : ' · Nie ma jeszcze żadnych prac – wczytaj plik odpowiedzi ucznia.') + '</p>' + STOPKA + '</div>';
    $app.innerHTML = h;
    $app.querySelectorAll('[data-o]').forEach(function (b) {
      b.onclick = function () { var a = b.getAttribute('data-o').split('|'); ocena(a[0], a[1]); };
    });
    $app.querySelectorAll('[data-pdf]').forEach(function (b) {
      b.onclick = function () { var a = b.getAttribute('data-pdf').split('|'); window.open('/api/plik/' + a[0] + '/' + a[1] + '.pdf', '_blank'); };
    });
    $app.querySelector('[data-edytor]').onclick = function () { HGTEdytor.otworz(null); };
    $app.querySelectorAll('[data-edytuj]').forEach(function (b) {
      b.onclick = function () {
        var zid = b.getAttribute('data-edytuj');
        Promise.all([api('GET', '/api/zadanie/' + zid), api('GET', '/api/klucz/' + zid)]).then(function (w) {
          if (S.lista.find(function (x) { return x.id === zid; }).zrodlo === 'wbudowane')
            info('Edycja zadania wbudowanego', 'Zapis z tym samym identyfikatorem zastąpi zadanie wbudowane w tym programie. ' +
              'Aby utworzyć nowe zadanie na jego podstawie, zmień identyfikator i numer w „Dane arkusza”.');
          HGTEdytor.otworz(w[0], w[1]);
        }).catch(function (e) { info('Błąd', esc(e.message)); });
      };
    });
    $app.querySelectorAll('[data-folder]').forEach(function (b) {
      b.onclick = function () { api('POST', '/api/otworz-folder', { podfolder: b.getAttribute('data-folder') }); };
    });
    var pz = document.getElementById('plikzip'), pj = document.getElementById('plikjson');
    $app.querySelector('[data-import]').onclick = function () { pz.click(); };
    pz.onchange = function () { if (pz.files[0]) importujPakiet(pz.files[0]); };
    $app.querySelector('[data-wczytaj]').onclick = function () { pj.click(); };
    pj.onchange = function () {
      var pliki = Array.prototype.slice.call(pj.files), wyniki = [];
      Promise.all(pliki.map(function (f) {
        return f.text().then(function (t) { return api('POST', '/api/import-odpowiedzi', undefined, false, t); })
          .then(function (x) {
            wyniki.push('✓ ' + esc(f.name) + ' – ' + esc(x.uczen || 'zdający') + (x.zakonczono ? '' : ' (praca niezakończona!)') +
              (x.nadpisano ? ' (zastąpiono wcześniejszą wersję)' : ''));
          })
          .catch(function (e) { wyniki.push('✗ ' + esc(f.name) + ' – ' + esc(e.message)); });
      })).then(function () { pj.value = ''; info('Wczytywanie odpowiedzi', wyniki.join('<br>')); start(); });
    };
  }

  // ---------------- TRYB EGZAMINACYJNY ----------------
  // Nauczyciel wgrywa jeden pakiet arkusza i ustala kod. Zdający widzi tylko ten arkusz; po zakończeniu drukuje rezultaty (PDF).
  function oknoTrybuEgzaminacyjnego() {
    modal('<h3>Tryb egzaminacyjny</h3><p class="info">Dla nauczyciela / zespołu nadzorującego. Program pokaże tylko jeden arkusz, ' +
      'zablokuje import i inne zadania. Wyłączenie trybu wymaga kodu.</p>' +
      '<label>Pakiet arkusza (.zip)<input type="file" accept=".zip" data-plik></label>' +
      '<label>Kod zakończenia (min. 4 znaki)<input type="password" data-kod autocomplete="off"></label>' +
      '<label>Powtórz kod<input type="password" data-kod2 autocomplete="off"></label>' +
      '<div class="blad" data-blad></div><div class="akcje"><button class="btn" data-anuluj>Anuluj</button><button class="btn primary" data-ok>Włącz tryb egzaminacyjny</button></div>',
      function (t, zam) {
        var bl = t.querySelector('[data-blad]');
        t.querySelector('[data-anuluj]').onclick = zam;
        t.querySelector('[data-ok]').onclick = function () {
          var f = t.querySelector('[data-plik]').files[0], kod = t.querySelector('[data-kod]').value;
          if (!f) { bl.textContent = 'Wybierz pakiet arkusza.'; return; }
          if (kod !== t.querySelector('[data-kod2]').value) { bl.textContent = 'Kody nie są takie same.'; return; }
          f.arrayBuffer().then(function (buf) {
            var b = new Uint8Array(buf), txt = '';
            for (var i = 0; i < b.length; i += 0x8000) txt += String.fromCharCode.apply(null, b.subarray(i, i + 0x8000));
            return api('POST', '/api/egzamin/start', { pakiet_b64: btoa(txt), kod: kod });
          }).then(function () { zam(); start(); }).catch(function (e) { bl.textContent = e.message; });
        };
      });
  }

  function startEgzaminacyjny(r) {
    var g = S.egz, z = r.zadania[0] || {}, p = (z.podejscia || []).find(function (x) { return x.id === g.podejscie_id; });
    var h = '<div class="egz-pasek">TRYB EGZAMINACYJNY · egzamin jednoosobowy · ' + esc(g.kod_arkusza) + '</div>' +
      '<div class="egz-ekran"><div class="karta-egz"><h1>Egzamin zawodowy – część praktyczna</h1>' +
      '<p><b>' + esc(z.kwalifikacja + ' ' + (z.nazwa_kwalifikacji || '')) + '</b><br>Arkusz: <b>' + esc(g.kod_arkusza) + '</b> – ' + esc(g.tytul) + '</p>';
    if (!p) h += '<p>Rozpocznij pracę na polecenie nauczyciela (członka zespołu nadzorującego). Czas rozpoczęcia i zakończenia zapisuje nauczyciel.</p>' +
      '<div class="akcje"><button class="btn primary" data-rozpocznij>Rozpocznij pracę z arkuszem</button></div>';
    else if (!p.zakonczono) h += '<p>Praca w toku (czas w programie: ' + fmtCzas(p.czas_s) + ').</p><div class="akcje"><button class="btn primary" data-kont>Wróć do arkusza</button></div>';
    else h += '<p>Praca zakończona ' + esc(fmtData(p.zakonczono)) + '. Wydrukuj rezultaty i dołącz wydruk do arkusza egzaminacyjnego.</p>' +
      '<div class="akcje"><button class="btn primary" data-druk>Drukuj rezultaty (PDF)</button><button class="btn" data-podglad>Podgląd odpowiedzi</button></div>';
    h += '<hr><div class="akcje"><button class="btn small" data-wylacz>Zakończ tryb egzaminacyjny (kod nauczyciela)…</button></div></div></div>';
    $app.innerHTML = h;
    var b;
    if ((b = $app.querySelector('[data-rozpocznij]'))) b.onclick = function () {
      try { document.documentElement.requestFullscreen(); } catch (e) { /* brak */ }
      egzamin(z.id, null, g.podejscie_id);
    };
    if ((b = $app.querySelector('[data-kont]'))) b.onclick = function () { egzamin(z.id, g.podejscie_id); };
    if ((b = $app.querySelector('[data-podglad]'))) b.onclick = function () { egzamin(z.id, g.podejscie_id); };
    if ((b = $app.querySelector('[data-druk]'))) b.onclick = drukujEgzamin;
    $app.querySelector('[data-wylacz]').onclick = function () {
      modal('<h3>Zakończ tryb egzaminacyjny</h3><p class="info">Odpowiedzi i wydruki zostają na komputerze (folder odpowiedzi i wydruki).</p>' +
        '<input type="password" data-kod placeholder="Kod zakończenia" autocomplete="off"><div class="blad" data-blad></div>' +
        '<div class="akcje"><button class="btn" data-anuluj>Anuluj</button><button class="btn primary" data-ok>Zakończ tryb</button></div>',
        function (t, zam) {
          t.querySelector('[data-anuluj]').onclick = zam;
          t.querySelector('[data-ok]').onclick = function () {
            api('POST', '/api/egzamin/koniec', { kod: t.querySelector('[data-kod]').value })
              .then(function () { zam(); start(); }).catch(function (e) { t.querySelector('[data-blad]').textContent = e.message; });
          };
        });
    };
  }

  function drukujEgzamin() {
    var zam = modal('<h3>Tworzę wydruk…</h3><p>Proszę czekać.</p>');
    api('POST', '/api/egzamin/wydruk', {}).then(function (r) {
      zam(); window.open('/api/wydruki/' + encodeURIComponent(r.nazwa), '_blank');
      info('Wydruk rezultatów', 'PDF otwarto w nowym oknie – wydrukuj go (Ctrl+P) i dołącz do arkusza.<br>Plik: <code style="word-break:break-all">' +
        esc(r.plik) + '</code><br>Suma kontrolna: <code>' + esc(r.suma.slice(0, 16)) + '</code>');
    }).catch(function (e) { zam(); info('Błąd wydruku', esc(e.message)); });
  }

  // ---------------- egzamin ----------------
  var E = null;   // stan bieżącego egzaminu

  function stopEgzamin() {
    if (E) { clearInterval(E.timer); zapisz(true); E = null; }
    window.onbeforeunload = null;
  }

  // pidNowy: identyfikator nowego podejścia narzucony z zewnątrz (tryb egzaminacyjny)
  function egzamin(zid, pid, pidNowy) {
    var zad;
    api('GET', '/api/zadanie/' + zid).then(function (z) {
      zad = z;
      if (pid) return api('GET', '/api/odpowiedz/' + zid + '/' + pid);
      var uczen = ''; try { uczen = localStorage.getItem('hgt-uczen') || ''; } catch (e) { /* brak */ }
      return {
        format: 'hgt-odpowiedz/1', zadanie_id: zid, zadanie_tytul: z.tytul, kwalifikacja: z.kwalifikacja, podejscie_id: pidNowy || idPodejscia(),
        uczen: S.egz ? 'zdający (tryb egzaminacyjny)' : uczen, tryb_egzaminacyjny: !!S.egz,
        rozpoczeto: teraz(), zakonczono: null, czas_s: 0, czas_limit_s: (z.czas_min || 180) * 60, odpowiedzi: {}
      };
    }).then(function (a) {
      E = { z: zad, a: a, brudny: !pid, lewy: 'polecenie', prawy: zad.druki[0].id, uklad: '', ostatniZapis: 0 };
      try { var w = JSON.parse(localStorage.getItem('hgt-szkic-' + a.zadanie_id + '-' + a.podejscie_id) || 'null'); if (w && w.zapisano > (a.zapisano || '')) { E.a.odpowiedzi = w.odpowiedzi; E.brudny = true; } } catch (e) { /* brak */ }
      rysujEgzamin();
      E.timer = setInterval(tick, 1000);
      window.onbeforeunload = function () { zapisz(true); };
      if (E.brudny) zapisz();
    }).catch(function (e) { info('Błąd', esc(e.message)); start(); });
  }

  function zakonczony() { return !!(E && E.a.zakonczono); }

  function rysujEgzamin() {
    var z = E.z, tryb = zakonczony() ? 'view' : 'edit';
    $app.innerHTML = '<div class="egzamin">' + (S.egz ? '<div class="egz-pasek">TRYB EGZAMINACYJNY · egzamin jednoosobowy · ' + esc(S.egz.kod_arkusza) +
      '</div>' : '') + '<div class="top"><button class="btn small" data-wroc>' + (S.egz ? '← Ekran egzaminu' : '← Zadania') + '</button>' +
      '<div class="tytul">' + esc(z.kwalifikacja + '-' + z.numer + ' · ' + z.tytul) + (zakonczony() ? ' · zakończony (tylko podgląd)' : '') + '</div>' +
      '<button class="btn small" data-uklad="tylko-lewy" title="Tylko materiały">◧</button><button class="btn small" data-uklad="" title="Materiały i druki">◫</button>' +
      '<button class="btn small" data-uklad="tylko-prawy" title="Tylko druki">◨</button>' +
      '<span class="zapis" id="zapis"></span><span class="timer" id="timer"></span>' +
      (zakonczony() ? '' : '<button class="btn primary" data-koniec>Zakończ egzamin</button>') + '</div>' +
      '<div class="panele ' + E.uklad + '" id="panele">' +
      '<div class="panel"><div class="zakladki" id="zl"></div><div class="przewijak" id="lewy"></div></div>' +
      '<div class="panel"><div class="zakladki" id="zp"></div><div class="przewijak" id="prawy"></div></div></div></div>';
    rysujLewy(); rysujPrawy(tryb); tickWidok();
    if (tryb === 'edit') podepnijEdycje();
    $app.querySelector('[data-wroc]').onclick = function () { start(); };
    $app.querySelectorAll('[data-uklad]').forEach(function (b) {
      b.onclick = function () { E.uklad = b.getAttribute('data-uklad'); document.getElementById('panele').className = 'panele ' + E.uklad; };
    });
    var k = $app.querySelector('[data-koniec]');
    if (k) k.onclick = zakonczEgzamin;
  }

  function rysujLewy() {
    var z = E.z;
    var zak = [['polecenie', 'Polecenie']].concat(z.materialy.map(function (m, i) {
      var t = m.tytul.replace(/\s*\(fragment\)/, '');
      return ['m' + i, t.length > 34 ? t.slice(0, 32) + '…' : t];
    }));
    document.getElementById('zl').innerHTML = zak.map(function (x) {
      return '<button class="' + (E.lewy === x[0] ? 'on' : '') + '" data-l="' + x[0] + '" title="' + esc(x[1]) + '">' + esc(x[1]) + '</button>';
    }).join('') + '<button data-l="wszystko" class="' + (E.lewy === 'wszystko' ? 'on' : '') + '">Wszystko</button>';
    var el = document.getElementById('lewy');
    var papier = (z.tylko_druki || !z.materialy.length) ? '<p class="uwaga">Materiały źródłowe znajdują się w arkuszu papierowym. ' +
      'W programie wypełniasz tylko druki (po prawej).</p>' : '';
    if (E.lewy === 'polecenie') el.innerHTML = HGT.polecenie(z) + papier + '<p class="info">Czas na wykonanie zadania: ' + z.czas_min + ' minut.</p>';
    else if (E.lewy === 'wszystko') el.innerHTML = HGT.polecenie(z) + HGT.materialy(z);
    else { var m = z.materialy[+E.lewy.slice(1)]; el.innerHTML = HGT.materialy({ materialy: [m] }); }
    el.scrollTop = 0;
    document.querySelectorAll('#zl [data-l]').forEach(function (b) { b.onclick = function () { E.lewy = b.getAttribute('data-l'); rysujLewy(); }; });
  }

  function wypelnienie(dId) {
    var n = 0; for (var k in E.a.odpowiedzi) if (k.indexOf(dId + '.') === 0 && String(E.a.odpowiedzi[k]).trim()) n++;
    return n;
  }

  function rysujPrawy(tryb) {
    var z = E.z;
    document.getElementById('zp').innerHTML = z.druki.map(function (d) {
      var n = wypelnienie(d.id);
      return '<button class="' + (E.prawy === d.id ? 'on' : '') + '" data-p="' + d.id + '" title="' + esc(d.tytul) + '">' + esc(d.id.replace('R', 'R.')) + ' ' +
        esc(d.tytul.length > 26 ? d.tytul.slice(0, 24) + '…' : d.tytul) + (n ? '<span class="wyp">●</span>' : '') + '</button>';
    }).join('');
    var d = z.druki.find(function (x) { return x.id === E.prawy; });
    var el = document.getElementById('prawy');
    el.innerHTML = HGT.druk(d, tryb, E.a.odpowiedzi);
    el.scrollTop = 0;
    document.querySelectorAll('#zp [data-p]').forEach(function (b) { b.onclick = function () { E.prawy = b.getAttribute('data-p'); rysujPrawy(tryb); }; });
  }

  function podepnijEdycje() {
    var el = document.getElementById('prawy');
    el.addEventListener('input', function (e) {
      var k = e.target.getAttribute('data-k'); if (!k) return;
      E.a.odpowiedzi[k] = e.target.value; E.brudny = true; szkic();
    });
    el.addEventListener('click', function (e) {
      var b = e.target.closest('[data-x]'); if (!b) return;
      var k = b.getAttribute('data-x'), on = !E.a.odpowiedzi[k];
      if (on) E.a.odpowiedzi[k] = 'X'; else delete E.a.odpowiedzi[k];
      b.classList.toggle('on', on); b.textContent = on ? 'X' : ''; E.brudny = true; szkic();
    });
    el.addEventListener('focusout', function () { odswiezZnaczniki(); });
  }

  function odswiezZnaczniki() {
    document.querySelectorAll('#zp [data-p]').forEach(function (b) {
      var n = wypelnienie(b.getAttribute('data-p')), s = b.querySelector('.wyp');
      if (n && !s) b.insertAdjacentHTML('beforeend', '<span class="wyp">●</span>');
      if (!n && s) s.remove();
    });
  }

  function szkic() {
    try { localStorage.setItem('hgt-szkic-' + E.a.zadanie_id + '-' + E.a.podejscie_id, JSON.stringify({ zapisano: teraz(), odpowiedzi: E.a.odpowiedzi })); } catch (e) { /* brak */ }
  }

  function tick() {
    if (!E) return;
    if (!zakonczony() && !document.hidden) E.a.czas_s += 1;
    tickWidok();
    var t = Date.now();
    if (E.brudny && t - E.ostatniZapis > 3000) zapisz();
    else if (!zakonczony() && t - E.ostatniZapis > 30000) { E.brudny = true; zapisz(); }
  }

  function tickWidok() {
    var el = document.getElementById('timer'); if (!el || !E) return;
    var zost = E.a.czas_limit_s - E.a.czas_s;
    el.textContent = zakonczony() ? 'Czas pracy: ' + fmtCzas(E.a.czas_s) : (zost >= 0 ? 'Pozostało ' + fmtCzas(zost) : 'Czas minął +' + fmtCzas(-zost));
    el.className = 'timer' + (zakonczony() ? '' : zost < 0 ? ' koniec' : zost < 900 ? ' malo' : '');
  }

  function zlozOdpowiedz() {
    var a = E.a;
    a.zapisano = teraz();
    var et = HGT.etykiety(E.z);
    a.czytelnie = et.filter(function (x) { return a.odpowiedzi[x[0]] != null && String(a.odpowiedzi[x[0]]).trim() !== ''; })
      .map(function (x) { return { pole: x[0], etykieta: x[1], wartosc: a.odpowiedzi[x[0]] }; });
    return a;
  }

  function zapisz(sync) {
    if (!E || !E.brudny) return Promise.resolve();
    var a = zlozOdpowiedz(), url = '/api/odpowiedz/' + a.zadanie_id + '/' + a.podejscie_id;
    E.brudny = false; E.ostatniZapis = Date.now();
    if (sync) {
      try { fetch(url, { method: 'PUT', body: JSON.stringify(a), headers: { 'Content-Type': 'application/json' }, keepalive: true }); } catch (e) { /* brak */ }
      return Promise.resolve();
    }
    var z = document.getElementById('zapis');
    return api('PUT', url, a).then(function (r) {
      if (z) z.textContent = 'Zapisano ' + new Date().toLocaleTimeString('pl-PL', { hour: '2-digit', minute: '2-digit', second: '2-digit' });
      return r;
    }).catch(function (e) { E && (E.brudny = true); if (z) z.textContent = 'Błąd zapisu!'; throw e; });
  }

  function zakonczEgzamin() {
    modal('<h3>Zakończyć egzamin?</h3><p>Po zakończeniu nie będzie można zmieniać odpowiedzi.</p>' +
      '<div class="akcje"><button class="btn" data-nie>Wróć do pracy</button><button class="btn primary" data-tak>Zakończ</button></div>',
      function (t, z) {
        t.querySelector('[data-nie]').onclick = z;
        t.querySelector('[data-tak]').onclick = function () {
          z(); E.a.zakonczono = teraz(); E.brudny = true;
          try { localStorage.removeItem('hgt-szkic-' + E.a.zadanie_id + '-' + E.a.podejscie_id); } catch (e) { /* brak */ }
          zapisz().then(function () {
            rysujEgzamin();
            if (S.egz) { drukujEgzamin(); return; }
            var ids = [E.a.zadanie_id, E.a.podejscie_id];
            modal('<h3>Egzamin zakończony</h3><p>Czas pracy: <b>' + fmtCzas(E.a.czas_s) + '</b>.</p>' +
              '<p>Zapisz plik z odpowiedziami i przekaż go nauczycielowi do sprawdzenia.</p>' +
              '<div class="akcje"><button class="btn" data-pozniej>Później</button><button class="btn primary" data-plik>Zapisz plik dla nauczyciela</button></div>',
              function (t, zam) {
                t.querySelector('[data-pozniej]').onclick = zam;
                t.querySelector('[data-plik]').onclick = function () { zam(); eksportuj(ids); };
              });
          });
        };
      });
  }

  // ---------------- ocenianie ----------------
  var O = null;

  function ocena(zid, pid) {
    stopEgzamin();
    Promise.all([api('GET', '/api/zadanie/' + zid), api('GET', '/api/klucz/' + zid), api('GET', '/api/odpowiedz/' + zid + '/' + pid),
      api('GET', '/api/ocena/' + zid + '/' + pid).catch(function () { return null; })])
      .then(function (w) {
        O = { z: w[0], k: w[1], a: w[2], rez: w[0].druki[0].id,
          o: w[3] || { format: 'hgt-ocena/1', zadanie_id: zid, podejscie_id: pid, oceniajacy: 'nauczyciel', punkty: {}, komentarze: {} } };
        rysujOcene();
      }).catch(function (e) {
        info('Błąd', esc(e.message));
      });
  }

  function podsumujOcene() {
    var max = 0, suma = 0, per = {};
    O.k.rezultaty.forEach(function (r) {
      var s = 0; r.kryteria.forEach(function (c) { if (O.o.punkty[c.id] === 1) s++; });
      per[r.id] = { s: s, max: r.kryteria.length }; suma += s; max += r.kryteria.length;
    });
    var ocenione = Object.keys(O.o.punkty).length;
    return { suma: suma, max: max, per: per, procent: max ? Math.round(suma * 1000 / max) / 10 : 0, prog: O.k.prog_procent || 75, ocenione: ocenione };
  }

  function rysujOcene() {
    var z = O.z;
    $app.innerHTML = '<div class="egzamin"><div class="top"><button class="btn small" data-wroc>← Zadania</button>' +
      '<div class="tytul">Ocena: ' + esc(z.numer + ' · ' + z.tytul) + ' · ' + esc(O.a.uczen || 'zdający') + ' · ' + esc(nazwaPodejscia({ id: O.a.podejscie_id })) +
      ' · czas pracy ' + fmtCzas(O.a.czas_s) + (O.a.zakonczono ? '' : ' · NIEZAKOŃCZONE') + '</div>' +
      '<button class="btn small" data-kluczpdf>Klucz PDF</button><button class="btn small primary" data-wydruk>Wydruk po sprawdzeniu</button>' +
      '<span class="zapis" id="zapis"></span><div class="wynik" id="wynik"></div></div>' +
      '<div class="panele"><div class="panel"><div class="zakladki" id="zl"></div><div class="przewijak do-uwag" id="lewy"></div></div>' +
      '<div class="panel"><div class="zakladki" id="zp"><button class="on">Kryteria oceniania</button></div><div class="przewijak" id="prawy"></div></div></div></div>';
    $app.querySelector('[data-wroc]').onclick = start;
    $app.querySelector('[data-kluczpdf]').onclick = function () { window.open('/api/plik/' + z.id + '/klucz.pdf', '_blank'); };
    $app.querySelector('[data-wydruk]').onclick = oknoWydruku;
    document.getElementById('lewy').addEventListener('click', function (e) {
      var el = e.target.closest('[data-pk]'); if (el) uwagaDoPola(el.getAttribute('data-pk'));
    });
    rysujRezultat();
  }

  // Uwaga egzaminatora przypięta do konkretnego pola druku (na wydruku: pole na czerwono + komentarz „odręczny”)
  function uwagaDoPola(key) {
    O.o.uwagi_pola = O.o.uwagi_pola || {};
    var et = (HGT.etykiety(O.z).find(function (x) { return x[0] === key; }) || [key, key])[1];
    var wart = O.a.odpowiedzi[key];
    modal('<h3>Uwaga egzaminatora</h3><p class="info">' + esc(et) + '<br>Odpowiedź: <b>' + (wart ? esc(wart) : '—') + '</b></p>' +
      '<textarea rows="3" data-t placeholder="np. zła stawka – powinno być 70,00 zł"></textarea>' +
      '<div class="akcje">' + (O.o.uwagi_pola[key] ? '<button class="btn danger" data-usun>Usuń uwagę</button>' : '') +
      '<button class="btn" data-anuluj>Anuluj</button><button class="btn primary" data-ok>Zapisz</button></div>',
      function (t, zam) {
        var ta = t.querySelector('[data-t]'); ta.value = O.o.uwagi_pola[key] || ''; ta.focus();
        var koniec = function (txt) {
          if (txt) O.o.uwagi_pola[key] = txt; else delete O.o.uwagi_pola[key];
          zam(); var l = document.getElementById('lewy'), st = l.scrollTop; zapiszOcene(); rysujRezultat(); l.scrollTop = st;
        };
        t.querySelector('[data-ok]').onclick = function () { koniec(ta.value.trim()); };
        t.querySelector('[data-anuluj]').onclick = zam;
        var u = t.querySelector('[data-usun]'); if (u) u.onclick = function () { koniec(''); };
        t.addEventListener('keydown', function (e) { if (e.key === 'Escape') zam(); if (e.key === 'Enter' && e.ctrlKey) koniec(ta.value.trim()); });
      });
  }

  function oknoWydruku() {
    var w = O.o.wydruk || {}, p = podsumujOcene();
    var pole = function (id, et, v) { return '<label>' + et + '<input data-w="' + id + '" value="' + esc(v || '') + '"></label>'; };
    var chk = function (id, et, v) { return '<label class="chk"><input type="checkbox" data-c="' + id + '"' + (v !== false ? ' checked' : '') + '> ' + et + '</label>'; };
    modal('<h3>Wydruk arkusza po sprawdzeniu</h3>' +
      (p.ocenione < p.max ? '<p class="blad">Ocenione ' + p.ocenione + ' z ' + p.max + ' kryteriów – nieocenione będą oznaczone na wydruku.</p>' : '') +
      pole('imie_nazwisko', 'Imię i nazwisko zdającego', w.imie_nazwisko || O.a.uczen) + pole('klasa', 'Klasa', w.klasa) +
      pole('szkola', 'Szkoła', w.szkola) + pole('egzaminator', 'Podpis egzaminatora', w.egzaminator) +
      chk('materialy', 'Dołącz polecenie i materiały', w.materialy) + chk('karta', 'Dołącz kartę oceny (kryteria z punktami)', w.karta) +
      chk('pismo', 'Odpowiedzi ucznia „pismem odręcznym” (niebieski długopis)', w.pismo) +
      '<div class="blad" data-blad></div><div class="akcje"><button class="btn" data-anuluj>Anuluj</button><button class="btn primary" data-ok>Utwórz PDF</button></div>',
      function (t, zam) {
        t.querySelector('[data-anuluj]').onclick = zam;
        var ok = t.querySelector('[data-ok]');
        ok.onclick = function () {
          var opc = {};
          t.querySelectorAll('[data-w]').forEach(function (i) { opc[i.getAttribute('data-w')] = i.value.trim(); });
          t.querySelectorAll('[data-c]').forEach(function (i) { opc[i.getAttribute('data-c')] = i.checked; });
          O.o.wydruk = opc; zapiszOcene();
          ok.disabled = true; ok.textContent = 'Tworzę PDF…';
          setTimeout(function () {
            api('POST', '/api/wydruk/' + O.z.id + '/' + O.a.podejscie_id, opc).then(function (r) {
              zam(); window.open('/api/wydruki/' + encodeURIComponent(r.nazwa), '_blank');
              info('Wydruk gotowy', 'Plik PDF zapisano w:<br><code style="word-break:break-all">' + esc(r.plik) + '</code>');
            }).catch(function (e) { ok.disabled = false; ok.textContent = 'Utwórz PDF'; t.querySelector('[data-blad]').textContent = e.message; });
          }, 400);
        };
      });
  }

  function rysujRezultat() {
    var z = O.z, p = podsumujOcene();
    document.getElementById('zl').innerHTML = z.druki.map(function (d) {
      var x = p.per[d.id] || { s: 0, max: 0 };
      return '<button class="' + (O.rez === d.id ? 'on' : '') + '" data-r="' + d.id + '">' + esc(d.id.replace('R', 'R.')) + ' (' + x.s + '/' + x.max + ')</button>';
    }).join('');
    document.querySelectorAll('#zl [data-r]').forEach(function (b) { b.onclick = function () { O.rez = b.getAttribute('data-r'); rysujRezultat(); }; });
    var d = z.druki.find(function (x) { return x.id === O.rez; });
    document.getElementById('lewy').innerHTML = '<p class="info uwagi-hint">Kliknij pole, aby dopisać uwagę egzaminatora. Sekcje powiązane z kryteriami ocenionymi na 0 pkt są zaznaczone na czerwono (tak samo na wydruku).</p>' +
      HGT.druk(d, 'view', O.a.odpowiedzi, O.o.uwagi_pola, { bledy: (O.k.rezultaty.find(function (x) { return x.id === O.rez; }) || { kryteria: [] })
        .kryteria.filter(function (c) { return O.o.punkty[c.id] === 0; }) });
    var r = O.k.rezultaty.find(function (x) { return x.id === O.rez; });
    var h = '<h2 class="druk-tytul">' + esc(r.id.replace('R', 'R.') + ' ' + r.nazwa) + '</h2>' +
      '<div style="margin-bottom:10px;display:flex;gap:8px"><button class="btn small" data-wsz="1">Wszystkie: spełnia</button><button class="btn small" data-wsz="0">Wszystkie: nie spełnia</button></div>';
    r.kryteria.forEach(function (c) {
      var v = O.o.punkty[c.id];
      h += '<div class="kryterium ' + (v === 1 ? 'tak' : v === 0 ? 'nie' : '') + '" data-c="' + esc(c.id) + '"><div class="kr-gora"><div class="kr-id">' + esc(c.id) +
        '</div><div class="kr-opis">' + HGT.fmt(c.opis) + (c.uwaga ? '<div class="kr-uwaga">' + HGT.fmt(c.uwaga) + '</div>' : '') +
        '</div><div class="kr-btn"><button class="t' + (v === 1 ? ' on' : '') + '" data-v="1" title="Spełnia">1</button><button class="n' + (v === 0 ? ' on' : '') +
        '" data-v="0" title="Nie spełnia">0</button></div></div><input class="kom" placeholder="Komentarz (opcjonalnie)" value="' + esc(O.o.komentarze[c.id] || '') + '"></div>';
    });
    if (r.uwagi) h += '<p class="uwaga">' + HGT.fmt(r.uwagi) + '</p>';
    var el = document.getElementById('prawy');
    el.innerHTML = h;
    el.querySelectorAll('.kryterium').forEach(function (k) {
      var id = k.getAttribute('data-c');
      k.querySelectorAll('[data-v]').forEach(function (b) {
        b.onclick = function () { O.o.punkty[id] = +b.getAttribute('data-v'); zapiszOcene(); rysujRezultat(); };
      });
      k.querySelector('.kom').oninput = function (e) { O.o.komentarze[id] = e.target.value; zapiszOceneOpozn(); };
    });
    el.querySelectorAll('[data-wsz]').forEach(function (b) {
      b.onclick = function () { var v = +b.getAttribute('data-wsz'); r.kryteria.forEach(function (c) { O.o.punkty[c.id] = v; }); zapiszOcene(); rysujRezultat(); };
    });
    rysujWynik(p);
  }

  function rysujWynik(p) {
    var w = document.getElementById('wynik'); if (!w) return;
    var zdany = p.procent >= p.prog;
    w.innerHTML = '<span>Ocenione: ' + p.ocenione + '/' + p.max + '</span><span class="pkt">' + p.suma + '/' + p.max + ' pkt (' + String(p.procent).replace('.', ',') + '%)</span>' +
      (p.ocenione === p.max ? '<span class="' + (zdany ? 'zdany' : 'niezdany') + '">' + (zdany ? 'ZDANY' : 'NIEZDANY') + ' (próg ' + p.prog + '%)</span>' : '');
  }

  var opozn = null;
  function zapiszOceneOpozn() { clearTimeout(opozn); opozn = setTimeout(zapiszOcene, 800); }
  function zapiszOcene() {
    var p = podsumujOcene();
    O.o.data = teraz(); O.o.suma = p.suma; O.o.max = p.max; O.o.procent = p.procent;
    O.o.wynik = p.ocenione === p.max ? (p.procent >= p.prog ? 'zdany' : 'niezdany') : 'w trakcie oceniania';
    O.o.wg_rezultatow = p.per;
    api('PUT', '/api/ocena/' + O.z.id + '/' + O.a.podejscie_id, O.o).then(function () {
      var z = document.getElementById('zapis'); if (z) z.textContent = 'Ocena zapisana';
    }).catch(function (e) { info('Błąd zapisu oceny', esc(e.message)); });
  }

  window.HGTApp = { api: api, modal: modal, info: info, start: start, pobierzBlob: pobierzBlob };
  start();
})();
