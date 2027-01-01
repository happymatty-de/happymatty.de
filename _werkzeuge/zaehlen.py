#!/usr/bin/env python3
"""Zählt, wie oft jede Seite an einem Tag aufgerufen wurde, ohne Bots. Läuft täglich als Cronjob auf dem Server:

    python3 zaehlen.py <Ordner mit den Zugriffsprotokollen> <Ordner für die Zahlen>

Der Cronjob holt sich das Skript jedes Mal frisch aus der Kopie des Repositorys auf dem Server
(git show HEAD:_werkzeuge/zaehlen.py | python3 - …), es gibt dort also keine eigene Fassung davon.

Liest die Protokolle (sie enthalten keine IP-Adressen und werden nach etwa 21 Tagen gelöscht) und schreibt
je Jahr eine Datei aufrufe_JJJJ.csv mit Datum, Seite und Anzahl, sonst nichts. Ein Tag wird gezählt, wenn er
vorbei ist, und danach nie wieder geändert; fehlende Tage holt der nächste Lauf nach.

Als Mensch zählt ein Aufruf, wenn
- das Programm sich nicht als Bot, Prüfskript oder Testbrowser zu erkennen gibt,
- derselbe Browsertyp an dem Tag auch Gestaltungsdateien (/stil/…) geladen hat, was Bots meist nicht tun,
- er nicht in einer Minute liegt, in der dieser Browsertyp die Seite offensichtlich abgesucht hat.
Die Zeile „(aussortiert)“ hält fest, wie viele Seitenaufrufe so herausfielen. Es bleibt eine gute Schätzung.
"""
import collections, csv, datetime, glob, gzip, os, re, sys

ZEILE = re.compile(r'^\S+ \S+ \S+ \[(\d\d)/(\w{3})/(\d{4}):(\d\d:\d\d):\d\d [^\]]*\] '
                   r'"([A-Z]+) (\S+)[^"]*" (\d{3}) \S+ "(?:[^"\\]|\\.)*" "((?:[^"\\]|\\.)*)"')
MONAT = {m: i for i, m in enumerate('Jan Feb Mar Apr May Jun Jul Aug Sep Oct Nov Dec'.split(), 1)}
BOT = re.compile(r'bot|crawl|spider|slurp|scan|fetch|curl|wget|python|java/|go-http|http-?client|headless|phantom|'
                 r'playwright|puppeteer|selenium|lighthouse|archive|monitor|preview|externalhit|compatible|mapper|'
                 r'feed|check|https?://|@|networkingextension', re.I)
# Dateien, die Browser von selbst suchen und die es nicht geben muss: kein Zeichen für Absuchen
HARMLOS = re.compile(r'^/(apple-touch-icon[^/]*|favicon[^/]*|robots\.txt|site\.webmanifest|\.well-known/.*)$')
NICHT_GEZAEHLT = '(aussortiert)'


def lesen(ordner):
    """Liefert (Tag, Minute, Methode, Pfad, Status, Programm) aus allen Zugriffsprotokollen."""
    for name in sorted(glob.glob(os.path.join(ordner, '*'))):
        if not os.path.isfile(name) or re.search(r'err', os.path.basename(name), re.I):
            continue
        auf = gzip.open if name.endswith('.gz') else open
        with auf(name, 'rt', encoding='utf-8', errors='replace') as f:
            for z in f:
                m = ZEILE.match(z)
                if m:
                    t, mon, j, minute, art, pfad, status, programm = m.groups()
                    yield (datetime.date(int(j), MONAT[mon], int(t)), minute, art,
                           pfad.split('?')[0].split('#')[0], int(status), programm)


def zaehlen(abrufe):
    """Seitenaufrufe eines Tages: (Zähler je Seite, Zahl der aussortierten)."""
    echt, dateien, fehler = set(), collections.defaultdict(set), collections.defaultdict(set)
    for minute, art, pfad, status, programm in abrufe:
        if status < 400 and pfad.startswith('/stil/'):
            echt.add(programm)
        if status < 400 and pfad.endswith('/'):
            dateien[programm, minute].add(pfad)
        if status >= 400 and not HARMLOS.match(pfad):
            fehler[programm, minute].add(pfad)
    seiten, weg = collections.Counter(), 0
    for minute, art, pfad, status, programm in abrufe:
        if (art != 'GET' or status not in (200, 304) or not pfad.startswith('/') or '//' in pfad
                or not pfad.endswith(('/', '.pdf'))):
            continue
        k = (programm, minute)
        if (not programm.startswith('Mozilla/5.0 (') or BOT.search(programm) or programm not in echt
                or len(fehler[k]) >= 3 or len(dateien[k]) > 15):
            weg += 1
        else:
            seiten[pfad] += 1
    return seiten, weg


def main(quelle, ziel, heute=None):
    heute = heute or datetime.date.today()
    os.makedirs(ziel, exist_ok=True)
    fertig = set()
    for name in glob.glob(os.path.join(ziel, 'aufrufe_*.csv')):
        with open(name, encoding='utf-8', newline='') as f:
            fertig |= {z[0] for z in csv.reader(f, delimiter=';')}
    tage = collections.defaultdict(list)
    for tag, *rest in lesen(quelle):
        if tag < heute and tag.isoformat() not in fertig:
            tage[tag].append(rest)
    for tag in sorted(tage):
        seiten, weg = zaehlen(tage[tag])
        zeilen = [(tag.isoformat(), s, n) for s, n in sorted(seiten.items(), key=lambda x: (-x[1], x[0]))]
        zeilen.append((tag.isoformat(), NICHT_GEZAEHLT, weg))
        with open(os.path.join(ziel, f'aufrufe_{tag.year}.csv'), 'a', encoding='utf-8', newline='') as f:
            csv.writer(f, delimiter=';', lineterminator='\n').writerows(zeilen)
        oben = ', '.join(f'{s} {n}' for s, n in seiten.most_common(3))
        print(f'{tag}: {sum(seiten.values())} Aufrufe, {weg} aussortiert; {oben}')
    if not tage:
        print('nichts Neues')


if __name__ == '__main__':
    if len(sys.argv) != 3:
        sys.exit(__doc__)
    main(sys.argv[1], sys.argv[2])
