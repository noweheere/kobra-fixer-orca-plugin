// Shared between the Kobra-Fixer web tool and Orca plugin. German text is the source.
const LANGUAGES = ['de', 'en', 'uk', 'pl', 'fr', 'es'];
const translations = [
  ["Im LAN suchen", "Scan LAN", "Пошук у LAN", "Szukaj w LAN", "Rechercher en LAN", "Buscar en LAN"],
  ["Kobra 3 Max wird im lokalen Netz gesucht …", "Searching local network for Kobra 3 Max …", "Пошук Kobra 3 Max у локальній мережі …", "Wyszukiwanie Kobra 3 Max w sieci lokalnej …", "Recherche du Kobra 3 Max sur le réseau local …", "Buscando Kobra 3 Max en la red local …"],
  ["LAN-Suche: {0}", "LAN scan: {0}", "Пошук у LAN: {0}", "Skanowanie LAN: {0}", "Recherche LAN : {0}", "Búsqueda LAN: {0}"],
  ["Kein Kobra 3 Max im lokalen Netz gefunden. Gib die IP-Adresse manuell ein.", "No Kobra 3 Max found on the local network. Enter the IP address manually.", "Kobra 3 Max не знайдено в локальній мережі. Введіть IP-адресу вручну.", "Nie znaleziono Kobra 3 Max w sieci lokalnej. Wpisz adres IP ręcznie.", "Aucun Kobra 3 Max trouvé sur le réseau local. Saisissez l’adresse IP manuellement.", "No se encontró ninguna Kobra 3 Max en la red local. Introduce la IP manualmente."],
  ["Zuerst eine G-Code-Datei oder Platte laden.", "Load a G-code file or plate first.", "Спочатку завантажте файл G-code або стіл.", "Najpierw wczytaj plik G-code lub płytę.", "Chargez d’abord un fichier G-code ou un plateau.", "Carga primero un archivo G-code o una placa."],
  ["Die Datei wurde bereits gefixt.", "This file has already been repaired.", "Цей файл уже виправлено.", "Ten plik został już naprawiony.", "Ce fichier a déjà été corrigé.", "Este archivo ya fue reparado."],
  ["Bitte warten, ein Vorgang läuft …", "Please wait, an operation is in progress …", "Зачекайте, триває операція …", "Poczekaj, trwa operacja …", "Veuillez patienter, une opération est en cours …", "Espera, hay una operación en curso …"],
  ["Ein Mehrplatten-Paket laden, um alle Platten zu fixen.", "Load a multi-plate archive to repair all plates.", "Завантажте пакет із кількома столами, щоб виправити всі.", "Wczytaj pakiet wielopłytowy, aby naprawić wszystkie płyty.", "Chargez une archive multi-plateaux pour tous les corriger.", "Carga un paquete de varias placas para repararlas todas."],
  ["Platten werden noch vorgeladen …", "Plates are still preloading …", "Столи ще попередньо завантажуються …", "Płyty nadal się wstępnie ładują …", "Les plateaux sont encore en cours de préchargement …", "Las placas aún se están precargando …"],
  ["Zuerst die offene Upload-Bestätigung abschließen.", "Finish or cancel the open upload confirmation first.", "Спочатку завершіть або скасуйте відкрите підтвердження завантаження.", "Najpierw potwierdź lub anuluj otwarte okno przesyłania.", "Terminez ou annulez d’abord la confirmation d’envoi ouverte.", "Completa o cancela primero la confirmación de carga abierta."],
  ["Zuerst „Datei fixen“ ausführen.", "Run “Fix file” first.", "Спочатку натисніть «Виправити файл».", "Najpierw kliknij „Napraw plik”.", "Cliquez d’abord sur « Corriger le fichier ».", "Ejecuta primero «Corregir archivo»."],
  ["Speichervorgang läuft …", "Saving in progress …", "Триває збереження …", "Trwa zapisywanie …", "Enregistrement en cours …", "Guardando …"],
  ["Für diese Datei sind keine Begleitdateien im ZIP nötig.", "No companion files are needed in a ZIP for this file.", "Для цього файлу супровідні файли в ZIP не потрібні.", "Dla tego pliku nie są potrzebne pliki dodatkowe w ZIP.", "Aucun fichier associé n’est nécessaire en ZIP pour ce fichier.", "Este archivo no requiere archivos auxiliares en ZIP."],
  ["Alle gefixten Platten wurden bereits hochgeladen.", "All repaired plates have already been uploaded.", "Усі виправлені столи вже завантажено.", "Wszystkie naprawione płyty zostały już przesłane.", "Tous les plateaux corrigés ont déjà été transférés.", "Todas las placas reparadas ya se han subido."],
  ["Zuerst „Alle Platten fixen“ ausführen.", "Run “Fix all plates” first.", "Спочатку натисніть «Виправити всі столи».", "Najpierw kliknij „Napraw wszystkie płyty”.", "Cliquez d’abord sur « Corriger tous les plateaux ».", "Ejecuta primero «Reparar todas las placas»."],
  ["Kein unterstützter Drucker im LAN verbunden.", "No supported LAN printer connected.", "Не підключено жодного підтримуваного LAN-принтера.", "Brak podłączonej obsługiwanej drukarki w sieci LAN.", "Aucune imprimante LAN prise en charge connectée.", "No hay ninguna impresora LAN compatible conectada."],
  ["Datei wurde für einen anderen Firmware-Modus gefixt. Erneut fixen.", "File was repaired for a different firmware mode. Repair again.", "Файл виправлено для іншого режиму прошивки. Виправте ще раз.", "Plik naprawiono dla innego trybu oprogramowania. Napraw ponownie.", "Fichier corrigé pour un autre mode de micrologiciel. Corrigez à nouveau.", "Archivo reparado para otro modo de firmware. Repáralo de nuevo."],
  ["Drucker beschäftigt. Druckstart gesperrt.", "Printer busy. Print start blocked.", "Принтер зайнятий. Запуск друку заблоковано.", "Drukarka zajęta. Rozpoczęcie druku zablokowane.", "Imprimante occupée. Lancement bloqué.", "Impresora ocupada. Inicio bloqueado."],
  ["Gib zuerst eine Druckeradresse ein.", "Enter a printer address first.", "Спочатку введіть адресу принтера.", "Najpierw wpisz adres drukarki.", "Saisissez d’abord une adresse d’imprimante.", "Introduce primero una dirección de impresora."],
  ["Steht nur im Orca-Tab zur Verfügung.", "Only available inside the Orca tab.", "Доступно лише у вкладці Orca.", "Dostępne tylko w zakładce Orca.", "Disponible uniquement dans l’onglet Orca.", "Solo disponible en la pestaña de Orca."],
  ["Zuerst eine Datei mit erkannten Filamenten laden.", "Load a file with detected filaments first.", "Спочатку завантажте файл із виявленими філаментами.", "Najpierw wczytaj plik z wykrytymi filamentami.", "Chargez d’abord un fichier avec des filaments détectés.", "Carga primero un archivo con filamentos detectados."],
  ["Platte wird noch korrigiert …", "Plate is still being repaired …", "Стіл ще виправляється …", "Płyta jest jeszcze naprawiana …", "Le plateau est encore en cours de correction …", "La placa aún se está reparando …"],
  ["Druckerstatus wird geprüft …", "Checking printer status …", "Перевірка стану принтера …", "Sprawdzanie stanu drukarki …", "Vérification de l’état de l’imprimante …", "Comprobando el estado de la impresora …"],
  ["Lokalen Starter öffnen, um Drucker zu suchen und hochzuladen.", "Open the local launcher to find printers and upload.", "Відкрийте локальний запуск для пошуку принтерів і завантаження.", "Otwórz lokalny program, aby szukać drukarek i przesyłać pliki.", "Ouvrez l’outil local pour rechercher des imprimantes et transférer.", "Abre el iniciador local para buscar impresoras y cargar."],
  ["Druckersuche läuft bereits …", "Printer search already running …", "Пошук принтерів уже триває …", "Wyszukiwanie drukarek już trwa …", "Recherche d’imprimantes déjà en cours …", "La búsqueda de impresoras ya está en curso …"],
  ["Design", "Theme", "Тема", "Motyw", "Thème", "Tema"],
  ["System", "System", "Система", "System", "Système", "Sistema"],
  ["Hell", "Light", "Світла", "Jasny", "Clair", "Claro"],
  ["Dunkel", "Dark", "Темна", "Ciemny", "Sombre", "Oscuro"],
  ["Alle nacheinander hochladen", "Upload all sequentially", "Завантажити всі по черзі", "Prześlij wszystkie po kolei", "Tout envoyer à la suite", "Subir todas seguidas"],
  ["Platte {0} wird vorgeladen ({1}/{2}) …", "Preloading plate {0} ({1}/{2}) …", "Попереднє завантаження столу {0} ({1}/{2}) …", "Wstępne ładowanie płyty {0} ({1}/{2}) …", "Préchargement du plateau {0} ({1}/{2}) …", "Precargando placa {0} ({1}/{2}) …"],
  ["Alle {0} gefixten Platten nacheinander an {1} senden?", "Send all {0} repaired plates sequentially to {1}?", "Надіслати всі {0} виправлених столів по черзі на {1}?", "Wysłać wszystkie {0} naprawione płyty po kolei do {1}?", "Envoyer les {0} plateaux corrigés à la suite vers {1} ?", "¿Enviar las {0} placas reparadas seguidas a {1}?"],
  ["Platten werden hochgeladen ({0}/{1}) …", "Uploading plates ({0}/{1}) …", "Завантаження столів ({0}/{1}) …", "Przesyłanie płyt ({0}/{1}) …", "Transfert des plateaux ({0}/{1}) …", "Subiendo placas ({0}/{1}) …"],
  ["{0} von {1} Platten hochgeladen.", "{0} of {1} plates uploaded.", "Завантажено {0} з {1} столів.", "Przesłano {0} z {1} płyt.", "{0} plateaux transférés sur {1}.", "{0} de {1} placas subidas."],
  ["Anycubic LAN meldet {0} von {1} Platten hochgeladen. Dateien am Drucker prüfen.", "Anycubic LAN reports {0} of {1} plates uploaded. Check the files on the printer.", "Anycubic LAN повідомляє про завантаження {0} з {1} столів. Перевірте файли на принтері.", "Anycubic LAN zgłasza przesłanie {0} z {1} płyt. Sprawdź pliki na drukarce.", "Anycubic LAN signale {0} plateaux transférés sur {1}. Vérifiez les fichiers sur l’imprimante.", "Anycubic LAN informa {0} de {1} placas subidas. Comprueba los archivos en la impresora."],
  ["{0} von {1} Platten im Druckerspeicher bestätigt. Kein Druck gestartet oder eingeplant.", "{0} of {1} plates verified in printer storage. No print was started or queued.", "Підтверджено {0} з {1} столів у пам’яті принтера. Друк не запущено і не заплановано.", "Potwierdzono {0} z {1} płyt w pamięci drukarki. Nie uruchomiono ani nie zaplanowano druku.", "{0} plateaux sur {1} confirmés dans la mémoire de l’imprimante. Aucune impression lancée ni planifiée.", "{0} de {1} placas verificadas en la memoria de la impresora. No se inició ni programó ninguna impresión."],
  ["Speichern unter …", "Save as …", "Зберегти як …", "Zapisz jako …", "Enregistrer sous …", "Guardar como …"],
  ["Platte {0} speichern unter …", "Save plate {0} as …", "Зберегти стіл {0} як …", "Zapisz płytę {0} jako …", "Enregistrer le plateau {0} sous …", "Guardar la placa {0} como …"],
  ["Alle Platten fixen", "Fix all plates", "Виправити всі столи", "Napraw wszystkie płyty", "Corriger tous les plateaux", "Reparar todas las placas"],
  ["Platten und Uploads", "Plates and uploads", "Столи та завантаження", "Płyty i przesyłanie", "Plateaux et transferts", "Placas y cargas"],
  ["Wird korrigiert …", "Applying fixes …", "Застосовуються виправлення …", "Trwa naprawianie …", "Correction en cours …", "Aplicando correcciones …"],
  ["Platte hochladen", "Upload plate", "Завантажити стіл", "Prześlij płytę", "Envoyer le plateau", "Subir placa"],
  ["Platte {0} hochladen", "Upload plate {0}", "Завантажити стіл {0}", "Prześlij płytę {0}", "Envoyer le plateau {0}", "Subir placa {0}"],
  ["Platte speichern", "Save plate", "Зберегти стіл", "Zapisz płytę", "Enregistrer le plateau", "Guardar placa"],
  ["Platte {0} speichern", "Save plate {0}", "Зберегти стіл {0}", "Zapisz płytę {0}", "Enregistrer le plateau {0}", "Guardar placa {0}"],
  ["Platten werden korrigiert ({0}/{1}) …", "Fixing plates ({0}/{1}) …", "Виправлення столів ({0}/{1}) …", "Naprawianie płyt ({0}/{1}) …", "Correction des plateaux ({0}/{1}) …", "Reparando placas ({0}/{1}) …"],
  ["{0} von {1} Platten korrigiert.", "{0} of {1} plates corrected.", "Виправлено {0} з {1} столів.", "Naprawiono {0} z {1} płyt.", "{0} plateaux corrigés sur {1}.", "{0} de {1} placas reparadas."],
  ["Korrektur fehlgeschlagen.", "Repair failed.", "Не вдалося виправити.", "Naprawa nie powiodła się.", "La correction a échoué.", "Falló la reparación."],
  ["Übertragen – am Drucker prüfen.", "Transferred. Check on the printer.", "Передано. Перевірте на принтері.", "Przesłano. Sprawdź na drukarce.", "Transféré. Vérifiez sur l’imprimante.", "Transferida. Comprueba en la impresora."],
  ["Im Druckerspeicher bestätigt.", "Verified in printer storage.", "Підтверджено в пам’яті принтера.", "Potwierdzono w pamięci drukarki.", "Confirmé dans la mémoire de l’imprimante.", "Verificada en la memoria de la impresora."],
  ["Upload fehlgeschlagen.", "Upload failed.", "Не вдалося завантажити.", "Przesyłanie nie powiodło się.", "Le transfert a échoué.", "Falló la carga."],
  ["Druckerstatus prüfen", "Check printer status", "Перевірити стан принтера", "Sprawdź stan drukarki", "Vérifier l’état de l’imprimante", "Comprobar el estado de la impresora"],
  ["Druckerstatus", "Printer status", "Стан принтера", "Stan drukarki", "État de l’imprimante", "Estado de la impresora"],
  ["Druckerkamera", "Printer camera", "Камера принтера", "Kamera drukarki", "Caméra de l’imprimante", "Cámara de la impresora"],
  ["Livebild der Druckerkamera", "Live printer camera feed", "Пряма трансляція з камери принтера", "Podgląd na żywo z kamery drukarki", "Image en direct de la caméra", "Vídeo en directo de la impresora"],
  ["Kamera wird verbunden …", "Connecting to camera …", "Підключення до камери …", "Łączenie z kamerą …", "Connexion à la caméra …", "Conectando con la cámara …"],
  ["Kamera wird neu verbunden …", "Reconnecting to camera …", "Повторне підключення до камери …", "Ponowne łączenie z kamerą …", "Reconnexion à la caméra …", "Reconectando con la cámara …"],
  ["Kein Kamerastream verfügbar.", "No camera stream available.", "Трансляція з камери недоступна.", "Transmisja z kamery jest niedostępna.", "Aucun flux vidéo disponible.", "No hay vídeo en directo disponible."],
  ["Drucker beschäftigt. Upload gesperrt.", "Printer busy. Upload blocked.", "Принтер зайнятий. Завантаження заблоковано.", "Drukarka zajęta. Przesyłanie zablokowane.", "Imprimante occupée. Transfert bloqué.", "Impresora ocupada. Carga bloqueada."],
  ["Druckerstatus nicht bestätigt. Upload gesperrt.", "Printer status unverified. Upload blocked.", "Стан принтера не підтверджено. Завантаження заблоковано.", "Nie potwierdzono stanu drukarki. Przesyłanie zablokowane.", "État de l’imprimante non confirmé. Transfert bloqué.", "Estado de la impresora sin confirmar. Carga bloqueada."],
  ["Drucker bereit.", "Printer ready.", "Принтер готовий.", "Drukarka gotowa.", "Imprimante prête.", "Impresora lista."],
  ["Druckerstatus wird geprüft", "Checking printer status", "Перевірка стану принтера", "Sprawdzanie stanu drukarki", "Vérification de l’état de l’imprimante", "Comprobando el estado de la impresora"],
  ["Korrigierte Datei speichern unter …", "Save corrected file as …", "Зберегти виправлений файл як …", "Zapisz poprawiony plik jako …", "Enregistrer le fichier corrigé sous …", "Guardar el archivo corregido como …"],
  ["Vollständiger Zielpfad (.gcode)", "Full destination path (.gcode)", "Повний шлях призначення (.gcode)", "Pełna ścieżka docelowa (.gcode)", "Chemin de destination complet (.gcode)", "Ruta de destino completa (.gcode)"],
  ["Dateiname (.gcode)", "Filename (.gcode)", "Ім’я файлу (.gcode)", "Nazwa pliku (.gcode)", "Nom du fichier (.gcode)", "Nombre de archivo (.gcode)"],
  ["Speichern", "Save", "Зберегти", "Zapisz", "Enregistrer", "Guardar"],
  ["Korrigierte Datei gespeichert: {0}", "Corrected file saved: {0}", "Виправлений файл збережено: {0}", "Zapisano poprawiony plik: {0}", "Fichier corrigé enregistré : {0}", "Archivo corregido guardado: {0}"],
  ["Speichern wurde abgebrochen.", "Save cancelled.", "Збереження скасовано.", "Anulowano zapis.", "Enregistrement annulé.", "Se canceló el guardado."],
  ["Gib einen absoluten Dateipfad mit der Endung .gcode ein.", "Enter an absolute path ending in .gcode.", "Введіть абсолютний шлях із розширенням .gcode.", "Wpisz ścieżkę bezwzględną z rozszerzeniem .gcode.", "Saisissez un chemin absolu se terminant par .gcode.", "Introduce una ruta absoluta que termine en .gcode."],
  ["Diese Datei existiert bereits. Wähle einen anderen Namen.", "This file already exists. Choose a different name.", "Цей файл уже існує. Виберіть інше ім’я.", "Plik już istnieje. Wybierz inną nazwę.", "Ce fichier existe déjà. Choisissez un autre nom.", "Este archivo ya existe. Elige otro nombre."],
  ["Alle geslicten Platten übernehmen", "Import all sliced plates", "Імпортувати всі нарізані столи", "Importuj wszystkie pocięte płyty", "Importer tous les plateaux découpés", "Importar todas las placas laminadas"],
  ["Oder G-Code oder geslictes Orca-Paket öffnen", "Or open G-code or a sliced Orca archive", "Або відкрийте G-код чи нарізаний архів Orca", "Lub otwórz G-code albo pocięty pakiet Orca", "Ou ouvrir le G-code ou une archive Orca découpée", "O abre un G-code o un paquete Orca laminado"],
  ["Geslicte Platten werden übernommen …", "Importing sliced plates …", "Імпорт нарізаних столів …", "Importowanie pociętych płyt …", "Importation des plateaux découpés …", "Importando placas laminadas …"],
  ["Das Orca-Paket enthält ungültige Plattendaten.", "The Orca archive contains invalid plate data.", "Архів Orca містить недійсні дані столу.", "Pakiet Orca zawiera nieprawidłowe dane płyty.", "L’archive Orca contient des données de plateau invalides.", "El paquete Orca contiene datos de placa no válidos."],
  ["Exportiere in Orca ein geslictes Projekt und öffne die .gcode.3mf-Datei.", "Export a sliced project in Orca and open the .gcode.3mf file.", "Експортуйте нарізаний проєкт в Orca й відкрийте файл .gcode.3mf.", "Wyeksportuj pocięty projekt w Orca i otwórz plik .gcode.3mf.", "Exportez un projet découpé dans Orca et ouvrez le fichier .gcode.3mf.", "Exporta un proyecto laminado en Orca y abre el archivo .gcode.3mf."],
  ["Orca-Paket: Diese WebView kann geslicte Pakete nicht entpacken. Öffne eine einzelne G-Code-Datei.", "Orca archive: This WebView cannot unpack sliced archives. Open an individual G-code file.", "Архів Orca: цей WebView не розпаковує нарізані архіви. Відкрийте окремий G-код.", "Pakiet Orca: ten WebView nie rozpakowuje archiwów. Otwórz pojedynczy plik G-code.", "Archive Orca : cette WebView ne peut pas extraire l’archive. Ouvrez un fichier G-code individuel.", "Paquete Orca: esta WebView no puede extraer el archivo. Abre un G-code individual."],
  ["Verwendete Filamente ({0})", "Used filaments ({0})", "Використані філаменти ({0})", "Użyte filamenty ({0})", "Filaments utilisés ({0})", "Filamentos utilizados ({0})"],
  ["Verwendete Filamente konnten nicht eindeutig ermittelt werden.", "Could not identify the used filaments.", "Не вдалося визначити використані філаменти.", "Nie udało się ustalić użytych filamentów.", "Impossible d’identifier les filaments utilisés.", "No se pudieron identificar los filamentos utilizados."],
  ["Filament {0} · {1}", "Filament {0} · {1}", "Філамент {0} · {1}", "Filament {0} · {1}", "Filament {0} · {1}", "Filamento {0} · {1}"],
  ["Filament {0}", "Filament {0}", "Філамент {0}", "Filament {0}", "Filament {0}", "Filamento {0}"],
  ["Ein Upload speichert die gefixte Datei. Mit Moonraker kannst du den Druck danach separat bestätigen.", "Upload stores the repaired file. With Moonraker, you can separately confirm the print afterward.", "Вивантаження зберігає виправлений файл. Moonraker дає змогу окремо підтвердити друк.", "Przesłanie zapisuje naprawiony plik. W Moonrakerze można następnie osobno potwierdzić druk.", "L’envoi enregistre le fichier corrigé. Avec Moonraker, vous pouvez ensuite confirmer l’impression séparément.", "La carga guarda el archivo reparado. Con Moonraker puedes confirmar la impresión por separado después."],
  ["Druck starten", "Start print", "Почати друк", "Rozpocznij druk", "Lancer l’impression", "Iniciar impresión"],
  ["Druckstart bestätigen", "Confirm print start", "Підтвердити запуск друку", "Potwierdź rozpoczęcie druku", "Confirmer le lancement", "Confirmar inicio de impresión"],
  ["Druckdatei {0} auf {1} jetzt starten?", "Start printing {0} on {1} now?", "Почати друк {0} на {1}?", "Rozpocząć teraz druk {0} na {1}?", "Lancer maintenant l’impression de {0} sur {1} ?", "¿Imprimir ahora {0} en {1}?"],
  ["Druckstart wird beim Drucker angefragt …", "Requesting print start …", "Надсилання запиту на друк …", "Wysyłanie polecenia druku …", "Demande de lancement de l’impression …", "Solicitando el inicio de impresión …"],
  ["Moonraker hat den Druckstart für {0} angenommen.", "Moonraker accepted the print start for {0}.", "Moonraker прийняв запит на друк {0}.", "Moonraker przyjął polecenie druku {0}.", "Moonraker a accepté le lancement de {0}.", "Moonraker aceptó iniciar la impresión de {0}."],
  ["Mit Original-Firmware startest du den Druck am Gerät.", "With stock firmware, start the print on the device.", "Із заводською прошивкою запускайте друк на пристрої.", "W fabrycznym oprogramowaniu uruchom druk na urządzeniu.", "Avec le micrologiciel d’origine, lancez l’impression sur l’appareil.", "Con el firmware original, inicia la impresión en la impresora."],
  ["Der Drucker ist belegt oder sein Status konnte nicht bestätigt werden.", "The printer is busy or its status could not be verified.", "Принтер зайнятий або його стан не вдалося перевірити.", "Drukarka jest zajęta lub nie można potwierdzić jej stanu.", "L’imprimante est occupée ou son état n’a pas pu être vérifié.", "La impresora está ocupada o no se pudo comprobar su estado."],
  ["Druckstart nicht bestätigt. Prüfe den Drucker vor einem erneuten Versuch.", "Print start unconfirmed. Check the printer before trying again.", "Запуск не підтверджено. Перевірте принтер перед повторною спробою.", "Nie potwierdzono rozpoczęcia. Sprawdź drukarkę przed ponowną próbą.", "Lancement non confirmé. Vérifiez l’imprimante avant de réessayer.", "Inicio sin confirmar. Comprueba la impresora antes de reintentar."],
  ["Die bestätigte Datei hat sich am Drucker geändert.", "The verified file changed on the printer.", "Перевірений файл на принтері змінився.", "Sprawdzony plik zmienił się na drukarce.", "Le fichier vérifié a changé sur l’imprimante.", "El archivo verificado cambió en la impresora."],
  ["Datei wird vom Drucker zurückgelesen und geprüft", "Reading and verifying the file from the printer", "Зчитування та перевірка файлу з принтера", "Odczyt i sprawdzanie pliku z drukarki", "Lecture et vérification du fichier sur l’imprimante", "Leyendo y verificando el archivo desde la impresora"],
  ["Der Drucker hat andere Dateidaten gespeichert als der Fixer gesendet hat.", "The printer stored different file data than the fixer sent.", "Принтер зберіг інші дані, ніж надіслав Fixer.", "Drukarka zapisała inne dane niż wysłał Fixer.", "L’imprimante a enregistré des données différentes de celles envoyées.", "La impresora guardó datos distintos de los enviados por el reparador."],
  ["Zuerst die geprüfte Datei fixen.", "Fix the inspected file first.", "Спочатку виправте перевірений файл.", "Najpierw napraw sprawdzony plik.", "Corrigez d’abord le fichier vérifié.", "Primero repara el archivo revisado."],
  ["Zuerst die gefixte Datei erfolgreich hochladen.", "Successfully upload the repaired file first.", "Спочатку успішно завантажте виправлений файл.", "Najpierw prześlij naprawiony plik.", "Envoyez d’abord le fichier corrigé.", "Primero carga correctamente el archivo reparado."],
  ["Filamentangaben für {0} abgeglichen.", "Aligned filament metadata for {0}.", "Узгоджено дані філаменту для {0}.", "Uzgodniono dane filamentu dla {0}.", "Données de filament harmonisées pour {0}.", "Metadatos de filamento ajustados para {0}."],
  ["Filamentslots auf {0} kompaktiert ({1}).", "Compacted filament slots to {0} ({1}).", "Слоти філаменту ущільнено до {0} ({1}).", "Skondensowano sloty filamentu do {0} ({1}).", "Emplacements de filament compactés vers {0} ({1}).", "Ranuras de filamento compactadas a {0} ({1})."],
  ["Lokaler Orca-Zugriff (127.0.0.1) wurde blockiert. Berechtigung in Orca erlauben und erneut klicken.", "Local Orca access (127.0.0.1) was blocked. Allow the permission in Orca and click again.", "Локальний доступ до Orca (127.0.0.1) заблоковано. Дозвольте доступ в Orca та натисніть ще раз.", "Lokalny dostęp do Orca (127.0.0.1) został zablokowany. Zezwól na uprawnienie w Orca i kliknij ponownie.", "L’accès local à Orca (127.0.0.1) a été bloqué. Autorisez la permission dans Orca puis réessayez.", "El acceso local a Orca (127.0.0.1) fue bloqueado. Permite el permiso en Orca y vuelve a intentarlo."],
  ["Community-Projekt eines Nichtprogrammierers, per Vibe Coding mit KI entwickelt. Unabhängig von Anycubic und OrcaSlicer.", "Community project by a non-programmer, vibe-coded with AI. Independent of Anycubic and OrcaSlicer.", "Проєкт спільноти від автора, який не є програмістом. Створено за допомогою ШІ у стилі Vibe Coding. Незалежний від Anycubic і OrcaSlicer.", "Projekt społecznościowy osoby bez doświadczenia programistycznego, stworzony z AI w stylu vibe coding. Niezależny od Anycubic i OrcaSlicer.", "Projet communautaire d’un non-programmeur, créé en vibe coding avec l’IA. Indépendant d’Anycubic et d’OrcaSlicer.", "Proyecto comunitario de un no programador, hecho con IA mediante vibe coding. Independiente de Anycubic y OrcaSlicer."],
  ["Ansichtsgröße", "View size", "Масштаб", "Rozmiar widoku", "Taille de l’affichage", "Tamaño de vista"],
  ["Draufsicht der Platte", "Build plate top view", "Вигляд столу згори", "Widok płyty z góry", "Vue de dessus du plateau", "Vista superior de la placa"],
  ["Datei auswählen","Choose file","Вибрати файл","Wybierz plik","Choisir un fichier","Elegir archivo"],
  ["Keine Datei ausgewählt","No file selected","Файл не вибрано","Nie wybrano pliku","Aucun fichier sélectionné","Ningún archivo seleccionado"],
  ["Sprache", "Language", "Мова", "Język", "Langue", "Idioma"],
  ["G-Code für den Anycubic Kobra 3 Max prüfen, reparieren und in den Druckerspeicher übertragen.", "Inspect, repair and upload G-code for the Anycubic Kobra 3 Max.", "Перевіряйте, виправляйте й завантажуйте G-code для Anycubic Kobra 3 Max.", "Sprawdzaj, naprawiaj i przesyłaj G-code dla Anycubic Kobra 3 Max.", "Vérifiez, corrigez et transférez le G-code pour l’Anycubic Kobra 3 Max.", "Revisa, corrige y carga G-code para la Anycubic Kobra 3 Max."],
  ["Druckdatei prüfen", "Inspect print file", "Перевірити файл друку", "Sprawdź plik druku", "Vérifier le fichier d’impression", "Revisar el archivo de impresión"],
  ["Geslicte Platte aus Orca wählen", "Select sliced plate from Orca", "Вибрати нарізану платформу з Orca", "Wybierz pociętą płytę z Orca", "Choisir un plateau tranché dans Orca", "Elegir una placa laminada en Orca"],
  ["Oder vorhandenen G-Code öffnen", "Or open an existing G-code file", "Або відкрийте наявний файл G-code", "Lub otwórz istniejący plik G-code", "Ou ouvrir un fichier G-code existant", "O abrir un archivo G-code existente"],
  ["Exportierten G-Code oder geslictes Orca-Paket öffnen", "Open exported G-code or a sliced Orca project", "Відкрити експортований G-code або нарізаний проєкт Orca", "Otwórz wyeksportowany G-code lub pocięty projekt Orca", "Ouvrir un G-code exporté ou un projet Orca tranché", "Abrir un G-code exportado o un proyecto Orca laminado"],
  ["Wähle die geslicte Platte oder eine Datei.", "Choose a sliced plate or a file.", "Виберіть нарізану платформу або файл.", "Wybierz pociętą płytę lub plik.", "Choisissez un plateau tranché ou un fichier.", "Elige una placa laminada o un archivo."],
  ["Wähle eine exportierte Datei.", "Choose an exported file.", "Виберіть експортований файл.", "Wybierz wyeksportowany plik.", "Choisissez un fichier exporté.", "Elige un archivo exportado."],
  ["Orca-Übernahme", "Orca import", "Імпорт з Orca", "Import z Orca", "Importation depuis Orca", "Importación desde Orca"],
  ["Dateiprüfung", "File inspection", "Перевірка файлу", "Sprawdzanie pliku", "Vérification du fichier", "Revisión del archivo"],
  ["Druckvorschau", "Print preview", "Попередній перегляд друку", "Podgląd wydruku", "Aperçu de l’impression", "Vista previa de impresión"],
  ["Prüfergebnis", "Inspection results", "Результати перевірки", "Wyniki sprawdzania", "Résultats de la vérification", "Resultado de la revisión"],
  ["Inkompatible Metadaten", "Incompatible metadata", "Несумісні метадані", "Niezgodne metadane", "Métadonnées incompatibles", "Metadatos incompatibles"],
  ["Rinkhals-Ergänzungen", "Rinkhals additions", "Доповнення для Rinkhals", "Uzupełnienia dla Rinkhals", "Ajouts pour Rinkhals", "Añadidos para Rinkhals"],
  ["Datei fixen", "Fix file", "Виправити файл", "Napraw plik", "Corriger le fichier", "Corregir archivo"],
  ["Korrigierte Kopie speichern", "Save corrected copy", "Зберегти виправлену копію", "Zapisz poprawioną kopię", "Enregistrer la copie corrigée", "Guardar la copia corregida"],
  ["G-Code und Begleitdateien als ZIP", "Export G-code and companion files as ZIP", "Експортувати G-code і супровідні файли в ZIP", "Eksportuj G-code i pliki dodatkowe jako ZIP", "Exporter le G-code et les fichiers associés en ZIP", "Exportar el G-code y los archivos auxiliares como ZIP"],
  ["ZIP-Erstellung", "Creating ZIP", "Створення ZIP", "Tworzenie ZIP", "Création de l’archive ZIP", "Creación del ZIP"],
  ["Orca-Paket, Vorschau und ACE", "Orca project, preview and ACE", "Проєкт Orca, попередній перегляд і ACE", "Projekt Orca, podgląd i ACE", "Projet Orca, aperçu et ACE", "Proyecto Orca, vista previa y ACE"],
  ["Druckvorschau (optional)", "Print preview (optional)", "Попередній перегляд друку (необов’язково)", "Podgląd wydruku (opcjonalnie)", "Aperçu de l’impression (facultatif)", "Vista previa de impresión (opcional)"],
  ["Passendes Orca-Paket (.gcode.3mf, optional)", "Matching Orca project (.gcode.3mf, optional)", "Відповідний проєкт Orca (.gcode.3mf, необов’язково)", "Odpowiedni projekt Orca (.gcode.3mf, opcjonalnie)", "Projet Orca correspondant (.gcode.3mf, facultatif)", "Proyecto Orca correspondiente (.gcode.3mf, opcional)"],
  ["Draufsicht der Platte (optional)", "Plate top view (optional)", "Вигляд платформи згори (необов’язково)", "Widok płyty z góry (opcjonalnie)", "Vue de dessus du plateau (facultatif)", "Vista superior de la placa (opcional)"],
  ["Plattennummer für Orca-Paket und Objektliste", "Plate number for Orca project and object list", "Номер платформи для проєкту Orca та списку об’єктів", "Numer płyty w projekcie Orca i na liście obiektów", "Numéro de plateau pour le projet Orca et la liste d’objets", "Número de placa para el proyecto Orca y la lista de objetos"],
  ["Platte im Orca-Paket", "Plate in Orca project", "Платформа в проєкті Orca", "Płyta w projekcie Orca", "Plateau du projet Orca", "Placa del proyecto Orca"],
  ["ACE-Zuordnung (.acm oder .json)", "ACE mapping (.acm or .json)", "Відповідність слотів ACE (.acm або .json)", "Przypisanie ACE (.acm lub .json)", "Correspondance ACE (.acm ou .json)", "Asignación de ACE (.acm o .json)"],
  ["Werkzeuge und Farben aus G-Code übernehmen", "Import tools and colors from G-code", "Імпортувати інструменти й кольори з G-code", "Wczytaj narzędzia i kolory z G-code", "Importer les outils et couleurs du G-code", "Importar herramientas y colores del G-code"],
  ["ACE-Zuordnung als JSON (optional)", "ACE mapping as JSON (optional)", "Відповідність слотів ACE у JSON (необов’язково)", "Przypisanie ACE w JSON (opcjonalnie)", "Correspondance ACE en JSON (facultatif)", "Asignación de ACE en JSON (opcional)"],
  ["Je Werkzeug: paint_index (T-Nummer), ams_index (Spulenplatz, ab 0), material_type, paint_color und ams_color. Spulenplatz und Spulenfarbe am ACE prüfen.", "For each tool, set paint_index (T number), ams_index (spool slot, starting at 0), material_type, paint_color and ams_color. Check the slot and spool color on the ACE.", "Для кожного інструмента вкажіть paint_index (номер T), ams_index (номер слота від 0), material_type, paint_color і ams_color. Перевірте слот і колір котушки в ACE.", "Dla każdego narzędzia ustaw paint_index (numer T), ams_index (slot szpuli, od 0), material_type, paint_color i ams_color. Sprawdź slot i kolor szpuli w ACE.", "Pour chaque outil, indiquez paint_index (numéro T), ams_index (emplacement de bobine à partir de 0), material_type, paint_color et ams_color. Vérifiez l’emplacement et la couleur de la bobine dans l’ACE.", "Para cada herramienta, indica paint_index (número T), ams_index (ranura de bobina a partir de 0), material_type, paint_color y ams_color. Comprueba la ranura y el color de la bobina en el ACE."],
  ["An den Drucker senden", "Send to printer", "Надіслати на принтер", "Wyślij do drukarki", "Envoyer à l’imprimante", "Enviar a la impresora"],
  ["Der Fixer erkennt Moonraker oder Anycubic LAN am gewählten Drucker. Ein Upload speichert die gefixte Datei. Mit Moonraker kannst du den Druck danach separat bestätigen.", "The Fixer detects Moonraker or Anycubic LAN on the selected printer. Uploading stores the repaired file. With Moonraker, you can separately confirm the print afterward.", "Fixer виявляє Moonraker або Anycubic LAN на вибраному принтері. Завантаження зберігає виправлений файл. У Moonraker ви можете окремо підтвердити друк пізніше.", "Fixer wykrywa Moonraker lub Anycubic LAN na wybranej drukarce. Przesłanie zapisuje naprawiony plik. W Moonrakerze możesz potem osobno potwierdzić druk.", "Le Fixer détecte Moonraker ou Anycubic LAN sur l’imprimante choisie. Le transfert enregistre le fichier corrigé. Avec Moonraker, vous pouvez ensuite confirmer l’impression séparément.", "El Fixer detecta Moonraker o Anycubic LAN en la impresora elegida. La carga guarda el archivo reparado. Con Moonraker puedes confirmar la impresión por separado después."],
  ["Der Fixer erkennt Moonraker oder Anycubic LAN am gewählten Drucker. Ein Upload speichert die Datei. Druckstart erfolgt separat am Drucker.", "The Fixer detects Moonraker or Anycubic LAN on the selected printer. Uploading saves the file. Start the print separately on the printer.", "Fixer виявляє Moonraker або Anycubic LAN на вибраному принтері. Завантаження зберігає файл. Запускайте друк окремо на принтері.", "Fixer wykrywa Moonraker lub Anycubic LAN na wybranej drukarce. Przesłanie zapisuje plik. Druk uruchom osobno na drukarce.", "Le Fixer détecte Moonraker ou Anycubic LAN sur l’imprimante choisie. Le transfert enregistre le fichier. Lancez l’impression séparément sur l’imprimante.", "El Fixer detecta Moonraker o Anycubic LAN en la impresora elegida. La carga guarda el archivo. Inicia la impresión por separado desde la impresora."],
  ["Druckeradresse (private IPv4)", "Printer address (private IPv4)", "Адреса принтера (приватна IPv4)", "Adres drukarki (prywatny IPv4)", "Adresse de l’imprimante (IPv4 privée)", "Dirección de la impresora (IPv4 privada)"],
  ["z. B. 192.168.1.50", "e.g. 192.168.1.50", "наприклад 192.168.1.50", "np. 192.168.1.50", "ex. 192.168.1.50", "p. ej. 192.168.1.50"],
  ["Aus Orca übernehmen", "Use address from Orca", "Взяти адресу з Orca", "Użyj adresu z Orca", "Utiliser l’adresse d’Orca", "Usar la dirección de Orca"],
  ["Reparaturmodus", "Repair mode", "Режим виправлення", "Tryb naprawy", "Mode de correction", "Modo de reparación"],
  ["Automatisch", "Automatic", "Автоматично", "Automatyczny", "Automatique", "Automático"],
  ["Original-Firmware", "Stock firmware", "Заводська прошивка", "Fabryczne oprogramowanie", "Micrologiciel d’origine", "Firmware original"],
  ["In den Druckerspeicher hochladen", "Upload to printer storage", "Завантажити в пам’ять принтера", "Prześlij do pamięci drukarki", "Transférer vers le stockage de l’imprimante", "Cargar en la memoria de la impresora"],
  ["Upload bestätigen", "Confirm upload", "Підтвердити завантаження", "Potwierdź przesłanie", "Confirmer le transfert", "Confirmar la carga"],
  ["Abbrechen", "Cancel", "Скасувати", "Anuluj", "Annuler", "Cancelar"],
  ["Drucker-Upload", "Printer upload", "Завантаження на принтер", "Przesyłanie do drukarki", "Transfert vers l’imprimante", "Carga a la impresora"],
  ["Drucker suchen", "Find printers", "Знайти принтери", "Znajdź drukarki", "Rechercher des imprimantes", "Buscar impresoras"],
  ["Suche stoppen", "Stop search", "Зупинити пошук", "Zatrzymaj wyszukiwanie", "Arrêter la recherche", "Detener la búsqueda"],
  ["Druckersuche", "Printer discovery", "Пошук принтерів", "Wyszukiwanie drukarek", "Recherche d’imprimantes", "Búsqueda de impresoras"],
  ["Gefundene Drucker", "Printers found", "Знайдені принтери", "Znalezione drukarki", "Imprimantes trouvées", "Impresoras encontradas"],
  ["Drucker auswählen", "Select a printer", "Вибрати принтер", "Wybierz drukarkę", "Choisir une imprimante", "Seleccionar una impresora"],
  ["Verbindung prüfen", "Check connection", "Перевірити з’єднання", "Sprawdź połączenie", "Vérifier la connexion", "Comprobar la conexión"],
  ["Lokalen Starter für Druckersuche und Upload öffnen", "Open the local launcher for printer discovery and uploads", "Відкрити локальну програму запуску для пошуку принтерів і завантаження", "Otwórz lokalny program do wyszukiwania drukarek i przesyłania", "Ouvrir l’outil local pour rechercher des imprimantes et transférer des fichiers", "Abrir el iniciador local para buscar impresoras y cargar archivos"],
  ["Starte Kobra-Fix.cmd oder node kobra-server.mjs.", "Run Kobra-Fix.cmd or node kobra-server.mjs.", "Запустіть Kobra-Fix.cmd або node kobra-server.mjs.", "Uruchom Kobra-Fix.cmd lub node kobra-server.mjs.", "Lancez Kobra-Fix.cmd ou node kobra-server.mjs.", "Ejecuta Kobra-Fix.cmd o node kobra-server.mjs."],
  ["Angewendete Fixes", "Repairs applied", "Застосовані виправлення", "Wprowadzone poprawki", "Corrections appliquées", "Correcciones aplicadas"],
  ["Betroffene Zeile anzeigen", "Show affected line", "Показати відповідний рядок", "Pokaż zmieniony wiersz", "Afficher la ligne concernée", "Mostrar la línea afectada"],
  ["Betroffene Zeilen anzeigen", "Show affected lines", "Показати відповідні рядки", "Pokaż zmienione wiersze", "Afficher les lignes concernées", "Mostrar las líneas afectadas"],
  ["Zeile {0}", "Line {0}", "Рядок {0}", "Wiersz {0}", "Ligne {0}", "Línea {0}"],
  ["{0} · {1} entfernt", "{0} · Removed: {1}", "{0} · Видалено: {1}", "{0} · Usunięto: {1}", "{0} · Supprimées : {1}", "{0} · Eliminadas: {1}"],
  ["{0} · {1} inkompatible Zeile(n) gefunden", "{0} · Incompatible lines: {1}", "{0} · Несумісні рядки: {1}", "{0} · Niezgodne wiersze: {1}", "{0} · Lignes incompatibles : {1}", "{0} · Líneas incompatibles: {1}"],
  ["Keine inkompatiblen Metadaten erkannt.", "No incompatible metadata found.", "Несумісних метаданих не виявлено.", "Nie znaleziono niezgodnych metadanych.", "Aucune métadonnée incompatible détectée.", "No se detectaron metadatos incompatibles."],
  ["Original-Firmware: nur inkompatible Kommentare werden entfernt.", "Stock firmware: only incompatible comments are removed.", "Заводська прошивка: видаляються лише несумісні коментарі.", "Fabryczne oprogramowanie: usuwane są tylko niezgodne komentarze.", "Micrologiciel d’origine : seuls les commentaires incompatibles sont supprimés.", "Firmware original: solo se eliminan los comentarios incompatibles."],
  ["Keine Änderungen an den Rinkhals-Metadaten erforderlich.", "No changes needed to the Rinkhals metadata.", "Метадані Rinkhals не потребують змін.", "Metadane Rinkhals nie wymagają zmian.", "Les métadonnées Rinkhals ne nécessitent aucune modification.", "Los metadatos de Rinkhals no necesitan cambios."],
  ["Slicer-Kennung für Rinkhals normalisiert.", "Normalized the slicer identifier for Rinkhals.", "Нормалізовано ідентифікатор слайсера для Rinkhals.", "Ujednolicono identyfikator slicera dla Rinkhals.", "Identifiant du trancheur normalisé pour Rinkhals.", "Identificador del laminador normalizado para Rinkhals."],
  ["Objektausschluss für {0} Objekte eingetragen.", "Added object exclusion for {0} objects.", "Додано виключення об’єктів, кількість: {0}.", "Dodano wykluczanie obiektów, liczba: {0}.", "Exclusion ajoutée pour {0} objets.", "Exclusión habilitada para {0} objetos."],
  ["Objektliste für das Druckerdisplay eingetragen.", "Added an object list for the printer display.", "Додано список об’єктів для дисплея принтера.", "Dodano listę obiektów do wyświetlenia na drukarce.", "Liste d’objets ajoutée pour l’écran de l’imprimante.", "Lista de objetos añadida para la pantalla de la impresora."],
  ["{0} aus Filamentslot {1} übernommen.", "Copied {0} from filament slot {1}.", "Скопійовано {0} зі слота філаменту {1}.", "Skopiowano {0} ze slotu filamentu {1}.", "{0} copié depuis l’emplacement de filament {1}.", "Se copió {0} de la ranura de filamento {1}."],
  ["Materialanzeige auf {0} gesetzt.", "Set the displayed material to {0}.", "Відображуваний матеріал змінено на {0}.", "Ustawiono wyświetlany materiał na {0}.", "Matériau affiché réglé sur {0}.", "Material mostrado ajustado a {0}."],
  ["Vorhandene Draufsicht durch das Orca-Original ersetzt.", "Replaced the top view with Orca’s original image.", "Вигляд згори замінено оригінальним зображенням Orca.", "Zastąpiono widok z góry oryginałem z Orca.", "Vue de dessus remplacée par l’image originale d’Orca.", "Se sustituyó la vista superior por la imagen original de Orca."],
  ["PNG-Vorschau {0} eingebettet.", "Embedded PNG preview {0}.", "Вбудовано попередній перегляд PNG {0}.", "Osadzono podgląd PNG {0}.", "Aperçu PNG {0} intégré.", "Vista previa PNG {0} integrada."],
  ["Verwendete Werkzeuge eingetragen: {0}.", "Recorded tools used: {0}.", "Записано використані інструменти: {0}.", "Zapisano użyte narzędzia: {0}.", "Outils utilisés enregistrés : {0}.", "Herramientas utilizadas registradas: {0}."],
  ["ACE-Zuordnung und referenzierte Werkzeuge eingetragen.", "Added ACE mapping and referenced tools.", "Додано відповідність слотів ACE і посилання на інструменти.", "Dodano przypisanie ACE i wskazane narzędzia.", "Correspondance ACE et outils référencés ajoutés.", "Asignación de ACE y herramientas referenciadas añadidas."],
  ["Vorschaubild aus der G-Code-Datei", "Preview embedded in the G-code file", "Попередній перегляд із файлу G-code", "Podgląd osadzony w pliku G-code", "Aperçu intégré au fichier G-code", "Vista previa integrada en el archivo G-code"],
  ["Ausgewählte Druckvorschau", "Selected print preview", "Вибраний попередній перегляд", "Wybrany podgląd wydruku", "Aperçu d’impression sélectionné", "Vista previa de impresión seleccionada"],
  ["Korrigierte Kopie bereit.", "Corrected copy ready.", "Виправлена копія готова.", "Poprawiona kopia jest gotowa.", "La copie corrigée est prête.", "La copia corregida está lista."],
  ["G-Code geprüft. Keine Änderungen nötig.", "G-code checked. No changes needed.", "G-code перевірено. Зміни не потрібні.", "Sprawdzono G-code. Zmiany nie są potrzebne.", "G-code vérifié. Aucune modification nécessaire.", "G-code revisado. No se requieren cambios."],
  ["{0} Begleitdatei(en) im ZIP verfügbar.", "Companion files available in the ZIP: {0}.", "Супровідних файлів у ZIP: {0}.", "Pliki dodatkowe dostępne w ZIP: {0}.", "Fichiers associés disponibles dans le ZIP : {0}.", "Archivos auxiliares disponibles en el ZIP: {0}."],
  ["Orca-Original für Platte {0} verwendet.", "Used the original Orca image for plate {0}.", "Використано оригінальне зображення Orca для платформи {0}.", "Użyto oryginalnego obrazu z Orca dla płyty {0}.", "Image originale d’Orca utilisée pour le plateau {0}.", "Se usó la imagen original de Orca para la placa {0}."],
  ["Draufsicht aus den Objektumrissen erzeugt.", "Created a top view from the object outlines.", "Вигляд згори створено з контурів об’єктів.", "Utworzono widok z góry z obrysów obiektów.", "Vue de dessus créée à partir des contours des objets.", "Vista superior generada a partir de los contornos de los objetos."],
  ["Für die Objektvorschau am Display wird eine Draufsicht benötigt.", "A top view is needed to preview objects on the printer display.", "Для перегляду об’єктів на дисплеї потрібен вигляд згори.", "Podgląd obiektów na ekranie drukarki wymaga widoku z góry.", "Une vue de dessus est nécessaire pour afficher les objets sur l’écran de l’imprimante.", "Se necesita una vista superior para previsualizar objetos en la pantalla de la impresora."],
  ["Werkzeuge: {0}.", "Tools: {0}.", "Інструменти: {0}.", "Narzędzia: {0}.", "Outils : {0}.", "Herramientas: {0}."],
  ["Die korrigierte Datei ist für den Upload zu groß.", "The corrected file is too large to upload.", "Виправлений файл завеликий для завантаження.", "Poprawiony plik jest za duży do przesłania.", "Le fichier corrigé est trop volumineux pour être transféré.", "El archivo corregido es demasiado grande para cargarlo."],
  ["ACE-Dateien gemeinsam als ZIP exportieren.", "Export the ACE files together as a ZIP.", "Експортуйте файли ACE разом у ZIP.", "Eksportuj pliki ACE razem jako ZIP.", "Exportez les fichiers ACE ensemble dans un ZIP.", "Exporta los archivos de ACE juntos en un ZIP."],
  ["Für diese ACE-Datei die vorhandene ACM-Zuordnung laden.", "Load the existing ACM mapping for this ACE file.", "Завантажте наявну відповідність ACM для цього файлу ACE.", "Wczytaj istniejące przypisanie ACM dla tego pliku ACE.", "Chargez la correspondance ACM existante pour ce fichier ACE.", "Carga la asignación ACM existente para este archivo de ACE."],
  ["Mögliche Reparaturen werden ermittelt …", "Finding applicable repairs …", "Визначаємо доступні виправлення …", "Wyszukiwanie możliwych poprawek …", "Recherche des corrections applicables …", "Buscando correcciones aplicables …"],
  ["Datei wird geprüft …", "Inspecting file …", "Перевіряємо файл …", "Sprawdzanie pliku …", "Vérification du fichier …", "Revisando el archivo …"],
  ["Kobra 3 Max erkannt. „Datei fixen“ wählen.", "Kobra 3 Max detected. Select “Fix file”.", "Виявлено Kobra 3 Max. Виберіть «Виправити файл».", "Wykryto Kobra 3 Max. Wybierz „Napraw plik”.", "Kobra 3 Max détectée. Sélectionnez « Corriger le fichier ».", "Se detectó la Kobra 3 Max. Selecciona «Corregir archivo»."],
  ["Die Datei enthält kein Druckermodell. „Datei fixen“ wendet die Regeln für den Kobra 3 Max an.", "No printer model is specified. “Fix file” applies the Kobra 3 Max rules.", "Модель принтера не вказано. «Виправити файл» застосує правила для Kobra 3 Max.", "Brak modelu drukarki. „Napraw plik” zastosuje reguły dla Kobra 3 Max.", "Aucun modèle d’imprimante indiqué. « Corriger le fichier » applique les règles de la Kobra 3 Max.", "No se indica el modelo de impresora. «Corregir archivo» aplica las reglas de la Kobra 3 Max."],
  ["Orca-Paket wird gelesen …", "Reading Orca project …", "Читаємо проєкт Orca …", "Odczytywanie projektu Orca …", "Lecture du projet Orca …", "Leyendo el proyecto Orca …"],
  ["Original-Draufsicht für Platte {0} wird verwendet.", "Using the original top view for plate {0}.", "Використовуємо оригінальний вигляд згори для платформи {0}.", "Użyto oryginalnego widoku z góry dla płyty {0}.", "Vue de dessus originale utilisée pour le plateau {0}.", "Se usa la vista superior original para la placa {0}."],
  ["Die übrigen Fixes bleiben verfügbar.", "Other repairs are still available.", "Інші виправлення залишаються доступними.", "Pozostałe poprawki są nadal dostępne.", "Les autres corrections restent disponibles.", "Las demás correcciones siguen disponibles."],
  ["Geslicte Platte wird übernommen …", "Importing the sliced plate …", "Імпортуємо нарізану платформу …", "Importowanie pociętej płyty …", "Importation du plateau tranché …", "Importando la placa laminada …"],
  ["Lade {0} · {1} %", "Loading {0} · {1}%", "Завантажуємо {0} · {1} %", "Wczytywanie {0} · {1}%", "Chargement de {0} · {1} %", "Cargando {0} · {1} %"],
  ["Orca-Export · {0}", "Orca export · {0}", "Експорт Orca · {0}", "Eksport z Orca · {0}", "Export Orca · {0}", "Exportación de Orca · {0}"],
  ["Platten im Orca-Paket werden gesucht …", "Finding plates in the Orca project …", "Шукаємо платформи в проєкті Orca …", "Wyszukiwanie płyt w projekcie Orca …", "Recherche des plateaux du projet Orca …", "Buscando placas en el proyecto Orca …"],
  ["G-Code für Platte {0} wird entpackt …", "Extracting G-code for plate {0} …", "Розпаковуємо G-code для платформи {0} …", "Rozpakowywanie G-code dla płyty {0} …", "Extraction du G-code du plateau {0} …", "Extrayendo el G-code para la placa {0} …"],
  ["Platte {0}", "Plate {0}", "Платформа {0}", "Płyta {0}", "Plateau {0}", "Placa {0}"],
  ["ZIP wird erstellt …", "Creating ZIP …", "Створюємо ZIP …", "Tworzenie ZIP …", "Création de l’archive ZIP …", "Creando el ZIP …"],
  ["ZIP erstellt. G-Code, ACM und .thumbs gemeinsam entpacken.", "ZIP ready. Extract the G-code and its companion files together.", "ZIP готовий. Розпакуйте G-code і супровідні файли разом.", "ZIP jest gotowy. Rozpakuj razem G-code i pliki dodatkowe.", "Archive ZIP prête. Extrayez ensemble le G-code et ses fichiers associés.", "ZIP listo. Extrae juntos el G-code y sus archivos auxiliares."],
  ["Der Drucker-Upload steht im Orca-Tab zur Verfügung.", "Printer upload is available in the Orca tab.", "Завантаження на принтер доступне у вкладці Orca.", "Przesyłanie do drukarki jest dostępne w zakładce Orca.", "Le transfert vers l’imprimante est disponible dans l’onglet Orca.", "La carga a la impresora está disponible en la pestaña de Orca."],
  ["Druckeradresse wird aus Orca gelesen …", "Reading printer address from Orca …", "Читаємо адресу принтера з Orca …", "Odczytywanie adresu drukarki z Orca …", "Lecture de l’adresse de l’imprimante dans Orca …", "Leyendo la dirección de la impresora en Orca …"],
  ["Orca-Profil: {0}", "Orca profile: {0}", "Профіль Orca: {0}", "Profil Orca: {0}", "Profil Orca : {0}", "Perfil de Orca: {0}"],
  ["Manuelle Druckeradresse", "Manual printer address", "Адреса принтера, введена вручну", "Ręczny adres drukarki", "Adresse de l’imprimante saisie manuellement", "Dirección de impresora manual"],
  ["Keine Druckeradresse hinterlegt. Eine Datei für USB lässt sich trotzdem speichern.", "No printer address is set. You can still save the file for USB.", "Адресу принтера не вказано. Можна зберегти файл для USB.", "Nie ustawiono adresu drukarki. Nadal możesz zapisać plik na USB.", "Aucune adresse d’imprimante configurée. Vous pouvez enregistrer le fichier pour une clé USB.", "No se ha configurado la dirección de la impresora. Puedes guardar el archivo para USB."],
  ["Verbindung wird geprüft …", "Checking connection …", "Перевіряємо з’єднання …", "Sprawdzanie połączenia …", "Vérification de la connexion …", "Comprobando la conexión …"],
  ["Rinkhals / Moonraker erkannt.", "Rinkhals / Moonraker detected.", "Виявлено Rinkhals / Moonraker.", "Wykryto Rinkhals / Moonraker.", "Rinkhals / Moonraker détecté.", "Se detectó Rinkhals / Moonraker."],
  ["Moonraker erreichbar. Prüfe, dass dies dein Kobra 3 Max ist.", "Moonraker is reachable. Check that this is your Kobra 3 Max.", "Moonraker доступний. Переконайтеся, що це ваш Kobra 3 Max.", "Moonraker odpowiada. Sprawdź, czy to Twój Kobra 3 Max.", "Moonraker répond. Vérifiez qu’il s’agit de votre Kobra 3 Max.", "Moonraker responde. Comprueba que sea tu Kobra 3 Max."],
  ["Kobra 3 Max mit Original-Firmware erkannt. Anycubic-LAN-Upload verfügbar.", "Kobra 3 Max with stock firmware detected. Anycubic LAN upload is available.", "Виявлено Kobra 3 Max із заводською прошивкою. Доступне завантаження через Anycubic LAN.", "Wykryto Kobra 3 Max z fabrycznym oprogramowaniem. Przesyłanie przez Anycubic LAN jest dostępne.", "Kobra 3 Max avec le micrologiciel d’origine détectée. Transfert via Anycubic LAN disponible.", "Se detectó la Kobra 3 Max con firmware original. La carga mediante Anycubic LAN está disponible."],
  ["Kobra 3 Max erkannt. LAN-Modus aktivieren oder per USB übertragen.", "Kobra 3 Max detected. Enable LAN mode or transfer the file via USB.", "Виявлено Kobra 3 Max. Увімкніть режим LAN або перенесіть файл через USB.", "Wykryto Kobra 3 Max. Włącz tryb LAN lub przenieś plik przez USB.", "Kobra 3 Max détectée. Activez le mode LAN ou transférez le fichier par USB.", "Se detectó la Kobra 3 Max. Activa el modo LAN o transfiere el archivo por USB."],
  ["Kein unterstützter LAN-Dienst erreichbar. USB-Export bleibt verfügbar.", "No supported LAN service is reachable. You can still export the file for USB.", "Підтримувана служба LAN недоступна. Можна експортувати файл для USB.", "Żadna obsługiwana usługa LAN nie odpowiada. Nadal możesz wyeksportować plik na USB.", "Aucun service LAN compatible ne répond. L’export pour une clé USB reste disponible.", "No responde ningún servicio LAN compatible. Puedes exportar el archivo para USB."],
  ["Adresse manuell eingegeben.", "Address entered manually.", "Адресу введено вручну.", "Adres wprowadzony ręcznie.", "Adresse saisie manuellement.", "Dirección introducida manualmente."],
  ["Aus der Druckersuche", "From printer discovery", "З результатів пошуку принтерів", "Z wyszukiwania drukarek", "Depuis la recherche d’imprimantes", "Desde la búsqueda de impresoras"],
  ["Zuletzt verwendete Adresse", "Last used address", "Остання використана адреса", "Ostatnio używany adres", "Dernière adresse utilisée", "Última dirección utilizada"],
  ["Druckersuche im lokalen Netz beginnt …", "Starting printer discovery on your local network …", "Починаємо пошук принтерів у локальній мережі …", "Rozpoczynanie wyszukiwania drukarek w sieci lokalnej …", "Lancement de la recherche d’imprimantes sur le réseau local …", "Iniciando la búsqueda de impresoras en la red local …"],
  ["{0} von {1} Adressen geprüft · {2} gefunden", "Checked {0} of {1} addresses · Found: {2}", "Перевірено {0} з {1} адрес · Знайдено: {2}", "Sprawdzono {0} z {1} adresów · Znaleziono: {2}", "{0} adresses sur {1} vérifiées · Résultats : {2}", "{0} de {1} direcciones revisadas · Resultados: {2}"],
  ["{0} Treffer. Wähle deinen Drucker aus.", "Results: {0}. Choose your printer.", "Результатів: {0}. Виберіть свій принтер.", "Wyniki: {0}. Wybierz swoją drukarkę.", "Résultats : {0}. Choisissez votre imprimante.", "Resultados: {0}. Elige tu impresora."],
  ["Kein unterstützter Drucker gefunden. Gib die IP-Adresse manuell ein und prüfe sie.", "No supported printer found. Enter the IP address manually and check the connection.", "Підтримуваного принтера не знайдено. Введіть IP-адресу вручну й перевірте з’єднання.", "Nie znaleziono obsługiwanej drukarki. Wpisz adres IP i sprawdź połączenie.", "Aucune imprimante compatible trouvée. Saisissez l’adresse IP et vérifiez la connexion.", "No se encontró ninguna impresora compatible. Introduce la IP y comprueba la conexión."],
  ["Kein privater IPv4-Netzwerkadapter gefunden. Du kannst die Druckeradresse manuell prüfen.", "No private IPv4 network adapter found. You can check the printer address manually.", "Не знайдено адаптера з приватною IPv4. Можна перевірити адресу принтера вручну.", "Nie znaleziono karty sieciowej z prywatnym IPv4. Możesz ręcznie sprawdzić adres drukarki.", "Aucune carte réseau avec IPv4 privée trouvée. Vous pouvez vérifier l’adresse de l’imprimante manuellement.", "No se encontró ningún adaptador con IPv4 privada. Puedes comprobar la dirección de la impresora manualmente."],
  ["Druckersuche gestoppt.", "Printer discovery stopped.", "Пошук принтерів зупинено.", "Wyszukiwanie drukarek zatrzymane.", "Recherche d’imprimantes arrêtée.", "Búsqueda de impresoras detenida."],
  ["Kobra 3 Max · Original-Firmware", "Kobra 3 Max · Stock firmware", "Kobra 3 Max · Заводська прошивка", "Kobra 3 Max · Fabryczne oprogramowanie", "Kobra 3 Max · Micrologiciel d’origine", "Kobra 3 Max · Firmware original"],
  ["Kobra 3 Max · LAN-Upload nicht verfügbar", "Kobra 3 Max · LAN upload unavailable", "Kobra 3 Max · Завантаження через LAN недоступне", "Kobra 3 Max · Przesyłanie przez LAN niedostępne", "Kobra 3 Max · Transfert LAN indisponible", "Kobra 3 Max · Carga por LAN no disponible"],
  ["Gib die Druckeradresse ein.", "Enter the printer address.", "Введіть адресу принтера.", "Wpisz adres drukarki.", "Saisissez l’adresse de l’imprimante.", "Introduce la dirección de la impresora."],
  ["{0} an {1} senden?", "Send {0} to {1}?", "Надіслати {0} на {1}?", "Przesłać {0} do {1}?", "Envoyer {0} à {1} ?", "¿Enviar {0} a {1}?"],
  ["Upload wird vorbereitet", "Preparing upload", "Готуємо завантаження", "Przygotowywanie przesyłania", "Préparation du transfert", "Preparando la carga"],
  ["Orca übernimmt die Datei", "Orca is receiving the file", "Orca отримує файл", "Orca odbiera plik", "Orca reçoit le fichier", "Orca está recibiendo el archivo"],
  ["Datei wird lokal vorbereitet", "Preparing the file locally", "Готуємо файл локально", "Przygotowywanie pliku lokalnie", "Préparation locale du fichier", "Preparando el archivo localmente"],
  ["Verbindung und Firmware werden geprüft", "Checking connection and firmware", "Перевіряємо з’єднання та прошивку", "Sprawdzanie połączenia i oprogramowania", "Vérification de la connexion et du micrologiciel", "Comprobando la conexión y el firmware"],
  ["Datei wird an den Drucker übertragen", "Transferring the file to the printer", "Передаємо файл на принтер", "Przesyłanie pliku do drukarki", "Transfert du fichier vers l’imprimante", "Enviando el archivo a la impresora"],
  ["Warte auf die Antwort des Druckers", "Waiting for the printer to respond", "Очікуємо відповіді принтера", "Oczekiwanie na odpowiedź drukarki", "Attente de la réponse de l’imprimante", "Esperando la respuesta de la impresora"],
  ["Dateiname und Größe werden bei Moonraker geprüft", "Verifying file name and size with Moonraker", "Перевіряємо назву та розмір файлу через Moonraker", "Sprawdzanie nazwy i rozmiaru pliku w Moonraker", "Vérification du nom et de la taille du fichier via Moonraker", "Verificando el nombre y el tamaño con Moonraker"],
  ["Upload läuft", "Upload in progress", "Триває завантаження", "Trwa przesyłanie", "Transfert en cours", "Carga en curso"],
  ["Anycubic LAN meldet Upload erfolgreich: {0}. Datei am Drucker prüfen.", "Anycubic LAN accepted {0}. Check the file on the printer.", "Anycubic LAN прийняв файл {0}. Перевірте файл на принтері.", "Anycubic LAN przyjął plik {0}. Sprawdź plik na drukarce.", "Anycubic LAN a accepté {0}. Vérifiez le fichier sur l’imprimante.", "Anycubic LAN aceptó {0}. Comprueba el archivo en la impresora."],
  ["Datei im Druckerspeicher bestätigt: {0}. Kein Druck gestartet oder eingeplant.", "File verified in printer storage: {0}. No print was started or queued.", "Файл підтверджено в пам’яті принтера: {0}. Друк не запущено й не додано до черги.", "Potwierdzono plik w pamięci drukarki: {0}. Druk nie został uruchomiony ani dodany do kolejki.", "Fichier vérifié sur l’imprimante : {0}. Aucune impression lancée ni mise en file d’attente.", "Archivo verificado en la impresora: {0}. No se inició ni se puso en cola ninguna impresión."],
  ["Prüfe vor einem erneuten Versuch die Dateiliste am Drucker.", "Check the printer’s file list before retrying.", "Перед повторною спробою перевірте список файлів на принтері.", "Przed ponowną próbą sprawdź listę plików na drukarce.", "Vérifiez la liste des fichiers de l’imprimante avant de réessayer.", "Consulta la lista de archivos de la impresora antes de reintentar."],
  ["Eine gültige Plattennummer eingeben.", "Enter a valid plate number.", "Введіть дійсний номер платформи.", "Wpisz prawidłowy numer płyty.", "Saisissez un numéro de plateau valide.", "Introduce un número de placa válido."],
  ["Keine Druckbefehle gefunden.", "No print commands found.", "Команд друку не знайдено.", "Nie znaleziono poleceń drukowania.", "Aucune commande d’impression trouvée.", "No se encontraron comandos de impresión."],
  ["Die Datei nennt ein anderes Druckermodell.", "The file specifies a different printer model.", "У файлі вказано іншу модель принтера.", "W pliku podano inny model drukarki.", "Le fichier indique un autre modèle d’imprimante.", "El archivo indica otro modelo de impresora."],
  ["Bitte eine exportierte .gcode-Datei wählen.", "Choose an exported .gcode file.", "Виберіть експортований файл .gcode.", "Wybierz wyeksportowany plik .gcode.", "Choisissez un fichier .gcode exporté.", "Elige un archivo .gcode exportado."],
  ["Binärdatei erkannt. Bitte exportierten G-Code auswählen.", "Binary file detected. Choose an exported G-code file.", "Виявлено двійковий файл. Виберіть експортований G-code.", "Wykryto plik binarny. Wybierz wyeksportowany G-code.", "Fichier binaire détecté. Choisissez un G-code exporté.", "Se detectó un archivo binario. Elige un G-code exportado."],
  ["Eine G-Code-Zeile ist länger als 8 MiB.", "A G-code line exceeds 8 MiB.", "Рядок G-code перевищує 8 МіБ.", "Wiersz G-code przekracza 8 MiB.", "Une ligne de G-code dépasse 8 Mio.", "Una línea de G-code supera los 8 MiB."],
  ["Prüfung abgebrochen.", "Inspection canceled.", "Перевірку скасовано.", "Sprawdzanie anulowane.", "Vérification annulée.", "Revisión cancelada."],
  ["Für source_info fehlt die Slicer-Kennung.", "The slicer identifier for source_info is missing.", "Бракує ідентифікатора слайсера для source_info.", "Brakuje identyfikatora slicera dla source_info.", "L’identifiant du trancheur manque pour source_info.", "Falta el identificador del laminador para source_info."],
  ["Kein Header- oder Thumbnail-Block für die Vorschau gefunden.", "No header or thumbnail block found for the preview.", "Не знайдено блоку заголовка або мініатюри для попереднього перегляду.", "Nie znaleziono nagłówka ani bloku miniatury dla podglądu.", "Aucun bloc d’en-tête ni de miniature trouvé pour l’aperçu.", "No se encontró un bloque de encabezado o miniatura para la vista previa."],
  ["Überlappende Änderungen in der Datei.", "The file contains overlapping edits.", "Файл містить зміни, що перекриваються.", "Plik zawiera nakładające się zmiany.", "Le fichier contient des modifications qui se chevauchent.", "El archivo contiene cambios superpuestos."],
  ["Jedes tatsächlich verwendete Werkzeug braucht genau einen eigenen ACE-Spulenplatz.", "Each tool used needs its own ACE spool slot.", "Кожен використаний інструмент потребує окремого слота ACE.", "Każde użyte narzędzie wymaga osobnego slotu w ACE.", "Chaque outil utilisé doit avoir son propre emplacement dans l’ACE.", "Cada herramienta utilizada necesita su propia ranura del ACE."],
  ["ACE-Zuordnung für T{0} unvollständig oder ungültig.", "ACE mapping for T{0} is incomplete or invalid.", "Відповідність ACE для T{0} неповна або недійсна.", "Przypisanie ACE dla T{0} jest niepełne lub nieprawidłowe.", "La correspondance ACE pour T{0} est incomplète ou invalide.", "La asignación de ACE para T{0} es incompleta o inválida."],
  ["Material der ACE-Zuordnung passt für T{0} nicht zur Datei.", "The ACE material for T{0} does not match the file.", "Матеріал ACE для T{0} не відповідає файлу.", "Materiał ACE dla T{0} nie pasuje do pliku.", "Le matériau ACE pour T{0} ne correspond pas au fichier.", "El material de ACE para T{0} no coincide con el archivo."],
  ["Die ACE-Zuordnungsdatei ist zu groß.", "The ACE mapping file is too large.", "Файл відповідності ACE завеликий.", "Plik przypisania ACE jest za duży.", "Le fichier de correspondance ACE est trop volumineux.", "El archivo de asignación de ACE es demasiado grande."],
  ["PNG konnte nicht erstellt werden.", "Could not create the PNG.", "Не вдалося створити PNG.", "Nie udało się utworzyć PNG.", "Impossible de créer le PNG.", "No se pudo crear el PNG."],
  ["Das ZIP-Paket ist zu groß. Bitte die Dateien einzeln speichern.", "The ZIP would be too large. Save the files separately.", "Архів ZIP завеликий. Збережіть файли окремо.", "Archiwum ZIP jest za duże. Zapisz pliki osobno.", "L’archive ZIP est trop volumineuse. Enregistrez les fichiers séparément.", "El ZIP es demasiado grande. Guarda los archivos por separado."],
  ["Lokaler Starter nicht erreichbar.", "The local launcher is unreachable.", "Локальна програма запуску недоступна.", "Lokalny program uruchamiający jest niedostępny.", "L’outil local est inaccessible.", "No se puede acceder al iniciador local."],
  ["Die Druckersuche wurde unerwartet unterbrochen.", "Printer discovery ended unexpectedly.", "Пошук принтерів несподівано перервано.", "Wyszukiwanie drukarek zostało niespodziewanie przerwane.", "La recherche d’imprimantes s’est interrompue.", "La búsqueda de impresoras se interrumpió inesperadamente."],
  ["Eine Druckersuche läuft bereits.", "Printer discovery is already running.", "Пошук принтерів уже триває.", "Wyszukiwanie drukarek już trwa.", "Une recherche d’imprimantes est déjà en cours.", "Ya hay una búsqueda de impresoras en curso."],
  ["Lokaler Upload wurde unterbrochen oder dauerte zu lange.", "The local upload was interrupted or timed out.", "Локальне завантаження перервано або час очікування минув.", "Przesyłanie lokalne przerwano lub upłynął limit czasu.", "Le transfert local a été interrompu ou a expiré.", "La carga local se interrumpió o se agotó el tiempo de espera."],
  ["Ungültige Antwort vom lokalen Starter.", "Invalid response from the local launcher.", "Недійсна відповідь локальної програми запуску.", "Nieprawidłowa odpowiedź lokalnego programu.", "Réponse incorrecte de l’outil local.", "Respuesta no válida del iniciador local."],
  ["Lokaler Starter meldet HTTP {0}.", "The local launcher returned HTTP {0}.", "Локальна програма запуску повернула HTTP {0}.", "Lokalny program zwrócił HTTP {0}.", "L’outil local a renvoyé HTTP {0}.", "El iniciador local devolvió HTTP {0}."],
  ["Moonraker meldet HTTP {0}.", "Moonraker returned HTTP {0}.", "Moonraker повернув HTTP {0}.", "Moonraker zwrócił HTTP {0}.", "Moonraker a renvoyé HTTP {0}.", "Moonraker devolvió HTTP {0}."],
  ["Anycubic LAN meldet HTTP {0}.", "Anycubic LAN returned HTTP {0}.", "Anycubic LAN повернув HTTP {0}.", "Anycubic LAN zwrócił HTTP {0}.", "Anycubic LAN a renvoyé HTTP {0}.", "Anycubic LAN devolvió HTTP {0}."],
  ["Anycubic LAN: HTTP {0}. Prüfe LAN-Modus und Dateiliste.", "Anycubic LAN returned HTTP {0}. Check LAN mode and the file list.", "Anycubic LAN повернув HTTP {0}. Перевірте режим LAN і список файлів.", "Anycubic LAN zwrócił HTTP {0}. Sprawdź tryb LAN i listę plików.", "Anycubic LAN a renvoyé HTTP {0}. Vérifiez le mode LAN et la liste des fichiers.", "Anycubic LAN devolvió HTTP {0}. Comprueba el modo LAN y la lista de archivos."],
  ["Upload nicht bestätigt.", "Upload was not confirmed.", "Завантаження не підтверджено.", "Przesłanie nie zostało potwierdzone.", "Le transfert n’a pas été confirmé.", "No se confirmó la carga."],
  ["Die Datei konnte am Drucker nicht eindeutig bestätigt werden.", "Could not verify the file on the printer.", "Не вдалося підтвердити файл на принтері.", "Nie udało się potwierdzić pliku w drukarce.", "Impossible de vérifier le fichier sur l’imprimante.", "No se pudo verificar el archivo en la impresora."],
  ["Übertragungsweg hat sich geändert. Druckerverbindung erneut prüfen.", "The transfer method changed. Check the printer connection again.", "Спосіб передавання змінився. Перевірте з’єднання з принтером ще раз.", "Metoda przesyłania się zmieniła. Sprawdź ponownie połączenie z drukarką.", "Le mode de transfert a changé. Vérifiez à nouveau la connexion à l’imprimante.", "Cambió el método de transferencia. Vuelve a comprobar la conexión con la impresora."],
  ["Gib eine private IPv4-Adresse ohne URL oder Port ein.", "Enter a private IPv4 address without a URL or port.", "Введіть приватну IPv4-адресу без URL або порту.", "Wpisz prywatny adres IPv4 bez URL i portu.", "Saisissez une adresse IPv4 privée sans URL ni port.", "Introduce una dirección IPv4 privada sin URL ni puerto."],
  ["Ein Upload läuft bereits.", "An upload is already running.", "Завантаження вже триває.", "Przesyłanie już trwa.", "Un transfert est déjà en cours.", "Ya hay una carga en curso."],
  ["Eine .gcode-Datei wird benötigt.", "A .gcode file is required.", "Потрібен файл .gcode.", "Wymagany jest plik .gcode.", "Un fichier .gcode est requis.", "Se requiere un archivo .gcode."],
  ["Nur vollständige G-Code-Textdateien sind erlaubt.", "Only complete G-code text files are allowed.", "Дозволено лише повні текстові файли G-code.", "Dozwolone są tylko kompletne pliki tekstowe G-code.", "Seuls les fichiers texte G-code complets sont acceptés.", "Solo se permiten archivos de texto G-code completos."],
  ["Die Datei ist leer oder größer als das Upload-Limit von knapp 4 GiB.", "The file is empty or exceeds the upload limit of just under 4 GiB.", "Файл порожній або перевищує ліміт завантаження, що становить трохи менше ніж 4 ГіБ.", "Plik jest pusty lub przekracza limit przesyłania wynoszący niecałe 4 GiB.", "Le fichier est vide ou dépasse la limite de transfert d’un peu moins de 4 Gio.", "El archivo está vacío o supera el límite de carga de algo menos de 4 GiB."],
  ["Drucker vor dem Upload prüfen.", "Check the printer connection before uploading.", "Перевірте з’єднання з принтером перед завантаженням.", "Sprawdź połączenie z drukarką przed przesłaniem.", "Vérifiez la connexion à l’imprimante avant le transfert.", "Comprueba la conexión con la impresora antes de cargar."],
  ["Orca hat nicht geantwortet.", "Orca did not respond.", "Orca не відповіла.", "Orca nie odpowiedziała.", "Orca n’a pas répondu.", "Orca no respondió."],
  ["Orca hat den Dateiabschnitt nicht bestätigt.", "Orca did not acknowledge a file chunk.", "Orca не підтвердила частину файлу.", "Orca nie potwierdziła fragmentu pliku.", "Orca n’a pas confirmé la réception d’un fragment du fichier.", "Orca no confirmó un fragmento del archivo."],
  ["Der Orca-Export wurde unvollständig gelesen.", "The Orca export could not be read in full.", "Не вдалося прочитати експорт Orca повністю.", "Nie udało się odczytać całego eksportu z Orca.", "L’export Orca n’a pas pu être lu intégralement.", "No se pudo leer toda la exportación de Orca."],
  ["Noch kein Kobra-Export erfasst. Nach dem Slicen „G-Code exportieren“ wählen.", "No Kobra export captured yet. Slice the plate and choose “Export G-code”.", "Експорт для Kobra ще не знайдено. Наріжте платформу й виберіть «Експорт G-code».", "Brak eksportu dla Kobra. Potnij płytę i wybierz „Eksportuj G-code”.", "Aucun export Kobra capturé. Tranchez le plateau et choisissez « Exporter le G-code ».", "Aún no se ha capturado ninguna exportación para Kobra. Lamina la placa y elige «Exportar G-code»."],
  ["Aktuelle Platte konnte nicht exportiert werden.", "Could not export the current plate.", "Не вдалося експортувати поточну платформу.", "Nie udało się wyeksportować bieżącej płyty.", "Impossible d’exporter le plateau actuel.", "No se pudo exportar la placa actual."],
  ["Das Orca-Paket enthält keine eindeutig ausgewählte G-Code-Platte.", "The Orca project does not identify a single selected G-code plate.", "У проєкті Orca не визначено одну вибрану платформу G-code.", "Projekt Orca nie wskazuje jednej wybranej płyty G-code.", "Le projet Orca ne désigne pas un seul plateau G-code sélectionné.", "El proyecto Orca no identifica una única placa G-code seleccionada."],
  ["Der letzte Export hat sich geändert. Bitte erneut laden.", "The last export changed. Load it again.", "Останній експорт змінився. Завантажте його ще раз.", "Ostatni eksport się zmienił. Wczytaj go ponownie.", "Le dernier export a changé. Chargez-le à nouveau.", "La última exportación cambió. Vuelve a cargarla."],
  ["Orca exportiert die Platte bereits.", "Orca is already exporting the plate.", "Orca вже експортує платформу.", "Orca już eksportuje płytę.", "Orca exporte déjà le plateau.", "Orca ya está exportando la placa."],
  ["Upload-Sitzung abgelaufen.", "The upload session expired.", "Сеанс завантаження завершився.", "Sesja przesyłania wygasła.", "La session de transfert a expiré.", "La sesión de carga ha caducado."],
  ["Orca-Paket:", "Orca project:", "Проєкт Orca:", "Projekt Orca:", "Projet Orca :", "Proyecto Orca:"],
  ["Keine gültige ZIP-Datei.", "Not a valid ZIP file.", "Недійсний ZIP-файл.", "Nieprawidłowy plik ZIP.", "Fichier ZIP non valide.", "Archivo ZIP no válido."],
  ["Keine Draufsicht für Platte {0} gefunden.", "No top view found for plate {0}.", "Не знайдено вигляду згори для платформи {0}.", "Nie znaleziono widoku z góry dla płyty {0}.", "Aucune vue de dessus trouvée pour le plateau {0}.", "No se encontró una vista superior para la placa {0}."],
  ["Vorhanden für Platte {0}.", "Available for plate(s) {0}.", "Доступно для платформ: {0}.", "Dostępne dla płyt: {0}.", "Disponible pour les plateaux suivants : {0}.", "Disponible para las placas: {0}."],
  ["Draufsicht ist kein PNG.", "The top view is not a PNG image.", "Вигляд згори має бути зображенням PNG.", "Widok z góry nie jest obrazem PNG.", "La vue de dessus n’est pas une image PNG.", "La vista superior no es una imagen PNG."],
  ["Dieses ZIP-Format wird für die Vorschau nicht unterstützt.", "This ZIP format is not supported.", "Цей формат ZIP не підтримується.", "Ten format ZIP nie jest obsługiwany.", "Ce format ZIP n’est pas pris en charge.", "Este formato ZIP no es compatible."],
  ["ZIP-Verzeichnis beschädigt.", "The ZIP directory is damaged.", "Каталог ZIP пошкоджено.", "Katalog ZIP jest uszkodzony.", "Le répertoire ZIP est endommagé.", "El directorio ZIP está dañado."],
  ["Die Prüfsumme des ZIP-Eintrags stimmt nicht.", "The ZIP entry failed its integrity check.", "Запис ZIP не пройшов перевірку цілісності.", "Wpis ZIP nie przeszedł kontroli integralności.", "L’entrée ZIP a échoué au contrôle d’intégrité.", "La entrada ZIP no superó la comprobación de integridad."],
  ["Der Eintrag ist zu groß oder verwendet ein nicht unterstütztes ZIP-Format.", "The entry is too large or uses an unsupported ZIP format.", "Запис завеликий або використовує непідтримуваний формат ZIP.", "Wpis jest za duży lub używa nieobsługiwanego formatu ZIP.", "L’entrée est trop volumineuse ou utilise un format ZIP non pris en charge.", "La entrada es demasiado grande o usa un formato ZIP incompatible."],
  ["Orca-Paket enthält für diese Platte keinen G-Code.", "The Orca project contains no G-code for this plate.", "У проєкті Orca немає G-code для цієї платформи.", "Projekt Orca nie zawiera G-code dla tej płyty.", "Le projet Orca ne contient aucun G-code pour ce plateau.", "El proyecto Orca no contiene G-code para esta placa."],
  ["Dieses Orca-Paket enthält keinen G-Code. Exportiere eine geslicte Platte als .gcode oder .gcode.3mf.", "This Orca project contains no G-code. Export a sliced plate as .gcode or .gcode.3mf.", "У цьому проєкті Orca немає G-code. Експортуйте нарізану платформу як .gcode або .gcode.3mf.", "Ten projekt Orca nie zawiera G-code. Wyeksportuj pociętą płytę jako .gcode lub .gcode.3mf.", "Ce projet Orca ne contient aucun G-code. Exportez un plateau tranché au format .gcode ou .gcode.3mf.", "Este proyecto Orca no contiene G-code. Exporta una placa laminada como .gcode o .gcode.3mf."],
  ["Die Anfrage ist fehlgeschlagen.", "The request failed.", "Не вдалося виконати запит.", "Żądanie nie powiodło się.", "La requête a échoué.", "La solicitud falló."],
  ["3MF-/ZIP-Archive werden nicht unterstützt.", "Choose a G-code text file for this input.", "Для цього поля виберіть текстовий файл G-code.", "W tym polu wybierz plik tekstowy G-code.", "Pour ce champ, choisissez un fichier texte G-code.", "Para este campo, elige un archivo de texto G-code."],
  ["Mehrdeutige Einträge für eine Platte.", "The archive contains duplicate entries for a plate.", "Архів містить дублікати записів для однієї платформи.", "Archiwum zawiera powielone wpisy dla jednej płyty.", "L’archive contient des entrées en double pour un plateau.", "El archivo contiene entradas duplicadas para una placa."],
  ["ZIP-Verzeichnis fehlt.", "The ZIP directory is missing.", "Каталог ZIP відсутній.", "Brak katalogu ZIP.", "Le répertoire ZIP est manquant.", "Falta el directorio ZIP."],
  ["ZIP-Daten liegen außerhalb der Datei.", "ZIP data is outside the file bounds.", "Дані ZIP виходять за межі файлу.", "Dane ZIP wykraczają poza granice pliku.", "Les données ZIP dépassent les limites du fichier.", "Los datos ZIP quedan fuera de los límites del archivo."],
  ["ZIP-Dateidaten sind unvollständig.", "The ZIP entry is incomplete.", "Запис ZIP неповний.", "Wpis ZIP jest niekompletny.", "L’entrée ZIP est incomplète.", "La entrada ZIP está incompleta."],
  ["Der Eintrag ist größer als im ZIP angegeben.", "The entry is larger than indicated in the ZIP.", "Запис більший, ніж указано в ZIP.", "Wpis jest większy niż podano w ZIP.", "L’entrée dépasse la taille indiquée dans le ZIP.", "La entrada supera el tamaño indicado en el ZIP."],
  ["Draufsicht nicht mehr verfügbar.", "The top view is no longer available.", "Вигляд згори більше недоступний.", "Widok z góry nie jest już dostępny.", "La vue de dessus n’est plus disponible.", "La vista superior ya no está disponible."],
  ["Der gespeicherte Export ist ungültig.", "The saved export is invalid.", "Збережений експорт недійсний.", "Zapisany eksport jest nieprawidłowy.", "L’export enregistré n’est pas valide.", "La exportación guardada no es válida."],
  ["Ungültige Upload-Größe.", "Invalid upload size.", "Недопустимий розмір завантаження.", "Nieprawidłowy rozmiar przesyłania.", "Taille de transfert incorrecte.", "Tamaño de carga no válido."],
  ["Ungültiger Dateiabschnitt.", "Invalid file chunk.", "Недійсна частина файлу.", "Nieprawidłowy fragment pliku.", "Fragment de fichier incorrect.", "Fragmento del archivo no válido."],
  ["Dateiabschnitt ist größer als erwartet.", "The file chunk is larger than expected.", "Частина файлу більша, ніж очікувалося.", "Fragment pliku jest większy niż oczekiwano.", "Le fragment du fichier dépasse la taille prévue.", "El fragmento del archivo es mayor de lo esperado."],
  ["Die Datei wurde unvollständig an Orca übergeben.", "Orca did not receive the complete file.", "Orca не отримала файл повністю.", "Orca nie otrzymała całego pliku.", "Orca n’a pas reçu le fichier complet.", "Orca no recibió el archivo completo."],
  ["Unbekannte Aktion.", "Unknown action.", "Невідома дія.", "Nieznana czynność.", "Action inconnue.", "Acción desconocida."],
  ["Druckerantwort konnte nicht geprüft werden.", "Could not validate the printer response.", "Не вдалося перевірити відповідь принтера.", "Nie udało się zweryfikować odpowiedzi drukarki.", "Impossible de vérifier la réponse de l’imprimante.", "No se pudo validar la respuesta de la impresora."],
  ["Die Druckerverbindung endete vor der Upload-Bestätigung.", "The printer connection closed before upload confirmation.", "З’єднання з принтером закрилося до підтвердження завантаження.", "Połączenie z drukarką zamknęło się przed potwierdzeniem przesłania.", "La connexion à l’imprimante a été fermée avant la confirmation du transfert.", "Se cerró la conexión con la impresora antes de confirmarse la carga."],
  ["Dateiname oder Dateigröße stimmt am Drucker nicht überein.", "The file name or size does not match on the printer.", "Назва або розмір файлу на принтері не збігаються.", "Nazwa lub rozmiar pliku w drukarce nie są zgodne.", "Le nom ou la taille du fichier sur l’imprimante ne correspond pas.", "El nombre o tamaño del archivo no coincide en la impresora."],
  ["Ungültiger Dateiname.", "Invalid file name.", "Недійсна назва файлу.", "Nieprawidłowa nazwa pliku.", "Nom de fichier incorrect.", "Nombre de archivo no válido."],
  ["Nur lokal verfügbar.", "Available locally only.", "Доступно лише локально.", "Dostępne tylko lokalnie.", "Disponible uniquement en local.", "Disponible solo de forma local."],
  ["Nicht gefunden.", "Not found.", "Не знайдено.", "Nie znaleziono.", "Introuvable.", "No se encontró."],
  ["Nur von der lokalen Kobra-Fixer-Seite erlaubt.", "Allowed only from the local Kobra-Fixer page.", "Дозволено лише з локальної сторінки Kobra-Fixer.", "Dozwolone tylko z lokalnej strony Kobra-Fixer.", "Autorisé uniquement depuis la page locale de Kobra-Fixer.", "Solo se permite desde la página local de Kobra-Fixer."],
  ["Die Antwort des Druckers ist zu groß.", "The printer response is too large.", "Відповідь принтера завелика.", "Odpowiedź drukarki jest za duża.", "La réponse de l’imprimante est trop volumineuse.", "La respuesta de la impresora es demasiado grande."],
  ["Sprachauswahl konnte nicht gespeichert werden.", "Could not save your language choice.", "Не вдалося зберегти вибір мови.", "Nie udało się zapisać wyboru języka.", "Impossible d’enregistrer la langue choisie.", "No se pudo guardar el idioma elegido."],
  ["Zuletzt verwendet", "Last used", "Останній використаний", "Ostatnio używana", "Dernière utilisée", "Última usada"],
  ["LAN-Suche wurde von Orca blockiert. Erlaube 239.255.255.250 oder gib die IP-Adresse manuell ein.", "LAN search was blocked by Orca. Allow 239.255.255.250 or enter the IP address manually.", "Пошук у LAN заблоковано Orca. Дозвольте 239.255.255.250 або введіть IP-адресу вручну.", "Wyszukiwanie w LAN zostało zablokowane przez Orca. Zezwól na 239.255.255.250 lub wpisz adres IP ręcznie.", "La recherche LAN a été bloquée par Orca. Autorisez 239.255.255.250 ou saisissez l’adresse IP manuellement.", "Orca bloqueó la búsqueda en LAN. Permite 239.255.255.250 o introduce la dirección IP manualmente."],
  ["Zugriff auf {0} wurde von Orca blockiert. Berechtigung in Orca erlauben und erneut prüfen.", "Access to {0} was blocked by Orca. Allow the permission in Orca and check again.", "Доступ до {0} заблоковано Orca. Дозвольте доступ в Orca та перевірте ще раз.", "Dostęp do {0} został zablokowany przez Orca. Zezwól na uprawnienie w Orca i sprawdź ponownie.", "L’accès à {0} a été bloqué par Orca. Autorisez la permission dans Orca puis vérifiez à nouveau.", "Orca bloqueó el acceso a {0}. Permite el permiso en Orca y vuelve a comprobarlo."],
  ["Kamera neu laden", "Reload camera", "Оновити камеру", "Odśwież kamerę", "Recharger la caméra", "Recargar cámara"],
  ["Kamera offline", "Camera offline", "Камера офлайн", "Kamera offline", "Caméra hors ligne", "Cámara sin conexión"],
  ["Kein Livebild", "No live feed", "Немає відео", "Brak podglądu", "Aucun flux", "Sin imagen en vivo"],
  ["Live-Druckerstatus", "Live printer status", "Стан принтера наживо", "Status drukarki na żywo", "État de l’imprimante en direct", "Estado de la impresora en vivo"],
  ["Drucker & Live-Status", "Printer & Live Status", "Принтер і стан наживо", "Drukarka i status na żywo", "Imprimante et état en direct", "Impresora y estado en vivo"],
  ["Hilfe", "Help", "Довідка", "Pomoc", "Aide", "Ayuda"],
  ["Hilfe und Informationen", "Help and information", "Довідка та інформація", "Pomoc i informacje", "Aide et informations", "Ayuda e información"],
  ["Anycubic Kobra 3 Max · Rinkhals & Anycubic LAN", "Anycubic Kobra 3 Max · Rinkhals & Anycubic LAN", "Anycubic Kobra 3 Max · Rinkhals та Anycubic LAN", "Anycubic Kobra 3 Max · Rinkhals i Anycubic LAN", "Anycubic Kobra 3 Max · Rinkhals et Anycubic LAN", "Anycubic Kobra 3 Max · Rinkhals y Anycubic LAN"],
  ["Prüft und repariert Orca-G-Code für den Anycubic Kobra 3 Max, gleicht Mehrfarb-Filamente für ACE Pro ab und überträgt geprüfte Kopien per LAN in den Druckerspeicher.", "Inspects and repairs Orca G-code for the Anycubic Kobra 3 Max, aligns multi-color filaments for ACE Pro, and uploads verified copies over LAN to printer storage.", "Перевіряє та виправляє G-code з Orca для Anycubic Kobra 3 Max, узгоджує багатоколірні філаменти для ACE Pro та завантажує перевірені копії через LAN у пам’ять принтера.", "Sprawdza i naprawia G-code z Orca dla Anycubic Kobra 3 Max, dopasowuje wielokolorowe filamenty dla ACE Pro i przesyła zweryfikowane kopie przez LAN do pamięci drukarki.", "Vérifie et répare le G-code Orca pour l’Anycubic Kobra 3 Max, aligne les filaments multicolores pour l’ACE Pro et transfère les copies vérifiées en LAN vers la mémoire de l’imprimante.", "Inspecciona y repara el G-code de Orca para la Anycubic Kobra 3 Max, alinea filamentos multicolor para ACE Pro y sube copias verificadas por LAN a la memoria de la impresora."],
  ["So funktioniert’s", "How it works", "Як це працює", "Jak to działa", "Comment ça marche", "Cómo funciona"],
  ["1. Platte(n) laden:", "1. Load plate(s):", "1. Завантажити платформи:", "1. Wczytaj płytę/płyty:", "1. Charger le(s) plateau(x) :", "1. Cargar placa(s):"],
  ["Einzelne Platte oder alle geslicten Platten aus Orca übernehmen oder eine .gcode-/.gcode.3mf-Datei öffnen.", "Import a single plate or all sliced plates from Orca, or open a .gcode / .gcode.3mf file.", "Імпортуйте одну або всі нарізані платформи з Orca чи відкрийте файл .gcode / .gcode.3mf.", "Zaimportuj jedną lub wszystkie pocięte płyty z Orca albo otwórz plik .gcode / .gcode.3mf.", "Importez un plateau ou tous les plateaux tranchés depuis Orca, ou ouvrez un fichier .gcode / .gcode.3mf.", "Importa una o todas las placas laminadas desde Orca, o abre un archivo .gcode / .gcode.3mf."],
  ["2. Prüfen & Fixen:", "2. Inspect & Fix:", "2. Перевірити та виправити:", "2. Sprawdź i napraw:", "2. Vérifier et réparer :", "2. Revisar y reparar:"],
  ["Inkompatible Orca-Zeilen werden entfernt, Filamente exakt mit den genutzten Werkzeugen (T0–T7) abgeglichen und Rinkhals-Objekt- sowie Vorschaudaten ergänzt.", "Incompatible Orca lines are removed, filaments are synced to the exact tools used (T0–T7), and Rinkhals object and preview metadata are added.", "Несумісні рядки Orca видаляються, філаменти узгоджуються з використаними інструментами (T0–T7), додаються дані об’єктів і попереднього перегляду Rinkhals.", "Usuwane są niezgodne linie Orca, filamenty są dopasowywane do użytych narzędzi (T0–T7), a dane obiektów i podglądu Rinkhals są uzupełniane.", "Les lignes Orca incompatibles sont supprimées, les filaments alignés sur les outils utilisés (T0–T7) et les données d’objets et d’aperçu Rinkhals ajoutées.", "Se eliminan líneas incompatibles de Orca, se sincronizan los filamentos con las herramientas usadas (T0–T7) y se añaden datos de objetos y vista previa para Rinkhals."],
  ["3. Hochladen & Starten:", "3. Upload & Print:", "3. Завантажити та друкувати:", "3. Prześlij i drukuj:", "3. Transférer et imprimer :", "3. Subir e imprimir:"],
  ["Der Fixer erkennt Moonraker (inkl. Port-7125-Fallback) oder Anycubic LAN automatisch. Ein Upload speichert zuerst nur die Datei; mit Moonraker bestätigst du den Druckstart danach separat.", "The Fixer auto-detects Moonraker (including port 7125 fallback) or Anycubic LAN. Uploading only stores the file first; with Moonraker you confirm starting the print separately.", "Fixer автоматично розпізнає Moonraker (включно з резервним портом 7125) або Anycubic LAN. Завантаження лише зберігає файл; у Moonraker старт друку підтверджується окремо.", "Fixer automatycznie wykrywa Moonraker (z zapasowym portem 7125) lub Anycubic LAN. Przesłanie tylko zapisuje plik; w Moonraker start druku potwierdzasz osobno.", "Le Fixer détecte automatiquement Moonraker (avec repli sur le port 7125) ou Anycubic LAN. Le transfert enregistre uniquement le fichier ; avec Moonraker, vous confirmez le démarrage séparément.", "El Fixer detecta automáticamente Moonraker (con respaldo en puerto 7125) o Anycubic LAN. La subida solo guarda el archivo; con Moonraker confirmas el inicio de impresión por separado."],
  ["Live-Status, LAN & Tipps", "Live status, LAN & tips", "Стан наживо, LAN і поради", "Status na żywo, LAN i wskazówki", "État en direct, LAN et astuces", "Estado en vivo, LAN y consejos"],
  ["Druckerstatus prüfen zeigt Düsen-/Heizbett-Temperaturen, Live-Fortschritt, Schicht, Restzeit/ETA, ACE-Pro-Slots und die Druckerkamera.", "Check printer status displays nozzle/bed temperatures, live progress, layer, remaining time/ETA, ACE Pro slots, and the printer camera.", "Перевірка стану показує температури сопла й столу, прогрес друку, шар, залишок часу/ETA, слоти ACE Pro та камеру принтера.", "Sprawdzenie statusu pokazuje temperatury dyszy i stołu, postęp druku, warstwę, pozostały czas/ETA, sloty ACE Pro oraz kamerę drukarki.", "Vérifier l’état affiche les températures buse/plateau, la progression, la couche, le temps restant/ETA, les emplacements ACE Pro et la caméra.", "Comprobar estado muestra temperaturas de boquilla y cama, progreso en vivo, capa, tiempo restante/ETA, ranuras ACE Pro y la cámara."],
  ["Im LAN suchen findet Kobra-3-Max-Drucker per SSDP-Aufruf (239.255.255.250) – zusätzlich werden alle gespeicherten Orca-Profile durchsucht.", "Scan LAN discovers Kobra 3 Max printers via a single SSDP query (239.255.255.250), in addition to checking all saved Orca printer profiles.", "Пошук у LAN знаходить принтери Kobra 3 Max одним SSDP-запитом (239.255.255.250), додатково перевіряються всі збережені профілі Orca.", "Szukaj w LAN znajduje drukarki Kobra 3 Max pojedynczym zapytaniem SSDP (239.255.255.250), oprócz sprawdzania zapisanych profili Orca.", "Rechercher en LAN détecte les Kobra 3 Max via une seule requête SSDP (239.255.255.250), en plus de tous les profils Orca enregistrés.", "Buscar en LAN detecta impresoras Kobra 3 Max con una sola consulta SSDP (239.255.255.250), además de revisar todos los perfiles guardados en Orca."],
  ["Ausgegraute Buttons zeigen beim Überfahren oder Antippen sofort den genauen Grund an.", "Hover or tap any disabled button to immediately see why it is locked.", "Наведіть або торкніться неактивної кнопки, щоб одразу побачити причину блокування.", "Najedź lub kliknij nieaktywny przycisk, aby od razu zobaczyć powód blokady.", "Survolez ou touchez un bouton désactivé pour voir immédiatement pourquoi il est verrouillé.", "Pasa el cursor o toca cualquier botón desactivado para ver al instante el motivo."],
  ["Vorschauansicht", "Preview mode", "Режим перегляду", "Tryb podglądu", "Mode d’aperçu", "Modo de vista previa"],
  ["3D G-Code Viewer", "3D G-Code Viewer", "3D-переглядач G-code", "Podgląd 3D G-code", "Visionneuse G-code 3D", "Visor G-code 3D"],
  ["Vorschaubilder", "Thumbnails", "Мініатюри", "Miniatury", "Miniatures", "Miniaturas"],
  ["3D", "3D", "3D", "3D", "3D", "3D"],
  ["Oben", "Top", "Згори", "Góra", "Dessus", "Arriba"],
  ["Vorne", "Front", "Спереду", "Przód", "Face", "Frente"],
  ["Vergrößern", "Zoom in", "Збільшити", "Powiększ", "Zoom avant", "Acercar"],
  ["Verkleinern", "Zoom out", "Зменшити", "Pomniejsz", "Zoom arrière", "Alejar"],
  ["Ansicht zurücksetzen", "Reset view", "Скинути вигляд", "Resetuj widok", "Réinitialiser la vue", "Restablecer vista"],
  ["Vergrößern / Verkleinern", "Expand / collapse", "Розгорнути / згорнути", "Rozwiń / zwiń", "Agrandir / réduire", "Ampliar / reducir"],
  ["3D-Vorschau laden", "Load 3D preview", "Завантажити 3D-перегляд", "Wczytaj podgląd 3D", "Charger l’aperçu 3D", "Cargar vista 3D"],
  ["Schichten abspielen", "Play layers", "Відтворити шари", "Odtwórz warstwy", "Lire les couches", "Reproducir capas"],
  ["Ziehen: Drehen · Rechtsklick / Shift: Verschieben · Mausrad: Zoom", "Drag: Orbit · Right-click / Shift: Pan · Wheel: Zoom", "Перетягування: обертання · ПКМ / Shift: зсув · Колесо: масштаб", "Przeciągnij: obrót · PPM / Shift: przesunięcie · Kółko: zoom", "Glisser : tourner · Clic droit / Maj : déplacer · Molette : zoom", "Arrastrar: rotar · Clic derecho / Shift: mover · Rueda: zoom"],
  ["3D-Vorschau wird geladen …", "Loading 3D preview …", "Завантаження 3D-перегляду …", "Wczytywanie podglądu 3D …", "Chargement de l’aperçu 3D …", "Cargando vista previa 3D …"],
  ["3D-Vorschau wird geladen ({0} %) …", "Loading 3D preview ({0}%) …", "Завантаження 3D-перегляду ({0} %) …", "Wczytywanie podglądu 3D ({0}%) …", "Chargement de l’aperçu 3D ({0} %) …", "Cargando vista previa 3D ({0} %) …"],
  ["Große Datei ({0} MB) – 3D-Ansicht bei Bedarf laden.", "Large file ({0} MB) — load 3D view on demand.", "Великий файл ({0} МБ) — завантажте 3D-перегляд за потреби.", "Duży plik ({0} MB) — wczytaj widok 3D na żądanie.", "Fichier volumineux ({0} Mo) — chargez la vue 3D à la demande.", "Archivo grande ({0} MB) — carga la vista 3D bajo demanda."],
  ["Keine 3D-Druckbahnen erkannt.", "No 3D extrusion paths detected.", "Не знайдено 3D-траєкторій екструзії.", "Nie wykryto ścieżek ekstruzji 3D.", "Aucune trajectoire d’extrusion 3D détectée.", "No se detectaron trayectorias de extrusión 3D."],
  ["3D-Vorschau konnte nicht geladen werden.", "Could not load 3D preview.", "Не вдалося завантажити 3D-перегляд.", "Nie udało się wczytać podglądu 3D.", "Impossible de charger l’aperçu 3D.", "No se pudo cargar la vista previa 3D."],
  ["Schicht {0} / {1}", "Layer {0} / {1}", "Шар {0} / {1}", "Warstwa {0} / {1}", "Couche {0} / {1}", "Capa {0} / {1}"],
  ["{0} Schichten", "{0} layers", "{0} шарів", "{0} warstw", "{0} couches", "{0} capas"],
  ["{0} Segmente", "{0} segments", "{0} сегментів", "{0} segmentów", "{0} segments", "{0} segmentos"],
  ["Supports anzeigen", "Show supports", "Показати підтримки", "Pokaż podpory", "Afficher les supports", "Mostrar soportes"],
  ["In dieser Datei sind keine Supports enthalten.", "This file does not contain any supports.", "Цей файл не містить підтримок.", "Ten plik nie zawiera podpór.", "Ce fichier ne contient aucun support.", "Este archivo no contiene soportes."],
  ["Druckfortschritt", "Print progress", "Прогрес друку", "Postęp druku", "Progression de l’impression", "Progreso de impresión"],
  ["Druckt", "Printing", "Друкує", "Drukuje", "Impression", "Imprimiendo"],
  ["Pausiert", "Paused", "Пауза", "Wstrzymano", "En pause", "En pausa"],
  ["Bereit", "Ready", "Готово", "Gotowa", "Prête", "Lista"],
  ["Fertig", "Complete", "Завершено", "Zakończono", "Terminé", "Completado"],
  ["Abgebrochen", "Cancelled", "Скасовано", "Anulowano", "Annulé", "Cancelado"],
  ["Fehler", "Error", "Помилка", "Błąd", "Erreur", "Error"],
  ["Unbekannt", "Unknown", "Невідомо", "Nieznany", "Inconnu", "Desconocido"],
  ["Düse", "Nozzle", "Сопло", "Dysza", "Buse", "Boquilla"],
  ["Heizbett", "Heatbed", "Стіл", "Stół", "Plateau", "Cama"],
  ["Lüfter", "Fan", "Вентилятор", "Wentylator", "Ventilateur", "Ventilador"],
  ["Tempo", "Speed", "Швидкість", "Prędkość", "Vitesse", "Velocidad"],
  ["Fluss", "Flow", "Потік", "Przepływ", "Débit", "Flujo"],
  ["Schicht", "Layer", "Шар", "Warstwa", "Couche", "Capa"],
  ["Laufzeit", "Elapsed", "Минуло", "Czas trwania", "Écoulé", "Transcurrido"],
  ["Restzeit", "Remaining", "Залишилось", "Pozostało", "Restant", "Restante"],
  ["Filament", "Filament", "Філамент", "Filament", "Filament", "Filamento"],
  ["Leer", "Empty", "Порожньо", "Pusty", "Vide", "Vacío"],
  ["Aus", "Off", "Вимк.", "Wył.", "Arrêt", "Apagado"],
  ["Ziel {0} °C", "Target {0} °C", "Ціль {0} °C", "Cel {0} °C", "Cible {0} °C", "Objetivo {0} °C"],
  ["Aktualisiert {0}", "Updated {0}", "Оновлено {0}", "Zaktualizowano {0}", "Mis à jour {0}", "Actualizado {0}"],
  ["Objekt: {0}", "Object: {0}", "Об’єкт: {0}", "Obiekt: {0}", "Objet : {0}", "Objeto: {0}"],
  ["Fertig ca. {0}", "ETA ~{0}", "Готово ~{0}", "Koniec ok. {0}", "Fin vers {0}", "Fin aprox. {0}"],
  ["Aktiv: T{0}", "Active: T{0}", "Активний: T{0}", "Aktywny: T{0}", "Actif : T{0}", "Activo: T{0}"],
  ["Kamera-Platzhalter: Kobra 3 Max druckt das Kobra-Fixer-Logo", "Camera placeholder: Kobra 3 Max printing the Kobra Fixer logo", "Заглушка камери: Kobra 3 Max друкує логотип Kobra Fixer", "Podgląd zastępczy kamery: Kobra 3 Max drukuje logo Kobra Fixer", "Aperçu de secours de la caméra : Kobra 3 Max imprimant le logo Kobra Fixer", "Imagen de marcador de cámara: Kobra 3 Max imprimiendo el logotipo de Kobra Fixer"],
  ["Kameraserver antwortet nicht. Prüfe die Kamera am Drucker oder lade sie neu.", "Camera server is not responding. Check the printer camera or reload it.", "Сервер камери не відповідає. Перевірте камеру на принтері або оновіть її.", "Serwer kamery nie odpowiada. Sprawdź kamerę w drukarce lub odśwież ją.", "Le serveur caméra ne répond pas. Vérifiez la caméra sur l’imprimante ou rechargez-la.", "El servidor de cámara no responde. Comprueba la cámara en la impresora o recárgala."],
];
const fixedMessages = new Map();
const parameterizedMessages = [];
for (const row of translations) {
  if (!row[0].includes('{0}')) {
    fixedMessages.set(row[0], row);
    continue;
  }
  const pattern = row[0].split(/\{\d+\}/).map(part => part.replace(/[.*+?^${}()|[\]\\]/g, '\\$&')).join('(.+?)');
  parameterizedMessages.push({pattern:new RegExp(`^${pattern}$`, 's'), row});
}

