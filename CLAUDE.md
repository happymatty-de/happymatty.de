# happymatty.de

Dieses Repository ist die Website `happymatty.de`, ausgeliefert über GitHub Pages: Aufgabenblätter
(PDF) und interaktive Seiten für den Unterricht, ohne Login per Link erreichbar, unabhängig von
Claude. **Das Repository ist öffentlich:** Alles hier kann jeder lesen, auch den Git-Verlauf.

Diese Datei regelt die Technik der Website. Wie Claude arbeitet, fragt und meldet, steht im Skill
`schule`; Grundsätze der interaktiven Seiten im Skill `interaktiv`. Den Verlauf dieser Datei und
die Begründungen hält das private Backup `happymatty-de/unterrichtsmaterial` fest.

Die Übersichten schreibt niemand von Hand: `_werkzeuge/bauen.py` baut sie aus den
Beschreibungsdateien (Abschnitt „Beschreibungsdateien und Bauskript“).

## Wer schreibt

- **Threads des Schulprojekts** und **Claude Code** dürfen alles, auch diese Datei.
- Ein Thread zu einer Reihe schreibt in der Regel **nur in den Ordner seiner Themeneinheit**: PDFs,
  `interaktiv/`, `_einheit.json`. Dann `python3 _werkzeuge/bauen.py` und hochladen; die Seiten, die
  das Skript dabei außerhalb seines Ordners neu baut, gehören dazu. Den PowerCheck einer Reihe legt
  der Thread der Reihe selbst ab (`<thema>/powercheck/`, Eintrag `powercheck` in `_thema.json`).
- Die Website als Ganzes pflegt der Bereich **HappyMatty Werkstatt**: `_werkzeuge/`, `stil/`, die
  Seitentypen, neue Themen, Bildungsgänge und Bereiche, `_thema.json`, Datenschutzerklärung,
  Impressum und diese Datei. Braucht ein Thread einer Reihe etwas davon, übernimmt es in der Regel
  ein Werkstatt-Thread.
- Quelldateien und alle PDFs mit Versionsnummer, auch `.tex` und Lösungen, sichert der Thread im
  selben Schritt im privaten Backup (Regeln dort in der `CLAUDE.md`).
- Vor jeder Änderung den aktuellen Stand holen und darauf aufbauen, auch nach einer eigenen Kopie.
- **Codelisten nie veröffentlichen, nie sichern** (Skill `schule`, Codeliste).
- Der Weg über den Ordner `Eingang` mit Claude Code bleibt daneben gültig (Ablauf in der
  `CLAUDE.md` des Backups).

### Mehrere Threads zugleich

Jeder Thread arbeitet mit einer eigenen Kopie; auf GitHub sieht man ihn erst, wenn er hochlädt.

1. **Baustellen-Notiz.** Vor jeder Arbeit `_werkzeuge/baustellen.md` lesen. Wer länger als ein
   paar Minuten baut (Training, Seitentyp, Saison), trägt sich zu Beginn ein und lädt den Eintrag
   sofort auf `main` hoch (Bereich, Gegenstand, Zweig, Dateien und Ordner, Beginn); nach der
   Veröffentlichung im selben Commit wieder austragen. Steht ein Eintrag zu denselben Dateien da,
   wartet der Thread oder stimmt sich mit dem anderen ab. Einen Eintrag, der älter als einen Tag
   ist, löscht er nicht selbst, sondern fragt nach, ob er noch gilt. Kleine Änderungen brauchen
   keinen Eintrag: Stand unmittelbar vorher holen, sofort hochladen.
2. **Lange Arbeiten auf einem eigenen Zweig** `baustelle-<gegenstand>`, Zwischenstände dorthin.
   Online in einem kurzen Schritt am Ende: `main` holen, Zweig daraufsetzen (`git rebase`),
   `bauen.py`, prüfen, auf `main` hochladen. Zweige, die liegen bleiben, stören nicht.
3. **Unmittelbar vor dem Hochladen** `git pull --rebase` und danach das Skript noch einmal, auch
   ohne Konflikt. Konflikte in Dateien, die das Skript nicht baut (diese Datei, `stil/`,
   Datenschutzerklärung), so lösen, dass beide Änderungen bleiben; ist das nicht eindeutig, fragen.
   Nie `git push --force`.

## Begriffe

- **Thema**: Gebiet einer Lernreihe, z. B. Lineare Funktionen (`/lineare-funktionen`).
- **Themeneinheit**: Abschnitt der Reihe mit genau einem Aufgabenblatt, z. B. LF1 „Wie steil ist
  das?“ (`/lineare-funktionen/wie-steil-ist-das`): Aufgabenblatt, Lösung, interaktive Seite,
  Tests. Auf Startseite, Themenbereichen und Themenseite werden Themeneinheiten gezählt.
- **Teilthema**: der Fachbegriff des Abschnitts wie in der Kopfzeile des Blatts, z. B. „Addition
  und Subtraktion“ für „Zahlenjagd“. Fehlt es, fragt Claude nach.
- **Aufgabenblatt**: das PDF für die Schüler. Sagt die Lehrkraft „Arbeitsblatt“ oder
  „Übungsblatt“, ist dasselbe gemeint; auf der Website steht immer „Aufgabenblatt“.
