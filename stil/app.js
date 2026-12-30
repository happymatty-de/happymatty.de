/* happymatty als Symbol auf dem Home-Bildschirm von iPad und iPhone (CLAUDE.md, Abschnitt „Symbol auf dem Home-Bildschirm“).
   Dort hat ein PDF keinen sichtbaren Weg zurück. Über www. liegt es außerhalb der App (scope in site.webmanifest),
   und iPadOS zeigt oben eine Leiste mit Schließen. Im Browser ändert sich nichts. */
(function () {
  if (navigator.standalone !== true) return;
  document.addEventListener('click', function (e) {
    var a = e.target.closest && e.target.closest('a[href]');
    if (!a || a.hostname !== 'happymatty.de' || !/\.pdf$/i.test(a.pathname)) return;
    a.hostname = 'www.happymatty.de'; a.target = '_blank'; a.rel = 'noopener';
  }, true);
})();
