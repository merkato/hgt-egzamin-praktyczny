/* Wspólny renderer arkusza HGT.07 – używany w aplikacji (tryb 'edit' i 'view') oraz do druku PDF ('print'). */
(function (global) {
  'use strict';

  var NIEZALEZNOSC = 'Program nie jest w żaden sposób związany z Centralną Komisją Egzaminacyjną (CKE) ani z okręgowymi komisjami egzaminacyjnymi, nie jest aplikacją oficjalną i nie jest zatwierdzony do użytku podczas egzaminu.';
  var ARKUSZE = 'Arkusze są autorskie – jedynie wzorowane na arkuszach egzaminacyjnych z lat ubiegłych; nie są materiałami CKE i nie stanowią oficjalnych rekomendacji. Nazwy firm, osoby, ceny i dane kontaktowe są fikcyjne.';

  function esc(s) {
    return String(s == null ? '' : s)
      .replace(/&/g, '&amp;').replace(/</g, '&lt;').replace(/>/g, '&gt;').replace(/"/g, '&quot;');
  }
  // Tekst z materiałów: escapowanie + **pogrubienie** + <br>
  function fmt(s) {
    return esc(s).replace(/&lt;br&gt;/g, '<br>').replace(/\*\*(.+?)\*\*/g, '<b>$1</b>');
  }

  // ---------------- materiały ----------------
  function blok(b) {
    switch (b.typ) {
      case 'h': return '<h2>' + fmt(b.tekst) + '</h2>';
      case 'h3': return '<h3>' + fmt(b.tekst) + '</h3>';
      case 'p': return '<p class="' + esc(b.klasa || '') + '">' + fmt(b.tekst) + '</p>';
      case 'ul': return '<ul>' + b.pozycje.map(function (x) { return '<li>' + fmt(x) + '</li>'; }).join('') + '</ul>';
      case 'uwaga': return '<p class="uwaga">' + fmt(b.tekst) + '</p>';
      case 'dwukol':
        return '<div class="dwukol"><div>' + b.lewa.map(fmt).join('<br>') + '</div><div class="prawa">' +
          b.prawa.map(fmt).join('<br>') + '</div></div>';
      case 'tabela':
        return (b.tytul ? '<div class="tab-tytul">' + fmt(b.tytul) + '</div>' : '') +
          '<table class="mat"><thead><tr>' + b.naglowki.map(function (x) { return '<th>' + fmt(x) + '</th>'; }).join('') +
          '</tr></thead><tbody>' + b.wiersze.map(function (w) {
            return '<tr>' + w.map(function (x) { return '<td>' + fmt(x) + '</td>'; }).join('') + '</tr>';
          }).join('') + '</tbody></table>';
      default: return '';
    }
  }

  function material(m) {
    return '<section class="material' + (m.nowa_strona ? ' nowa-strona' : '') + '"' +
      (m.jezyk ? ' lang="' + esc(m.jezyk) + '" translate="no"' : '') + '>' +
      '<h2 class="mat-tytul">' + fmt(m.tytul) + '</h2>' + m.bloki.map(blok).join('') + '</section>';
  }

  function materialy(z) { return z.materialy.map(material).join(''); }

  function polecenie(z) {
    return '<section class="polecenie"><h2>Zadanie egzaminacyjne</h2><p>' + fmt(z.polecenie) + '</p><ul>' +
      z.rezultaty.map(function (r) { return '<li>' + fmt(r.nazwa) + ',</li>'; }).join('').replace(/,<\/li>$/, '.</li>') +
      '</ul>' + (z.uwagi_polecenia || []).map(function (u) { return '<p>' + fmt(u) + '</p>'; }).join('') + '</section>';
  }

  function odmRez(n) {
    if (n === 1) return 'rezultat';
    return (n % 10 >= 2 && n % 10 <= 4 && (n % 100 < 10 || n % 100 >= 20)) ? 'rezultaty' : 'rezultatów';
  }
  function ocenieRezultaty(z) {
    return '<section class="ocenie"><p>Czas przeznaczony na wykonanie zadania wynosi ' + z.czas_min + ' minut.</p>' +
      '<p>Ocenie podlegać będzie ' + z.rezultaty.length + ' ' + odmRez(z.rezultaty.length) + ':</p><ul>' +
      z.rezultaty.map(function (r) { return '<li>' + fmt(r.nazwa) + '</li>'; }).join('') + '</ul></section>';
  }

  // ---------------- druki ----------------
  // mode: 'edit' | 'view' | 'print' | 'wynik' (wydruk po sprawdzeniu); ans: obiekt klucz->wartość
  // UW: uwagi egzaminatora do pól (klucz pola -> tekst), ustawiane w druk()
  var UW = {};
  function uwagaPola(key) {
    var u = UW[key];
    return u ? '<div class="uw-egz">' + esc(u).replace(/\n/g, '<br>') + '</div>' : '';
  }
  // BL: kryteria ocenione na 0 pkt z wzorcami pól ({id, pola:[...]}); sekcje z tymi polami są zaznaczane na czerwono
  var BL = [];
  function pasuje(wzor, key) {
    var w = wzor.split('.'), k = key.split('.');
    if (w.length > k.length) return false;
    for (var i = 0; i < w.length; i++) {
      if (w[i] === '*' || w[i] === k[i] || (w[i] === '#' && /^\d+$/.test(k[i]))) continue;
      return false;
    }
    return true;
  }
  function wzorceBledow(c) { return (c.pola || []).filter(function (w) { return w.indexOf('.') > 0; }); }
  var wierszPusty = false;   // pusty wiersz tabeli z wolnymi wierszami – nie zaznaczamy go wzorcem z '#'
  function zBlad(key) {
    return BL.some(function (c) {
      return wzorceBledow(c).some(function (w) { return pasuje(w, key) && !(wierszPusty && w.indexOf('#') >= 0); });
    });
  }
  function zUw(key) { return (UW[key] ? ' z-uwaga' : '') + (zBlad(key) ? ' z-blad' : ''); }
  // Znacznik przy sekcji: kryteria 0 pkt dotyczące elementu (segmenty: druk.element[.dzień])
  function znacznik(segm) {
    var ids = BL.filter(function (c) {
      return wzorceBledow(c).some(function (w) {
        var x = w.split('.');
        for (var i = 0; i < segm.length && i < x.length; i++) if (x[i] !== '*' && x[i] !== segm[i]) return false;
        return true;
      });
    }).map(function (c) { return c.id; });
    return ids.length ? '<div class="egz egz-znacznik">✗ ' + esc(ids.join(', ')) + '</div>' : '';
  }

  function pole(key, mode, ans, rows, cls) {
    var v = ans && ans[key] != null ? ans[key] : '';
    rows = rows || 1;
    if (mode === 'wynik') {
      if (cls === 'data') return '<span class="pole-w data' + zUw(key) + '">' + esc(v) + '</span>' + uwagaPola(key);
      return '<div class="pole-w' + zUw(key) + '" style="min-height:' + (rows * 1.55) + 'em">' + esc(v).replace(/\n/g, '<br>') + '</div>' + uwagaPola(key);
    }
    if (mode === 'edit') {
      if (rows > 1) return '<textarea spellcheck="false" data-k="' + esc(key) + '" rows="' + rows + '" class="' + (cls || '') + '">' + esc(v) + '</textarea>';
      return '<input type="text" data-k="' + esc(key) + '" value="' + esc(v) + '" class="' + (cls || '') + '" autocomplete="off" spellcheck="false">';
    }
    if (mode === 'view') {
      return '<span class="pole-v' + zUw(key) + '" data-pk="' + esc(key) + '">' +
        (v === '' ? '<span class="pusto">—</span>' : '<span class="wart">' + esc(v).replace(/\n/g, '<br>') + '</span>') + '</span>' + uwagaPola(key);
    }
    return '<div class="puste" style="min-height:' + (rows * 1.55) + 'em"></div>';
  }

  function poleX(key, mode, ans) {
    var v = ans && ans[key] ? 'X' : '';
    if (mode === 'edit') return '<button type="button" class="xbox' + (v ? ' on' : '') + '" data-x="' + esc(key) + '">' + v + '</button>';
    if (mode === 'view') return '<span class="xview pole-v' + zUw(key) + '" data-pk="' + esc(key) + '">' + (v || '&nbsp;') + '</span>' + uwagaPola(key);
    if (mode === 'wynik') return '<span class="xprint xw' + zUw(key) + '">' + v + '</span>' + uwagaPola(key);
    return '<span class="xprint"></span>';
  }

  function elPola(d, e, mode, ans) {
    var k0 = d.id + '.' + e.id + '.';
    return (e.tytul ? '<div class="tab-tytul">' + fmt(e.tytul) + '</div>' : '') +
      '<table class="druk pola"><tbody>' + e.pola.map(function (f) {
        return '<tr><th>' + fmt(f.etykieta) + '</th><td>' + pole(k0 + f.id, mode, ans, f.wiersze) + '</td></tr>';
      }).join('') + '</tbody></table>';
  }

  function elTabela(d, e, mode, ans) {
    var k0 = d.id + '.' + e.id + '.';
    var cols = e.kolumny, n = cols.length;
    var h = (e.tytul ? '<div class="tab-tytul">' + fmt(e.tytul) + '</div>' : '') + '<table class="druk tabela"><thead><tr>' +
      cols.map(function (c) { return '<th' + (c.typ === 'x' ? ' class="kx"' : '') + '>' + fmt(c.naglowek) + '</th>'; }).join('') +
      '</tr></thead><tbody>';
    var wiersze = e.stale ? e.stale.length : e.wiersze;
    for (var i = 0; i < wiersze; i++) {
      wierszPusty = !e.stale && cols.every(function (c) { var v = ans && ans[k0 + i + '.' + c.id]; return v == null || String(v).trim() === ''; });
      h += '<tr>';
      cols.forEach(function (c, j) {
        var key = k0 + i + '.' + c.id;
        if (e.stale && j === 0) { h += '<td class="stala">' + fmt(e.stale[i]) + '</td>'; return; }
        h += '<td' + (c.typ === 'x' ? ' class="kx"' : '') + '>' + (c.typ === 'x' ? poleX(key, mode, ans) : pole(key, mode, ans, 1)) + '</td>';
      });
      h += '</tr>';
    }
    wierszPusty = false;
    (e.razem || []).forEach(function (r) {
      h += '<tr class="razem"><td colspan="' + (n - 1) + '">' + fmt(r.etykieta) + '</td><td>' + pole(k0 + r.id, mode, ans, 1) + '</td></tr>';
    });
    return h + '</tbody></table>';
  }

  function elProgram(d, e, mode, ans) {
    var h = '';
    for (var di = 1; di <= e.dni; di++) {
      var k0 = d.id + '.' + e.id + '.d' + di + '.';
      h += (mode === 'view' || mode === 'wynik' ? znacznik([d.id, e.id, 'd' + di]) : '') + '<div class="dzien' + (di > 1 && (mode === 'print' || mode === 'wynik') ? ' nowa-strona-program' : '') + '">' +
        '<table class="druk program"><thead><tr><th class="czas">Przedział czasowy</th><th>Dzień ' + di +
        ' – data: ' + (mode === 'print' ? '..............................' : pole(k0 + 'data', mode, ans, 1, 'data')) +
        '<br>Punkty programu</th></tr></thead><tbody>';
      for (var i = 0; i < e.wiersze; i++) {
        h += '<tr><td class="czas">' + pole(k0 + i + '.czas', mode, ans, 1) + '</td><td>' + pole(k0 + i + '.opis', mode, ans, 1) + '</td></tr>';
      }
      h += '</tbody></table></div>';
    }
    return h;
  }

  // Program ramowy: siatka dni (2 kolumny), w każdym dniu data i opis głównych punktów – bez godzin
  function elRamowy(d, e, mode, ans) {
    var h = '<div class="ramowy">';
    for (var di = 1; di <= e.dni; di++) {
      var k0 = d.id + '.' + e.id + '.d' + di + '.';
      var data = e.daty && e.daty[di - 1] ? esc(e.daty[di - 1]) :
        (mode === 'print' ? '....................' : pole(k0 + 'data', mode, ans, 1, 'data'));
      h += '<div class="r-dzien">' + (mode === 'view' || mode === 'wynik' ? znacznik([d.id, e.id, 'd' + di]) : '') +
        '<div class="r-nagl">Dzień ' + di + '. – ' + data + '</div>' + pole(k0 + 'tresc', mode, ans, e.wiersze || 6) + '</div>';
    }
    return h + '</div>';
  }

  // Dokument z lukami (umowa, odpowiedź na reklamację…): tekst z polami {{id:szerokość[:wiersze]}}
  var LUKA_RE = /\{\{([a-z0-9_]+)(?::(\d+))?(?::(\d+))?\}\}/g;
  function luka(key, mode, ans, szer, wiersze) {
    var v = ans && ans[key] != null ? ans[key] : '';
    var st = ' style="width:' + szer + 'ch"';
    if (wiersze > 1) {
      if (mode === 'edit') return '<textarea spellcheck="false" class="luka-blok" data-k="' + esc(key) + '" rows="' + wiersze + '">' + esc(v) + '</textarea>';
      if (mode === 'print') return '<span class="luka-blok-p" style="height:' + (wiersze * 1.7) + 'em"></span>';
      if (mode === 'view') return '<span class="pole-v luka-blok-v' + zUw(key) + '" data-pk="' + esc(key) + '">' + (v ? esc(v).replace(/\n/g, '<br>') : '<span class="pusto">—</span>') + '</span>' + uwagaPola(key);
      return '<span class="pole-w luka-blok-w' + zUw(key) + '" style="min-height:' + (wiersze * 1.6) + 'em">' + esc(v).replace(/\n/g, '<br>') + '</span>' + uwagaPola(key);
    }
    if (mode === 'edit') return '<input type="text" class="luka" data-k="' + esc(key) + '" value="' + esc(v) + '"' + st + ' autocomplete="off" spellcheck="false">';
    if (mode === 'print') return '<span class="luka-p"' + st + '></span>';
    if (mode === 'view') return '<span class="pole-v luka-v' + zUw(key) + '" data-pk="' + esc(key) + '">' + (v ? esc(v) : '……') + '</span>' + uwagaPola(key);
    return '<span class="pole-w luka-w' + zUw(key) + '" style="min-width:' + szer + 'ch">' + esc(v) + '</span>' + uwagaPola(key);
  }
  function elLuki(d, e, mode, ans) {
    var k0 = d.id + '.' + e.id + '.';
    return (e.tytul ? '<div class="luki-tytul">' + fmt(e.tytul) + '</div>' : '') + '<div class="luki">' + e.akapity.map(function (a) {
      var kl = 'lp';
      if (a.indexOf('##') === 0) { kl = 'lp srodek tytul'; a = a.slice(2); }
      else if (a.indexOf('§') === 0) kl = 'lp srodek';
      else if (a.indexOf('>>') === 0) { kl = 'lp prawo'; a = a.slice(2); }
      var out = '', last = 0, m;
      LUKA_RE.lastIndex = 0;
      while ((m = LUKA_RE.exec(a))) {
        out += fmt(a.slice(last, m.index)) + luka(k0 + m[1], mode, ans, +(m[2] || 20), +(m[3] || 1));
        last = LUKA_RE.lastIndex;
      }
      return '<p class="' + kl + '">' + out + fmt(a.slice(last)) + '</p>';
    }).join('') + '</div>';
  }

  function element(d, e, mode, ans) {
    var zn = (mode === 'view' || mode === 'wynik') && e.typ !== 'program' && e.typ !== 'ramowy' ? znacznik([d.id, e.id]) : '';
    switch (e.typ) {
      case 'ramowy': return elRamowy(d, e, mode, ans);
      case 'luki': return '<div class="el' + (zn ? ' el-blad' : '') + '">' + zn + elLuki(d, e, mode, ans) + '</div>';
      case 'pola': return '<div class="el' + (zn ? ' el-blad' : '') + '">' + zn + elPola(d, e, mode, ans) + '</div>';
      case 'tabela': return '<div class="el' + (zn ? ' el-blad' : '') + '">' + zn + elTabela(d, e, mode, ans) + '</div>';
      case 'program': return elProgram(d, e, mode, ans);
      case 'tekst': return '<p class="druk-tekst">' + fmt(e.tekst) + '</p>';
      default: return '';
    }
  }

  // uw: uwagi egzaminatora do pól; dod: {naglowek, stopka, bledy} – dodatki wydruku po sprawdzeniu,
  // bledy: kryteria ocenione na 0 pkt (z polem 'pola') – ich sekcje są zaznaczane na czerwono
  function druk(d, mode, ans, uw, dod) {
    UW = uw || {}; dod = dod || {}; BL = dod.bledy || [];
    var h = '<section class="druk-sekcja nowa-strona" data-druk="' + esc(d.id) + '"><h2 class="druk-tytul">' + fmt(d.tytul) + (dod.naglowek || '') + '</h2>' +
      d.elementy.map(function (e) { return element(d, e, mode, ans); }).join('') + (dod.stopka || '') + '</section>';
    UW = {}; BL = [];
    return h;
  }

  // Lista wszystkich pól z czytelnymi etykietami (do eksportu odpowiedzi)
  function etykiety(z) {
    var out = [];
    z.druki.forEach(function (d) {
      d.elementy.forEach(function (e) {
        var k0 = d.id + '.' + e.id + '.';
        if (e.typ === 'pola') e.pola.forEach(function (f) { out.push([k0 + f.id, d.id + ' / ' + (e.tytul ? e.tytul + ' / ' : '') + f.etykieta]); });
        if (e.typ === 'tabela') {
          var n = e.stale ? e.stale.length : e.wiersze;
          for (var i = 0; i < n; i++) e.kolumny.forEach(function (c, j) {
            if (e.stale && j === 0) return;
            var w = e.stale ? e.stale[i] : 'wiersz ' + (i + 1);
            out.push([k0 + i + '.' + c.id, d.id + ' / ' + (e.tytul || e.id) + ' / ' + w + ' / ' + c.naglowek]);
          });
          (e.razem || []).forEach(function (r) { out.push([k0 + r.id, d.id + ' / ' + (e.tytul || e.id) + ' / ' + r.etykieta]); });
        }
        if (e.typ === 'ramowy') for (var dr = 1; dr <= e.dni; dr++) {
          if (!(e.daty && e.daty[dr - 1])) out.push([k0 + 'd' + dr + '.data', d.id + ' / Dzień ' + dr + ' / data']);
          out.push([k0 + 'd' + dr + '.tresc', d.id + ' / Dzień ' + dr + ' / program dnia']);
        }
        if (e.typ === 'luki') e.akapity.forEach(function (a) {
          var m; LUKA_RE.lastIndex = 0;
          while ((m = LUKA_RE.exec(a))) out.push([k0 + m[1], d.id + ' / ' + (e.tytul ? e.tytul + ' / ' : '') + ((e.etykiety || {})[m[1]] || m[1].replace(/_/g, ' '))]);
        });
        if (e.typ === 'program') for (var di = 1; di <= e.dni; di++) {
          out.push([k0 + 'd' + di + '.data', d.id + ' / Dzień ' + di + ' / data']);
          for (var i = 0; i < e.wiersze; i++) {
            out.push([k0 + 'd' + di + '.' + i + '.czas', d.id + ' / Dzień ' + di + ' / wiersz ' + (i + 1) + ' / czas']);
            out.push([k0 + 'd' + di + '.' + i + '.opis', d.id + ' / Dzień ' + di + ' / wiersz ' + (i + 1) + ' / punkt programu']);
          }
        }
      });
    });
    return out;
  }

  // ---------------- strona tytułowa i klucz ----------------
  function okladka(z, wypelnienie) {
    return '<section class="okladka' + (wypelnienie ? ' okl-wynik' : '') + '"><div class="okl-gora"><div><b>Nazwa kwalifikacji:</b> ' + fmt(z.nazwa_kwalifikacji) +
      '<br><b>Symbol kwalifikacji:</b> ' + fmt(z.kwalifikacja) + '<br><b>Numer zadania:</b> ' + fmt(z.numer) +
      '</div><div class="okl-kod">' + fmt(z.kwalifikacja + '-' + z.numer) + '</div></div>' +
      '<h1>EGZAMIN ZAWODOWY<br><span>część praktyczna – zadanie treningowe</span></h1>' +
      '<p class="okl-tytul">' + fmt(z.tytul) + '</p><p><b>Czas trwania egzaminu: ' + z.czas_min + ' minut</b></p>' +
      (wypelnienie || '') + '<h3>Instrukcja dla zdającego</h3><ol>' + (z.instrukcja || []).map(function (x) { return '<li>' + fmt(x) + '</li>'; }).join('') +
      '</ol><p class="okl-stopka">' + ARKUSZE + ' ' + NIEZALEZNOSC + '</p></section>';
  }

  function arkusz(z) {
    return okladka(z) + '<div class="nowa-strona"></div>' + polecenie(z) + materialy(z) + ocenieRezultaty(z) +
      z.druki.map(function (d) { return druk(d, 'print', {}); }).join('');
  }

  function klucz(k, z) {
    var suma = 0;
    k.rezultaty.forEach(function (r) { suma += r.kryteria.length; });
    var prog = Math.ceil(suma * k.prog_procent / 100);
    var h = '<section class="klucz-okl"><h1>Zasady oceniania</h1><p class="okl-tytul">' + fmt(z.kwalifikacja + '-' + z.numer + ' · ' + z.tytul) +
      '</p><p>Za każde spełnione kryterium przyznaje się 1 punkt. Łącznie do zdobycia: <b>' + suma + ' pkt</b>. ' +
      'Próg zaliczenia: ' + k.prog_procent + '% – co najmniej <b>' + prog + ' pkt</b>.</p>' +
      '<p class="uwaga">Materiał wyłącznie dla oceniającego.</p><p class="okl-stopka">' + ARKUSZE + ' ' + NIEZALEZNOSC + '</p></section>';
    k.rezultaty.forEach(function (r) {
      h += '<section class="klucz-rez"><h2>' + esc(r.id.replace('R', 'R.')) + ' ' + fmt(r.nazwa) + '</h2><table class="mat klucz"><thead><tr><th>Nr</th><th>Kryterium</th></tr></thead><tbody>' +
        r.kryteria.map(function (c) {
          return '<tr><td class="nr">' + esc(c.id) + '</td><td>' + fmt(c.opis) + (c.uwaga ? '<div class="kr-uwaga">' + fmt(c.uwaga) + '</div>' : '') + '</td></tr>';
        }).join('') + '</tbody></table>' + (r.uwagi ? '<p class="uwaga">' + fmt(r.uwagi) + '</p>' : '') + '</section>';
    });
    return h;
  }

  // ---------------- wydruk po sprawdzeniu ----------------
  function dataPl(iso) { return iso ? new Date(iso).toLocaleDateString('pl-PL', { day: '2-digit', month: '2-digit', year: 'numeric' }) : ''; }
  function godzPl(iso) { return iso ? new Date(iso).toLocaleTimeString('pl-PL', { hour: '2-digit', minute: '2-digit' }) : ''; }
  function minutyPl(s) { var m = Math.round((s || 0) / 60); return (m >= 60 ? Math.floor(m / 60) + ' h ' : '') + (m % 60) + ' min'; }
  function liczba(x) { return String(x).replace('.', ','); }

  function podsumuj(k, o) {
    var pk = (o && o.punkty) || {}, suma = 0, max = 0, ocen = 0, per = {};
    k.rezultaty.forEach(function (r) {
      var s = 0;
      r.kryteria.forEach(function (c) { if (pk[c.id] === 1) s++; if (pk[c.id] === 0 || pk[c.id] === 1) ocen++; });
      per[r.id] = { s: s, max: r.kryteria.length }; suma += s; max += r.kryteria.length;
    });
    var prog = k.prog_procent || 75, proc = max ? Math.round(suma * 1000 / max) / 10 : 0;
    return { suma: suma, max: max, per: per, procent: proc, prog: prog, zdany: proc >= prog, kompletna: ocen === max };
  }

  function wiersz(et, wart, egz) {
    return '<tr><th>' + esc(et) + '</th><td><span class="' + (egz ? 'egz' : 'pole-w') + '">' + (wart || '&nbsp;') + '</span></td></tr>';
  }

  // z: zadanie, k: klucz, a: odpowiedź, o: ocena, opc: {imie_nazwisko, klasa, szkola, egzaminator, materialy, karta, pismo}
  function wydruk(z, k, a, o, opc) {
    opc = opc || {}; o = o || {};
    var pk = o.punkty || {}, km = o.komentarze || {}, uw = o.uwagi_pola || {}, p = podsumuj(k, o);
    var dataEgz = a.zakonczono || a.zapisano || a.rozpoczeto;
    var werdykt = p.kompletna ? (p.zdany ? 'ZDANY' : 'NIEZDANY') : 'ocena niepełna';
    var podpis = opc.egzaminator || 'egzaminator';

    var wyp = '<div class="okl-boksy"><table class="druk pola okl-boks"><caption>Wypełnia zdający</caption><tbody>' +
      wiersz('Imię i nazwisko', esc(opc.imie_nazwisko || a.uczen || '')) +
      wiersz('Klasa', esc(opc.klasa || '')) + wiersz('Szkoła', esc(opc.szkola || '')) +
      wiersz('Data egzaminu', esc(dataPl(dataEgz))) +
      wiersz('Godzina rozpoczęcia / zakończenia', esc(godzPl(a.rozpoczeto) + (a.zakonczono ? ' – ' + godzPl(a.zakonczono) : ''))) +
      wiersz('Czas pracy', esc(minutyPl(a.czas_s))) + '</tbody></table>' +
      '<table class="druk pola okl-boks"><caption>Wypełnia egzaminator</caption><tbody>' +
      wiersz('Liczba punktów', p.suma + ' / ' + p.max + ' pkt', true) +
      wiersz('Wynik procentowy', liczba(p.procent) + '% (próg ' + p.prog + '%)', true) +
      wiersz('Wynik', werdykt, true) +
      wiersz('Data sprawdzenia', esc(dataPl(o.data)), true) +
      wiersz('Podpis egzaminatora', '<span class="podpis-egz">' + esc(podpis) + '</span>', true) +
      '</tbody></table><div class="egz-pieczec">' + Math.round(p.procent) + '%<small>' + (p.kompletna ? (p.zdany ? 'zdał' : 'nie zdał') : '') + '</small></div></div>';

    var h = okladka(z, wyp) + (opc.materialy === false ? '' : '<div class="nowa-strona"></div>' + polecenie(z) + materialy(z) + ocenieRezultaty(z));

    z.druki.forEach(function (d) {
      var r = k.rezultaty.find(function (x) { return x.id === d.id; });
      var x = p.per[d.id], dod = {};
      if (r) dod.bledy = r.kryteria.filter(function (c) { return pk[c.id] === 0; });
      if (r && x) {
        dod.naglowek = '<span class="egz-pkt">' + x.s + '/' + x.max + ' pkt</span>';
        var lin = [];
        r.kryteria.forEach(function (c) {
          var v = pk[c.id], t = km[c.id];
          if (v === 0) lin.push('<li><b>' + esc(c.id) + '</b> – 0 pkt' + (t ? ': ' + esc(t) : '') + '</li>');
          else if (t) lin.push('<li><b>' + esc(c.id) + '</b> ✓ ' + esc(t) + '</li>');
          else if (v == null) lin.push('<li><b>' + esc(c.id) + '</b> – nie oceniono</li>');
        });
        dod.stopka = '<div class="egz-uwagi"><div class="egz">' + (lin.length ? '<ul>' + lin.join('') + '</ul>' :
          '<p>Bez zastrzeżeń – komplet punktów!</p>') + '<p class="egz-razem">' + esc(d.id.replace('R', 'R.')) + ': ' + x.s + ' / ' + x.max + ' pkt</p></div></div>';
      }
      h += druk(d, 'wynik', a.odpowiedzi || {}, uw, dod);
    });

    if (opc.karta !== false) {
      h += '<section class="karta-oceny nowa-strona"><h2 class="druk-tytul">Karta oceny</h2><p class="okl-tytul">' + fmt(z.kwalifikacja + '-' + z.numer + ' · ' + z.tytul) +
        '</p><p>Zdający: <span class="pole-w">' + esc(opc.imie_nazwisko || a.uczen || '') + '</span></p>';
      k.rezultaty.forEach(function (r) {
        var x = p.per[r.id];
        h += '<table class="mat klucz karta-tab"><thead><tr><th class="nr">Nr</th><th>' + esc(r.id.replace('R', 'R.')) + ' ' + fmt(r.nazwa) +
          '</th><th class="pkt">Pkt</th><th class="uw">Uwagi egzaminatora</th></tr></thead><tbody>' +
          r.kryteria.map(function (c) {
            var v = pk[c.id];
            return '<tr><td class="nr">' + esc(c.id) + '</td><td class="opis">' + fmt(c.opis) + '</td><td class="pkt"><span class="egz">' +
              (v === 1 ? '1' : v === 0 ? '0' : '') + '</span></td><td class="uw"><span class="egz">' + esc(km[c.id] || '') + '</span></td></tr>';
          }).join('') + '<tr class="razem"><td colspan="2">Razem ' + esc(r.id.replace('R', 'R.')) + '</td><td class="pkt"><span class="egz">' + x.s +
          '</span></td><td>z ' + x.max + ' pkt</td></tr></tbody></table>';
      });
      h += '<table class="mat karta-suma"><tbody><tr><th>Suma punktów</th><td><span class="egz">' + p.suma + ' / ' + p.max + '</span></td>' +
        '<th>Wynik</th><td><span class="egz">' + liczba(p.procent) + '% – ' + werdykt + '</span></td></tr></tbody></table>' +
        '<div class="karta-podpis"><div>Data: <span class="egz">' + esc(dataPl(o.data)) + '</span></div><div>Podpis egzaminatora: <span class="egz podpis-egz">' +
        esc(podpis) + '</span></div></div>' +
        '<p class="okl-stopka">Wydruk z programu treningowego Egzamin HGT. Ocena wystawiona w trybie treningowym – nie jest wynikiem egzaminu. ' + NIEZALEZNOSC + '</p></section>';
    }
    return h;
  }

  // ---------------- wydruk w trybie egzaminacyjnym ----------------
  // Rezultaty zdającego do dołączenia do arkusza; ocenia egzaminator tradycyjnie (bez klucza i bez punktów w programie).
  // info: {kod_arkusza, suma (SHA-256 odpowiedzi), wydrukowano}
  function wydrukEgzaminacyjny(z, a, info) {
    info = info || {};
    var suma = info.suma || '';
    var pesel = ''; for (var i = 0; i < 11; i++) pesel += '<span class="kratka"></span>';
    var stopka = '<div class="egz-naglowek">' + esc(info.kod_arkusza || (z.kwalifikacja + '-' + z.numer)) + ' · egzamin jednoosobowy' +
      ' · suma kontrolna ' + esc(suma.slice(0, 16)) + '</div>';
    var h = '<section class="egz-okladka"><div class="okl-gora"><div><b>Nazwa kwalifikacji:</b> ' + fmt(z.nazwa_kwalifikacji || '') +
      '<br><b>Symbol kwalifikacji:</b> ' + fmt(z.kwalifikacja || '') + '<br><b>Numer zadania:</b> ' + fmt(z.numer || '') +
      '</div><div class="okl-kod">' + esc(info.kod_arkusza || (z.kwalifikacja + '-' + z.numer)) + '</div></div>' +
      '<h1>EGZAMIN ZAWODOWY<br><span>część praktyczna – wydruk rezultatów</span></h1>' +
      '<p class="okl-tytul">' + fmt(z.tytul) + '</p>' +
      '<table class="druk pola egz-dane"><tbody>' +
      '<tr><th>Forma egzaminu</th><td>egzamin jednoosobowy – jedno stanowisko komputerowe, stała obecność członka zespołu nadzorującego</td></tr>' +
      '<tr><th>Data egzaminu</th><td>' + esc(dataPl(a.rozpoczeto)) + '</td></tr>' +
      '<tr><th>Godzina rozpoczęcia / zakończenia pracy w programie</th><td>' + esc(godzPl(a.rozpoczeto) + (a.zakonczono ? ' – ' + godzPl(a.zakonczono) : ' – (praca niezakończona)')) + '</td></tr>' +
      '<tr><th>Czas pracy w programie</th><td>' + esc(minutyPl(a.czas_s)) + '</td></tr>' +
      '<tr><th>Data i godzina wydruku</th><td>' + esc(dataPl(info.wydrukowano) + ' ' + godzPl(info.wydrukowano)) + '</td></tr>' +
      '<tr><th>Suma kontrolna odpowiedzi (SHA-256)</th><td class="suma">' + esc(suma) + '</td></tr>' +
      '</tbody></table>' +
      '<div class="egz-reczne"><b>Wypełnia zdający ręcznie po wydrukowaniu:</b><div class="pesel-wiersz">Numer PESEL: ' + pesel + '</div></div>' +
      '<div class="karta-podpis"><div>.......................................<br><small>podpis zdającego</small></div>' +
      '<div>.......................................<br><small>podpis członka zespołu nadzorującego</small></div></div>' +
      '<p class="okl-stopka">Wydruk rezultatów wykonanych przez zdającego w programie Egzamin HGT (tryb egzaminacyjny). ' +
      'Wydruk dołącza się do arkusza egzaminacyjnego; oceny dokonuje egzaminator według zasad oceniania. ' +
      'Suma kontrolna pozwala sprawdzić zgodność wydruku z plikiem odpowiedzi zapisanym na komputerze. ' + NIEZALEZNOSC + '</p></section>';
    z.druki.forEach(function (d) {
      h += druk(d, 'wynik', a.odpowiedzi || {}, {}, { naglowek: '', stopka: '' }).replace('<h2 class="druk-tytul">', stopka + '<h2 class="druk-tytul">');
    });
    return h;
  }

  global.HGT = {
    esc: esc, fmt: fmt, materialy: materialy, polecenie: polecenie, druk: druk, etykiety: etykiety,
    arkusz: arkusz, klucz: klucz, okladka: okladka, wydruk: wydruk, wydrukEgzaminacyjny: wydrukEgzaminacyjny, NIEZALEZNOSC: NIEZALEZNOSC, ARKUSZE: ARKUSZE, podsumuj: podsumuj, pasuje: pasuje
  };
})(window);