- **Beschreibungsdatei**: `_einheit.json` je Themeneinheit, `_thema.json` je Thema; die einzige
  Stelle, an der steht, was es gibt und was veröffentlicht ist.
- **Bereich** (der Website): weitere Zusammenstellung neben Themen und Bildungsgängen, vorgesehen
  „Grundlagen“, noch ohne Seite.

## Links bleiben dauerhaft gültig

Ein Link, der einmal an Schüler ging, muss über Jahre funktionieren.

- Eine veröffentlichte Seite wird nie gelöscht oder umbenannt, ohne dass an der alten Adresse eine
  Weiterleitung bleibt (Seite mit `rel="canonical"`). Ausnahmen: PDF-Adressen und Seiten, für die
  die Lehrkraft ausdrücklich keine Weiterleitung will.
- Vor jeder Umbenennung oder Verschiebung fragt Claude nach.
- Die Adresse einer Themeneinheit ist ihr Ordnername, nicht ihr Titel.
- Adresse: `happymatty.de/<thema>/<titel-des-arbeitsblatts>`, jede Adresse ein Ordner mit
  `index.html`. Nur Kleinbuchstaben, Wörter mit Bindestrich, ä → ae, ö → oe, ü → ue, ß → ss, keine
  Sonderzeichen („Mal, geteilt – und das Minus?“ → `mal-geteilt-und-das-minus`). Nicht in die
  Adresse: Kennungen (`LF1`), Versionen, Klassen, Bildungsgänge, Schuljahre. Ausnahme: die
  Einstiegsseiten der Bildungsgänge (`/bf2` usw.).

## Ablauf bei Änderungen

- Online ist, was auf `main` liegt. Claude lädt direkt auf `main` hoch, ohne Pull Request; lange
  Arbeiten laufen bis zur Veröffentlichung auf einem eigenen Zweig (oben).
- Commits tragen `happymatty-de <353878744+happymatty-de@users.noreply.github.com>` (mit
  `git config user.name` und `git config user.email` setzen), **nie eine private Adresse**.
- Vor der Arbeit `git pull`, vor dem Hochladen `git pull --rebase`. Konflikte in gebauten Seiten
  (`index.html`): Stand von `main` nehmen und das Skript neu laufen lassen; maßgeblich sind die
  Beschreibungsdateien.
- `git commit`, `git pull --rebase` und `git push` als einzelne Befehle, nicht mit `&&` verkettet
  (in Cloud-Sitzungen lehnt die Rechteprüfung die Kette ab).
- Vor dem Hochladen läuft `python3 _werkzeuge/bauen.py` ohne Fehler. Wer Seitentypen oder
  Gestaltung ändert, sieht sie sich zusätzlich im Browser an (Handy-Ansicht, Links, Schriften;
  Safari und iPad nach Skill `schule`, Standards).
- Nach dem Hochladen `python3 _werkzeuge/warten_bis_online.py` (braucht `gh`) und erst dann
  „online“ melden; ohne `gh` „hochgeladen, in wenigen Minuten online“. In Safari danach
  Wahltaste + Cmd + R.
- Vorher fragen: bevor ein veröffentlichter Link umbenannt oder verschoben wird, bevor etwas Neues
  online geht (neue Einheit, neue Seite, Freigabe einer Lösung oder eines Kurztests) und bevor
  etwas gelöscht wird. Ohne Frage gehen online: eine neue Version von bereits Freigegebenem und
  ein Probetest mit Lösung und Notentabelle (Tests).

## Beschreibungsdateien und Bauskript

### Aufruf

Im Hauptordner (einmal je Sitzung vorher `pip install pikepdf`):

```bash
python3 _werkzeuge/bauen.py            # prüft und baut; nennt jede geänderte Datei (gehört in den Commit)
python3 _werkzeuge/bauen.py --pruefen  # prüft nur, Rückgabe 1, wenn etwas nicht aktuell ist
python3 _werkzeuge/bauen.py --bestand  # was veröffentlicht ist (Quelle, Stand), darunter Vorhandenes und Vorgemerktes
```

Bei einem Fehler bricht es ab, schreibt nichts und nennt Datei und Stelle.

### Was das Skript prüft

Es bricht ab, wenn

- irgendwo eine `.tex` liegt (sie enthält immer die Lösung),
- ein PDF liegt, das in keiner Beschreibungsdatei als freigegeben steht,
- ein freigegebenes PDF oder eine freigegebene interaktive Seite fehlt oder ein Ordner
  `interaktiv/` liegt, der nicht freigegeben ist,
- eine Beilage einer interaktiven Seite fehlt oder in `interaktiv/` ein PDF liegt, das nicht als
  Beilage eingetragen ist,
- eine Beschreibungsdatei kein gültiges JSON ist, ein Pflichteintrag fehlt, ein Eintrag unbekannt
  ist, ein Datum nicht wie `14.11.2026` aussieht, die Quelle eines PDFs keine Versionsnummer trägt
  oder die Quelle einer freigegebenen interaktiven Seite keine Version,
- ein Bildungsgang oder Bereich genannt ist, den es nicht gibt oder der noch keine Seite hat,
- ein Probetest, eine Probeklassenarbeit oder Klassenarbeit nicht zusammen mit Lösung und
  Notentabelle freigegeben ist, eine Kurztest-Fassung nicht mit ihrer Lösung oder freigegebene
  Fassungen ohne die Notentabelle,
