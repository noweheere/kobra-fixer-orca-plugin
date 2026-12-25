# Änderungen am Kobra-Fixer für Orca

## 1.3.1

- **Kamera direkt über der Steuerung:** Die Live-Druckerkamera sitzt jetzt direkt oberhalb des Steuerungs-Panels (*Bewegen, Vorheizen & Kalibrieren*), damit das Kamerabild beim Verfahren und Kalibrieren immer im Blick bleibt.

## 1.3.0

- **Neues Steuerungs-Panel rechts unter „Drucker & Live-Status“ (Rinkhals / Moonraker):**
  - **Bewegen (Jog & Referenzfahrt):** Steuerkreuz (`X−/X+`, `Y+/Y−`, `Z+/Z−`, `⌂` Home Alle), wählbare Schrittweite (`0,1` / `1` / `10` / `50 mm`), `XY-Referenz` (`G28 X Y`), `Z-Referenz` (`G28 Z`) und `⏻ Motoren aus` (`M84`).
  - **Vorheizen & Abkühlen:** Schnell-Presets für **PLA (210/60 °C)**, **PETG (240/80 °C)**, **ABS (260/100 °C)** und **Abkühlen (`TURN_OFF_HEATERS`)** sowie frei wählbare Zieltemperaturen für Düse (`0–300 °C`) und Heizbett (`0–120 °C`).
  - **Kalibrieren (Kobra 3 Max Rinkhals-Makros):** **Bett-Leveling (Mesh)**, **Resonanz-Test (Input Shaper)**, **Düse abwischen (`WIPE_NOZZLE`)**, **PID Düse (240 °C)** und **PID Bett (80 °C)** – alle langen Kalibrierungen mit Sicherheitsabfrage, und die gesamte Steuerung wird bei aktivem Druck automatisch gesperrt.

## 1.2.2

- **Kein minutenlanges Hängen mehr bei „Warte auf die Antwort des Druckers …“ (Rinkhals / Moonraker):**
  - **Skippt das langsame `mmu_ace_metadata.py`-Umschreiben am Drucker:** Im Rinkhals-/Moonraker-Modus setzt Kobra-Fixer jetzt direkt `; processed by MmuAcePatcher` an den Dateianfang, sobald `; referenced_tools = …` bereits vom Fixer eingetragen wurde. Dadurch schreibt Rinkhals' 1-Kern-Drucker-CPU riesige 200–600-MB-Dateien nach dem Upload nicht mehr 5+ Minuten lang komplett um (bisher Timeouts + Endlos-Retries + Blockade des Folge-Uploads) und antwortet nach wenigen Sekunden.
  - **Längeres Antwort-Timeout (`600 s`) & Statusmeldung:** Falls Moonraker noch eine ältere Datei indiziert, zeigt der Fortschritt nach 6 Sekunden transparent *„Drucker verarbeitet Datei (Moonraker Metadata) …“* statt still zu warten.

## 1.2.1

- **Massives Performance-Upgrade für große Projekte (200–600 MB pro Platte) beim Übernehmen & „Alle Platten fixen“:**
  - **Synchroner 4-MB-Chunk-Scanner in `inspect()` (bis zu 30–50× schneller):** Ersetzt die langsame zeilenweise `async generator`-Schleife (bisher ~20 Millionen Promises bei 580-MB-Platten) durch eine direkte Byte-Schleife pro 4-MB-Block mit Fast-Path für `G`-Bewegungszeilen — prüft riesige Mehrfarb-Platten in wenigen Sekunden statt Minuten, ohne dass die UI hängt.
  - **8× größere Bridge-Chunks (`4 MB` statt `512 KB`):** Reduziert die Anzahl der IPC-Roundtrips zwischen Orca und Plugin-Tab beim Laden, Fixen, Speichern und Upload-Staging (z. B. von `1.135` auf `145` Chunks bei 580 MB), während der Netzwerk-Stream zum Drucker weiter flüssige `512-KB`-Pakete sendet.
  - **Live-Fortschritt bei „Alle Platten fixen“:** Zeigt pro Platte direkt `Wird geladen (X %) …` und `Wird geprüft (X %) …` an, damit große Platten jederzeit transparent laufen.

## 1.2.0

