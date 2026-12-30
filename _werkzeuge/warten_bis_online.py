#!/usr/bin/env python3
"""Wartet, bis happymatty.de den aktuellen Stand von main ausliefert.
Aufruf nach dem Hochladen:  python3 _werkzeuge/warten_bis_online.py [Adresse]
Der Server holt sich neue Fassungen alle 5 Minuten selbst und schreibt den Commit nach /stand.txt.
Gibt „online“ aus, sobald dort der eigene oder ein neuerer Commit steht. Wartet höchstens 12 Minuten."""
import re, subprocess, sys, time, urllib.request

seite = (sys.argv[1] if len(sys.argv) > 1 else 'https://happymatty.de').rstrip('/')
git = lambda *a: subprocess.run(['git', *a], capture_output=True, text=True)
sha = git('rev-parse', 'origin/main').stdout.strip()
start, fehler = time.time(), ''
while time.time() - start < 720:
    try:
        with urllib.request.urlopen(f'{seite}/stand.txt?{int(time.time())}', timeout=20) as r:
            online = r.read(100).decode('ascii', 'replace').strip()
        fehler = ''
    except Exception as e:
        online, fehler = '', str(e)
    if re.fullmatch(r'[0-9a-f]{40}', online):
        if online != sha:
            git('fetch', '-q', 'origin', 'main')
        if online == sha or git('merge-base', '--is-ancestor', sha, online).returncode == 0:
            print(f'online ({sha[:7]}, nach {int(time.time() - start)} s Wartezeit)'); sys.exit(0)
    time.sleep(10)
print(f'nach 12 Minuten noch nicht online ({sha[:7]})' + (f': {fehler}' if fehler else '')); sys.exit(2)
