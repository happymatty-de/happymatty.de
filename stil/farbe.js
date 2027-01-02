/* happymatty.de: helle oder dunkle Farben.
   Drei Stellungen: „Dunkel“ ist voreingestellt, auch auf Geräten, die auf hell stehen; „Hell“ legt die hellen Farben
   fest, „Automatisch“ folgt der Einstellung des Geräts.
   Vor dem ersten Bild steht an <html> data-farbe="hell" oder "dunkel" (so wird gezeichnet) und
   data-wahl="auto", "hell" oder "dunkel" (das zeigt der Knopf oben rechts). Der Knopf öffnet eine kleine
   Auswahl mit den drei Wörtern. Gemerkt wird nur „hell“ oder „auto“, im Speicher des Browsers
   (localStorage, Schlüssel „hm-farbe“), und erst, wenn jemand eines von beiden wählt; „Dunkel“ löscht
   den Eintrag wieder (Datenschutzerklärung). */
(function () {
  'use strict';
  var html = document.documentElement, SCHLUESSEL = 'hm-farbe';
  var NAMEN = { dunkel: 'Dunkel', hell: 'Hell', auto: 'Automatisch' };
  var BILD = {
    auto: '<circle cx="12" cy="12" r="8.5"/><path d="M12 3.5a8.5 8.5 0 0 1 0 17z" fill="currentColor"/>',
    hell: '<circle cx="12" cy="12" r="4"/><path d="M12 2.5v2M12 19.5v2M2.5 12h2M19.5 12h2M5.3 5.3l1.4 1.4M17.3 17.3l1.4 1.4M5.3 18.7l1.4-1.4M17.3 6.7l1.4-1.4"/>',
    dunkel: '<path d="M20 14.5A8 8 0 0 1 9.5 4a8 8 0 1 0 10.5 10.5z"/>'
  };
  function svg(innen, klasse) {
    return '<svg' + (klasse ? ' class="' + klasse + '"' : '') + ' viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">' + innen + '</svg>';
  }

  // Die Wahl: aus dem Speicher des Browsers; lässt er sich nicht lesen oder beschreiben, gilt sie bis zum Neuladen
  var wahl = 'dunkel';
  function gemerkt() { var w = localStorage.getItem(SCHLUESSEL); return w === 'hell' || w === 'auto' ? w : 'dunkel'; }
  try { wahl = gemerkt(); } catch (e) {}
  function geraet() { return window.matchMedia && matchMedia('(prefers-color-scheme: dark)').matches ? 'dunkel' : 'hell'; }

  function setzen() {
    html.setAttribute('data-farbe', wahl === 'auto' ? geraet() : wahl);
    html.setAttribute('data-wahl', wahl);
    var k = document.querySelectorAll('.farbe'), i;
    for (i = 0; i < k.length; i++) {
      k[i].setAttribute('aria-label', 'Farben: ' + NAMEN[wahl]);
      k[i].setAttribute('title', 'Farben: ' + NAMEN[wahl]);
    }
    if (menue) for (k = menue.querySelectorAll('button'), i = 0; i < k.length; i++)
      k[i].setAttribute('aria-checked', k[i].getAttribute('data-wahl') === wahl ? 'true' : 'false');
  }
  function waehlen(neu) {
    wahl = neu;
    try { if (neu === 'dunkel') localStorage.removeItem(SCHLUESSEL); else localStorage.setItem(SCHLUESSEL, neu); } catch (e) {}
    setzen();
  }

  // ---- Die Auswahl: drei Zeilen unter dem Knopf
  var menue = null, knopf = null;
  function bauen() {
    menue = document.createElement('div');
    menue.className = 'farbwahl'; menue.hidden = true;
    menue.setAttribute('role', 'menu'); menue.setAttribute('aria-label', 'Farben');
    var h = '';
    for (var n in NAMEN) h += '<button type="button" role="menuitemradio" data-wahl="' + n + '">' + svg(BILD[n]) +
      '<span>' + NAMEN[n] + '</span>' + svg('<path d="M5 12.5l4.5 4.5L19 7.5"/>', 'haken') + '</button>';
    menue.innerHTML = h;
    document.body.appendChild(menue);
    menue.addEventListener('click', function (e) {
      var b = e.target.closest('button'); if (!b) return;
      waehlen(b.getAttribute('data-wahl')); zu(true);
    });
    menue.addEventListener('keydown', function (e) {
      var b = menue.querySelectorAll('button'), i = Array.prototype.indexOf.call(b, document.activeElement);
      if (e.key === 'ArrowDown' || e.key === 'ArrowUp') { e.preventDefault(); b[(i + (e.key === 'ArrowDown' ? 1 : b.length - 1)) % b.length].focus(); }
      else if (e.key === 'Tab') zu(false);
    });
  }
  function ort() {
    if (!knopf || !menue || menue.hidden) return;
    var r = knopf.getBoundingClientRect();
    menue.style.top = Math.round(r.bottom + 8) + 'px';
    menue.style.right = Math.max(8, Math.round(document.documentElement.clientWidth - r.right)) + 'px';
  }
  function auf(k) {
    if (!menue) bauen();
    knopf = k; menue.hidden = false; setzen(); ort();
    k.setAttribute('aria-expanded', 'true');
    var an = menue.querySelector('[aria-checked="true"]'); if (an) an.focus({ preventScroll: true });
  }
  function zu(zurueck) {
    if (!menue || menue.hidden) return;
    menue.hidden = true;
    if (knopf) { knopf.setAttribute('aria-expanded', 'false'); if (zurueck) knopf.focus({ preventScroll: true }); }
  }

  setzen();
  document.addEventListener('DOMContentLoaded', setzen);
  document.addEventListener('click', function (e) {
    var k = e.target.closest && e.target.closest('.farbe');
    if (k) { if (menue && !menue.hidden) zu(false); else auf(k); return; }
    if (menue && !menue.hidden && !menue.contains(e.target)) zu(false);
  });
  document.addEventListener('keydown', function (e) { if (e.key === 'Escape') zu(true); });
  window.addEventListener('scroll', function () { zu(false); }, { passive: true });
  window.addEventListener('resize', ort);
  if (window.matchMedia) {       // „Automatisch“ folgt dem Gerät auch, während die Seite offen ist
    var m = matchMedia('(prefers-color-scheme: dark)'), folgen = function () { if (wahl === 'auto') setzen(); };
    if (m.addEventListener) m.addEventListener('change', folgen); else if (m.addListener) m.addListener(folgen);
  }
  window.addEventListener('pageshow', function (e) {
    if (!e.persisted) return;
    try { wahl = gemerkt(); } catch (f) {}
    setzen();
  });
})();