- weder Aufgabenblatt noch interaktive Seite einer Themeneinheit freigegeben ist,
- die interaktive Seite freigegeben ist, das Aufgabenblatt nicht, und `"zuerst": "interaktiv"`
  fehlt,
- zwei Einheiten eines Themas denselben `platz` haben oder zwei Themen eines Bildungsgangs dieselbe
  `reihenfolge`,
- ein Ordner ohne Beschreibungsdatei auftaucht (außer reservierten Ordnern, Weiterleitungen und
  `powercheck` eines Themas, dessen `_thema.json` ihn nennt) oder im Ordner einer Einheit eine
  unbekannte Datei liegt.

### Was das Skript baut und was nicht

- **Baut:** Startseite, `/themen`, `/trainings`, Einstiegsseiten der Bildungsgänge, Themenseiten,
  Übersicht jeder Themeneinheit, `/<thema>/probeklassenarbeit`, `/<thema>/klassenarbeit`,
  `/<thema>/wiederholungsklassenarbeit`.
  Kennzeichen, Zählungen, Reihenfolge, Seitenzahlen der PDFs und „· mit Test“ ergeben sich aus den
  Beschreibungsdateien. Das HTML dieser Seiten steht im Skript; der Abschnitt „Seiten“ unten
  beschreibt, was es erzeugt.
- **Baut nicht:** interaktive Seiten, Datenschutzerklärung, Impressum, Weiterleitungen. Dort
  erneuert es nur die Kennungen `?v=…` im Kopf und ergänzt fehlende Verweise auf das Symbol und,
  wo die Seite `basis.css` lädt, auf `saison.css` und `saison.js`.
- **Kennungen im Kopf:** An jeden Verweis auf `/stil/basis.css`, `saison.css`, `saison.js` und die
  Symbole (`favicon.ico`, `stil/icon-32.png`, `apple-touch-icon.png`) hängt es eine Kennung aus dem
  Inhalt der Datei, damit Browser keine alte Fassung aus dem Zwischenspeicher zeigen. Deshalb läuft
  es nach jeder Änderung an diesen Dateien und bei jeder neuen Seite.
- **PDFs** erzeugt es nie. Fehlt einem freigegebenen PDF der Titel oder stimmt er nicht, trägt es
  ihn ein (Seitentitel unten); Inhalt und Aussehen bleiben gleich.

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
| `zuerst` | `"interaktiv"`, wenn das Training vor dem Aufgabenblatt online geht, sonst weglassen. Pflicht in diesem Fall, ohne Rückfrage; einmal gesetzt, ändert ihn niemand mehr |
| `aufgabenblatt`, `musterloesung`, `interaktiv` | je ein Dokument (Pflicht) |
| `probetest` | `test`, `loesung`, `notentabelle`; weglassen, wenn es keinen gibt |
| `probetests` | statt `probetest`, wenn es mehrere gibt: Liste, je `nummer`, `test`, `loesung`, `notentabelle` (erste: LF3, 15.12.2026); nie beides |
| `ohne_aufgabenblatt` | `true`, wenn die Einheit kein Aufgabenblatt hat und die Übersicht die Karten Aufgabenblatt und Musterlösung gar nicht zeigt (nur auf Wort der Lehrkraft; erste: LF3, 15.12.2026); Aufgabenblatt und Musterlösung dann nicht vorhanden, interaktive Seite freigegeben; „zuerst“ ist dann nicht nötig; sonst weglassen |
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
| `beilagen` | nur `interaktiv`, freiwillig: PDFs, die nur die Seite selbst verlinkt, je `titel`, `quelle`, `stand`; sie liegen ohne `_v…` in `interaktiv/`, sind mit der Seite freigegeben, bekommen keine Karte und enthalten nie eine Lösung |

Was es nicht gibt: `{ "vorhanden": false, "freigegeben": false }`. Die Beschreibungsdateien sind
auf GitHub öffentlich lesbar (Pages liefert sie nicht aus): nur Titel, Dateinamen, Versionen,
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
| `probeklassenarbeit`, `klassenarbeit`, `wiederholungsklassenarbeit` | freiwillig: `bildungsgaenge` und `test`, `loesung`, `notentabelle`; PDFs in `<thema>/probeklassenarbeit/`, `<thema>/klassenarbeit/` bzw. `<thema>/wiederholungsklassenarbeit/` (Wiederholung einer Klassenarbeit, verhält sich wie die Klassenarbeit; erste: QF, 18.12.2026) |
| `powercheck` | freiwillig: Dokument wie `interaktiv` mit `bildungsgaenge`; Seite `<thema>/powercheck/index.html` |

### Neue Themeneinheit, neue Version, Freigabe

1. `git pull`. Das Thema muss es geben (`<thema>/_thema.json`).
2. Ordner `<thema>/<titel-der-einheit>/` anlegen.
3. Freigegebene PDFs hinein, je unter dem Namen aus `quelle` ohne `_v…`: Aufgabenblatt, Probetest
   mit Lösung und Notentabelle; Musterlösung und Kurztest-Fassungen nur nach ausdrücklicher
   Freigabe. Nie eine `.tex`.
