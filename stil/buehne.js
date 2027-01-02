/* happymatty.de, Startseite: die Bühne.
   Hinter Name und Titel läuft eine Animation aus feinem Staub und Lichtfunken (stil/denkfunken.js, window.Denkfunken).
   Diese Datei regelt alles darum herum: groß oder Band, Tippen, Wischen und Tasten, Anhalten und Weiterlaufen und das
   ruhige Bild.

   Groß (Klasse „vorhang“ an <html>): Die Bühne füllt den Bildschirm, bis jemand tippt, wischt, scrollt oder eine Taste
   drückt. Dann zieht sie sich zum Band über der Startseite zusammen. Groß beginnt nur, wer von außen auf die Startseite
   kommt; wer über das Logo zurückkehrt oder im Verlauf zurückgeht, sieht gleich das Band. Ein Tipp irgendwo ins Band macht
   wieder groß (der unsichtbare Knopf „kino“ liegt über der ganzen Fläche). Bei reduzierter Bewegung und wenn die Animation nicht läuft, steht ein ruhiges Bild. Gespeichert wird
   nichts, geladen wird nichts von außen. */
(function () {
  'use strict';
  var html = document.documentElement;
  var ruhig = !!(window.matchMedia && matchMedia('(prefers-reduced-motion: reduce)').matches);

  // Regt sich niemand, bleibt das Bild stehen: Sekunden bis dahin
  var RUHE_GROSS = 20 * 60, RUHE_BAND = 5 * 60;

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
  function istGross() { return html.classList.contains('vorhang'); }

  // Wie weit ist die Bühne offen? 0 Band … 1 groß, dazwischen während des Übergangs
  var hBand = 248;
  function offen(buehne) {
    var h = buehne.getBoundingClientRect().height, hVoll = window.innerHeight || h;
    if (!istGross() && h < 250) hBand = h;      // die Höhe aus stil/basis.css, sobald der Übergang zu Ende ist
    return Math.max(0, Math.min(1, (h - hBand) / Math.max(1, hVoll - hBand)));
  }

  // Eine Leinwand bleibt an die erste Art gebunden, in der auf ihr gezeichnet wurde; dann braucht es eine neue
  function neueLeinwand(alt) {
    var neu = alt.cloneNode(false);
    alt.parentNode.replaceChild(neu, alt);
    neu.benutzt = true;
    return neu;
  }

  // ---- Ruhiges Bild: Karo, Achsen und ein Graph aus feinen Lichtpunkten, einmal gezeichnet: eine Parabel, im breiten Band
  // eine Sinuskurve, weil sie auch links und rechts der Überschrift zu sehen ist
  // Zufall mit festem Anfang: Beim Neuzeichnen liegt jeder Punkt wieder an seinem Platz
  function folge(a) {
    return function () {
      a = a + 0x6D2B79F5 | 0;
      var t = Math.imul(a ^ a >>> 15, 1 | a);
      t = t + Math.imul(t ^ t >>> 7, 61 | t) ^ t;
      return ((t ^ t >>> 14) >>> 0) / 4294967296;
    };
  }
  var PARABEL = { f: function (x) { return 0.5 * x * x - 1.5; }, steigung: function (x) { return x; },
    funken: [[-1.25, 0.16], [-0.72, -0.2], [-0.24, 0.07], [0.1, -0.09], [0.46, 0.24], [0.94, -0.13], [1.45, 0.1]] };
  var SINUS = { f: function (x) { return 1.8 * Math.sin(0.6 * x); }, steigung: function (x) { return 1.08 * Math.cos(0.6 * x); },
    funken: [[-13.4, 0.12], [-12.9, -0.07], [-7.6, 0.1], [2.5, -0.1], [7.9, 0.08], [12.8, -0.16], [13.3, 0.06]] };      // bei Hoch- und Tiefpunkten

  function standbild(buehne, leinwand) {      // Rückgabe: Funktion, die das Neuzeichnen beendet
    var ctx = leinwand.getContext && leinwand.getContext('2d');
    if (!ctx) return function () {};
    var bestellt = 0;

    function zeichnen() {
      var r = buehne.getBoundingClientRect();
      var W = Math.max(1, Math.round(r.width)), H = Math.max(1, Math.round(r.height));
      var dpr = Math.min(2, window.devicePixelRatio || 1);
      var B = leinwand.width = Math.round(W * dpr), Z = leinwand.height = Math.round(H * dpr);

      // Maße: Einheit und Ursprung, fließend zwischen Band (g = 0) und groß (g = 1)
      var hVoll = window.innerHeight || H, g = offen(buehne);
      var eGross = Math.max(34, Math.min(96, Math.min(W / 13, hVoll / 9)));
      var eBand = Math.max(26, Math.min(44, hBand / 6.2));
      var e = eBand + (eGross - eBand) * g;
      var ox = W / 2, oy = H * (0.5 - 0.1 * g);

      // Lichtpunkte von einem Gerätepixel; was übereinanderliegt, addiert sich bis zur vollen Helligkeit
      var bild = ctx.createImageData(B, Z), d = bild.data;
      function punkt(x, y, staerke) {
        var px = Math.floor(x * dpr), py = Math.floor(y * dpr);
        if (px < 0 || py < 0 || px >= B || py >= Z) return;
        var i = (py * B + px) * 4, a = d[i + 3] + (255 - d[i + 3]) * staerke;
        d[i] = 122 + a * 0.3; d[i + 1] = 186 + a * 0.18; d[i + 2] = 240 + a * 0.05; d[i + 3] = a;
      }
      var z = folge(1);
      function gauss() { return Math.sqrt(-2 * Math.log(1 - z())) * Math.cos(6.283185 * z()); }
      var i, n;

      // lose verstreuter Staub
      for (i = 0; i < 3000; i++) punkt(z() * W, z() * H, 0.07 + 0.25 * z() * z());

      // Achsen mit Pfeilspitzen
      var oben = 10 + 46 * g, re = W - 12;
      for (i = 0, n = Math.round((W - 24) * dpr * 1.5); i < n; i++) punkt(12 + z() * (W - 24), oy + gauss() * 0.55, 0.32);
      for (i = 0, n = Math.round(Math.max(0, H - 12 - oben) * dpr * 1.5); i < n; i++) punkt(ox + gauss() * 0.55, oben + z() * (H - 12 - oben), 0.32);
      var spitze = 14 + 12 * g, strich = 4 + 6 * g, k;
      for (i = 0, n = Math.round(spitze * 5 * dpr); i < n; i++) {
        var s = z(), seite = i % 2 ? 1 : -1;
        punkt(re - spitze * s + gauss() * 0.55, oy + seite * 0.45 * spitze * s + gauss() * 0.55, 0.4);
        punkt(ox + seite * 0.45 * spitze * s + gauss() * 0.55, oben + spitze * s + gauss() * 0.55, 0.4);
      }
      // Teilstriche
      for (k = Math.ceil((12 - ox) / e); ox + k * e < re - spitze - 4; k++) if (k) for (i = 0; i < strich * 3 * dpr; i++) punkt(ox + k * e + gauss() * 0.5, oy + (z() * 2 - 1) * strich, 0.34);
      for (k = Math.ceil((oy - H + 12) / e); oy - k * e > oben + spitze + 4; k++) if (k) for (i = 0; i < strich * 3 * dpr; i++) punkt(ox + (z() * 2 - 1) * strich, oy - k * e + gauss() * 0.5, 0.34);

      // Graph: gleichmäßig in x, quer dazu normalverteilt, jeder achte Punkt weiter draußen
      var breit = g < 0.5 && W > 3 * H, kurve = breit ? SINUS : PARABEL;
      var xm = breit ? W / 2 / e + 0.3 : Math.min(W / 2 / e + 0.3, Math.sqrt(2 * (oy / e + 0.3 + 1.5)));
      n = Math.round(xm * (breit ? 3600 : 18000 * Math.pow(e / 96, 1.6)));
      var dichte = n / (2 * xm * e * dpr) / (2.5 * 0.06 * e * dpr);            // Punkte je Gerätepixel am Scheitel
      var staerke = Math.max(0.22, Math.min(0.75, 1 - Math.exp(-1.7 / dichte)));
      for (i = 0; i < n; i++) {
        var x = (z() * 2 - 1) * xm, quer = gauss() * (i % 8 === 7 ? 0.25 : 0.06), m = kurve.steigung(x), l = Math.sqrt(1 + m * m);
        punkt(ox + (x - m / l * quer) * e, oy - (kurve.f(x) + quer / l) * e, staerke);
      }
      ctx.putImageData(bild, 0, 0);

      ctx.setTransform(dpr, 0, 0, dpr, 0, 0);
      // wenige bernsteinfarbene Funken, wo der Staub am dichtesten liegt
      var funken = kurve.funken;
      for (i = 0; i < funken.length; i++) {
        var fx = funken[i][0], f = ox + fx * e, h = oy - (kurve.f(fx) + funken[i][1]) * e, kern = 1 + 0.25 * (i % 3), hof = 7 + 2 * (i % 3);
        var schein = ctx.createRadialGradient(f, h, 0, f, h, hof);
        schein.addColorStop(0, 'hsla(44,100%,66%,.75)');
        schein.addColorStop(0.3, 'hsla(44,100%,60%,.28)');
        schein.addColorStop(1, 'hsla(44,100%,55%,0)');
        ctx.fillStyle = schein; ctx.beginPath(); ctx.arc(f, h, hof, 0, 6.2832); ctx.fill();
        ctx.fillStyle = 'hsl(44,100%,78%)'; ctx.beginPath(); ctx.arc(f, h, kern, 0, 6.2832); ctx.fill();
      }
      // Karo, hinter alles gelegt
      ctx.globalCompositeOperation = 'destination-over';
      ctx.lineWidth = 1; ctx.strokeStyle = 'rgba(255,255,255,.085)';
      ctx.beginPath();
      var p;
      for (i = Math.ceil(-ox / e); (p = ox + i * e) <= W; i++) { p = Math.round(p) + 0.5; ctx.moveTo(p, 0); ctx.lineTo(p, H); }
      for (i = Math.ceil(-oy / e); (p = oy + i * e) <= H; i++) { p = Math.round(p) + 0.5; ctx.moveTo(0, p); ctx.lineTo(W, p); }
      ctx.stroke();
      ctx.globalCompositeOperation = 'source-over';
    }

    function bestellen() { if (!bestellt) bestellt = requestAnimationFrame(function () { bestellt = 0; zeichnen(); }); }
    zeichnen();
    // neu zeichnen, wenn sich das Fenster oder die Bühne ändert
    var waechter = window.ResizeObserver ? new ResizeObserver(bestellen) : null;
    if (waechter) waechter.observe(buehne);
    window.addEventListener('resize', bestellen);
    return function () {
      cancelAnimationFrame(bestellt);
      if (waechter) waechter.disconnect();
      window.removeEventListener('resize', bestellen);
    };
  }

  var aktuell = null;      // die laufende Bühne: { band, gross, regung, ende }
  function start() {
    if (aktuell) aktuell.ende();
    var buehne = document.getElementById('buehne'), leinwand = document.getElementById('lichtbild');
    if (!buehne || !leinwand || !leinwand.getContext) { html.classList.remove('vorhang', 'auftakt'); return; }
    if (leinwand.benutzt) leinwand = neueLeinwand(leinwand);
    leinwand.benutzt = true;

    var tot = false, motor = null, versagt = false, ruhigesBild = null;
    var steht = false, sichtbar = true, ruht = false, uhr = 0;

    // ---- Animation oder ruhiges Bild
    function fehler() {
      if (tot || versagt) return;
      versagt = true;
      setTimeout(ersetzen, 0);      // erst wenn der Motor mit seinem Aufruf fertig ist
    }
    function beenden() { var m = motor; motor = null; if (m) try { m.ende(); } catch (e) {} }
    function ersetzen() {
      if (tot) return;
      beenden();
      leinwand = neueLeinwand(leinwand);
      ruhigesBild = standbild(buehne, leinwand);
    }
    function rufen(was) { if (motor && !versagt) try { motor[was](); } catch (e) { fehler(); } }

    if (ruhig) ruhigesBild = standbild(buehne, leinwand);
    else {
      try {
        motor = window.Denkfunken.start(leinwand, window.Denkfunken.zettel,
          { titel: buehne.querySelector('.marke'), beginn: istGross() ? 'smiley' : 'graph', gross: function () { return offen(buehne); }, fehler: fehler }) || null;
      } catch (e) { motor = null; }
      if (!motor) fehler();
    }

    // ---- Anhalten: Bühne nicht zu sehen, Tab im Hintergrund oder niemand regt sich
    function abgleich() {
      var soll = !sichtbar || document.hidden || ruht;
      if (soll === steht) return;
      steht = soll; rufen(soll ? 'pause' : 'weiter');
    }
    function regung() {
      ruht = false; clearTimeout(uhr);
      var zeiten = window.HM_RUHE || [RUHE_GROSS, RUHE_BAND];
      uhr = setTimeout(function () { ruht = true; abgleich(); }, zeiten[istGross() ? 0 : 1] * 1000);
      abgleich();
    }
    function tabWechsel() { if (document.hidden) abgleich(); else regung(); }
    function groesse() { if (steht) rufen('male'); }
    document.addEventListener('visibilitychange', tabWechsel);
    window.addEventListener('resize', groesse);
    var beobachter = null;
    if ('IntersectionObserver' in window) {
      beobachter = new IntersectionObserver(function (e) { sichtbar = e[e.length - 1].isIntersecting; abgleich(); });
      beobachter.observe(buehne);
    }

    // ---- Groß und Band
    var bandSeit = -900;
    function insBandGetippt(e) {
      if (e.timeStamp - bandSeit < 900) return;      // der Tipp, der gerade erst zum Band geführt hat, zählt nicht doppelt
      if (menueOffen) { menueOffen = false; return; }      // dieser Tipp hat nur die Farbauswahl geschlossen
      zuGross();
    }
    function zumBand() {
      if (!istGross()) return;
      html.classList.remove('vorhang', 'auftakt'); buehne.style.cursor = '';
      bandSeit = performance.now();
      regung();
    }
    function zuGross() {
      if (ruhig || istGross()) return;
      html.classList.remove('zieht'); window.scrollTo(0, 0); html.classList.add('vorhang');
      regung(); rufen('smiley');
    }
    function tippen(e) {
      if (e.target.closest && e.target.closest('button:not(#weiter)')) return;   // Knöpfe im Band haben ihre eigene Aufgabe
      zumBand();
    }
    buehne.addEventListener('click', tippen);
    var kino = document.getElementById('kino');
    if (kino) kino.addEventListener('click', insBandGetippt);
    // An der Tafel: der Mauszeiger verschwindet, solange er ruht
    var maus = 0;
    function zeiger() {
      if (!istGross()) return; buehne.style.cursor = ''; clearTimeout(maus);
      maus = setTimeout(function () { if (istGross()) buehne.style.cursor = 'none'; }, 2500);
    }
    buehne.addEventListener('mousemove', zeiger);

    regung();
    aktuell = { band: zumBand, gross: zuGross, regung: regung,
      ende: function () {
        tot = true; clearTimeout(uhr); clearTimeout(maus);
        document.removeEventListener('visibilitychange', tabWechsel);
        window.removeEventListener('resize', groesse);
        if (beobachter) beobachter.disconnect();
        buehne.removeEventListener('click', tippen);
        buehne.removeEventListener('mousemove', zeiger);
        if (kino) kino.removeEventListener('click', insBandGetippt);
        buehne.style.cursor = '';
        beenden();
        if (ruhigesBild) ruhigesBild();
      } };
  }

  // War beim Antippen die Farbauswahl offen (stil/farbe.js)? Als Erstes gefragt, bevor sie sich schließt
  var menueOffen = false;
  window.addEventListener('pointerdown', function () { menueOffen = !!document.querySelector('.farbwahl:not([hidden])'); }, { passive: true, capture: true });

  // Jede Bedienung setzt eine ruhende Bühne fort
  function regen() { if (aktuell) aktuell.regung(); }
  ['pointerdown', 'pointermove', 'keydown', 'wheel', 'touchstart', 'touchmove'].forEach(function (art) {
    window.addEventListener(art, regen, { passive: true });
  });
  document.addEventListener('scroll', regen, { passive: true, capture: true });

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
  window.hmBuehne = { start: start, gross: function () { if (aktuell) aktuell.gross(); }, band: function () { if (aktuell) aktuell.band(); },
    ende: function () { if (aktuell) aktuell.ende(); aktuell = null; } };
  if (window.HM_VON_HAND !== true) bereit(start);
})();
