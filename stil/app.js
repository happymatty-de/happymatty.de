/* happymatty als Symbol auf dem Home-Bildschirm und der Vollbild-Knopf. */

/* Vom Symbol auf iPad und iPhone geöffnet, hat ein PDF keinen sichtbaren Weg zurück. Über www. liegt es außerhalb der
   App (scope in site.webmanifest), und iPadOS zeigt oben eine Leiste mit Schließen. Im Browser ändert sich nichts. */
(function () {
  if (navigator.standalone !== true) return;
  document.documentElement.classList.add('vomsymbol');
  document.addEventListener('click', function (e) {
    var a = e.target.closest && e.target.closest('a[href]');
    if (!a || a.hostname !== 'happymatty.de' || !/\.pdf$/i.test(a.pathname)) return;
    a.hostname = 'www.happymatty.de'; a.target = '_blank'; a.rel = 'noopener';
  }, true);
})();

/* Vollbild-Knopf (id „vollbild“), bedient wie in den Trainings: An Tafel, Mac und Android schaltet er das Vollbild an und
   aus. An iPad und iPhone endet das Vollbild mit jedem schnellen Strich nach unten; dort zeigt er im Fenster „Mehr Platz“,
   wie happymatty als Symbol auf den Home-Bildschirm kommt. Vom Symbol geöffnet fehlt der Knopf (stil/basis.css). */
(function () {
  'use strict';
  var d = document, html = d.documentElement;
  var IOS = navigator.maxTouchPoints > 1 && !!window.CSS && CSS.supports('-webkit-touch-callout', 'none');

  function zeichen(pfad, name) {
    return '<svg viewBox="0 0 24 24" role="img" aria-label="' + name + '" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"><path d="' + pfad + '"/></svg>';
  }
  function fenster(titel, text) {
    if (d.querySelector('.fenster')) return;
    var f = d.createElement('dialog');
    f.className = 'fenster'; f.setAttribute('aria-label', titel);
    f.innerHTML = '<h2>' + titel + '</h2>' + text + '<p class="knopfzeile"><button type="button">OK</button></p>';
    function zu() { if (f.parentNode) f.parentNode.removeChild(f); }
    f.addEventListener('click', function (e) { if (e.target === f || e.target.closest('button')) { if (f.close) f.close(); zu(); } });
    f.addEventListener('close', zu);
    d.body.appendChild(f);
    if (f.showModal) f.showModal(); else f.setAttribute('open', '');
    f.querySelector('button').focus();
  }
  function mehrPlatz() {
    var klein = Math.min(screen.width, screen.height) < 600;
    fenster('Mehr Platz',
      '<p><b>' + (klein ? 'Happymatty als Symbol:' : 'Am besten als Symbol:') + '</b> Tippe auf ' + (klein ? '••• oder ' : '') +
      zeichen('M8 9.5H5.5v11h13v-11H16M12 15V3.5M8.2 7L12 3.2 15.8 7', 'Teilen') +
      ' und wähle „Zum Home-Bildschirm“ (eventuell unter „Mehr anzeigen“), dann „Hinzufügen“. Das Symbol startet happymatty immer im Vollbild.</p>' +
      (klein ? '' : '<p><b>Oder nur die Leiste ausblenden:</b> Tippe links im Adressfeld auf ' +
        zeichen('M4 7H20M4 12H20M4 17H14', 'das Zeichen mit den drei Strichen') +
        ' und dann weiter unten auf „Symbolleiste ausblenden“. Das schafft nicht ganz so viel Platz wie das Symbol.</p>'));
  }
  function geht() { return d.fullscreenEnabled || d.webkitFullscreenEnabled; }
  function an() { return d.fullscreenElement || d.webkitFullscreenElement; }
  function nein() { fenster('Vollbild', '<p>Vollbild ist hier nicht möglich. Es geht, wenn die Seite direkt im Browser geöffnet ist.</p>'); }
  function schalten() {
    if (IOS) return mehrPlatz();
    if (!geht()) return nein();
    try {
      if (an()) (d.exitFullscreen || d.webkitExitFullscreen).call(d);
      else { var p = (html.requestFullscreen || html.webkitRequestFullscreen).call(html); if (p && p.catch) p.catch(nein); }
    } catch (e) { nein(); }
  }
  d.addEventListener('click', function (e) { if (e.target.closest && e.target.closest('#vollbild')) schalten(); });

  function stand() {
    var k = d.getElementById('vollbild'); if (!k) return;
    var name = IOS ? 'Mehr Platz' : an() ? 'Vollbild beenden' : 'Vollbild';
    k.setAttribute('aria-label', name); k.setAttribute('title', name);
    html.classList.toggle('imvollbild', !!an());
  }
  ['fullscreenchange', 'webkitfullscreenchange'].forEach(function (art) { d.addEventListener(art, stand); });
  if (d.readyState === 'loading') d.addEventListener('DOMContentLoaded', stand); else stand();
})();
