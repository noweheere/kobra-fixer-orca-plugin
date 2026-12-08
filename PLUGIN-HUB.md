# Veröffentlichung im Orca Cloud Plugin Hub

`python build.py --hub-dir dist` erzeugt neben der installierbaren [kobra-fixer-orca.py](kobra-fixer-orca.py) die Datei **dist/kobra_fixer_orca_any.py**. Beide Dateien sind bytegleich. `_any.py` ist Orcas Kennzeichnung für eine universelle Plugin-Datei. Sie deckt Windows, macOS und Linux ab, soweit der installierte Orca-Build Python-Plugins und die Pages-API anbietet.

## Update des bestehenden Eintrags

Im [bestehenden Shared-Plugin](https://cloud.orcaslicer.com/app/plugins/shared-plugins/3bcf304d-afad-40ba-9cbc-184f77d924aa) den Versionseditor öffnen und **0.5.4** mit **kobra_fixer_orca_any.py** hochladen. Für diese Version genügt die universelle Datei. Die minimale OrcaSlicer-Version ist 2.5.0 mit Python-Plugin-Unterstützung. Changelog, Beschreibung und Screenshots ergänzen, den Scan abwarten und anschließend im Hub die Version und Plattformkennzeichnung prüfen.

## Erstes Listing

1. In [Orca Cloud](https://cloud.orcaslicer.com/) anmelden und **Plugins → Shared → +** öffnen.
2. **kobra_fixer_orca_any.py** hochladen. Im Listing **Kobra-Fixer für Orca** als Namen verwenden. Als Versionsnummer die Plugin-Version aus der Datei übernehmen. Als Plugin-Typ die passende angebotene Kategorie auswählen, falls das Formular eine verlangt.
3. Die unterstützte Version und das Betriebssystem anhand der tatsächlichen Tests angeben. Für den ersten Stand ist Windows mit OrcaMCP 2.6.0.3-dev geprüft. Die Dateiauswahl in Standard-OrcaSlicer und den LAN-Upload auf einem echten Kobra 3 Max mit Original-Firmware separat testen. Inzwischen den Stock-LAN-Weg als experimentell kennzeichnen.
4. Eine Beschreibung mit mindestens 100 Zeichen, Tags wie **utility**, **anycubic** und **gcode** sowie einen kurzen Changelog hinzufügen. Das [Plugin-Icon](kobra-fixer-icon.png) hochladen. Das Live-Formular verlangt ein Bild bis 2 MB. Weitere Vorschauen können ohne Projektnamen oder Drucker-IP ergänzt werden.
5. **Public plugin** aktivieren und **Create plugin** wählen. Orca Cloud startet die automatische Prüfung und zeigt das Ergebnis vor der Veröffentlichung. Sobald das Listing veröffentlicht ist, den Hub-Link kopieren und die Installation über **Subscribe → Datei → Plugins → Refresh → Activate** verifizieren.

[Offizielle Schritte für das erste Listing](https://cloud.orcaslicer.com/wiki/#create-a-plugin)

## Beschreibung für das Listing

Kobra-Fixer ergänzt Orca um einen Tab für den Anycubic Kobra 3 Max. Der Tab zeigt Druckvorschau, Draufsicht und Prüfbericht, entfernt inkompatible Kommentare und gleicht die Filamentangaben mit den tatsächlich im Slice verwendeten Werkzeugen ab. Er lädt die gefixte Kopie über Rinkhals/Moonraker oder Anycubic LAN in den Druckerspeicher. Bei Moonraker wird die Datei zurückgelesen und kann danach separat im Tab zum Druck gestartet werden. Bei Original-Firmware erfolgt der Druckstart am Gerät. G-Code und ACE-Begleitdateien lassen sich als ZIP exportieren.

Version 0.5.0 ist als universelles Python-Paket für Windows, macOS und Linux vorgesehen. Der Orca-Build muss Python-Plugins und die Pages-API unterstützen. Die Oberfläche nutzt die Fensterbreite, bietet 90 bis 150 Prozent Ansichtsgröße und lässt sich zwischen Deutsch, Englisch, Ukrainisch, Polnisch, Französisch und Spanisch umschalten.

Community-Projekt eines Nichtprogrammierers, per Vibe Coding mit KI entwickelt. Unabhängig von Anycubic und OrcaSlicer.

### Changelog 0.5.4

In der Plattenliste hat jede korrigierte Datei neben **Platte hochladen** einen eigenen Button **Speichern unter …**. Der Fixer schlägt den Dateinamen der jeweiligen Platte vor und speichert deren korrigierten G-Code. Das Speichern ist auch bei gesperrtem Drucker-Upload verfügbar.

### Changelog 0.5.3

- **Alle Platten fixen** korrigiert die eingelesenen Platten und zeigt pro Platte Dateiname, Ergebnis und eigenen Upload-Button. Bei einem Fehler läuft die Korrektur der übrigen Platten weiter.
- Der Fixer prüft unmittelbar vor jedem Upload den Druckstatus. Bei laufendem oder pausiertem Druck und bei nicht bestätigtem Status werden keine Upload-Daten an den Drucker gesendet.
- Bei einem beschäftigten Drucker wird eine lokal konfigurierte Moonraker-MJPEG-Kamera angezeigt, sofern erreichbar. Ohne verfügbaren Stream erscheint eine Statusmeldung.
- Original-Firmware bleibt für lokale Reparatur und USB-Export unterstützt. Anycubic-LAN-Upload setzt einen vom Drucker bestätigten Leerlauf voraus. Firmware ohne bestätigten Leerlauf in der LAN-Antwort bleibt für Netzwerk-Uploads gesperrt.

### Changelog 0.5.2

Geslicte Projekte mit mehreren Platten übernehmen oder öffnen, die gewünschte Platte prüfen und separat hochladen. Jeder Upload erzeugt einen neuen Dateinamen. Beim Export der gefixten Kopie lässt sich der Zielpfad mit **Korrigierte Datei speichern unter** wählen.

### Changelog 0.5.1

Der Prüfbericht zeigt tatsächlich verwendete Filamente einzeln. Bei lückenhaften Werkzeugnummern bleiben Farben und Materialien ihren ursprünglichen Werkzeugen zugeordnet. Die ACE-Vorlage verwendet dieselbe Liste.

### Changelog 0.5.0

Universelles Paket für Windows, macOS und Linux. Der Tab nutzt die verfügbare Breite, zeigt Druckvorschau und Draufsicht und speichert eine Ansichtsgröße von 90 bis 150 Prozent. Filamentangaben werden mit dem tatsächlichen Verbrauch abgeglichen. Der Upload verwendet die gefixte Kopie und prüft sie bei Moonraker per Rücklesen. Separat bestätigter Druckstart für die verifizierte Moonraker-Datei. Weitere Details stehen in den [Release Notes](CHANGELOG.md).

### Changelog 0.4.0

Sprachwahl direkt im Kobra-Fixer-Tab für Deutsch, Englisch, Ukrainisch, Polnisch, Französisch und Spanisch. Die App merkt sich die Auswahl. Berichte und Fortschrittsmeldungen wechseln zusammen mit der Oberfläche.

### Changelog 0.3.0
Automatische Firmware-Erkennung am ausgewählten Drucker, protokollabhängige G-Code-Reparatur, experimenteller Anycubic-LAN-Upload und Fortschrittsanzeigen für Prüfung, Orca-Übernahme, ZIP-Erstellung und Drucker-Upload.

## Spätere Releases von GitHub

Nach dem ersten Listing **Edit plugin → Publish from GitHub** verwenden. Das Repository als Veröffentlichungsquelle verbinden und die Workflow-Vorlage aus der offiziellen Anleitung mit der dort angezeigten Release-URL verwenden. GitHub Actions weist die Repository-Identität über OIDC nach. Ein privates GitHub-Repository ist möglich. Bei einem öffentlichen Hub-Listing werden die dort hochgeladene Plugin-Datei und die Release-Notizen öffentlich sichtbar.

[Offizielle GitHub-Integration](https://cloud.orcaslicer.com/wiki/#publish-from-github)
