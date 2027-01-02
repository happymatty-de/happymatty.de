#!/usr/bin/env python3
"""Baut alle Übersichten von happymatty.de aus den Beschreibungsdateien und prüft das Repository.

Aufruf im Hauptordner des Repositorys:
    python3 _werkzeuge/bauen.py             prüfen, dann bauen
    python3 _werkzeuge/bauen.py --pruefen   nur prüfen und sagen, was sich ändern würde; schreibt nichts
    python3 _werkzeuge/bauen.py --bestand   prüfen, dann auflisten, was veröffentlicht ist

Braucht pikepdf (einmal je Sitzung: pip install pikepdf).

Beschreibungsdateien (Format: CLAUDE.md, Abschnitt „Beschreibungsdateien“):
    <thema>/_thema.json              Titel, Unterzeile, Reihenfolge, Probeklassenarbeit, Klassenarbeit, Wiederholungsklassenarbeit
    <thema>/<einheit>/_einheit.json  alles über eine Themeneinheit und ihre Dokumente
Dateien und Ordner mit _ am Anfang liefert der Server nicht aus (.htaccess).

Gebaut werden: Startseite, die Seiten /themen (Themenbereiche) und /trainings (Interaktive
Trainings), die Seite /ueberblick (Links auf den Aufgabenüberblick jedes Trainings, nirgends verlinkt),
Einstiegsseiten der Bildungsgänge, Themenseiten, die Übersicht jeder Themeneinheit,
die Seiten /<thema>/probeklassenarbeit, /<thema>/klassenarbeit und /<thema>/wiederholungsklassenarbeit,
dazu die Kurzadressen für die QR-Codes der Arbeitsblätter (/lf2 leitet zur Themeneinheit weiter).
Nicht gebaut und nicht angefasst werden interaktive Seiten, Datenschutzerklärung, Impressum und
Weiterleitungen; bei ihnen erneuert das Skript nur die Kennungen ?v=… im Kopf (siehe unten).
PDFs werden nie neu erzeugt; fehlt einem freigegebenen PDF der Titel, trägt das Skript ihn ein.

Das Skript bricht ab, ohne etwas zu schreiben, wenn
  - irgendwo im Repository eine .tex liegt,
  - ein PDF im Repository liegt, das in keiner Beschreibungsdatei als freigegeben steht,
  - ein als freigegeben eingetragenes PDF oder eine interaktive Seite fehlt
    oder eine interaktive Seite liegt, die nicht freigegeben ist,
  - eine Beilage einer interaktiven Seite (PDF in interaktiv/) fehlt oder dort ein PDF liegt,
    das nicht als Beilage eingetragen ist,
  - eine Beschreibungsdatei fehlt, unvollständig ist oder unbekannte Einträge hat,
  - ein Test ohne seine Lösung oder Notentabelle freigegeben ist,
  - ein Ordner oder eine Datei auftaucht, die das Skript nicht kennt.

Kennungen im Kopf jeder Seite (früher stil_version.py): An jeden Verweis auf /stil/basis.css und
auf das Symbol der Website (favicon.ico, stil/icon-32.png, apple-touch-icon.png) kommt eine
Kennung aus dem Inhalt der Datei (?v=…). Ändert sich die Datei, ändert sich die Adresse, und die
Browser laden sie neu, statt die alte aus dem Zwischenspeicher zu zeigen (Anlässe 10. und
11.11.2026: Safari zeigte alte Abstände und das alte Symbol).

Saison: Der Weihnachtsschmuck (stil/saison.css, stil/saison.js) gehört zum Gerüst bis 31.12.2026 und
ruht seit dem neuen Gerüst vom 01.01.2027. Keine Seite lädt ihn mehr; Verweise, die noch in einer
Seite stehen, nimmt das Skript heraus (CLAUDE.md, Saison)."""
import datetime
import hashlib
import html
import json
import pathlib
import re
import sys

WURZEL = pathlib.Path(__file__).resolve().parent.parent

# ------------------------------------------------------------------ feste Angaben (ändert nur Claude Code)

# Reihenfolge = Reihenfolge auf der Startseite. „seite“: Einstiegsseite /<kürzel> wird gebaut.
BILDUNGSGAENGE = {
    'BF1': {'name': 'Berufsfachschule I', 'kachel': 'Berufs&shy;fachschule&nbsp;I', 'seite': True},
    'BF2': {'name': 'Berufsfachschule II', 'kachel': 'Berufs&shy;fachschule&nbsp;II', 'seite': True},
    'BGY': {'name': 'Berufliches Gymnasium', 'kachel': 'Berufliches Gymnasium', 'seite': True},
    'FSTM': {'name': 'Techniker-Abendschule', 'kachel': None, 'seite': False},   # ab Januar 2027
    'DBOS': {'name': 'Duale Berufsoberschule', 'kachel': None, 'seite': False},  # ab Schuljahr 2027/28
}
BEREICHE = ['Grundlagen']        # vorgesehen, noch ohne eigene Seite
FAECHER = ['Mathematik', 'BWL']  # Reihenfolge der Überschriften auf den Einstiegsseiten
RESERVIERT = {'stil', 'bf1', 'bf2', 'bgy', 'fstm', 'dbos', 'datenschutz', 'impressum', 'themen', 'trainings',
              'ueberblick', 'uebersicht', 'info',
              'stift-probe'}   # Testseite für den Stift, nirgends verlinkt; nach dem Einbau in die Trainings löschen

KOPF = '''<!DOCTYPE html>
<html lang="de">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{titel}</title>
<link rel="icon" href="/favicon.ico" sizes="any">
<link rel="icon" type="image/png" sizes="32x32" href="/stil/icon-32.png">
<link rel="apple-touch-icon" href="/apple-touch-icon.png">
<link rel="manifest" href="/site.webmanifest">
<link rel="stylesheet" href="/stil/basis.css">
<script src="/stil/farbe.js"></script>
<script src="/stil/app.js"></script>
</head>
'''
# Fußzeile: ohne Namen der Lehrkraft (der steht nur in Impressum und Datenschutzerklärung)
FUSS = ('<footer class="fuss">\n'
        '  <p class="wege"><a href="/info/">Über happymatty</a><a href="/datenschutz/">Datenschutz</a>'
        '<a href="/impressum/">Impressum</a></p>\n'
        '  <p class="lizenz">CC BY-NC-SA 4.0 · <span class="name">happymatty.de</span></p>\n'
        '</footer>\n'
        '</body>\n</html>\n')
LOGO = '<img src="/stil/icon-192.png" alt=""><span>happymatty<small>.de</small></span>'
SEITENNAME = 'Mathematik für berufsbildende Schulen'
# Farben (stil/farbe.js): Der Knopf zeigt die Stellung (Automatisch, Hell oder Dunkel) und öffnet die Auswahl
_SVG = ('viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" '
        'stroke-linejoin="round" aria-hidden="true"')
FARBKNOPF = ('<button class="farbe" type="button" aria-label="Farben" aria-haspopup="menu" aria-expanded="false">'
             f'<svg class="auto" {_SVG}><circle cx="12" cy="12" r="8.5"/><path d="M12 3.5a8.5 8.5 0 0 1 0 17z" fill="currentColor"/></svg>'
             f'<svg class="sonne" {_SVG}><circle cx="12" cy="12" r="4"/>'
             '<path d="M12 2.5v2M12 19.5v2M2.5 12h2M19.5 12h2M5.3 5.3l1.4 1.4M17.3 17.3l1.4 1.4M5.3 18.7l1.4-1.4M17.3 6.7l1.4-1.4"/></svg>'
             f'<svg class="mond" {_SVG}><path d="M20 14.5A8 8 0 0 1 9.5 4a8 8 0 1 0 10.5 10.5z"/></svg>'
             '</button>')
# Die Bühne der Startseite: hinter Name und Titel läuft die Animation (stil/denkfunken.js, Hülle stil/buehne.js)
BUEHNE = ('<header class="buehne" id="buehne">\n'
          '  <canvas id="lichtbild" aria-hidden="true"></canvas>\n'
          # Im Band ist die ganze Fläche ein Knopf: Ein Tipp zeigt die Animation wieder groß (stil/buehne.js)
          '  <button class="kino" id="kino" type="button" aria-label="Animation groß zeigen" title="Animation groß zeigen"></button>\n'
          '  <div class="marke">\n'
          f'    <p class="wortmarke">{LOGO}</p>\n'
          '    <h1><span>Mathematik</span> <span>für berufsbildende Schulen</span></h1>\n'
          '  </div>\n'
          '  <button class="weiter" id="weiter" type="button">Zum Material</button>\n'
          f'  <div class="knoepfe">{FARBKNOPF}'
          # Vollbild; an iPad und iPhone das Fenster „Mehr Platz“ (stil/app.js)
          '<button class="voll" id="vollbild" type="button" aria-label="Vollbild" title="Vollbild">'
          f'<svg class="auf" {_SVG}><path d="M9 4H4v5M15 4h5v5M9 20H4v-5M15 20h5v-5"/></svg>'
          f'<svg class="ab" {_SVG}><path d="M4 9h5V4M20 9h-5V4M4 15h5v5M20 15h-5v5"/></svg></button></div>\n'
          '</header>\n')

