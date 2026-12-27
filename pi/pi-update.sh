#!/usr/bin/env bash
# Holt die App-Dateien vom GitHub-Stand "main" in den Web-Ordner des Raspberry Pi.
#
#   pi-update.sh pruefen      zeigt nur, was sich ändern würde
#   pi-update.sh update       sichert geänderte Dateien und aktualisiert
#   pi-update.sh zurueck      stellt die letzte Sicherung wieder her
#   pi-update.sh auto-an      jede Nacht um 03:17 Uhr automatisch aktualisieren
#   pi-update.sh auto-aus     Automatik wieder abschalten
#
# Angefasst werden nur die Dateien aus DATEIEN und der Ordner images/. Gelöscht wird
# im Web-Ordner nichts; Serverprogramm und Lernstände bleiben unberührt.
# Anderer Web-Ordner: LW_ZIEL=/pfad/zum/ordner davorsetzen.
set -euo pipefail

REPO="johanneszllr-droid/Lernwoerter-App"
ZIEL="${LW_ZIEL:-$HOME/Lernwoerter_App/leitner-diktat/public}"
ABLAGE="${LW_ABLAGE:-$HOME/.lernwoerter-update}"
# lernwoerter-blank.json fehlt hier absichtlich: Neue Wörter werden in der App übernommen.
DATEIEN=(Lernwoerter-app.html Momo_Maus.png manifest.webmanifest build-info.json)
BEHALTEN=5
MARKE="# lernwoerter-update"

fehler() { echo "FEHLER: $*" >&2; exit 1; }

[ -f "$ZIEL/Lernwoerter-app.html" ] || fehler "In $ZIEL liegt keine Lernwoerter-app.html."
mkdir -p "$ABLAGE/sicherungen"
exec 9>"$ABLAGE/sperre"
flock -n 9 || fehler "Es läuft schon eine Aktualisierung."

hole_main() {
  TMP="$(mktemp -d)"
  trap 'rm -rf "$TMP"' EXIT
  curl -fsSL --retry 3 --max-time 600 \
    "https://codeload.github.com/$REPO/tar.gz/refs/heads/main" -o "$TMP/main.tar.gz" \
    || fehler "Download von GitHub fehlgeschlagen. Es wurde nichts geändert."
  mkdir "$TMP/neu"
  tar -xzf "$TMP/main.tar.gz" -C "$TMP/neu" --strip-components=1
  NEU="$TMP/neu"
  # Unvollständige Downloads nie einspielen.
  [ "$(stat -c %s "$NEU/Lernwoerter-app.html")" -gt 100000 ] \
    && tail -c 200 "$NEU/Lernwoerter-app.html" | grep -qi '</html>' \
    || fehler "Die geladene App sieht unvollständig aus. Es wurde nichts geändert."

  AENDERUNGEN=()
  local f
  while IFS= read -r -d '' f; do
    cmp -s "$NEU/$f" "$ZIEL/$f" || AENDERUNGEN+=("$f")
  done < <(cd "$NEU"; for f in "${DATEIEN[@]}"; do [ ! -f "$f" ] || printf '%s\0' "$f"; done
           find images -type f -print0)
}

kopiere() { # Quelle Ziel: erst daneben ablegen, dann in einem Schritt umbenennen
  mkdir -p "$(dirname "$2")"
  cp "$1" "$2.lw-neu"
  chmod 644 "$2.lw-neu"
  mv -f "$2.lw-neu" "$2"
}

case "${1:-}" in
  pruefen)
    hole_main
    echo "Web-Ordner: $ZIEL"
    for f in "${AENDERUNGEN[@]}"; do
      if [ -e "$ZIEL/$f" ]; then echo "  geändert: $f"; else echo "  neu:      $f"; fi
    done
    echo "${#AENDERUNGEN[@]} Datei(en) würden aktualisiert. Es wurde nichts geändert."
    ;;
  update)
    # Kurzer Abgleich zuerst, damit nicht jede Nacht alles geladen wird.
    STAND="$(curl -fsSL --max-time 30 "https://raw.githubusercontent.com/$REPO/main/build-info.json" || true)"
    if [ "${2:-}" = "--auto" ] && [ -n "$STAND" ] && [ "$STAND" = "$(cat "$ABLAGE/stand" 2>/dev/null || true)" ]; then
      echo "$(date '+%F %T') Schon aktuell."; exit 0
    fi
    hole_main
    if [ "${#AENDERUNGEN[@]}" -gt 0 ]; then
      SICHERUNG="$ABLAGE/sicherungen/$(date +%Y-%m-%d_%H%M%S)"
      mkdir -p "$SICHERUNG"
      for f in "${AENDERUNGEN[@]}"; do
        [ -e "$ZIEL/$f" ] || continue
        mkdir -p "$SICHERUNG/$(dirname "$f")"
        cp -p "$ZIEL/$f" "$SICHERUNG/$f"
      done
      # Die App selbst zuletzt, damit ihre Bilder dann schon da sind.
      for f in "${AENDERUNGEN[@]}"; do
        [ "$f" = Lernwoerter-app.html ] || kopiere "$NEU/$f" "$ZIEL/$f"
      done
      cmp -s "$NEU/Lernwoerter-app.html" "$ZIEL/Lernwoerter-app.html" \
        || kopiere "$NEU/Lernwoerter-app.html" "$ZIEL/Lernwoerter-app.html"
      ls -1d "$ABLAGE"/sicherungen/*/ | sort -r | tail -n "+$((BEHALTEN + 1))" | xargs -r -d '\n' rm -rf
    fi
    cp "$NEU/build-info.json" "$ABLAGE/stand"
    echo "$(date '+%F %T') Fertig, ${#AENDERUNGEN[@]} Datei(en) aktualisiert."
    ;;
  zurueck)
    LETZTE="$(ls -1d "$ABLAGE"/sicherungen/*/ 2>/dev/null | sort -r | head -n 1)" || true
    [ -n "$LETZTE" ] || fehler "Es gibt keine Sicherung."
    while IFS= read -r -d '' f; do kopiere "$LETZTE$f" "$ZIEL/$f"; done \
      < <(cd "$LETZTE"; find . -type f -printf '%P\0')
    echo "Wiederhergestellt: $LETZTE"
    ;;
  auto-an)
    SKRIPT="$(readlink -f "$0")"
    { crontab -l 2>/dev/null | grep -vF "$MARKE" || true
      echo "17 3 * * * LW_ZIEL='$ZIEL' LW_ABLAGE='$ABLAGE' bash '$SKRIPT' update --auto >> '$ABLAGE/protokoll.log' 2>&1 $MARKE"
    } | crontab -
    echo "Automatik an: jede Nacht um 03:17 Uhr. Protokoll: $ABLAGE/protokoll.log"
    ;;
  auto-aus)
    { crontab -l 2>/dev/null | grep -vF "$MARKE" || true; } | crontab -
    echo "Automatik aus."
    ;;
  *) sed -n '2,13s/^# \{0,1\}//p' "$0"; exit 1 ;;
esac
