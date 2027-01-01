/* happymatty.de, Startseite: der Schwarm.
   Ein Schwarm aus Lichtpunkten und kleinen Ziffern schwimmt durch ein Koordinatensystem und bildet nacheinander
   den Smiley, Funktionsgraphen aus dem Unterricht (Gerade, Parabel, zwei Geraden mit Schnittpunkt, Sinus …) und
   dazwischen freie Figuren (Spirale, Zopf, liegende Acht, Rosette). Jeder Graph stimmt im gezeichneten
   Koordinatensystem; bei den freien Figuren ruhen die Achsen. Terme und Koordinaten stehen nicht dabei: Das Bild
   ist Schmuck, ausgeschrieben wird die Mathematik in den Trainings.

   Groß (Klasse „vorhang“ an <html>): Die Bühne füllt den Bildschirm und läuft endlos, bis jemand tippt, wischt,
   scrollt oder eine Taste drückt. Dann zieht sie sich zum Band über der Startseite zusammen, der Schwarm
   schwimmt dort ruhig weiter. Groß beginnt nur, wer von außen auf die Startseite kommt; wer über das Logo
   zurückkehrt oder im Verlauf zurückgeht, sieht gleich das Band. Der runde Knopf im Band macht wieder groß.
   Bei reduzierter Bewegung steht ein ruhiges Bild. Gespeichert wird nichts, geladen wird nichts von außen. */