ZWECK = {  # Text unter dem Kartentitel, vor „(PDF, n Seiten)“
    'aufgabenblatt': 'Erarbeiten',
    'loesung': 'Vergleichen',
    'probetest': 'Üben',
    'probeklassenarbeit': 'Üben',
    'ueben': 'Üben',
    'notentabelle': 'Welche Note zu deinen Punkten gehört',
}
# Reihenfolge der drei Karten auf der Übersicht, je nachdem, was zuerst gebaut wurde („zuerst“ in _einheit.json)
ZUERST = {
    'aufgabenblatt': ('aufgabenblatt', 'musterloesung', 'interaktiv'),
    'interaktiv': ('interaktiv', 'aufgabenblatt', 'musterloesung'),
}
GESPERRT_LOESUNG = 'Noch nicht freigeschaltet'
GESPERRT_INTERAKTIV = 'Noch nicht vorhanden'
# Arbeiten über die ganze Reihe in _thema.json, je mit Seite /<thema>/<art>
ARBEITEN = {'probeklassenarbeit': 'Probeklassenarbeit', 'klassenarbeit': 'Klassenarbeit',
            'wiederholungsklassenarbeit': 'Wiederholungsklassenarbeit'}
GESPERRT_KLASSENARBEIT = 'Wird am Freitag nach der Klassenarbeit veröffentlicht'

# ------------------------------------------------------------------ Fehler sammeln

fehler = []
unlesbar = set()  # Ordner, deren Beschreibungsdatei nicht lesbar ist: keine Folgefehler zu ihren PDFs


def rel(pfad):
    return pfad.relative_to(WURZEL).as_posix()


def melde(ort, text):
    fehler.append(f'{ort}: {text}')


def esc(text):
    return html.escape(text, quote=False)


# ------------------------------------------------------------------ Beschreibungsdateien lesen und prüfen

DATUM = re.compile(r'^\d{2}\.\d{2}\.\d{4}$')
QUELLE_PDF = re.compile(r'^[^/\\\s]+_v\d+(?:\.\d+)*\.pdf$')
VERSION = re.compile(r'(?<!\w)v\d+(?:\.\d+)*\b')  # interaktiv: „… v1.22“
KENNUNG = re.compile(r'^[A-Z]+\d*$')
ORDNERNAME = re.compile(r'^[a-z0-9]+(?:-[a-z0-9]+)*$')


def lies_json(pfad):
    try:
        return json.loads(pfad.read_text(encoding='utf-8'))
    except json.JSONDecodeError as e:
        melde(rel(pfad), f'kein gültiges JSON (Zeile {e.lineno}, Spalte {e.colno}: {e.msg})')
    return None


def schluessel(ort, obj, pflicht, frei=()):
    """Prüft, dass obj ein Objekt mit allen Pflichteinträgen und keinen unbekannten ist."""
    if not isinstance(obj, dict):
        melde(ort, 'muss ein Objekt { … } sein')
        return False
    for k in pflicht:
        if k not in obj:
            melde(ort, f'„{k}“ fehlt')
    for k in obj:
        if k not in pflicht and k not in frei:
            melde(ort, f'unbekannter Eintrag „{k}“ (Tippfehler?)')
    return True


def wert(ort, obj, k, art, leer=False):
    """Liest obj[k] und prüft den Typ: 'text', 'zahl', 'janein', 'liste' (Liste von Texten)."""
    v = obj.get(k)
    if v is None:
        if not leer and k in obj:
            melde(ort, f'„{k}“ darf nicht null sein')
        return None
    ok = {'text': isinstance(v, str) and v.strip() != '',
          'zahl': isinstance(v, int) and not isinstance(v, bool) and v >= 1,
          'janein': isinstance(v, bool),
          'liste': isinstance(v, list) and all(isinstance(x, str) for x in v)}[art]
    if not ok:
        soll = {'text': 'ein nicht leerer Text', 'zahl': 'eine ganze Zahl ab 1',
                'janein': 'true oder false', 'liste': 'eine Liste von Texten'}[art]
        melde(ort, f'„{k}“ muss {soll} sein')
        return None
    return v


def bildungsgaenge(ort, obj, k='bildungsgaenge'):
    liste = wert(ort, obj, k, 'liste') or []
    if k in obj and not liste:
        melde(ort, f'„{k}“ braucht mindestens einen Bildungsgang')
    for b in liste:
        if b not in BILDUNGSGAENGE:
            melde(ort, f'unbekannter Bildungsgang „{b}“ (bekannt: {", ".join(BILDUNGSGAENGE)})')
        elif not BILDUNGSGAENGE[b]['seite']:
            melde(ort, f'Bildungsgang „{b}“ hat noch keine Seite; die legt nur Claude Code an')
    if len(set(liste)) != len(liste):
        melde(ort, f'„{k}“ nennt einen Bildungsgang doppelt')
    return sorted(set(liste) & set(BILDUNGSGAENGE), key=list(BILDUNGSGAENGE).index)


class Dok:
    """Ein Dokument: vorhanden, freigegeben, Quelle (mit Versionsnummer), Stand, Hinweis."""

    def __init__(self, ort, d, ordner, interaktiv=False, unter='interaktiv', frei_dazu=()):
        self.ort, self.ordner, self.interaktiv, self.unter = ort, ordner, interaktiv, unter      # unter: Ordner der interaktiven Seite (PowerCheck: powercheck)
        self.vorhanden = self.freigegeben = False
        self.quelle = self.stand = self.hinweis = self.text = None
        self.beilagen = []
        frei = ('quelle', 'stand', 'hinweis') + (('text', 'beilagen') if interaktiv else ()) + tuple(frei_dazu)
        if d is None or not schluessel(ort, d, ('vorhanden', 'freigegeben'), frei):
            return
        self.vorhanden = bool(wert(ort, d, 'vorhanden', 'janein'))
        self.freigegeben = bool(wert(ort, d, 'freigegeben', 'janein'))
        self.quelle = wert(ort, d, 'quelle', 'text', leer=True)
        self.stand = wert(ort, d, 'stand', 'text', leer=True)
        self.hinweis = wert(ort, d, 'hinweis', 'text', leer=True)
        if interaktiv:
            self.text = wert(ort, d, 'text', 'text', leer=True)
            b = d.get('beilagen', [])
            if not isinstance(b, list):
                melde(ort, '„beilagen“ muss eine Liste [ … ] sein')
            else:
                self.beilagen = b
        if self.freigegeben and not self.vorhanden:
            melde(ort, 'freigegeben, aber nicht vorhanden')
        if self.vorhanden and not self.quelle:
            melde(ort, 'vorhanden, aber „quelle“ fehlt')
        if self.quelle and not interaktiv and not QUELLE_PDF.match(self.quelle):
            melde(ort, f'„quelle“ muss der Dateiname mit Versionsnummer sein, z. B. '
                       f'„LF1_Probetest_v14.pdf“, nicht „{self.quelle}“')
        if self.quelle and interaktiv and self.freigegeben and not VERSION.search(self.quelle):
            melde(ort, f'„quelle“ einer freigegebenen interaktiven Seite braucht die Version des '
                       f'Artifacts, z. B. „Artifact „Titel“ v1.22“, nicht „{self.quelle}“')
        if self.freigegeben and not self.stand:
            melde(ort, 'freigegeben, aber „stand“ (Datum der Veröffentlichung) fehlt')
        if self.stand:
            try:
                if not DATUM.match(self.stand):
                    raise ValueError
                datetime.datetime.strptime(self.stand, '%d.%m.%Y')
            except ValueError:
                melde(ort, f'„stand“ muss ein Datum wie 14.11.2026 sein, nicht „{self.stand}“')
        if interaktiv and self.freigegeben and not self.text:
            melde(ort, 'freigegeben, aber „text“ (Zeile unter dem Kartentitel) fehlt')

    @property
    def pfad(self):
        """Ort auf der Website: PDF unter dem Namen aus „quelle“ ohne _v…, interaktiv/ als Ordner."""
        if self.interaktiv:
            return self.ordner / self.unter
        if self.quelle and QUELLE_PDF.match(self.quelle):
            return self.ordner / re.sub(r'_v\d+(?:\.\d+)*\.pdf$', '.pdf', self.quelle)
        return None


class Eintrag:
    """Ein Dokument mit allem, was die Übersichten und die Prüfung über es wissen müssen."""

    def __init__(self, dok, inhalt, karte, zweck, klasse, pdf_titel, bg):
        self.dok, self.inhalt, self.karte, self.zweck, self.klasse = dok, inhalt, karte, zweck, klasse
        self.pdf_titel, self.bildungsgaenge = pdf_titel, bg


