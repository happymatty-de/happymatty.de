# happymatty.de

Dieses Repository ist die Website `happymatty.de`: Aufgabenblätter (PDF) und interaktive Seiten für
den Unterricht, ohne Login per Link erreichbar, unabhängig von Claude. Ausgeliefert wird sie von
einem Server bei manitu, der sich `main` selbst holt (Abschnitt „Server“). **Das Repository ist
öffentlich:** Alles hier kann jeder lesen, auch den Git-Verlauf.

Diese Datei regelt die Technik der Website. Wie Claude arbeitet, fragt und meldet, steht im Skill
`schule`; Grundsätze der interaktiven Seiten im Skill `interaktiv`. Verlauf und Begründungen hält
das private Backup `happymatty-de/unterrichtsmaterial` fest.

**Wer was liest:** Alle „Wer schreibt“ und „Ablauf bei Änderungen“; für eine neue Version oder eine
Freigabe dazu „Beschreibungsdateien und Bauskript“ und bei Tests „Tests“; für eine neue Einheit oder
eine interaktive Seite alles außer „Server“ und „Saison“; wer am Gerüst der Website arbeitet, alles.

## Wer schreibt

- Threads des Schulprojekts und Claude Code dürfen alles, auch diese Datei. Ein Thread zu einer
  Reihe schreibt in der Regel **nur in den Ordner seiner Themeneinheit** (PDFs, `interaktiv/`,
  `_einheit.json`) und lädt die Seiten mit hoch, die `bauen.py` dabei neu baut; den PowerCheck
  seiner Reihe legt er selbst ab (`<thema>/powercheck/`, Eintrag `powercheck` in `_thema.json`).
- Die Website als Ganzes pflegt der Bereich **HappyMatty Werkstatt**: `_werkzeuge/`, `stil/`,
  Seitentypen, neue Themen, Bildungsgänge und Bereiche, `_thema.json`, Datenschutzerklärung,
  Impressum und diese Datei. Braucht eine Reihe etwas davon, übernimmt es in der Regel ein
  Werkstatt-Thread.
- Quelldateien und alle PDFs mit Versionsnummer, auch `.tex` und Lösungen, sichert der Thread im
  selben Schritt im privaten Backup (Regeln dort in der `CLAUDE.md`).
- **Codelisten nie veröffentlichen, nie sichern** (Skill `schule`, Codeliste).

**Mehrere Threads zugleich.** Jeder arbeitet mit einer eigenen Kopie:

1. Vor jeder Arbeit `_werkzeuge/baustellen.md` lesen. Wer länger als ein paar Minuten baut, trägt
   sich dort ein (Bereich, Gegenstand, Zweig, Dateien, Beginn), lädt den Eintrag sofort auf `main`
   und nimmt ihn mit der Veröffentlichung wieder heraus. Steht ein Eintrag zu denselben Dateien da,
   wartet der Thread oder stimmt sich ab; einen Eintrag, der älter als einen Tag ist, löscht er
   nicht selbst, sondern fragt nach. Kleine Änderungen brauchen keinen Eintrag.
2. Lange Arbeiten laufen auf einem eigenen Zweig `baustelle-<gegenstand>`; online in einem kurzen
   Schritt am Ende: `main` holen, Zweig daraufsetzen (`git rebase`), `bauen.py`, prüfen, hochladen.
3. Unmittelbar vor dem Hochladen `git pull --rebase`, danach `bauen.py` noch einmal, auch ohne
   Konflikt.

## Begriffe

- **Thema**: Gebiet einer Lernreihe, z. B. Lineare Funktionen (`/lineare-funktionen`).
- **Themeneinheit**: Abschnitt der Reihe mit genau einem Aufgabenblatt
  (`/lineare-funktionen/wie-steil-ist-das`): Aufgabenblatt, Lösung, interaktive Seite, Tests.
  Gezählt werden immer Themeneinheiten.
- **Teilthema**: der Fachbegriff des Abschnitts wie in der Kopfzeile des Blatts, z. B. „Addition
  und Subtraktion“ für „Zahlenjagd“. Fehlt es, fragt Claude nach.
- **Aufgabenblatt**: das PDF für die Schüler; „Arbeitsblatt“ und „Übungsblatt“ meinen dasselbe, auf
  der Website steht immer „Aufgabenblatt“.
- **Beschreibungsdatei**: `_einheit.json` je Themeneinheit, `_thema.json` je Thema; die einzige
  Stelle, an der steht, was es gibt und was veröffentlicht ist.
- **Bereich** (der Website): weitere Zusammenstellung neben Themen und Bildungsgängen, vorgesehen
  „Grundlagen“, noch ohne Seite.

## Links bleiben dauerhaft gültig

Ein Link, der einmal an Schüler ging, muss über Jahre funktionieren.

- Eine veröffentlichte Seite wird nie gelöscht oder umbenannt, ohne dass an der alten Adresse eine
  Weiterleitung bleibt (Seite mit `rel="canonical"`). Ausnahmen: PDF-Adressen und Seiten, für die
  die Lehrkraft ausdrücklich keine Weiterleitung will. Vor jeder Umbenennung oder Verschiebung
  fragt Claude nach.
- Die Adresse einer Themeneinheit ist ihr Ordnername: `happymatty.de/<thema>/<titel-des-arbeitsblatts>`,
  jede Adresse ein Ordner mit `index.html`. Nur Kleinbuchstaben, Wörter mit Bindestrich, ä → ae,
  ö → oe, ü → ue, ß → ss, keine Sonderzeichen („Mal, geteilt – und das Minus?“ →
  `mal-geteilt-und-das-minus`). Nicht in die Adresse: Kennungen (`LF1`), Versionen, Klassen,
  Bildungsgänge, Schuljahre; Ausnahmen sind die Einstiegsseiten der Bildungsgänge (`/bf2`) und die Kurzadressen.
