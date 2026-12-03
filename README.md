# Stromkosten im Griff mit Home Assistant: Vorlagen zum Buch

Alle Vorlagen aus dem Buch **„Stromkosten im Griff mit Home Assistant, Ausgabe 2027“** von Nico Brandstätter, getestet mit Home Assistant 2026.11.

| Datei | Kapitel |
|---|---|
| [kap03-1-automation-stromzaehler-meldet-nichts.yaml](kap03-1-automation-stromzaehler-meldet-nichts.yaml) | Kapitel 3: Ein fertiger Lesekopf mit App |
| [kap03-2-template.yaml](kap03-2-template.yaml) | Kapitel 3: Ein fertiger Lesekopf mit App |
| [kap04-1-uart.yaml](kap04-1-uart.yaml) | Kapitel 4: Lokal lesen, ohne Cloud |
| [kap08-rangliste-markdown-karte.txt](kap08-rangliste-markdown-karte.txt) | Kapitel 8: Die Stromfresser-Rangliste |
| [kap10-1-skript-ein-aus-test.yaml](kap10-1-skript-ein-aus-test.yaml) | Kapitel 10: Geräte am Zähler erkennen |
| [kap12-1-utility_meter.yaml](kap12-1-utility_meter.yaml) | Kapitel 12: Automationen, die Strom sparen |
| [kap12-2-automation-strom-heute-ungewoehnlich-hoch.yaml](kap12-2-automation-strom-heute-ungewoehnlich-hoch.yaml) | Kapitel 12: Automationen, die Strom sparen |
| [kap12-3-sensor.yaml](kap12-3-sensor.yaml) | Kapitel 12: Automationen, die Strom sparen |
| [kap12-4-automation-kaffeemaschine-am-wochenende-noch-an.yaml](kap12-4-automation-kaffeemaschine-am-wochenende-noch-an.yaml) | Kapitel 12: Automationen, die Strom sparen |
| [kap13-1-template-sensoren.yaml](kap13-1-template-sensoren.yaml) | Kapitel 13: Ein Strom-Dashboard für jeden Tag |
| [kap13-2-sensor.yaml](kap13-2-sensor.yaml) | Kapitel 13: Ein Strom-Dashboard für jeden Tag |
| [kap13-3-sensor.yaml](kap13-3-sensor.yaml) | Kapitel 13: Ein Strom-Dashboard für jeden Tag |
| [kap13-4-template-sensoren.yaml](kap13-4-template-sensoren.yaml) | Kapitel 13: Ein Strom-Dashboard für jeden Tag |
| [kap13-dashboard.yaml](kap13-dashboard.yaml) | Kapitel 13: Ein Strom-Dashboard für jeden Tag |
| [kap14-1-automation-durchgang-messen.yaml](kap14-1-automation-durchgang-messen.yaml) | Kapitel 14: Was kostet ein Durchgang? |
| [kap14-2-karte-durchgang.yaml](kap14-2-karte-durchgang.yaml) | Kapitel 14: Was kostet ein Durchgang? |
| [kap15-1-utility_meter-ergaenzung.yaml](kap15-1-utility_meter-ergaenzung.yaml) | Kapitel 15: Der Wochenbericht aufs Handy |
| [kap15-2-automation-strom-wochenbericht.yaml](kap15-2-automation-strom-wochenbericht.yaml) | Kapitel 15: Der Wochenbericht aufs Handy |
| [kap16-1-template-sensoren.yaml](kap16-1-template-sensoren.yaml) | Kapitel 16: Abschlag und Jahresabrechnung |
| [kap17-1-automation-boersenstrom-mitrechnen.yaml](kap17-1-automation-boersenstrom-mitrechnen.yaml) | Kapitel 17: Lohnt sich ein dynamischer Stromtarif? |
| [kap20-1-recorder.yaml](kap20-1-recorder.yaml) | Kapitel 20: Daten langfristig behalten |
| [kap20-statistik_uebertragen.py](kap20-statistik_uebertragen.py) | Kapitel 20: Daten langfristig behalten |

Alle Dateien als ZIP: grüner Knopf **Code → Download ZIP** oben auf dieser Seite.

## So benutzt du die Dateien

```
So benutzt du sie:
- "automation-...": im Automationseditor neue Automation anlegen, oben rechts
  Menü > "In YAML bearbeiten", Inhalt einfügen, speichern.
- "dashboard": Dashboard bearbeiten > Menü > Rohkonfigurationseditor, einfügen.
- "rangliste-markdown-karte": Inhalt einer Markdown-Karte (Kapitel 8).
- "skript-ein-aus-test" (Kapitel 10): unter Einstellungen > Automationen & Szenen >
  Skripte ein neues Skript anlegen, Menü > "In YAML bearbeiten", einfügen.
- "karte-durchgang" (Kapitel 14): Dashboard bearbeiten > Karte hinzufügen >
  Manuell, einfügen. Die fünf Helfer dafür legst du vorher an (Tabelle im Kapitel).
- "template-sensoren": gehören in die configuration.yaml unter
      template:
        - sensor:
  (die Zeilen fangen eingerückt mit "- name:" an).
- "sensor": gehört unter "sensor:" in die configuration.yaml.
- "utility_meter", "recorder", "template": Abschnitte für die configuration.yaml.
  Jeden Abschnittsnamen (template:, sensor:, utility_meter:, recorder:) nur EINMAL
  verwenden, weitere Einträge darunter anhängen.
- "uart" (Kapitel 4, Weg B): ESPHome-Konfiguration für den Selbstbau-Lesekopf.
- "statistik_uebertragen.py" (Kapitel 20): alte Zähler-Statistik in einen neuen
  Sensor übertragen. Anleitung steht oben in der Datei. Vorher Sicherung machen!
Danach Einstellungen > Werkzeuge > YAML > "Konfiguration prüfen", dann neu starten.

Ersetze die Sensornamen durch deine eigenen, vor allem:
  sensor.obi_sensor_abc123_verbrauch -> Zählerstand deines Lesekopfs
  sensor.stromzahler_bezug           -> dein Zählerstand in kWh (Kapitel 3)
  sensor.kaffeemaschine_...          -> Sensoren deiner Messsteckdosen
  notify.mobile_app_iphone           -> dein Handy
Den Helfer input_number.strompreis legst du vorher an (Kapitel 5).

Ohne Gewähr. Keine Passwörter oder Schlüssel in diesen Dateien.
```