// The local launcher and the Orca bridge return these equivalent messages in German.
const messageAliases = new Map(Object.entries({
  'Kein unterstützter LAN-Dienst erreichbar. Die korrigierte Datei kann für USB gespeichert werden.':'Kein unterstützter LAN-Dienst erreichbar. USB-Export bleibt verfügbar.',
  'Kobra 3 Max erkannt. LAN-Modus aktivieren oder die Datei per USB übertragen.':'Kobra 3 Max erkannt. LAN-Modus aktivieren oder per USB übertragen.',
  'Das Vorschaubild verwendet ein nicht unterstütztes ZIP-Format.':'Dieses ZIP-Format wird für die Vorschau nicht unterstützt.',
  'ZIP-Bilddaten sind unvollständig.':'ZIP-Dateidaten sind unvollständig.',
  'ZIP-Dateikopf beschädigt.':'ZIP-Verzeichnis beschädigt.',
  'ZIP-Eintrag beschädigt.':'ZIP-Verzeichnis beschädigt.',
  'Vorschaubild größer als im ZIP angegeben.':'Der Eintrag ist größer als im ZIP angegeben.',
  'Prüfsumme der Draufsicht stimmt nicht.':'Die Prüfsumme des ZIP-Eintrags stimmt nicht.',
  'Der erkannte Drucker oder Übertragungsweg hat sich geändert. Bitte Verbindung erneut prüfen.':'Übertragungsweg hat sich geändert. Druckerverbindung erneut prüfen.',
  'Der Drucker hat keine eindeutige Upload-Antwort geliefert.':'Upload nicht bestätigt.',
  'Upload nicht eindeutig bestätigt. Bitte Dateiliste und Druckstatus prüfen.':'Upload nicht bestätigt.',
  'Anycubic LAN hat den Upload nicht bestätigt.':'Upload nicht bestätigt.',
  'Anycubic LAN hat den Upload nicht bestätigt. Prüfe die Dateiliste.':'Upload nicht bestätigt.',
  'Moonraker hat den Upload nicht eindeutig bestätigt.':'Upload nicht bestätigt.',
  'Gib die IPv4-Adresse ohne URL oder Port ein.':'Gib eine private IPv4-Adresse ohne URL oder Port ein.',
  'Gib die lokale IPv4-Adresse des Druckers ein.':'Gib eine private IPv4-Adresse ohne URL oder Port ein.',
  'Für den Upload ist eine private LAN-Adresse erforderlich.':'Gib eine private IPv4-Adresse ohne URL oder Port ein.',
  'Der Übertragungsweg muss zuerst automatisch geprüft werden.':'Drucker vor dem Upload prüfen.',
  'Failed to fetch':'Lokaler Starter nicht erreichbar.'
}));