- **Turbo- & Stabilitäts-Upgrade für Mehrfach-Uploads am Kobra 3 Max (Rinkhals / Moonraker):**
  - **Direkt-Upload auf Moonraker Port `7125` (ohne nginx-Proxy-Puffer):** Umgeht den nginx-Request-Puffer auf Port `80` (spart doppeltes Schreiben und verhindert Proxy-Timeouts bei großen 200–500-MB-Dateien).
  - **Blitzschnelle Range-Verifizierung ab `1 MB` (statt `16 MB`) + Retry:** Prüft Dateien ab 1 MB in `< 0,2 s` per 3-Slice-HTTP-`Range` (Anfang/Mitte/Ende + `; referenced_tools`, `192 KB` statt komplettem Full-Download) mit automatischem Retry, damit große Dateien nicht unnötig komplett zurückgeladen werden.
  - **RAM- & `metadata.py`-Schutz auf 1-Kern-/217-MB-Druckern:** Wartet nach großen Uploads (`>= 15 MB`) kurz über `/machine/proc_stats`, bis wieder genügend freies RAM (`>= 45 MB`) verfügbar ist, damit sich im Batch keine `metadata.py`-/`MmuAcePatcher`-Prozesse überlagern und den Drucker zum Absturz bringen.
  - **Speicherplatz-Prüfung vor dem Upload & `Connection: close`:** Prüft freien eMMC-Speicher vorab (inkl. `32 MB` Sicherheitsreserve), setzt `Connection: close` gegen hängende Sockets und hebt das Upload-Timeout auf `300 s`.

## 1.1.9

- **Systematische Härtung für Standard-OrcaSlicer ohne MCP.**
  - **Kein 15-Sekunden-Warten mehr beim Klick auf Plattenübernahme:** `current_mcp()` nutzt jetzt ein kurzes Loopback-Timeout (`0,25 s`, Ports `13618–13622`), sodass Standard-OrcaSlicer ohne MCP blitzschnell auf den Temp-Import wechselt.
  - **Kein Abbruch bei blockiertem `127.0.0.1`:** Wenn ein Standard-OrcaSlicer-Nutzer den lokalen MCP-Loopback nicht freigegeben hat, fällt das Plugin nahtlos auf den Temp-Import (`orcaslicer_model`) zurück statt abzubrechen.
  - **Begrenzter, schneller Temp-Scan:** Prüft maximal die 8 neuesten Session-Ordner (eigene `#{PID}#`-Session zuerst) und bricht beim ersten Treffer sofort ab.

## 1.1.8

- **Fix für `fs_read`-Berechtigungs-Popups im Standard-OrcaSlicer.** Deklariert den `orcaslicer_model`-Lesezugriff jetzt korrekt als rekursiven Tree-Grant (`orcaslicer_model/*`), sodass OrcaSlicer beim Start genau **einmal** fragt statt für jeden Unterordner einzeln. Zusätzlich prüft der Temp-Scanner jetzt zuerst den eigenen laufenden `#{PID}#`-Session-Ordner (neueste zuerst) und fasst keine alten Sitzungsordner mehr an.

## 1.1.7

- **Direkte Plattenübernahme jetzt auch im normalen Standard-OrcaSlicer (ohne OrcaMCP!).** Sowohl **Geslicte Platte aus Orca wählen** als auch **Alle geslicten Platten übernehmen** funktionieren jetzt out-of-the-box für alle Standard-OrcaSlicer-Nutzer (Windows, macOS, Linux): Wenn kein lokaler MCP-Server läuft, liest das Plugin die geslicten Platten des eigenen OrcaSlicer-Prozesses (`orcaslicer_model`) direkt aus Orcas Temp-Ordner (mit einmaliger `fs_read`-Berechtigung beim Start) – inklusive automatischer Objektnamen-Erkennung statt `Untitled-Platte-…`.

## 1.1.6

- **Kein Tab-Absturz mehr beim Mehrplatten-Import großer Projekte (800 MB+ / 500 MB pro Platte).** *Alle geslicten Platten übernehmen* lädt jetzt nur noch die erste Platte direkt in den WebView-Speicher (`preloadPackage` lazy) statt alle Platten gleichzeitig zu puffern; weitere Platten werden gezielt bei Auswahl im Dropdown oder nacheinander bei *Alle Platten fixen* geladen.
- **Begrenzter Platten-Cache (`128 MB`) & schnelles Base64-Decoding.** `cachePackage` verdrängt ältere Platten automatisch aus dem RAM-Cache und speichert riesige Einzelplatten (`> 128 MB`) nicht dauerhaft im Browser-Speicher. `fromBridge` dekodiert Chunks über eine direkte Byte-Schleife (`base64ToBytes`) ohne Millionen Einzel-Callbacks und ohne tausende `Blob`-Wrapper.