4. Interaktive Seite als `interaktiv/index.html`, mit Seitentitel, Kopf- und Fußzeile (Gestaltung).
5. `_einheit.json` mit allem, was es gibt, auch Nicht-Freigegebenem; kommt das Training zuerst,
   mit `"zuerst": "interaktiv"`.
6. `bauen.py`, Fehler beheben, alles mit den vom Skript genannten Dateien in einem Commit
   hochladen („LF3 Titel v2 veröffentlicht“), dann `warten_bis_online.py`.
7. Im Backup sichern.

- **Neue Version:** PDF unter demselben Namen ersetzen, `quelle` und `stand` anpassen, Skript.
  Eine freigegebene Lösung kommt mit.
- **Freigabe:** PDF hinein, `"freigegeben": true` und `stand`, Skript.
- **Freigabe zurücknehmen** (nur auf Wort der Lehrkraft): PDFs löschen, `"freigegeben": false`,
  im `hinweis` Datum und Grund, Skript. Die PDF-Adressen entfallen ohne Weiterleitung.
- **Weiterer Bildungsgang:** in `bildungsgaenge` ergänzen, Skript. Den ersten zweiten Bildungsgang
  überhaupt trägt die Werkstatt ein und ergänzt dann in `basis.css` den Abstand zwischen zwei
  Kennzeichen (im Browser prüfen).

## Ordner einer Themeneinheit

| Datei | Adresse | Inhalt |
|---|---|---|
| `_einheit.json` | – | Beschreibungsdatei |
| `index.html` | `…/<titel>` | Übersicht, vom Skript gebaut |
| `interaktiv/index.html` | `…/<titel>/interaktiv` | interaktive Seite |
| `interaktiv/<Name>.pdf` | `…/<titel>/interaktiv/<Name>.pdf` | Beilage der interaktiven Seite |
| `<Kürzel>_<Titel>_Aufgabenblatt.pdf` | `…/<titel>/<Kürzel>_<Titel>_Aufgabenblatt.pdf` | Aufgabenblatt |
| `<Kürzel>_<Titel>_Loesung.pdf` | ebenso | Musterlösung, nur nach Freigabe |

- PDF-Name = `quelle` ohne `_v…` (`QF5_Der_Korbwurf_Aufgabenblatt.pdf`): Beim Herunterladen heißt
  die Datei wie im Material, das Kürzel ordnet die Dateien bei den Schülern. Die Kennung im
  PDF-Namen ist die einzige Kennung in einer Adresse.
- **Karten der Übersicht:** immer drei, außer mit `"ohne_aufgabenblatt": true` (dann nur Interaktiv). Kommt das Aufgabenblatt zuerst: Aufgabenblatt,
  Musterlösung, Interaktiv. Mit `"zuerst": "interaktiv"`: Interaktiv, Aufgabenblatt,
  Musterlösung; die Reihenfolge bleibt auch später. Nicht Freigegebenes steht als graue Karte ohne
  Link (Klasse `gesperrt`): Musterlösung „Noch nicht freigeschaltet“, Interaktiv und (bei
  Training zuerst) Aufgabenblatt „Noch nicht vorhanden“. Die freigeschaltete Musterlösung bekommt
  die Klasse `loesung` (orange).
- **Text unter dem Kartentitel** sagt, wozu die Schüler die Datei nutzen, dahinter Dateiart und
  Seitenzahl (das Skript liest sie aus der Datei; zwischen Zahl und „Seite(n)“ `&nbsp;`):

  | Karte | Text |
  |---|---|
  | Aufgabenblatt | „Erarbeiten (PDF, n Seiten)“ |
  | Musterlösung, Lösungen zu Tests und Arbeiten | „Vergleichen (PDF, n Seiten)“ |
  | Probetest, Kurztest-Fassung, Probeklassenarbeit, Klassenarbeit | „Üben (PDF, n Seiten)“ |
  | Notentabelle | „Welche Note zu deinen Punkten gehört (PDF, 1 Seite)“ |
  | Interaktiv | `text` aus der Beschreibungsdatei: „Verstehen“ (Erklär-App) oder „Trainieren“ |

## Tests

In BF1 und BF2 gehört jeder Test zu einer Themeneinheit und steht auf ihrer Übersicht unter den
drei Karten, je Testart ein Abschnitt (`themenkopf` mit `id`), ohne eigene Seite und ohne Nummer.
Mehrere Probetests (`probetests`) stehen untereinander als „Probetest 1“, „Probetest 2“ (`id="probetest-1"` …),
je mit Test, Lösung und Notentabelle, Kartentitel mit Nummer („Probetest 2“, „Lösung zum Probetest 2“,
„Notentabelle zum Probetest 2“; Lehrkraft 15.12.2026); PDF-Titel dann `happymatty/<Titel>/Probetest 2`, `…/Lösung Probetest 2`,
`…/Notentabelle Probetest 2`, Dateien `<Kürzel>_Probetest_1.pdf`, `<Kürzel>_Probetest_2.pdf` usw. (Nummer immer im Dateinamen, auch bei Probetest 1).

- **Probetest:** wird immer veröffentlicht, mit Lösung und Notentabelle, sobald er da ist.
- **Kurztest:** normalerweise nicht veröffentlicht (kein Abschnitt, keine graue Karte, Fassungen
  mit `"freigegeben": false`). Nur bei ausdrücklicher Freigabe einzelner Fassungen entsteht der
  Abschnitt mit diesen Fassungen, ihren Lösungen und der Notentabelle. Fassungen, die noch eine
  Klasse schreibt, und Nachschreib-Fassungen kommen nie hierher.