- **Kurzadressen** (`/lf2`, `/zahlenjagd`) stehen im QR-Code der Arbeitsblätter und leiten zur
  Themeneinheit weiter; `bauen.py` legt sie aus `kurzadresse` an. Sie sind gedruckt im Umlauf und
  werden deshalb nie geändert, gelöscht oder neu vergeben.

## Ablauf bei Änderungen

- Online ist nach spätestens etwa 5 Minuten, was auf `main` liegt; hochgeladen wird direkt dorthin,
  ohne Pull Request.
- Commits tragen `happymatty-de <353878744+happymatty-de@users.noreply.github.com>` (mit
  `git config user.name` und `git config user.email` setzen), **nie eine private Adresse**.
- Vor der Arbeit `git pull`, vor dem Hochladen `git pull --rebase`; `git commit`,
  `git pull --rebase` und `git push` als einzelne Befehle, nicht mit `&&` verkettet (in
  Cloud-Sitzungen lehnt die Rechteprüfung die Kette ab). Nie `git push --force`.
- **Konflikte:** in gebauten Seiten (`index.html`) den Stand von `main` nehmen und das Skript neu
  laufen lassen; in allen anderen Dateien so lösen, dass beide Änderungen bleiben, und fragen, wenn
  das nicht eindeutig ist.
- Vor dem Hochladen läuft `python3 _werkzeuge/bauen.py` ohne Fehler. Wer Seitentypen oder
  Gestaltung ändert, sieht sie sich zusätzlich im Browser an (Handy-Ansicht, Links, Schriften;
  Safari und iPad nach Skill `schule`, Standards).
- Nach dem Hochladen `python3 _werkzeuge/warten_bis_online.py` (wartet auf den eigenen Commit in
  `happymatty.de/stand.txt`, meist bis 5, höchstens 9 Minuten; Zeitgrenze des Befehls auf 10 Minuten
  setzen) und erst dann „online“ melden; ist die Seite von hier nicht erreichbar, „hochgeladen, in wenigen Minuten online“. In Safari danach
  Wahltaste + Cmd + R.
- **Vorher fragen:** bevor ein veröffentlichter Link umbenannt oder verschoben wird, bevor etwas
  Neues online geht (neue Einheit, neue Seite, Freigabe einer Lösung oder eines Kurztests) und
  bevor etwas gelöscht wird. **Ohne Frage** gehen online: eine neue Version von bereits
  Freigegebenem und ein Probetest mit Lösung und Notentabelle.

## Server

- **Auslieferung:** Alle 5 Minuten läuft auf dem Server `_werkzeuge/ausliefern.sh`. Es holt `main`,
  gleicht den Web-Ordner ab (was im Repository gelöscht ist, verschwindet auch dort) und erneuert
  sich danach selbst; eine Änderung am Skript vorher in einem Wegwerf-Ordner durchspielen. Von Hand
  wird auf dem Server nichts geändert. Scheitert das Holen, bleibt die alte Fassung online; bricht
  ein Lauf mittendrin ab, holt ein späterer den Rest nach.
- **`stand.txt`** (nur auf dem Server) nennt den Commit, der gerade online ist.
- **Zählung:** Einmal am Tag zählt `_werkzeuge/zaehlen.py` aus dem Protokoll ohne IP-Adressen die Aufrufe je
  Seite ohne Bots, ab 01.01.2027; gespeichert werden nur Datum, Seite und Anzahl, außerhalb des Web-Ordners.
  Wer mehr speichern will, ändert vorher die Datenschutzerklärung. Das Skript erkennt echte Browser daran, dass
  sie Dateien aus `/stil/` laden; zieht der Ordner um, zieht es mit.
- **`.htaccess`** regelt 404-Seite, Weiterleitung von www, Zwischenspeicher (10 Minuten) und sperrt
  Interna: alles mit `_` oder `.` am Anfang, `CLAUDE.md`, `README.md`, `CNAME`. Ein Fehler darin
  legt die ganze Seite lahm; nach jeder Änderung Startseite, eine Einheit und eine falsche Adresse
  (404) aufrufen.
- GitHub Pages läuft vorerst als Rückweg mit. Bis es abgeschaltet ist, bleiben `CNAME` und
  `_config.yml` liegen.
- Zugang, Domain, Zertifikate und E-Mail: Skill `schule`, Einzelregeln, Marke Happy Matty.

## Beschreibungsdateien und Bauskript

`_werkzeuge/bauen.py` baut die Übersichten aus den Beschreibungsdateien; niemand schreibt sie von
Hand. Im Hauptordner (einmal je Sitzung vorher `pip install pikepdf`):

```bash
python3 _werkzeuge/bauen.py            # prüft und baut; nennt jede geänderte Datei (gehört in den Commit)
python3 _werkzeuge/bauen.py --pruefen  # prüft nur, Rückgabe 1, wenn etwas nicht aktuell ist
python3 _werkzeuge/bauen.py --bestand  # was veröffentlicht ist (Quelle, Stand), darunter Vorhandenes und Vorgemerktes
```

- **Prüft** und bricht bei einem Fehler ab, ohne etwas zu schreiben, mit Datei und Stelle: keine
  `.tex`; kein PDF und kein Ordner, die nicht als freigegeben eingetragen sind; nichts
  Freigegebenes, das fehlt; gültige und vollständige Beschreibungsdateien; Tests und
  Klassenarbeiten nur zusammen mit Lösung und Notentabelle; eindeutige Plätze.
- **Baut** Startseite, `/themen`, `/trainings`, `/ueberblick`, Einstiegsseiten der Bildungsgänge, Themenseiten,
  Übersicht jeder Themeneinheit, `/<thema>/probeklassenarbeit`, `/<thema>/klassenarbeit`,
  `/<thema>/wiederholungsklassenarbeit`. Kennzeichen, Zählungen, Reihenfolge, Seitenzahlen und
  „· mit Test“ ergeben sich aus den Beschreibungsdateien; das HTML steht im Skript.