## 1.1.5

- **Dateigröße spielt keine Rolle mehr (auch für riesige Projekte > 300 MB / 1 GB+).** Die künstliche 45-MB-Sperre im 3D G-Code Viewer wurde entfernt – jede Datei lädt jetzt direkt automatisch im Streaming-Parser. Für extrem große Modelle ergänzt `compactModelByLayer` nun auch eine saubere Ganz-Schicht-Ausdünnung, das Einzeldatei-Limit steigt auf 32 GB (ohne Summen-Deckel über alle Platten, bis 256 Platten), und die Export-/Upload-Timeouts wurden großzügig erweitert.
- **Dynamische Berechtigungen & sauberes Verhalten bei wechselnder Drucker-IP.** Keine feste IP im Plugin: Beim Start meldet das Plugin dynamisch `127.0.0.1` (Orca-MCP), `239.255.255.250` (SSDP) sowie die eigenen Kobra-3-Max-Profile (jetzt inkl. Port `:7125`) und die zuletzt bestätigte Drucker-IP an. Hat der Drucker eine andere IP, wird ein `PermissionError` nicht mehr verschluckt (kein Mehrfach-Popup über Ports 80/7125/18910 mehr, sondern klare Meldung in allen 6 Sprachen), und jede neu bestätigte IP wird automatisch für künftige Starts gemerkt.

## 1.1.4

- **Gleichmäßige Baum-Supports bis in die obersten Spitzen im 3D G-Code Viewer.** Statt bei vollem Support-Puffer die Schrittweite zu vergrößern (wodurch feine obere Baum-Support-Äste zu dünnen Linien zerfielen), nutzt der Viewer jetzt ein auf `360k` erweitertes Support-Budget mit gleichmäßiger Ganz-Schicht-Ausdünnung (`compactSupByLayer`) sowie Pfadlängen-Akkumulation für kleine kreisförmige Support-Spitzen – von Z = 0 bis Z = 160 mm+ durchgängig voll und rund.

## 1.1.3

- **Massive Deckel-, Boden- und Zwischenflächen im 3D G-Code Viewer vollständig sichtbar.** `;TYPE:Internal solid infill` (das OrcaSlicer bei 100-%-Füllung oder flachen Deckeln/Böden für massive Oberflächen nutzt) wird auch bei Großdateien (`> 35 MB`) nicht mehr übersprungen, sondern mit einem auf `550k` erhöhten Modell-Segment-Budget und dezenter Kontrast-Schattierung vollständig gerendert. Nur lockeres Innen-Infill (`Sparse`/`Internal infill`) wird bei Bedarf noch reduziert.

## 1.1.2

- **Vollständiges 3D-Rendering für hohe & große Druckdateien (kein Abschneiden mehr).** Der 3D G-Code Viewer trennt Modell- (`450k`) und Support-Budget (`220k`) jetzt sauber voneinander, blendet bei Großdateien verdecktes Innen-Infill zugunsten gestochen scharfer Außenkonturen aus und nutzt dynamische In-Place-Polyline-Kompaktierung (`A→B + B→C ⇒ A→C`). Selbst 107-MB-Dateien mit 1.333+ Schichten und Millionen Support-Bewegungen werden dadurch lückenlos bis zur vollen Z-Höhe dargestellt.
- **Intelligente Umbenennung von `Untitled-Platte-…`-Importen.** Beim Import aus Orca (Einzelplatte, Mehrplatten-Projekt und `.gcode.3mf`/`.gcode`-Dateien) erkennt der Fixer generische `Untitled-Platte-`/`Unbenannt-Platte-`-Namen automatisch und ersetzt diesen Teil durch den Namen des größten Objekts auf der jeweiligen Platte (über das 3D-Volumen aus Orca-MCP bzw. G-Code-Objektaktivität, ohne `wipe_tower`) – so landen eindeutige Dateinamen statt immer neuer `Untitled-Platte-…`-Dateien auf dem Drucker.

## 1.1.1