def testgruppe(ort, d, ordner, frei=()):
    """Probetest, Probeklassenarbeit oder Klassenarbeit: test, loesung, notentabelle."""
    if not schluessel(ort, d, ('test', 'loesung', 'notentabelle'), frei):
        return None
    g = {k: Dok(f'{ort} › {k}', d.get(k), ordner) for k in ('test', 'loesung', 'notentabelle')}
    frei_ = [g[k].freigegeben for k in g]
    if any(frei_) and not all(frei_):
        melde(ort, 'Test, Lösung und Notentabelle gehen nur zusammen online '
                   '(alle drei „freigegeben“: true oder alle false)')
    return g


class Einheit:
    def __init__(self, thema, ordner):
        self.thema, self.ordner = thema, ordner
        self.slug = ordner.name
        datei = ordner / '_einheit.json'
        ort = rel(datei)
        d = lies_json(datei)
        self.eintraege = []
        self.ok = d is not None and schluessel(ort, d, (
            'titel', 'kennung', 'teilthema', 'beschreibung', 'bildungsgaenge', 'bereiche', 'platz',
            'aufgabenblatt', 'musterloesung', 'interaktiv'), ('probetest', 'probetests', 'kurztest', 'zuerst', 'ohne_aufgabenblatt', 'kurzadresse'))
        if not self.ok:
            unlesbar.add(ordner)
            return
        self.titel = wert(ort, d, 'titel', 'text') or self.slug
        self.kennung = wert(ort, d, 'kennung', 'text', leer=True)
        if self.kennung and not KENNUNG.match(self.kennung):
            melde(ort, f'„kennung“ sieht aus wie LF1 oder QF5, nicht „{self.kennung}“')
        self.teilthema = wert(ort, d, 'teilthema', 'text', leer=True)
        if 'teilthema' in d and not self.teilthema:
            melde(ort, '„teilthema“ fehlt; Patrick fragen (siehe CLAUDE.md, Begriffe)')
        self.beschreibung = wert(ort, d, 'beschreibung', 'text') or ''
        self.bildungsgaenge = bildungsgaenge(ort, d)
        self.bereiche = wert(ort, d, 'bereiche', 'liste') or []
        for b in self.bereiche:
            if b not in BEREICHE:
                melde(ort, f'unbekannter Bereich „{b}“ (vorgesehen: {", ".join(BEREICHE)}; '
                           f'neue Bereiche legt nur Claude Code an)')
        self.platz = wert(ort, d, 'platz', 'zahl') or 0
        # Kurzadresse für den QR-Code auf dem Blatt (Patrick 29.12.2026): happymatty.de/lf2. Höchstens
        # 10 Zeichen, sonst wird der Code feiner und in 12 mm nicht mehr sicher lesbar. Gedruckt gilt für immer.
        self.kurzadresse = wert(ort, d, 'kurzadresse', 'text') if 'kurzadresse' in d else None
        k = self.kurzadresse
        if k and (not ORDNERNAME.match(k) or len(k) > 10):
            melde(ort, f'„kurzadresse“: höchstens 10 Zeichen, nur Kleinbuchstaben, Ziffern, Bindestriche, nicht „{k}“')
            self.kurzadresse = None
        # Was zuerst gebaut wurde, steht auf der Übersicht oben (Patrick 03.12.2026). „zuerst“ hält fest,
        # womit die Einheit online ging, und ändert sich danach nie mehr: ohne Eintrag (oder „aufgabenblatt“)
        # Aufgabenblatt, Musterlösung, Interaktiv; mit „interaktiv“ Interaktiv, Aufgabenblatt, Musterlösung
        # (erste: LF3 „Zwei Punkte genügen“). Nicht aus „stand“ ableiten: der ändert sich mit jeder Version.
        self.zuerst = 'aufgabenblatt'
        if 'zuerst' in d:
            z = wert(ort, d, 'zuerst', 'text')
            if z not in ZUERST:
                melde(ort, f'„zuerst“ ist „aufgabenblatt“ oder „interaktiv“, nicht „{z}“')
            else:
                self.zuerst = z
        self.karten = list(ZUERST[self.zuerst])
        # Einheit ganz ohne Aufgabenblatt (erste: LF3 „Zwei Punkte genügen“, Patrick 15.12.2026): die
        # Übersicht zeigt die Karten Aufgabenblatt und Musterlösung gar nicht, auch nicht grau.
        self.ohne_aufgabenblatt = bool(wert(ort, d, 'ohne_aufgabenblatt', 'janein')) if 'ohne_aufgabenblatt' in d else False
        if self.ohne_aufgabenblatt:
            self.karten = [k for k in self.karten if k not in ('aufgabenblatt', 'musterloesung')]

        t, bg = self.titel, self.bildungsgaenge
        self.aufgabenblatt = Dok(f'{ort} › aufgabenblatt', d.get('aufgabenblatt'), ordner)
        self.musterloesung = Dok(f'{ort} › musterloesung', d.get('musterloesung'), ordner)
        self.interaktiv = Dok(f'{ort} › interaktiv', d.get('interaktiv'), ordner, interaktiv=True)
        # Eine Einheit erscheint mit ihrem Aufgabenblatt oder, wenn das Training zuerst kommt, mit ihrer interaktiven Seite;
        # das Aufgabenblatt steht dann als graue Karte da (erste: LF3 „Zwei Punkte genügen“, 29.11.2026), außer mit „ohne_aufgabenblatt“.
        if not self.aufgabenblatt.freigegeben and not self.interaktiv.freigegeben:
            melde(ort, 'eine Themeneinheit erscheint erst mit ihrem Aufgabenblatt oder ihrer interaktiven Seite '
                       '(aufgabenblatt oder interaktiv › „freigegeben“: true)')
        # Kommt das Training zuerst, muss das in der Datei stehen, bevor die Einheit online geht; sonst
        # rutschte die Karte „Interaktiv“ nach unten, sobald das Aufgabenblatt freigegeben wird.
        if self.ohne_aufgabenblatt and (self.aufgabenblatt.vorhanden or self.musterloesung.vorhanden):
            melde(ort, '„ohne_aufgabenblatt“: true, aber Aufgabenblatt oder Musterlösung ist vorhanden')
        if self.ohne_aufgabenblatt and not self.interaktiv.freigegeben:
            melde(ort, '„ohne_aufgabenblatt“: true braucht eine freigegebene interaktive Seite')
        if self.interaktiv.freigegeben and not self.aufgabenblatt.freigegeben and self.zuerst != 'interaktiv' \
                and not self.ohne_aufgabenblatt:
            melde(ort, 'das Training kommt vor dem Aufgabenblatt: „zuerst“: „interaktiv“ eintragen; der Eintrag '
                       'bleibt, auch wenn später das Aufgabenblatt kommt (CLAUDE.md, Ordner einer Themeneinheit)')
        self.eintraege += [
            Eintrag(self.aufgabenblatt, 'Aufgabenblatt', 'Aufgabenblatt', ZWECK['aufgabenblatt'], 'blatt',
                    f'happymatty/{t}/Aufgabenblatt', bg),
            Eintrag(self.musterloesung, 'Musterlösung', 'Musterlösung', ZWECK['loesung'], 'loesung',
                    f'happymatty/{t}/Lösung', bg),
            Eintrag(self.interaktiv, 'interaktiv', 'Interaktiv', None, 'interaktiv', None, bg),
        ]
        # Beilagen der interaktiven Seite: PDFs, die in interaktiv/ liegen und die nur die Seite
        # selbst verlinkt (erste: die Aufgaben zu Level 4 im QF5-Training, 25.11.2026). Ohne Karte.
        for nr, b in enumerate(self.interaktiv.beilagen, 1):
            bo = f'{ort} › interaktiv › beilagen › {nr}'
            if not schluessel(bo, b, ('titel', 'quelle', 'stand')):
                continue
            bt = wert(bo, b, 'titel', 'text') or f'Beilage {nr}'
            dok = Dok(bo, {'vorhanden': True, 'freigegeben': self.interaktiv.freigegeben,
                           'quelle': b.get('quelle'), 'stand': b.get('stand')}, ordner / 'interaktiv')
            self.eintraege.append(Eintrag(dok, f'interaktiv, Beilage „{bt}“', None, None, None,
                                          f'happymatty/{t}/{bt}', bg))

        # Probetests: „probetest“ (einer, ohne Nummer) oder „probetests“ (Liste, je mit „nummer“; erste:
        # LF3 „Zwei Punkte genügen“, Probetest 1 und 2, Patrick 15.12.2026). Auf der Übersicht je ein Abschnitt.
        self.probetests = []  # (nummer oder None, gruppe)
        if 'probetest' in d and 'probetests' in d:
            melde(ort, 'entweder „probetest“ oder „probetests“, nicht beides')
        elif 'probetest' in d:
            g = testgruppe(f'{ort} › probetest', d['probetest'], ordner)
            if g:
                self.probetests.append((None, g))
        elif 'probetests' in d:
            if not isinstance(d['probetests'], list):
                melde(ort, '„probetests“ muss eine Liste [ … ] sein')
            else:
                for i, pd in enumerate(d['probetests']):
                    o = f'{ort} › probetests[{i}]'
                    if not isinstance(pd, dict) or 'nummer' not in pd:
                        melde(o, '„nummer“ fehlt')
                        continue
                    n = wert(o, pd, 'nummer', 'zahl')
                    g = testgruppe(f'{ort} › Probetest {n}', pd, ordner, frei=('nummer',))
                    if g and n is not None:
                        self.probetests.append((n, g))
                nummern = [n for n, _ in self.probetests]
                if len(set(nummern)) != len(nummern):
                    melde(ort, 'ein Probetest ist doppelt eingetragen')
                self.probetests.sort(key=lambda x: x[0])
        for n, p in self.probetests:
            name = f'Probetest {n}' if n is not None else 'Probetest'
            self.eintraege += [
                Eintrag(p['test'], name, name, ZWECK['probetest'], 'test',
                        f'happymatty/{t}/{name}', bg),
                Eintrag(p['loesung'], f'Lösung zum {name}', f'Lösung zum {name}', ZWECK['loesung'],
                        'loesung', f'happymatty/{t}/Lösung {name}', bg),
                Eintrag(p['notentabelle'], f'Notentabelle zum {name}', f'Notentabelle zum {name}',
                        ZWECK['notentabelle'], 'notentabelle', f'happymatty/{t}/Notentabelle {name}', bg),
            ]

        self.fassungen, self.kurztest_notentabelle = [], None
        if 'kurztest' in d:
            self.lies_kurztest(f'{ort} › kurztest', d['kurztest'], ordner)

    def lies_kurztest(self, ort, d, ordner):
        if not schluessel(ort, d, ('fassungen', 'notentabelle')):
            return
        t, bg = self.titel, self.bildungsgaenge
        if not isinstance(d.get('fassungen'), list):
            melde(ort, '„fassungen“ muss eine Liste [ … ] sein')
            return
        nummern = []
        for i, f in enumerate(d['fassungen']):
            o = f'{ort} › fassungen[{i}]'
            if not schluessel(o, f, ('fassung', 'test', 'loesung')):
                continue
            n = wert(o, f, 'fassung', 'zahl')
            if n is None:
                continue
            nummern.append(n)
            o = f'{ort} › Fassung {n}'
            test, loesung = Dok(f'{o} › test', f['test'], ordner), Dok(f'{o} › loesung', f['loesung'], ordner)
            if test.freigegeben != loesung.freigegeben:
                melde(o, 'Fassung und Lösung gehen nur zusammen online')
            self.fassungen.append((n, test, loesung))
            self.eintraege += [
                Eintrag(test, f'Kurztest Fassung {n}', f'Kurztest Fassung {n}', ZWECK['ueben'], 'test',
                        f'happymatty/{t}/Kurztest Fassung {n}', bg),
                Eintrag(loesung, f'Lösung zu Fassung {n}', f'Lösung zu Fassung {n}', ZWECK['loesung'],
                        'loesung', f'happymatty/{t}/Lösung Kurztest Fassung {n}', bg),
            ]
        if len(set(nummern)) != len(nummern):
            melde(ort, 'eine Fassung ist doppelt eingetragen')
        self.fassungen.sort(key=lambda x: x[0])
        nt = self.kurztest_notentabelle = Dok(f'{ort} › notentabelle', d.get('notentabelle'), ordner)
        frei = any(test.freigegeben for _, test, _ in self.fassungen)
        if frei and not nt.freigegeben:
            melde(ort, 'freigegebene Fassungen gehen nur mit der Notentabelle online')
        if nt.freigegeben and not frei:
            melde(ort, 'Notentabelle freigegeben, aber keine Fassung')
        self.eintraege.append(Eintrag(nt, 'Notentabelle zum Kurztest', 'Notentabelle zum Kurztest',
                                      ZWECK['notentabelle'], 'notentabelle',
                                      f'happymatty/{t}/Notentabelle Kurztest', bg))

    @property
    def probetests_online(self):
        return [(n, p) for n, p in self.probetests if p['test'].freigegeben]

    @property
    def probetest_online(self):
        return bool(self.probetests_online)

    @property
    def fassungen_online(self):
        return [(n, t, l) for n, t, l in self.fassungen if t.freigegeben]