- **Baut nicht:** interaktive Seiten, Datenschutzerklärung, Impressum, „Über happymatty“ (`/info`),
  `404.html`, Weiterleitungen, PDFs. Dort erneuert es nur die Kennungen `?v=…` im Kopf, ergänzt fehlende Verweise auf Symbol und
  Manifest und nimmt Verweise auf den ruhenden Weihnachtsschmuck heraus; einem PDF trägt es den Titel
  ein. Weil jeder Verweis auf `basis.css`, `farbe.js`, `buehne.js`, `denkfunken.js`, `app.js` und die Symbole eine
  Kennung aus dem Inhalt trägt, läuft das Skript nach jeder Änderung an diesen Dateien und bei jeder
  neuen Seite. Band und Fußzeile von Datenschutzerklärung, Impressum, `/info` und `404.html` stehen von Hand
  in diesen Dateien: Ändert sich das Gerüst, zieht der Thread sie dort nach.

### `_einheit.json`

Im Ordner der Themeneinheit, z. B. `rechnen-mit-zahlen/zahlenjagd/_einheit.json`:

```json
{
  "titel": "Zahlenjagd",
  "kennung": null,
  "teilthema": "Addition und Subtraktion",
  "beschreibung": "Zahlenkarten, Wege und Zahlenmauern",
  "bildungsgaenge": ["BF1"],
  "bereiche": [],
  "platz": 2,
  "kurzadresse": "zahlenjagd",
  "aufgabenblatt": { "vorhanden": true, "freigegeben": true, "quelle": "Zahlenjagd_Aufgabenblatt_v2.pdf", "stand": "10.11.2026" },
  "musterloesung": { "vorhanden": true, "freigegeben": true, "quelle": "Zahlenjagd_Loesung_v2.pdf", "stand": "10.11.2026" },
  "interaktiv": { "vorhanden": false, "freigegeben": false },
  "probetest": {
    "test": { "vorhanden": true, "freigegeben": true, "quelle": "Zahlenjagd_Probetest_v2.pdf", "stand": "10.11.2026" },
    "loesung": { "vorhanden": true, "freigegeben": true, "quelle": "Zahlenjagd_Probetest_Loesung_v2.pdf", "stand": "10.11.2026" },
    "notentabelle": { "vorhanden": true, "freigegeben": true, "quelle": "Zahlenjagd_Probetest_Notentabelle_v2.pdf", "stand": "10.11.2026" }
  },
  "kurztest": {
    "fassungen": [
      {
        "fassung": 1,
        "test": { "vorhanden": true, "freigegeben": false, "quelle": "Zahlenjagd_Kurztest_F1_v2.pdf", "stand": "10.11.2026" },
        "loesung": { "vorhanden": true, "freigegeben": false, "quelle": "Zahlenjagd_Kurztest_F1_Loesung_v2.pdf", "stand": "10.11.2026" }
      }
    ],
    "notentabelle": { "vorhanden": true, "freigegeben": false, "quelle": "Zahlenjagd_Kurztest_Notentabelle_v2.pdf", "stand": "10.11.2026" }
  }
}
```

| Eintrag | Inhalt |
|---|---|
| `titel` | Titel wie auf dem Blatt: Überschrift der Übersicht, Eintrag auf der Themenseite, Seiten- und PDF-Titel |
| `kennung` | Kürzel aus der Reihenplanung (`LF1`, `QF5`); `null`, wenn das Blatt keins trägt (BF1-Reihe Rechnen mit Zahlen) |
| `teilthema` | Pflicht; Kopfzeile der Übersicht und Anfang der Beschreibung |
| `beschreibung` | kurzer Text auf der Themenseite hinter „Teilthema – “; „· mit Test“ hängt das Skript an, sobald ein Probetest oder Kurztest-Fassungen veröffentlicht sind |
| `bildungsgaenge` | Bildungsgänge, die die Einheit bearbeiten (Kennzeichen, Einstiegsseiten, Zählung) |
| `bereiche` | weitere Bereiche, vorgesehen `"Grundlagen"`; sonst `[]` |
| `platz` | Platz in der Reihe (1, 2, 3 …) |
| `kurzadresse` | Ziel des QR-Codes: die Kennung klein (`lf2`), ohne Kennung ein kurzes Wort; höchstens 10 Zeichen, dauerhaft. Bei jeder neuen Einheit eintragen |
| `zuerst` | `"interaktiv"`, wenn das Training vor dem Aufgabenblatt online geht, sonst weglassen. Pflicht in diesem Fall, ohne Rückfrage; einmal gesetzt, ändert ihn niemand mehr |
| `aufgabenblatt`, `musterloesung`, `interaktiv` | je ein Dokument (Pflicht) |
| `probetest` | `test`, `loesung`, `notentabelle`; weglassen, wenn es keinen gibt |
| `probetests` | statt `probetest`, wenn es mehrere gibt: Liste, je `nummer`, `test`, `loesung`, `notentabelle`; nie beides |
| `ohne_aufgabenblatt` | `true`, wenn die Einheit kein Aufgabenblatt hat und die Übersicht die Karten Aufgabenblatt und Musterlösung gar nicht zeigt (nur auf Wort der Lehrkraft); Aufgabenblatt und Musterlösung dann nicht vorhanden, interaktive Seite freigegeben; „zuerst“ ist dann nicht nötig; sonst weglassen |
| `kurztest` | `fassungen` (je `fassung`, `test`, `loesung`) und `notentabelle`; weglassen, wenn es keinen gibt |

Jedes **Dokument**:

| Eintrag | Inhalt |
|---|---|
| `vorhanden` | `true`, wenn es die Datei gibt (im Backup oder bei der Lehrkraft) |
| `freigegeben` | `true`, wenn sie auf die Website darf; nur dann liegt sie hier |
| `quelle` | Pflicht, wenn vorhanden: Dateiname mit Versionsnummer wie im Backup. Auf der Website heißt die Datei genauso ohne `_v…` und liegt im Ordner der Einheit. Bei `interaktiv` Name mit Version, Pflicht ab Freigabe |
| `stand` | `TT.MM.JJJJ`; Pflicht, wenn freigegeben: Tag, an dem diese Version online ging |
| `hinweis` | freiwillig, erscheint nirgends. Stimmt er nicht mehr, passt ihn der Thread an; was er verbietet („nicht veröffentlichen“), bleibt |
| `text` | nur `interaktiv`, Pflicht ab Freigabe: Zeile unter dem Kartentitel, „Verstehen“ bei einer Erklär-App, sonst „Trainieren“ |
| `beilagen` | nur `interaktiv`, freiwillig: PDFs, die nur die Seite selbst verlinkt, je `titel`, `quelle`, `stand`; sie liegen ohne `_v…` in `interaktiv/`, sind mit der Seite freigegeben, bekommen keine Karte und enthalten eine Lösung nur auf Wort der Lehrkraft (so Level 4 im Korbwurf) |

Was es nicht gibt: `{ "vorhanden": false, "freigegeben": false }`. Die Beschreibungsdateien sind
auf GitHub öffentlich lesbar (die Website liefert sie nicht aus): nur Titel, Dateinamen, Versionen,
Daten und kurze Hinweise, nie Aufgaben, Lösungen, Punktzahlen oder etwas über Schüler.

### `_thema.json`

Im Ordner des Themas; legt in der Regel die HappyMatty Werkstatt an.

| Eintrag | Inhalt |
|---|---|
| `titel` | Name des Themas |
| `kennung` | Kürzel der Reihe (`LF`, `QF`) oder `null` |
| `fach` | `Mathematik` (später `BWL`) |
| `unterzeile` | Teile des Themas, so wie die Lehrkraft sie vorgibt, oder `null` |
| `bildungsgang` | Bildungsgang des Themas: Zurück-Link der Themenseite, Gruppe auf `/themen` |
| `reihenfolge` | Platz unter den Themen dieses Bildungsgangs, in der Reihenfolge des Unterrichts |
| `probeklassenarbeit`, `klassenarbeit`, `wiederholungsklassenarbeit` | freiwillig: `bildungsgaenge` und `test`, `loesung`, `notentabelle`; PDFs in `<thema>/probeklassenarbeit/`, `<thema>/klassenarbeit/` bzw. `<thema>/wiederholungsklassenarbeit/`. `probeklassenarbeit` kennt dazu `interaktiv` (Dokument wie in `_einheit.json`): die interaktive Fassung, Seite `<thema>/probeklassenarbeit/interaktiv/index.html`, vierte Karte; und `vorlaeufig` (`TT.MM.JJJJ`): graues Schild „Vorläufige Version“ mit Datum neben der Überschrift, solange sie noch überarbeitet wird |
| `powercheck` | freiwillig: Dokument wie `interaktiv` mit `bildungsgaenge`; Seite `<thema>/powercheck/index.html`, Seitentitel `happymatty/<Thema>/PowerCheck`, `text` „Training für die gesamte Lernreihe.“ |

### Neue Themeneinheit, neue Version, Freigabe

**Neue Einheit:**

1. `git pull`. Das Thema muss es geben (`<thema>/_thema.json`). Ordner
   `<thema>/<titel-der-einheit>/` anlegen.
2. Freigegebene PDFs hinein, je unter dem Namen aus `quelle` ohne `_v…`: Aufgabenblatt, Probetest
   mit Lösung und Notentabelle; Musterlösung und Kurztest-Fassungen nur nach ausdrücklicher
   Freigabe. Nie eine `.tex`.
3. Interaktive Seite als `interaktiv/index.html` (Gestaltung, Interaktive Seiten).
4. `_einheit.json` mit allem, was es gibt, auch Nicht-Freigegebenem; kommt das Training zuerst, mit
   `"zuerst": "interaktiv"`.
5. `bauen.py`, alles mit den vom Skript genannten Dateien in einem Commit hochladen („LF3 Titel v2
   veröffentlicht“), `warten_bis_online.py`, im Backup sichern.

**Neue Version:** PDF unter demselben Namen ersetzen, `quelle` und `stand` anpassen, Skript. Eine
freigegebene Lösung kommt mit.

**Lösung freigeben** (etwa „Lösung LF2 freigeben“): Lösungen kommen erst ins Repository, wenn die
Lehrkraft sie ausdrücklich freigibt; eine graue Karte schützt nicht, die Adresse ist erratbar. Dann
die Lösung aus dem Backup ohne `_v…` in den Ordner, `"freigegeben": true` und `stand`, Skript.

**Freigabe zurücknehmen** (nur auf Wort der Lehrkraft): PDFs löschen, `"freigegeben": false`, im
`hinweis` Datum und Grund, Skript. Die PDF-Adressen entfallen ohne Weiterleitung.

**Weiterer Bildungsgang** einer Einheit: in `bildungsgaenge` ergänzen, Skript. Den ersten zweiten
Bildungsgang überhaupt trägt die Werkstatt ein und ergänzt in `basis.css` den Abstand zwischen zwei
Kennzeichen.

## Ordner einer Themeneinheit

| Datei | Inhalt |
|---|---|
| `_einheit.json` | Beschreibungsdatei |
| `index.html` | Übersicht, vom Skript gebaut |
| `interaktiv/index.html` | interaktive Seite, Adresse `…/<titel>/interaktiv`; Beilagen als PDF daneben |
| `<Kürzel>_<Titel>_Aufgabenblatt.pdf`, `<Kürzel>_<Titel>_Loesung.pdf` | Aufgabenblatt; Musterlösung nur nach Freigabe |

- PDF-Name = `quelle` ohne `_v…`: Beim Herunterladen heißt die Datei wie im Material. Die Kennung im
  PDF-Namen ist die einzige Kennung in einer Adresse.