- **Checkbox „Supports anzeigen“ im 3D G-Code Viewer.** Der 3D-Parser trennt Support-Bahnen (`;TYPE:Support`, `;TYPE:Support interface` usw.) jetzt in einen eigenen WebGL-/2D-Puffer mit gut erkennbarer Support-Färbung. Über die Checkbox **Supports anzeigen** lassen sich Stützstrukturen verzögerungsfrei (ohne erneutes Parsen) ein- und ausblenden – inklusive Schicht-Slider-Unterstützung und vollständiger 6-Sprachen-Übersetzung.

## 1.1.0

- **Integrierter interaktiver 3D G-Code Viewer.** Direkt im Vorschaubereich neben dem Prüfergebnis rendert der Fixer jetzt den geladenen G-Code als echtes, interaktives 3D-Modell (WebGL 1.0 + Canvas-2D-Fallback, komplett offline ohne externe Abhängigkeiten):
  - **420 × 420 mm Kobra-3-Max-Druckbett** mit Raster und X-/Y-Achsen.
  - **Echte Mehrfarb-Darstellung** anhand der im G-Code definierten Filamentfarben (`T0`–`T7`) inkl. Tiefenschattierung und Unterstützung für `G0`/`G1` sowie Bögen (`G2`/`G3`).
  - **Interaktive Steuerung:** Ziehen zum Drehen (Orbit), Rechtsklick/Shift zum Verschieben (Pan), Mausrad/+/- zum Zoomen, Kamera-Presets (**3D**, **Oben**, **Vorne**, **Zurücksetzen**) sowie **Vergrößern (`⤢`)** auf volle Breite.
  - **Schicht-Slider & Play-Animation:** Stufenlos durch alle Schichten fahren (`Schicht X / Y · Z mm`) inkl. Hervorhebung der aktiven obersten Schicht und Play/Pause-Animation.
  - **Großdatei-Schutz:** Dateien bis 45 MB laden automatisch im Streaming-Parser; noch größere Multi-Color-Dateien lassen sich mit einem Klick (*3D-Vorschau laden*) adaptiv dezimiert und flüssig anzeigen. Über den Tab **Vorschaubilder** bleiben die eingebetteten PNG-Thumbnails jederzeit erreichbar.

## 1.0.4

- **Klarerer Reparaturmodus ohne „Automatisch“.** Der unnötige Eintrag *„Automatisch“* im Dropdown **Reparaturmodus** wurde entfernt – zur Auswahl stehen jetzt direkt **Original-Firmware** und **Rinkhals / Moonraker**. Die Druckererkennung schaltet die Auswahl automatisch auf die erkannte Firmware um; eine manuelle Umstellung bleibt für diesen Drucker erhalten und wird beim Wechsel auf einen anderen Drucker wieder automatisch angepasst.

## 1.0.3

- **Internationale Icons in der Kopfzeile oben rechts.** Die Textbeschriftungen für *Ansichtsgröße*, *Design*, *Sprache* und *Hilfe* wurden durch sofort erkennbare Standard-Icons ersetzt (Lupe für Zoom, Kontrast-Kreis für Hell/Dunkel, Globus für Sprache und Fragezeichen-Kreis für Hilfe) – inklusive voll übersetzter Tooltips (`title` & `aria-label`) in allen 6 Sprachen.

## 1.0.2

- **Ausführliches „Hilfe“-Dropdown in der Kopfzeile.** Neben *Ansichtsgröße*, *Design* und *Sprache* gibt es jetzt ein kompaktes **Hilfe**-Menü mit Kurzbeschreibung, 3-Schritte-Anleitung (Laden, Prüfen & Fixen, Hochladen & Starten inkl. Moonraker-/Anycubic-LAN-Hinweis), Live-Status-/LAN-Tipps und Über-Hinweis – vollständig in allen 6 Sprachen (Hell- & Dunkelmodus) und per Klick außen oder `Esc` schließbar.

## 1.0.1

- **Aufgeräumter Drucker-Kopfbereich.** Der rechte Bereich heißt jetzt passend **„Drucker & Live-Status“** (in allen 6 Sprachen) und startet ohne den veralteten dreizeiligen Einleitungstext direkt mit Druckeradresse, Live-Status, Kamera und Upload-Steuerung.

## 1.0.0 – Finally Works Great, Looks Great!

