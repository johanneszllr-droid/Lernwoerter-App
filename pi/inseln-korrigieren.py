#!/usr/bin/env python3
"""Setzt die Inseln eines Kindes auf die ersten sechs Inseln der Schatzkarte (Server-Speicher /api/kv).

  python3 inseln-korrigieren.py NAME              nur Vorschau, ändert nichts
  python3 inseln-korrigieren.py NAME --anwenden   sichert das Profil und ändert es
  python3 inseln-korrigieren.py NAME --zurueck    stellt die letzte Sicherung wieder her

  --muenze Winter=Tiere     überträgt die Münzen einer Insel auf eine andere (mehrfach möglich)
  --ordnen                  Route auf der Karte der Reihe nach (sie folgt dem Entdeckungsdatum)

Andere Adresse des Servers: --url http://localhost:PORT
Vorher die App auf allen Geräten schließen: Eine offene App hält das Profil im Speicher und
würde die Änderung beim nächsten Speichern überschreiben.

- Fehlende Inseln kommen kostenlos dazu (Seekarte mit Betrag 0).
- Seekarten anderer Inseln werden entfernt; ihr Preis ist damit wieder im Beutel, weil der
  Dublonenstand die Summe aller Buchungen ist. Laufende Expeditionen dort enden.
- Eroberte Münzen werden nie gelöscht, nur auf Wunsch übertragen (--muenze). Inseln mit Münzen bleiben sichtbar.
  Hat die Zielinsel dieselbe Münze schon, bleibt die alte Münze, wo sie ist.
"""
import argparse, copy, datetime, json, pathlib, socket, sys, urllib.parse, urllib.request

# Etikett (so gespeichert) -> Name, den das Kind sieht; Reihenfolge der Schatzkarte
INSELN = {
    'Gemeinschaft': 'Lagerfeuerbucht', 'Tiere': 'Fuchsfelsen', 'Wald': 'Eichelwald',
    'Essen&Trinken': 'Hungerfelsen', 'Sport': 'Tal der Erschöpfung', 'Fußball': 'Grätschenacker',
}
# Wie ExpeditionModule.nachfolger in der App: alte Etiketten zählen als diese Insel
NACHFOLGER = {
    'Halloween': 'Zeit', 'Eishockey': 'Meer', 'Natur': 'Wald', 'Frühling': 'Sommer', 'Urlaub': 'Sommer',
    'Autos': 'Länder', 'Raumfahrt': 'Weltall', 'Schrift': 'Fremdwörter',
}
PORTS = [80, 3000, 3001, 3002, 3003, 4000, 5000, 5001, 8000, 8001, 8080, 8081, 8088, 8888]
ABLAGE = pathlib.Path.home() / '.lernwoerter-update' / 'profile'
OPENER = urllib.request.build_opener(urllib.request.ProxyHandler({}))

heutige = lambda insel: NACHFOLGER.get(insel, insel)
name = lambda insel: INSELN.get(insel, insel)


def hole(url):
    with OPENER.open(url + '/api/kv', timeout=10) as antwort:
        daten = json.load(antwort)
    if not isinstance(daten, dict) or 'lw_profile' not in daten:
        raise ValueError('kein Lernwörter-Speicher')
    return daten


def finde_server():
    for port in PORTS:
        with socket.socket() as s:
            s.settimeout(0.3)
            if s.connect_ex(('127.0.0.1', port)):
                continue
        url = f'http://127.0.0.1:{port}'
        try:
            hole(url)
            return url
        except Exception:
            pass
    sys.exit('Server nicht gefunden. Bitte mit --url http://localhost:PORT angeben.')


def schreibe(url, key, wert):
    anfrage = urllib.request.Request(
        f"{url}/api/kv/{urllib.parse.quote(key, safe='')}", method='PUT',
        data=json.dumps({'wert': wert}).encode(), headers={'Content-Type': 'application/json'})
    OPENER.open(anfrage, timeout=10).close()
    if hole(url).get(key) != wert:
        sys.exit('FEHLER: Der Server hat etwas anderes gespeichert. Bitte --zurueck ausführen.')


stand = lambda profil: sum(b.get('betrag') or 0 for b in profil.get('dublonen') or [])


def ordne(buchungen, laufend, verdient):
    """Kostenlose Seekarten mit früherem Datum, damit die Entdeckung der Reihenfolge der Karte folgt."""
    daten = [(b['insel'], b.get('datum')) for b in buchungen if b.get('art') == 'seekarte' and b.get('insel')]
    daten += [(v.get('insel', ''), v.get('datum')) for v in verdient] + [(i, e.get('start')) for i, e in laufend.items()]
    danach = None
    for insel in reversed([i for i in INSELN if i != 'Fußball']):  # Nebenstation: liegt nicht auf der Route
        erstes = min((d for i, d in daten if heutige(i) == insel and d), default=None)
        if danach and (not erstes or erstes >= danach):
            erstes = (datetime.date.fromisoformat(danach) - datetime.timedelta(days=1)).isoformat()
            buchungen.append({'art': 'seekarte', 'datum': erstes, 'betrag': 0, 'insel': insel})
            print(f'Route geordnet:   {name(insel)} gilt als entdeckt am {erstes}')
        danach = erstes or danach