- **Karten der Übersicht:** drei (Aufgabenblatt, Musterlösung, Interaktiv), mit
  `"zuerst": "interaktiv"` Interaktiv voran; die Reihenfolge bleibt auch später. Mit
  `"ohne_aufgabenblatt": true` nur Interaktiv. Nicht Freigegebenes steht als graue Karte ohne Link:
  Musterlösung „Noch nicht freigeschaltet“, Interaktiv und (bei Training zuerst) Aufgabenblatt
  „Noch nicht vorhanden“.
- **Unter dem Kartentitel** steht, wozu die Schüler die Datei nutzen, dahinter Dateiart und
  Seitenzahl: Aufgabenblatt „Erarbeiten“, Lösungen „Vergleichen“, Tests und Arbeiten „Üben“,
  Notentabelle „Welche Note zu deinen Punkten gehört“, Interaktiv „Verstehen“ (Erklär-App) oder
  „Trainieren“.

## Tests

In BF1 und BF2 gehört jeder Test zu einer Themeneinheit und steht auf ihrer Übersicht unter den
Karten, je Testart ein Abschnitt, ohne eigene Seite.

- **Probetest:** wird immer veröffentlicht, mit Lösung und Notentabelle, sobald er da ist. Mehrere
  (`probetests`) stehen untereinander als „Probetest 1“, „Probetest 2“; dann tragen Kartentitel,
  PDF-Titel und Dateiname die Nummer, auch der erste (`LF3_Probetest_1.pdf`).
- **Kurztest:** normalerweise nicht veröffentlicht (kein Abschnitt, keine graue Karte, Fassungen mit
  `"freigegeben": false`). Nur bei ausdrücklicher Freigabe einzelner Fassungen entsteht der
  Abschnitt mit diesen Fassungen, ihren Lösungen und der Notentabelle. Fassungen, die noch eine
  Klasse schreibt, und Nachschreib-Fassungen kommen nie hierher.
- **Klassenarbeiten** über mehrere Einheiten stehen auf der Ebene des Themas (`_thema.json`), je mit
  eigener Seite und einer violetten Karte auf der Themenseite:
  - **Probeklassenarbeit:** geht immer mit Lösung und Notentabelle online; eine interaktive Fassung mit anderen Zahlen bei jedem Start nur nach Freigabe (Seitentitel `happymatty/<Thema>/Probeklassenarbeit/interaktiv`).
  - **Klassenarbeit** und **Wiederholungsklassenarbeit** erscheinen, sobald sie vorhanden sind, bis
    zur Freigabe mit grauen Karten („Wird am Freitag nach der Klassenarbeit veröffentlicht“); auch
    die Gesamtpunktzahl bleibt verborgen und keine der Dateien liegt hier. Freigabe auf das Wort
    „Klassenarbeit freigeben“: die drei PDFs der neuesten Version aus dem Backup ohne `_v…` nach
    `<thema>/klassenarbeit/` (`…/wiederholungsklassenarbeit/`), `"freigegeben": true` und `stand`,
    Skript.
  - Themenseiten verlinken nie direkt auf PDFs. Startseite, Einstiegsseiten und Beschreibungen der
    Einheiten nennen Arbeiten nicht.
- **Notentabellen** gehen immer mit dem Test online, Codelisten nie.
- Dateinamen (wie `quelle` ohne `_v…`) und PDF-Titel:

| Datei | PDF-Titel |
|---|---|
| `<Kürzel>_Probetest.pdf`, `…_Probetest_Loesung.pdf`, `…_Probetest_Notentabelle.pdf` | `happymatty/<Titel>/Probetest`, `…/Lösung Probetest`, `…/Notentabelle Probetest`; bei mehreren mit Nummer (`…/Probetest 2`) |
| `<Kürzel>_Kurztest_<n>.pdf`, `…_Kurztest_Loesung_<n>.pdf`, `…_Kurztest_Notentabelle.pdf` | `happymatty/<Titel>/Kurztest Fassung <n>`, `…/Lösung Kurztest Fassung <n>`, `…/Notentabelle Kurztest` |
| `probeklassenarbeit/QF_Probeklassenarbeit.pdf` usw. | `happymatty/<Thema>/Probeklassenarbeit`, `…/Lösung Probeklassenarbeit`, `…/Notentabelle Probeklassenarbeit` |
| `klassenarbeit/QF_Klassenarbeit.pdf` usw. | `happymatty/<Thema>/Klassenarbeit`, `…/Lösung Klassenarbeit`, `…/Notentabelle Klassenarbeit` |
| `wiederholungsklassenarbeit/QF_Klassenarbeit_Wiederholung.pdf` usw. | `happymatty/<Thema>/Wiederholungsklassenarbeit` usw. |

Die BF1-Reihe Rechnen mit Zahlen heißt noch nach altem Muster (`Zahlenjagd_Kurztest_F1_v2.pdf`);
alles Neue nach Skill `mathe` (`LF1_Kurztest_1_v19.1.pdf`).

## Seiten

Zwei Wege zum Material: nach Thema für alle, nach Bildungsgang für die Schüler. Das HTML baut das
Skript.

- **Startseite** `/`: oben die Bühne mit Staub und Lichtfunken (Gestaltung), darin „happymatty.de“ und die
  Überschrift „Mathematik für berufsbildende Schulen“; unter „Klassen“ eine Kachel je Bildungsgang,
  unter „Alle Themen und Trainings“ die blaue Karte **Themenbereiche** und die grüne Karte
  **Interaktive Trainings** mit ihren Zahlen. Keine Titel einzelner Blätter, kein Name der Lehrkraft;
  „Über happymatty“ steht in der Fußzeile, nicht als Karte.
- **Über happymatty** `/info`: in einfachen Worten, was die Seite ist, für wen, was sie speichert und wie
  oft sie genutzt wird, weil kaum jemand die Datenschutzerklärung öffnet. Von Hand geschrieben. Ändert
  sich die Datenschutzerklärung (Lernstand, Zählung), zieht der Thread diese Seite im selben Schritt nach.
  Die Grafik der Seitenaufrufe je Monat kommt dazu, sobald einige Monate gezählt sind.