class Thema:
    def __init__(self, ordner):
        self.ordner, self.slug = ordner, ordner.name
        datei = ordner / '_thema.json'
        ort = rel(datei)
        d = lies_json(datei)
        self.eintraege, self.einheiten = [], []
        self.probeklassenarbeit = self.klassenarbeit = self.wiederholungsklassenarbeit = self.powercheck = None
        self.ok = d is not None and schluessel(ort, d, (
            'titel', 'kennung', 'fach', 'unterzeile', 'bildungsgang', 'reihenfolge'),
            ('probeklassenarbeit', 'klassenarbeit', 'wiederholungsklassenarbeit', 'powercheck'))
        if not self.ok:
            unlesbar.add(ordner)
            return
        self.titel = wert(ort, d, 'titel', 'text') or self.slug
        self.kennung = wert(ort, d, 'kennung', 'text', leer=True)
        if self.kennung and not KENNUNG.match(self.kennung):
            melde(ort, f'„kennung“ sieht aus wie LF oder QF, nicht „{self.kennung}“')
        self.fach = wert(ort, d, 'fach', 'text') or ''
        if self.fach and self.fach not in FAECHER:
            melde(ort, f'unbekanntes Fach „{self.fach}“ (bekannt: {", ".join(FAECHER)})')
        self.unterzeile = wert(ort, d, 'unterzeile', 'text', leer=True)
        self.bildungsgang = wert(ort, d, 'bildungsgang', 'text')
        if self.bildungsgang and self.bildungsgang not in BILDUNGSGAENGE:
            melde(ort, f'unbekannter Bildungsgang „{self.bildungsgang}“')
        self.reihenfolge = wert(ort, d, 'reihenfolge', 'zahl') or 0
        t = self.titel
        # PowerCheck der Reihe (26.11.2026): eine interaktive Seite zur ganzen Reihe unter /<thema>/powercheck, mit eigener Karte auf der Themenseite
        if 'powercheck' in d:
            o = f'{ort} › powercheck'
            self.powercheck = Dok(o, d['powercheck'], ordner, interaktiv=True, unter='powercheck', frei_dazu=('bildungsgaenge',))
            self.powercheck_bg = bildungsgaenge(o, d['powercheck']) if 'bildungsgaenge' in d['powercheck'] else []
            self.eintraege.append(Eintrag(self.powercheck, 'powercheck', 'PowerCheck', None, 'interaktiv', None, self.powercheck_bg))
        for art, name in ARBEITEN.items():
            if art not in d:
                continue
            o = f'{ort} › {art}'
            frei = ('bildungsgaenge', 'interaktiv', 'vorlaeufig') if art == 'probeklassenarbeit' else ('bildungsgaenge',)
            g = testgruppe(o, d[art], ordner / art, frei=frei)
            if g is None:
                continue
            if 'bildungsgaenge' not in d[art]:
                melde(o, '„bildungsgaenge“ fehlt')
            g['bildungsgaenge'] = bildungsgaenge(o, d[art])
            # Interaktive Fassung der Probeklassenarbeit (erste: Potenzfunktionen): /<thema>/probeklassenarbeit/interaktiv, vierte Karte
            if 'interaktiv' in d[art] and art == 'probeklassenarbeit':
                g['interaktiv'] = Dok(f'{o} › interaktiv', d[art]['interaktiv'], ordner / art, interaktiv=True)
                self.eintraege.append(Eintrag(g['interaktiv'], f'{name} interaktiv', 'Interaktiv', None, 'interaktiv', None, g['bildungsgaenge']))
            # Schild „Vorläufige Version“ neben der Überschrift, mit diesem Stand (31.12.2026)
            g['vorlaeufig'] = d[art].get('vorlaeufig') if art == 'probeklassenarbeit' else None
            if g['vorlaeufig'] is not None and not re.fullmatch(r'\d\d\.\d\d\.\d{4}', str(g['vorlaeufig'])):
                melde(o, '„vorlaeufig“ muss ein Datum TT.MM.JJJJ sein')
            setattr(self, art, g)
            bg = g['bildungsgaenge']
            zweck = ZWECK['probeklassenarbeit'] if art == 'probeklassenarbeit' else ZWECK['ueben']
            self.eintraege += [
                Eintrag(g['test'], name, name, zweck, 'test', f'happymatty/{t}/{name}', bg),
                Eintrag(g['loesung'], f'Lösung zur {name}', f'Lösung zur {name}', ZWECK['loesung'],
                        'loesung', f'happymatty/{t}/Lösung {name}', bg),
                Eintrag(g['notentabelle'], f'Notentabelle zur {name}', f'Notentabelle zur {name}',
                        ZWECK['notentabelle'], 'notentabelle', f'happymatty/{t}/Notentabelle {name}', bg),
            ]

    @property
    def bildungsgaenge(self):
        alle = {b for e in self.einheiten for b in e.bildungsgaenge}
        return [b for b in BILDUNGSGAENGE if b in alle]

    def einheiten_in(self, bg):
        return [e for e in self.einheiten if bg in e.bildungsgaenge]

    @property
    def powercheck_online(self):
        return bool(self.powercheck and self.powercheck.freigegeben)

    @property
    def probeklassenarbeit_online(self):
        return bool(self.probeklassenarbeit and self.probeklassenarbeit['test'].freigegeben)

    @property
    def klassenarbeit_angekuendigt(self):
        """Die Klassenarbeit hat Seite und Karte, sobald sie vorhanden ist; grau bis zur Freigabe."""
        return bool(self.klassenarbeit and self.klassenarbeit['test'].vorhanden)

    @property
    def wiederholung_angekuendigt(self):
        """Wiederholungsklassenarbeit (18.12.2026, erste: QF): wie die Klassenarbeit."""
        return bool(self.wiederholungsklassenarbeit and self.wiederholungsklassenarbeit['test'].vorhanden)

    def arbeit_da(self, art):
        """Hat die Arbeit art eine Seite /<thema>/<art>?"""
        return {'probeklassenarbeit': self.probeklassenarbeit_online, 'klassenarbeit': self.klassenarbeit_angekuendigt,
                'wiederholungsklassenarbeit': self.wiederholung_angekuendigt}[art]