- **Klassenarbeiten** über mehrere Einheiten stehen auf der Ebene des Themas (`_thema.json`):
  - Die **Probeklassenarbeit** geht immer mit Lösung und Notentabelle online: Seite
    `/<thema>/probeklassenarbeit` mit drei Karten, auf der Themenseite der Abschnitt
    „Probeklassenarbeit“ mit einer violetten Karte („Die ganze Reihe zum Üben vor der
    Klassenarbeit · mit Lösung und Notentabelle“).
  - Die **Klassenarbeit** erscheint, sobald sie vorhanden ist, bis zur Freigabe mit grauen Karten
    („Wird am Freitag nach der Klassenarbeit veröffentlicht“); auch die Gesamtpunktzahl bleibt bis
    dahin verborgen. Auf der Themenseite der Abschnitt „Klassenarbeit“ mit einer violetten Karte
    („Die Klassenarbeit zur ganzen Reihe · mit Lösung und Notentabelle“). Freigabe auf das Wort
    „Klassenarbeit freigeben“: die drei PDFs der neuesten Version aus dem Backup ohne `_v…` nach
    `<thema>/klassenarbeit/`, `"freigegeben": true` und `stand`, Skript. Vorher liegt keines davon
    hier.
  - Eine **Wiederholungsklassenarbeit** (Klassenarbeit wiederholt) läuft genauso: Seite
    `/<thema>/wiederholungsklassenarbeit`, auf der Themenseite der Abschnitt
    „Wiederholungsklassenarbeit“ nach „Klassenarbeit“ mit einer violetten Karte („Die Wiederholung
    der Klassenarbeit zur ganzen Reihe · mit Lösung und Notentabelle“). Die PDFs heißen wie im
    Backup (`QF_Klassenarbeit_Wiederholung.pdf` usw.); PDF-Titel `happymatty/<Thema>/Wiederholungsklassenarbeit`,
    `…/Lösung Wiederholungsklassenarbeit`, `…/Notentabelle Wiederholungsklassenarbeit`.
  - Themenseiten verlinken nie direkt auf PDFs; jede Karte führt eine Ebene tiefer auf eine
    Übersicht. Startseite, Einstiegsseiten und Beschreibungen der Einheiten nennen Arbeiten nicht.
- **Notentabellen** gehen immer mit dem Test online. Codelisten nie.
- Karten je Abschnitt: Test violett (`test`), Lösung orange (`loesung`), Notentabelle hellblau
  (`notentabelle`); beim Kurztest je Fassung Test und Lösung, dann die Notentabelle.
- Dateinamen (wie `quelle` ohne `_v…`) und PDF-Titel:

| Datei | PDF-Titel |
|---|---|
| `<Kürzel>_Probetest.pdf`, `…_Probetest_Loesung.pdf`, `…_Probetest_Notentabelle.pdf` | `happymatty/<Titel>/Probetest`, `…/Lösung Probetest`, `…/Notentabelle Probetest` |
| `<Kürzel>_Kurztest_<n>.pdf`, `…_Kurztest_Loesung_<n>.pdf`, `…_Kurztest_Notentabelle.pdf` | `happymatty/<Titel>/Kurztest Fassung <n>`, `…/Lösung Kurztest Fassung <n>`, `…/Notentabelle Kurztest` |
| `probeklassenarbeit/QF_Probeklassenarbeit.pdf` usw. | `happymatty/<Thema>/Probeklassenarbeit`, `…/Lösung Probeklassenarbeit`, `…/Notentabelle Probeklassenarbeit` |
| `klassenarbeit/QF_Klassenarbeit.pdf` usw. | `happymatty/<Thema>/Klassenarbeit`, `…/Lösung Klassenarbeit`, `…/Notentabelle Klassenarbeit` |

Die BF1-Reihe Rechnen mit Zahlen heißt noch nach altem Muster (`Zahlenjagd_Kurztest_F1_v2.pdf`);
alles Neue nach Skill `mathe` (`LF1_Kurztest_1_v19.1.pdf`).

## Lösungen

Lösungen kommen erst ins Repository, wenn die Lehrkraft sie ausdrücklich freigibt; bis dahin
liegen sie nur im Backup. Eine graue Karte schützt nicht: Die Adresse ist erratbar und das
Repository öffentlich. Freischalten (etwa „Lösung LF2 freigeben“): Lösung aus dem Backup ohne
`_v…` in den Ordner der Einheit, bei `musterloesung` `"freigegeben": true` und `stand`, Skript.
Eine neue Version des Blatts ersetzt eine freigegebene Lösung mit.

## Seiten

Zwei Wege zum Material: nach Thema für alle, nach Bildungsgang für die Schüler.

- **Startseite** `/`: Überschrift „Unterrichtsmaterial“, darunter „von Patrick Saul“ (Indie
  Flower grün, Klasse `unterzeile autor`). Unter „Klassen“ eine Kachel je Bildungsgang; nur sie
  sind direkt anklickbar. Darunter unter „Themen“ die blaue Karte **Themenbereiche** (Klasse
  `bereich`, „3 Themenbereiche · 10 Themeneinheiten“) auf `/themen`, unter „Training“ die grüne
  Karte **Interaktive Trainings** (Klasse `interaktiv`, „6 Trainings“) auf `/trainings`. Keine
  Titel einzelner Blätter.