- **Themenbereiche** `/themen`: alle Themen als blaue Karten mit Symbol, Unterzeile und Zahl der
  Themeneinheiten, gruppiert nach Bildungsgang (BF1, BF2, BGY, danach FSTM, DBOS), je Gruppe eine
  Überschrift mit Kennzeichen und Namen des Bildungsgangs, innerhalb nach `reihenfolge`. Ältere
  Themen bleiben stehen. Das Symbol eines Themas steht in `basis.css`
  (`a.thema-karte[href="/<thema>/"]`); ein neues Thema bekommt dort eines.
- **Interaktive Trainings** `/trainings`: alle freigegebenen interaktiven Seiten, je Thema eine
  Überschrift, je Einheit eine grüne Karte direkt auf `…/interaktiv`, danach der PowerCheck.
- **Aufgabenüberblick** `/ueberblick`: für die Lehrkraft, je Training mit Überblick eine grüne Karte auf
  `…/interaktiv#ueberblick`, geordnet wie `/trainings`; ein neues Training erscheint dort von selbst.
  Offen, aber von keiner Seite verlinkt und mit `noindex`, weil die Lösungen dort leicht zu finden
  sind. Adressen ohne Raute (`…/interaktiv/ueberblick`) und andere Schreibweisen (`/überblick`,
  `/uebersicht`) leitet `404.html` weiter, auch bei jedem neuen Training.
- **Themenseite** `/<thema>`: „Themeneinheiten“ nach `platz` (Nummer, Titel, Kennzeichen, „Teilthema –
  Beschreibung“), danach gegebenenfalls „Für die ganze Lernreihe“ mit je einer Karte für PowerCheck
  (Sprungziel `#powercheck`), Probeklassenarbeit, Klassenarbeit und Wiederholungsklassenarbeit, ab
  Tablet-Breite zu zweit nebeneinander.
- **Einstiegsseite je Bildungsgang** `/<kürzel>`: nur seine Themen, je Fach eine Überschrift, mit der
  Zahl der Einheiten dieses Bildungsgangs, ohne Kennzeichen; ohne Material eine graue Karte „Noch
  kein Material“.
- **Kennzeichen** (Klasse `badge`): die Bildungsgänge einer Einheit; unter einer Überschrift ein Link
  auf die Einstiegsseite, in Karten ohne Link. Eine Einheit in mehreren Bildungsgängen trägt alle;
  ihr Thema steht auf `/themen` einmal, in der Gruppe seines `bildungsgang`. Welchen Bildungsgang
  ein Blatt hat, sagt der Name des Reihenplans (`BF2_Reihenplan_…`).

Bildungsgänge: maßgeblich ist `BILDUNGSGAENGE` in `_werkzeuge/bauen.py` (BF1, BF2, BGY aktiv; FSTM
ab dem 2. Halbjahr 2026/27, DBOS ab 2027/28 schaltet die Werkstatt frei). Bereiche: `BEREICHE`,
vorgesehen „Grundlagen“; vor seiner ersten Seite fragt die Werkstatt nach Adresse und Aufbau.

Reservierte Ordner, nie ein Thema: `stil`, `bf1`, `bf2`, `bgy`, `fstm`, `dbos`, `datenschutz`,
`impressum`, `info`, `themen`, `trainings`, `ueberblick`, `uebersicht`. Ordner und Dateien mit `_`
am Anfang liefert der Server nicht aus.

## Gestaltung

Das Gerüst (Startseite, Übersichten, Themenseiten, Textseiten) trägt seit 01.01.2027 den Auftritt
„Mathematik für berufsbildende Schulen“: oben ein tiefblaues Band, darunter eine helle Fläche mit
Kästchenpapier und Karten mit Symbol. Die Farben bedeuten dasselbe wie auf den Aufgabenblättern
(Skill `mathe`: Farben in Matheregeln); ändert sich dort eine, zieht die Website nach. Maße, Klassen
und alle Farbwerte stehen in `stil/basis.css`.

- **Farben:** ein Grau `#6E6E6E` für allen grauen Text; Blau `#0072B2` (Aufgabenblatt, Themen, Links),
  Füllung `#E0EDF8`; Grün `#26870C` (Thema, interaktive Seiten); Akzentlila `#8C57AE`, Füllung
  `#EBE5EF` (Teilthema, Kennzeichen, Kacheln der Bildungsgänge, Tests); Orange `#D55E00` (Lösungen);
  Himmelblau `#3D8DBB` (Notentabellen); Band Tiefblau `#072F4D` bis `#0B5488`, Bühne dunkler, `#0F5F90` bis `#041B2E`; Gesperrtes
  grau gestrichelt, Titel `#9A9A9A`. Aufhellen in OKLCH, nicht mit Weiß mischen.
- **Helle und dunkle Fassung:** Die dunkle Fassung hat eigene, festgelegte Farben
  (`html[data-farbe="dunkel"]` in `basis.css`), keine automatische Umfärbung, weil die Farben Bedeutung
  tragen. Der runde Knopf rechts im Band öffnet die Auswahl „Dunkel“ (Voreinstellung, auch
  auf hell eingestellten Geräten), „Hell“ und „Automatisch“ (folgt dem Gerät; `stil/farbe.js`). Gemerkt
  wird nur „hell“ oder „auto“ im Browser (Schlüssel `hm-farbe`, steht in der Datenschutzerklärung). Interaktive Seiten und PDFs
  bleiben hell.
- **Schrift:** Libertinus Sans, Überschriften und Kartentitel fett. Indie Flower, die Handschrift der
  Blätter, nur in der Kopfzeile über der Überschrift und im Schild „Vorläufige Version“.