# ------------------------------------------------------------------ Repository durchgehen

weiterleitungen = []     # Ordner auf der obersten Ebene, die nur weiterleiten


def pruefe_kurzadressen(themen):
    """Jede Kurzadresse gibt es einmal; keine verschwindet, denn sie steht gedruckt auf Blättern."""
    kurz = {}
    for e in (e for t in themen for e in t.einheiten if e.kurzadresse):
        k, ort = e.kurzadresse, rel(e.ordner / '_einheit.json')
        if k in RESERVIERT or (WURZEL / k / '_thema.json').is_file():
            melde(ort, f'„kurzadresse“ {k} ist schon vergeben (Seite oder Thema)')
        if k in kurz:
            melde(ort, f'„kurzadresse“ {k} hat schon {kurz[k]}')
        kurz[k] = rel(e.ordner)
    for k in weiterleitungen:
        if k not in kurz:
            melde(k + '/', 'Kurzadresse ohne Eintrag in einer _einheit.json; gedruckte Adressen bleiben für immer')


def baue_kurzadresse(e):
    ziel = f'/{rel(e.ordner)}/'
    return ('<!DOCTYPE html>\n<html lang="de">\n<head>\n<meta charset="utf-8">\n'
            '<meta name="viewport" content="width=device-width, initial-scale=1">\n'
            f'<title>happymatty/{esc(e.titel)}</title>\n{SYMBOL}'
            f'<link rel="canonical" href="https://happymatty.de{ziel}">\n<meta name="robots" content="noindex">\n'
            f'<script>location.replace("{ziel}")</script>\n<meta http-equiv="refresh" content="0; url={ziel}">\n'
            f'</head>\n<body>\n<p><a href="{ziel}">{esc(e.titel)}</a></p>\n</body>\n</html>\n')


def einlesen():
    themen = []
    for ordner in sorted(p for p in WURZEL.iterdir() if p.is_dir()):
        name = ordner.name
        if name.startswith(('.', '_')) or name in RESERVIERT:
            continue
        if not (ordner / '_thema.json').is_file() and weiterleitung(ordner):
            weiterleitungen.append(name)      # Kurzadresse; geprüft in pruefe_kurzadressen
            continue
        if not (ordner / '_thema.json').is_file():
            melde(name + '/', 'Ordner ohne _thema.json; ein neues Thema legt nur Claude Code an')
            continue
        if not ORDNERNAME.match(name):
            melde(name + '/', 'Ordnernamen nur aus Kleinbuchstaben, Ziffern und Bindestrichen')
        thema = Thema(ordner)
        themen.append(thema)
        if not thema.ok:
            continue
        for unter in sorted(p for p in ordner.iterdir() if p.is_dir()):
            u = unter.name
            if u.startswith(('.', '_')):
                continue
            if (unter / '_einheit.json').is_file():
                if not ORDNERNAME.match(u):
                    melde(rel(unter) + '/', 'Ordnernamen nur aus Kleinbuchstaben, Ziffern und Bindestrichen')
                e = Einheit(thema, unter)
                if e.ok:
                    thema.einheiten.append(e)
            elif u in ARBEITEN and thema.arbeit_da(u):
                pass
            elif u == 'powercheck' and thema.powercheck:
                pass
            elif u in ARBEITEN:
                melde(rel(unter) + '/', f'Ordner liegt, aber laut _thema.json gibt es keine {ARBEITEN[u]}')
            elif weiterleitung(unter):
                pass
            else:
                melde(rel(unter) + '/', 'Ordner ohne _einheit.json (neue Themeneinheit? Beschreibungsdatei anlegen)')
                unlesbar.add(unter)
        thema.einheiten.sort(key=lambda e: e.platz)
        if not thema.einheiten:
            melde(rel(ordner) + '/', 'Thema ohne Themeneinheit')
        plaetze = [e.platz for e in thema.einheiten]
        if len(set(plaetze)) != len(plaetze):
            melde(rel(ordner) + '/', f'zwei Themeneinheiten haben denselben „platz“ ({plaetze})')
        if thema.bildungsgang and thema.einheiten and thema.bildungsgang not in thema.bildungsgaenge:
            melde(rel(ordner / '_thema.json'), f'„bildungsgang“ {thema.bildungsgang} kommt in keiner '
                                               f'Themeneinheit vor ({", ".join(thema.bildungsgaenge)})')
    for bg in BILDUNGSGAENGE:
        r = [t.reihenfolge for t in themen if t.ok and t.bildungsgang == bg]
        if len(set(r)) != len(r):
            melde('_thema.json', f'zwei Themen im {bg} haben dieselbe „reihenfolge“ ({sorted(r)})')
    return themen


def weiterleitung(ordner):
    """Handgeschriebene Weiterleitung auf eine neue Adresse (Seite mit rel="canonical")."""
    seite = ordner / 'index.html'
    return seite.is_file() and 'rel="canonical"' in seite.read_text(encoding='utf-8')


def alle_eintraege(themen):
    for t in themen:
        for e in t.einheiten:
            yield from e.eintraege
        yield from t.eintraege


def pruefe_dateien(themen):
    """.tex verboten; jedes PDF muss freigegeben sein; Freigegebenes muss da sein."""
    erwartet = {}
    for e in alle_eintraege(themen):
        d = e.dok
        if d.interaktiv:
            da = (d.pfad / 'index.html').is_file()
            if d.freigegeben and not da:
                melde(d.ort, f'freigegeben, aber {rel(d.pfad)}/index.html fehlt')
            if da and not d.freigegeben:
                melde(d.ort, f'{rel(d.pfad)}/ liegt im Repository, ist aber nicht freigegeben')
        elif d.freigegeben and d.pfad:
            if d.pfad in erwartet:
                melde(d.ort, f'{rel(d.pfad)} ist zweimal eingetragen')
            erwartet[d.pfad] = e
    for pfad in sorted(WURZEL.rglob('*')):
        teile = pfad.relative_to(WURZEL).parts
        if teile[0] == '.git' or not pfad.is_file():
            continue
        endung = pfad.suffix.lower()
        if endung == '.tex':
            melde(rel(pfad), '.tex gehört nie ins Repository (enthält immer die Lösung); '
                             'sie liegt nur im Backup unterrichtsmaterial')
        elif endung == '.pdf' and pfad not in erwartet and not unlesbar.intersection(pfad.parents):
            melde(rel(pfad), 'PDF steht in keiner Beschreibungsdatei als freigegeben')
    for pfad, e in erwartet.items():
        if not pfad.is_file():
            melde(e.dok.ort, f'freigegeben, aber {rel(pfad)} fehlt')
    return erwartet


def pruefe_ordnerinhalt(themen):
    """In den Ordnern der Einheiten und der Arbeiten liegt nur, was dahin gehört."""
    ordner = [(e.ordner, {'index.html', '_einheit.json', 'interaktiv'}) for t in themen for e in t.einheiten]
    for t in themen:
        for art in ARBEITEN:
            if t.arbeit_da(art):
                ordner.append((t.ordner / art, {'index.html', 'interaktiv'} if 'interaktiv' in getattr(t, art) else {'index.html'}))
        if t.powercheck:
            ordner.append((t.ordner / 'powercheck', {'index.html'}))
    for o, erlaubt in ordner:
        if not o.is_dir():
            continue
        for p in o.iterdir():
            if p.name.startswith('.') or p.name in erlaubt or p.suffix.lower() in ('.pdf', '.tex'):
                continue
            melde(rel(p), 'unerwartete Datei; hier liegen nur index.html, die Beschreibungsdatei, '
                          'freigegebene PDFs und interaktiv/')