- **Meilenstein-Release 1.0.0.** Alle Kernfunktionen, LAN-Erkennung, Upload-Stabilität, Live-Telemetrie und das komplette Oberflächendesign sind ausgereift und auf dem echten Anycubic Kobra 3 Max (inkl. 250-MB-Mehrfarb- und Mehrplatten-Projekten) verifiziert:
  - **Zuverlässiger Mehrfarb- & ACE-Fix** (1–8 Werkzeuge, exakte Filament-Verbrauchs-Kompaktierung, `CONFIG_BLOCK`-Synchronisierung, Objekt-Draufsicht und Rinkhals-Metadaten).
  - **Mehrplatten-Vorladen & „Alle nacheinander hochladen“** mit sekundenschneller `HEAD` + HTTP-`Range`-Empfangsbestätigung für große Dateien.
  - **Gepimptes Live-Druckerstatus-Dashboard** mit Düsen-/Heizbett-Temperaturen, Heizleistung, Lüfter, Z-Höhe, Tempo/Fluss, aktivem Druckauftrag (Schicht, Laufzeit, Restzeit/ETA, Objekt, Filament) und **8-Slot ACE-Pro-Anzeige**.
  - **Permission-freundliche SSDP-LAN-Suche** (`239.255.255.250:1900`), native Orca-Profil-Erkennung und automatischer **Moonraker-Port-Fallback (`80` → `7125`)**.
  - **Kamera-System & Rinkhals-Animationen:** Adaptiver Doppelpuffer-Kamerastream, Vogelperspektiven-Platzhalterbild (Kobra 3 Max druckt unser Logo), wachsende Rinkhals-Schlangen-Ladebalken und kringelnde Ouroboros-Schlange als Lade-Spinner.
  - **Modernes UI:** Hell- & Dunkelmodus (inkl. System), 90–150 % Skalierung, Kobra-Tab-Icon/Favicon, Erklärungs-Tooltips auf ausgegrauten Buttons und vollständige **6-Sprachen-Unterstützung** (DE, EN, UK, PL, FR, ES).

## 0.5.21

- **Gepimpter Live-Druckerstatus (Temperaturen, Live-Druck & ACE Pro).** *Druckerstatus prüfen* liefert jetzt eine kompakte Live-Statuskarte mit farbigem Zustands-Badge (`Bereit`, `Druckt`, `Pausiert`, `Fertig`, `Fehler`), **Düsen- und Heizbett-Temperaturen** (Ist/Ziel, Heizleistung %, Düsengröße), **Lüfter / Z-Höhe / Tempo / Fluss**, **aktivem Druckauftrag** (Dateiname, aktuelles Objekt, Farbpunkte, **wachsende Rinkhals-Schlange für den Druckfortschritt**, Schicht `X / Y`, Laufzeit, geschätzte Restzeit inkl. Uhrzeit `Fertig ca. HH:MM`, verbrauchtes Filament) sowie **ACE-Pro-Slot-Übersicht** (bis zu 8 Slots mit Farben, Material und aktivem Werkzeug) – vollständig in allen 6 Sprachen (Hell- & Dunkelmodus).
- **Automatischer Moonraker-Port-Fallback (`80` → `7125`).** Hängt der nginx-Proxy auf Port `80` (z. B. bei Kamera-Last unter Rinkhals), weicht der Fixer automatisch direkt auf Moonraker Port `7125` aus – Status, Telemetrie, Upload, Verifizierung und Druckstart bleiben weiter zuverlässig nutzbar.

## 0.5.20

- **Kamera-Platzhalterbild immer sichtbar, solange kein Livebild läuft.** Der Bereich **Druckerkamera** bleibt jetzt auch bei Original-Firmware, ohne konfigurierte Webcam, im Leerlauf oder während eines pausierten Uploads geöffnet und zeigt das Vogelperspektiven-Bild des Kobra 3 Max beim Drucken des Kobra-Fixer-Logos (mit *„Kein Livebild“*- bzw. *„Kamera offline“*-Badge in allen 6 Sprachen), bis ein Live-Stream von Moonraker übernimmt.

## 0.5.19

- **Saubere Trennung des Read-Only-Export-Snapshots (`KobraExport`).** Der optionale Export-Snapshot in den privaten Plugin-Speicher wurde aus `KobraExport.execute` in eine klar abgegrenzte Hilfsfunktion ausgelagert (`ctx.gcode_path` wird ausschließlich lesend geöffnet und niemals verändert), um Fehlalarme in der automatischen OrcaCloud-Sicherheitsprüfung (`GcodeModify`) zu vermeiden.