(function () {
  'use strict';
  var html = document.documentElement;
  var ruhig = !!(window.matchMedia && matchMedia('(prefers-reduced-motion: reduce)').matches);

  // ---- Vor dem ersten Bild entscheiden: groß oder Band?
  function vonAussen() {
    try {
      var nav = performance.getEntriesByType && performance.getEntriesByType('navigation')[0];
      if (nav && nav.type === 'back_forward') return false;
      if (!document.referrer) return true;
      return !/(^|\.)happymatty\.de$/.test(new URL(document.referrer).hostname);
    } catch (e) { return true; }
  }
  var grossStart = window.HM_GROSS === undefined ? vonAussen() : !!window.HM_GROSS;
  if (grossStart && !ruhig) html.classList.add('vorhang', 'auftakt');
  // In einen Rahmen eingebettet kommen am iPad beim Wischen keine Berührungsereignisse an, nur das Rollen. Dort lässt sich
  // unter der großen Bühne deshalb unsichtbar rollen (Klasse „rahmen“, stil/basis.css), und das Rollen löst sie auf.
  var imRahmen = false; try { imRahmen = window.self !== window.top; } catch (e) { imRahmen = true; }
  if (imRahmen) html.classList.add('rahmen');

  function bereit(f) { if (document.readyState === 'loading') document.addEventListener('DOMContentLoaded', f); else f(); }

  var aktuell = null;      // die laufende Bühne: { band, ende }
  function start() {
    if (aktuell) aktuell.ende();
    var buehne = document.getElementById('buehne'), leinwand = document.getElementById('schwarm');
    if (!buehne || !leinwand || !leinwand.getContext) { html.classList.remove('vorhang', 'auftakt'); return; }
    var ctx = leinwand.getContext('2d'), tot = false;

    // ---- Maße
    var W = 0, H = 0, dpr = 1, einheit = 60, ox = 0, oy = 0, g = 0, hBand = 248;
    var guete = 2;      // höchste Pixeldichte der Leinwand; sinkt, wenn ein Gerät die Bilder nicht schafft (siehe bild)
    function messen() {
      var r = buehne.getBoundingClientRect();
      var w = Math.max(1, Math.round(r.width)), h = Math.max(1, Math.round(r.height));
      var d = Math.min(guete, window.devicePixelRatio || 1);
      if (w !== W || h !== H || d !== dpr) {
        W = w; H = h; dpr = d;
        leinwand.width = Math.round(W * dpr); leinwand.height = Math.round(H * dpr);
      }
      var hVoll = window.innerHeight || H;
      if (!html.classList.contains('vorhang') && H < hVoll * 0.6) hBand = H;
      g = Math.max(0, Math.min(1, (H - hBand) / Math.max(1, hVoll - hBand)));        // 0 Band … 1 groß
      var eGross = Math.max(34, Math.min(96, Math.min(W / 13, hVoll / 9)));
      var eBand = Math.max(26, Math.min(44, hBand / 6.2));
      einheit = eBand + (eGross - eBand) * g;
      ox = W / 2; oy = H * (0.5 - 0.1 * g);
    }

    // ---- Formen
    // Smiley: die drei Flächen des Symbols (_werkzeuge/symbol.svg, 0 bis 100), als Punktwolke abgetastet
    var SMILEY = [
      'M20.3 69.82C20.86 70.39 21.42 70.74 22.04 71.18C22.66 71.63 23.33 72.09 24 72.5C24.66 72.92 25.34 73.31 26.03 73.68C26.72 74.05 27.42 74.39 28.12 74.71C28.82 75.04 29.53 75.34 30.24 75.62C30.95 75.91 31.65 76.17 32.36 76.44C33.07 76.7 33.78 76.96 34.5 77.2C35.21 77.45 35.93 77.67 36.65 77.9C37.37 78.12 38.09 78.34 38.82 78.54C39.56 78.75 40.29 78.94 41.03 79.12C41.78 79.3 42.52 79.46 43.28 79.6C44.05 79.74 44.84 79.87 45.65 79.96C46.45 80.04 47.29 80.1 48.12 80.11C48.94 80.12 49.79 80.1 50.62 80.02C51.46 79.95 52.31 79.83 53.14 79.66C53.97 79.49 54.79 79.27 55.59 79.02C56.39 78.76 57.18 78.46 57.94 78.13C58.7 77.8 59.44 77.42 60.15 77.03C60.86 76.63 61.54 76.2 62.2 75.77C62.86 75.33 63.48 74.87 64.1 74.4C64.71 73.93 65.31 73.45 65.89 72.96C66.47 72.48 67.02 71.98 67.58 71.48C68.14 70.97 68.7 70.46 69.24 69.93C69.78 69.4 70.31 68.85 70.81 68.29C71.32 67.73 71.81 67.17 72.28 66.58C72.75 66 73.21 65.41 73.66 64.8C74.1 64.19 74.52 63.56 74.93 62.93C75.33 62.29 75.71 61.63 76.07 60.97C76.43 60.3 76.77 59.62 77.08 58.94C77.39 58.25 77.68 57.56 77.95 56.86C78.22 56.17 78.46 55.46 78.7 54.76C78.93 54.06 79.15 53.36 79.35 52.66C79.56 51.96 79.76 51.26 79.95 50.56C80.14 49.86 80.32 49.17 80.5 48.47C80.69 47.78 80.86 47.07 81.04 46.39C81.22 45.7 81.51 44.98 81.56 44.35C81.61 43.72 81.57 43.11 81.34 42.61C81.1 42.11 80.63 41.61 80.15 41.35C79.67 41.08 79 40.96 78.46 41.03C77.92 41.09 77.31 41.39 76.92 41.75C76.53 42.12 76.33 42.66 76.11 43.23C75.89 43.8 75.8 44.54 75.61 45.16C75.42 45.79 75.21 46.39 74.98 46.98C74.75 47.58 74.49 48.16 74.22 48.73C73.95 49.31 73.67 49.87 73.37 50.42C73.08 50.97 72.77 51.51 72.45 52.04C72.14 52.57 71.81 53.08 71.47 53.58C71.14 54.09 70.8 54.58 70.44 55.06C70.09 55.54 69.73 56.01 69.36 56.47C68.99 56.93 68.61 57.38 68.21 57.82C67.82 58.26 67.42 58.69 67 59.11C66.59 59.53 66.16 59.95 65.73 60.35C65.29 60.75 64.84 61.15 64.38 61.52C63.93 61.9 63.47 62.26 62.99 62.6C62.52 62.95 62.03 63.27 61.53 63.6C61.03 63.92 60.51 64.24 59.99 64.54C59.48 64.84 58.96 65.12 58.44 65.39C57.92 65.67 57.39 65.93 56.88 66.17C56.36 66.42 55.85 66.66 55.34 66.88C54.83 67.1 54.32 67.31 53.82 67.51C53.31 67.72 52.81 67.92 52.3 68.11C51.79 68.29 51.29 68.47 50.77 68.64C50.26 68.8 49.74 68.96 49.2 69.1C48.67 69.25 48.12 69.38 47.57 69.5C47.01 69.62 46.45 69.72 45.87 69.81C45.28 69.89 44.68 69.96 44.07 70C43.46 70.05 42.83 70.08 42.2 70.08C41.58 70.09 40.95 70.08 40.32 70.04C39.7 69.99 39.07 69.93 38.45 69.83C37.84 69.73 37.22 69.61 36.61 69.45C36.01 69.29 35.41 69.1 34.83 68.88C34.25 68.65 33.68 68.39 33.13 68.11C32.57 67.82 32.04 67.51 31.52 67.18C31.01 66.85 30.51 66.5 30.03 66.14C29.54 65.78 29.07 65.4 28.62 65.02C28.16 64.64 27.73 64.27 27.27 63.86C26.81 63.45 26.58 62.93 25.85 62.57C25.13 62.22 23.87 61.7 22.92 61.72C21.97 61.75 20.87 62.17 20.15 62.73C19.43 63.29 18.82 64.23 18.57 65.08C18.33 65.92 18.39 67 18.68 67.79C18.97 68.58 19.74 69.25 20.3 69.82Z',
      'M37.29 35.76C37.56 37.6 37.39 39.73 36.91 41.18C36.42 42.64 35.41 43.9 34.36 44.49C33.32 45.09 31.78 45.39 30.62 44.75C29.45 44.12 28.06 42.33 27.36 40.7C26.66 39.06 26.35 36.77 26.4 34.95C26.45 33.13 26.85 30.98 27.65 29.79C28.46 28.59 29.95 27.71 31.23 27.76C32.5 27.81 34.28 28.76 35.29 30.09C36.3 31.42 37.03 33.91 37.29 35.76Z',
      'M62.47 26.52C63.15 28.21 63.45 30.55 63.23 32.16C63.01 33.78 62.17 35.4 61.16 36.23C60.14 37.06 58.54 37.53 57.13 37.13C55.71 36.73 53.72 35.38 52.68 33.81C51.64 32.24 51.06 29.61 50.89 27.73C50.73 25.86 51.03 23.85 51.7 22.55C52.37 21.24 53.67 19.97 54.92 19.89C56.17 19.8 57.93 20.95 59.19 22.05C60.44 23.16 61.8 24.84 62.47 26.52Z'
    ];
    var wolke = null;     // [{x,y,teil}] in Einheiten des Symbols (−50…50, y nach oben)
    function smileyWolke() {
      if (wolke) return wolke;
      wolke = [];
      try {
        var c = document.createElement('canvas'), k = 3; c.width = c.height = 100 * k;
        var x = c.getContext('2d', { willReadFrequently: true });
        for (var t = 0; t < SMILEY.length; t++) {
          x.clearRect(0, 0, c.width, c.height);
          x.setTransform(k, 0, 0, k, 0, 0); x.fill(new Path2D(SMILEY[t])); x.setTransform(1, 0, 0, 1, 0, 0);
          var d = x.getImageData(0, 0, c.width, c.height).data;
          for (var py = 0; py < c.height; py += 2) for (var px = 0; px < c.width; px += 2)
            if (d[(py * c.width + px) * 4 + 3] > 128) wolke.push({ x: px / k - 50, y: 50 - py / k, teil: t });
        }
      } catch (e) { wolke = []; }
      for (var i = wolke.length - 1; i > 0; i--) { var j = Math.floor(Math.random() * (i + 1)), h = wolke[i]; wolke[i] = wolke[j]; wolke[j] = h; }
      return wolke;
    }

    // Graphen: Funktion und besondere Punkte (x, y) als kleine Ringe. Kein Term und keine Beschriftung der Punkte:
    // Das Bild zeigt nur, dass hier Mathematik ist; ausgeschrieben wird sie in den Trainings.
    // Figuren: frei geformt, ohne Achsen. „kurven“ sind geschlossene Linien, die den Platz um den Ursprung füllen
    // (t von 0 bis 1, a und b: halbe Breite und Höhe des freien Platzes in Einheiten), „teile“ Graphen wie oben.
    // „gross“: nur auf der großen Bühne; im Band stünde die Form genau hinter der Überschrift oder wäre zu dünn besetzt.
    // „viele“: nur mit vielen Teilchen, also nicht am Handy; dort ließe sich die Form nicht mehr lesen.
    var ZWEI_PI = 6.283185307;
    function spirale(t, a, b) {            // Doppelspirale: auf einem Arm hinaus, außen einen halben Kreis, auf dem anderen zurück
      var R = Math.min(a, b), TH = ZWEI_PI * 1.75, u = t * (2 * TH + Math.PI), r, w;
      if (u < TH) { r = R * u / TH; w = u; }
      else if (u < TH + Math.PI) { r = R; w = u; }
      else { w = 2 * TH + Math.PI - u; r = -R * w / TH; }
      return [r * Math.cos(w), r * Math.sin(w)];
    }
    function acht(t, a, b) {               // liegende Acht (Lemniskate)
      var A = Math.min(a, b * 2.6), w = t * ZWEI_PI, n = 1 + Math.sin(w) * Math.sin(w);
      return [A * Math.cos(w) / n, A * Math.sin(w) * Math.cos(w) / n];
    }
    function kreis(i) {                    // Rosette wie mit dem Zirkel: ein Kreis in der Mitte (i = 0), sechs gleich große darum
      return function (t, a, b) {
        var r = Math.min(a, b) / 2, m = i ? r : 0, v = (i - 1) * ZWEI_PI / 6 + ZWEI_PI / 12, w = t * ZWEI_PI + v;
        return [m * Math.cos(v) + r * Math.cos(w), m * Math.sin(v) + r * Math.sin(w)];
      };
    }
    function welle(phase) { return function (x) { return 1.15 * Math.sin(0.78 * x + phase); }; }
    var SZENEN = [
      { art: 'smiley', dauer: 10, gross: true },
      { art: 'graph', dauer: 13, teile: [function (x) { return 0.5 * x + 1; }] },
      { art: 'graph', dauer: 14, teile: [function (x) { return 0.5 * x * x - 2; }],
        punkte: [[-2, 0], [2, 0]] },
      { art: 'figur', dauer: 15, kurven: [spirale], gross: true },
      { art: 'graph', dauer: 14,
        teile: [function (x) { return 0.5 * x + 1; }, function (x) { return -x + 4; }], punkte: [[2, 2]] },
      { art: 'figur', dauer: 14, teile: [welle(0), welle(ZWEI_PI / 3), welle(2 * ZWEI_PI / 3)], gross: true },
      { art: 'graph', dauer: 14, teile: [function (x) { return -0.5 * x * x + 2; }],
        punkte: [[0, 2]] },
      { art: 'figur', dauer: 14, kurven: [acht] },
      { art: 'graph', dauer: 14, teile: [function (x) { return 0.25 * x * x * x - x; }],
        punkte: [[-2, 0], [0, 0], [2, 0]] },
      { art: 'figur', dauer: 15, kurven: [kreis(0), kreis(1), kreis(2), kreis(3), kreis(4), kreis(5), kreis(6)], gross: true, viele: true },
      { art: 'graph', dauer: 15, teile: [function (x) { return 1.5 * Math.sin(x); }] }
    ];
    var PARABEL = 2;       // das ruhige Bild

    // Tabelle eines Graphen: gleichmäßig nach Bogenlänge, nur der sichtbare Teil (plus Rand)
    function tabelle(f) {
      var xMin = -ox / einheit - 1.2, xMax = (W - ox) / einheit + 1.2;
      var yMax = oy / einheit + 1.2, yMin = -(H - oy) / einheit - 1.2;
      var n = 420, pts = [], L = 0, vor = null;
      for (var i = 0; i <= n; i++) {
        var x = xMin + (xMax - xMin) * i / n, y = f(x);
        if (isFinite(y) && y >= yMin && y <= yMax) {
          if (vor) L += Math.hypot(x - vor[0], y - vor[1]); else if (pts.length) L += 0.0001;
          pts.push([x, y, L, vor ? 0 : 1]); vor = [x, y];
        } else vor = null;
      }
      return { pts: pts, L: L };
    }
    // Tabelle einer freien Kurve: geschlossen, um den Ursprung, so groß wie der freie Platz
    function tabelleKurve(k) {
      var a = Math.min(ox, W - ox) / einheit - 0.9, b = Math.min(oy, H - oy) / einheit - (g > 0.5 ? 1.2 : 0.45);
      a = Math.max(1, Math.min(6.2, a)); b = Math.max(1, Math.min(3.5, b));
      var n = 900, pts = [], L = 0, vor = null;
      for (var i = 0; i <= n; i++) {
        var p = k(i / n, a, b);
        if (vor) L += Math.hypot(p[0] - vor[0], p[1] - vor[1]);
        pts.push([p[0], p[1], L, 0]); vor = p;
      }
      return { pts: pts, L: L };
    }
    function aufGraph(tab, s, aus) {       // s in 0…1 → Punkt und Richtung quer dazu
      var pts = tab.pts; if (pts.length < 2) { aus.x = 0; aus.y = 0; aus.nx = 0; aus.ny = 1; return; }
      var ziel = s * tab.L, lo = 0, hi = pts.length - 1;
      while (hi - lo > 1) { var m = (lo + hi) >> 1; if (pts[m][2] <= ziel) lo = m; else hi = m; }
      var a = pts[lo], b = pts[hi];
      if (b[3]) { aus.x = a[0]; aus.y = a[1]; aus.nx = 0; aus.ny = 1; return; }     // Lücke zwischen zwei Ästen
      var d = b[2] - a[2] || 1, q = (ziel - a[2]) / d, dx = b[0] - a[0], dy = b[1] - a[1], l = Math.hypot(dx, dy) || 1;
      aus.x = a[0] + dx * q; aus.y = a[1] + dy * q; aus.nx = -dy / l; aus.ny = dx / l;
    }

    // ---- Teilchen: hinten und in der Mitte Lichtpunkte, vorn kleine Ziffern wie mit Kreide geschrieben
    var FARBEN = ['255,255,255', '176,224,255', '196,236,176', '222,200,244', '255,214,170'];
    var ZEICHEN = '0123456789';
    var T = [], nMax = 0;
    function zufall(a, b) { return a + Math.random() * (b - a); }
    function gauss() { return (Math.random() + Math.random() + Math.random() + Math.random() - 2) / 1.1547; }   // ≈ Normalverteilung
    function teilchen(n) {
      while (T.length < n) {
        var rand = Math.floor(Math.random() * 4), x, y;      // kommt von einem Rand herein
        if (rand === 0) { x = zufall(0, W); y = -30; } else if (rand === 1) { x = W + 30; y = zufall(0, H); }
        else if (rand === 2) { x = zufall(0, W); y = H + 30; } else { x = -30; y = zufall(0, H); }
        var r = Math.random(), ebene = r < 0.17 ? 2 : (r < 0.6 ? 1 : 0);
        var abseits = ebene < 2 && Math.random() < 0.1;      // nur Lichtpunkte streunen; verstreute Ziffern läse man als Beschriftung
        T.push({ x: x, y: y, px: x, py: y, vx: 0, vy: 0, s: Math.random(), quer: gauss() * (abseits ? 0.42 : 0.1),
          tempo: zufall(0.8, 1.25), agil: zufall(2.2, 4.4), ebene: ebene,
          farbe: Math.random() < 0.62 ? 0 : 1 + Math.floor(Math.random() * (FARBEN.length - 1)),
          zeichen: Math.floor(Math.random() * ZEICHEN.length), gr: zufall(0.85, 1.25), phase: Math.random() * 6.283 });
      }
      nMax = n;
    }
    // Ziffern einmal vorzeichnen (je Farbe eine Zeile), danach nur noch als Bild setzen
    var atlas = null, ZELLE = 48;
    function atlasBauen() {
      var c = document.createElement('canvas'); c.width = ZELLE * ZEICHEN.length; c.height = ZELLE * FARBEN.length;
      var x = c.getContext('2d'); x.textAlign = 'center'; x.textBaseline = 'middle'; x.font = '38px "Indie Flower", cursive';
      for (var f = 0; f < FARBEN.length; f++) { x.fillStyle = 'rgb(' + FARBEN[f] + ')';
        for (var z = 0; z < ZEICHEN.length; z++) x.fillText(ZEICHEN[z], ZELLE * (z + 0.5), ZELLE * (f + 0.55)); }
      atlas = c;
    }
    atlasBauen();
    if (document.fonts && document.fonts.load) document.fonts.load('38px "Indie Flower"').then(atlasBauen, function () {});

    // ---- Ablauf
    var szene = null, nr = -1, seit = 0, tabs = [], zeit = 0;
    function platz(n) {                    // welche Szene wirklich kommt: manche nur groß, der Smiley nur, wenn er sich zeichnen ließ
      for (var i = 0; i < SZENEN.length; i++, n++) {
        if (n >= SZENEN.length) n = 0;
        var z = SZENEN[n];
        if (!(z.gross && g < 0.6) && !(z.viele && nMax < 700) && !(z.art === 'smiley' && !smileyWolke().length)) return n;
      }
      return 1;
    }
    function naechste(auf) {
      nr = platz(auf === undefined ? nr + 1 : auf);
      szene = SZENEN[nr]; seit = 0; tabs = [];
    }
    function tabellen() {
      var i; tabs = [];
      if (szene.teile) for (i = 0; i < szene.teile.length; i++) tabs.push(tabelle(szene.teile[i]));
      if (szene.kurven) for (i = 0; i < szene.kurven.length; i++) tabs.push(tabelleKurve(szene.kurven[i]));
      einsOrt();
    }

    // ---- Freier Platz für die „1“ an der y-Achse
    // Abstand eines Rechtecks (links, oben, Breite, Höhe in Bildpunkten) zum nächsten Graphen; 0, wenn einer hindurchläuft
    function frei(l, o, b, h) {
      var m = 1e9, t, i, x, y, d;
      for (t = 0; t < tabs.length; t++) for (var pts = tabs[t].pts, i = 0; i < pts.length; i++) {
        x = ox + pts[i][0] * einheit; y = oy - pts[i][1] * einheit;
        d = Math.hypot(Math.max(l - x, 0, x - l - b), Math.max(o - y, 0, y - o - h)); if (d < m) m = d;
      }
      return m;
    }
    // Die „1“ an der y-Achse: links neben dem Strich; läuft dort ein Graph, schräg daneben auf der freien Seite
    var eins = [-16, 0];
    function einsOrt() {
      var k = Math.max(18, einheit * 0.27), y1 = oy - einheit, best = -1;
      var kand = [[-16, 0], [16, 0], [-k, -0.8 * k], [k, 0.8 * k], [-k, 0.8 * k], [k, -0.8 * k]];
      eins = kand[0];
      for (var i = 0; i < kand.length; i++) {
        var d = frei(ox + kand[i][0] - 6, y1 + kand[i][1] - 8, 12, 16);
        if (d >= 16) { eins = kand[i]; return; }
        if (d > best) { best = d; eins = kand[i]; }
      }
    }

    var P = { x: 0, y: 0, nx: 0, ny: 1 };
    function winkel(x, y, t) { return 2.4 * Math.sin(x * 0.0041 + t * 0.13) + 2.1 * Math.cos(y * 0.0052 - t * 0.11) + 1.3 * Math.sin((x + y) * 0.0023 + t * 0.07); }

    function schritt(dt) {
      zeit += dt; seit += dt;
      if (seit > szene.dauer) naechste();
      if (!tabs.length && szene.art !== 'smiley') tabellen();
      // Die Achsen gehören zu den Graphen: Sie blenden sich weich ein und aus, kurz vor dem Wechsel schon für die nächste Szene
      var soll = (seit > szene.dauer - 1.2 ? SZENEN[platz(nr + 1)] : szene).art === 'graph' ? 1 : 0;
      achse += Math.max(-dt / 0.9, Math.min(dt / 1.6, soll - achse));
      var frei = seit > szene.dauer - 1.8;                       // zum Ende löst sich die Form, der Schwarm zieht weiter
      var n = Math.round(nMax * (0.42 + 0.58 * g));
      var sm = szene.art === 'smiley', wk = sm ? smileyWolke() : null, gr = sm ? Math.min(6.4, (H * 0.6) / einheit) : 0;
      var wink = sm && seit > 5.2 && seit < 5.55;                // der Smiley zwinkert einmal
      for (var i = 0; i < nMax; i++) {
        var p = T[i], tx = 0, ty = 0, hatZiel = !frei && i < n, weit = false;
        if (i >= n) { tx = p.x; ty = -80; hatZiel = true; }      // überzählige ziehen nach oben hinaus
        else if (hatZiel && sm) {
          var w = wk[i % wk.length], wy = w.y;
          if (wink && w.teil === 2) wy = 21.5 + (w.y - 21.5) * 0.1;
          tx = ox + (w.x / 100 * gr + 0.02 * Math.sin(zeit * 0.9 + p.phase)) * einheit;
          ty = oy - ((wy - 2) / 100 * gr + 0.02 * Math.cos(zeit * 0.8 + p.phase)) * einheit;
        } else if (hatZiel) {
          var tab = tabs[i % tabs.length];
          if (tab.L > 0) {
            var vorher = p.s;
            p.s += 0.42 * p.tempo * dt / tab.L; if (p.s >= 1) p.s -= 1;     // fließt den Graphen entlang
            aufGraph(tab, p.s, P);
            var q = p.quer + 0.035 * Math.sin(zeit * 0.7 + p.phase);
            tx = ox + (P.x + P.nx * q) * einheit; ty = oy - (P.y + P.ny * q) * einheit;
            weit = p.s < vorher;
          } else hatZiel = false;
        }
        var a = winkel(p.x, p.y, zeit + p.phase * 0.05), wx, wy2;
        if (hatZiel) {
          var dx = tx - p.x, dy = ty - p.y, dist = Math.hypot(dx, dy) || 1;
          if (weit && dist > einheit * 3) { p.x = p.px = tx; p.y = p.py = ty; p.vx = p.vy = 0; continue; }   // außerhalb des Bilds zurück an den Anfang
          var v = Math.min(dist * 2.4, 250 * p.tempo * (einheit / 70 + 0.4));
          wx = dx / dist * v + Math.cos(a) * 9; wy2 = dy / dist * v + Math.sin(a) * 9;
        } else {
          wx = Math.cos(a) * 62 * p.tempo + (ox - p.x) * 0.06; wy2 = Math.sin(a) * 62 * p.tempo + (oy - p.y) * 0.06;   // frei: dem Strom folgen
        }
        var k = Math.min(1, p.agil * dt);
        p.vx += (wx - p.vx) * k; p.vy += (wy2 - p.vy) * k;
        p.px = p.x; p.py = p.y;
        p.x += p.vx * dt; p.y += p.vy * dt;
      }
    }

    // ---- Zeichnen
    var hell = 0;      // blendet beim Auftakt ein
    var achse = 0;     // Deckkraft der Achsen, 0 bis 1 (siehe schritt)
    function gitter() {
      var al = 0.05 + 0.035 * g, x, y, i;
      ctx.lineWidth = 1; ctx.strokeStyle = 'rgba(255,255,255,' + al + ')';
      ctx.beginPath();
      for (i = Math.ceil(-ox / einheit); (x = ox + i * einheit) <= W; i++) { x = Math.round(x) + 0.5; ctx.moveTo(x, 0); ctx.lineTo(x, H); }
      for (i = Math.ceil(-oy / einheit); (y = oy + i * einheit) <= H; i++) { y = Math.round(y) + 0.5; ctx.moveTo(0, y); ctx.lineTo(W, y); }
      ctx.stroke();
      if (achse <= 0) return;
      ctx.strokeStyle = 'rgba(255,255,255,' + (0.2 + 0.16 * g) * achse + ')'; ctx.lineWidth = 1.5;
      var X = Math.round(ox) + 0.5, Y = Math.round(oy) + 0.5, r = 12, o = 10 + 46 * g;
      ctx.beginPath();
      ctx.moveTo(12, Y); ctx.lineTo(W - r, Y); ctx.moveTo(W - r - 9, Y - 5); ctx.lineTo(W - r, Y); ctx.lineTo(W - r - 9, Y + 5);
      ctx.moveTo(X, H - 12); ctx.lineTo(X, o); ctx.moveTo(X - 5, o + 9); ctx.lineTo(X, o); ctx.lineTo(X + 5, o + 9);
      for (i = Math.ceil(-ox / einheit) + 1; (x = ox + i * einheit) < W - 30; i++) if (i) { ctx.moveTo(Math.round(x) + 0.5, Y - 4); ctx.lineTo(Math.round(x) + 0.5, Y + 4); }
      for (i = Math.ceil(-(H - oy) / einheit) + 1; (y = oy - i * einheit) > o + 18; i++) if (i) { ctx.moveTo(X - 4, Math.round(y) + 0.5); ctx.lineTo(X + 4, Math.round(y) + 0.5); }
      ctx.stroke();
      if (g > 0.6) {
        ctx.fillStyle = 'rgba(255,255,255,' + 0.6 * achse * g + ')';
        ctx.font = '22px "Indie Flower", cursive'; ctx.textBaseline = 'middle'; ctx.textAlign = 'center';
        ctx.fillText('x', W - 24, Y + 24); ctx.fillText('y', X - 22, o + 12);
        ctx.font = '17px "Indie Flower", cursive';
        ctx.fillText('1', ox + einheit, Y + 20); ctx.fillText('1', X + eins[0], oy - einheit + eins[1]);
      }
    }
    function punkte() {
      if (!szene.punkte || g < 0.6) return;
      var al = Math.max(0, Math.min(1, (seit - 3.2) / 1.5, (szene.dauer - 1.8 - seit) / 1)) * g;
      if (al <= 0) return;
      for (var i = 0; i < szene.punkte.length; i++) {
        var p = szene.punkte[i], x = ox + p[0] * einheit, y = oy - p[1] * einheit;
        ctx.beginPath(); ctx.arc(x, y, 9, 0, 6.2832); ctx.lineWidth = 2; ctx.strokeStyle = 'rgba(255,220,150,' + 0.95 * al + ')'; ctx.stroke();
      }
    }
    var BREITE = [1.2, 1.9], ALPHA = [0.36, 0.72];
    function zeichnen() {
      ctx.setTransform(dpr, 0, 0, dpr, 0, 0);
      ctx.clearRect(0, 0, W, H);
      gitter();
      ctx.lineCap = 'round';
      var i, p;
      for (var e = 0; e < 2; e++) for (var f = 0; f < FARBEN.length; f++) {      // Lichtpunkte mit kurzem Schweif
        ctx.beginPath();
        for (i = 0; i < nMax; i++) {
          p = T[i]; if (p.ebene !== e || p.farbe !== f) continue;
          var dx = p.x - p.px, dy = p.y - p.py, l = Math.hypot(dx, dy), k = l > 0.01 ? Math.min(3.2, 9 / l + 1.6) : 0;
          ctx.moveTo(p.x - dx * k - 0.01, p.y - dy * k); ctx.lineTo(p.x, p.y);
        }
        ctx.strokeStyle = 'rgba(' + FARBEN[f] + ',' + ALPHA[e] * hell + ')'; ctx.lineWidth = BREITE[e]; ctx.stroke();
      }
      var gz = (11 + 7 * g);                                                     // Ziffern vorn
      ctx.globalAlpha = 0.95 * hell;
      for (i = 0; i < nMax; i++) {
        p = T[i]; if (p.ebene !== 2) continue;
        var s = gz * p.gr * 1.26;
        ctx.drawImage(atlas, p.zeichen * ZELLE, p.farbe * ZELLE, ZELLE, ZELLE, p.x - s / 2, p.y - s / 2, s, s);
      }
      ctx.globalAlpha = 1;
      punkte();
    }

    // ---- Schleife
    var letzte = 0, laeuft = false, sichtbar = true;
    var bilder = 0, dauer = 0, traege = 0, vorMittel = 0, vorGuete = 0, fest = false;
    function bild(jetzt) {
      if (!laeuft) return;
      var roh = jetzt - letzte;
      var dt = Math.min(0.05, roh / 1000 || 0.016); letzte = jetzt;
      // Kommt ein Gerät gut neun Sekunden lang nicht nach (im Mittel unter 42 Bildern je Sekunde), rechnet die Leinwand
      // mit weniger Bildpunkten: erst 1,5-fach, dann einfach, an großen Tafeln mit einfacher Dichte notfalls halb.
      // Hilft ein Schritt nicht (das Gerät bremst von sich aus, etwa im Stromsparmodus), gilt wieder die Dichte davor.
      if (!fest && zeit > 2 && roh > 0 && roh < 2000) {
        bilder++; dauer += roh;
        if (dauer >= 3000) {
          var mittel = dauer / bilder; bilder = 0; dauer = 0;
          traege = mittel > 24 ? traege + 1 : 0;
          if (traege >= 3) {
            traege = 0;
            var boden = (window.devicePixelRatio || 1) > 1 ? 1 : 0.5;
            if (vorGuete && mittel > vorMittel * 0.85) { guete = vorGuete; fest = true; }
            else if (dpr <= boden) fest = true;
            else { vorMittel = mittel; vorGuete = dpr; guete = Math.max(boden, dpr - (dpr > 1 ? 0.5 : 0.25)); }
          }
        }
      }
      var wAlt = W, hAlt = H, eAlt = einheit;
      messen();
      if (wAlt !== W || hAlt !== H || Math.abs(eAlt - einheit) > 0.01) tabs = [];
      hell = Math.min(1, hell + dt / 1.4);
      schritt(dt); zeichnen();
      requestAnimationFrame(bild);
    }
    function los() { if (tot || laeuft || ruhig || document.hidden || !sichtbar) return; laeuft = true; letzte = performance.now(); requestAnimationFrame(bild); }
    function halt() { laeuft = false; }
    function setzen() { for (var i = 0; i < nMax; i++) { var p = T[i]; aufGraph(tabs[0], p.s, P); p.x = p.px = ox + (P.x + P.nx * p.quer) * einheit; p.y = p.py = oy - (P.y + P.ny * p.quer) * einheit; } }

    messen();
    teilchen(Math.round(Math.max(420, Math.min(1400, (W * (window.innerHeight || H)) / 700))));
    // Groß beginnt der Smiley; im Band beginnt jedes Mal eine andere Form
    naechste(html.classList.contains('vorhang') ? 0 : 1 + Math.floor(Math.random() * (SZENEN.length - 1)));

    if (ruhig) {          // ruhiges Bild: der Schwarm steht auf einer Parabel
      naechste(PARABEL); tabellen(); hell = 1; achse = 1; setzen(); zeichnen();
      window.addEventListener('resize', function () { if (tot) return; messen(); tabellen(); setzen(); zeichnen(); });
      if (document.fonts && document.fonts.ready) document.fonts.ready.then(function () { if (tot) return; atlasBauen(); zeichnen(); });
    } else {
      document.addEventListener('visibilitychange', function () { if (document.hidden) halt(); else los(); });
      if ('IntersectionObserver' in window) new IntersectionObserver(function (e) { sichtbar = e[0].isIntersecting; if (sichtbar) los(); else halt(); }).observe(buehne);
      los();
    }

    // ---- Groß und Band
    function istGross() { return html.classList.contains('vorhang'); }
    function zumBand() {
      if (!istGross()) return; html.classList.remove('vorhang', 'auftakt'); buehne.style.cursor = '';
      if (szene.art === 'figur' && szene.gross) seit = Math.max(seit, szene.dauer - 1.8);      // diese Form löst sich gleich auf
    }
    function zuGross() {
      if (ruhig || istGross()) return;
      html.classList.remove('zieht'); window.scrollTo(0, 0); html.classList.add('vorhang'); naechste(0);
    }
    buehne.addEventListener('click', function (e) {
      if (e.target.closest && e.target.closest('button:not(#weiter)')) return;   // Knöpfe im Band haben ihre eigene Aufgabe
      zumBand();
    });
    var kino = document.getElementById('kino');
    if (kino) kino.addEventListener('click', zuGross);
    // An der Tafel: der Mauszeiger verschwindet, solange er ruht
    var maus = 0;
    buehne.addEventListener('mousemove', function () {
      if (!istGross()) return; buehne.style.cursor = ''; clearTimeout(maus);
      maus = setTimeout(function () { if (istGross()) buehne.style.cursor = 'none'; }, 2500);
    });
    aktuell = { band: zumBand, gross: zuGross, szene: function (n) { naechste(n); },
      ende: function () { tot = true; halt(); clearTimeout(maus); } };
  }

  // Wischen, Scrollen und Tasten gelten der laufenden Bühne
  // Im Rahmen: Solange die Geste läuft („zieht“), steht die Seite fest; danach gilt wieder die gewöhnliche Seite, ganz oben.
  var ziehEnde = 0, MIT_ENDE = 'onscrollend' in window;
  function ziehenAus() {
    clearTimeout(ziehEnde); ziehEnde = 0;
    if (!html.classList.contains('zieht')) return;
    html.classList.remove('zieht'); window.scrollTo(0, 0);
  }
  function ziehenWarten() { clearTimeout(ziehEnde); ziehEnde = setTimeout(ziehenAus, MIT_ENDE ? 700 : 320); }
  function wegwischen() {
    if (!aktuell || !html.classList.contains('vorhang')) return;
    if (imRahmen) { html.classList.add('zieht'); ziehenWarten(); }
    aktuell.band();
  }
  window.addEventListener('wheel', wegwischen, { passive: true });
  window.addEventListener('touchmove', wegwischen, { passive: true });
  document.addEventListener('scroll', function () {
    if (!imRahmen) return;
    if (html.classList.contains('vorhang') && (window.pageYOffset || html.scrollTop || 0) > 1) wegwischen();
    if (html.classList.contains('zieht')) ziehenWarten();
  }, { passive: true, capture: true });
  if (MIT_ENDE) document.addEventListener('scrollend', ziehenAus, { passive: true, capture: true });
  window.addEventListener('keydown', function (e) {
    if (!aktuell || !html.classList.contains('vorhang') || e.metaKey || e.ctrlKey || e.altKey || e.key === 'Tab' || e.key === 'Shift') return;
    aktuell.band(); if (e.key === ' ' || e.key === 'Enter') e.preventDefault();
  });
  // start(): die Bühne (neu) in Gang setzen, etwa nachdem ihr Inhalt ausgetauscht wurde
  window.hmSchwarm = { start: start, gross: function () { if (aktuell) aktuell.gross(); }, band: function () { if (aktuell) aktuell.band(); },
    szene: function (n) { if (aktuell) aktuell.szene(n); }, ende: function () { if (aktuell) aktuell.ende(); aktuell = null; } };
  if (window.HM_VON_HAND !== true) bereit(start);
})();