def korrigiere(alt, uebertragen, ordnen):
    neu = copy.deepcopy(alt)
    buchungen = neu.get('dublonen') or []
    exp = neu.get('expeditionen') or {}
    laufend, verdient = exp.get('laufend') or {}, exp.get('verdient') or []
    weg = lambda insel: heutige(insel) not in INSELN

    for von, nach in uebertragen:
        for v in [v for v in verdient if v.get('insel') == von]:
            if any(heutige(x.get('insel', '')) == nach and x.get('muenze') == v.get('muenze') for x in verdient):
                print(f"NICHT übertragen: {name(nach)} hat {v.get('muenze')} schon.")
                continue
            v['insel'] = nach
            print(f"Münze übertragen: {v.get('muenze')} von {von} auf {name(nach)}")
            if (laufend.get(nach) or {}).get('muenze') == v.get('muenze'):
                del laufend[nach]
                print(f"Expedition um dieselbe Münze endet: {name(nach)}")

    entfernt = [b for b in buchungen if b.get('art') == 'seekarte' and b.get('insel') and weg(b['insel'])]
    buchungen = [b for b in buchungen if b not in entfernt]
    beendet = [i for i in laufend if weg(i)]
    for insel in beendet:
        del laufend[insel]
    muenzen = [v for v in verdient if weg(v.get('insel', ''))]

    vorhanden = {heutige(b['insel']) for b in buchungen if b.get('art') == 'seekarte' and b.get('insel')}
    vorhanden |= {heutige(i) for i in laufend} | {heutige(v.get('insel', '')) for v in verdient}
    dazu = [i for i in INSELN if i not in vorhanden]
    heute = datetime.date.today().isoformat()
    buchungen += [{'art': 'seekarte', 'datum': heute, 'betrag': 0, 'insel': i} for i in dazu]
    if ordnen:
        ordne(buchungen, laufend, verdient)
    neu['dublonen'] = buchungen

    print('Bleiben:        ', ', '.join(name(i) for i in INSELN if i in vorhanden) or '-')
    print('Kommen dazu:    ', ', '.join(name(i) for i in dazu) or '-')
    print('Seekarten weg:  ', ', '.join(f"{b['insel']} ({-(b.get('betrag') or 0)} Dublonen zurück)" for b in entfernt) or '-')
    print('Expedition endet:', ', '.join(beendet) or '-')
    if muenzen:
        print('ACHTUNG, bleiben wegen eroberter Münzen sichtbar:',
              ', '.join(f"{v['insel']} ({v.get('muenze')})" for v in muenzen))
    print(f'Dublonen:         {stand(alt)} -> {stand(neu)}')
    return neu


p = argparse.ArgumentParser()
p.add_argument('name')
p.add_argument('--url')
p.add_argument('--anwenden', action='store_true')
p.add_argument('--zurueck', action='store_true')
p.add_argument('--ordnen', action='store_true')
p.add_argument('--muenze', action='append', default=[], metavar='VON=NACH')
a = p.parse_args()
uebertragen = [tuple(m.split('=', 1)) for m in a.muenze if '=' in m]
if len(uebertragen) != len(a.muenze) or any(nach not in INSELN for _, nach in uebertragen):
    sys.exit('Bitte so angeben: --muenze Winter=Tiere. Mögliche Ziele: ' + ', '.join(INSELN))

url = (a.url or finde_server()).rstrip('/')
daten = hole(url)
profile = json.loads(daten['lw_profile'])['profile']
treffer = [x for x in profile if x['name'].strip().lower() == a.name.strip().lower()]
if len(treffer) != 1:
    sys.exit(f"{len(treffer)} Profile heißen „{a.name}“. Vorhanden: {', '.join(x['name'] for x in profile)}")
key = 'lw_profil_' + treffer[0]['id']
roh = daten[key]
print(f'Server: {url}   Profil: {treffer[0]["name"]}')

if a.zurueck:
    sicherungen = sorted(ABLAGE.glob(key + '_*.json'))
    if not sicherungen:
        sys.exit('Es gibt keine Sicherung.')
    schreibe(url, key, sicherungen[-1].read_text(encoding='utf-8'))
    sys.exit(f'Wiederhergestellt: {sicherungen[-1]}')

alt = json.loads(roh)
neu = korrigiere(alt, uebertragen, a.ordnen)
if not a.anwenden:
    print('\nNur Vorschau, es wurde nichts geändert.')
elif neu == alt:
    print('\nNichts zu tun.')
else:
    ABLAGE.mkdir(parents=True, exist_ok=True)
    datei = ABLAGE / f"{key}_{datetime.datetime.now():%Y-%m-%d_%H%M%S}.json"
    datei.write_text(roh, encoding='utf-8')
    schreibe(url, key, json.dumps(neu, ensure_ascii=False, separators=(',', ':')))
    print(f'\nGespeichert. Sicherung: {datei}')