# ------------------------------------------------------------------ PDFs: Seitenzahl und Titel

def pikepdf_laden():
    try:
        import pikepdf
        return pikepdf
    except ImportError:
        sys.exit('pikepdf fehlt: einmal „pip install pikepdf“ ausführen, dann neu starten.')


_seiten = {}


def seitenzahl(pfad):
    if pfad not in _seiten:
        with pikepdf_laden().open(pfad) as pdf:
            _seiten[pfad] = len(pdf.pages)
    return _seiten[pfad]


def titel_stimmt(pfad, titel):
    pikepdf = pikepdf_laden()
    with pikepdf.open(pfad) as pdf:
        info = str(pdf.docinfo.get('/Title', ''))  # vor open_metadata lesen: das gleicht die Info an
        with pdf.open_metadata(set_pikepdf_as_editor=False, update_docinfo=False) as meta:
            xmp = meta.get('dc:title')
        vp = pdf.Root.get('/ViewerPreferences')
        anzeigen = vp is not None and bool(vp.get('/DisplayDocTitle', False))
        return info == titel and xmp == titel and anzeigen


def titel_setzen(pfad, titel):
    """Wie früher pdf_titel.py: Titel in Info und XMP, Anzeige des Titels statt des Dateinamens."""
    pikepdf = pikepdf_laden()
    with pikepdf.open(pfad, allow_overwriting_input=True) as pdf:
        with pdf.open_metadata(set_pikepdf_as_editor=False) as meta:
            meta['dc:title'] = titel
        pdf.docinfo['/Title'] = titel
        pdf.Root.ViewerPreferences = pikepdf.Dictionary(DisplayDocTitle=True)
        pdf.save(pfad)


# ------------------------------------------------------------------ Seiten bauen

def url(pfad):
    s = '/' + rel(pfad)
    return s + '/' if pfad.is_dir() or pfad.suffix == '' else s


def seiten_text(n):
    return f'{n}&nbsp;Seite' if n == 1 else f'{n}&nbsp;Seiten'


def anzahl(n):
    return f'{n}&nbsp;Themeneinheit' if n == 1 else f'{n}&nbsp;Themeneinheiten'


def badges(liste):
    """Kennzeichen hinter einem Kartentitel; das geschützte Leerzeichen hält sie am letzten Wort,
    damit sie beim Umbruch nie allein in einer Zeile stehen."""
    return ('&nbsp;' if liste else '') + ''.join(f'<span class="badge">{b}</span>' for b in liste)


def weich(titel):
    """Weiche Trennstellen in den langen Wörtern der Kartentitel (Handy, Kacheln nebeneinander)."""
    titel = (titel.replace('Wiederholungsklassenarbeit', 'Wieder&shy;holungs&shy;klassen&shy;arbeit')
             .replace('Probeklassenarbeit', 'Probe&shy;klassen&shy;arbeit'))
    # Kennzeichen bleiben beim letzten Wort des Titels (ein inline-block bräche sonst trotz &nbsp; allein um)
    return re.sub(r'(^|(?<= ))([^ <>]{1,14})(&nbsp;<span class="badge">.*)$', r'\1<span class="fest">\2\3</span>', titel)


def badges_links(liste):
    """Kennzeichen unter der Überschrift: Link auf die Einstiegsseite des Bildungsgangs
    (Entscheidung 19.11.2026). In Karten bleiben sie <span>, die Karte ist schon ein Link."""
    return ''.join(f'<a class="badge" href="/{b.lower()}/">{b}</a>' for b in liste)


def karte(klasse, href, titel, text, anker=None):
    k = f' class="{klasse}"' if klasse else ''
    a = f' id="{anker}"' if anker else ''      # Sprungziel, z. B. /<thema>/#powercheck
    return (f'    <li{a}><a{k} href="{href}">\n'
            f'      <span class="titel">{weich(titel)}</span>\n'
            f'      <span class="text">{text}</span>\n'
            f'    </a></li>\n')


def graue_karte(titel, text):
    return ('    <li><div class="gesperrt" aria-disabled="true">\n'
            f'      <span class="titel">{weich(titel)}</span>\n'
            f'      <span class="text">{text}</span>\n'
            '    </div></li>\n')


def liste(karten, klasse='liste'):
    return f'  <ul class="{klasse}">\n' + ''.join(karten) + '  </ul>\n'


def pdf_karte(e):
    return karte(e.klasse, url(e.dok.pfad), re.sub(r' (\d+)$', r'&nbsp;\1', e.karte),   # „Probetest 1“ bleibt zusammen
                 f'{e.zweck} (PDF, {seiten_text(seitenzahl(e.dok.pfad))})')


def thema_karte(t, text):
    unter = f'      <span class="unterzeile">{esc(t.unterzeile)}</span>\n' if t.unterzeile else ''
    return (f'    <li><a class="thema-karte" href="/{t.slug}/">\n'
            f'      <span class="titel">{esc(t.titel)}</span>\n'
            f'{unter}'
            f'      <span class="text">{text}</span>\n'
            f'    </a></li>\n')


def band(zurueck=None):
    """Tiefblaues Band oben: links „eine Ebene höher“ (fest oben links, Entscheidung 22.12.2026; ohne Angabe
    die Startseite), in der Mitte das Logo (Link zur Startseite), rechts der Schalter hell/dunkel."""
    href, text = zurueck or ('/', 'Startseite')
    return ('<header class="band"><div class="innen">\n'
            f'  <a class="zurueck" href="{href}">{esc(text)}</a>\n'
            f'  <a class="logo" href="/" aria-label="happymatty.de, Startseite">{LOGO}</a>\n'
            f'  {FARBKNOPF}\n'
            '</div></header>\n')


def seite(titel, bloecke, suchbar=True, zurueck=None, start=False):
    kopf = KOPF.format(titel=esc(titel))
    if not suchbar:      # für Suchmaschinen gesperrt
        kopf = kopf.replace('</title>\n', '</title>\n<meta name="robots" content="noindex">\n', 1)
    if start:            # nur die Startseite lädt die Animation und ihre Hülle
        kopf = kopf.replace('</head>\n', '<script src="/stil/denkfunken.js" defer></script>\n'
                                         '<script src="/stil/buehne.js"></script>\n</head>\n', 1)
    oben = '<body class="start">\n' + BUEHNE if start else '<body>\n' + band(zurueck)
    return kopf + oben + '<main class="seite">\n\n' + '\n'.join(bloecke) + '\n</main>\n' + FUSS


def kopf_fach(t):
    """Fach in der Kopfzeile: Link auf die Startseite, solange es keine Seite je Fach gibt
    (Entscheidung 19.11.2026)."""
    return f'<a href="/">{esc(t.fach)}</a>'


def kopf_thema(t, teilthema=None):
    s = f'{kopf_fach(t)} · <a class="thema" href="/{t.slug}/">{esc(t.titel)}</a>'
    if teilthema:
        s += f' · <span class="teilthema">{esc(teilthema)}</span>'
    return f'  <p class="kopf">{s}</p>\n'


def baue_einheit(e):
    t = e.thema
    by = {x.dok: x for x in e.eintraege}
    kopf = (kopf_thema(t, e.teilthema)
            + f'  <h1>{esc(e.titel)}</h1>\n'
            + f'  <p class="badges">{badges_links(e.bildungsgaenge)}</p>\n')
    je = {
        'aufgabenblatt': pdf_karte(by[e.aufgabenblatt]) if e.aufgabenblatt.freigegeben
                         else graue_karte('Aufgabenblatt', GESPERRT_INTERAKTIV),
        'musterloesung': pdf_karte(by[e.musterloesung]) if e.musterloesung.freigegeben
                         else graue_karte('Musterlösung', GESPERRT_LOESUNG),
        'interaktiv': karte('interaktiv', url(e.interaktiv.pfad), 'Interaktiv', esc(e.interaktiv.text))
                      if e.interaktiv.freigegeben else graue_karte('Interaktiv', GESPERRT_INTERAKTIV),
    }
    bloecke = [kopf, liste([je[k] for k in e.karten], 'liste kacheln')]
    for n, p in e.probetests_online:
        kopf_id, name = ('probetest', 'Probetest') if n is None else (f'probetest-{n}', f'Probetest {n}')
        bloecke.append(f'  <h2 class="themenkopf" id="{kopf_id}">{name}</h2>\n'
                       + liste([pdf_karte(by[p[k]]) for k in ('test', 'loesung', 'notentabelle')], 'liste kacheln'))
    if e.fassungen_online:
        k = []
        for _, test, loesung in e.fassungen_online:
            k += [pdf_karte(by[test]), pdf_karte(by[loesung])]
        k.append(pdf_karte(by[e.kurztest_notentabelle]))
        bloecke.append('  <h2 class="themenkopf" id="kurztest">Kurztest</h2>\n' + liste(k, 'liste kacheln'))
    return seite(f'happymatty/{e.titel}', bloecke, zurueck=(f'/{t.slug}/', t.titel))