## 0.5.18

- **Kringelnde Schlange (Ouroboros) als Ladeanimation.** Die runde Ladeanimation (besonders prominent in der Druckerkamera sowie an aktiven Statusmeldungen) zeigt jetzt eine Kobra-/Rinkhals-Schlange mit Schuppenmuster, Augen und gespaltener Zunge, die im Kreis ihrem eigenen Schwanz hinterher kringelt – abgestimmt für Hell- und Dunkelmodus.
- **Vogelperspektiven-Platzhalter für Offline-Kamera.** Wenn die Druckerkamera gerade keine Frames liefert, erscheint statt der bloßen Fehlermeldung jetzt ein eingebettetes Vogelperspektiven-Bild des Kobra 3 Max beim Drucken des Kobra-Fixer-Logos mit dezentem *„Kamera offline“*-Badge und dem Button **Kamera neu laden** (alle 6 Sprachen).

## 0.5.17

- **Rinkhals-inspirierte, wachsende Schlangen-Ladebalken (Hell- & Dunkelmodus).** Alle Fortschrittsbalken (Orca-Übernahme, Dateiprüfung, ZIP-Erstellung und Drucker-Upload) zeigen jetzt eine wachsende Kobra-/Rinkhals-Schlange mit beweglichem Schuppenmuster, wedelndem Schwanz, Schlangenkopf mit Augen und züngelnder gespaltener Zunge, die entlang der Spur Punkte „auffrisst“ und von `0 %` bis `100 %` wächst (bei `100 %` leuchtet sie im klassischen Rinkhals-Erfolgsgrün; bei unbestimmtem Fortschritt wächst und schlängelt sie sich über den Balken). Unterstützt Hell- und Dunkelmodus sowie `prefers-reduced-motion`.

## 0.5.16

- **Kein endloses „Kamera wird neu verbunden …“-Hängen mehr.** Behebt das dauerhafte Drehen der Kamera-Ladeanimation, wenn der Kameraserver am Drucker (`mjpg-streamer`) gerade keine Frames liefert (z. B. während eines Drucks):
  - Hängende Snapshot- und Stream-Anfragen werden bei Timeout sofort sauber abgebrochen (kein Offenlassen von HTTP-Verbindungen Richtung Drucker).
  - Auch der MJPEG-Fallback hat jetzt ein Verbindungs-Timeout (`6 s`), statt minutenlang ohne Rückmeldung zu hängen.
  - Wenn die Druckerkamera aktuell nicht antwortet, stoppt der Spinner sauber, zeigt eine klare Meldung plus einen Button **Kamera neu laden** (in allen 6 Sprachen) und prüft alle `15 s` still im Hintergrund, ob wieder Bilder kommen.
  - Schonenderes adaptives Snapshot-Intervall (`350–1500 ms` je nach Ladezeit), damit `mjpg-streamer` am Kobra 3 Max während laufender Drucke nicht überlastet wird.

## 0.5.15

- **LAN-Suche ohne einzelne IP-Berechtigungsabfragen.** *Im LAN suchen* nutzt jetzt einen einzigen SSDP-Multicast-Suchaufruf (`239.255.255.250:1900`, `ST: ac:3dprinter:fdm` mit Fallback auf `ssdp:all`) statt 254 einzelne IP-Adressen im Subnetz abzufragen. Kobra-3-Max-Drucker (`modelId 20026`) antworten in wenigen Millisekunden direkt auf diesen einen Aufruf – keine Berechtigungs-Flut mehr pro IP-Adresse.
- **Native Orca-Profil-Erkennung & einmalige Rechte-Anmeldung.** Gespeicherte Kobra-3-Max-Profile werden jetzt direkt über Orcas native `preset_bundle().printers`-API gelesen (auch wenn ein anderer Drucker aktiv ist) und `239.255.255.250` sowie bekannte Drucker-IPs sauber über `orca.request_permissions()` angemeldet. Zuletzt bestätigte Kobra-3-Max-Adressen werden zusätzlich im Plugin-Speicher gemerkt.

## 0.5.14