- **Themenbereiche** `/themen`: alle Themen als blaue Karten (`thema-karte`) mit Kennzeichen,
  Unterzeile (grau, Teile mit Mittelpunkt getrennt) und Zahl der Themeneinheiten. Erst BF1, dann
  BF2, dann BGY (danach FSTM, DBOS), je Bildungsgang eine `<ul class="liste">`, dazwischen
  `<hr class="trenner">` (gestrichelt, Akzentlila); innerhalb nach `reihenfolge`. Ältere Themen
  bleiben stehen.
- **Interaktive Trainings** `/trainings`: alle freigegebenen interaktiven Seiten, je Thema eine
  Überschrift (`themenkopf`, Name in Grün) in der Reihenfolge von `/themen`, darunter je Einheit
  eine grüne Karte nach `platz` (Titel mit Kennzeichen, darunter das Teilthema) direkt auf
  `…/interaktiv`; danach gegebenenfalls die Karte „PowerCheck“ des Themas.
- **Themenseite** `/<thema>`: Kopfzeile nur das Fach, Überschrift das Thema groß in Grün
  (`<h1 class="thema">`). Abschnitt „Themeneinheiten“ (`themenkopf`): alle Einheiten nach
  `platz`, je Titel, Kennzeichen und „Teilthema – Beschreibung“. Danach gegebenenfalls
  „Interaktives Gesamttraining“ (`id="powercheck"`, grüne Karte „PowerCheck“ mit `text`, „Training
  für die gesamte Lernreihe.“), „Probeklassenarbeit“, „Klassenarbeit“, „Wiederholungsklassenarbeit“.
- **Einstiegsseite je Bildungsgang** `/<kürzel>`: nur die Themen dieses Bildungsgangs, je Fach eine
  Überschrift, Themen als blaue Karten mit Unterzeile und Zahl der Einheiten dieses
  Bildungsgangs, ohne Kennzeichen. Ohne Material eine graue Karte „Noch kein Material“ mit „Hier
  erscheinen die Themen, sobald Material online ist.“
- **Kennzeichen** (Klasse `badge`): Akzentlila `#85609E` auf `#EBE5EF`, Indie Flower. Unter einer
  Überschrift ist es ein Link auf die Einstiegsseite seines Bildungsgangs (`<a class="badge"
  href="/bf2/">`), in Karten ohne eigenen Link.
- **Einheit in mehreren Bildungsgängen:** trägt alle Kennzeichen; ihr Thema auf `/themen` alle
  Kennzeichen seiner Einheiten, steht dort einmal in der Gruppe seines `bildungsgang`; auf jeder
  beteiligten Einstiegsseite mit der Zahl der Einheiten dieses Bildungsgangs.
- Welchen Bildungsgang ein Blatt hat, sagt der Name des Reihenplans (`BF2_Reihenplan_…`).

Bildungsgänge: maßgeblich ist `BILDUNGSGAENGE` in `_werkzeuge/bauen.py` (BF1, BF2, BGY aktiv;
FSTM ab dem 2. Halbjahr 2026/27, DBOS ab 2027/28; die Werkstatt schaltet sie dann frei). Bereiche:
`BEREICHE`, vorgesehen „Grundlagen“; bekommt er eine Seite, fragt die Werkstatt vorher nach
Adresse und Aufbau.

Reservierte Ordner, nie ein Thema: `stil`, `bf1`, `bf2`, `bgy`, `fstm`, `dbos`, `datenschutz`,
`impressum`, `themen`, `trainings`. Gemeinsame Gestaltung in `stil/` (`basis.css`, Schriften,
`saison.css`, `saison.js`, `weihnachten/`). Ordner und Dateien mit `_` veröffentlicht GitHub Pages
nicht.

## Gestaltung

Die Seiten sehen aus wie die Aufgabenblätter (Skill `mathe`, Gestaltung). Ändert sich dort etwas an
Farben oder Kopfzeile, zieht die Website nach.

- **Farben:** ein Grau `#6E6E6E` für allen grauen Text; Blau `#0072B2`; Grün `#26870C` (Thema,
  interaktive Seiten); Akzentlila `#85609E`, Füllung `#EBE5EF` (Teilthema, Kennzeichen, Kacheln
  der Bildungsgänge, Tests); Orange `#D55E00` (Lösungen); Hellblau `#59A3CD`, Füllung `#F3F8FB`
  (Notentabellen, Titel etwas kleiner); Aufgabenblatt-Füllung `#E0EDF8`; Gesperrtes grau
  gestrichelt, Titel `#9A9A9A`, Hinweis im Standardgrau. Aufhellen in OKLCH, nicht mit Weiß mischen.
  Kacheln tragen ihre Füllung immer und werden beim Darüberfahren und Antippen weiß.
- **Kopfzeile** mittig in Indie Flower: Fach (grau) · Thema (grün) · auf der Übersicht einer
  Einheit Teilthema (lila, Klasse `teilthema`); darunter eine dünne blaue Linie. Fach ist ein Link
  auf die Startseite, Thema auf seine Themenseite (ohne Unterstreichung, beim Darüberfahren
  unterstrichen), das Teilthema ohne Link. Themenseite: nur das Fach. Einstiegsseite: voller Name
  des Bildungsgangs, Überschrift das Kürzel.
