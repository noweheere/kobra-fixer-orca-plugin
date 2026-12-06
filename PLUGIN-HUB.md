# Veröffentlichung im Orca Cloud Plugin Hub

Das installierbare Paket ist [kobra-fixer-orca.py](kobra-fixer-orca.py). Es ist eine eigenständige Python-Datei mit PEP-723-Metadaten. Für den ersten Upload braucht Orca Cloud weder das Quell-Repository noch eine GitHub-Automation.

## Erstes Listing

1. In [Orca Cloud](https://cloud.orcaslicer.com/) anmelden und **Plugins → Shared → +** öffnen.
2. **kobra-fixer-orca.py** hochladen. Im Listing **Kobra-Fixer für Orca** als Namen verwenden. Als Versionsnummer die Plugin-Version aus der Datei übernehmen. Als Plugin-Typ die passende angebotene Kategorie auswählen, falls das Formular eine verlangt.
3. Die unterstützte Version und das Betriebssystem anhand der tatsächlichen Tests angeben. Für den ersten Stand ist Windows mit OrcaMCP 2.6.0.3-dev geprüft. Die Dateiauswahl in einem kompatiblen Standard-OrcaSlicer separat testen, bevor sie als geprüft beworben wird.
4. Eine Beschreibung mit mindestens 100 Zeichen, Tags wie **utility**, **anycubic** und **gcode** sowie einen kurzen Changelog hinzufügen. Optional ein Icon bis 2 MB und eine Vorschau ohne Projektnamen oder Drucker-IP hochladen.
5. **Public plugin** aktivieren und **Create plugin** wählen. Orca Cloud startet die automatische Prüfung und zeigt das Ergebnis vor der Veröffentlichung. Sobald das Listing veröffentlicht ist, den Hub-Link kopieren und die Installation über **Subscribe → Datei → Plugins → Refresh → Activate** verifizieren.

[Offizielle Schritte für das erste Listing](https://cloud.orcaslicer.com/wiki/#create-a-plugin)

## Beschreibung für das Listing

Kobra-Fixer ergänzt Orca um einen eigenen Tab für G-Code des Anycubic Kobra 3 Max mit Rinkhals. Der Tab zeigt eine Vorschau und einen Prüfbericht, entfernt bekannte inkompatible Metadaten und repariert eine Kopie. In OrcaMCP lässt sich die geslicte Platte direkt übernehmen. Alternativ kann eine exportierte G-Code-Datei geöffnet werden. Der optionale LAN-Upload speichert die Datei auf dem Drucker. Ein Druck startet erst durch eine separate Aktion am Drucker.

## Spätere Releases von GitHub

Nach dem ersten Listing **Edit plugin → Publish from GitHub** verwenden. Orca Cloud erzeugt die Workflow-Vorlage und verbindet den Repository-Nachweis über GitHub Actions OIDC. Ein privates GitHub-Repository ist möglich. Bei einem öffentlichen Hub-Listing werden die dort hochgeladene Plugin-Datei und die Release-Notizen öffentlich sichtbar.

[Offizielle GitHub-Integration](https://cloud.orcaslicer.com/wiki/#publish-from-github)
