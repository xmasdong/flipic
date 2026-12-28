"""German (de) locale pack for Flipic Lens."""


def get_locale(SIZE: str, UPDATED: str, SHOTS: str, STORE_NAME: str = "") -> dict:
    store_former = f" (dort ursprünglich als {STORE_NAME} gestartet)" if STORE_NAME else ""
    T = {
        "lang": "de",
        "home": "/de/",
        "features": "Funktionen",
        "guides": "Ratgeber",
        "faq": "FAQ",
        "other": "English",
        "download": "Kostenlos für Mac laden",
        "github_alt": (
            'oder über <a href="{gh}/releases/latest">GitHub</a> bzw. den '
            '<a href="{store}">Mac App Store</a> (dort geladen? '
            '<a href="{review}">Bewertung schreiben</a>)'
        ),
        "facts": [
            "Kostenlos & Open Source",
            f"Ca. {SIZE} Download",
            "macOS 12 oder neuer",
            "Apple Silicon & Intel",
            "Von Apple notarisiert",
            "Kein Konto nötig",
        ],
        "phone": (
            "Flipic Lens ist eine Mac-App und lässt sich nicht auf dem Smartphone installieren. "
            "Kopiere die Adresse und öffne sie im Browser auf deinem Mac."
        ),
        "phone_btn": "flipic.app kopieren",
        "phone_done": "Kopiert. Auf dem Mac einfügen.",
        "crumbs_home": "Flipic Lens",
        "crumbs_guides": "Ratgeber",
        "updated": f"Aktualisiert: {UPDATED}",
        "cta": (
            "Flipic Lens ist ein kostenloser Open-Source-Bildbetrachter für Mac: "
            "ein Foto doppelklicken und mit den Pfeiltasten den ganzen Ordner durchgehen."
        ),
        "related": "Weitere Ratgeber",
        "footer_credit": (
            "Die Fotos in den Screenshots stammen von Wikimedia Commons (alle CC0): "
            "Santorin von Aidan Meyer und Anthony Delanoix, Bleder See von Aleš Krivec, "
            "Hallstatt von Fineas Anton und Martin Horák, Island von Alexandre Godreau, "
            "Yosemite von John Salzarulo, Yangshuo von Manon Boyer."
        ),
        "footer_line": "Flipic Lens {v} · MIT-Lizenz · ehemals PixDeck",
        "src": "Quellcode",
        "feedback": "Feedback",
        "releases": "Änderungsprotokoll",
        "privacy": "Datenschutz",
        "terms": "Nutzungsbedingungen",
        "og_locale": "de_DE",
        "skip": "Zum Inhalt springen",
        "gh_label": "Flipic Lens auf GitHub einen Stern geben",
        "brew": "Oder per Homebrew: ",
        "stage_label": "Produktdemo",
        "tab_reel": "▶ 42-Sek.-Produktfilm",
        "tab_deck": "← → Pfeiltasten testen (8 Fotos)",
        "reel_meta": (
            "42-Sek.-Demo der echten Oberfläche: sofortiges RAW-Blättern, 0 gedrückt halten für "
            "100-%-Schärfeprüfung, kostenlose H/J/K/A-Overlays, lokaler Aufräummodus für geschlossene Augen, "
            "Pro-Arbeitsbereich, Filmlooks/LUTs &amp; EXIF-Rahmen (Ton unten rechts einschalten für dezente Tastenklicks)."
        ),
        "video_name": "Flipic Lens 42-Sek.-Produktfilm (Mac-Bildbetrachter, RAW-Culling, 24 Looks & Collage)",
        "video_desc": (
            "38-sekündige Live-Demo: per Doppelklick durch 20+ Kamera-RAW-Formate blättern, "
            "0 gedrückt halten für die 100-%-Schärfeprüfung, 1–5-Sterne-XMP-Bewertungen für Lightroom, "
            "kostenlose H/J/K/A-Prüfwerkzeuge, lokaler Aufräummodus, Pro-Arbeitsbereich mit Mehrfachvergleich, "
            "Filmlooks/LUTs und EXIF-Fotorahmen."
        ),
        "updated_prefix": "Aktualisiert: ",
        "wm_tail": " und ein Wasserzeichen",
        "media_lang": "de",
        "pro_path": "/de/pro/",
        "legal_prefix": "/en",
        "app_features": [
            "Ordnerbasiertes Durchblättern von Fotos und Kamera-RAWs mit den Pfeiltasten – ohne Katalogimport",
            "0 gedrückt halten für 100-%-Zoom am Mauszeiger; C / ⇧C für synchronen 2er- und 4er-Vergleich",
            "1–5-Sterne-Bewertungen und Farbmarkierungen als Standard-XMP (kompatibel mit Lightroom & Capture One)",
            "Einzelbild-Prüfwerkzeuge: H Histogramm, J Lichter-/Tiefen-Clipping, K Fokus-Peaking, A Kamera-AF-Feld",
            "Lokaler Aufräummodus für Serien, Duplikate, geschlossene Augen und unscharfe Aufnahmen",
            "Lokaler SSD-Vorschau-Cache (500 MB LRU) für externe Laufwerke und 4-MB-RAW-Schnellscan",
            "EXIF-Fotorahmen, Stapelumbenennung per EXIF-Vorlage, Stapelkonvertierung, Wasserzeichen & Metadaten-Bereinigung",
            "Optionales Pro: Arbeitsbereich-Raster, Zoom auf die Augen, Abgleich per Kunden-Dateiliste, eigene .cube-3D-LUTs",
        ],
    }

    HOME = {
        "title": "Flipic Lens: Kostenloser, schneller Bildbetrachter für Mac",
        "desc": (
            "Kostenloser, leichter Mac-Bildbetrachter: Pfeiltasten, 46+ Formate, EXIF (I), "
            "Text kopieren, Collage & Stapeldruck – plus RAW-Culling & XMP-Sterne."
        ),
        "eyebrow": "Kostenloser, leichter Bildbetrachter für macOS",
        "h1": "Schneller Bildbetrachter am Mac,<br>einfach per Pfeiltaste",
        "lede": (
            "Flipic Lens ist ein schneller, kostenloser und leichter Bildbetrachter für den Mac – ohne "
            "Katalogimport. Ein beliebiges Foto doppelklicken und mit den Pfeiltasten durch den ganzen "
            "Ordner blättern: 46+ Formate (JPG, HEIC, PNG, WebP, RAW, PSD), EXIF-Daten per I, Text direkt "
            "aus Bildern kopieren, Collagen und Stapeldruck. Für Fotografen gibt es zusätzlich sofortiges "
            "RAW-Culling, 100-%-Schärfeprüfung per 0 und 1–5-Sterne-Bewertungen als Standard-XMP für "
            "Lightroom und Capture One."
        ),
        "deck_hint": "Das ist das echte Flipic-Lens-Fenster. Drücke <kbd>←</kbd><kbd>→</kbd> auf deiner Tastatur zum Blättern",
        "deck_alt": "Flipic Lens zeigt Foto {n} in einem Ordner",
        "prev": "Zurück",
        "next": "Weiter",
        "features": [
            [
                "filmstrip.webp",
                "Flipic Lens mit unterer Miniaturleiste und Navigationspfeilen",
                "Direkt von der Speicherkarte blättern, ohne Import",
                (
                    "<p>Klicke ein beliebiges Foto im Ordner doppelt an und blättere mit <kbd>→</kbd> vor oder mit "
                    "<kbd>←</kbd> zurück. Über <kbd>⇅</kbd> oben rechts (oder Rechtsklick › Sortieren nach) wechselst du "
                    "jederzeit zwischen Wie im Finder, Name, Aufnahmedatum, Hinzugefügt am, Größe oder Bewertung. "
                    "Scrolle mit Mausrad oder Trackpad frei durch den unteren Filmstreifen und nutze die Seitentasten "
                    "deiner Maus zum Bildwechsel.</p>"
                    "<p>Die nächsten Aufnahmen werden im Hintergrund vorbereitet, und Vorschauen von externen Festplatten "
                    "oder exFAT-SD-Karten landen im lokalen SSD-Cache deines Macs – beim erneuten Öffnen oder Anschließen "
                    "blätterst du fast so schnell wie lokal. Mit der <kbd>Leertaste</kbd> passt sich das Fenster exakt ans "
                    "Seitenverhältnis des Fotos an.</p>"
                ),
            ],
            [
                "zoom.webp",
                "Flipic Lens zoomt am Mauszeiger auf 100 % zur Schärfeprüfung",
                "0 gedrückt halten für die Schärfeprüfung",
                (
                    "<p>Zeige auf die Augen oder das Detail, das sitzen muss, und halte <kbd>0</kbd> gedrückt: "
                    "Flipic Lens zoomt direkt an dieser Stelle auf 100 %, sodass du sofort erkennst, ob der Fokus passt. "
                    "Lässt du los, siehst du wieder das ganze Bild. Auch Pinch- und Mausrad-Zoom zentrieren auf dem Mauszeiger.</p>"
                    "<p>Unsicher, welches Bild einer Serie schärfer ist? Drücke <kbd>C</kbd> für zwei Fotos nebeneinander "
                    "(<kbd>⇧C</kbd> für vier): Zoomen und Verschieben laufen synchron, damit du genau dieselbe Stelle vergleichst.</p>"
                ),
            ],
            [
                "inspect-suite-en.webp",
                "Flipic Lens Einzelbild-Prüfansicht mit Live-RGB-Histogramm unten links, rotem Lichter-Clipping, cyanfarbenem Fokus-Peaking, grünem Kamera-AF-Feld sowie oberer Leiste für Arbeitsbereich und Schnellsortierung",
                "Histogramm, Clipping, Fokus-Peaking &amp; AF-Feld",
                (
                    "<p>Prüfe Technik und Belichtung schon vor dem Import: Drücke <kbd>H</kbd> für ein Live-RGB- und "
                    "Luminanz-Histogramm (inkl. Tiefen- und Lichter-Clipping in %), <kbd>J</kbd> für rote Lichter- und "
                    "blaue Tiefen-Zebras, <kbd>K</kbd> für cyanfarbenes Fokus-Peaking und <kbd>A</kbd>, um das AF-Messfeld "
                    "der Kamera einzublenden.</p>"
                    "<p>Flipic Lens liest EXIF SubjectArea, XMP MWG-RS sowie AF-Metadaten aus Sony- und Fujifilm-MakerNotes "
                    "und hält alle Overlays auch bei 90°-Drehungen exakt deckungsgleich. Alle vier Prüfwerkzeuge sind komplett kostenlos.</p>"
                ),
            ],
            [
                "settings-en.webp",
                "Einstellungsfenster von Flipic Lens mit frei anpassbaren Tastaturkurzbefehlen",
                "Sterne und Markierungen, die Lightroom liest",
                (
                    "<p>Drücke <kbd>1</kbd> bis <kbd>5</kbd> für Sterne (erneutes Drücken derselben Taste löscht die Bewertung "
                    "standardmäßig wieder), <kbd>6</kbd> bis <kbd>9</kbd> für die Farbmarkierungen Rot, Gelb, Grün oder Blau "
                    "und <kbd>P</kbd> für Favoriten. Bewertungen und Farben werden als Standard-XMP (einschließlich "
                    "<code>xmp:Label</code>) gespeichert – Lightroom, Bridge und Capture One lesen sie direkt ein. "
                    "JPEG- und HEIC-Metadaten werden ohne Neukomprimierung aktualisiert; RAW-Bewertungen landen in einer "
                    "gleichnamigen .xmp-Sidecar-Datei.</p>"
                    "<p>Bist du durch, zeigt <kbd>⇧P</kbd> nur markierte Fotos (oder du filterst nach Mindestbewertung), "
                    "und mit <kbd>⇧⌘E</kbd> und „Aktuelle Filterergebnisse“ kopierst du alle Treffer in einen anderen Ordner. Jeder Kurzbefehl lässt sich in den "
                    "Einstellungen anpassen.</p>"
                ),
            ],
            [
                "cleanup-en.webp",
                "Aufräummodus in Flipic Lens gruppiert ähnliche Serienaufnahmen",
                "Serien, geschlossene Augen und Unschärfe automatisch erkannt",
                (
                    "<p>Nach einem Event drückst du <kbd>⇧⌘K</kbd> für den Aufräummodus. Flipic Lens prüft den Ordner "
                    "direkt auf deinem Mac und gruppiert ähnliche Serienaufnahmen, exakte Duplikate, geschlossene Augen "
                    "und unscharfe Bilder – das schärfste Foto jeder Gruppe wird direkt markiert.</p>"
                    "<p>Du entscheidest, was wegkommt. Nichts wird gelöscht, bevor du auf „In den Papierkorb legen“ klickst, "
                    "und mit <kbd>⌘Z</kbd> holst du es sofort zurück. Gleichnamige RAW- und JPG-Dateien werden dabei als Paar behandelt.</p>"
                ),
            ],
            [
                "exif.webp",
                "Foto-Info-Leiste in Flipic Lens mit Kamera, Objektiv und Belichtungsdaten",
                "Aufnahmedaten nur dann, wenn du sie brauchst",
                (
                    "<p>Normalerweise gehört das ganze Fenster deinem Foto. Drücke <kbd>I</kbd>, um Kamera, Objektiv, "
                    "Verschlusszeit, Blende, ISO, Aufnahmedatum, IPTC-Bildbeschreibung und Farbprofil rechts einzublenden; "
                    "das Bild rückt zur Seite, sodass nichts verdeckt wird. Mit <kbd>Esc</kbd> blendest du die Leiste wieder aus.</p>"
                    "<p>Fotos mit GPS-Daten erhalten eine kleine Karte, die erst nach Klick auf „Karte anzeigen“ geladen wird – "
                    "inklusive automatischer Koordinatenkorrektur für Aufnahmen auf dem chinesischen Festland. "
                    "iPhone-HDR-Fotos werden auf HDR-Displays in echtem HDR dargestellt.</p>"
                ),
            ],
            [
                "exif-frame-en.webp",
                "Flipic Lens EXIF-Fotorahmen um ein Santorin-Foto mit weißem Museumsrand und Aufnahmedaten SONY ILCE-7M4, FE 35mm F1.4 GM sowie 35mm f/8 1/2000s ISO 100 am unteren Rand",
                "EXIF-Fotorahmen mit einem Kurzbefehl",
                (
                    "<p>Drücke <kbd>⇧B</kbd>, um ein Foto für Instagram, dein Portfolio oder Druckvorschauen zu rahmen, "
                    "und aktiviere „Aufnahmedaten“: Kameragehäuse, Objektiv, Brennweite, Blende, Verschlusszeit, ISO "
                    "und Datum werden automatisch sauber am unteren Rand gesetzt.</p>"
                    "<p>Wähle gleichmäßige Ränder im Originalformat oder Social-Presets wie 4:5, 1:1 und 16:9 mit weißem, "
                    "schwarzem, weichgezeichnetem oder eigenem Hintergrund – der Textkontrast passt sich automatisch an. "
                    "Funktioniert beim Einzelbild, bei Exportieren unter (⌘S), Format stapelweise konvertieren und in "
                    "Pro-Export-Presets – komplett kostenlos.</p>"
                ),
            ],
        ],
        "film_feature": [
            "film-en.webp",
            "Filmlooks-Panel in Flipic Lens: zehn Vorschaukacheln des aktuellen Fotos mit Reglern für Stärke, Korn und Halation",
            "Analogfilm-Look direkt beim Durchsehen",
            (
                "<p>Mit <kbd>⇧F</kbd> öffnest du das Filmlook-Panel. Jede Vorschaukachel zeigt dein aktuelles Foto im "
                "jeweiligen Look, ein Klick schaltet um. Zur Wahl stehen zehn Stile: ein warmes Porträt, ein warmer Alltagslook, "
                "satter Diafilm, kühle Minze, feine lebendige Farben, Kinonacht, dokumentarisches Grau sowie drei Schwarzweiß-Looks.</p>"
                "<p>Über drei Regler stellst du Stärke, Korn und Halation ein. Der Look bleibt beim Weiterblättern aktiv, "
                "damit du eine ganze Serie im selben Stil beurteilen kannst. Halte <kbd>\\</kbd> für das Original, schalte den "
                "Look mit <kbd>G</kbd> ein oder aus und wechsle mit <kbd>,</kbd> und <kbd>.</kbd> zwischen den Looks.</p>"
                "<p>Geändert wird nur die Darstellung – deine Originaldateien bleiben unangetastet. Zum Sichern klickst du auf "
                "„Kopie sichern …“; Kameradaten, Beschreibung und Aufnahmeort werden übernommen. Auch Exportieren unter, "
                "Format stapelweise konvertieren und Export-Presets wenden den Look auf ganze Serien an. Videos, animierte "
                "Bilder und HDR-Fotos bleiben unverändert.</p>"
                "<p>Warmes Porträt und Klassisch S/W sind kostenlos. Die übrigen acht Looks sowie der Import eigener "
                ".cube-3D-LUTs gehören zu Pro – in der 7-tägigen Testphase funktioniert alles ohne Einschränkung.</p>"
            ),
        ],
        "wm_feature": [
            "wm-editor-en.webp",
            "Fenster für Export-Wasserzeichen in Flipic Lens: gekacheltes Text-Wasserzeichen in der Vorschau auf einem Musterausweis",
            "Wasserzeichen auf exportierte Kopien setzen",
            (
                "<p>Du verschickst eine Ausweiskopie oder Probeabzüge an Kundinnen und Kunden? Lege direkt beim Export ein "
                "Wasserzeichen über die Kopie: Text oder dein eigenes Logo, diagonal über das ganze Bild gekachelt oder "
                "einzeln an einer von neun Positionen. Größe, Deckkraft, Farbe und Winkel sind frei einstellbar.</p>"
                "<p>Drei Vorlagen sind bereits eingebaut: „Nur zur Prüfung“, „Probeabzug“ und „Signatur“. Text-Wasserzeichen "
                "unterstützen eine automatische Laufnummer <code>{index}</code> für durchnummerierte Kunden-Proofs, und für "
                "einen einzelnen Export kannst du jederzeit eine einmalige Zeile eintippen, ohne deine gespeicherte Vorlage zu ändern.</p>"
                "<p>Wähle das Wasserzeichen unter Exportieren unter (⌘S), Format stapelweise konvertieren oder – mit Pro – in "
                "Export-Presets, oder geh direkt über Ablage › Mit Wasserzeichen exportieren …. Originale werden nie verändert; "
                "Videos und animierte Bilder werden übersprungen. Ein Wasserzeichen erschwert unbefugte Weiterverwendung, "
                "verhindert sie aber nicht vollständig – verlass dich bei sensiblen Dokumenten also nicht allein darauf.</p>"
            ),
        ],
        "more_title": "Weitere Funktionen",
        "more": [
            [
                "Text in jedem Foto markieren & kopieren (kostenlos)",
                "Text im Bild wird sofort beim Öffnen erkannt: per Maus ziehen, kopieren, nachschlagen oder per Rechtsklick › Gesamten Text im Bild kopieren die ganze Seite übernehmen. Für Screenshots, Dokumente und Tabellen kannst du unter Einstellungen › Ansicht › Text das optionale ~13 MB große Erkennungsmodell laden – Tabellen lassen sich zellgenau in Numbers oder Excel einfügen. Alles läuft lokal auf deinem Mac, es wird nichts hochgeladen.",
            ],
            [
                "Schnellsortierung (⇅) + frei scrollbarer Filmstreifen",
                "Sowohl oben rechts im Betrachter (plus Rechtsklick › Sortieren nach) als auch in allen 5 Ansichten des Arbeitsbereichs findest du das ⇅-Menü für Wie im Finder, Name, Aufnahmedatum, Hinzugefügt am, Größe oder Bewertung. Über den unteren Filmstreifen scrollst du mit Mausrad oder Trackpad frei hinweg, ohne die Großansicht zu wechseln (Klick auf eine Miniatur wechselt das Bild; Maustasten 3/4 blättern ebenfalls).",
            ],
            [
                "Falsche Bildendungen erkennen & korrigieren (kostenlos)",
                "PNG- oder WebP-Dateien mit falscher .jpg-Endung zerlegen Finder-Vorschauen und lösen Fehler in Photoshop aus. Flipic Lens weist beim Öffnen per Banner und in der Foto-Info darauf hin; über Werkzeuge › Falsche Dateiendungen korrigieren… prüfst du ganze Ordner in Millisekunden und benennst Endungen verlustfrei um (inkl. .xmp/.MOV) oder wandelst sie mit weißem Hintergrund in echtes JPEG um.",
            ],
            [
                "Beschleunigtes Kaltlesen auf exFAT & externen Festplatten",
                "Auf externen HDDs, exFAT-SD-Karten und Netzlaufwerken nutzt Flipic Lens sequenzielle POSIX-Großblock-Lesevorgänge, volumenbezogene serielle I/O-Priorisierung, 4-MB-RAW-Präfixscans für eingebettete Vorschauen ohne Finder-Tag-/AppleDouble-Seeks sowie einen 500 MB großen lokalen SSD-Vorschau- und Miniatur-Cache (umschalt- und leerbar unter Einstellungen › Ansicht).",
            ],
            [
                "Standortkarte, die auch in China genau stimmt",
                "Mit I zeigen Fotos mit GPS-Daten den Aufnahmeort. Aufnahmen vom chinesischen Festland werden automatisch in das dort verwendete Karten-Koordinatensystem umgerechnet, damit die Stecknadel nicht einige hundert Meter danebenliegt; Hongkong, Macau, Taiwan und der Rest der Welt bleiben unverändert. Die Karte lädt erst, wenn du es anforderst.",
            ],
            [
                "Vierervergleich im Betrachter, 2–9 Bilder im Arbeitsbereich & Stapelexport",
                "Drücke ⇧C im Betrachter für vier Serienbilder nebeneinander mit synchronem Zoom und Verschieben; im Pro-Arbeitsbereich wählst du 2 bis 9 Fotos für einen adaptiven Mehrfachvergleich samt synchronisierter Foto-Info-Karte rechts. Betrachter und Arbeitsbereich unterstützen beide ⌘A (Alles auswählen) sowie Stapel-Exportieren unter (⌘S), Größe ändern, Wasserzeichen und Export-Presets.",
            ],
            [
                "Direkt im Editor öffnen",
                "⌘E öffnet das aktuelle Foto in Photoshop, Lightroom oder Capture One – oder direkt die gleichnamige RAW-Datei, sofern vorhanden.",
            ],
            [
                "RAW und JPG als ein Foto (Pro)",
                "Wenn du in RAW + JPG fotografierst, erscheinen beide gleichnamigen Dateien als ein einziges Bild; mit V schaltest du zwischen ihnen um. Bewerten, Markieren und Löschen greifen für das Paar.",
            ],
            [
                "Nach Kunden-Dateinamenliste filtern (Pro)",
                "Füge eine ungeordnete Liste von Dateinamen oder Bildnummern aus Chat oder E-Mail ein (Foto › Nach Dateinamenliste filtern…): Flipic Lens findet Treffer auch über Endungen hinweg (.JPG → .ARW) samt RAW+JPG-Paaren zum Filtern, Markieren oder Exportieren.",
            ],
            [
                "Eigene .cube-3D-LUTs importieren (Pro)",
                "Importiere 17/33/64/65-Punkt-.cube-3D-LUTs von Sony, Fujifilm, DaVinci Resolve oder Adobe direkt im Filmlook-Panel (⇧F) – inklusive Live-Vorschaukacheln, Stärkeregler, Export und Preset-Unterstützung.",
            ],
            [
                "Vorher-Nachher-Vergleich (Pro)",
                "Lege einen bearbeiteten Export direkt über sein Original: halte \\ gedrückt für das Original und lass los für die Bearbeitung.",
            ],
            [
                "Nach Bewertung in Ordner sortieren (Pro)",
                "Verteile den Ordner nach dem Culling in einem Schritt nach Sternen in Unterordner – oder schicke Fotos schon beim Sichten per ⌥1 bis ⌥9 in deine Lieblingsordner.",
            ],
            [
                "Immer im Vordergrund & Teilen",
                "Mit dem Pin-Symbol oben rechts bleibt das Fenster über anderen Apps – ideal für ein Referenzbild beim Retuschieren. Über „Teilen“ sendest du Fotos per AirDrop, Nachrichten oder Mail.",
            ],
            [
                "Diashow",
                "Jedes Foto bleibt 1 bis 10 Sekunden sichtbar, die Überblendzeit lässt sich einstellen. Ein Klick pausiert; in der Pause kannst du blättern und bewerten.",
            ],
            [
                "HEIC stapelweise in JPG umwandeln",
                "Konvertiere ganze Ordner in JPEG, PNG oder HEIC. Du wählst das Ziel; gleichnamige Dateien werden nie überschrieben, Originale bleiben unberührt, und du kannst jederzeit abbrechen.",
            ],
            [
                "Verlustfreie 90°-Drehung für JPG+RAW-Paare, Zuschneiden & Begradigen",
                "90°-Drehungen aktualisieren bei JPEG, HEIC und 20 Kamera-RAW-Formaten (inkl. Canon .CR3) nur das Ausrichtungs-Tag – ganz ohne Neukodierung. Bei gepaarten JPG/HEIC- und RAW-Dateien werden beide gemeinsam synchron gedreht. ⇧R schneidet zu und begradigt (RAW-Zuschnitte sichern als JPEG, ohne das RAW anzutasten).",
            ],
            [
                "IPTC-Bildbeschreibungen aus der Datei lesen",
                "Mit I erscheinen Überschrift und Beschreibung aus den IPTC-Daten ganz oben in der Infoleiste, über Urheber, Credit, Copyright, Ort und Stichwörtern. Text lässt sich markieren und kopieren, ⇧I wechselt zwischen Wichtiges und Alles. Flipic Lens liest diese Daten nur und ändert sie nicht.",
            ],
            [
                "Bildbeschreibungen lokal übersetzen",
                "Steckt eine Bildbeschreibung in einer anderen Sprache als deine Oberfläche, erscheint darunter ein Übersetzen-Button und zeigt die Übersetzung unter dem Original an. Nutzt die integrierte macOS-Übersetzung direkt auf deinem Mac (erfordert macOS 15 oder neuer).",
            ],
            [
                "Stapelumbenennung per EXIF-Vorlage & Video-Begleitdateien",
                "Benenne ganze Ordner mit den Platzhaltern {date}, {time}, {camera}, {focal}, {name} und {seq}, 5 Vorlagen und Live-Vorschau um (einfache Präfixe nummerieren weiterhin automatisch). .xmp / .MOV sowie Video-Begleitdateien von DJI (.LRF/.SRT), GoPro (.LRV/.THM) und Sony (.XML) ziehen beim Löschen, Verschieben, Kopieren und Umbenennen automatisch mit. Beim Export siehst du vorab die geschätzte Dateigröße.",
            ],
            [
                "Größenlimits, GPS & Seriennummern beim Export entfernen",
                "Exportieren unter (⌘S) und Format stapelweise konvertieren begrenzen auf Wunsch die lange Kante in Pixeln, zielen auf eine Dateigröße in MB ab und konvertieren nach sRGB. Aufnahmedaten bleiben standardmäßig erhalten, während GPS-Standort sowie Kamera- und Objektiv-Seriennummern getrennt entfernt werden können.",
            ],
            [
                "Farbmarkierungen (XMP + Finder)",
                "Drücke 6, 7, 8 oder 9 für Rot, Gelb, Grün oder Blau; erneutes Drücken entfernt die Farbe. Schreibt sowohl Finder-Tags als auch Standard-xmp:Label, damit Lightroom und Capture One sie ebenfalls erkennen.",
            ],
            [
                "Rechtsklick auf Miniaturen",
                "Wähle ein oder mehrere Fotos im Filmstreifen aus und schicke sie per Rechtsklick an deinen Editor – ist einer festgelegt, nennt der erste Eintrag Name und Anzahl. Über „Öffnen mit“ wählst du spontan eine andere App; Bewertungen, Farben, Markierungen, Kopieren, Teilen und In den Papierkorb funktionieren hier genauso.",
            ],
            [
                "Zuschneiden merkt sich das Seitenverhältnis",
                "Der nächste Zuschnitt startet mit dem zuletzt verwendeten Format – aus 3:2 im Querformat wird beim Hochformat automatisch 2:3.",
            ],
            [
                "Export-Presets (Pro)",
                "Speichere deine typischen Exporteinstellungen und liefere ganze Stapel in einem Schritt: Format, Qualität, Größenlimits, Zielordner, Dateinamenvorlage, Filmlook/LUT, Wasserzeichen und EXIF-Rahmen bleiben gemerkt. Kurzbefehle: ⌥⌘1 bis ⌥⌘9.",
            ],
            [
                "Sprachen",
                "14 Oberflächensprachen, automatisch passend zu deiner macOS-Systemsprache.",
            ],
        ],
        "vs_title": "Der Unterschied zu macOS Vorschau",
        "vs_head": ["", "Vorschau", "Flipic Lens"],
        "vs": [
            ["Nächstes Bild nach dem Öffnen eines Fotos", "Zurück in den Finder und alle markieren", "Einfach ← → drücken"],
            ["Am Mauszeiger auf 100 % zoomen", "Keine Einzeltaste", "0 drücken"],
            ["Sternebewertungen für Lightroom", "Nein", "1–5 drücken"],
            ["Serien, geschlossene Augen & Unschärfe finden", "Nein", "Aufräummodus"],
            ["RAW- und JPG-Paare gemeinsam verwalten", "Nein", "Löschen, 90°-Drehung & Aufräumen"],
            ["HEIC stapelweise in JPG umwandeln", "Ja, schrittweise exportieren", "Ganzen Ordner in einem Rutsch"],
        ],
        "keys_title": "Tastaturkurzbefehle",
        "keys": [
            ["← →", "Vorheriges / nächstes Foto"],
            ["Leertaste", "Fenster an Foto-Seitenverhältnis anpassen"],
            ["0", "Am Mauszeiger auf 100 % zoomen; halten für Kurzcheck"],
            ["I / ⇧I", "Foto-Info (Wichtiges / Alles)"],
            ["H / J / K / A", "Histogramm / Clipping / Fokus-Peaking / AF-Feld"],
            ["⇧R / ⇧B", "Zuschneiden & Begradigen / EXIF-Fotorahmen"],
            ["1–5", "1 bis 5 Sterne vergeben; erneut drücken zum Entfernen"],
            ["6–9", "Farbmarkierungen Rot, Gelb, Grün, Blau (XMP + Finder)"],
            ["C / ⇧C", "2 oder 4 Fotos synchron nebeneinander vergleichen"],
            ["⌘E", "In deiner Bildbearbeitung öffnen"],
            ["⇧⌘K", "Aufräummodus"],
            ["⇧F", "Filmlooks & .cube-LUTs"],
            ["⌘⌫", "In den Papierkorb legen"],
            ["⌘,", "Einstellungen; jeden Kurzbefehl anpassen"],
        ],
        "guides_title": "Ratgeber & Vergleiche",
        "faq": [
            [
                "Ist Flipic Lens kostenlos?",
                (
                    'Ansehen, Sternebewertungen, Markierungen, Filtern, Export, Aufräummodus und zwei Filmlooks sind kostenlos – '
                    'ohne Werbung und ohne Konto; der Code steht unter MIT-Lizenz auf GitHub. Optional gibt es '
                    '<a href="/de/pro/">Pro</a> als Einmalkauf ($12.99) mit 7-tägiger Testphase in jedem Download. '
                    'Pro ergänzt Stapel-Werkzeuge, die acht weiteren Filmlooks und ein paar Profi-Extras – die meisten '
                    'brauchen es gar nicht.'
                ),
            ],
            [
                "Ist Flipic Lens dasselbe wie Flipic im App Store?",
                (
                    "Nein. Flipic Lens hieß früher Flipic (und davor PixDeck) und ist eine Mac-App zum Fotos aussortieren. "
                    "„Flipic: Photo Organizer“ im App Store ist eine iPhone-App eines anderen Entwicklers. "
                    "Im November 2026 haben wir die App zur klaren Unterscheidung in Flipic Lens umbenannt; "
                    "Download-Links, Lizenzschlüssel und Einstellungen bleiben unverändert."
                ),
            ],
            [
                "Gibt es Flipic Lens auch im Mac App Store?",
                (
                    'Ja. Suche im <a href="https://apps.apple.com/app/id6829623097">Mac App Store</a> nach Flipic Lens'
                    f"{store_former}. Der Download ist kostenlos (nicht auf dem chinesischen Festland verfügbar). "
                    "Neuinstallationen enthalten eine 7-tägige kostenlose Pro-Vorschau ohne Zahlungsangaben und wechseln am 8. Tag "
                    "automatisch zurück zur dauerhaft kostenlosen Version; Pro gibt es dort über Apple als Monats-, Jahresabo oder Einmalkauf. "
                    "Die Abrechnung ist von der Website-Version getrennt: Ein Lizenzschlüssel von flipic.app funktioniert nicht in der "
                    "App-Store-Version, und ein App-Store-Kauf gilt nicht für die Website-Version."
                ),
            ],
            [
                "Ist der Download sicher?",
                (
                    "Die App ist mit einer Apple Developer ID signiert und von Apple notarisiert; macOS prüft sie bei der Installation. "
                    "Flipic Lens braucht kein Konto und lässt alle Fotos lokal auf deinem Mac."
                ),
            ],
            [
                "Kann Flipic Lens Lightroom beim Aussortieren ersetzen?",
                (
                    "Beim Aussortieren ja, bei der Bildbearbeitung nein. Blättere in Flipic Lens durch den Ordner, prüfe die Schärfe, "
                    "vergib Sterne, markiere Favoriten und lösche Ausschuss – Lightroom oder Capture One übernehmen die Bewertungen "
                    "direkt. Bearbeitet wird weiterhin in deinem gewohnten Programm; ⌘E öffnet das aktuelle Foto direkt dort."
                ),
            ],
            [
                "Wie unterscheidet sich Flipic Lens von Bridge, Photo Mechanic oder Lightroom?",
                (
                    "Bridge ist ein Asset- und Metadaten-Browser, Photo Mechanic glänzt bei Ingest, IPTC und Versand, "
                    "und Lightroom Classic arbeitet über einen importierten Katalog. Flipic Lens übernimmt die katalogfreie "
                    "Vorauswahl: Ordner öffnen, blättern, Schärfe prüfen, bewerten, markieren, aufräumen – und nur die Treffer "
                    'an deinen Editor übergeben. Mehr im <a href="/de/compare/">vollständigen Vergleich</a>.'
                ),
            ],
            [
                "Kann ich gespeicherte IPTC-Bildbeschreibungen auslesen?",
                (
                    "Ja. Drücke I, und die in der Datei gespeicherte Überschrift (IPTC Headline) und Beschreibung (IPTC Description) "
                    "stehen ganz oben in der Foto-Info, gefolgt von Urheber, Credit, Copyright, Ort und Stichwörtern. "
                    "Der Text lässt sich markieren und kopieren, Links sind anklickbar, und ⇧I wechselt zwischen Wichtiges und Alles. "
                    "Bei fremdsprachigen Texten übersetzt ein Button darunter direkt lokal über macOS (ab macOS 15), ohne Daten an "
                    "einen Server zu senden. Flipic Lens liest IPTC-Daten nur und ändert sie nicht. Details findest du im "
                    '<a href="/de/guides/read-iptc-caption-mac/">Ratgeber zum Lesen von IPTC-Texten am Mac</a>.'
                ),
            ],
            [
                "Warum liegt der Standort auf der Karte manchmal einige hundert Meter daneben?",
                (
                    "Auf dem chinesischen Festland nutzen Karten ein anderes Koordinatensystem als die in Fotos gespeicherten "
                    "Standard-GPS-Werte, sodass eine unveränderte Stecknadel einige hundert Meter versetzt erscheint. "
                    "Flipic Lens rechnet die Koordinaten für dort entstandene Fotos vor dem Setzen der Nadel und beim Öffnen in "
                    "Apple Karten automatisch um. Die als Text angezeigten Koordinaten bleiben unverändert die Originalwerte aus der Datei."
                ),
            ],
            [
                "Wie zeige ich auf dem Mac einfach das nächste Bild im Ordner an?",
                (
                    "Klicke ein beliebiges Bild in Flipic Lens doppelt an und drücke die Pfeiltaste nach rechts für das nächste "
                    "oder nach links für das vorherige Foto – quer durch den gesamten Ordner."
                ),
            ],
            [
                "Wie mache ich Flipic Lens zu meinem Standard-Bildbetrachter?",
                (
                    "Öffne die Einstellungen (⌘,) und klicke unter Allgemein auf „Als Standard festlegen“ – alle gängigen "
                    "Bildformate und Kamera-RAWs werden in einem Rutsch umgestellt."
                ),
            ],
            [
                "Kann ich viele Fotos gleichzeitig im Raster sehen?",
                (
                    "Die kostenlose Version bietet den frei scrollbaren unteren Filmstreifen, Einzelbild-Histogramm (H), "
                    "Clipping-Zebras (J), Fokus-Peaking (K), Kamera-AF-Feld (A) und Schnellsortierung (⇅). "
                    "Pro ergänzt den Arbeitsbereich (⌥⌘B): ein Projekt pro Shooting mit einklappbarer Seitenleiste (⌃⌘S), "
                    "Live-Zählern je Sternstufe, fünf Ansichten inklusive Filmstreifen (T) und 2–9-Foto-Vergleich sowie einer "
                    "kompakten Foto-Info-Karte rechts (I) – mit 7 Tagen Testphase in jedem Download."
                ),
            ],
            [
                "Ist Flipic Lens auch bei Fotos auf externen Festplatten schnell?",
                (
                    "Für externe Festplatten, SD-Karten und Netzlaufwerke legt Flipic Lens bildschirmgroße Vorschauen und Miniaturen "
                    "auf deiner internen Mac-SSD ab (bis 500 MB mit automatischer LRU-Bereinigung; umschalt- und leerbar unter "
                    "Einstellungen › Ansicht › Externe Laufwerke), liest bei RAW-Dateien nur die ersten 4 MB für eingebettete "
                    "Vorschauen und nutzt auf langsamen Laufwerken serielle Einzelspur-I/O. Beim erneuten Öffnen oder Anschließen "
                    "läuft das Blättern fast wie lokal; der 100-%-Zoom liest immer die Originaldatei. Siehe auch "
                    '<a href="/de/guides/fast-photo-viewer-external-hard-drive-mac/">warum Fotos von externen Festplatten am Mac langsam öffnen</a>.'
                ),
            ],
            [
                "Welche Bild- und RAW-Formate werden unterstützt?",
                (
                    "JPEG, PNG, HEIC, WebP, animiertes GIF, TIFF, AVIF, JPEG XL (ab macOS 14) sowie Kamera-RAWs "
                    "von Sony, Canon, Nikon, Fujifilm und weiteren Herstellern."
                ),
            ],
            [
                "Läuft Flipic Lens auch auf Intel-Macs?",
                "Ja. Flipic Lens ist eine Universal-App für Apple Silicon und Intel und benötigt macOS 12 oder neuer.",
            ],
        ],
        "wm_faq": [
            [
                "Kann ich exportierte Fotos mit einem Wasserzeichen versehen?",
                (
                    "Ja, und das ist kostenlos. Wähle ein Wasserzeichen unter Exportieren unter (⌘S) oder Format stapelweise "
                    "konvertieren, oder nutze Ablage › Mit Wasserzeichen exportieren …. Möglich sind Text oder ein eigenes Bild, "
                    "gekachelt oder an einer von neun Positionen, mit einstellbarer Größe, Deckkraft, Farbe und Drehung. "
                    "Originale bleiben unangetastet, Videos und animierte Bilder werden übersprungen. Ein Wasserzeichen erschwert "
                    "unerlaubte Nutzung, verhindert sie aber nicht vollständig."
                ),
            ]
        ],
        "end": "Flipic Lens laden",
    }

    HOME_PRO = (
        "Reicht die kostenlose Version?",
        (
            "Ja. Alles oben Genannte – schnelles Blättern, Prüf-Overlays, Sternebewertungen, EXIF-Fotorahmen und "
            "Stapel-Werkzeuge – ist kostenlos und bleibt es auch. Wenn du regelmäßig Hunderte oder Tausende Fotos pro "
            "Shooting aussortierst, wirf einen Blick auf Pro: Es ergänzt den Arbeitsbereich mit 5 Ansichten (inkl. "
            "2–9-Foto-Vergleich und angedockter Foto-Info-Karte), Zoom auf die Augen, Abgleich mit Kunden-Dateilisten, "
            "eigene .cube-3D-LUTs, die acht weiteren Filmlooks und Export-Presets – als fairer Einmalkauf."
        ),
        "/de/pro/",
        "Ansehen, was Pro zusätzlich bietet",
    )

    WAITLIST = {
        "h": "Wünschst du dir eine Windows-Version?",
        "p": (
            "Flipic Lens läuft derzeit nur auf dem Mac. Es gibt noch keine Windows-Version und auch kein Versprechen dafür. "
            "Wenn du sie nutzen würdest, trag deine E-Mail ein. Kommen genug Rückmeldungen zusammen, bauen wir sie "
            "und schicken dir genau eine E-Mail, sobald sie fertig ist. Für nichts sonst nutzen wir die Adresse."
        ),
        "label": "E-Mail",
        "ph": "Deine E-Mail-Adresse",
        "btn": "Benachrichtigen",
        "link": "Auf Windows unterwegs?",
        "sending": "Wird gesendet",
        "ok": "Notiert. Wir melden uns, falls eine Windows-Version entsteht.",
        "invalid": "Diese E-Mail-Adresse sieht nicht gültig aus. Bitte prüfe sie noch einmal.",
        "error": "Das hat gerade nicht geklappt. Bitte versuch es gleich noch einmal.",
        "busy": "Heute gab es zu viele Einträge. Bitte versuch es morgen wieder.",
        "nojs": "Zum Absenden muss JavaScript aktiviert sein.",
    }

    VOICES = {
        "title": "Was Nutzerinnen und Nutzer sagen",
        "note": (
            "Aus dem Chinesischen übersetzt. Den Originalwortlaut findest du auf der "
            '<a href="/#voices" hreflang="zh-CN">chinesischen Seite</a>.'
        ),
        "items": [
            [
                "Ich habe dem Entwickler ein paar Funktionswünsche geschickt, und zwei, drei Tage später waren sie schon eingebaut. Echt stark! … Für Fotografen oder Designer ist das gerade vielleicht der beste kostenlose Bildbetrachter.",
                "Aus einer Empfehlung auf Xiaohongshu (RedNote)",
            ],
            [
                "Die App ist für mich schon verdammt nah an perfekt. Mir fällt wirklich nichts ein, was man noch dringend verbessern müsste.",
                "Fotograf",
            ],
            [
                "Deine App ist die stärkste, die ich je benutzt habe.",
                "Journalist",
            ],
            [
                "Ich habe 170.000 Fotos geöffnet und es hat nicht einmal geruckelt. Wahnsinn.",
                "Nutzer mit 170.000 Fotos auf einer externen Festplatte",
            ],
            [
                "Im Grunde eine deutlich aufgebohrte Version des alten Picasa-Bildbetrachters von Windows.",
                "Nutzer auf Xiaohongshu (RedNote)",
            ],
            [
                "Sehr schlank und angenehm zu bedienen. Neben Drehen und Zuschneiden zoomt das Mausrad direkt ins Bild – und installiert ist die ganze App nur 11,5 MB groß.",
                "Aus einer Empfehlung auf Xiaohongshu (RedNote)",
            ],
        ],
    }

    PRO = {
        "path": "/de/pro/",
        "title": "Flipic Lens Pro: Stapel-Werkzeuge für großes Foto-Culling",
        "desc": (
            "Das kostenlose Flipic Lens reicht den meisten. Pro ergänzt den Arbeitsbereich für deine Shootings, "
            "Zoom auf die Augen, lokale Inhalts- und Textsuche sowie Vorher-Nachher-Vergleich. "
            "Einmalkauf, 7 Tage Testphase in jedem Download."
        ),
        "eyebrow": "Für Fotografinnen und Fotografen, die viel aussortieren",
        "h1": "Flipic Lens Pro",
        "lede": (
            "Ein paar gezielte Werkzeuge für alle, die pro Shooting Hunderte oder Tausende Fotos durchgehen. "
            "Einmalkauf – und jeder Download enthält eine 7-tägige Testphase."
        ),
        "try": "Laden und 7 Tage testen",
        "hero_alt": (
            "Flipic Lens Pro Arbeitsbereich (Workbench): einklappbare Shooting-Projektliste links, "
            "Filmstreifen-Ansicht mit Live-Sternzählern und ⇅-Schnellsortierung in der Mitte sowie "
            "kompakte Foto-Info-Karte rechts mit RGB-Histogramm, Kamera-/Objektiv-EXIF und Karte"
        ),
        "honest_title": "Vorweg: Den meisten reicht die kostenlose Version",
        "honest": [
            "Schnelles Blättern, sofortige RAW-Vorschauen, Histogramm/Peaking/AF-Prüfung, EXIF-Fotorahmen, Sternebewertungen, Markierungen, Sternfilter, Export in einen Ordner, Parallelvergleich und der Aufräummodus für Serien oder unscharfe Bilder sind kostenlos, Open Source – und nichts davon wird jemals kostenpflichtig.",
            "Pro richtet sich an alle, die regelmäßig Hunderte oder Tausende Aufnahmen pro Termin sichten. Wenn du vor allem Fotos ansiehst und ab und zu eine kleine Auswahl triffst, brauchst du Pro nicht zu kaufen. Die Pro-Einnahmen finanzieren die Weiterentwicklung von Flipic Lens – und die kostenlose Version bekommt die Updates natürlich weiter mit.",
        ],
        "skip_title": "Pro brauchst du nicht, wenn du",
        "skip": [
            "einfach nur ein Foto doppelklicken und per Pfeiltasten durch den Ordner blättern willst",
            "hin und wieder ein paar Fotos mit Sternen markierst und in einen Ordner exportierst",
            "doppelte oder verwackelte Handyfotos aussortieren möchtest",
        ],
        "workbench": {
            "h": "Arbeitsbereich (Workbench): 5 Ansichten &amp; eine Foto-Info-Karte auf einen Blick",
            "body": [
                (
                    "Ein eigenes Fenster für deine Shootings (Fenster › Arbeitsbereich oder <kbd>⌥⌘B</kbd>). "
                    "Jeder Shooting-Ordner links ist ein Projekt, das du anpinnen, gruppieren, farbig markieren "
                    "und im Status Offen, In Auswahl oder Geliefert führen kannst – per <kbd>⌃⌘S</kbd> klappst "
                    "du die Seitenleiste jederzeit weg."
                ),
                (
                    "Wechsle frei zwischen fünf Ansichten: Raster, Raster + Vorschau, Filmstreifen (<kbd>T</kbd>, "
                    "mit freiem horizontalem Mausrad- und Trackpad-Scrollen in der unteren Leiste), Einzeln sowie "
                    "2–9-Foto-Vergleich. Live-Zähler je Sternstufe (★1–★5) filtern mit einem Klick exakt nach Bewertung, "
                    "<kbd>⇅</kbd> ändert die Sortierung sofort, und <kbd>ⓘ</kbd> bzw. <kbd>I</kbd> dockt rechts eine "
                    "vollständige Foto-Info-Karte an (RGB-Histogramm, Kamera-/Objektiv-EXIF, IPTC + Übersetzung und "
                    "Karte auf einem Bildschirm; bei schmalen Fenstern automatisch schwebend). Inklusive <kbd>⌘A</kbd> "
                    "Alles auswählen sowie Stapel-Exportieren unter (<kbd>⌘S</kbd>), Größe ändern, Wasserzeichen und Export-Presets."
                ),
                (
                    "Filtere mit einem Klick nach Markiert, Geschlossene Augen, Unscharf oder Serien: "
                    "„Geschlossene Augen“ isoliert sofort alle Blinzler und rahmt das erkannte Gesicht ein."
                ),
            ],
            "img": "pro-closed-eyes-en.webp",
            "alt": "Arbeitsbereich gefiltert nach Geschlossene Augen: vier Fotos bleiben übrig, jedes Gesicht mit geschlossenen Augen ist orange eingerahmt",
        },
        "compare": {
            "h": "2 bis 9 Fotos direkt nebeneinander vergleichen",
            "body": (
                "Markiere 2 bis 9 Aufnahmen einer Serie im Arbeitsbereich und vergleiche sie in einem adaptiven, "
                "randlosen Raster (5 Fotos verteilen sich ohne Platzverlust auf 3 oben und 2 unten). "
                "Zoome, verschiebe und drücke <kbd>E</kbd>, um in allen Kacheln synchron auf die Augen zu zoomen; "
                "wechsle den Fokus mit <kbd>Tab</kbd> oder den Pfeiltasten zum Bewerten und Markieren, während "
                "Foto-Info-Karte und RGB-Histogramm rechts live dem aktiven Bild folgen."
            ),
            "img": "pro-compare-en.webp",
            "alt": "Flipic Lens Pro Arbeitsbereich beim Vergleich von fünf Santorin-Fotos (drei oben, zwei in voller Breite unten), rechts die angedockte Foto-Info-Karte passend zum weiß umrandeten aktiven Foto",
        },
        "eyes": {
            "h": "Zoom direkt auf die Augen",
            "body": (
                "Drücke <kbd>E</kbd>, und Flipic Lens springt sofort auf den Bereich zwischen den Augen deines Motivs. "
                "Beim Weiterblättern bleibt der Ausschnitt erhalten – perfekt, um die Schärfe durch eine ganze Serie zu prüfen."
            ),
            "shots": [
                ["pro-eyes-fit.webp", "Eine Braut, ans Fenster angepasst", "Ganzes Foto"],
                ["pro-eyes-zoom.webp", "Nach Drücken von E, direkt auf die Augen der Braut gezoomt", "Nach Drücken von E"],
            ],
        },
        "search": {
            "h": "Fotos nach ihrem Inhalt finden",
            "body": [
                (
                    "Drücke <kbd>⌘F</kbd> und tippe „cat“, „beach“ oder „night“ ein, um passende Aufnahmen im Ordner "
                    "herauszufiltern. Der Filmstreifen zeigt dann nur noch die Treffer."
                ),
                (
                    "Nach einem einmaligen 141-MB-Download in den Einstellungen findest du auch bestimmte Rassen oder "
                    "ganze Phrasen (am treffsichersten auf Chinesisch). Die Erkennung läuft komplett lokal auf deinem Mac; "
                    "nichts wird hochgeladen."
                ),
            ],
            "img": "pro-search-en.webp",
            "alt": "Suche nach „cat“ in einem Ordner mit Katzen, Hunden und Essen; im Filmstreifen bleiben nur die Katzen übrig",
        },
        "text": {
            "h": "Fotos über den Text im Bild finden",
            "body": [
                (
                    "Suche nach „invoice“, „meeting notes“ oder „WiFi password“, und Fotos mit genau diesen Wörtern "
                    "erscheinen zuerst. Ideal für abfotografierte Speisekarten, Schilder, Notizen und Belege – ganz ohne Durchblättern."
                )
            ],
            "img": "pro-text-en.webp",
            "alt": "Die Suche nach „invoice“ findet direkt das Foto einer gedruckten Rechnung",
        },
        "ba": {
            "h": "Vorher &amp; Nachher",
            "body": (
                "Original und bearbeitete Version liegen exakt übereinander. Halte <kbd>\\</kbd> für das Original und "
                "lass los für deine Bearbeitung. Alternativ ziehst du eine Trennlinie quer durchs Bild oder regelst "
                "die Deckkraft. Flipic Lens erkennt Paare automatisch am Dateinamen – etwa IMG_1234.RAF und "
                "IMG_1234-Edit.jpg oder gleichnamige Dateien in einem Export-Ordner."
            ),
            "img": "pro-before-after-en.webp",
            "alt": "Vorher-Nachher-Splitansicht: links das Original, rechts eine hellere, kühlere Bearbeitung",
        },
        "film": {
            "h": "Alle zehn Filmlooks + eigene .cube-3D-LUTs",
            "body": [
                (
                    "Von den zehn integrierten Stilen im Filmlook-Panel sind Warmes Porträt und Klassisch S/W kostenlos. "
                    "Die übrigen acht gehören zu Pro: Warm im Alltag, Satter Dia-Look, Kühle Minze, Feine Farbe, "
                    "Kinonacht, Dokumentarisches Grau, Weiches S/W und Grobkörniges S/W. Außerdem importiert Pro deine "
                    "eigenen 3D-<code>.cube</code>-LUTs (17/33/64/65-Punkt-Dateien aus Sony, Fujifilm, DaVinci Resolve "
                    "oder Adobe; Raster über 64 werden automatisch neu gesampelt). In der 7-tägigen Testphase steht alles offen."
                ),
                (
                    "Mit <kbd>⇧F</kbd> öffnest du das Panel. Stärke, Korn und Halation sind regelbar, der Look bleibt "
                    "beim Blättern aktiv und deine Originale bleiben unberührt. Kopie sichern, Exportieren unter (⌘S), "
                    "Format stapelweise konvertieren und Export-Presets unterstützen integrierte Looks ebenso wie importierte .cube-LUTs."
                ),
            ],
            "img": "film-en.webp",
            "alt": "Filmlook-Panel: zehn Vorschaukacheln des aktuellen Fotos über Reglern für Stärke, Korn und Halation",
        },
        "small_title": "Und außerdem",
        "small": [
            [
                "Nach Kunden-Dateinamenliste filtern",
                "Füge eine ungeordnete Liste von Bildnamen oder Endziffern aus Chat oder E-Mail ein (Foto › Nach Dateinamenliste filtern…): Treffer werden auch über Dateiendungen hinweg (.JPG → .ARW/RAW) samt RAW+JPG-Paaren gefunden, damit du sofort filtern, markieren oder Originale exportieren kannst.",
            ],
            [
                "Export-Presets",
                "Speichere deine wiederkehrenden Exporteinstellungen und liefere ganze Stapel in einem Schritt per ⌥⌘1 bis ⌥⌘9. Neben Format, Qualität, Größenlimits und Dateinamenvorlage kann ein Preset auch Filmlook/LUT sowie EXIF-Rahmen{wm} enthalten.",
            ],
            [
                "JPG und RAW als ein Foto anzeigen",
                "Speichert deine Kamera JPG und RAW parallel, erscheint jedes Paar als ein einziges Foto – die Bildzahl verdoppelt sich nicht. Mit V schaltest du um; Bewerten, Markieren, Exportieren und Löschen gelten fürs ganze Paar.",
            ],
            [
                "Nach Bewertung in Ordner sortieren",
                "Nach dem Culling kopierst oder verschiebst du den Ordner in einem Rutsch in Unterordner wie „5 Sterne“ und „4 Sterne“.",
            ],
            [
                "Favoritenordner",
                "Lege bis zu neun Zielordner fest und schicke das aktuelle Foto beim Sichten direkt per ⌥1 bis ⌥9 dorthin (kopieren oder verschieben).",
            ],
            [
                "Nicht ausgewählte Fotos löschen",
                "Nach dem Markieren oder Bewerten legst du alle übrigen Bilder auf einmal in den Papierkorb – und holst sie bei Bedarf sofort zurück.",
            ],
            [
                "Mehrere Fotos gleichzeitig im Editor öffnen",
                "Öffne deine gefilterte Auswahl gesammelt in Lightroom, Photoshop oder Capture One – automatisch mit der RAW-Datei, wenn eine vorhanden ist.",
            ],
            [
                "Gleichnamige Begleitdateien",
                "Bestimme selbst, welche gleichnamigen Dateien beim Kopieren, Verschieben oder Löschen mitziehen – etwa xmp-, dop- und pp3-Sidecars oder JPG und RAW.",
            ],
        ],
        "buy": "Pro kaufen",
        "price_note": (
            "Einmalkauf inklusive künftiger Updates. Deinen Schlüssel erhältst du direkt nach dem Kauf. "
            "Kein Konto nötig. Gültig für deine eigene Nutzung auf bis zu 2 deiner eigenen Macs."
        ),
        "trial": "Jeder Download enthält 7 Tage Pro-Testphase; danach laufen alle kostenlosen Funktionen einfach weiter.",
        "free_title": "Kostenlos und Pro im Überblick",
        "free_head": ["Funktion", "Kostenlos", "Pro"],
        "free_rows": [
            ["Blättern, sofortige RAW-Vorschau, SSD-Cache für externe Platten, HDR, Diashow", "Ja", "Ja"],
            ["Histogramm (H), Clipping (J), Fokus-Peaking (K), AF-Feld (A)", "Ja", "Ja"],
            ["Sternebewertungen, Farbmarkierungen (XMP + Finder), Markierungen, Filter", "Ja", "Ja"],
            ["In Ordner exportieren, EXIF-Fotorahmen, Parallelvergleich, Aufräummodus", "Ja", "Ja"],
            ["Stapelkonvertierung, EXIF-Umbenennung, Wasserzeichen & Seriennummern entfernen", "Ja", "Ja"],
            ["Arbeitsbereich (5 Ansichten, 2–9-Vergleich, Foto-Info-Karte)", "", "Ja"],
            ["Zoom auf die Augen", "", "Ja"],
            ["Fotos nach Inhalt oder Text im Bild suchen", "", "Ja"],
            ["Nach Kunden-Dateinamenliste filtern", "", "Ja"],
            ["Vorher & Nachher", "", "Ja"],
            ["JPG und RAW zusammenführen", "", "Ja"],
            ["Nach Bewertung in Ordner sortieren", "", "Ja"],
            ["Favoritenordner ⌥1–⌥9", "", "Ja"],
            ["Nicht ausgewählte Fotos in einem Rutsch löschen", "", "Ja"],
            ["Ganze Auswahl an den Editor senden", "", "Ja"],
            ["Eigene verknüpfte Begleitdateien", "", "Ja"],
            ["Filmlooks: Warmes Porträt, Klassisch S/W", "Ja", "Ja"],
            ["Filmlooks: die acht weiteren + eigene .cube-3D-LUTs", "", "Ja"],
            ["Export-Presets", "", "Ja"],
        ],
        "faq": [
            [
                "Wie aktiviere ich Pro?",
                "Die Bestätigungsseite nach dem Kauf zeigt deinen Schlüssel und einen Button „In Flipic Lens aktivieren“. Alternativ kopierst du den Schlüssel einfach in Flipic Lens › Einstellungen › Pro.",
            ],
            [
                "Braucht Pro eine Internetverbindung?",
                "Nur bei der ersten Aktivierung, um den Schlüssel an diesen Mac zu binden – übertragen werden lediglich Hashes von Bestellnummer und Geräte-ID. Danach läuft alles offline und prüft nur gelegentlich nach; nach sehr langer Offline-Zeit (60 Tage) reicht einmal kurz online gehen zur Wiederherstellung.",
            ],
            [
                "Auf wie vielen Macs darf ich den Schlüssel nutzen?",
                "Ein Schlüssel gilt für deine persönliche Nutzung auf bis zu 2 eigenen Macs. Beim Mac-Wechsel deaktivierst du ihn auf dem alten Gerät unter Einstellungen › Pro, um den Platz freizugeben. Ist der alte Mac defekt, schreib uns einfach über Über Flipic › Feedback senden in der App, dann setzen wir den Slot zurück.",
            ],
            [
                "Ich habe meinen Schlüssel verloren",
                'Nutze <a href="https://pay.flipic.app/recover?lang=en">Schlüssel wiederherstellen</a> mit deiner Kauf-E-Mail und den letzten vier Ziffern deiner Karte.',
            ],
            [
                "Ich habe Flipic Lens aus dem Mac App Store. Funktioniert ein Schlüssel von hier?",
                (
                    'Nein. In der <a href="https://apps.apple.com/app/id6829623097">Mac-App-Store-Version</a> wird Pro '
                    "über Apple direkt in der App gekauft (monatlich, jährlich oder einmalig) und ist von den Lizenzschlüsseln "
                    "auf flipic.app getrennt – beides lässt sich nicht übertragen. Für einen Website-Schlüssel lade einfach die "
                    "Version direkt von dieser Seite."
                ),
            ],
            [
                "Bleibt Flipic Lens trotzdem Open Source?",
                "Ja. Der eigentliche Bildbetrachter und alle Culling-Kernfunktionen bleiben unter MIT-Lizenz Open Source. Der Pro-Code liegt nicht im öffentlichen Repository.",
            ],
        ],
    }

    GUIDES = [
        {
            "path": "/de/compare/",
            "title": "Mac-Bildbetrachter und Culling-Tools im Vergleich",
            "short": "Mac-Fototools im Vergleich",
            "desc": (
                "Vergleich von Flipic Lens, macOS Vorschau, Fotos, Adobe Bridge, Photo Mechanic, FastRawViewer, "
                "XnView MP, ApolloOne, FlowVision und Lightroom Classic nach Preismodell und Einsatzzweck."
            ),
            "summary": "Überblick über Bildbetrachter, Culling-Apps und Katalog-Tools für den Mac",
            "body": (
                "<p>Es gibt nicht die eine App, die zu jedem Mac-Fotoworkflow passt. Diese Tabelle dient als Landkarte: "
                "Suche nach deiner konkreten Aufgabe aus und springe dann in den Detailvergleich. Flipic Lens ist für "
                "schnelles, katalogfreies Aussortieren per Pfeiltasten gebaut; die anderen Programme spielen ihre Stärken aus, "
                "sobald Katalogverwaltung, tiefe Metadaten, reine Sensor-RAW-Analyse oder ein Liefer-Workflow dazukommen.</p>\n"
                "<table><thead><tr><th>Tool</th><th>Preismodell</th><th>Import / Bibliothek</th><th>Am besten geeignet für</th></tr></thead><tbody>"
                '<tr><td><a href="/de/">Flipic Lens</a></td><td>Kostenlos; optionaler Pro-Einmalkauf</td><td>Kein Import; liest direkt den Ordner</td><td>Schnelles, katalogfreies Aussortieren per Pfeiltasten, XMP-Sterne, Markierungen und Aufräummodus.</td></tr>'
                '<tr><td><a href="/de/guides/mac-preview-next-image/">Vorschau (Preview)</a></td><td>In macOS enthalten</td><td>Keine Bibliothek; öffnet einzelne Dateien</td><td>Ein paar Bilder oder PDFs ansehen und kommentieren – nicht zum Durchblättern ganzer Ordner.</td></tr>'
                '<tr><td><a href="https://support.apple.com/guide/photos/welcome/mac">Apple Fotos</a></td><td>In macOS enthalten</td><td>Importiert in eine Mediathek</td><td>Persönliche Fotomediathek über Apple-Geräte hinweg, kein Culling-Werkzeug.</td></tr>'
                '<tr><td><a href="/de/guides/adobe-bridge-alternative-mac/">Adobe Bridge</a></td><td>Kostenlos</td><td>Ordnerbrowser; optionaler Photo Downloader</td><td>Metadaten, Stichwörter, Camera Raw und Adobe-Stapelverarbeitung.</td></tr>'
                '<tr><td><a href="/de/guides/photo-mechanic-alternative-mac/">Photo Mechanic</a></td><td>Kostenpflichtig (Abo oder Dauerlizenz)</td><td>Ordnerbasiert; optionaler Ingest; Plus ergänzt Katalog</td><td>High-Volume-Ingest, IPTC-Verschlagwortung und schnellen Versand.</td></tr>'
                '<tr><td><a href="/de/guides/fastrawviewer-alternative-mac/">FastRawViewer</a></td><td>Kostenpflichtige Lizenz</td><td>Kein Katalog; liest Ordner direkt</td><td>Echtes Sensor-RAW-Histogramm, Belichtungsreserven und Fokus-Peaking.</td></tr>'
                '<tr><td><a href="/de/guides/xnview-mp-alternative-mac/">XnView MP</a></td><td>Privat &amp; nicht-kommerziell kostenlos; kommerziell kostenpflichtig</td><td>Ordnerbrowser; optionaler Katalog</td><td>Riesige Formatliste, Stapelkonvertierung und plattformübergreifendes Arbeiten.</td></tr>'
                '<tr><td><a href="/de/guides/apolloone-alternative/">ApolloOne</a></td><td>Kostenlose Version; kostenpflichtige Max Edition</td><td>Kein Import; liest Ordner</td><td>Mac-native Metadaten, HDR, Stapel, geteilte Ansicht und schnelle Korrekturen.</td></tr>'
                '<tr><td><a href="/de/guides/flowvision-alternative/">FlowVision</a></td><td>Kostenlos, Open Source (GPL-3.0)</td><td>Ordnerbrowser</td><td>Wasserfall- oder Raster-Ansicht für Fotos und Videos.</td></tr>'
                '<tr><td><a href="/de/guides/cull-before-lightroom/">Lightroom Classic</a></td><td>Abo</td><td>Erfordert Import in einen Katalog</td><td>RAW-Entwicklung, Bearbeitung und langfristige Katalogverwaltung.</td></tr>'
                "</tbody></table>\n"
                "<h2>Kurzentscheidung nach Workflow</h2>\n"
                "<ul>"
                "<li><strong>Einfach Ordner öffnen und aussortieren:</strong> Flipic Lens – ohne Import, mit Standard-XMP-Sternen. macOS Vorschau öffnet zwar Einzeldateien, blättert aber nicht selbstständig durch den Ordner.</li>"
                "<li><strong>Metadaten, Stichwörter oder Adobe-Stapelaufgaben:</strong> Adobe Bridge.</li>"
                "<li><strong>Karten-Ingest unter Zeitdruck, IPTC und Versand:</strong> Photo Mechanic.</li>"
                "</ul>\n"
                "<p><strong>Sensor-RAW-Histogramm, Belichtungsreserven und Fokus-Peaking:</strong> FastRawViewer.<br>"
                "<strong>Extrem viele Formate, Stapelkonvertierung oder Linux:</strong> XnView MP.<br>"
                "<strong>Mac-native Metadaten, HDR, Stacks und schnelle Korrekturen:</strong> ApolloOne.<br>"
                "<strong>Wasserfall- oder Raster-Ansicht samt Video:</strong> FlowVision.<br>"
                "<strong>RAW-Entwicklung und langfristiger Katalog:</strong> Lightroom Classic.</p>\n"
                "<h2>Was Flipic Lens abdeckt (Stand Version 1.0.87)</h2>\n"
                f"<p>Flipic Lens liest jeden geöffneten Ordner direkt ohne Import: ein Foto doppelklicken und mit den Pfeiltasten "
                "blättern. Halte <kbd>0</kbd> gedrückt für 100-%-Zoom am Mauszeiger, drücke <kbd>C</kbd> oder <kbd>⇧C</kbd> für "
                "zwei bzw. vier Bilder im synchronen Vergleich, <kbd>H</kbd>/<kbd>J</kbd>/<kbd>K</kbd>/<kbd>A</kbd> für Histogramm, "
                "Clipping, Fokus-Peaking und Kamera-AF-Feld, <kbd>1</kbd> bis <kbd>5</kbd> zum Bewerten (optional geschützt gegen "
                "versehentliches Zurücksetzen bei doppeltem Tastendruck), <kbd>6</kbd> bis <kbd>9</kbd> (inkl. Ziffernblock) für "
                "Farbmarkierungen, <kbd>P</kbd> für Favoriten, <kbd>⇧D</kbd> für den sofortigen Datumsfilter sowie chronologisches "
                "<kbd>⌘Z</kbd> Widerrufen / <kbd>⇧⌘Z</kbd> Wiederholen über Sterne, Farben, Markierungen, Drehungen und Papierkorb hinweg. "
                "Über „In Ordner exportieren“ wählst du gezielt einzelne RAW-/JPG-Formate (etwa CR3, ARW oder JPG plus optionale "
                "<code>.xmp</code>-Dateien) inklusive Live-Fortschrittsbalken und Abbrechen. Auf externen exFAT-/NTFS-Platten listen "
                "Ordner mit 50.000 Fotos in unter einer Sekunde und 170.000 Fotos öffnen im Pro-Arbeitsbereich in rund 2 Sekunden, "
                "unterstützt von einem 500 MB großen lokalen SSD-Vorschau-Cache. Der Aufräummodus gruppiert Serien, Duplikate, "
                f"geschlossene Augen und Unschärfe lokal auf deinem Mac. Die App ist rund {SIZE} groß, steht unter MIT-Lizenz "
                "und behält deine Fotos auf dem Rechner. Optionales Pro (Einmalkauf, 7 Tage Testphase) ergänzt Arbeitsbereich-Raster, "
                "Dateityp- + Sternfilter, gemerkte Sternzahlen, Zoom auf die Augen, Inhalts-/Textsuche, Kunden-Dateilisten-Abgleich "
                "und eigene .cube-3D-LUTs.</p>\n"
                '<p>Vertiefende Praxisvergleiche: <a href="/de/guides/cull-large-photo-folders-exfat-mac/">100.000+ Fotos &amp; externe exFAT-Laufwerke im Vergleich</a> · '
                '<a href="/de/guides/multi-camera-raw-jpg-culling-export-mac/">Multi-Kamera-RAW+JPG-Culling &amp; selektiver Export</a> · '
                '<a href="/de/guides/mac-photo-viewer-benchmark/">Reproduzierbare Geschwindigkeits- &amp; Speicher-Benchmarks</a>.</p>\n'
                "<h2>Was diese Tabelle bewusst offenlässt</h2>\n"
                "<p>Konkrete Preise, Kamera-Unterstützung und Plugin-Ökosysteme ändern sich laufend. Die Übersicht vergleicht "
                "deshalb nur das Preismodell und den jeweiligen Schwerpunkt – aktuelle Konditionen prüfst du vor dem Kauf am besten "
                "direkt beim Hersteller. Alle Detailzeilen findest du auf den oben verlinkten Einzelvergleichen.</p>\n"
                '<p>Alle offenen Alternativen im Überblick: <a href="/de/guides/open-source-image-viewers-mac/">Open-Source-Bildbetrachter für Mac</a>.</p>'
            ),
            "howto": None,
            "faq": [
                [
                    "Welche App eignet sich am besten zum Fotos aussortieren am Mac?",
                    "Starte mit Flipic Lens, wenn du einfach einen Ordner öffnen, per Pfeiltasten blättern, Schärfe prüfen und ohne Katalogimport bewerten willst. Greife zu Bridge, Photo Mechanic oder Lightroom Classic, sobald Metadaten-Pflege, Karten-Ingest oder ein Katalog direkt dazugehören.",
                ],
                [
                    "Muss ich meine Fotos vor dem Aussortieren in Lightroom importieren?",
                    "Nein. Du kannst zuerst in Flipic Lens aussortieren und nur die Treffer in Lightroom Classic importieren – die Standard-XMP-Bewertungen ziehen einfach mit.",
                ],
                [
                    "Welche dieser Apps bieten eine Rasteransicht?",
                    "Der Pro-Arbeitsbereich von Flipic Lens bringt eine Projekt-Rasteransicht mit; auch Bridge, XnView MP, ApolloOne und FlowVision bieten Raster- oder Miniaturansichten. Im kostenlosen Flipic Lens steht dir weiterhin der Filmstreifen zur Verfügung.",
                ],
                [
                    "Warum stehen hier keine konkreten Beträge?",
                    "Die Tabelle zeigt nur das jeweilige Preismodell. Aktuelle Preise und Lizenzbedingungen schlägst du am besten direkt beim jeweiligen Anbieter nach.",
                ],
            ],
            "title_suffix": True,
            "updated": UPDATED,
            "published": "2026-11-08",
        },
        {
            "path": "/de/guides/cull-large-photo-folders-exfat-mac/",
            "title": "Bester Mac-Bildbetrachter für 100.000+ Fotos & exFAT-Festplatten (Vergleich 2026)",
            "short": "100.000+ Fotos & exFAT-Platten im Vergleich",
            "desc": (
                "Vergleich von Flipic Lens, Photo Mechanic, Adobe Bridge, FastRawViewer und Lightroom Classic "
                "beim Öffnen von 50.000–170.000 Fotos auf externen exFAT- oder NTFS-Festplatten am Mac."
            ),
            "summary": "Wie Mac-Culling-Tools mit 50.000–170.000 Fotos auf externen exFAT-Festplatten umgehen",
            "body": (
                "<p>Auf 200 JPEGs von der internen SSD wirkt fast jeder Mac-Bildbetrachter flott. Liegen jedoch 50.000 "
                "bis 170.000 Fotos in einem einzigen Ordner auf einer externen exFAT- oder NTFS-Festplatte, kippt das Bild "
                "sofort: Verzeichnis-Scans hängen minutenlang, Miniaturen bleiben schwarz oder Hintergrund-Indizierung legt "
                "die USB-Leitung lahm, bevor überhaupt das erste Foto erscheint.</p>\n"
                '<p>Dieser Vergleich zeigt, wie <strong><a href="/de/">Flipic Lens</a> (1.0.84–1.0.87)</strong>, '
                "<strong>Photo Mechanic / Plus</strong>, <strong>Adobe Bridge</strong>, <strong>FastRawViewer</strong>, "
                "<strong>Lightroom Classic</strong> und der <strong>macOS Finder</strong> mit riesigen Ordnern auf externen "
                "Festplatten umgehen – damit du das passende Werkzeug für dein Archiv oder mehrtägige Produktionen wählst.</p>\n"
                "<h2>Direktvergleich für große Ordner &amp; externe Laufwerke</h2>\n"
                "<table><thead><tr><th>Kriterium</th><th>Flipic Lens (1.0.87)</th><th>Photo Mechanic / Plus</th><th>Adobe Bridge</th><th>FastRawViewer</th><th>Lightroom Classic</th></tr></thead><tbody>\n"
                "<tr><td>Katalog / Import nötig</td><td>Nein (direkt im Ordner)</td><td>Nein (Plus ergänzt optionalen Katalog für 1 Mio.+ Fotos)</td><td>Nein (direkt im Ordner)</td><td>Nein (direkt im Ordner)</td><td>Ja (Katalogimport zwingend)</td></tr>\n"
                "<tr><td>Einlesen großer exFAT-/NTFS-Ordner</td><td>50.000 Fotos in &lt;1 s (0,34 s, ohne Einzeldatei-Pfadabfragen); erstes Bild bei 150.000 in 0,2–0,3 s; 170.000 im Pro-Arbeitsbereich in ~2 s</td><td>Schnelles Lesen eingebetteter Vorschauen; Camera Bits empfiehlt SSDs für rohe 100k-Ordner oder Plus-Kataloge</td><td>Ordnerbrowser; Adobe empfiehlt für aktive Arbeit lokale SSDs statt langsamer externer Platten</td><td>Direkter Ordner- &amp; Embedded-/RAW-Leser; kostenpflichtige Lizenz</td><td>Nach dem Import schnell, aber Erstimport &amp; Vorschau-Aufbau kosten Zeit</td></tr>\n"
                "<tr><td>Vorschau-Cache für externe Platten</td><td>Integrierter 500 MB lokaler Mac-SSD-LRU-Cache + 4-MB-RAW-Präfixscan + serielle Einzelspur-I/O</td><td>Konfigurierbarer Disk-, Sort- &amp; RAM-Cache (zu großer Disk-Cache bremst den Start)</td><td>Zentraler Cache auf dem Systemlaufwerk + optionaler Ordner-Cache für mobile Laufwerke</td><td>Konfigurierbarer RAM &amp; RAW-Decode-Threads</td><td>Katalog-Vorschauen neben dem Katalog (lokale SSD empfohlen)</td></tr>\n"
                "<tr><td>Sternzahlen beim erneuten Öffnen</td><td>Arbeitsbereich merkt sich gelesene Sternzahlen sofort; liest in Lightroom/Bridge geänderte Dateien automatisch neu</td><td>Liest XMP/IPTC-Metadaten; Plus indiziert Metadaten in Datenbank</td><td>Liest aus Zentral-/Ordner-Cache und XMP</td><td>Liest XMP-Sidecars je Ordner</td><td>Im Katalog sofort verfügbar nach Import</td></tr>\n"
                "<tr><td>Datumsfilter auf 100k+-Ordnern</td><td>Integriert (<kbd>⇧D</kbd>) nach Änderungs-/Erstellungs-/Hinzugefügt-Datum + Presets (Heute, 7 T., 30 T., Dieses Jahr), sofort (22 ms bei 170k)</td><td>Sortieren/Filtern/Suchen im Kontaktbogen und Plus-Katalog</td><td>Filterbedienfeld (Erstellungs-/Änderungsdatum, Dateityp, Bewertung)</td><td>Ordneransicht &amp; Sortierung; Datumsbereichsfilter auf Herstellerseite nicht aufgeführt</td><td>Bibliotheksfilter nach Aufnahmedatum</td></tr>\n"
                "<tr><td>KI-/Text-Scan im Hintergrund</td><td>Fragt ab 10.000 internen / 3.000 externen Fotos vorher nach; scannt auf Wunsch nur den gefilterten Ausschnitt</td><td>Kein integrierter Blinzel-/Unschärfe-KI-Scan auf Herstellerseite aufgeführt</td><td>Kein integrierter Blinzel-/Unschärfe-KI-Scan auf Herstellerseite aufgeführt</td><td>Kein integrierter Blinzel-/Unschärfe-KI-Scan auf Herstellerseite aufgeführt</td><td>Assistiertes Aussortieren in Bibliothek / Importfenster</td></tr>\n"
                f"<tr><td>Preismodell</td><td>Kostenloser MIT-Kern; optionales Pro als Einmalkauf ({SIZE})</td><td>Kostenpflichtig (Abo oder Dauerlizenz)</td><td>Kostenlos</td><td>Kostenpflichtige Lizenz</td><td>Abo</td></tr>\n"
                "</tbody></table>\n"
                "<h2>Warum externe exFAT- &amp; NTFS-Platten normale Mac-Viewer ausbremsen</h2>\n"
                "<p>Ende 2026 haben wir echte Fotografen-Archive mit bis zu 170.000 Bildern auf externen 4-TB-USB-exFAT-Festplatten "
                "unter macOS 26 und 27 analysiert. Hinter minutenlangen Hängern und schwarzen Miniaturen steckten vier ganz konkrete System-Fallen:</p>\n"
                "<ol>\n"
                "<li><strong>Quadratische Verzeichnisabfragen auf exFAT / NTFS:</strong> Verzeichnis-Enumeration mit "
                "Ausblenden versteckter Dateien oder Einzeldatei-Pfadabfragen (<code>statfs</code>, <code>faccessat</code> "
                "über <code>standardizedFileURL</code>) zwingen Nicht-APFS-Treiber bei jedem Eintrag in einen linearen "
                "Dateinamens-Scan – aus 50.000 Dateien werden schnell über zwei Minuten (oder Stunden bei 170.000 Bildern). "
                "Flipic Lens 1.0.77–1.0.84 hat diese Einzeldatei-Abfragen im Betrachter und im Arbeitsbereich beseitigt und "
                "das Einlesen von 50.000 exFAT-Fotos von rund 155 s auf unter 1 Sekunde (0,34 s) gedrückt.</li>\n"
                "<li><strong>Erstes Bild hinter vollständigem Ordnerscan blockiert:</strong> Ein einzelnes Foto in einem "
                "150.000-Bilder-Ordner zu öffnen dauerte früher ~11 Sekunden, bis die gesamte Liste stand. Flipic Lens zeigt "
                "das geklickte Foto jetzt in 0,2–0,3 s an, während der restliche Ordner im Hintergrund nachlädt; der "
                "Pro-Arbeitsbereich öffnet 170.000 Fotos in rund 2 Sekunden.</li>\n"
                "<li><strong>Ungefragte Hintergrund-Scans auf Riesenplatten:</strong> Wenn Augen-, Unschärfe-, Serien- oder "
                "OCR-Erkennung ungefragt über 100.000 Dateien auf einer externen USB-Platte loslaufen, bricht jeder Durchsatz ein. "
                "Seit 1.0.82 pausiert Flipic Lens ab 3.000 externen (bzw. 10.000 internen) Fotos automatisch und fragt nach, "
                "ob nur dein aktueller Filterausschnitt – etwa die letzten 7 Tage per <kbd>⇧D</kbd> oder ab 3 Sternen – "
                "gescannt oder ganz übersprungen werden soll.</li>\n"
                "<li><strong>Fehlerhafte Null-Reads aus dem macOS-Cache auf manchen exFAT-Volumes:</strong> Unter neueren "
                "macOS-Versionen liefern bestimmte externe exFAT-Laufwerke gelegentlich komplett aus Nullen bestehende Puffer "
                "aus dem OS-Dateicache zurück, obwohl die Datei völlig intakt ist. Flipic Lens 1.0.80 erkennt solche Null-Reads "
                "und lädt automatisch mit <code>F_NOCACHE</code> nach, statt ein schwarzes Bild anzuzeigen.</li>\n"
                "</ol>\n"
                "<h2>Auf dem eigenen Laufwerk nachmessen</h2>\n"
                "<p>Du musst keinem Benchmark blind glauben – starte einfach den eingebauten <code>--bench</code>-Modus auf "
                "einem echten Ordner deiner externen SSD, HDD oder NAS-Freigabe:</p>\n"
                '<pre><code>"/Applications/Flipic Lens.app/Contents/MacOS/Flipic" --bench /Volumes/MeinLaufwerk/Ordner</code></pre>\n'
                "<h2>Wo welches Tool überzeugt</h2>\n"
                "<ul>\n"
                "<li><strong>Nimm Flipic Lens,</strong> wenn du eine große exFAT-/NTFS-Archivplatte oder ein mehrtägiges Shooting "
                "am Mac ansteckst, Fotos ohne Katalog-Setup in unter 2 Sekunden auf dem Schirm willst, 500 MB automatischen "
                "lokalen SSD-Vorschau-Cache, gemerkte Sternzahlen im Arbeitsbereich und sofortigen <kbd>⇧D</kbd>-Datumsfilter "
                "schätzt und freie MIT-Software (mit optionalem Pro-Einmalkauf) bevorzugst.</li>\n"
                "<li><strong>Nimm Photo Mechanic / Photo Mechanic Plus,</strong> wenn du Speicherkarten unter Zeitdruck einliest, "
                "IPTC-Beschreibungen und Stichwörter im Akkord vergibst, direkt per FTP/Galerie auslieferst oder eine "
                "laufwerksübergreifende Datenbank für 1.000.000+ Assets brauchst.</li>\n"
                "<li><strong>Nimm Adobe Bridge,</strong> wenn du einen kostenlosen Browser direkt neben Camera Raw suchst, "
                "tiefe Metadaten-/Stichwortvorlagen und Creative-Cloud-Automationen nutzt – idealerweise mit aktiven Projekten "
                "auf einer schnellen SSD oder exportierten Ordner-Caches.</li>\n"
                "<li><strong>Nimm FastRawViewer,</strong> wenn dein wichtigster Engpass die Beurteilung echter Sensor-RAW-Histogramme "
                "und Lichter-Reserven vor dem Demosaicing ist.</li>\n"
                "<li><strong>Nimm Lightroom Classic,</strong> sobald du entwickeln, maskieren und ein Langzeitarchiv pflegen willst; "
                "vorheriges Culling in Flipic Lens hält Ausschuss-RAWs aus dem Katalog heraus und übergibt alle Standard-XMP-Sterne.</li>\n"
                "</ul>\n"
                '<p>Alle Messwerte und die CLI-Methodik findest du im <a href="/de/guides/mac-photo-viewer-benchmark/">Flipic Lens Geschwindigkeits- &amp; Speicher-Benchmark</a>, '
                'Tipps bei langsamen Platten im <a href="/de/guides/fast-photo-viewer-external-hard-drive-mac/">Ratgeber zu externen Festplatten am Mac</a>, '
                'und Multi-Kamera-Exportworkflows im Vergleich <a href="/de/guides/multi-camera-raw-jpg-culling-export-mac/">Multi-Kamera-RAW+JPG-Culling &amp; selektiver Export am Mac</a>. '
                'Gesamtübersicht: <a href="/de/compare/">Mac-Bildbetrachter und Culling-Tools im Vergleich</a>.</p>'
            ),
            "howto": None,
            "faq": [
                [
                    "Warum öffnet ein Ordner mit 50.000 Fotos auf einer exFAT-Festplatte am Mac so langsam?",
                    "Auf exFAT-, FAT- und NTFS-Volumes skalieren Einzeldatei-Pfadabfragen wie statfs, faccessat oder Prüfungen auf versteckte Dateien linear pro Eintrag – zehntausende Bilder werden so zu minutenlanger I/O-Wartezeit. Werden diese Einzeldatei-Abfragen vermieden und Vorschauen lokal auf der Mac-SSD gecacht, sinkt das Einlesen auf unter eine Sekunde.",
                ],
                [
                    "Kann Flipic Lens 170.000 Fotos öffnen, ohne sie in einen Katalog zu importieren?",
                    "Ja. Flipic Lens legt weder einen Katalog an noch importiert es Dateien. Ein Doppelklick auf ein Foto in einem 150.000-Bilder-Ordner zeigt es in 0,2–0,3 s an, während der Rest im Hintergrund lädt; der Pro-Arbeitsbereich öffnet 170.000 Fotos in etwa 2 Sekunden.",
                ],
                [
                    "Startet Flipic Lens bei meinem 100.000-Fotos-Archiv automatisch KI-Blinzel- oder Texterkennung?",
                    "Nein. Ab 10.000 Fotos auf internen oder 3.000 Fotos auf externen Laufwerken fragt Flipic Lens vor dem Scan nach geschlossenen Augen, Unschärfe, Serien oder Text ausdrücklich nach – und lässt dich gezielt nur einen gefilterten Teilbereich scannen (etwa nach Datumsfilter mit ⇧D).",
                ],
                [
                    "Wenn ich Sterne später in Lightroom oder Bridge ändere, zeigt Flipic Lens dann veraltete Werte?",
                    "Nein. Der Arbeitsbereich merkt sich zwar bereits gelesene Sterne, damit die Zähler beim erneuten Öffnen sofort dastehen, prüft aber die Änderungszeitpunkte von Bild- und .xmp-Dateien und liest extern geänderte Bewertungen automatisch neu ein.",
                ],
            ],
            "title_suffix": True,
            "updated": UPDATED,
            "published": "2026-12-13",
        },
        {
            "path": "/de/guides/multi-camera-raw-jpg-culling-export-mac/",
            "title": "Multi-Kamera RAW+JPG-Culling & selektiver Export am Mac: Tool-Vergleich (2026)",
            "short": "Multi-Kamera RAW+JPG-Culling & Export",
            "desc": (
                "Vergleich von Flipic Lens 1.0.87, Photo Mechanic, FastRawViewer, Adobe Bridge und Lightroom Classic "
                "bei CR3/ARW-Filterung, selektivem RAW/JPG-Export mit .xmp, Farbmarkierungen, Fortschrittsbalken und sicherem ⌘Z."
            ),
            "summary": "Multi-Kamera RAW+JPG-Filter, selektiver Export, Farb-Kurzbefehle und chronologisches ⌘Z im Vergleich",
            "body": (
                "<p>Hochzeiten, Konzerte oder kommerzielle Produktionen entstehen heute selten mit nur einem Kamerabody. "
                "In einem einzigen Ordner landen Canon <code>.CR3</code>, Sony <code>.ARW</code>, Fujifilm <code>.RAF</code> "
                "und parallele <code>.JPG</code>- oder <code>.HEIC</code>-Dateien – und nach dem Aussortieren sollen für die "
                "Retusche <em>nur</em> die 5-Sterne-CR3-Dateien (samt <code>.xmp</code>-Sidecars) herausgezogen werden, während "
                "Kundinnen für die schnelle Vorauswahl nur die gepaarten JPGs brauchen – ohne ein einziges Byte neu zu komprimieren.</p>\n"
                '<p>Dieser Vergleich stellt <strong><a href="/de/">Flipic Lens</a> (1.0.83–1.0.87)</strong> neben '
                "<strong>Photo Mechanic</strong>, <strong>FastRawViewer</strong>, <strong>Adobe Bridge</strong> und "
                "<strong>Lightroom Classic</strong> – genau an den Culling- und Übergabe-Details, über die Fotografen jede Woche stolpern.</p>\n"
                "<h2>Funktionsvergleich für Multi-Kamera-Culling &amp; Übergabe</h2>\n"
                "<table><thead><tr><th>Workflow-Detail</th><th>Flipic Lens (1.0.87)</th><th>Photo Mechanic</th><th>FastRawViewer</th><th>Adobe Bridge</th><th>Lightroom Classic</th></tr></thead><tbody>\n"
                "<tr><td>Nach konkretem Kamera-RAW-Format + Sternen filtern</td><td>Arbeitsbereich kombiniert Dateityp (z. B. CR3, ARW, JPG) mit Sternen &amp; Markierungen</td><td>Filtern/Sortieren nach Endung, Bewertung, Farbklasse &amp; Tags</td><td>Ordneransicht mit RAW+JPEG-Paarung; Filter nach Sternen/Farben</td><td>Filterbedienfeld kombiniert Dateityp, Sterne &amp; Farbmarkierung (UND-Logik)</td><td>Bibliotheksfilter (Dateityp / Kamera + Sterne / Farbe) nach Import</td></tr>\n"
                "<tr><td>Selektiver Nur-RAW- / Nur-JPG-Ordnerexport (verlustfrei)</td><td>„In Ordner exportieren“ zeigt nur vorhandene Formate mit Stückzahl; CR3/ARW einzeln wählbar + <code>.xmp</code> an/aus; oder nur JPG/HEIC/PNG</td><td>Kopieren/Verschieben-Dialog bietet RAW+JPEG-Optionen (Paar / Nur RAW / Nur JPEG) inkl. automatischer <code>.xmp</code></td><td>Kopieren/Verschieben nach <code>_Selected</code> / Zielordner nimmt RAW+JPEG-Paar zusammen mit</td><td>Im Panel nach Typ filtern, dann Auswahl kopieren/verschieben</td><td>Export-Modul („Original + Einstellungen“ kopiert RAW + <code>.xmp</code>)</td></tr>\n"
                "<tr><td>Live-Fortschrittsbalken &amp; Abbrechen</td><td>Fortschrittsanzeige mit Zähler, %, aktuellem Dateinamen &amp; Abbrechen / <kbd>Esc</kbd> bei Ordnerexport, Stern-Sortierung &amp; Stapelkonvertierung</td><td>Aufgaben-/Fortschrittsfenster mit Abbrechen bei Kopieren/Verschieben &amp; Ingest</td><td>Fortschritt &amp; Stopp bei Stapel-Kopieren/-Verschieben</td><td>Fortschritt im Hintergrund beim Kopieren/Export</td><td>Fortschrittsbalken oben links mit X zum Abbrechen</td></tr>\n"
                "<tr><td>Farbmarkierungen &amp; Ziffernblock</td><td>6–9 (Rot/Gelb/Grün/Blau) auf Hauptreihe &amp; Ziffernblock, Stapel-Einfärben in Betrachter + Arbeitsbereich, schreibt XMP + Finder-Tags</td><td>Farbklassen über konfigurierbare Kurzbefehle (auch Ziffernblock) in XMP/IPTC</td><td>Farbmarkierungen über anpassbare Kurzbefehle in XMP</td><td>6–9 Farbmarkierungen (XMP)</td><td>6–9 Farbmarkierungen (Katalog / XMP)</td></tr>\n"
                "<tr><td>Chronologisches <kbd>⌘Z</kbd> Widerrufen &amp; <kbd>⇧⌘Z</kbd> Wiederholen</td><td>Einheitliche Zeitachse in Betrachter &amp; Arbeitsbereich über Sterne, Farben, Markierungen, Drehung &amp; Papierkorb</td><td>Widerrufen für Tags, Bewertungen und Kontaktbogen-Aktionen</td><td>Widerrufen für Metadaten &amp; Ausschuss-Verschieben</td><td>Widerrufen für Bewertungen, Farben und Dateiaktionen</td><td>Katalog-Verlauf (Widerrufen/Wiederholen)</td></tr>\n"
                "<tr><td>Schutz vor versehentlichem Löschen bei doppelter Sterntaste</td><td>Optionale Einstellung unter Einstellungen › Ansicht › Bewertung (ausschalten, damit zweimaliges Drücken von <kbd>2</kbd> bei 2★ bleibt; zum Löschen eigenen 0-Sterne-Kurzbefehl oder <kbd>⌘Z</kbd> nutzen)</td><td>Erneutes Drücken derselben Zahl behält Bewertung bei (0 löscht in PM)</td><td>Konfigurierbare Bewertungstasten (0 löscht in FRV)</td><td>1–5 setzt Bewertung (0 löscht in Bridge)</td><td>1–5 setzt Bewertung (0 löscht in LrC)</td></tr>\n"
                f"<tr><td>Preismodell</td><td>Kostenloser MIT-Kern; optionales Pro als Einmalkauf ({SIZE})</td><td>Kostenpflichtig (Abo oder Dauerlizenz)</td><td>Kostenpflichtige Lizenz</td><td>Kostenlos</td><td>Abo</td></tr>\n"
                "</tbody></table>\n"
                "<h2>Vier Praxisdetails aus Flipic Lens 1.0.83–1.0.87</h2>\n"
                "<ol>\n"
                "<li><strong>Selektiver Export je Kameraformat ohne Neukodierung (1.0.85):</strong> Sowohl im kostenlosen "
                "Betrachter als auch im Pro-Arbeitsbereich erkennt <strong>In Ordner exportieren</strong> automatisch, welche "
                "Formate tatsächlich in deiner Auswahl stecken, und zeigt exakte Stückzahlen – etwa <em>CR3 (142)</em> und "
                "<em>ARW (88)</em> unter „Nur RAW“ oder <em>JPG / HEIC / PNG</em> unter „Nur JPG“. Passende <code>.xmp</code>-Sidecars "
                "mit Sternen und Farbmarkierungen sind standardmäßig aktiviert und mit einem Klick abwählbar. Zusammen mit "
                "dem neuen Dateityp-Filter im Arbeitsbereich isolierst du z. B. „5★ + CR3“ vor dem Export in Sekunden.</li>\n"
                "<li><strong>Live-Fortschrittsbalken mit sauberem Abbrechen (1.0.83):</strong> Wer Hunderte 60-MB-RAWs auf "
                "eine Kunden-SSD kopiert, tappt nicht mehr im Dunkeln. „In Ordner exportieren“, „Nach Bewertung in Ordner "
                "sortieren“ und „Format stapelweise konvertieren“ zeigen laufend Fortschritt, Prozentwert und aktuellen "
                "Dateinamen – ein Klick auf Abbrechen (oder <kbd>Esc</kbd>) schließt die gerade laufende Datei sauber ab und "
                "stoppt dann kontrolliert. Kurze Kopiervorgänge mit 1–3 Bildern laufen ohne störendes Aufblitzen eines Dialogs durch.</li>\n"
                "<li><strong>Farbtasten 6–9 + Ziffernblock + einheitliches <kbd>⌘Z</kbd> / <kbd>⇧⌘Z</kbd> (1.0.83 &amp; 1.0.86):</strong> "
                "Betrachter und Arbeitsbereich unterstützen jetzt die Tasten 6 (Rot), 7 (Gelb), 8 (Grün) und 9 (Blau) auf "
                "der oberen Zahlenreihe ebenso wie auf dem Ziffernblock – inklusive Mehrfachauswahl-Stapelmarkierung und "
                "Farbpunkten an Miniaturen und Großansicht. Jede Bewertung, Farbe, Markierung, Drehung und Löschung landet "
                "auf einer gemeinsamen chronologischen Zeitachse: Drückst du <kbd>⌘Z</kbd> nach dem Entfernen einer Bewertung, "
                "stellt Flipic Lens exakt diese Sterne wieder her, statt ein früher gelöschtes Bild unerwartet aus dem Papierkorb zu ziehen.</li>\n"
                "<li><strong>Optionaler Schutz gegen doppelten Sterntastendruck (1.0.83):</strong> Manche fotografieren und "
                "sichten einhändig und mögen es, <kbd>2</kbd> zweimal anzutippen, um die Sterne wieder wegzunehmen; andere "
                "löschen beim Vereinheitlichen gemischter 1★/2★-Serien versehentlich gute 2-Sterne-Treffer. Unter "
                "<strong>Einstellungen › Ansicht › Bewertung</strong> kannst du „Erneutes Drücken derselben Sterntaste löscht "
                "die Bewertung“ jetzt einfach abschalten – so funktionieren beide Gewohnheiten sauber nebeneinander.</li>\n"
                "</ol>\n"
                "<h2>Welches Tool passt zu deinem Workflow?</h2>\n"
                "<ul>\n"
                "<li><strong>Nimm Flipic Lens,</strong> wenn du am Mac mit mehreren Kameras in RAW+JPG fotografierst und "
                "kostenloses, katalogfreies Culling, selektiven CR3-/ARW-/JPG-Export samt <code>.xmp</code> und abbrechbarem "
                "Fortschrittsbalken, Ziffernblock-Farbtasten 6–9, chronologisches ⌘Z sowie optional das Pro-Arbeitsbereich-Raster "
                "mit Dateityp-Filter als Einmalkauf willst.</li>\n"
                "<li><strong>Nimm Photo Mechanic,</strong> wenn paralleler Multi-Karten-Ingest, IPTC-Code-Replacements, "
                "strukturierte Verschlagwortung und direkter FTP-/Galerie-Upload zu deinem Alltag gehören.</li>\n"
                "<li><strong>Nimm Adobe Bridge,</strong> wenn du einen kostenlosen Browser im Adobe-Ökosystem mit tiefen "
                "Metadaten-Vorlagen, Sammlungen und direktem Sprung in Camera Raw suchst.</li>\n"
                "<li><strong>Nimm FastRawViewer,</strong> wenn die Beurteilung echter Sensor-RAW-Histogramme und Shadow Boost "
                "vor dem Kamera-Sortieren an erster Stelle steht.</li>\n"
                "<li><strong>Nimm Lightroom Classic</strong> für die eigentliche RAW-Entwicklung und langfristige Archivierung – "
                "wenn nur deine in Flipic Lens bewerteten und exportierten Treffer in den Katalog kommen, bleibt er schlank.</li>\n"
                "</ul>\n"
                '<p>Auch mit 50.000–170.000 Fotos auf einer externen Festplatte unterwegs? Lies unseren Vergleich '
                '<a href="/de/guides/cull-large-photo-folders-exfat-mac/">Bester Mac-Bildbetrachter für 100.000+ Fotos &amp; exFAT-Festplatten</a> '
                'oder schau dir alle zehn Programme in <a href="/de/compare/">Mac-Bildbetrachter und Culling-Tools im Vergleich</a> an.</p>'
            ),
            "howto": None,
            "faq": [
                [
                    "Kann Flipic Lens aus einem gemischten Ordner nur Canon CR3 oder nur Sony ARW exportieren?",
                    "Ja. Ab Version 1.0.85 erkennt „In Ordner exportieren“ automatisch alle Formate in deiner Auswahl und lässt dich einzelne RAW-Formate (wie CR3 oder ARW) samt Stückzahl anhaken – auf Wunsch direkt mit den passenden .xmp-Sidecar-Dateien.",
                ],
                [
                    "Kodiert „In Ordner exportieren“ meine RAW- oder JPG-Dateien neu?",
                    "Nein. „In Ordner exportieren“ kopiert oder verschiebt die Originaldateien bitgenau samt optionalen .xmp-Sidecars, inklusive Live-Fortschrittsbalken und Abbrechen. Wenn du bewusst skalieren oder neu komprimieren willst, nutze „Format stapelweise konvertieren“ oder „Exportieren unter“.",
                ],
                [
                    "Funktionieren die Farbmarkierungen 6–9 auch am Ziffernblock und in Lightroom?",
                    "Ja. Seit Version 1.0.86 unterstützen Betrachter und Arbeitsbereich die Tasten 6–9 sowohl auf der oberen Zahlenreihe als auch auf dem Ziffernblock (einzeln und im Stapel) und schreiben Standard-XMP-Farbmarkierungen sowie Finder-Tags.",
                ],
                [
                    "Wie verhindere ich, dass zweimaliges Drücken derselben Sterntaste meine Bewertung löscht?",
                    "Öffne Einstellungen › Ansicht › Bewertung und deaktiviere „Erneutes Drücken derselben Sterntaste löscht die Bewertung“. Danach bleibt ein zweites Drücken von 2 sicher bei 2 Sternen; zum Löschen nutzt du deinen eigenen 0-Sterne-Kurzbefehl (anpassbar unter Einstellungen › Kurzbefehle) oder ⌘Z – die Taste 0 bleibt für den 100-%-Zoom reserviert.",
                ],
            ],
            "title_suffix": True,
            "updated": UPDATED,
            "published": "2026-12-13",
        },
        {
            "path": "/de/guides/photo-mechanic-alternative-mac/",
            "title": "Photo Mechanic Alternative für Mac: ein kostenloser Culling-Betrachter",
            "short": "Photo Mechanic Alternative",
            "desc": (
                "Photo Mechanic ist ein ausgereiftes Profi-Werkzeug mit viel größerem Funktionsumfang. "
                "Flipic Lens ist die kostenlose Open-Source-Alternative am Mac für schnelles Blättern, Schärfeprüfung, Sterne und Markierungen."
            ),
            "summary": "Eine leichtere, kostenlose Option zum Blättern, Schärfeprüfen, Bewerten und Markieren",
            "body": (
                "<p>Photo Mechanic von Camera Bits ist ein ausgereifter, kostenpflichtiger Profi-Fotobrowser. "
                "Es ist für High-Volume-Ingest, schnelles Sichten, Culling, Metadaten-Pflege und direkten Versand "
                'gebaut – und kann deutlich mehr als <a href="/de/">Flipic Lens</a>. Wenn du vor allem einen Ordner öffnen, '
                "zügig durchblättern, Schärfe prüfen, Sterne vergeben und Favoriten markieren willst, ist Flipic Lens "
                "eine kostenlose Open-Source-Alternative für genau diese fokussierte Aufgabe.</p>\n"
                "<h2>Wofür Photo Mechanic gebaut ist</h2>\n"
                "<p>Photo Mechanic deckt den kompletten Redaktions- und Event-Workflow ab: Speicherkarten kopieren und "
                "schon während des Ingests aussortieren, Kontaktbogen-Ansicht, Stichwörter und IPTC-Vorlagen, Stapel-Kopieren, "
                "-Löschen und -Umbenennen, Parallelvergleich sowie Upload direkt in Galerien oder zu Agenturen. "
                "Die Plus-Variante ergänzt zudem eine Bilddatenbank über mehrere Laufwerke hinweg.</p>\n"
                "<p>Genau diese Breite macht seine Stärke aus. Wenn du für Kunden oder Agenturen fotografierst und Ingest, "
                "Metadaten, Bildtexte und Auslieferung aus einer Hand brauchst, bleibt Photo Mechanic das vollständigere Werkzeug. "
                "Dafür ist es kostenpflichtige Software (mit Testphase); aktuelle Lizenzmodelle findest du bei Camera Bits.</p>\n"
                "<h2>Was Flipic Lens abdeckt</h2>\n"
                "<p>Flipic Lens startet direkt im Ordner statt in einem Katalog. Kopiere deine Karte wie gewohnt, "
                "klicke ein beliebiges Foto doppelt an und blättere mit <kbd>←</kbd> <kbd>→</kbd> durch den ganzen Ordner. "
                "Kein Import, keine Mediathek, die gepflegt werden will. Das ist ein bewusst kleineres Versprechen als bei "
                "Photo Mechanic – und genau darin liegt die Leichtigkeit.</p>\n"
                "<p>Alle wichtigen Tasten fürs Aussortieren sind an Bord: Halte <kbd>0</kbd> für die 100-%-Ansicht am Mauszeiger, "
                "drücke <kbd>1</kbd> bis <kbd>5</kbd> für Sterne und <kbd>P</kbd> für Favoriten. <kbd>C</kbd> legt zwei, "
                "<kbd>⇧C</kbd> vier Bilder synchron nebeneinander. Der Aufräummodus gruppiert Serien, exakte Duplikate, "
                "geschlossene Augen und unscharfe Fotos direkt auf deinem Mac, bevor du entscheidest, was wegkommt. "
                "Blättern, Sterne, Markierungen, Parallelvergleich und Aufräummodus sind komplett kostenlos.</p>\n"
                f'<figure><img class="shot" src="{SHOTS}filmstrip.webp" alt="Flipic Lens mit unterer Miniaturleiste und Pfeiltasten-Navigation" width="1440" height="900" loading="lazy" decoding="async"><figcaption>Flipic Lens: ein Foto öffnen und per Pfeiltasten durch den gesamten Ordner blättern.</figcaption></figure>\n'
                "<h2>Wo sich beide unterscheiden</h2>\n"
                "<p>Photo Mechanic liegt vorn, sobald automatisierter Karten-Ingest, detaillierte IPTC-Metadaten, "
                "Verschlagwortung und Versand Teil des Jobs sind. Flipic Lens punktet, wenn du einfach blitzschnell einen "
                "Ordner öffnen willst – selbst 50.000 bis 170.000 Fotos auf einer externen exFAT-Festplatte – und Bild für Bild "
                "ohne Katalog beurteilst. Seit Version 1.0.83–1.0.87 bietet Flipic Lens zusätzlich den selektiven RAW-/JPG-Export "
                "nach Format (CR3, ARW oder JPG einzeln wählbar samt optionaler <code>.xmp</code>-Sidecars), einen "
                "Live-Fortschrittsbalken mit Abbrechen, Dateityp- und Datumsfilter (<kbd>⇧D</kbd>) im Arbeitsbereich, "
                "Farbmarkierungen über 6–9 inklusive Ziffernblock, chronologisches <kbd>⌘Z</kbd> / <kbd>⇧⌘Z</kbd> sowie eine "
                "Option, damit doppeltes Drücken derselben Sterntaste keine Bewertung löscht. IPTC-Überschrift und "
                "-Beschreibung zeigt Flipic Lens an und übersetzt sie bei Bedarf, bearbeitet Metadaten aber nicht. "
                f"Flipic Lens läuft exklusiv auf dem Mac (ab macOS 12), steht unter MIT-Lizenz und ist rund {SIZE} groß.</p>\n"
                "<p>Flipic Lens will Photo Mechanic gar nicht verdrängen. Wenn du Photo Mechanic bereits für Karten-Ingest, "
                "IPTC-Stationery und FTP-Versand nutzt, bleib dabei. Greife zu Flipic Lens, wenn du am Mac ein schnelles, "
                'kostenloses, katalogfreies Culling suchst – mehr dazu in unseren Praxisvergleichen zu '
                '<a href="/de/guides/cull-large-photo-folders-exfat-mac/">100.000+ Fotos auf exFAT-Festplatten</a> und '
                '<a href="/de/guides/multi-camera-raw-jpg-culling-export-mac/">selektivem Multi-Kamera-RAW+JPG-Export</a>.</p>\n'
                "<h2>Lassen sich beide kombinieren?</h2>\n"
                "<p>Ja. Du kannst problemlos ein großes Workflow-Tool für Ingest und Metadaten behalten und denselben Ordner "
                "für eine schnelle Vorauswahl in einem schlanken Betrachter öffnen. Flipic Lens importiert, kopiert oder "
                "katalogisiert nichts und verschiebt beim Öffnen keine Datei. Sofern du nicht drehst oder zuschneidest, "
                "schreibt es nur deine Sternebewertung als Standard-XMP (und Markierungen als Finder-Tags) – andere Programme "
                "lesen das nahtlos mit. Ein späterer Wechsel zurück erfordert keinerlei Migration.</p>\n"
                '<p>Einen breiteren Überblick findest du unter <a href="/de/guides/open-source-image-viewers-mac/">Open-Source-Bildbetrachter für Mac</a> '
                'sowie im Workflow-Guide <a href="/de/guides/cull-photos-on-mac/">Hunderte Eventfotos am Mac aussortieren</a>. '
                'Den Gesamtvergleich gibt es unter <a href="/de/compare/">Mac-Bildbetrachter und Culling-Tools im Vergleich</a>.</p>'
            ),
            "howto": None,
            "faq": [
                [
                    "Ersetzt Flipic Lens Photo Mechanic eins zu eins?",
                    "Nein. Photo Mechanic deckt Ingest, Metadaten, Verschlagwortung und Versand ab; Flipic Lens ist ein kleinerer Betrachter zum Blättern, Schärfeprüfen, Bewerten, Markieren und Aussortieren. Wenn du den kompletten Agentur-Workflow brauchst, bleib bei Photo Mechanic.",
                ],
                [
                    "Ist Flipic Lens kostenlos?",
                    "Ja, kostenlos und Open Source (MIT). Ein optionales kostenpflichtiges Pro ergänzt Stapel-Werkzeuge; Blättern, Sterne, Markierungen, Parallelvergleich und Aufräummodus sind dauerhaft kostenlos.",
                ],
                [
                    "Importiert oder katalogisiert Flipic Lens meine Fotos?",
                    "Nein. Es liest direkt den geöffneten Ordner, legt keine Mediathek an und kopiert deine Dateien nicht.",
                ],
            ],
            "title_suffix": True,
            "updated": UPDATED,
            "published": "2026-11-07",
        },
        {
            "path": "/de/guides/fastrawviewer-alternative-mac/",
            "title": "FastRawViewer vs. Flipic Lens: Welches RAW-Tool passt zu dir?",
            "short": "FastRawViewer vs. Flipic Lens",
            "desc": (
                "FastRawViewer wertet echte Sensor-RAW-Daten für Histogramm, Belichtung und Fokus-Peaking aus. "
                "Flipic Lens ist der kostenlose Mac-Ordnerbetrachter für schnelles Blättern, Sterne und Culling."
            ),
            "summary": "Sensor-RAW-Analyse in FastRawViewer, schnelles Aussortieren in Flipic Lens",
            "body": (
                "<p>Greife zu FastRawViewer, wenn du echte Sensor-RAW-Daten schon vor dem Demosaicing beurteilen musst: "
                "echtes RAW-Histogramm, reale Lichter-Reserven, Shadow Boost und Belichtungskorrektur-Prüfung. "
                'Greife zu <a href="/de/">Flipic Lens</a>, wenn du einen kostenlosen, leichteren Mac-Ordner-Culler '
                "mit Display-Histogramm (<kbd>H</kbd>), Clipping (<kbd>J</kbd>), Fokus-Peaking (<kbd>K</kbd>), "
                "Kamera-AF-Feld (<kbd>A</kbd>), synchronem Parallelvergleich, XMP-Sternen &amp; Farbmarkierungen, "
                "Aufräummodus und SSD-Cache für externe Platten suchst. Beide ergänzen sich gut: FastRawViewer für "
                "knappe RAW-Belichtungsreserven, Flipic Lens für die schnelle Gesamtauswahl.</p>\n"
                "<table><thead><tr><th></th><th>FastRawViewer</th><th>Flipic Lens</th></tr></thead><tbody>"
                "<tr><td>Preismodell</td><td>Kostenpflichtige Lizenz</td><td>Kostenlos; optionaler Pro-Einmalkauf</td></tr>"
                "<tr><td>Import oder Bibliothek</td><td>Kein Katalog; Ordner direkt öffnen</td><td>Kein Import, kein Katalog; liest direkt den Ordner</td></tr>"
                "<tr><td>RAW &amp; technische Prüfung</td><td>Dekodiert Sensor-RAW-Daten; echtes RAW-Histogramm, Shadow Boost, Einzelkanal-Ansicht, Fokus-Peaking</td><td>Öffnet Kamera-RAW; 0 zoomt auf 100 %; Display-RGB-Histogramm (H), Clipping (J), Fokus-Peaking (K), Kamera-AF-Feld (A)</td></tr>"
                "<tr><td>Sterne &amp; Farbmarkierungen</td><td>Bewertungen und Farben in XMP-Sidecars</td><td>1–5 Sterne &amp; Farben als Standard-XMP; RAW nutzt gleichnamige .xmp-Sidecars</td></tr>"
                "<tr><td>Parallelvergleich</td><td>Raster- und Einzelansicht; synchroner 2er-Vergleich auf Herstellerseite nicht aufgeführt</td><td>C für zwei, ⇧C für vier Bilder mit synchronem Zoom</td></tr>"
                "<tr><td>Geschlossene Augen / Unschärfe / Serien</td><td>Auf offizieller Website nicht aufgeführt</td><td>Ja: Aufräummodus gruppiert Serien, Duplikate, geschlossene Augen und Unschärfe lokal am Mac</td></tr>"
                "<tr><td>Plattform</td><td>macOS und Windows</td><td>macOS 12 oder neuer</td></tr>"
                "<tr><td>Open Source</td><td>Nein</td><td>Ja, MIT</td></tr>"
                "</tbody></table>\n"
                "<h2>Wo FastRawViewer stärker ist</h2>\n"
                "<ul>"
                "<li><strong>Sensor-RAW-Daten statt eingebetteter Vorschau.</strong> Rendert das RAW direkt und berechnet ein echtes RAW-Histogramm samt Statistik noch vor dem Tone-Mapping.</li>"
                "<li><strong>Werkzeuge für Belichtungsreserven.</strong> Shadow Boost, Einzelkanal-Ansicht und Belichtungssimulation zeigen genau, wie viele Blenden ein RAW-Konverter noch retten kann.</li>"
                "<li><strong>Plattformübergreifender RAW+JPEG-Workflow.</strong> Läuft ohne Katalog sowohl auf macOS als auch unter Windows.</li>"
                "</ul>\n"
                "<h2>Wo Flipic Lens besser passt</h2>\n"
                "<ul>"
                "<li><strong>Unkompliziertes Blättern &amp; Alltagskontrolle.</strong> Foto doppelklicken und mit den Pfeiltasten durchgehen; <kbd>H</kbd> für RGB-Histogramm, <kbd>J</kbd> für Clipping, <kbd>K</kbd> für Fokus-Peaking, <kbd>A</kbd> fürs Kamera-AF-Feld und <kbd>0</kbd> für 100-%-Zoom am Mauszeiger.</li>"
                "<li><strong>Synchroner Vergleich &amp; Cache für externe Platten.</strong> Mit C und ⇧C vergleichst du zwei oder vier Aufnahmen mit synchronem Zoom und Verschieben; Vorschauen externer Festplatten landen im lokalen Mac-SSD-Cache.</li>"
                "<li><strong>Sterne &amp; Farben als Standard-XMP.</strong> 1 bis 5 Sterne und Farbmarkierungen landen als Standard-XMP (bei proprietären RAWs als Sidecar); P-Markierungen als Finder-Tags.</li>"
                "</ul>\n"
                "<p><strong>Aufräummodus.</strong> Kostenlose lokale Gruppierung von Serien, Duplikaten, geschlossenen Augen "
                "und unscharfen Fotos – du entscheidest, was gelöscht wird.<br>"
                f"<strong>Klein, lokal &amp; bereit für Multi-Kamera-Shootings.</strong> Rund {SIZE} groß, MIT-lizenziert auf dem Mac; "
                "bietet selektiven RAW-/JPG-Export nach Format (CR3, ARW, JPG + optionale <code>.xmp</code>), Live-Fortschrittsbalken "
                "mit Abbrechen, Farbtasten 6–9 am Ziffernblock, chronologisches <kbd>⌘Z</kbd> / <kbd>⇧⌘Z</kbd> und unter 1 Sekunde "
                "für 50.000 exFAT-Fotos. Optionales Pro (Einmalkauf, 7 Tage Testphase) ergänzt Arbeitsbereich-Raster, Dateityp-Filter, "
                "eigene .cube-3D-LUTs und den Abgleich per Kunden-Dateinamenliste.</p>\n"
                "<h2>Beide zusammen nutzen</h2>\n"
                "<p>Öffne kritische Belichtungsserien in FastRawViewer, wenn ein echtes Sensor-RAW-Histogramm vor dem Demosaicing "
                "entscheidet, ob ausgefressene Lichter noch rettbar sind. Für den schnellen Gesamtdurchlauf nutzt du Flipic Lens: "
                "blättern, Schärfe prüfen, bewerten, farbig markieren, nach Kamera-RAW-Format filtern und Treffer mit Fortschrittsbalken "
                'exportieren. Siehe auch <a href="/de/guides/multi-camera-raw-jpg-culling-export-mac/">Multi-Kamera-RAW+JPG-Culling &amp; selektiver Export</a>.</p>\n'
                '<p>Gesamtvergleich aller Tools: <a href="/de/compare/">Mac-Bildbetrachter und Culling-Tools im Vergleich</a>.</p>'
            ),
            "howto": None,
            "faq": [
                [
                    "Ist FastRawViewer kostenlos?",
                    "Nein. Es handelt sich um eine kostenpflichtige Lizenz mit einer 30-tägigen, voll funktionsfähigen Testversion; aktuelle Preise findest du bei LibRaw.",
                ],
                [
                    "Worin unterscheidet sich das Histogramm in Flipic Lens von FastRawViewer?",
                    "FastRawViewer berechnet ein echtes Sensor-RAW-Histogramm vor dem Tone-Mapping, sodass du die tatsächlichen Lichter-Reserven des Sensors siehst. Flipic Lens zeigt ein schnelles, darstellungsbezogenes RGB- und Luminanz-Histogramm (H) plus Clipping-Zebras (J), Fokus-Peaking (K) und Kamera-AF-Feld (A) auf dem gerenderten Bild.",
                ],
                [
                    "Kann ich FastRawViewer und Flipic Lens nebeneinander nutzen?",
                    "Ja. Nutze FastRawViewer für heikle RAW-Belichtungsprüfungen und Flipic Lens fürs schnelle Blättern, Bewerten, Markieren, selektiven RAW/JPG-Export und den Aufräummodus.",
                ],
                [
                    "Schreiben beide Standard-XMP-Bewertungen und Farbmarkierungen?",
                    "Ja. Beide speichern Standard-XMP-Sterne und Farbmarkierungen und legen bei proprietären RAW-Formaten gleichnamige .xmp-Sidecar-Dateien an.",
                ],
            ],
            "title_suffix": True,
            "updated": UPDATED,
            "published": "2026-11-08",
        },
        {
            "path": "/de/guides/adobe-bridge-alternative-mac/",
            "title": "Adobe Bridge vs. Flipic Lens: Welches Tool fürs Fotos aussortieren?",
            "short": "Bridge vs. Flipic Lens",
            "desc": (
                "Adobe Bridge ist ein kostenloser Asset-Browser mit tiefen Metadaten- und Stapelfunktionen. "
                "Flipic Lens ist der schlanke Mac-Culler, der Ordner direkt öffnet und per Pfeiltasten blättert."
            ),
            "summary": "Bridge für Metadaten und Adobe-Stapelarbeit, Flipic Lens für das schnelle Aussortieren im Ordner",
            "body": (
                "<p>Greife zu Adobe Bridge, wenn du einen kostenlosen Asset-Browser mit tiefgehender Metadaten-Bearbeitung, "
                "Stichwörtern, Sammlungen und Stapel-Werkzeugen mitten im Adobe-Ökosystem suchst. Greife zu "
                '<a href="/de/">Flipic Lens</a>, wenn du einfach einen Ordner öffnen, mit den Pfeiltasten durchblättern, '
                "Schärfe prüfen und ohne Katalog bewerten willst. Du kannst problemlos beide einsetzen: Bridge für "
                "Metadaten-Pflege und Adobe-Stapelprozesse, Flipic Lens für die schnelle Vorauswahl.</p>\n"
                "<table><thead><tr><th></th><th>Adobe Bridge</th><th>Flipic Lens</th></tr></thead><tbody>"
                "<tr><td>Preismodell</td><td>Kostenlos</td><td>Kostenlos; optionaler Pro-Einmalkauf</td></tr>"
                "<tr><td>Import oder Bibliothek</td><td>Ordnerbrowser; optionaler Photo Downloader; kein Katalog nötig</td><td>Kein Import, kein Katalog; liest direkt den Ordner</td></tr>"
                "<tr><td>RAW</td><td>Öffnet RAWs aus Bridge direkt in Adobe Camera Raw</td><td>Öffnet Kamera-RAW; 0 zoomt am Mauszeiger auf 100 %</td></tr>"
                "<tr><td>Sternebewertungen</td><td>Sternebewertungen als XMP-Metadaten</td><td>1 bis 5 Sterne als Standard-XMP; RAW nutzt gleichnamige .xmp-Sidecars</td></tr>"
                "<tr><td>Parallelvergleich</td><td>Raster und Vorschau; synchroner 2er-Vergleich auf Herstellerseite nicht aufgeführt</td><td>C für zwei, ⇧C für vier Bilder mit synchronem Zoom</td></tr>"
                "<tr><td>Geschlossene Augen / Unschärfe / Serien</td><td>Auf offizieller Website nicht aufgeführt</td><td>Ja: Aufräummodus gruppiert Serien, Duplikate, geschlossene Augen und Unschärfe lokal am Mac</td></tr>"
                "<tr><td>Plattform</td><td>macOS und Windows</td><td>macOS 12 oder neuer</td></tr>"
                "<tr><td>Open Source</td><td>Nein</td><td>Ja, MIT</td></tr>"
                "</tbody></table>\n"
                "<h2>Wo Adobe Bridge stärker ist</h2>\n"
                "<ul>"
                "<li><strong>Metadaten und Asset-Verwaltung.</strong> Bridge bearbeitet Metadaten, vergibt Stichwörter, Farben und Bewertungen und findet Dateien per Filter, Sammlungen und Metadaten-Suche.</li>"
                "<li><strong>Adobe Camera Raw.</strong> Bridge öffnet RAW-Dateien direkt in Camera Raw und arbeitet nahtlos neben Photoshop und dem Rest der Creative Cloud.</li>"
                "<li><strong>Stapel-Werkzeuge.</strong> Stapelumbenennung und Stapelexport sowie PDF-Kontaktbögen und direkter Export zu Adobe Stock oder Portfolio.</li>"
                "</ul>\n"
                "<h2>Wo Flipic Lens besser passt</h2>\n"
                "<ul>"
                "<li><strong>Kein Import-Zwischenschritt.</strong> Ordner öffnen, Foto doppelklicken, Pfeiltasten drücken – kein Katalog, der angelegt oder gewartet werden muss.</li>"
                "<li><strong>Schärfeprüfung und Vergleich.</strong> 0 gedrückt halten für 100-%-Zoom am Mauszeiger; C für zwei oder ⇧C für vier Fotos mit synchronem Zoom und Verschieben.</li>"
                "<li><strong>Sterne und Markierungen direkt an der Datei.</strong> 1 bis 5 Sterne werden als Standard-XMP geschrieben (bei proprietären RAWs als gleichnamiges .xmp-Sidecar); P-Markierungen als Finder-Tags.</li>"
                "</ul>\n"
                "<p><strong>Aufräummodus.</strong> Kostenlose lokale Gruppierung ähnlicher Serien, Duplikate, geschlossener "
                "Augen und unscharfer Aufnahmen – nichts wird gelöscht, bis du „In den Papierkorb legen“ wählst.<br>"
                f"<strong>Klein, lokal &amp; stark auf großen externen Platten.</strong> Rund {SIZE} groß, MIT-lizenziert auf dem Mac; "
                "öffnet Ordner mit 50.000 exFAT-Fotos in unter einer Sekunde und 170.000 Fotos im Arbeitsbereich in rund 2 s, "
                "inklusive selektivem RAW-/JPG-Export nach Format, Live-Fortschrittsbalken + Abbrechen und chronologischem "
                "<kbd>⌘Z</kbd> / <kbd>⇧⌘Z</kbd>. Optionales Pro (Einmalkauf, 7 Tage Testphase) ergänzt das Projekt-Raster im "
                "Arbeitsbereich und Dateityp-Filter.</p>\n"
                "<h2>Beide zusammen nutzen</h2>\n"
                "<p>Nutze Bridge immer dann, wenn Metadaten, Stichwörter, Adobe Camera Raw oder Adobe-Stapelausgaben gefragt sind. "
                "Nutze Flipic Lens, wenn du denselben Ordner – vor allem auf einer großen externen Festplatte – ohne Import zügig "
                "durchsichten willst. Flipic Lens schreibt Standard-XMP-Sterne und Farbmarkierungen und liest in Bridge geänderte "
                'Sterne automatisch wieder ein. Siehe auch <a href="/de/guides/cull-large-photo-folders-exfat-mac/">100.000+ Fotos auf exFAT-Festplatten im Vergleich</a> '
                'und <a href="/de/guides/multi-camera-raw-jpg-culling-export-mac/">selektiver Multi-Kamera-RAW+JPG-Export</a>.</p>\n'
                '<p>Gesamtvergleich aller Tools: <a href="/de/compare/">Mac-Bildbetrachter und Culling-Tools im Vergleich</a>.</p>'
            ),
            "howto": None,
            "faq": [
                [
                    "Ist Adobe Bridge kostenlos?",
                    "Ja. Adobe bietet Bridge als kostenlosen Download an – unabhängig von kostenpflichtigen Creative-Cloud-Abos.",
                ],
                [
                    "Brauche ich Photoshop für Adobe Bridge?",
                    "Nein. Bridge ist ein eigenständiger Datei- und Asset-Browser, der bei Bedarf nahtlos mit deinen Adobe-Apps zusammenarbeitet.",
                ],
                [
                    "Können sowohl Bridge als auch Flipic Lens Fotos bewerten?",
                    "Ja. Beide vergeben Sternebewertungen und Farbmarkierungen; Flipic Lens schreibt Standard-XMP und übernimmt in Bridge geänderte Bewertungen automatisch.",
                ],
                [
                    "Welches Programm sollte ich zum Aussortieren nutzen?",
                    "Nimm Bridge, wenn Metadaten-Pflege, Stichwörter und Adobe-Stapelverarbeitung im selben Durchgang passieren. Nimm Flipic Lens, wenn du schnelles Ordner-Blättern mit Pfeiltasten, hohes Tempo auf externen exFAT-Platten und eine katalogfreie Vorauswahl suchst.",
                ],
            ],
            "title_suffix": True,
            "updated": UPDATED,
            "published": "2026-11-08",
        },
    ]

    return {
        "code": "de",
        "T": T,
        "HOME": HOME,
        "HOME_PRO": HOME_PRO,
        "WAITLIST": WAITLIST,
        "VOICES": VOICES,
        "PRO": PRO,
        "GUIDES": GUIDES,
    }
