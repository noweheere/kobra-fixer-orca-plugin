# Veröffentlichung im Orca Cloud Plugin Hub

Die Quelldatei für den Upload ist [kobra-fixer-orca.py](kobra-fixer-orca.py). Für den Hub eine unveränderte Kopie als **kobra_fixer_orca_win_x86_64.py** hochladen. Der Suffix ist die Plattformkennzeichnung für Windows x64. Es ist eine eigenständige Python-Datei mit PEP-723-Metadaten. Für den ersten Upload braucht Orca Cloud weder das Quell-Repository noch eine GitHub-Automation.

## Erstes Listing

1. In [Orca Cloud](https://cloud.orcaslicer.com/) anmelden und **Plugins → Shared → +** öffnen.
2. **kobra_fixer_orca_win_x86_64.py** hochladen. Im Listing **Kobra-Fixer für Orca** als Namen verwenden. Als Versionsnummer die Plugin-Version aus der Datei übernehmen. Als Plugin-Typ die passende angebotene Kategorie auswählen, falls das Formular eine verlangt.
3. Die unterstützte Version und das Betriebssystem anhand der tatsächlichen Tests angeben. Für den ersten Stand ist Windows mit OrcaMCP 2.6.0.3-dev geprüft. Die Dateiauswahl in Standard-OrcaSlicer und den LAN-Upload auf einem echten Kobra 3 Max mit Original-Firmware separat testen. Inzwischen den Stock-LAN-Weg als experimentell kennzeichnen.
4. Eine Beschreibung mit mindestens 100 Zeichen, Tags wie **utility**, **anycubic** und **gcode** sowie einen kurzen Changelog hinzufügen. Das [Plugin-Icon](kobra-fixer-icon.png) hochladen. Das Live-Formular verlangt ein Bild bis 2 MB. Weitere Vorschauen können ohne Projektnamen oder Drucker-IP ergänzt werden.
5. **Public plugin** aktivieren und **Create plugin** wählen. Orca Cloud startet die automatische Prüfung und zeigt das Ergebnis vor der Veröffentlichung. Sobald das Listing veröffentlicht ist, den Hub-Link kopieren und die Installation über **Subscribe → Datei → Plugins → Refresh → Activate** verifizieren.

[Offizielle Schritte für das erste Listing](https://cloud.orcaslicer.com/wiki/#create-a-plugin)

## Beschreibung für das Listing

Kobra-Fixer ergänzt Orca um einen Tab für den Anycubic Kobra 3 Max. Der Tab zeigt eine Vorschau und einen Prüfbericht, entfernt bekannte inkompatible Metadaten und repariert eine Kopie. Er erkennt Moonraker oder den Anycubic-LAN-Dienst an der im Orca-Profil ausgewählten Druckeradresse. Der Upload speichert die Datei ohne Druckstart. Rinkhals-Erweiterungen kommen beim erkannten Moonraker-Weg hinzu. Der Anycubic-LAN-Upload für Original-Firmware ist experimentell und mit einem simulierten Drucker getestet. Eine korrigierte Datei kann auch per USB übertragen werden. Oben rechts unter **Sprache** sind Deutsch, Englisch, Ukrainisch, Polnisch, Französisch und Spanisch verfügbar.

### Changelog 0.4.0

Sprachwahl direkt im Kobra-Fixer-Tab für Deutsch, Englisch, Ukrainisch, Polnisch, Französisch und Spanisch. Die App merkt sich die Auswahl. Berichte und Fortschrittsmeldungen wechseln zusammen mit der Oberfläche.

### Changelog 0.3.0
Automatische Firmware-Erkennung am ausgewählten Drucker, protokollabhängige G-Code-Reparatur, experimenteller Anycubic-LAN-Upload und Fortschrittsanzeigen für Prüfung, Orca-Übernahme, ZIP-Erstellung und Drucker-Upload.

## Spätere Releases von GitHub

Nach dem ersten Listing **Edit plugin → Publish from GitHub** verwenden. Das Repository als Veröffentlichungsquelle verbinden und die Workflow-Vorlage aus der offiziellen Anleitung mit der dort angezeigten Release-URL verwenden. GitHub Actions weist die Repository-Identität über OIDC nach. Ein privates GitHub-Repository ist möglich. Bei einem öffentlichen Hub-Listing werden die dort hochgeladene Plugin-Datei und die Release-Notizen öffentlich sichtbar.

[Offizielle GitHub-Integration](https://cloud.orcaslicer.com/wiki/#publish-from-github)