- **Band:** auf jeder Seite oben. Links „eine Ebene höher“ (Klasse `zurueck`, Pfeil und Name des
  Ziels): Übersicht und Arbeiten → Thema, Themenseite → Bildungsgang, alle anderen Seiten →
  Startseite. In der Mitte das Logo (Symbol und „happymatty.de“) als Link auf die Startseite, rechts
  der Farbknopf.
- **Bühne der Startseite:** Feiner Staub fliegt herein und bildet den Smiley; er zwinkert, ein Wind löst
  ihn auf, dann entsteht das Koordinatensystem und darin eine Funktion nach der anderen als Strom aus
  Staub, jedes Mal eine andere Art. Wo der Staub am dichtesten ist, blitzen Funken auf. Im Bild stehen
  keine Terme und keine Koordinaten: Es ist Schmuck, ausgeschrieben wird die Mathematik in den Trainings.
  - **Groß und Band:** Wer von außen kommt, sieht die Bühne groß, bis er tippt, wischt, scrollt oder eine
    Taste drückt; dann wird sie zum Band über der Startseite, und ein Tipp irgendwo ins Band macht sie wieder groß.
    Wer über das Logo oder im Verlauf zurückkommt, sieht gleich das Band mit einem Graphen. Groß läuft im
    Querformat kein Graph durch den Titel; im Band laufen flache, breite Graphen hinter ihm durch, ein
    dunkler Schleier hält ihn lesbar.
  - **Sparsam:** höchstens 30 Bilder je Sekunde, Staubmenge nach Gerät und Messung. Sie hält an, wenn sie
    nicht zu sehen ist, und ohne Bedienung nach 20 Minuten groß oder 5 Minuten im Band.
  - **Ruhiges Bild** bei reduzierter Bewegung und wenn ein Gerät die Animation nicht schafft.
  - **Dateien:** `stil/buehne.js` regelt groß und Band, Bedienung, Pausen und das ruhige Bild.
    `stil/denkfunken.js` ist die Animation; sie wird aus einer Quelle im privaten Backup erzeugt
    (`denkfunken/LIESMICH.md`) und hier nie von Hand geändert.
  - Gespeichert wird nichts, geladen wird nichts von außen.
- **Kopfzeile** über der Überschrift, linksbündig: Fach (grau, Link auf die Startseite) · Thema (grün,
  Link auf die Themenseite) · auf der Übersicht einer Einheit Teilthema (lila, ohne Link).
  Themenseite: nur das Fach; Einstiegsseite: voller Name des Bildungsgangs, Überschrift das Kürzel.
  Überschrift linksbündig in der Textfarbe, auf der Themenseite grün.
- **Karten:** weiße Karten mit Symbol links und Pfeil rechts. Die Themeneinheiten einer Reihe tragen
  statt des Symbols ihre Nummer und sind durch eine Linie verbunden. Auf der Übersicht einer Einheit
  und auf den Seiten der Arbeiten sind es Kacheln mit farbiger Füllung (Aufgabenblatt blau, Lösung
  orange, interaktiv grün, Tests lila, Notentabelle himmelblau); die Kacheln der Bildungsgänge sind
  lila mit weißer Schrift.
- **Fußzeile** mittig, zwei Zeilen: kräftig die Links „Über happymatty“, „Datenschutz“ und „Impressum“, am
  Handy nebeneinander und mit Platz für den Finger; darunter klein „CC BY-NC-SA 4.0 · happymatty.de“, ohne
  den Namen der Lehrkraft.
- **Seitentitel** (`<title>`): Startseite `happymatty · Mathematik für berufsbildende Schulen`, sonst
  „happymatty“ vorn, Schrägstriche ohne Leerzeichen: `happymatty/Themenbereiche`,
  `happymatty/Aufgabenüberblick`, `happymatty/bf2`, `happymatty/Lineare Funktionen`,
  `happymatty/Quadratische Funktionen/Probeklassenarbeit`, `happymatty/Mehr als nur steil`,
  `happymatty/Mehr als nur steil/interaktiv`; PDFs `happymatty/Mehr als nur steil/Aufgabenblatt`,
  `…/Lösung`.
- **Interaktive Seiten** tragen vorerst Kopf und Fuß des früheren Gerüsts; angepasst werden sie in
  einem eigenen Schritt. Bis dahin gilt bei der Übernahme jeder neuen Fassung:
  1. Die Startseite des Trainings beginnt mit der Kopfleiste: links das Logo ohne „‹“, ein einfacher
     Link auf `/` (`<a class="logo" id="heim" href="/">`), rechts die Knöpfe der Seite.
  2. Darunter mittig die Kopfzeile in Indie Flower: Fach (grau, Link auf die Startseite) · Thema
     (grün, Link auf die Themenseite) · Teilthema (lila, ohne Link), darunter eine dünne blaue Linie.
  3. Überschrift der Titel des Blatts in Indie Flower blau, darunter klein grau „Interaktives
     Training“, keine Kennung.
  4. Am Fuß mittig „CC BY-NC-SA 4.0 · Patrick Saul · Datenschutzerklärung · Impressum“
     (`<footer class="sfuss">`, Name grün, Rest grau, darüber eine dünne blaue Linie), die Links in
     einem neuen Tab (`target="_blank" rel="noopener"`). Keine sichtbare Versionsnummer; sie steht
     als `data-version` am Footer und in `quelle`.

  Eine Erklär-App, die starr auf einen Bildschirm passt, bekommt Kopf- und Fußzeile nur, wenn sie
  bei 1024 × 768 ohne Scrollen passt; sonst nur das Logo, und der Text der Fußzeile steht klein
  unter dem Titel. Prüfen bei 1024 × 768, 1366 × 768 und 390 × 780.