let localeIndex = 0;
try { localeIndex = Math.max(0, LANGUAGES.indexOf(localStorage.getItem('kobra-fixer-language'))); } catch {}
const displayedMessages = new WeakMap();

function localText(source) {
  if (typeof source !== 'string' || !source || localeIndex === 0) return source;
  const phrase = messageAliases.get(source) || source;
  const fixed = fixedMessages.get(phrase);
  if (fixed) return fixed[localeIndex];
  if (phrase.startsWith('Orca-Paket: ')) return `${localText('Orca-Paket:')} ${localText(phrase.slice(12))}`;
  const choices = phrase.indexOf(' Vorhanden für Platte ');
  if (choices !== -1) return `${localText(phrase.slice(0, choices))} ${localText(phrase.slice(choices + 1))}`;
  for (const {pattern,row} of parameterizedMessages) {
    const match = pattern.exec(phrase);
    if (match) return row[localeIndex].replace(/\{(\d+)\}/g, (_, index) => match[Number(index) + 1]);
  }
  return source;
}

function renderMessage(element, {source, separator, attribute}) {
  const text = Array.isArray(source) ? source.map(localText).join(separator) : localText(source);
  if (attribute) {
    if (text) element.setAttribute(attribute, text);
    else element.removeAttribute(attribute);
  } else element.textContent = text;
}

