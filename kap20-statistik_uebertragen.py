#!/usr/bin/env python3
"""Stundenwerte einer alten Zähler-Statistik in die Statistik eines neuen Sensors übertragen.
Aus „Stromkosten im Griff mit Home Assistant“, Kapitel 20. Ohne Gewähr. VORHER EINE SICHERUNG MACHEN.

Voraussetzung: Python 3 und das Paket websocket-client  (pip install websocket-client)
Zugang:  HA_URL   z. B. http://homeassistant.local:8123
         HA_TOKEN langlebiges Zugangstoken (Profil > Sicherheit)

Aufruf (erst ohne --schreiben, dann wird nur angezeigt, was passieren würde):
  python3 kap20-statistik_uebertragen.py ALTE_STATISTIK NEUER_SENSOR [--faktor 0.001] [--schreiben]

  ALTE_STATISTIK  z. B. die Statistik der Cloud-Integration (Entwicklerwerkzeuge > Statistik)
  NEUER_SENSOR    z. B. sensor.stromzahler_bezug (muss schon eine eigene Statistik haben)
  --faktor        Umrechnung alt -> neu, 0.001 für Wh -> kWh (Standard 1)

Übertragen werden nur Stunden VOR der ersten Stunde des neuen Sensors. Die Summen werden so
verschoben, dass die alte Reihe lückenlos an die neue anschließt.
"""
import json, os, sys, datetime as dt
import websocket

rest, faktor, schreiben = sys.argv[1:], 1.0, False
if '--schreiben' in rest: rest.remove('--schreiben'); schreiben = True
if '--faktor' in rest:
    i = rest.index('--faktor'); faktor = float(rest[i + 1].replace(',', '.')); del rest[i:i + 2]
if len(rest) != 2: sys.exit(__doc__)
alt, neu = rest
url, token = os.environ.get('HA_URL'), os.environ.get('HA_TOKEN')
if not url or not token: sys.exit('Bitte HA_URL und HA_TOKEN setzen.')

ws = websocket.create_connection(url.replace('http', 'ws', 1).rstrip('/') + '/api/websocket', timeout=60)
ws.recv(); ws.send(json.dumps({'type': 'auth', 'access_token': token}))
if json.loads(ws.recv())['type'] != 'auth_ok': sys.exit('Anmeldung fehlgeschlagen (Token prüfen).')
n = [0]
def frage(msg):
    n[0] += 1; msg['id'] = n[0]; ws.send(json.dumps(msg))
    while True:
        r = json.loads(ws.recv())
        if r.get('id') == n[0]:
            if not r.get('success'): sys.exit('Fehler: ' + json.dumps(r.get('error')))
            return r['result']

r = frage({'type': 'recorder/statistics_during_period', 'start_time': '2000-01-01T00:00:00Z',
           'statistic_ids': [alt, neu], 'period': 'hour', 'types': ['state', 'sum']})
A, N = r.get(alt, []), r.get(neu, [])
if not A: sys.exit(f'Keine Stundenwerte für {alt} gefunden.')
if not N: sys.exit(f'{neu} hat noch keine Statistik. Erst ein paar Stunden laufen lassen.')
t0 = N[0]['start']
gemeinsam = [x for x in A if x['start'] == t0]
if not gemeinsam: sys.exit('Die alte Statistik hat keine Stunde, die mit der ersten Stunde des neuen Sensors übereinstimmt.')
versatz = N[0]['sum'] - gemeinsam[0]['sum'] * faktor
zeilen = [{'start': dt.datetime.fromtimestamp(x['start'] / 1000, dt.timezone.utc).isoformat(),
           'state': round(x['state'] * faktor, 3), 'sum': round(x['sum'] * faktor + versatz, 3)}
          for x in A if x['start'] < t0 and x['state'] is not None and x['sum'] is not None]
if not zeilen: sys.exit('Nichts zu übertragen: die alte Statistik beginnt nicht vor dem neuen Sensor.')

meta = [m for m in frage({'type': 'recorder/list_statistic_ids', 'statistic_type': 'sum'}) if m['statistic_id'] == neu][0]
print(f'{len(zeilen)} Stunden von {zeilen[0]["start"]} bis {zeilen[-1]["start"]} -> {neu} '
      f'(Einheit {meta["statistics_unit_of_measurement"]}, Faktor {faktor})')
if not schreiben:
    print('Probelauf. Nichts geschrieben. Zum Schreiben --schreiben anhängen.'); sys.exit()
frage({'type': 'recorder/import_statistics', 'stats': zeilen,
       'metadata': {'statistic_id': neu, 'source': 'recorder', 'name': None, 'has_sum': True,
                    'has_mean': False, 'mean_type': 0, 'unit_class': meta.get('unit_class'),
                    'unit_of_measurement': meta['statistics_unit_of_measurement']}})
# Die erste übertragene Stunde hat keinen Vorgänger. Ist ihre Summe nicht 0, zeigt das Dashboard dort
# einen falschen Sprung. Deshalb alle Summen ab dieser Stunde so verschieben, dass sie bei 0 beginnt
# (wie „Summe anpassen“ in Einstellungen > Werkzeuge > Statistik, gilt auch für die 5-Minuten-Werte).
if zeilen[0]['sum'] != 0:
    frage({'type': 'recorder/adjust_sum_statistics', 'statistic_id': neu, 'start_time': zeilen[0]['start'],
           'adjustment': -zeilen[0]['sum'], 'adjustment_unit_of_measurement': meta['statistics_unit_of_measurement']})
print('Geschrieben. Im Energie-Dashboard die Tage vor dem Wechsel kontrollieren.')