- **Symbol** (Tab, Lesezeichen, Home-Bildschirm, Logo): weißer, wie von Hand gezeichneter Smiley auf
  Akzentblau, um 17° gegen den Uhrzeigersinn gekippt; Vorlage `_werkzeuge/symbol.svg`. Dateien
  `favicon.ico` (16, 32, 48 px), `apple-touch-icon.png` (180 px), `stil/icon-32.png`,
  `stil/icon-192.png`, quadratisch ohne runde Ecken; danach das Skript. Im Logo zwinkert er
  (`.logo::after` in `basis.css`), nicht bei reduzierter Bewegung und nicht auf interaktiven Seiten;
  ändert sich das Symbol, ziehen Fleck und Bogen nach.
- **Datenschutzerklärung** (`/datenschutz`): Stand-Zeile mit dem Datum der Veröffentlichung; „Dein
  Recht auf Widerspruch“ abgesetzt im Kasten (Klasse `kasten`, Art. 21 Abs. 4 DSGVO).

## Symbol auf dem Home-Bildschirm

Am iPad beendet jeder schnelle Strich nach unten das echte Vollbild. Deshalb lässt sich happymatty
dort als Symbol ablegen und läuft dann ohne Leiste von Safari.

- **Vollbild-Knopf** rechts im Band der Startseite, wie in den Trainings: Vollbild an Tafel, Mac und Android
  (endet, sobald man eine andere Seite öffnet); am iPad und iPhone das Fenster „Mehr Platz“, das erklärt,
  wie das Symbol entsteht. Vom Symbol geöffnet fehlt der Knopf (`stil/app.js`).
- `site.webmanifest` macht aus der ganzen Website eine App: Ein Symbol genügt, auch wenn es in einem
  Training angelegt wurde. Den Verweis darauf ergänzt `bauen.py` auf jeder Seite.
- **PDFs** hätten in der App keinen sichtbaren Weg zurück. `stil/app.js` öffnet sie dort unter
  `www.happymatty.de`, also außerhalb der App; dann zeigt iPadOS eine Leiste mit Schließen. Die
  `.htaccess` nimmt PDFs dafür von der Weiterleitung von www aus. Verlinkt eine interaktive Seite
  selbst ein PDF, macht sie es genauso (Muster: `pdfAdresse` im Korbwurf).
- Der Lernstand der App ist vom Lernstand in Safari getrennt.

## Saison: Weihnachtszeit (ruht)

Bis 31.12.2026 sah das Gerüst vom 24. November bis 6. Januar weihnachtlich aus. Zum neuen Gerüst
passt dieser Schmuck nicht: Seit 01.01.2027 lädt ihn keine Seite mehr, und `bauen.py` nimmt Verweise
darauf heraus. Wie eine Saison im neuen Gerüst aussieht, entscheidet die Lehrkraft (Idee: Der Staub
der Startseite formt eigene Figuren).

- **Was noch hier liegt:** `stil/saison.css`, `stil/saison.js`, die Bilder in `stil/weihnachten/`
  (erzeugt mit `python3 _werkzeuge/weihnachten/bilder.py`) und der Klang `stil/weihnachten/klang.js`.
  Gelöscht wird davon nur auf Wort der Lehrkraft.
- **Klaviertöne:** „Salamander Grand Piano V3“ von Alexander Holm, CC BY 3.0, in
  `stil/weihnachten/klavier/` (mit `QUELLE.txt`), erzeugt mit
  `python3 _werkzeuge/weihnachten/klavier.py <Ordner mit den flac-Dateien> stil/weihnachten/klavier`.
  **Die Lizenz verlangt die Namensnennung:** Sie steht im Impressum unter „Quellen“, solange die
  Dateien hier liegen.
- **Für jede künftige Saison gilt:** nur das Gerüst, interaktive Seiten und PDFs bleiben unverändert;
  nichts wird gespeichert, nichts von fremden Servern geladen; bei reduzierter Bewegung ruht alles,
  im Druck erscheint nichts; kein Schmuck verdeckt Schrift, auf dem Handy rutscht nichts tiefer;
  nichts erklingt von selbst. Claude bremst, wenn etwas zu viel, zu aufwendig oder zu fehleranfällig
  wird.

## Inhalte auf den öffentlichen Seiten

- Patrick Saul darf als Autor genannt werden. Das Gerüst nennt ihn seit 01.01.2027 nicht mehr; sein
  Name steht im Impressum, in der Datenschutzerklärung und vorerst in den Fußzeilen der interaktiven
  Seiten. Impressum unter `/impressum`; als Anschrift gilt
  ausschließlich die berufliche: „Patrick Saul, c/o BBS Betzdorf-Kirchen, Auf dem Molzberg 14,
  57548 Kirchen“. Kontakt: kontakt@happymatty.de (Postfach bei manitu). Eine private Anschrift,
  private E-Mail-Adressen und deren Anbieter stehen nirgends, auch nicht in diesem Repository.
- Fremde Inhalte brauchen eine freie Lizenz und werden im Impressum unter „Quellen“ genannt; die
  Dateien liegen auf dem eigenen Server.
- Nichts über Claude oder darüber, wie die Seiten entstehen.

## Interaktive Seiten: Herkunft und Datenschutz

Jede Seite läuft ohne Claude: kein `window.claude`, keine Artifact-Datenbank, möglichst nichts von
fremden Servern. Lädt eine Seite etwas von fremden Servern, setzt sie Cookies, speichert sie
weitere Daten im Browser oder kommt eine Statistik hinzu, passt der Thread die
Datenschutzerklärung im selben Schritt an oder fragt vorher.

## Was veröffentlicht ist

Nur in den Beschreibungsdateien; Übersicht mit `python3 _werkzeuge/bauen.py --bestand`.

Frühere Adressen ohne Weiterleitung: `/rationale-zahlen` (heute
`/rechnen-mit-zahlen`), `/lineare-funktionen/kurztest-1` und PDF-Adressen, die bis 18.12.2026 anders
hießen (`aufgabenblatt.pdf`, `loesung.pdf`, `probetest.pdf`, `LF2_Probetest….pdf` und
`LF3_Probetest….pdf` ohne Nummer), sowie die zurückgezogenen `LF1_Kurztest_….pdf`.