def baue_arbeit(t, art):
    """Seite /<thema>/probeklassenarbeit, /<thema>/klassenarbeit oder /<thema>/wiederholungsklassenarbeit."""
    g = getattr(t, art)
    name = ARBEITEN[art]
    by = {x.dok: x for x in t.eintraege}
    kopf = (kopf_thema(t)
            + (f'  <h1><span class="mitschild">{name} <span class="vorlaeufig">Vorläufige Version<small>Stand {g["vorlaeufig"]}</small></span></span></h1>\n'
               if g['vorlaeufig'] else
               f'  <h1>{name.replace("Wiederholungs", "Wiederholungs&shy;")}</h1>\n')  # sonst zu breit fürs Handy
            + f'  <p class="badges">{badges_links(g["bildungsgaenge"])}</p>\n')
    karten = []
    for k in ('test', 'loesung', 'notentabelle'):
        x = by[g[k]]
        karten.append(pdf_karte(x) if g[k].freigegeben else graue_karte(x.karte, GESPERRT_KLASSENARBEIT))
    if 'interaktiv' in g and g['interaktiv'].freigegeben:
        karten.append(karte('interaktiv', url(g['interaktiv'].pfad), 'Interaktiv', esc(g['interaktiv'].text)))
    return seite(f'happymatty/{t.titel}/{name}', [kopf, liste(karten, 'liste kacheln')], zurueck=(f'/{t.slug}/', t.titel))


def baue_thema(t):
    heim = t.bildungsgang
    kopf = (f'  <p class="kopf">{kopf_fach(t)}</p>\n'
            + f'  <h1 class="thema">{esc(t.titel)}</h1>\n')
    karten = []
    for e in t.einheiten:
        text = f'{esc(e.teilthema)} – {esc(e.beschreibung)}'
        if e.probetest_online or e.fassungen_online:  # Entscheidung 14.11.2026: nur „mit Test“
            text += ' · mit Test'
        karten.append(karte(None, url(e.ordner), f'{esc(e.titel)}{badges(e.bildungsgaenge)}', text))
    bloecke = [kopf, '  <h2 class="themenkopf">Themeneinheiten</h2>\n' + liste(karten, 'liste einheiten')]
    # Was zur ganzen Reihe gehört, steht zusammen unter einer Überschrift, am iPad zwei Karten nebeneinander:
    # PowerCheck (grün wie die interaktiven Seiten, Text aus _thema.json), dann die Arbeiten (violett)
    reihe = []
    if t.powercheck_online:
        reihe.append(karte('interaktiv', f'/{t.slug}/powercheck/', f'PowerCheck{badges(t.powercheck_bg)}',
                           esc(t.powercheck.text), anker='powercheck'))
    if t.probeklassenarbeit_online:
        reihe.append(karte('test', f'/{t.slug}/probeklassenarbeit/',
                           f'Probeklassenarbeit{badges(t.probeklassenarbeit["bildungsgaenge"])}',
                           'Die ganze Reihe zum Üben vor der Klassenarbeit&nbsp;· mit Lösung und Notentabelle'
                           + (', auch interaktiv' if 'interaktiv' in t.probeklassenarbeit and t.probeklassenarbeit['interaktiv'].freigegeben else ''),
                           anker='probeklassenarbeit'))
    if t.klassenarbeit_angekuendigt:
        reihe.append(karte('test', f'/{t.slug}/klassenarbeit/',
                           f'Klassenarbeit{badges(t.klassenarbeit["bildungsgaenge"])}',
                           'Die Klassenarbeit zur ganzen Reihe&nbsp;· mit Lösung und Notentabelle', anker='klassenarbeit'))
    if t.wiederholung_angekuendigt:
        reihe.append(karte('test', f'/{t.slug}/wiederholungsklassenarbeit/',
                           f'Wiederholungsklassenarbeit{badges(t.wiederholungsklassenarbeit["bildungsgaenge"])}',
                           'Die Wiederholung der Klassenarbeit zur ganzen Reihe&nbsp;· mit Lösung und Notentabelle',
                           anker='wiederholungsklassenarbeit'))
    if reihe:
        bloecke.append('  <h2 class="themenkopf">Für die ganze Lernreihe</h2>\n' + liste(reihe, 'liste raster'))
    return seite(f'happymatty/{t.titel}', bloecke, zurueck=(f'/{heim.lower()}/', heim))


def sortiert(themen):
    return sorted(themen, key=lambda t: t.reihenfolge)


def baue_bildungsgang(bg, themen):
    kopf = (f'  <p class="kopf">{BILDUNGSGAENGE[bg]["name"]}</p>\n'
            f'  <h1>{bg}</h1>\n')
    bloecke = [kopf]
    for fach in FAECHER:
        hier = sortiert(t for t in themen if t.fach == fach and t.einheiten_in(bg))
        if hier:
            bloecke.append(f'  <h2 class="themenkopf">{esc(fach)}</h2>\n'
                           + liste([thema_karte(t, anzahl(len(t.einheiten_in(bg)))) for t in hier], 'liste raster'))
    if len(bloecke) == 1:
        bloecke.append(liste([graue_karte('Noch kein Material',
                                          'Hier erscheinen die Themen, sobald Material online ist.')]))
    return seite(f'happymatty/{bg.lower()}', bloecke)


def nach_bildungsgang(themen):
    """Themen in der Reihenfolge der Startseite: erst BF1, dann BF2, BGY …, darin nach „reihenfolge“."""
    return [sortiert(t for t in themen if t.bildungsgang == bg) for bg in BILDUNGSGAENGE]


def trainings_von(t):
    return [e for e in t.einheiten if e.interaktiv.freigegeben]


def baue_startseite(themen):
    """Startseite (Entscheidung 25.11.2026): direkt anklickbar sind nur die Klassen; unter „Themen“
    die Karte Themenbereiche (blau), unter „Training“ die Karte Interaktive Trainings (grün), beide
    führen eine Ebene tiefer."""
    kacheln = [f'    <li><a href="/{bg.lower()}/"><span class="kuerzel">{bg}</span>'
               f'<span class="name">{d["kachel"]}</span></a></li>\n'
               for bg, d in BILDUNGSGAENGE.items() if d['seite']]
    mit_einheiten = [t for t in themen if t.einheiten]
    n_einheiten = sum(len(t.einheiten) for t in mit_einheiten)
    n_trainings = sum(len(trainings_von(t)) for t in themen)
    bereiche = karte('bereich', '/themen/', 'Themenbereiche',
                     f'{len(mit_einheiten)}&nbsp;Themenbereiche · {anzahl(n_einheiten)}')
    trainings = karte('interaktiv', '/trainings/', 'Interaktive Trainings',
                      f'{n_trainings} Training' + ('' if n_trainings == 1 else 's'))
    return seite('happymatty · ' + SEITENNAME, [
        '  <h2 class="themenkopf">Klassen</h2>\n' + liste(kacheln, 'klassen'),
        '  <h2 class="themenkopf">Alle Themen und Trainings</h2>\n' + liste([bereiche, trainings], 'liste raster gross'),
    ], start=True)


def baue_themenbereiche(themen):
    """/themen: alle Themen als grüne Karten, je Bildungsgang eine Gruppe (bis 25.11.2026 auf der
    Startseite)."""
    kopf = ('  <p class="kopf"></p>\n'
            '  <h1>Themenbereiche</h1>\n')
    gruppen = [f'  <h2 class="themenkopf"><span class="badge">{hier[0].bildungsgang}</span>'
               f'{BILDUNGSGAENGE[hier[0].bildungsgang]["name"]}</h2>\n'
               + liste([thema_karte(t, anzahl(len(t.einheiten))) for t in hier], 'liste raster')
               for hier in nach_bildungsgang(themen) if hier]
    return seite('happymatty/Themenbereiche', [kopf] + gruppen)


def baue_trainings(themen):
    """/trainings: alle freigegebenen interaktiven Seiten, je Thema unter dessen Namen, in der
    Reihenfolge der Reihe; die Karte führt direkt auf die Seite."""
    kopf = ('  <p class="kopf"></p>\n'
            '  <h1>Interaktive Trainings</h1>\n')
    bloecke = [kopf]
    for hier in nach_bildungsgang(themen):
        for t in hier:
            es = trainings_von(t)
            if es or t.powercheck_online:
                bloecke.append(f'  <h2 class="themenkopf"><span class="thema">{esc(t.titel)}</span></h2>\n'
                               + liste([karte('interaktiv', url(e.interaktiv.pfad),
                                              f'{esc(e.titel)}{badges(e.bildungsgaenge)}',
                                              esc(e.teilthema or e.interaktiv.text))
                                        for e in es]
                                       + ([karte('interaktiv', f'/{t.slug}/powercheck/', f'PowerCheck{badges(t.powercheck_bg)}',
                                                 esc(t.powercheck.text))] if t.powercheck_online else []), 'liste raster'))      # der PowerCheck der Reihe nach ihren Trainings
    if len(bloecke) == 1:
        bloecke.append(liste([graue_karte('Noch keine Trainings',
                                          'Hier erscheinen die Trainings, sobald sie online sind.')]))
    return seite('happymatty/Interaktive Trainings', bloecke)


