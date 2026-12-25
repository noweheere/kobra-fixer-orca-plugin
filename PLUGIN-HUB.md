# Veröffentlichung im Orca Cloud Plugin Hub

`python build.py --hub-dir dist` erzeugt neben der installierbaren [kobra-fixer-orca.py](kobra-fixer-orca.py) die Datei **dist/kobra_fixer_orca_any.py**. Beide Dateien sind bytegleich. `_any.py` ist Orcas Kennzeichnung für eine universelle Plugin-Datei. Sie deckt Windows, macOS und Linux ab, soweit der installierte Orca-Build Python-Plugins und die Pages-API anbietet.

## Update des bestehenden Eintrags

Im [bestehenden Shared-Plugin](https://cloud.orcaslicer.com/app/plugins/shared-plugins/3bcf304d-afad-40ba-9cbc-184f77d924aa) den Versionseditor öffnen und **1.3.1** mit **kobra_fixer_orca_any.py** hochladen. Für diese Version genügt die universelle Datei. Die minimale OrcaSlicer-Version ist 2.5.0 mit Python-Plugin-Unterstützung. Changelog, Beschreibung und Screenshots ergänzen, den Scan abwarten und anschließend im Hub die Version und Plattformkennzeichnung prüfen.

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

### Changelog 1.3.1

- **Kamera direkt über der Steuerung:** Positioniert die Druckerkamera oberhalb des Steuerungs-Panels (*Bewegen, Vorheizen & Kalibrieren*), damit das Livebild beim Verfahren und Kalibrieren direkt sichtbar ist.

### Changelog 1.3.0

- **Neues Drucker-Steuerungs-Panel (Rinkhals / Moonraker):** Bewegen (`X/Y/Z` mit `0,1 / 1 / 10 / 50 mm` Schrittweite, Home Alle, `XY-Referenz`, `Z-Referenz`, `Motoren aus`), Vorheizen (PLA / PETG / ABS / Abkühlen + eigene Düsen-/Betttemperatur) und Kalibrieren (Bett-Leveling Mesh, Resonanz-Test, Düse abwischen, PID Düse/Bett) mit Sicherheitsabfrage und automatischer Sperre während eines Drucks.

### Changelog 1.2.2

- **Kein minutenlanges Hängen mehr bei „Warte auf die Antwort des Druckers …“:** Setzt im Rinkhals-/Moonraker-Modus direkt `; processed by MmuAcePatcher` vor den Header (da `; referenced_tools` bereits vom Fixer eingetragen wird), sodass `mmu_ace_metadata.py` riesige 200–600-MB-Dateien nicht mehr 5+ Minuten lang auf der 1-Kern-Drucker-CPU umschreibt und Folge-Uploads blockiert. Zusätzlich `600 s` Antwort-Timeout und klare Statusanzeige bei laufender Moonraker-Metadata-Verarbeitung.

### Changelog 1.2.1

- **Performance-Boost für riesige Platten (200–600 MB) beim Übernehmen & „Alle Platten fixen“:** Synchroner 4-MB-Chunk-Scanner in `inspect()` ohne Millionen Einzel-Promises (bis zu 30–50× schneller), 8× größere Bridge-Chunks (`4 MB` statt `512 KB`) für deutlich weniger IPC-Roundtrips sowie Live-Prozentanzeige pro Platte beim Batch-Fix.

### Changelog 1.2.0

- **Turbo- & Stabilitäts-Upgrade für Mehrfach-Uploads am Kobra 3 Max:** Direkter Moonraker-Upload über Port `7125` (umgeht nginx-Buffering auf Port `80`), blitzschnelle 3-Slice-Range-Verifizierung schon ab `1 MB` mit Retry (kein langsamer Full-Download mehr), RAM-Cooldown über `/machine/proc_stats` nach großen Dateien gegen überlappende `metadata.py`-Prozesse auf dem 1-Kern-/217-MB-Drucker, Speicherplatz-Check vorab und `Connection: close`.

### Changelog 1.1.9

- **Systematische Härtung für Standard-OrcaSlicer (ohne MCP):** schnelles `0,25 s`-Loopback-Timeout statt 15-Sekunden-Hänger, nahtloser Fallback auf `orcaslicer_model` auch wenn `127.0.0.1` blockiert wurde, und auf die 8 neuesten Sessions begrenzter Temp-Scan mit sofortigem Abbruch beim ersten Treffer.

### Changelog 1.1.8

- **Fix für wiederholte `fs_read`-Popups im Standard-OrcaSlicer.** Nutzt jetzt einen echten rekursiven Tree-Grant (`orcaslicer_model/*`) statt eines Einzelordner-Grants und sucht zuerst direkt im laufenden `#{PID}#`-Session-Ordner (neueste zuerst).

### Changelog 1.1.7

- **Direkte Plattenübernahme jetzt auch im normalen Standard-OrcaSlicer (ohne OrcaMCP).** *Geslicte Platte aus Orca wählen* und *Alle geslicten Platten übernehmen* lesen im normalen OrcaSlicer die geslicten Platten des laufenden Prozesses direkt aus Orcas `orcaslicer_model`-Temp-Ordner (einmalige `fs_read`-Freigabe beim Start) – ohne manuellen G-Code-Export und ohne OrcaMCP.

### Changelog 1.1.6

- **Kein Absturz mehr bei großen Mehrplatten-Projekten (800 MB+).** *Alle geslicten Platten übernehmen* lädt jetzt nur noch die erste Platte direkt in den Speicher (weitere Platten folgen on-demand im Dropdown bzw. sequenziell im Batch), begrenzt den JS-Platten-Cache auf `128 MB` und nutzt schnelles `base64ToBytes`-Chunk-Decoding ohne `Blob`-Flut.

### Changelog 1.1.5

- **Keine Dateigrößen-Grenzen mehr.** 3D-Viewer lädt jetzt Dateien jeder Größe direkt automatisch im Streaming-Parser (inkl. Ganz-Schicht-Kompaktierung für sehr große 300-MB+/1-GB+-Projekte); Upload-/Export-Limit auf 32 GB pro Platte ohne Summen-Deckel (bis 256 Platten) und großzügige Timeouts.
- **Dynamische Berechtigungen & klare Behandlung neuer Drucker-IPs.** Meldet dynamisch `127.0.0.1`, `239.255.255.250`, eigene Orca-Kobra-Profile (inkl. `:7125`) und zuletzt bestätigte IP an – ohne feste IP im Code. Bei neuer/geänderter IP kein verschluckter `PermissionError` und keine Mehrfach-Popups mehr.

### Changelog 1.1.4

- **Gleichmäßige Baum-Supports bis in die obersten Spitzen.** Nutzt jetzt ein `360k`-Support-Budget mit sauberer Ganz-Schicht-Ausdünnung statt grober Schrittweiten-Erhöhung sowie Pfadlängen-Akkumulation, sodass auch feine obere Baum-Support-Äste bis zur obersten Schicht voll, rund und ohne „Spinnweben“-Artefakte erscheinen.

### Changelog 1.1.3

- **Massive Deckel- und Zwischenflächen vollständig im 3D Viewer.** Rendert `;TYPE:Internal solid infill` jetzt auch bei großen 100-MB+-Dateien vollständig (erhöhtes `550k`-Modell-Budget + feine Kontrast-Schattierung zwischen Außenwand und solider Füllung), sodass flache Deckel und innere Böden massiv statt hohl erscheinen.

### Changelog 1.1.2

- **Vollständige 3D-Vorschau ohne abgeschnittene Oberschichten.** Getrennte Puffer für Modell (`450k`) und Supports (`220k`), dynamische In-Place-Polyline-Kompaktierung und automatisches Ausblenden verdeckten Innen-Infills bei Großdateien sorgen dafür, dass selbst 100-MB+-Dateien mit 1.300+ Schichten vollständig bis zur obersten Schicht gerendert werden.
- **Automatische Benennung statt `Untitled-Platte-…`.** Fängt generische `Untitled-Platte-`/`Unbenannt-Platte-`-Namen beim Import ab und ersetzt sie standardmäßig durch den Namen des größten Objekts der jeweiligen Platte (3D-Volumen bzw. G-Code-Aktivität).

### Changelog 1.1.1

- **Checkbox „Supports anzeigen“ im 3D G-Code Viewer.** Trennt Support-Extrusionen (`;TYPE:Support*`) in einen eigenen Puffer, hebt sie farblich klar vom Modell ab und lässt sie per Checkbox sofort ein- und ausblenden (alle 6 Sprachen).

### Changelog 1.1.0

- **Echter interaktiver 3D G-Code Viewer.** Rendert geladene G-Code-Dateien direkt im Tab auf dem 420×420-mm-Kobra-3-Max-Bett in Echtzeit (WebGL + 2D-Fallback, 100 % offline) – mit echten Mehrfarb-Filamentfarben, Orbit/Pan/Zoom, Kamera-Presets (`3D`, `Oben`, `Vorne`, Vollbreite `⤢`), Schicht-Slider inkl. Play-Animation und Umschalter zu den eingebetteten Vorschaubildern (alle 6 Sprachen).

### Changelog 1.0.4

- **Reparaturmodus ohne „Automatisch“.** Zeigt direkt **Original-Firmware** oder **Rinkhals / Moonraker** an, wählt den passenden Modus automatisch anhand der Druckererkennung und respektiert jederzeit manuelle Anpassungen.

### Changelog 1.0.3

- **Internationale Icon-Leiste oben rechts.** Ersetzt die Text-Labels für Zoom, Design, Sprache und Hilfe durch universelle Standard-Icons (Lupe, Kontrast-Symbol, Globus und Fragezeichen) mit lokalisierten Tooltips & `aria-label` in allen 6 Sprachen.

### Changelog 1.0.2

- **Neues „Hilfe“-Dropdown in der Kopfzeile.** Bündelt Einführung, 3-Schritte-Anleitung (inkl. Moonraker-/Anycubic-LAN-Erklärung), Live-Status- & LAN-Tipps sowie Über-Info sauber neben *Sprache* – komplett übersetzt in allen 6 Sprachen für Hell- und Dunkelmodus.

### Changelog 1.0.1

- **Aufgeräumter Drucker-Kopfbereich.** Bereichstitel in **„Drucker & Live-Status“** (alle 6 Sprachen) umbenannt und den veralteten dreizeiligen Einleitungstext entfernt, sodass das Panel direkt und kompakt mit Druckeradresse, Live-Status und Kamera startet.

### Changelog 1.0.0 – Finally Works Great, Looks Great!

- **Meilenstein-Release 1.0.0:** Vollständiger Mehrfarb-/ACE-Fix, Mehrplatten-Vorladen & Batch-Upload mit blitzschneller Range-Verifizierung, Live-Druckerstatus-Dashboard inkl. Temperaturen & ACE-Pro-Slots, SSDP-LAN-Suche ohne IP-Popup-Flut, Moonraker-Fallback (`80` → `7125`), adaptiver Kamerastream mit Vogelperspektiven-Platzhalter, wachsende Rinkhals-Schlangen-Ladebalken, Ouroboros-Spinner, Dark/Light Mode, Button-Tooltips und 6 Sprachen.

### Changelog 0.5.21

- **Gepimpter Live-Druckerstatus (Temperaturen, Live-Druck & ACE Pro).** Zeigt nach *Druckerstatus prüfen* eine übersichtliche Live-Telemetrie-Karte mit Düsen-/Heizbett-Temperaturen (Ist/Ziel/Heizleistung), Lüfter, Z-Höhe, Tempo/Fluss, laufendem Druckauftrag (inkl. wachsender Schlangen-Fortschrittsanzeige, Schicht, Laufzeit, Restzeit/ETA, aktuellem Objekt & Filamentverbrauch) sowie ACE-Pro-Slot-Übersicht (bis zu 8 Slots) in allen 6 Sprachen.
- **Moonraker-Port-Fallback (`80` → `7125`).** Verbindet sich bei hängendem Rinkhals-nginx automatisch direkt mit Moonraker auf Port `7125`.

### Changelog 0.5.20

- **Kamera-Platzhalter immer sichtbar ohne Livebild.** Der Bereich **Druckerkamera** zeigt das Vogelperspektiven-Platzhalterbild jetzt auch bei Original-Firmware, im Leerlauf, ohne konfigurierte Webcam und während pausierter Uploads – bis ein aktiver Moonraker-Kamerastream übernimmt.

### Changelog 0.5.19

- **Saubere Trennung des Read-Only-Export-Snapshots.** Lagert das Kopieren des exportierten G-Codes in den privaten Plugin-Speicher sauber aus `KobraExport.execute` aus (`ctx.gcode_path` bleibt strikt read-only), um das `GcodeModify`-False-Positive im OrcaCloud-Scanner zu beheben.

### Changelog 0.5.18

- **Kringelnde Schlange (Ouroboros) als Lade-Spinner.** Die Kamera- und Status-Ladeanimation zeigt jetzt eine Schlange, die im Kreis ihrem eigenen Schwanz hinterher kringelt (Hell- und Dunkelmodus).
- **Kamera-Platzhalter aus der Vogelperspektive.** Ist die Druckerkamera offline, wird statt einer Text-Fehlermeldung ein eingebettetes Bild des Kobra 3 Max beim Drucken des Kobra-Fixer-Logos mit *„Kamera offline“*-Badge und **Kamera neu laden** angezeigt (alle 6 Sprachen).

### Changelog 0.5.17

- **Wachsende Schlangen-Ladebalken (wie bei der Rinkhals-Installation).** Alle Ladebalken (Übernahme, Dateiprüfung, ZIP, Upload) zeigen jetzt eine lebendige, mit dem Fortschritt länger werdende Kobra-/Rinkhals-Schlange mit Schuppenmuster, Augen, züngelnder Zunge und klassischem Rinkhals-Erfolgsgrün bei `100 %` – in Hell- und Dunkelmodus (inkl. System-Dark-Mode-Fix).

### Changelog 0.5.16

- **Kein endloses „Kamera wird neu verbunden …“-Hängen mehr.** Hängende Snapshot- und Stream-Anfragen werden bei Timeout sauber abgebrochen (keine offenen Socket-Lecks mehr), der Stream-Fallback hat jetzt ein `6 s`-Timeout, bei blockierter Druckerkamera stoppt der Spinner sauber mit klarer Meldung, Button **Kamera neu laden** (6 Sprachen) und stiller Hintergrund-Wiederherstellung, und das adaptive Snapshot-Intervall (`350–1500 ms`) schont `mjpg-streamer` während laufender Drucke.

### Changelog 0.5.15

- **LAN-Suche ohne einzelne IP-Berechtigungsabfragen.** *Im LAN suchen* nutzt jetzt einen einzigen SSDP-Multicast-Aufruf (`239.255.255.250:1900`, `ac:3dprinter:fdm` / `ssdp:all`) statt 254 einzelne IPs abzufragen – Kobra 3 Max (`modelId 20026`) antwortet in Millisekunden ohne Permission-Popups für jede IP.
- **Native Orca-Profil-Erkennung & saubere Berechtigungen.** Liest alle gespeicherten Kobra-3-Max-Profile direkt über Orcas native `preset_bundle().printers`-API, meldet `239.255.255.250` und bekannte Drucker einmalig über `orca.request_permissions()` an und merkt sich den zuletzt bestätigten Drucker.

### Changelog 0.5.14

- **Kobra-Icon als Tab-Icon & Favicon.** Über Orcas `get_icon()` im Orca-Tab, als `<link rel="icon">` und im Tab-Header eingebettet.
- **Kobra 3 Max immer automatisch finden.** Durchsucht alle gespeicherten Kobra-3-Max-Profile in Orca (auch wenn ein anderer Drucker aktiv gewählt ist), unterstützt mehrere Drucker über eine Auswahlbox und ergänzt eine schnelle **LAN-Suche** (*Im LAN suchen*, `modelId 20026`).

### Changelog 0.5.13

- **Schnelle, zuverlässige Empfangs-Verifizierung & reibungsloser Batch-Upload.** Nutzt `HEAD` + HTTP-`Range` (Anfang/Mitte/Ende + `; referenced_tools`) auf frischen Verbindungen statt `/server/files/metadata` (das bei großen 250-MB-Dateien am Kobra 3 Max `404` liefert) und pausiert die Live-Kamera während aktiver Uploads.

### Changelog 0.5.12

- **Adaptiver Doppelpuffer-Kamerastream.** Nutzt bei Moonraker `mjpegstreamer-adaptive` bevorzugt `snapshot_url` mit flackerfreiem Doppelpuffer (kein schwarzes Bild, kein WebView2-Socket-Stau) und automatischem Fallback auf `stream_url`.

### Changelog 0.5.11

- **Stabiler Kamerastream ohne Unterbrechungen.** Automatisches 15-Sekunden-/Fokus-Polling entfernt (einmalige Prüfung beim Start + manueller Button + Sicherheitsprüfung vor jedem Upload), längeres Timeout (`4 s`), Schutz der laufenden Stream-URL und automatischer, flackerfreier MJPEG-Reconnect.

### Changelog 0.5.10

- **Verbesserte Ladeanimationen (Hell & Dunkel).** Animierte Fortschrittsbalken (bestimmt und unbestimmt) sowie animierte Lade-Kringel direkt an aktiven Statusmeldungen.
- **Grund für ausgegraute Buttons.** Deaktivierte Buttons zeigen beim Überfahren oder Anklicken sofort den genauen Grund als kontraststarken Tooltip in allen sechs Sprachen.

### Changelog 0.5.9

- **Vollständige 6-Sprachen-Übersetzung.** Der Hinweistext unter *„An den Drucker senden“* ist nun in allen sechs Sprachen vollständig übersetzt.

### Changelog 0.5.8

- **Dauerhafter Kamerastream.** Die Moonraker-Druckerkamera läuft nun dauerhaft, sobald der Drucker verbunden ist – nicht mehr nur bei beschäftigtem Drucker.
- **Modernisierte Oberfläche & bessere Lesbarkeit.** Klarere Typografie, strukturierte Karten, kompakte Filament-Chips, abgesetzte Plattenzeilen und gut erkennbare Bestätigungsboxen.
- **Auswählbarer Dark Mode.** Design-Auswahl (`System`, `Hell`, `Dunkel`) in der Kopfzeile mit dauerhafter Speicherung und Übersetzung in allen sechs Sprachen.

### Changelog 0.5.7

- **Alle Platten direkt vorladen.** Beim Klick auf **Alle geslicten Platten übernehmen** (und beim Öffnen mehrplattiger `.gcode.3mf`-Pakete) lädt und analysiert der Fixer alle Platten direkt nacheinander mit Fortschrittsanzeige vor. Der Wechsel über die Plattenauswahl und **Alle Platten fixen** erfolgen danach ohne Nachladen direkt aus dem Speicher.
- **Neuer Button „Alle nacheinander hochladen“.** Unterhalb der Plattenliste lassen sich alle gefixten Platten nach einmaliger Bestätigung automatisch nacheinander an den Drucker übertragen – inklusive Fortschritt pro Platte, Statusprüfung vor jedem Upload und ohne automatischen Druckstart.

### Changelog 0.5.6

- **Kein stilles Laden veralteter Exporte nach Plugin-Updates.** Wenn OrcaMCP den lokalen Zugriff (`127.0.0.1`) beim ersten Aufruf nach einem Update blockiert (`PermissionError`), meldet der Fixer jetzt sofort eine klare Meldung in allen sechs Sprachen, statt still auf einen älteren Cache in `recent.json` zurückzufallen.
- **Robusteres OrcaMCP-Timeout & saubere Trennung.** Das lokale OrcaMCP-Timeout wurde auf `1,5 s` erhöht, und der `recent`-Fallback akzeptiert nur noch echte Datei-Exporte aus Standard-OrcaSlicer (`source: "file"`), keine veralteten MCP-Exporte.

### Changelog 0.5.5

- **Automatische Filament-Slot-Kompaktierung und Werkzeug-Remapping (Original-Firmware & Rinkhals).** Wenn im Slicer mehr Filamente synchronisiert sind als im Druck verwendet werden (z. B. 8 ACE-Slots geladen, aber nur 3 nicht aufeinanderfolgende Slots wie `T1`, `T3`, `T4` genutzt), kompaktiert der Fixer alle Per-Filament-Metadaten (`HEADER_BLOCK`, `CONFIG_BLOCK`, `extruder_colour`, `filament_colour`, `filament_type`, `filament_settings_id`, `filament_self_index`, Temperaturen, `flush_volumes_vector`, `flush_volumes_matrix` und Verbrauchswerte) auf genau die genutzten Slots und nummeriert die Werkzeugbefehle (`T<n>`, `MMU_CHANGE_TOOL`) lückenlos auf `T0..T(k-1)` um. Unbenutzte Slots (einschließlich inkompatibler Materialien wie TPU auf unbenutzten Plätzen) werden entfernt – so bleibt der **Drucken**-Button am Kobra-3-Max-Display aktiv.
- **Stock-Vorschaubild-Fix.** `230x110`-Vorschaubilder werden nun auch im Original-Firmware-Modus korrekt eingebettet.
- **Robuste Metadaten-Bereinigung & klarer Bericht.** Leere Einzelfelder brechen die Bereinigung nicht mehr ab, und der Prüfbericht zeigt umnummerierte Werkzeuge direkt an (z. B. `T1 → T0`) in allen sechs Sprachen.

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
