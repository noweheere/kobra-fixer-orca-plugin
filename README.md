# Kobra-Fixer für Orca

Ein Orca-Plugin mit eigenem Tab für den **Anycubic Kobra 3 Max mit Original-Firmware oder Rinkhals**. Es zeigt Druckvorschau und Prüfbericht, repariert eine Kopie des G-Codes und kann sie über Moonraker oder Anycubic LAN in den Druckerspeicher übertragen. Mit Rinkhals/Moonraker kann der Druck danach separat im Tab bestätigt werden.

> Community-Projekt eines Nichtprogrammierers, per Vibe Coding mit KI entwickelt. Unabhängig von Anycubic und OrcaSlicer.

## Version 0.5.4

Das universelle Paket ist für Windows, macOS und Linux mit x86-64 oder ARM64 vorgesehen. Voraussetzung ist ein OrcaSlicer- oder OrcaMCP-Build ab 2.5.0 mit aktivierter Python-Plugin-Unterstützung und Pages-API. Das reine Python-Paket benötigt keine zusätzlichen Module. Details zur Plugin-Installation stehen in der [offiziellen Orca-Dokumentation](https://www.orcaslicer.com/wiki/plugins_getting_started/).

Der Tab nutzt die gesamte Breite des Orca-Fensters. Bei Platz stehen Dateiprüfung, Vorschaubilder und Druckerbereich nebeneinander. In schmalen Fenstern wechseln die Bereiche in die nächste Zeile. Oben rechts speichert **Ansichtsgröße** die gewählte Skalierung von 90 bis 150 Prozent.

![Version 0.5.3 mit der Plattenliste und dem Upload-Status bei einer simulierten Druckerkamera](screenshots/orca-0.5.3.webp)

![Kobra-Fixer-Tab mit Prüfbericht, Vorschauen und Druckstart in sechs Sprachen](screenshots/plugin-0.5.1-sprachen.png)

[Release Notes und Änderungen seit 0.4.0](CHANGELOG.md)

## Sprache umschalten

Öffne oben rechts **Sprache** und wähle Deutsch, Englisch, Ukrainisch, Polnisch, Französisch und Spanisch. Der Wechsel gilt sofort für Bedienung, Prüfberichte und Statusmeldungen. Die zuletzt gewählte Sprache wird lokal gespeichert. Beim ersten Start ist Deutsch ausgewählt.

## Integration

1. [kobra-fixer-orca.py](kobra-fixer-orca.py) als Datei herunterladen.
2. In Orca **Datei → Plugins → Install local plugin** öffnen. Je nach Version liegt die Option im Dropdown neben **Install plugin**.
3. Die Python-Datei wählen und **Kobra 3 Max Fixer Tab** aktivieren. Wenn der Tab unter den weiteren Plugin-Tabs liegt, den Überlauf öffnen.
4. In **OrcaMCP** kannst du mit **Geslicte Platte aus Orca wählen** die aktive Platte oder mit **Alle geslicten Platten übernehmen** ein geslictes Projekt importieren. Dafür muss die lokale MCP-Schnittstelle erreichbar sein. Alternativ ein exportiertes `.gcode.3mf`-Paket direkt im Fixer öffnen.
5. Bei mehreren Platten im Feld **Platte im Orca-Paket** die gewünschte Platte wählen. Prüfbericht und Filamente gelten für diese Platte. **Datei fixen** aktivieren und mit **Korrigierte Datei speichern unter …** den Speicherort und Namen wählen. Wenn die WebView keinen Systemdialog bereitstellt, gib den vollständigen Zielpfad im Tab ein.
6. In **Standard-OrcaSlicer** den G-Code normal exportieren und im Tab über **Oder vorhandenen G-Code öffnen** wählen. Optional kann der Prozess unter **Others → Slicing Pipeline Plugin** die Fähigkeit **Kobra-Export an Fixer übergeben** verwenden. Nach einem normalen Dateiexport übernimmt die Schaltfläche im Tab dann die zuletzt erfasste Kopie.
7. Prüfbericht ansehen und **Datei fixen** wählen. Der Tab übernimmt die Adresse aus dem aktiven Kobra-3-Max-Druckerprofil und prüft auf Moonraker oder Anycubic LAN. Falls im Profil keine passende Adresse hinterlegt ist, die private IPv4-Adresse manuell eintragen. Danach **In den Druckerspeicher hochladen** und **Upload bestätigen** wählen. Jede gewählte Platte wird separat übertragen und bekommt bei jedem Upload einen neuen Dateinamen. Mit **Alle Platten fixen** korrigierst du das gesamte Paket. Jeder Eintrag in **Platten und Uploads** hat **Platte hochladen** und **Speichern unter …**. Wähle im Speicherdialog Ziel und Dateinamen. In Orca-WebViews ohne Dateidialog gibst du den vollständigen Zielpfad ein.
8. Der Fixer sperrt Uploads, solange der Drucker druckt, pausiert oder keinen bestätigten Status meldet. Bei **Drucker beschäftigt** erscheint die konfigurierte lokale Moonraker-MJPEG-Kamera. Ist der Stream nicht verfügbar, zeigt der Tab einen Hinweis.
9. Wenn Rinkhals/Moonraker die gefixte Kopie bestätigt hat, zeigt **Druck starten** den bestätigten Dateinamen und den Drucker. **Druckstart bestätigen** sendet den Startauftrag. Bei Original-Firmware startest du am Gerät.

Die direkte Plattenübernahme setzt OrcaMCP mit identifizierbaren lokalen Instanzen voraus. Geprüfte OrcaMCP-Version unter Windows: **2.6.0.3-dev**. Für Standard-OrcaSlicer ist ein Build mit Python-Plugins und der [Pages-API](https://github.com/OrcaSlicer/OrcaSlicer/wiki/pages) nötig. Der manuelle Dateipfad ist dafür vorgesehen. Für 0.5.0 wurden die Plugin-Bridge, das Layout, die Dateireparatur und der Druckstart gegen Testendpunkte geprüft. Ein Orca-Lauf auf macOS und Linux steht aus.

Orca kann beim Aktivieren oder Verwenden nach Plugin-Berechtigungen fragen. Hintergrundarbeit dient der Plattenübernahme und dem Upload. Die direkte Plattenübernahme spricht mit der eigenen OrcaMCP-Instanz über Loopback. Der Drucker-Upload verwendet die im Tab eingegebene private LAN-Adresse und die erkannte lokale HTTP-Schnittstelle. Der Fixer fragt nur die ausgewählte Adresse ab. Für Anycubic LAN braucht der Drucker LAN-Modus und muss eine gültige Upload-URL und einen bestätigten Leerlauf melden. Fehlt der Status, speichere die korrigierte Datei lokal für USB. Die Signatur bleibt im Python-Prozess. Das Plugin nutzt keinen Cloud-Dienst für G-Code-Dateien.

## Firmware und Teststand

| Umgebung | Verhalten | Verifikation |
| --- | --- | --- |
| Rinkhals mit Moonraker | Basis-Fix und Rinkhals-Ergänzungen. LAN-Upload mit Rücklesen und Prüfsumme der gefixten Kopie. Separater Druckstart für den bestätigten Upload. | Erkennung am vorhandenen Kobra 3 Max. Upload-Regressionstest am simulierten Server. Der Vorgänger wurde bis zum realen Druckerspeicher geprüft. |
| Original-Firmware, Anycubic LAN | Basis-Fix. Bei vom Drucker gemeldeter Upload-URL kann die Datei separat zum Druckstart hochgeladen werden. | Protokoll und Moduswechsel am simulierten Server. Start am Drucker. Echter Stock-Hardwaretest noch ausstehend. |
| Drucker offline oder USB | Basis-Fix automatisch. Für die Offline-Reparatur kann der Modus explizit gewählt werden. G-Code speichern und per USB-Stick am Drucker öffnen. | Dateiverarbeitung und unveränderte Druckbefehle automatisiert geprüft. |

Der Tab zeigt Fortschritt beim Lesen und Prüfen großer Dateien, beim ZIP-Export, bei der Übergabe an Orca, bei der LAN-Übertragung und während der Druckerbestätigung. Bei Original-Firmware bestätigt die LAN-Antwort die Annahme. Der Dateieintrag lässt sich am Gerät kontrollieren.

[Offizielle USB-Unterstützung](https://wiki.anycubic.com/k3-max/anycubic_kobra_3_max_user_manual-en-v1.1_compressed.pdf) · [Anycubic-LAN-Protokoll](https://github.com/Nino6689/anycubic-lan/blob/main/docs/PROTOCOL.md)

## G-Code, Vorschau und ACE

- Der Prüfbericht listet die im Slice verbrauchten Filamente einzeln mit Werkzeugnummer, Material und Farbe. Die ACE-Vorlage verwendet dieselbe Liste. Druckbefehle und Originaldatei bleiben erhalten. Die Filamentliste und die ACE-Auswahl basieren auf dem Verbrauch beziehungsweise den Werkzeugen im G-Code. Bei lückenhaften Werkzeugnummern bleiben indexierte Profilwerte erhalten, damit etwa T4 weiterhin den richtigen Eintrag nutzt.
- Bei vorhandener Orca-Draufsicht kann das Plugin sie aus einem passenden .gcode.3mf-Paket übernehmen. Alternativ erzeugt es eine schematische Ansicht aus den G-Code-Objektumrissen.
- Für ACE kann der Tab Werkzeugnummern, Material und Druckfarben auslesen. Die tatsächlichen Spulenplätze und Spulenfarben stammen aus deiner Zuordnung. Wenn eine .acm-Datei erforderlich ist, verwende den ZIP-Export mit G-Code, .acm und .thumbs. Der direkte Upload überträgt G-Code allein.
- Bei Moonraker mit zusätzlicher Anmeldung oder abweichendem Port den Dateiexport und die Rinkhals-Oberfläche verwenden.

## Entwickeln und prüfen

Die installierbare Einzeldatei enthält das Python-Plugin und die HTML-Oberfläche. [plugin.py.in](plugin.py.in), [fixer.html](fixer.html), [fixer.css](fixer.css) und [localization.js](localization.js) sind die editierbaren Quellen.

    python build.py
    python test_plugin.py
    node test_ui.mjs

Der Python-Test nutzt lokale OrcaMCP-, Moonraker- und Anycubic-LAN-Testendpunkte. Er prüft Rücklesen, verweigerten Start vor dem Upload, den bestätigten Start und abweichende Dateiinhalte. Der JavaScript-Test prüft die tatsächlichen HTML-Elemente, die Filterlogik und den Sprachwechsel in allen sechs Sprachen und den Bedienablauf mit einer simulierten Orca-Bridge. Keiner der Tests sendet G-Code an einen echten Drucker.

## Orca Cloud Plugin Hub

Der [Orca Cloud Plugin Hub](https://cloud.orcaslicer.com/p/326d38356d10) ist die Veröffentlichungsseite des Plugins. Die universelle Upload-Datei für Version 0.5.4 erzeugst du mit `python build.py --hub-dir dist`. Die Schritte für Hub-Versionen stehen in [PLUGIN-HUB.md](PLUGIN-HUB.md).