def hat_ueberblick(pfad):
    """Ein Training mit Aufgabenüberblick (#ueberblick) enthält dessen Baustein."""
    return 'const UEBO=' in pfad.read_text(encoding='utf-8')


def baue_ueberblick(themen):
    """/ueberblick: für die Lehrkraft, je Training mit Aufgabenüberblick eine Karte auf …/interaktiv#ueberblick,
    geordnet wie /trainings. Offen, aber von keiner Seite verlinkt und für Suchmaschinen gesperrt."""
    bloecke = ['  <p class="kopf"></p>\n'
               '  <h1>Aufgabenüberblick</h1>\n']
    for hier in nach_bildungsgang(themen):
        for t in hier:
            karten = [karte('interaktiv', url(e.interaktiv.pfad) + '#ueberblick',
                            f'{esc(e.titel)}{badges(e.bildungsgaenge)}', esc(e.teilthema))
                      for e in trainings_von(t) if hat_ueberblick(e.ordner / 'interaktiv' / 'index.html')]
            if t.powercheck_online and hat_ueberblick(t.ordner / 'powercheck' / 'index.html'):
                karten.append(karte('interaktiv', f'/{t.slug}/powercheck/#ueberblick',
                                    f'PowerCheck{badges(t.powercheck_bg)}', esc(t.powercheck.text)))
            if karten:
                bloecke.append(f'  <h2 class="themenkopf"><span class="thema">{esc(t.titel)}</span></h2>\n'
                               + liste(karten, 'liste raster'))
    return seite('happymatty/Aufgabenüberblick', bloecke, suchbar=False)


def alle_seiten(themen):
    seiten = {WURZEL / 'index.html': baue_startseite(themen),
              WURZEL / 'themen' / 'index.html': baue_themenbereiche(themen),
              WURZEL / 'trainings' / 'index.html': baue_trainings(themen),
              WURZEL / 'ueberblick' / 'index.html': baue_ueberblick(themen)}
    for bg, d in BILDUNGSGAENGE.items():
        if d['seite']:
            seiten[WURZEL / bg.lower() / 'index.html'] = baue_bildungsgang(bg, themen)
    for t in themen:
        seiten[t.ordner / 'index.html'] = baue_thema(t)
        for e in t.einheiten:
            seiten[e.ordner / 'index.html'] = baue_einheit(e)
            if e.kurzadresse:
                seiten[WURZEL / e.kurzadresse / 'index.html'] = baue_kurzadresse(e)
        for art in ARBEITEN:
            if t.arbeit_da(art):
                seiten[t.ordner / art / 'index.html'] = baue_arbeit(t, art)
    return seiten


# ------------------------------------------------------------------ Kennungen ?v=… im Kopf

SYMBOL = ('<link rel="icon" href="/favicon.ico" sizes="any">\n'
          '<link rel="icon" type="image/png" sizes="32x32" href="/stil/icon-32.png">\n'
          '<link rel="apple-touch-icon" href="/apple-touch-icon.png">\n')
# Ein Symbol auf dem Home-Bildschirm für die ganze Website (CLAUDE.md): Der Verweis steht auf jeder Seite
MANIFEST = '<link rel="manifest" href="/site.webmanifest">\n'
BILDER = ('favicon.ico', 'stil/icon-32.png', 'apple-touch-icon.png')
# Saison (CLAUDE.md): Der Weihnachtsschmuck ruht, bis er zum neuen Gerüst passt. Verweise darauf nimmt
# kennungen() aus jeder Seite heraus.
SAISON = re.compile(r'<link rel="stylesheet" href="/stil/saison\.css[^>]*>\n?|<script src="/stil/saison\.js[^>]*></script>\n?')
MIT_KENNUNG = ('stil/app.js', 'stil/denkfunken.js', 'stil/buehne.js', 'stil/farbe.js')


def kennung(datei):
    return hashlib.sha256((WURZEL / datei).read_bytes()).hexdigest()[:8]


def kennungen(text):
    """Hängt an basis.css, die Skripte des Gerüsts und die Symbol-Verweise im Kopf die Kennung aus dem
    Dateiinhalt an, ergänzt fehlende Symbol-Verweise direkt nach dem <title> und nimmt Verweise auf den
    ruhenden Weihnachtsschmuck heraus."""
    text = re.sub(r'/stil/basis\.css(\?v=[0-9a-f]+)?', f'/stil/basis.css?v={kennung("stil/basis.css")}', text)
    text = SAISON.sub('', text)
    for datei in MIT_KENNUNG:
        text = re.sub('/' + re.escape(datei) + r'(\?v=[0-9a-f]+)?', f'/{datei}?v={kennung(datei)}', text)
    if 'apple-touch-icon' not in text:
        text = re.sub(r'</title>\n?', lambda m: '</title>\n' + SYMBOL, text, count=1)
    if 'rel="manifest"' not in text:
        text = re.sub(r'(<link rel="apple-touch-icon"[^>]*>)\n?', lambda m: m.group(1) + '\n' + MANIFEST, text, count=1)
    muster = re.compile(r'(<link\b[^>]*\bhref="/)(' + '|'.join(re.escape(b) for b in BILDER)
                        + r')(?:\?v=[0-9a-f]+)?(")')
    return muster.sub(lambda m: f'{m.group(1)}{m.group(2)}?v={kennung(m.group(2))}{m.group(3)}', text)


# ------------------------------------------------------------------ Bestand

def bestand(themen):
    zeilen = ['| Link | Inhalt | Bildungsgang | Quelle | Stand |', '|---|---|---|---|---|']
    offen = []
    for e in alle_eintraege(themen):
        d = e.dok
        if d.freigegeben:
            link = url(d.pfad).rstrip('/') if d.interaktiv else url(d.pfad)
            quelle = d.quelle if d.interaktiv else f'`{d.quelle}`'
            zeilen.append(f'| `{link}` | {e.inhalt} | {", ".join(e.bildungsgaenge)} | {quelle} | {d.stand} |')
        elif d.vorhanden or d.hinweis:
            wo = rel(d.ordner)
            was = f'vorhanden ({d.quelle})' if d.vorhanden else 'nicht vorhanden'
            offen.append(f'- {wo} › {e.inhalt}: {was}' + (f' – {d.hinweis}' if d.hinweis else ''))
    print('Veröffentlicht:\n')
    print('\n'.join(zeilen))
    if offen:
        print('\nVorhanden oder vorgemerkt, nicht veröffentlicht:\n')
        print('\n'.join(offen))


# ------------------------------------------------------------------ Ablauf

def main():
    args = set(sys.argv[1:])
    if args - {'--pruefen', '--bestand'}:
        sys.exit(__doc__)
    nur_pruefen = '--pruefen' in args
    themen = einlesen()
    erwartet = pruefe_dateien(themen)
    pruefe_ordnerinhalt(themen)
    pruefe_kurzadressen(themen)
    if fehler:
        print(f'Abgebrochen, nichts geschrieben. {len(fehler)} Fehler:')
        for f in fehler:
            print('  - ' + f)
        sys.exit(2)

    if '--bestand' in args:
        bestand(themen)
        return

    neu = {p: kennungen(s) for p, s in alle_seiten(themen).items()}
    for p in sorted(WURZEL.rglob('*.html')):  # nicht gebaute Seiten: nur die Kennungen im Kopf
        if p not in neu and not any(x.startswith(('.', '_')) for x in p.relative_to(WURZEL).parts):
            neu[p] = kennungen(p.read_text(encoding='utf-8'))
    geaendert = [p for p, s in neu.items() if not p.is_file() or p.read_text(encoding='utf-8') != s]
    titel = [(e.dok.pfad, e.pdf_titel) for e in erwartet.values() if not titel_stimmt(e.dok.pfad, e.pdf_titel)]

    if nur_pruefen:
        if not geaendert and not titel:
            print(f'Geprüft: alles in Ordnung, {len(neu)} Seiten aktuell.')
            return
        print('Geprüft: in Ordnung, aber nicht aktuell. Beim Bauen ändern sich:')
        for p in geaendert:
            print('  - ' + rel(p))
        for p, t in titel:
            print(f'  - {rel(p)} (PDF-Titel „{t}“)')
        sys.exit(1)

    for p in geaendert:
        p.parent.mkdir(parents=True, exist_ok=True)
        p.write_text(neu[p], encoding='utf-8')
    for p, t in titel:
        titel_setzen(p, t)
    if not geaendert and not titel:
        print(f'Geprüft und gebaut: nichts geändert, {len(neu)} Seiten aktuell.')
        return
    print(f'Geprüft und gebaut. Geändert:')
    for p in geaendert:
        print('  - ' + rel(p))
    for p, t in titel:
        print(f'  - {rel(p)} (PDF-Titel „{t}“ eingetragen)')


if __name__ == '__main__':
    main()