function setMessage(element, source, separator = ' ', attribute = '') {
  let entries = displayedMessages.get(element);
  if (!entries) {
    entries = new Map();
    displayedMessages.set(element, entries);
  }
  if (attribute && !source) {
    entries.delete(attribute);
    element.removeAttribute(attribute);
    return;
  }
  const message = {source, separator, attribute};
  entries.set(attribute, message);
  element.setAttribute('data-kobra-message', '');
  renderMessage(element, message);
}

function localOption(text, value, separator) {
  const option = new Option('', value);
  setMessage(option, text, separator);
  return option;
}

function updateFileCaption(input) {
  const caption = document.getElementById(`${input.id}Name`);
  if (!caption) return;
  const file = input.files[0];
  if (!file) setMessage(caption, 'Keine Datei ausgewählt');
  else {
    displayedMessages.delete(caption);
    caption.removeAttribute('data-kobra-message');
    caption.textContent = file.name;
  }
}

function initLanguage() {
  const picker = document.getElementById('languagePicker');
  const buttons = [...(picker?.querySelectorAll('[data-locale]') || [])];
  let chosen = false;
  const language = {onChange:null, restore(locale) {
    if (!chosen && LANGUAGES.includes(locale)) select(locale);
  }};
  for (const node of document.querySelectorAll('[data-i18n]')) setMessage(node, node.textContent);
  for (const node of document.querySelectorAll('[data-i18n-attrs]')) {
    for (const part of node.dataset.i18nAttrs.split(',')) {
      const attribute = part.trim();
      if (attribute) setMessage(node, node.getAttribute(attribute), ' ', attribute);
    }
  }
  function select(locale) {
    localeIndex = LANGUAGES.indexOf(locale);
    document.documentElement.lang = locale;
    try { localStorage.setItem('kobra-fixer-language', locale); } catch {}
    for (const node of document.querySelectorAll('[data-kobra-message]')) {
      const entries = displayedMessages.get(node);
      if (entries) for (const message of entries.values()) renderMessage(node, message);
    }
    for (const button of buttons) button.setAttribute('aria-pressed', String(button.dataset.locale === locale));
  }
  for (const button of buttons) button.onclick = () => {
    chosen = true;
    select(button.dataset.locale);
    setMessage(document.getElementById('languageStatus'), '');
    picker.open = false;
    picker.querySelector('summary').focus();
    language.onChange?.(button.dataset.locale);
  };
  for (const input of document.querySelectorAll('.file-picker input')) {
    updateFileCaption(input);
    input.addEventListener('change', () => updateFileCaption(input));
  }
  select(LANGUAGES[localeIndex]);
  return language;
}