- **Kobra-Icon als Tab-Icon & Favicon.** Das Plugin-Icon wird jetzt über Orcas `get_icon()` direkt im Orca-Tab, als `<link rel="icon">` Favicon und dezent neben dem Titel im Tab angezeigt.
- **Kobra 3 Max immer automatisch finden (auch bei anderem aktiven Drucker in Orca).** Der Fixer durchsucht jetzt alle gespeicherten Kobra-3-Max-Profile in Orca (inkl. vererbter Profile), zeigt bei mehreren Kobra-3-Max-Druckern eine Auswahlbox (**Gefundene Drucker**) an und bietet zusätzlich eine schnelle **LAN-Druckersuche** (*Im LAN suchen* – automatisch beim Start, falls kein Profil hinterlegt ist, sowie jederzeit manuell).

## 0.5.13

- **Schnelle, zuverlässige Empfangs-Verifizierung & reibungsloser Batch-Upload.** Behebt das Haken und Abbrechen nach dem Upload der ersten Platte bei *„Alle nacheinander hochladen“* (insbesondere bei großen 100–300-MB-Dateien):
  - Kein Zwang mehr auf `/server/files/metadata` (das bei großen Dateien auf dem Kobra 3 Max häufig `404 Metadata not available` liefert) – sowohl beim Upload-Check als auch bei **Druck starten** wird zuerst `HEAD /server/files/gcodes/…` geprüft.
  - Immer frische HTTP-Verbindungen statt Wiederverwendung der geschlossenen `POST`-Verbindung.
  - Dateien > 16 MiB werden über HTTP-`Range` (`206 Partial Content`) an Anfang, Mitte und Ende inklusive `; referenced_tools` und exakter Byte-Größe in unter 0,3 Sekunden geprüft, statt hunderte Megabyte über WLAN komplett zurückzuladen.
  - Die Live-Kamera pausiert automatisch während einer laufenden Dateiübertragung (100 % WLAN-Bandbreite für den Upload) und läuft direkt danach weiter.

## 0.5.12

- **Adaptiver Doppelpuffer-Kamerastream (wie Mainsail/Fluidd).** Moonraker liefert für `mjpegstreamer-adaptive` neben `stream_url` auch `snapshot_url`. Der Fixer nutzt jetzt bevorzugt `snapshot_url` mit zwei nahtlos wechselnden Bildpuffern (nächster Frame wird unsichtbar dekodiert, bevor umgeschaltet wird) – kein schwarzes Bild, kein Flackern, kein 30-Mbit/s-MJPEG-Stau im WebView2 und automatischer Fallback auf `stream_url`, falls ein Drucker nur `stream_url` anbietet.

## 0.5.11

- **Stabiler, unterbrechungsfreier Kamerastream.** Das automatische 15-Sekunden- und Fokus-Polling des Druckerstatus wurde entfernt – der Drucker wird beim Öffnen des Tabs einmal geprüft (und jederzeit manuell über **Druckerstatus prüfen** sowie automatisch direkt vor jedem Upload/Druckstart). Dadurch entstehen keine regelmäßigen Abfragen mehr, die den laufenden MJPEG-Stream unterbrechen können.
- **Stream-Schutz & automatischer Reconnect.** Das Moonraker-Abfrage-Timeout wurde auf `4 s` erhöht, eine bekannte Kamera-URL bleibt bei kurzzeitigen Status-Abfrage-Hängern erhalten, und bei einem MJPEG-Verbindungsabbruch verbindet sich der Stream automatisch mit Cache-Busting neu, ohne das letzte Bild auszublenden.

## 0.5.10

- **Verbesserte Ladeanimationen in Hell- und Dunkelmodus.** Neu gestaltete, animierte Fortschrittsbalken mit flüssigem Glanz-/Lauf-Effekt (auch bei unbestimmtem Fortschritt) sowie animierte Lade-Kringel direkt an allen aktiven Statusmeldungen (`data-busy`).
- **Grund für ausgegraute Buttons.** Jeder deaktivierte Button zeigt beim Überfahren oder Anklicken sofort in einem kontraststarken Tooltip (Hell- und Dunkelmodus, alle 6 Sprachen) den genauen Grund an – z. B. *„Zuerst ‚Datei fixen‘ ausführen.“*, *„Drucker beschäftigt. Upload gesperrt.“* oder *„Alle gefixten Platten wurden bereits hochgeladen.“*.

## 0.5.9

