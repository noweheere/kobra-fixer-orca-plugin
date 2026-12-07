# Kobra-Fixer für Orca

Ein Orca-Plugin mit eigenem Tab für den **Anycubic Kobra 3 Max mit Original-Firmware oder Rinkhals**. Es zeigt Druckvorschau und Prüfbericht, repariert eine Kopie des G-Codes und kann sie über Moonraker oder Anycubic LAN in den Druckerspeicher übertragen. Der Upload startet und plant keinen Druck.

## Sprache umschalten

Öffne oben rechts **Sprache** und wähle Deutsch, Englisch, Ukrainisch, Polnisch, Französisch und Spanisch. Der Wechsel gilt sofort für Bedienung, Prüfberichte und Statusmeldungen. Die zuletzt gewählte Sprache wird lokal gespeichert. Beim ersten Start ist Deutsch ausgewählt.

## Integration

1. [kobra-fixer-orca.py](kobra-fixer-orca.py) als Datei herunterladen.
2. In Orca **Datei → Plugins → Install local plugin** öffnen. Je nach Version liegt die Option im Dropdown neben **Install plugin**.
3. Die Python-Datei wählen und **Kobra 3 Max Fixer Tab** aktivieren. Wenn der Tab unter den weiteren Plugin-Tabs liegt, den Überlauf öffnen.
4. Eine Platte mit dem Kobra-3-Max-Profil slicen. In **OrcaMCP** unter **Kobra-Fixer → Geslicte Platte aus Orca wählen** die aktuell ausgewählte Platte übernehmen. Dafür muss die lokale MCP-Schnittstelle der laufenden OrcaMCP-Instanz erreichbar sein.
5. In **Standard-OrcaSlicer** den G-Code normal exportieren und im Tab über **Oder vorhandenen G-Code öffnen** wählen. Optional kann der Prozess unter **Others → Slicing Pipeline Plugin** die Fähigkeit **Kobra-Export an Fixer übergeben** verwenden. Nach einem normalen Dateiexport übernimmt die Schaltfläche im Tab dann die zuletzt erfasste Kopie.
6. Prüfbericht ansehen und **Datei fixen** wählen. Der Tab übernimmt die Adresse aus dem aktiven Kobra-3-Max-Druckerprofil und prüft auf Moonraker oder Anycubic LAN. Falls im Profil keine passende Adresse hinterlegt ist, die private IPv4-Adresse manuell eintragen. Danach **In den Druckerspeicher hochladen** und **Upload bestätigen** wählen.

Die direkte Plattenübernahme setzt OrcaMCP mit identifizierbaren lokalen Instanzen voraus. Geprüfte OrcaMCP-Version unter Windows: **2.6.0.3-dev**. Für Standard-OrcaSlicer ist ein Build mit Python-Plugins und der [Pages-API](https://github.com/OrcaSlicer/OrcaSlicer/wiki/pages) nötig. Der manuelle Dateipfad ist dafür vorgesehen. macOS und Linux wurden für diesen Stand nicht end-to-end geprüft.

Orca kann beim Aktivieren oder Verwenden nach Plugin-Berechtigungen fragen. Hintergrundarbeit dient der Plattenübernahme und dem Upload. Die direkte Plattenübernahme spricht mit der eigenen OrcaMCP-Instanz über Loopback. Der Drucker-Upload verwendet die im Tab eingegebene private LAN-Adresse und die erkannte lokale HTTP-Schnittstelle. Der Fixer fragt nur die ausgewählte Adresse ab. Für Anycubic LAN braucht der Drucker LAN-Modus und muss selbst eine gültige Upload-URL melden. Die Signatur bleibt im Python-Prozess. Das Plugin nutzt keinen Cloud-Dienst für G-Code-Dateien.

## Firmware und Teststand

| Umgebung | Verhalten | Verifikation für 0.3.0 |
| --- | --- | --- |
| Rinkhals mit Moonraker | Basis-Fix und Rinkhals-Ergänzungen. LAN-Upload mit Rückprüfung von Dateiname und Größe. | Erkennung am vorhandenen Kobra 3 Max. Upload-Regressionstest am simulierten Server. Der Vorgänger wurde bis zum realen Druckerspeicher geprüft. |
| Original-Firmware, Anycubic LAN | Basis-Fix. Bei vom Drucker gemeldeter Upload-URL kann die Datei separat zum Druckstart hochgeladen werden. | Protokoll und Moduswechsel am simulierten Server. Echter Stock-Hardwaretest noch ausstehend. |
| Drucker offline oder USB | Basis-Fix automatisch. Für die Offline-Reparatur kann der Modus explizit gewählt werden. G-Code speichern und per USB-Stick am Drucker öffnen. | Dateiverarbeitung und unveränderte Druckbefehle automatisiert geprüft. |

Der Tab zeigt Fortschritt beim Lesen und Prüfen großer Dateien, beim ZIP-Export, bei der Übergabe an Orca, bei der LAN-Übertragung und während der Druckerbestätigung. Bei Original-Firmware bestätigt die LAN-Antwort die Annahme. Der Dateieintrag lässt sich am Gerät kontrollieren.

[Offizielle USB-Unterstützung](https://wiki.anycubic.com/k3-max/anycubic_kobra_3_max_user_manual-en-v1.1_compressed.pdf) · [Anycubic-LAN-Protokoll](https://github.com/Nino6689/anycubic-lan/blob/main/docs/PROTOCOL.md)

## G-Code, Vorschau und ACE

- Der Prüfbericht unterscheidet inkompatible Kommentarzeilen von Rinkhals-Ergänzungen. Druckbefehle und die zuvor exportierte Originaldatei werden nicht bearbeitet.
- Bei vorhandener Orca-Draufsicht kann das Plugin sie aus einem passenden .gcode.3mf-Paket übernehmen. Alternativ erzeugt es eine schematische Ansicht aus den G-Code-Objektumrissen.
- Für ACE kann der Tab Werkzeugnummern, Material und Druckfarben auslesen. Die tatsächlichen Spulenplätze und Spulenfarben stammen aus deiner Zuordnung. Wenn eine .acm-Datei erforderlich ist, verwende den ZIP-Export mit G-Code, .acm und .thumbs. Der direkte Upload überträgt G-Code allein.
- Bei Moonraker mit zusätzlicher Anmeldung oder abweichendem Port den Dateiexport und die Rinkhals-Oberfläche verwenden.

## Entwickeln und prüfen

Die installierbare Einzeldatei enthält das Python-Plugin und die HTML-Oberfläche. [plugin.py.in](plugin.py.in), [fixer.html](fixer.html) und [fixer.css](fixer.css) und [localization.js](localization.js) sind die editierbaren Quellen.

    python build.py
    python test_plugin.py
    node test_ui.mjs

Der Python-Test nutzt lokale OrcaMCP-, Moonraker- und Anycubic-LAN-Testendpunkte. Der JavaScript-Test prüft die tatsächlichen HTML-Elemente, die Filterlogik und den Sprachwechsel in allen sechs Sprachen und den Bedienablauf mit einer simulierten Orca-Bridge. Keiner der Tests sendet G-Code an einen echten Drucker.

## Orca Cloud Plugin Hub

Der [Orca Cloud Plugin Hub](https://cloud.orcaslicer.com/p/326d38356d10) bietet die Windows-x64-Version an. Die Schritte für spätere Releases stehen in [PLUGIN-HUB.md](PLUGIN-HUB.md).