- **Überschrift** mittig in Indie Flower blau, auf der Themenseite grün. Fließtext Libertinus Sans.
  Einträge als Karten mit blauem Rand links, Titel in Indie Flower blau.
- **Kopfleiste:** oben links auf jeder Seite das Logo (`/stil/icon-192.png` mit „happymatty.de“,
  Libertinus Sans fett, `#1F2933`, Klasse `logo`) als Link auf die Startseite; rechts in derselben
  Zeile der Link eine Ebene höher (Klasse `zurueck`, zusammen in `<div class="kopfleiste">`), nie
  ein zweiter Link auf die Startseite; ist er zu lang, bricht er rechtsbündig um.
  - Startseite: Logo ohne Link (`<div class="logo">`), Kopfzeile leer (nur die Linie).
  - Einstiegsseite, `/themen`, `/trainings`, Datenschutzerklärung: nur das Logo; bei `/themen`,
    `/trainings` und Datenschutzerklärung ist die Kopfzeile leer.
  - Themenseite: zurück zum Bildungsgang (`bildungsgang` in `_thema.json`).
  - Übersicht einer Einheit, Probeklassenarbeit, Klassenarbeit: zurück zum Thema.
- **Zwinkern:** Der Smiley im Logo schließt gut 28 Sekunden nach dem Aufruf und dann alle 40
  Sekunden kurz das rechte Auge (`.logo::after` in `basis.css`, Maße wie in
  `_werkzeuge/symbol.svg`). Nicht bei reduzierter Bewegung, nicht im Druck, nicht auf interaktiven
  Seiten (sie laden `basis.css` nicht). Ändert sich das Symbol, ziehen Fleck und Bogen nach.
- **Fußzeile** mittig in Indie Flower: „CC BY-NC-SA 4.0 · Patrick Saul · Datenschutzerklärung ·
  Impressum“, Name grün, Rest grau, Links auf `/datenschutz/` und `/impressum/` ohne
  Unterstreichung, darüber eine dünne blaue Linie.
- **Seitentitel** (`<title>`), „happymatty“ vorn, Schrägstriche ohne Leerzeichen: Startseite
  `happymatty`; `happymatty/Themenbereiche`; `happymatty/Interaktive Trainings`;
  `happymatty/Datenschutzerklärung`; Bildungsgang `happymatty/bf2`; Thema
  `happymatty/Lineare Funktionen`; `happymatty/Quadratische Funktionen/Probeklassenarbeit`
  (ebenso Klassenarbeit, Wiederholungsklassenarbeit, PowerCheck); Übersicht `happymatty/Mehr als nur steil`; interaktive Seite
  `happymatty/Mehr als nur steil/interaktiv`; PDFs `happymatty/Mehr als nur steil/Aufgabenblatt`,
  `…/Lösung`, Tests wie oben.
- **Interaktive Seiten** (Übernahme jeder neuen Fassung):
  1. Startseite des Trainings beginnt mit der Kopfleiste: links das Logo ohne „‹“, ein einfacher
     Link auf `/` (`<a class="logo" id="heim" href="/">`), rechts die Knöpfe der Seite.
  2. Darunter die Kopfzeile wie auf der Übersicht der Einheit (Fach · Thema · Teilthema, Links wie
     dort, blaue Linie).
  3. Überschrift der Titel des Blatts in Indie Flower blau, darunter klein grau „Interaktives
     Training“, keine Kennung.
  4. Am Fuß der Startseite dieselbe Fußzeile wie auf der Website (`<footer class="sfuss">`), die
     Links öffnen einen neuen Tab (`target="_blank" rel="noopener"`). Keine sichtbare
     Versionsnummer; sie steht als `data-version` am Footer und in `quelle`.
  Die übrigen Ansichten eines Trainings bleiben, wie `Trainingsrahmen.md` im Backup sie
  beschreibt. Eine Erklär-App, die starr auf einen Bildschirm passt, bekommt die volle Kopfzeile
  und die Fußzeile nur, wenn sie bei 1024 × 768 ohne Scrollen passt; sonst nur das Logo, und der
  Text der Fußzeile steht klein unter dem Titel. Prüfen bei 1024 × 768, 1366 × 768 und 390 × 780.
- **Symbol** (Tab, Lesezeichen, Home-Bildschirm, Logo): weißer, wie von Hand gezeichneter Smiley
  auf Akzentblau, um 17° gegen den Uhrzeigersinn gekippt; Vorlage `_werkzeuge/symbol.svg`.
  Dateien `favicon.ico` (16, 32, 48 px), `apple-touch-icon.png` (180 px), `stil/icon-32.png`,
  `stil/icon-192.png`, quadratisch ohne runde Ecken. Danach das Skript.
- **Datenschutzerklärung** (`/datenschutz`): Stand-Zeile mit dem Datum der Veröffentlichung; der
  Abschnitt „Dein Recht auf Widerspruch“ abgesetzt im Kasten (Klasse `kasten`, Art. 21 Abs. 4
  DSGVO).

## Saison: Weihnachtszeit

Vom 24. November bis einschließlich 6. Januar sieht das Gerüst weihnachtlich aus, jedes Jahr von
selbst. Ostern kann denselben Weg nutzen.