- **Vollständige 6-Sprachen-Übersetzung (Drucker-Abschnitt).** Der Hinweistext unter *„An den Drucker senden“* wird nun in allen sechs Sprachen (DE, EN, UK, PL, FR, ES) vollständig übersetzt.

## 0.5.8

- **Dauerhafter Kamerastream.** Die Moonraker-Druckerkamera läuft nun dauerhaft, sobald der Drucker verbunden ist – nicht mehr nur während eines laufenden Drucks. Beim Tab-Wechsel oder Einklappen wird der Stream ressourcenschonend pausiert und danach automatisch fortgesetzt.
- **Modernisierte, besser lesbare Oberfläche.** Überarbeitetes Kartendesign mit klaren Trennlinien, strukturierten Status-Boxen, kompakten Filament-Chips, abgesetzten Plattenkarten und hervorgehobenen Bestätigungsbannern.
- **Auswählbarer Dark Mode.** Neuer Design-Schalter in der Kopfzeile (`System`, `Hell`, `Dunkel`) mit dauerhafter Speicherung in Orca und im Browser sowie vollständiger Übersetzung in allen sechs Sprachen.

## 0.5.7

- **Alle Platten direkt vorladen.** Beim Klick auf **Alle geslicten Platten übernehmen** (und beim Öffnen mehrplattiger `.gcode.3mf`-Pakete) lädt und analysiert der Fixer alle Platten direkt nacheinander mit Fortschrittsanzeige vor. Der Wechsel über die Plattenauswahl und **Alle Platten fixen** erfolgen danach ohne Nachladen direkt aus dem Speicher.
- **Neuer Button „Alle nacheinander hochladen“.** Unterhalb der Plattenliste lassen sich alle gefixten (noch nicht hochgeladenen) Platten nach einmaliger Bestätigung automatisch nacheinander an den Drucker übertragen – inklusive Fortschritt pro Platte, Statusprüfung vor jedem Upload und ohne automatischen Druckstart. Alle neuen Texte stehen in allen sechs Sprachen zur Verfügung.

## 0.5.6

- **Kein stilles Laden veralteter Exporte nach Plugin-Updates.** Wenn OrcaMCP den lokalen Zugriff (`127.0.0.1`) beim ersten Aufruf nach einem Update blockiert (`PermissionError`), meldet der Fixer jetzt sofort eine klare Meldung in allen sechs Sprachen, statt still auf einen älteren Cache in `recent.json` zurückzufallen.
- **Robusteres OrcaMCP-Timeout & saubere Trennung.** Das lokale OrcaMCP-Timeout wurde auf `1,5 s` erhöht, und der `recent`-Fallback akzeptiert nur noch echte Datei-Exporte aus Standard-OrcaSlicer (`source: "file"`), keine veralteten MCP-Exporte.

## 0.5.5

- **Automatische Filament-Slot-Kompaktierung und Werkzeug-Remapping (Original-Firmware & Rinkhals).** Wenn im Slicer mehr Filamente synchronisiert sind als im Druck verwendet werden (z. B. 8 ACE-Slots geladen, aber nur 3 nicht aufeinanderfolgende Slots wie `T1`, `T3`, `T4` genutzt), kompaktiert der Fixer alle Per-Filament-Metadaten (`HEADER_BLOCK`, `CONFIG_BLOCK`, `extruder_colour`, `filament_colour`, `filament_type`, `filament_settings_id`, `filament_self_index`, Temperaturen, `flush_volumes_vector`, `flush_volumes_matrix` und Verbrauchswerte) auf genau die genutzten Slots und nummeriert die Werkzeugbefehle (`T<n>`, `MMU_CHANGE_TOOL`) lückenlos auf `T0..T(k-1)` um. Unbenutzte Slots (einschließlich inkompatibler Materialien wie TPU auf unbenutzten Plätzen) werden entfernt – so bleibt der **Drucken**-Button am Kobra-3-Max-Display aktiv.
- **Stock-Vorschaubild-Fix.** `230x110`-Vorschaubilder werden nun auch im Original-Firmware-Modus korrekt eingebettet.
- **Robuste Metadaten-Bereinigung & klarer Bericht.** Leere Einzelfelder brechen die Bereinigung nicht mehr ab, und der Prüfbericht zeigt umnummerierte Werkzeuge direkt an (z. B. `T1 → T0`) in allen sechs Sprachen.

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
