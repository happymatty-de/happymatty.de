#!/bin/bash
# Holt den neuesten Stand von happymatty.de aus dem öffentlichen Repository in den Web-Ordner.
# Läuft bei manitu als Cronjob alle 5 Minuten:  bash /pfad/ausliefern.sh /pfad/zum/web-ordner
# Ändert nur geänderte Dateien. Schlägt das Holen fehl, bleibt die Seite, wie sie ist.
# Erneuert sich nach jeder Auslieferung selbst aus dem Repository (Kopie auf dem Server nie von Hand ändern).
set -euo pipefail
WEB="${1:?Web-Ordner fehlt}"
QUELLE="${2:-https://github.com/happymatty-de/happymatty.de.git}"
HIER="$(cd "$(dirname "$0")" && pwd)"
GIT="$HIER/happymatty.git"

# Nie zwei Läufe zugleich; eine Sperre, die älter als 10 Minuten ist, stammt von einem Abbruch
SPERRE="$HIER/ausliefern.sperre"
find "$SPERRE" -maxdepth 0 -mmin +10 -exec rmdir {} \; 2>/dev/null || true
mkdir "$SPERRE" 2>/dev/null || exit 0
trap 'rmdir "$SPERRE"' EXIT

g() { git --git-dir="$GIT" --work-tree="$WEB" "$@"; }

# Sperrdateien von git, die ein Abbruch hinterlassen hat; sonst scheitert jeder weitere Lauf
find "$GIT" -maxdepth 1 -name '*.lock' -mmin +10 -delete 2>/dev/null || true

if [ ! -d "$GIT" ]; then
  git init -q --bare "$GIT"
  g config core.bare false
  g config core.sparseCheckout true
  g config core.sparseCheckoutCone false
  mkdir -p "$GIT/info"
  # Alles außer internen Dateien; .htaccess kommt mit
  printf '%s\n' '/*' '!_*' '!/CLAUDE.md' '!/README.md' '!/CNAME' > "$GIT/info/sparse-checkout"
fi

g fetch -q --depth 1 "$QUELLE" main
NEU="$(g rev-parse FETCH_HEAD)"
ALT="$(cat "$WEB/stand.txt" 2>/dev/null || true)"
[ "$NEU" = "$ALT" ] && exit 0

# Sicherung gegen einen leeren oder kaputten Stand
g cat-file -e "$NEU:index.html"
g cat-file -e "$NEU:404.html"

cd "$WEB"
g checkout -q -f --detach "$NEU"
echo "$NEU" > stand.txt

# Eigene Kopie erneuern, nur wenn die neue Fassung fehlerfrei zu lesen ist
if g show "$NEU:_werkzeuge/ausliefern.sh" > "$HIER/ausliefern.neu" && [ -s "$HIER/ausliefern.neu" ] && bash -n "$HIER/ausliefern.neu"; then
  mv "$HIER/ausliefern.neu" "$HIER/ausliefern.sh"
fi
