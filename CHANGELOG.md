# Änderungen am Kobra-Fixer für Orca

## 0.5.4

In der Plattenliste hat jede korrigierte Datei neben **Platte hochladen** einen eigenen Button **Speichern unter …**. Der Fixer schlägt den Dateinamen der jeweiligen Platte vor und speichert deren korrigierten G-Code. Das Speichern ist auch bei gesperrtem Drucker-Upload verfügbar.

## 0.5.3

- **Alle Platten fixen** korrigiert die eingelesenen Platten und zeigt pro Platte Dateiname, Ergebnis und eigenen Upload-Button. Bei einem Fehler läuft die Korrektur der übrigen Platten weiter.
- Der Fixer prüft unmittelbar vor jedem Upload den Druckstatus. Bei laufendem oder pausiertem Druck und bei nicht bestätigtem Status werden keine Upload-Daten an den Drucker gesendet.
- Bei einem beschäftigten Drucker wird eine lokal konfigurierte Moonraker-MJPEG-Kamera angezeigt, sofern erreichbar. Ohne verfügbaren Stream erscheint eine Statusmeldung.
- Original-Firmware bleibt für lokale Reparatur und USB-Export unterstützt. Anycubic-LAN-Upload setzt einen vom Drucker bestätigten Leerlauf voraus. Firmware ohne bestätigten Leerlauf in der LAN-Antwort bleibt für Netzwerk-Uploads gesperrt.

## 0.5.2

- Mehrplatten-Projekte als `.gcode.3mf` öffnen oder aus OrcaMCP übernehmen. Jede gewählte Platte wird separat geprüft, repariert und hochgeladen.
- Upload-Namen erhalten bei jeder Übertragung eine neue vollständige UUID, auch beim erneuten Upload derselben Platte.
- **Korrigierte Datei speichern unter …** lässt Speicherort und Dateinamen wählen. Wenn die Orca-WebView keinen Systemdialog anbietet, übernimmt der Tab den eingegebenen absoluten Zielpfad.

## 0.5.1

- Der Prüfbericht listet Anzahl, Werkzeugnummer, Material und Farbe aller tatsächlich verwendeten Filamente. Verbrauchswerte aus dem Slice haben Vorrang. Die ACE-Vorlage nutzt dieselben Werkzeuge.
- Lückenhafte Werkzeugnummern wie T0, T1 und T3 behalten ihre ursprüngliche Zuordnung. Der Header behält die Reihenfolge der verwendeten Filamente, soweit sie der Slice angibt.

- In OrcaMCP geslicte Platten mit 3, 6 und 8 Farben im echten Fixer-Tab geprüft. Anzahl, Werkzeugnummern und Farben stimmen mit dem Slice überein.

## 0.5.0

- **Filamentauswahl korrigiert.** Der Fixer gleicht die Kopfangaben und Filamentlisten mit den tatsächlich verbrauchten Werkzeugen ab. Für den geprüften Fehlerfall werden aus acht konfigurierten Profilplätzen genau zwei passende PETG-Einträge. Werkzeuge mit lückenhaften Nummern behalten ihre Zuordnung. Druckbefehle bleiben unverändert.
- **Upload geprüft.** Gesendet wird die mit **Datei fixen** erstellte Kopie. Moonraker-Uploads werden zurückgelesen und per SHA-256 abgeglichen. Dabei berücksichtigt der Fixer die bekannte Rinkhals-Vorverarbeitung. Der Upload allein startet keinen Druck.
- **Druck starten.** Rinkhals/Moonraker startet den zuvor bestätigten Upload nach einem eigenen Bestätigungsschritt und einer Statusprüfung. Bei Original-Firmware erfolgt der Start am Drucker. Eine manuelle ACE-Zuordnung bleibt als Begleitdatei für den ZIP-Export verfügbar.
- **Universelles Paket.** Eine Python-Datei für Windows, macOS und Linux mit x86-64 oder ARM64. Der Orca-Build braucht Python-Plugins und die Pages-API. Ältere WebViews können Orca-Draufsichten über einen Python-Fallback entpacken.
- **Ansicht und Sprachen.** Der Tab nutzt die Fensterbreite, ordnet Bereiche auf schmalen Fenstern untereinander an und speichert 90, 100, 115, 130 oder 150 Prozent Ansichtsgröße. Druckvorschau und Draufsicht sowie die neuen Statusmeldungen sind in allen sechs Sprachen verfügbar.
- **Projekt-Hinweis.** Der Tab und die Dokumentation weisen auf das als Vibe-Coding-Projekt eines Nichtprogrammierers entwickelte Community-Plugin hin.

## 0.4.0

Sprachwahl in Deutsch, Englisch, Ukrainisch, Polnisch, Französisch und Spanisch. Die App merkt sich die Sprache und übersetzt Berichte sowie Statusmeldungen.