- **Nur das Gerüst**, also jede Seite, die `stil/basis.css` lädt. Interaktive Seiten und PDFs
  bleiben unverändert und laden die Saison-Dateien nicht.
- **Technik:** `stil/saison.js` im Kopf jeder Seite des Gerüsts setzt vor dem ersten Bild die
  Klasse `weihnachten` an `<html>` und fügt den Schmuck ein; `stil/saison.css` hängt alles an
  `html.weihnachten`. Bilder in `stil/weihnachten/`, erzeugt mit
  `python3 _werkzeuge/weihnachten/bilder.py`; ein geändertes Bild bekommt einen neuen Dateinamen.
  Nichts wird gespeichert, nichts von fremden Servern geladen. Bei reduzierter Bewegung ruht
  alles; im Druck erscheint nichts.
- **Bild:** Nachtblau mit fallendem Schnee, Schrift außerhalb der Kacheln aufgehellt (Variablen
  am Anfang von `saison.css`), Kacheln und Kennzeichen unverändert. Tannengirlande mit
  Lichterkette; Adventskranz rechts auf der Linie der Kopfzeile (ab jedem Adventssonntag eine
  Kerze mehr; trägt die Kopfzeile dort Schrift, auf der Fußlinie, das prüft `saison.js`); drei
  Kugeln an der ersten Kachel (nie an den Klassen-Kacheln); Schnee statt der Fußlinie
  (`schneeboden.svg`, `w-boden`); kleine bewegte Figuren auf der ersten Kachel unter jeder weiteren
  Überschrift und auf den Klassen-Kacheln der Startseite; Schlitten auf der Fußlinie; Mütze am
  Smiley. Das Zwinkern fällt auf den Moment, in dem der Schlitten aus dem Bild ist (gleiche Dauer
  und gleicher Beginn von `w-fahrt` in `saison.css` und `zwinkern` in `basis.css`).
- **Einfach bleiben:** Kein Schmuck verdeckt Inhalt; was Schrift verdecken würde, bleibt weg. Auf
  dem Handy rutscht nichts tiefer. Claude bremst, wenn etwas zu viel, zu aufwendig oder zu
  fehleranfällig wird.
- **Prüfen an einem anderen Tag:** `?datum=2026-12-20` hinter der Adresse; das Datum wandert über
  die Links mit.
- **Klang** (`stil/weihnachten/klang.js`): Die Lichterkette ist ein Glockenspiel (C-Dur von links
  nach rechts). Nur auf der Startseite spielt die goldene Glocke den Kehrreim von Jingle Bells
  (gemeinfrei) in **Fassung 5** (Klavier aus Aufnahmen); `?klang=1` bis `?klang=4` spielen die
  älteren Fassungen und bleiben erhalten. Nichts erklingt von selbst, deshalb kein Ausschalter.
  Töne werden erst kurz vor ihrem Einsatz angelegt (`liedAn`, `vor`; sonst knarzt Safari).
- **Klaviertöne:** „Salamander Grand Piano V3“ von Alexander Holm, CC BY 3.0, in
  `stil/weihnachten/klavier/` (mit `QUELLE.txt`), erzeugt mit
  `python3 _werkzeuge/weihnachten/klavier.py <Ordner mit den flac-Dateien> stil/weihnachten/klavier`;
  geladen erst beim Antippen der Glocke. **Die Lizenz verlangt die Namensnennung:** Sie steht im
  Impressum unter „Quellen“, solange die Dateien hier liegen.
- Aufräumen (der unbenutzte `schneedecke.svg` mit `w-schneedecke` und `schneedecke()`, die älteren
  Klangfassungen) nur auf Wort der Lehrkraft.

## Inhalte auf den öffentlichen Seiten

- Patrick Saul darf als Autor genannt werden. Impressum unter `/impressum`; als Anschrift gilt
  ausschließlich die berufliche: „Patrick Saul, c/o BBS Betzdorf-Kirchen, Auf dem Molzberg 14,
  57548 Kirchen“. Kontakt: kontakt@happymatty.de. Eine private Anschrift, private Adressen und der
  Anbieter des Postfachs stehen nirgends, auch nicht in diesem Repository.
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

Frühere Adressen ohne Weiterleitung: `/rationale-zahlen` (heute `/rechnen-mit-zahlen`),
`/lineare-funktionen/kurztest-1`, die PDF-Adressen `aufgabenblatt.pdf`, `loesung.pdf`,
`probetest.pdf` usw. (bis 12.11.2026) und die LF1-Kurztests `LF1_Kurztest_1.pdf`,
`LF1_Kurztest_2.pdf`, `LF1_Kurztest_Loesung_1.pdf`, `LF1_Kurztest_Loesung_2.pdf`,
`LF1_Kurztest_Notentabelle.pdf` (12. bis 14.11.2026). LF3: `LF3_Probetest.pdf`, `LF3_Probetest_Loesung.pdf`, `LF3_Probetest_Notentabelle.pdf`
(bis 15.12.2026, heute `LF3_Probetest_1…`). LF2: `LF2_Probetest.pdf`, `LF2_Probetest_Loesung.pdf`, `LF2_Probetest_Notentabelle.pdf` (bis 18.12.2026, heute `LF2_Probetest_1…`).
