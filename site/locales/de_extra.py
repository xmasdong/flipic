"""Extended German (de) locale pack for Flipic Lens (guides hub, changelog, 24 guides)."""


def get_extra(SIZE: str, UPDATED: str, SHOTS: str, STORE_NAME: str = "") -> dict:
    _ = STORE_NAME

    t_patch = {
        "lang_aria": "Sprache wählen",
        "guides_hub_path": "/de/guides/",
        "changelog_path": "/de/changelog/",
        "all_guides_link": "Alle 34 Ratgeber ansehen →",
    }

    guides_hub = {
        "title": "Mac Bildbetrachter & RAW-Auswahl: Alle Ratgeber",
        "desc": (
            "Alle 34 Praxis-Ratgeber zu Mac-Bildbetrachtern, RAW-Culling, Pfeiltasten in "
            "macOS Vorschau, exFAT-Platten, Collage, EXIF-Nachweis und Stapeldruck."
        ),
        "h1": "Mac-Bildbetrachter & RAW-Auswahl: Alle Ratgeber",
        "lede": (
            "Praxis-Anleitungen, nachprüfbare Benchmarks und ehrliche Tool-Vergleiche rund "
            "ums Fotos aussortieren am Mac – vom Pfeiltasten-Problem in macOS Vorschau über "
            "100.000+ RAWs auf externen exFAT-Festplatten bis zu Alternativen für IrfanView, "
            "Photo Mechanic, FastRawViewer und Adobe Bridge."
        ),
        "categories": [
            (
                "Schnelles Blättern, RAW, Formate & externe Festplatten",
                [
                    "mac-preview-next-image",
                    "view-exif-data-photo-info-mac",
                    "view-raw-files-mac",
                    "mac-image-viewer-psd-ico-icns-webp-avif-finder-icons",
                    "fix-wrong-image-extension-mac",
                    "fast-photo-viewer-external-hard-drive-mac",
                    "cull-large-photo-folders-exfat-mac",
                    "mac-photo-viewer-benchmark",
                    "irfanview-for-mac",
                    "mac-photo-viewer-like-windows",
                ],
            ),
            (
                "Alternativen & Tool-Vergleiche für macOS",
                [
                    "compare",
                    "photo-mechanic-alternative-mac",
                    "fastrawviewer-alternative-mac",
                    "adobe-bridge-alternative-mac",
                    "xnview-mp-alternative-mac",
                    "apolloone-alternative",
                    "flowvision-alternative",
                    "open-source-image-viewers-mac",
                ],
            ),
            (
                "Culling-Workflows, Collage, EXIF & Stapeldruck",
                [
                    "cull-photos-on-mac",
                    "cull-before-lightroom",
                    "multi-camera-raw-jpg-culling-export-mac",
                    "check-focus-histogram-zebra-mac",
                    "compare-photos-side-by-side-mac",
                    "match-client-photo-list-mac",
                    "exif-batch-rename-photos-mac",
                    "exif-photo-frame-mac",
                    "cube-lut-preview-photos-mac",
                    "mac-photo-collage-maker-grid-freeform",
                    "combine-photos-side-by-side-vertical-mac",
                    "batch-resize-compress-images-mac",
                    "copy-text-from-image-mac-offline",
                    "check-shutter-count-serial-copyright-proof-mac",
                    "print-multiple-photos-one-page-contact-sheet-mac",
                    "batch-convert-heic-to-jpg-mac",
                    "read-iptc-caption-mac",
                ],
            ),
        ],
    }

    changelog = {
        "title": "Änderungsprotokoll (Changelog)",
        "desc": (
            "Alle Updates, Fehlerbehebungen und Leistungsverbesserungen von Flipic Lens für "
            "macOS – von exFAT-Beschleunigung über RAW+JPG-Badges bis zu Farbtasten."
        ),
        "intro": (
            '<p>Aktuelle Version: <strong>{VERSION}</strong> (Download ca. '
            + SIZE
            + '). Alle früheren Versionen und Installer stehen auf '
            '<a href="https://github.com/xmasdong/flipic/releases">GitHub Releases</a> bereit.</p>'
        ),
        "entries": [
            (
                "1.0.87",
                "2026-12-14",
                [
                    "Die Dateinamen-Leiste im Betrachter bleibt jetzt standardmäßig oben mittig sichtbar und zeigt ein klares RAW- bzw. RAW+JPG-Badge (inkl. gepaarter Endungen wie + CR3 oder + ARW, wenn „JPG und RAW zusammenfassen“ aktiv ist – ein Klick auf das Badge wechselt direkt vor Ort, die Sichtbarkeit lässt sich unter Einstellungen › Ansicht › Dateiname & Format anpassen). Miniaturen im Filmstreifen tragen ebenfalls kompakte RAW-/R+J-Eckbadges.",
                    "Obere Schnellzugriffe (Arbeitsbereich, Filmlooks, Sortieren, Foto-Info, Anheften, Teilen) von der schwebenden unteren Werkzeugleiste entkoppelt: Das Ausblenden der unteren Leiste versteckt die oberen Buttons nicht mehr. Neu geöffnete Fenster blenden die obere Leiste kurz für 2,5 Sekunden ein, und unter Einstellungen › Ansicht gibt es neu die Option „Obere Schnellzugriffe immer anzeigen“.",
                    "Symmetrischer Button „Betrachter ↗“ in der Kopfzeile des Arbeitsbereichs (samt dynamischem Menüpunkt „Zum Betrachter wechseln“), RAW-/R+J-Badges in Raster, Filmstreifen und Großvorschau des Arbeitsbereichs, aufgeräumte Einzelansicht-Kopfzeile mit Button „Zurück zum Raster“ und automatisch eingeklappter Filterleiste sowie eine neue Option unter Einstellungen › Maus & Trackpad, per Doppelklick auf ein Einzelbild zurück ins Raster zu springen.",
                ],
            ),
            (
                "1.0.86",
                "2026-12-13",
                [
                    "Fehler behoben, durch den Tastenkürzel für Farbmarkierungen im Arbeitsbereich nicht griffen: Foto wählen und 6 für Rot, 7 für Gelb, 8 für Grün oder 9 für Blau drücken – nochmaliges Drücken entfernt die Farbe wieder.",
                    "Farbmarkierungen lassen sich im Arbeitsbereich jetzt auf mehrere Fotos gleichzeitig anwenden oder per Rechtsklick-Menü setzen. Farbpunkte erscheinen an Miniaturen und Großvorschauen; ⌘Z macht Änderungen rückgängig, ⇧⌘Z stellt sie wieder her.",
                    "Der Ziffernblock unterstützt ab sofort die Tasten 6–9 für Farbmarkierungen sowohl im Arbeitsbereich als auch im Betrachter. Eigene Tastenbelegungen behalten Vorrang.",
                ],
            ),
            (
                "1.0.85",
                "2026-12-13",
                [
                    "„In Ordner exportieren …“ lässt jetzt sowohl im Betrachter als auch im Arbeitsbereich gezielt Dateiformate auswählen. Nach einem Multi-Kamera-Shooting wählst du unter „Nur RAW“ zum Beispiel Canon CR3, Sony ARW oder beides – die Liste zeigt nur tatsächlich vorhandene Formate mit jeweiliger Stückzahl.",
                    "RAW-Exporte nehmen zugehörige .xmp-Sidecars mit deinen Bewertungen und Farbmarkierungen standardmäßig mit (auf Wunsch abwählbar). Unter „Nur JPG“ lassen sich auch weitere Standbildformate wie HEIC und PNG einzeln auswählen.",
                    "Der neue Dateityp-Filter im Arbeitsbereich arbeitet Hand in Hand mit Sternen und Markierungen – etwa um gezielt nur 5-Sterne-CR3-Aufnahmen anzuzeigen.",
                ],
            ),
            (
                "1.0.84",
                "2026-12-13",
                [
                    "Behoben: Beim Öffnen großer Ordner auf externen Festplatten mit exFAT, NTFS o. Ä. blieb der Arbeitsbereich mitunter lange auf „Wird geladen“ stehen. Ein Ordner mit 50.000 Fotos zeigt seine Bilder jetzt in unter einer Sekunde statt nach über zwei Minuten.",
                    "Verbessert: Der Arbeitsbereich merkt sich bereits gelesene Sternebewertungen, sodass beim erneuten Öffnen eines Ordners die Zähler für 1 Stern, 2 Sterne usw. sofort statt nach mehreren Minuten erscheinen. In Lightroom oder Adobe Bridge geänderte Bewertungen werden automatisch neu eingelesen.",
                    "Behoben: Hilfe › Diagnose exportieren … blieb ohne Wirkung, wenn das Arbeitsbereich-Fenster im Vordergrund war.",
                ],
            ),
            (
                "1.0.83",
                "2026-12-12",
                [
                    "Behoben: ⌘Z Widerrufen geht deine letzten Aktionen jetzt strikt chronologisch zurück, statt Sterne, Markierungen, Tags oder Drehungen zu überspringen und ein älteres gelöschtes Foto zurückzuholen. Betrachter und Arbeitsbereich unterstützen chronologisches ⌘Z / ⇧⌘Z; das Menü Bearbeiten zeigt exakt an, welche Aktion widerrufen wird.",
                    "Neu: „In Ordner exportieren …“, „Nach Bewertung in Ordner sortieren…“ und Stapelkonvertierung zeigen jetzt eine Live-Fortschrittsanzeige mit Stückzahl, Prozentwert, aktuellem Dateinamen und Abbrechen-Button (bzw. Esc).",
                    "Neu: Schalter „Erneutes Drücken derselben Sterntaste löscht die Bewertung“ unter Einstellungen › Ansicht › Bewertung (standardmäßig aktiv wie bisher). Schalte ihn aus, damit doppeltes Drücken die Bewertung nicht versehentlich entfernt; zum Löschen dienen dann der 0-Sterne-Kurzbefehl oder ⌘Z.",
                ],
            ),
            (
                "1.0.82",
                "2026-12-11",
                [
                    "Verbessert: In sehr großen Ordnern (über 10.000 Fotos intern, über 3.000 extern) startet der Arbeitsbereich die Prüfung auf geschlossene Augen, Unschärfe und Serienbilder nicht mehr sofort beim Öffnen, und ⌘F liest nicht mehr ungefragt den Text aller Fotos aus. Flipic fragt vorab, ob nur die gefilterte Auswahl oder alle Fotos geprüft werden sollen; die Prüfung läuft im Hintergrund weiter, während du filterst, bewertest und blätterst, und meldet sich bei Abschluss.",
                    "Verbessert: Der Arbeitsbereich öffnet Ordner mit weit über 100.000 Fotos spürbar schneller – 170.000 Fotos erscheinen jetzt in etwa 2 Sekunden statt rund 10 Sekunden ohne Stocken, und Foto- sowie Markierungszähler in der Projektliste laden zügig.",
                    "Verbessert: Das erneute Öffnen bereits geprüfter Ordner im Arbeitsbereich geht deutlich schneller.",
                ],
            ),
            (
                "1.0.81",
                "2026-12-10",
                [
                    "Neu: Nach Zeitraum filtern. Über „Zeitraum…“ im Menü (⇧D) zeigst du gezielt Fotos aus einem gewählten Zeitfenster nach Änderungs-, Erstellungs- oder Hinzufügedatum – mit Schnellauswahl für heute, die letzten 7 Tage, die letzten 30 Tage und dieses Jahr. Funktioniert verzögerungsfrei selbst bei über 100.000 Fotos; das Tastenkürzel lässt sich in den Einstellungen anpassen.",
                ],
            ),
        ],
    }

    extra_guides = [
        # 1. mac-preview-next-image
        {
            "path": "/de/guides/mac-preview-next-image/",
            "short": "Nächstes Bild in macOS Vorschau",
            "title": "Nächstes Bild in macOS Vorschau: 3 Lösungen mit Pfeiltasten",
            "title_suffix": True,
            "desc": (
                "Pfeiltasten wechseln in macOS Vorschau nicht zum nächsten Bild? So klappt es "
                "per ⌘A + ⌘↓, Übersicht (Leertaste) oder kostenlos mit Flipic Lens am Mac."
            ),
            "summary": "Warum Vorschau nach einem Foto stoppt – und 3 Wege fürs Weiterblättern am Mac & MacBook",
            "published": "2026-11-01",
            "updated": UPDATED,
            "body": (
                "<p>Wer im Finder ein einzelnes Bild doppelt anklickt, öffnet in macOS Vorschau "
                "auch wirklich nur diese eine Datei – die Pfeiltasten bewirken deshalb nichts. "
                "Wenn du in macOS Vorschau sofort zum nächsten Foto wechseln willst, markiere "
                "zuerst alle Fotos im Finder (<kbd>⌘A</kbd>) und drücke <kbd>⌘↓</kbd>. Möchtest "
                "du wie unter Windows einfach ein Foto doppelklicken und mit <kbd>←</kbd> "
                "<kbd>→</kbd> durch den ganzen Ordner blättern, nutze einen ordnerbasierten "
                'Bildbetrachter wie <a href="/de/">Flipic Lens</a>.</p>\n'
                "<table><thead><tr><th>Methode</th><th>So öffnest du</th><th>Kurzbefehl fürs nächste Bild</th><th>Liest ganzen Ordner nach 1 Doppelklick?</th></tr></thead><tbody>\n"
                "<tr><td>Vorschau (1 Datei)</td><td>Ein Foto doppelklicken</td><td>Keiner (nur 1 Datei geöffnet)</td><td>Nein</td></tr>\n"
                "<tr><td>Vorschau (mehrere Dateien)</td><td>Im Finder <kbd>⌘A</kbd>, dann <kbd>⌘↓</kbd></td><td><kbd>→</kbd> / <kbd>↓</kbd> oder <kbd>Bild ab</kbd></td><td>Nur markierte Dateien</td></tr>\n"
                "<tr><td>Übersicht (Quick Look)</td><td>Dateien im Finder markieren, <kbd>Leertaste</kbd></td><td><kbd>←</kbd> <kbd>→</kbd> (oder <kbd>↑</kbd> <kbd>↓</kbd> in der Listenansicht)</td><td>Nur die Finder-Auswahl</td></tr>\n"
                '<tr><td><a href="/de/">Flipic Lens</a> (kostenlos)</td><td>Beliebiges einzelnes Foto doppelklicken</td><td><kbd>←</kbd> <kbd>→</kbd> oder Zwei-Finger-Wischen</td><td>Ja, der gesamte Ordner</td></tr>\n'
                "</tbody></table>\n"
                "<h2>1. Zum nächsten Bild in macOS Vorschau wechseln</h2>\n"
                "<p>macOS Vorschau blättert nur dann zum nächsten Bild weiter, wenn mehrere Fotos "
                "gemeinsam in demselben Fenster geöffnet wurden:</p>\n"
                "<ol>"
                "<li>Öffne den gewünschten Bilderordner im Finder.</li>"
                "<li>Drücke <kbd>⌘A</kbd>, um alle Fotos auszuwählen (oder klicke einzelne Bilder mit gedrückter <kbd>⌘</kbd>-Taste an).</li>"
                "<li>Drücke <kbd>⌘↓</kbd> (oder <strong>Ablage › Öffnen</strong>). Alle markierten Fotos landen in einem gemeinsamen Vorschau-Fenster mit Seitenleiste.</li>"
                "<li>Drücke <kbd>→</kbd>, <kbd>↓</kbd> oder <kbd>Bild ab</kbd> fürs nächste Bild und <kbd>←</kbd>, <kbd>↑</kbd> oder <kbd>Bild auf</kbd> fürs vorherige.</li>"
                "</ol>\n"
                "<p>Tipp: Öffnet Vorschau jedes Bild in einem eigenen Fenster statt zusammen, gehe zu "
                "<strong>Vorschau › Einstellungen › Bilder</strong> und wähle "
                "<strong>Dateigruppen in demselben Fenster öffnen</strong>. Bei hunderten "
                "Kamera-RAW-Dateien bleibt das gemeinsame Öffnen dennoch träge, und du musst jedes "
                "Mal erst wieder zurück in den Finder.</p>\n"
                "<h2>Warum die Pfeiltasten in macOS Vorschau nicht weiterblättern</h2>\n"
                "<p>Apple behandelt Vorschau als Dokumenten- und Markup-Werkzeug, nicht als "
                "Ordner-Bildbetrachter. Laut "
                '<a href="https://support.apple.com/guide/preview/cpprvw0003/mac">Apples Kurzbefehlen für Vorschau</a> '
                "bewegen die Pfeiltasten Hoch/Runter die Auswahl in der Miniatur-Seitenleiste, und "
                "<kbd>Bild ab</kbd> springt zum nächsten Bild im selben Fenster. Ist nur eine einzige "
                "Datei geöffnet, gibt es in der Seitenleiste schlicht kein nächstes Bild, das die "
                'Pfeiltasten ansteuern könnten (<a href="https://macmost.com/use-quick-look-instead-of-preview-to-view-files.html">MacMost</a>).</p>\n'
                "<h2>2. Nächstes Bild am Mac ohne Vorschau ansehen (Übersicht / Quick Look)</h2>\n"
                "<p>Die in macOS eingebaute Übersicht (Quick Look) spart den Start von Vorschau:</p>\n"
                "<ol>"
                "<li>Klicke das erste Foto im Finder an (oder markiere den Ordner mit <kbd>⌘A</kbd>).</li>"
                "<li>Drücke die <kbd>Leertaste</kbd>, um das Übersicht-Fenster zu öffnen.</li>"
                "<li>Wechsle mit <kbd>←</kbd> <kbd>→</kbd> (in der Finder-Listenansicht mit <kbd>↑</kbd> <kbd>↓</kbd>) zum nächsten Foto im Ordner.</li>"
                "<li>Schließe das Fenster wieder mit <kbd>Leertaste</kbd> oder <kbd>Esc</kbd>.</li>"
                "</ol>\n"
                '<p>Wie <a href="https://support.apple.com/guide/mac-help/view-and-edit-files-with-quick-look-mh14119/mac">Apples Leitfaden zur Übersicht</a> '
                "zeigt, eignet sich Quick Look prima für einen kurzen Blick – zum Zoomen braucht es "
                "allerdings <kbd>⌘+</kbd> / <kbd>⌘-</kbd> statt Mausrad-Zoom, und Bewertungen, "
                "EXIF-Panel oder ein Filmstreifen für den ganzen Ordner fehlen.</p>\n"
                "<h2>3. Nächstes Foto auf dem MacBook (Pfeiltasten &amp; Trackpad-Wischen)</h2>\n"
                "<p>Wenn du dir am MacBook den gewohnten Ablauf aus der Windows-Fotoanzeige wünschst "
                "(ein Foto doppelklicken, per Pfeiltasten weiterblättern, mit Rad oder Fingern zoomen, "
                'Ausschuss löschen), ist <a href="/de/">Flipic Lens</a> genau dafür gebaut – '
                f"kostenlos, Open Source und rund {SIZE} groß:</p>\n"
                "<ul>"
                "<li><strong>Pfeiltasten auf Mac &amp; MacBook:</strong> Ein beliebiges Foto im Ordner doppelklicken und mit <kbd>→</kbd> zum nächsten oder <kbd>←</kbd> zum vorherigen Bild wechseln – ganz ohne <kbd>⌘A</kbd>.</li>"
                "<li><strong>MacBook-Trackpad-Gesten:</strong> Mit zwei Fingern nach links wischen fürs nächste Foto, nach rechts fürs vorherige, mit zwei Fingern aufziehen zum Zoomen oder doppelt klicken für den Wechsel zwischen Einpassen und 100 %.</li>"
                "<li><strong>Schnelle Schärfeprüfung &amp; Löschen:</strong> <kbd>0</kbd> gedrückt halten für 100-%-Zoom direkt am Mauszeiger, frei durch den unteren Filmstreifen scrollen und Fehlschüsse mit <kbd>⌘⌫</kbd> in den Papierkorb schieben (<kbd>⌘Z</kbd> holt sie zurück).</li>"
                "</ul>\n"
                f'<figure><img class="shot" src="{SHOTS}demo-paging.webp" alt="Flipic Lens blättert per Pfeiltaste verzögerungsfrei durch 34 RAW-Dateien von 34 verschiedenen Kameras" width="960" height="540" loading="lazy" decoding="async"><figcaption>Echtzeit-Bildschirmaufnahme: Mit → ohne Katalogimport durch 34 RAW-Dateien von 34 verschiedenen Kameras blättern.</figcaption></figure>\n'
                "<h3>Flipic Lens als Standard-Bildbetrachter am Mac festlegen</h3>\n"
                "<p>Öffne <strong>Einstellungen (<kbd>⌘,</kbd>) › Allgemein</strong> und klicke auf "
                "<strong>Als Standard festlegen</strong>, um JPEG, HEIC, PNG, WebP und Kamera-RAW "
                "in einem Schritt zuzuordnen. Alternativ kannst du im Finder mit gedrückter "
                "<kbd>⌃</kbd>-Taste auf ein Foto klicken, <kbd>⌥</kbd> halten und "
                "<strong>Immer öffnen mit › Flipic Lens</strong> wählen. Aktivierst du in den "
                "Einstellungen zusätzlich <strong>Fenster mit Esc oder ⌘W schließen</strong>, "
                "landest du mit einem Druck auf <kbd>Esc</kbd> sofort wieder im Finder.</p>\n"
                '<p>Gerade von Windows gewechselt? Siehe auch <a href="/de/guides/irfanview-for-mac/">IrfanView-Alternative für Mac: kostenlose Bildbetrachter wie unter Windows</a>.</p>'
            ),
            "howto": [
                "Beliebiges Bild im Finder doppelt anklicken, um es in Flipic Lens zu öffnen",
                "Rechte Pfeiltaste (→) drücken oder auf dem MacBook-Trackpad mit zwei Fingern nach links wischen, um zum nächsten Foto zu wechseln",
                "Taste 0 gedrückt halten, um am Mauszeiger auf 100 % zu zoomen, und loslassen, um das Bild wieder einzupassen",
                "⌘⌫ drücken, um Ausschuss in den Papierkorb zu legen, oder Esc zum Schließen und Zurückkehren in den Finder",
            ],
            "faq": [
                (
                    "Wie komme ich in macOS Vorschau zum nächsten Bild?",
                    "Markiere im Finder zuerst alle Fotos mit ⌘A, öffne sie per ⌘↓ gemeinsam in einem Vorschau-Fenster und blättere dann mit →, ↓ oder Bild ab weiter. Wenn du nur eine einzelne Datei doppelklickst, kann Vorschau nicht zum nächsten Foto im Ordner springen.",
                ),
                (
                    "Was ist das Tastenkürzel für das nächste Bild in macOS Vorschau?",
                    "In einem Vorschau-Fenster mit mehreren geöffneten Bildern wechseln →, ↓ oder Bild ab zum nächsten Bild und ←, ↑ oder Bild auf zum vorherigen. Ist nur ein Bild geöffnet, reagieren diese Tasten nicht.",
                ),
                (
                    "Wie kann ich am Mac zum nächsten Foto blättern, ohne vorher alle Dateien zu markieren?",
                    "Nutze entweder die Finder-Übersicht (Foto markieren, Leertaste drücken und Pfeiltasten nutzen) oder lege einen ordnerbasierten Bildbetrachter wie Flipic Lens als Standard fest – dann reicht ein Doppelklick auf ein Foto, um mit ← und → den gesamten Ordner durchzugehen.",
                ),
                (
                    "Wie wechsle ich auf dem MacBook zum nächsten Bild?",
                    "Im Finder drückst du die Leertaste für die Übersicht und blätterst mit den Pfeiltasten. In Flipic Lens klickst du ein Foto doppelt an und drückst → oder wischst mit zwei Fingern auf dem MacBook-Trackpad nach links.",
                ),
                (
                    "Warum öffnet Vorschau jedes Foto in einem neuen Fenster statt in einem?",
                    "Gehe zu Vorschau › Einstellungen › Bilder und wähle „Dateigruppen in demselben Fenster öffnen“. Danach kannst du mehrere Fotos im Finder markieren, per ⌘↓ in einem Fenster öffnen und mit den Pfeiltasten durchblättern.",
                ),
                (
                    "Welcher kostenlose Mac-Bildbetrachter unterstützt Pfeiltasten nach einem einzigen Doppelklick?",
                    "Flipic Lens ist kostenlos und Open Source (MIT): Nach einem Doppelklick auf eine beliebige JPEG-, HEIC-, PNG- oder RAW-Datei blätterst du sofort mit ← und → durch den gesamten Ordner.",
                ),
            ],
        },
        # 2. cull-before-lightroom
        {
            "path": "/de/guides/cull-before-lightroom/",
            "short": "Aussortieren vor Lightroom",
            "title": "Fotos aussortieren vor Lightroom: Warum sich eine Vor-App lohnt",
            "title_suffix": True,
            "desc": (
                "Nutzt du Lightroom Classic? Wer zuerst in Flipic Lens aussortiert, importiert "
                "keinen Ausschuss, behält XMP-Sterne und lädt nur echte Treffer in den Katalog."
            ),
            "summary": "Ausschuss gar nicht erst importieren: erst bewerten, dann nur die Treffer in Lightroom laden",
            "published": "2026-11-08",
            "updated": UPDATED,
            "body": (
                "<p>Wenn du bereits Lightroom Classic einsetzt, kannst du natürlich alles importieren "
                "und direkt dort aussortieren. Beim Import legt Lightroom jedoch für jedes einzelne "
                "Foto einen Katalogeintrag samt Vorschau an – auch für alle Fehlschüsse, die du "
                'gleich wieder löschst. Mit einer Vorauswahl in <a href="/de/">Flipic Lens</a> '
                "öffnest du einfach den Ordner, bewertest und markierst deine Favoriten und importierst "
                "anschließend nur die Treffer. Lightroom Classic bietet inzwischen zwar auch die "
                "unterstützte Auswahl (Assisted Culling) nach Augen-/Motivschärfe, offenen Augen und "
                "Belichtung – ideal, wenn du gern direkt im Katalog arbeitest. Nutze Flipic Lens für "
                "den ersten Durchgang, wenn Ausschuss gar nicht erst im Katalog landen soll, und "
                "Lightroom Classic für die Entwicklung und dein Archiv.</p>\n"
                "<table><thead><tr><th></th><th>Lightroom Classic</th><th>Flipic Lens</th></tr></thead><tbody>"
                "<tr><td>Preismodell</td><td>Abo</td><td>Kostenlos; optionaler Pro-Einmalkauf</td></tr>"
                "<tr><td>Import oder Katalog</td><td>Erfordert Import in einen Katalog</td><td>Kein Import, kein Katalog; liest direkt den Ordner</td></tr>"
                "<tr><td>RAW</td><td>RAW-Entwicklung über Camera Raw</td><td>Öffnet Kamera-RAW; 0 zoomt am Mauszeiger auf 100 %</td></tr>"
                "<tr><td>Sternebewertungen</td><td>Katalog-Metadaten, in XMP oder Sidecars schreibbar</td><td>1 bis 5 Sterne als Standard-XMP; RAW nutzt gleichnamige .xmp-Sidecars</td></tr>"
                "<tr><td>Parallelvergleich</td><td>Vergleichsansicht für zwei; Übersichtsansicht für mehr</td><td>C für zwei, ⇧C für vier Bilder mit synchronem Zoom</td></tr>"
                '<tr><td>Geschlossene Augen / Unschärfe / Serien</td><td>Unterstützte Auswahl (Assisted Culling) bewertet Motiv- und Augenschärfe, offene Augen und Belichtung im Bibliothek-Modul und Importfenster (<a href="https://www.adobe.com/learn/lightroom-cc/web/ai-assisted-culling-lightroom">Adobe</a>)</td><td>Ja: Aufräummodus gruppiert Serien, Duplikate, geschlossene Augen und Unschärfe lokal am Mac</td></tr>'
                "<tr><td>Plattform</td><td>macOS und Windows</td><td>macOS 12 oder neuer</td></tr>"
                "<tr><td>Open Source</td><td>Nein</td><td>Ja, MIT</td></tr>"
                "</tbody></table>\n"
                "<h2>Wo Lightroom Classic stärker ist</h2>\n"
                "<ul>"
                "<li><strong>Bearbeitung und RAW-Entwicklung.</strong> Entwicklungsregler, lokale Korrekturen, Presets, Masken und das komplette Lightroom-Werkzeugset.</li>"
                "<li><strong>Der Katalog.</strong> Sammlungen, Stichwörter, Smart-Sammlungen, Protokoll und Suche über ein langfristig gewachsenes Bildarchiv.</li>"
                "<li><strong>Ausgabe.</strong> Drucklayout, Fotobücher, Diashows, Webgalerien und Exportvorgaben.</li>"
                "</ul>\n"
                "<p><strong>Vergleichs- und Übersichtsansicht.</strong> Vergleichsansicht für zwei Fotos sowie Übersichtsansicht für größere Auswahlen.</p>\n"
                "<h2>Wo Flipic Lens vor Lightroom punktet</h2>\n"
                "<ul>"
                "<li><strong>Kein Import für den Ausschuss.</strong> Ordner öffnen und mit den Pfeiltasten durchgehen – es entstehen keine überflüssigen Katalogeinträge, die du später wieder aufräumen müsstest.</li>"
                "<li><strong>Schärfeprüfung und Parallelvergleich.</strong> 0 gedrückt halten für 100-%-Zoom am Mauszeiger; C und ⇧C stellen zwei oder vier Aufnahmen mit synchronem Zoom und Verschieben nebeneinander.</li>"
                "<li><strong>Bewertungen, die Lightroom sofort versteht.</strong> 1 bis 5 Sterne landen als Standard-XMP, bei proprietären RAWs als gleichnamiges <code>.xmp</code>-Sidecar. Lightroom Classic liest diese XMP-Metadaten und Sidecars direkt beim Import ein.</li>"
                "</ul>\n"
                "<p><strong>Aufräummodus &amp; Tempo auf großen Platten.</strong> Kostenlose lokale "
                "Gruppierung von Serien, Duplikaten, geschlossenen Augen und Unschärfe (sehr große "
                "Ordner fragen vor dem Scan nach, damit du auch nur die gefilterte Auswahl prüfen "
                "kannst); öffnet Ordner mit 50.000 exFAT-Fotos in unter einer Sekunde und "
                "170.000-Foto-Ordner im Arbeitsbereich in rund 2 s.<br>"
                "<strong>Pro, wenn du ein Projekt-Raster brauchst.</strong> Der Arbeitsbereich ergänzt "
                "ein Shooting-Raster, kombinierte Dateityp- und Sternefilter, gemerkte Sternezähler "
                "(inkl. automatischem Abgleich nach Änderungen in Lightroom), formatselektiven "
                "RAW-/JPG-Export und Farbmarkierungen per Tasten 6–9 – als Einmalkauf mit 7 Tagen "
                "Testphase.</p>\n"
                "<h2>Ein schlanker Culling-Ablauf vor Lightroom</h2>\n"
                "<p>Kopiere die Speicherkarte in einen Ordner (auf der internen SSD oder einer externen "
                "exFAT-Festplatte). Öffne ihn in Flipic Lens, grenze bei Bedarf nach Zeitraum "
                "(<kbd>⇧D</kbd>) oder Kameraformat ein, prüfe die Schärfe, bewerte (mit chronologischem "
                "<kbd>⌘Z</kbd>-Widerrufen und optionalem Schutz vor versehentlichem Doppeldrücken) und "
                "vergib Farbmarkierungen. Exportiere anschließend nur deine Treffer – nur RAW, nur JPG "
                "oder beides samt <code>.xmp</code> – mit Live-Fortschrittsbalken und importiere genau "
                "diese Auswahl in Lightroom Classic. Siehe auch "
                '<a href="/de/guides/cull-large-photo-folders-exfat-mac/">100.000+ Fotos auf exFAT-Festplatten im Vergleich</a> '
                'und <a href="/de/guides/multi-camera-raw-jpg-culling-export-mac/">Multi-Kamera RAW+JPG-Culling &amp; selektiver Export</a>.</p>\n'
                '<p>Den vollständigen Vergleich aller Programme findest du unter <a href="/de/compare/">Mac-Bildbetrachter und Culling-Tools im Vergleich</a>.</p>'
            ),
            "howto": [],
            "faq": [
                (
                    "Muss ich vor dem Aussortieren jedes Foto in Lightroom importieren?",
                    "Nein. Du kannst zuerst in Flipic Lens aussortieren – selbst auf einer externen exFAT-Festplatte mit 100.000 Fotos – und anschließend nur deine Treffer exportieren oder in Lightroom Classic importieren.",
                ),
                (
                    "Liest Lightroom Classic die Bewertungen aus Flipic Lens?",
                    "Ja. Flipic Lens schreibt Sternebewertungen und Farbmarkierungen als Standard-XMP, und Lightroom Classic übernimmt XMP-Metadaten sowie gleichnamige Sidecar-Dateien. Umgekehrt erkennt Flipic Lens auch in Lightroom geänderte Bewertungen automatisch.",
                ),
                (
                    "Funktioniert das auch für JPEG und HEIC?",
                    "Ja. Flipic Lens schreibt Bewertungen direkt in die Metadaten von JPEG, HEIC und TIFF und nutzt für proprietäre RAW-Dateien ein gleichnamiges .xmp-Sidecar.",
                ),
                (
                    "Kann ich meine Treffer danach normal in Lightroom bearbeiten?",
                    "Ja. Importiere einfach die ausgewählten Treffer, oder hinterlege Lightroom in den Einstellungen von Flipic Lens als externen Editor und drücke ⌘E auf dem aktuellen Foto.",
                ),
            ],
        },
        # 3. cull-photos-on-mac
        {
            "path": "/de/guides/cull-photos-on-mac/",
            "short": "Eventfotos am Mac aussortieren",
            "title": "Hunderte Eventfotos am Mac schnell aussortieren: Workflow",
            "title_suffix": True,
            "desc": (
                "Schnelles Fotos aussortieren am Mac: Serien, geschlossene Augen und Unschärfe "
                "automatisch vorfiltern, mit 1–5 bewerten und Treffer direkt in Lightroom öffnen."
            ),
            "summary": "Offensichtlichen Ausschuss vorfiltern, Rest bewerten und an den Editor übergeben",
            "published": "2026-11-07",
            "updated": UPDATED,
            "body": (
                "<p>Zeit raubt nach einem Event-Shooting meist nicht die Bildbearbeitung, sondern "
                "das Heraussuchen der fünfzig starken Bilder aus hunderten Aufnahmen. Dieser Workflow "
                'läuft komplett in <a href="/de/">Flipic Lens</a> – ganz ohne Katalogimport.</p>\n'
                "<h2>1. Offensichtlichen Ausschuss automatisch vorfiltern lassen</h2>\n"
                "<p>Öffne den Ordner in Flipic Lens und drücke <kbd>⇧⌘K</kbd> für den Aufräummodus. "
                "Die App prüft alle Fotos lokal auf deinem Mac, gruppiert ähnliche Serienbilder, "
                "exakte Duplikate, geschlossene Augen sowie unscharfe oder verwackelte Aufnahmen "
                "und schlägt innerhalb jeder Serie das schärfste Foto ohne Blinzler als Favoriten vor.</p>\n"
                f'<figure><img class="shot" src="{SHOTS}cleanup-en.webp" alt="Flipic Lens Aufräummodus gruppiert Serienbilder und schlägt den schärfsten Treffer vor" width="1440" height="967" loading="lazy" decoding="async"><figcaption>Gesichter mit erkannten geschlossenen Augen werden eingerahmt; die Leertaste zoomt zur Kontrolle heran.</figcaption></figure>\n'
                "<p>Nichts wird gelöscht, bevor du auf „In den Papierkorb legen“ klickst – und "
                "<kbd>⌘Z</kbd> macht es bei Bedarf rückgängig. Da automatische Erkennung sich auch "
                "einmal irren kann, lohnt immer ein kurzer Kontrollblick vor dem Löschen.</p>\n"
                "<h2>2. Durchblättern und mit 1–5 bewerten</h2>\n"
                "<p>Blättere mit <kbd>→</kbd> durch die verbleibenden Aufnahmen und vergib mit "
                "<kbd>1</kbd>–<kbd>5</kbd> Sterne (wenn die Pfeiltasten in macOS Vorschau nach "
                'einem Bild streiken, lies <a href="/de/guides/mac-preview-next-image/">Nächstes Bild in macOS Vorschau</a>). '
                "Fahre mit dem Mauszeiger auf ein Gesicht und halte <kbd>0</kbd> gedrückt, um die "
                "Schärfe bei 100 % zu prüfen. Oder starte eine Diashow, pausiere per Klick bei einem "
                "guten Bild, vergib Sterne und lasse per Klick weiterlaufen.</p>\n"
                "<p>Alle Sterne landen als Standard-XMP: direkt in JPEG- und HEIC-Dateien sowie als "
                "gleichnamiges <code>.xmp</code>-Sidecar neben proprietären RAW-Dateien, sodass deine "
                "RAW-Originale unangetastet bleiben.</p>\n"
                "<h2>3. Treffer an deinen Editor übergeben</h2>\n"
                "<p>Lege in den Einstellungen Lightroom, Photoshop oder Capture One als externen "
                "Editor fest und drücke <kbd>⌘E</kbd> auf einem Foto, um es dort direkt zu öffnen – "
                "liegt ein RAW neben dem JPEG, wird automatisch das RAW übergeben. Beim Import "
                "übernimmt Lightroom deine Sternebewertungen sofort, sodass du direkt nach ihnen "
                "filtern kannst.</p>\n"
                '<p>Für den direkten Vergleich ähnlicher Aufnahmen lies <a href="/de/guides/compare-photos-side-by-side-mac/">Ähnliche Fotos am Mac nebeneinander vergleichen</a>.</p>'
            ),
            "howto": [
                "Ordner in Flipic Lens öffnen und ⇧⌘K für den Aufräummodus drücken",
                "Vorgeschlagene Serienbilder, geschlossene Augen und unscharfe Fotos prüfen und in den Papierkorb legen",
                "Die übrigen Bilder mit → durchgehen und mit den Tasten 1–5 bewerten",
                "⌘E drücken, um die Treffer direkt in Lightroom oder Photoshop zu öffnen",
            ],
            "faq": [
                (
                    "Lädt der Aufräummodus meine Eventfotos für die Erkennung in eine Cloud hoch?",
                    "Nein. Die Erkennung von Serien, Duplikaten, geschlossenen Augen und Unschärfe läuft komplett lokal auf deinem Mac – ohne Konto und ohne Upload.",
                ),
                (
                    "Kann ich versehentlich gelöschte Fotos aus dem Aufräummodus zurückholen?",
                    "Ja. Flipic Lens verschiebt abgelehnte Fotos nur in den macOS-Papierkorb statt sie endgültig zu löschen, und ⌘Z stellt sie sofort wieder her.",
                ),
                (
                    "Ist der Aufräummodus in Flipic Lens kostenlos?",
                    "Ja. Der Aufräummodus gehört zusammen mit Pfeiltasten-Blättern, 100-%-Schärfeprüfung, XMP-Sternen und Parallelvergleich zum dauerhaft kostenlosen Open-Source-Kern.",
                ),
            ],
        },
        # 4. fast-photo-viewer-external-hard-drive-mac
        {
            "path": "/de/guides/fast-photo-viewer-external-hard-drive-mac/",
            "short": "Schnell auf externen Festplatten",
            "title": "Warum Fotos auf externen Festplatten am Mac so langsam öffnen",
            "title_suffix": True,
            "desc": (
                "Warum Fotos und RAWs auf externen USB-Festplatten am Mac stocken (HDD-Anlauf, "
                "NTFS, Spotlight, RAW-Decode) – und wie lokales SSD-Caching das Problem löst."
            ),
            "summary": "Ursachen langsamer Foto-Ordner auf externen Platten und wie lokales SSD-Caching hilft",
            "published": "2026-11-22",
            "updated": UPDATED,
            "body": (
                "<p>Dauert ein Doppelklick auf ein Foto auf deiner externen USB-Festplatte in jedem "
                "Mac-Bildbetrachter mehrere Sekunden, liegt das selten nur an einer einzelnen App. "
                "Meist greifen vier Bremsen ineinander: Mechanik der Festplatte, Dateisystem-Overhead, "
                "Hintergrund-Indizierung und vollständiges RAW-Dekodieren über USB.</p>\n"
                "<h2>Warum fast jeder Bildbetrachter auf externen Laufwerken träge wirkt</h2>\n"
                "<ul>\n"
                "<li><strong>HDD-Anlaufzeit und niedrige Random-IOPS:</strong> Eine tragbare Magnetfestplatte parkt nach wenigen Minuten Leerlauf ihre Schreib-/Leseköpfe (3–8 Sekunden Aufwachzeit) und liefert nur rund 80–150 zufällige IOPS statt 100.000+ auf einer internen Mac-SSD. Parallele Miniatur- und Metadaten-Zugriffe lassen die Köpfe ständig springen.</li>\n"
                "<li><strong>Dateisystem &amp; NTFS-Drittanbietertreiber:</strong> Unter macOS über Drittanbieter-Treiber eingebundene NTFS-Platten erzeugen pro Systemaufruf spürbaren Overhead. Auf exFAT lösen Abfragen nach erweiterten Finder-Attributen tausende Suchzugriffe nach versteckten <code>._*</code>-AppleDouble-Dateien aus.</li>\n"
                "<li><strong>Spotlight-Indizierung (<code>mds_stores</code>) nach dem Anstecken:</strong> Direkt nach dem Anschließen scannt macOS das Laufwerk oft im Hintergrund und lastet die USB-Bandbreite voll aus.</li>\n"
                "<li><strong>Volles RAW-Demosaicing über USB:</strong> Eine komplette 50–100 MB große RAW-Datei über USB einzulesen, nur um sie bildschirmfüllend anzuzeigen, kostet schnell 5–10 Sekunden pro Bild.</li>\n"
                "</ul>\n"
                "<h2>Wie Flipic Lens externe Festplatten &amp; riesige Ordner beschleunigt (bis 1.0.84)</h2>\n"
                '<p>Über die Versionen 1.0.59 bis 1.0.84 hat <a href="/de/">Flipic Lens</a> eine '
                "kostenlose Pipeline für externe Laufwerke und Mega-Ordner entwickelt – für USB-HDDs, "
                "exFAT-/NTFS-Platten, SD-Karten und Netzlaufwerke (gemeinsam genutzt von Betrachter "
                "und Pro-Arbeitsbereich):</p>\n"
                "<ol>\n"
                "<li><strong>Keine quadratischen Dateisuchen auf exFAT / NTFS mehr (1.0.77–1.0.84):</strong> Vermeidet kostspielige macOS-Pfadprüfungen pro Datei (<code>.skipsHiddenFiles</code>, dateiweises <code>statfs</code> und <code>faccessat</code>), die auf exFAT/NTFS mit der Dateizahl drastisch einbrechen. Das Einlesen von 50.000 Fotos auf exFAT sank in Betrachter und Arbeitsbereich von über zwei Minuten auf unter eine Sekunde; ein Doppelklick auf ein Bild in einem 150.000-Foto-Ordner zeigt es in 0,2–0,3 s, während der Rest im Hintergrund nachlädt.</li>\n"
                "<li><strong>Dauerhafter lokaler SSD-Vorschau-Cache (500 MB LRU) &amp; gemerkte Sterne:</strong> Bildschirmgroße Vorschauen (bis 2560 px) und Miniaturen landen auf deiner internen Mac-SSD unter <code>~/Library/Caches</code> (500 MB Obergrenze, älteste Einträge fliegen zuerst raus). Seit 1.0.84 merkt sich der Arbeitsbereich zudem bereits gelesene Sternebewertungen, sodass 1–5★-Zähler beim Wiederöffnen sofort erscheinen – extern in Lightroom oder Bridge geänderte Dateien werden automatisch neu eingelesen. Bei 100-%-Zoom liest die App immer das Original.</li>\n"
                "<li><strong>Sequenzielle POSIX-Lesevorgänge + 4-MB-RAW-Schnellscan + Zero-Read-Fallback:</strong> Liest eingebettete Kameravorschauen aus den ersten 4 MB einer RAW-Datei, serialisiert I/O pro langsamem Laufwerk zugunsten des aktiven Bildes und wiederholt den Lesevorgang automatisch mit <code>F_NOCACHE</code>, falls eine neuere macOS-Version leere Null-Daten aus dem exFAT-Cache liefert (1.0.80).</li>\n"
                "<li><strong>Nachfragen vor dem Scan riesiger Ordner (1.0.82):</strong> Ab über 3.000 Fotos auf externen Laufwerken (10.000 intern) fragen Arbeitsbereich und <kbd>⌘F</kbd> zuerst nach, bevor geschlossene Augen, Unschärfe, Serien oder Text (OCR) gescannt werden – so prüfst du gezielt nur deine nach Sternen oder Zeitraum (<kbd>⇧D</kbd>) eingegrenzte Auswahl.</li>\n"
                "</ol>\n"
                "<h2>Drei sinnvolle System-Einstellungen am Mac</h2>\n"
                "<ul>\n"
                "<li><strong>APFS für reine Mac-Arbeitsplatten:</strong> Verzeichnislisten und Metadaten-Abfragen laufen auf APFS um Größenordnungen schneller als auf exFAT oder NTFS.</li>\n"
                "<li><strong>exFAT statt NTFS-Zusatztreiber für Mac+Windows-Platten:</strong> exFAT wird von beiden Systemen nativ unterstützt und spart den FUSE-Overhead.</li>\n"
                "<li><strong>Archiv-HDDs von Spotlight ausschließen:</strong> Selten durchsuchte Archivplatten unter <strong>Systemeinstellungen › Spotlight › Suchprivatsphäre (Datenschutz)</strong> eintragen, damit <code>mds_stores</code> nach dem Anstecken nicht mit deinem Bildbetrachter konkurriert.</li>\n"
                "</ul>\n"
                '<p>Wie sich verschiedene Tools auf riesigen Laufwerken schlagen, zeigt <a href="/de/guides/cull-large-photo-folders-exfat-mac/">Bester Mac-Bildbetrachter für 100.000+ Fotos &amp; exFAT-Festplatten</a>; sieh dir auch unsere <a href="/de/guides/mac-photo-viewer-benchmark/">reproduzierbaren Geschwindigkeits- &amp; Speicher-Benchmarks</a> und <a href="/de/guides/view-raw-files-mac/">RAW-Dateien am Mac schnell ansehen</a> an.</p>'
            ),
            "howto": [
                "Auf Flipic Lens 1.0.84 oder neuer aktualisieren und unter Einstellungen › Ansicht › Externe Laufwerke prüfen, ob „Vorschauen externer Laufwerke auf interner SSD zwischenspeichern“ aktiv ist (standardmäßig an)",
                "Ordner auf der externen Festplatte öffnen (auch mit 50.000–170.000 Fotos): Flipic Lens liest ohne Einzeldatei-Suchläufe, zeigt das erste Bild per 4-MB-RAW-Schnellscan und legt Vorschauen auf der Mac-SSD ab",
                "Beim späteren Wiederöffnen oder erneuten Anstecken der Platte direkt aus dem lokalen SSD-Cache blättern und sofort gemerkte Sternezähler im Arbeitsbereich nutzen; 0 gedrückt halten für 100 % vom Original",
                "Optional große Magnet-Archivplatten in den macOS-Systemeinstellungen unter Spotlight › Suchprivatsphäre (Datenschutz) ausnehmen",
            ],
            "faq": [
                (
                    "Füllt der Cache für externe Laufwerke meine Mac-SSD?",
                    "Nein. Er liegt im regulären macOS-Caches-Ordner mit einer festen Obergrenze von 500 MB und räumt die am längsten ungenutzten Vorschauen automatisch bis auf 400 MB frei. Unter Einstellungen › Ansicht siehst du jederzeit die aktuelle Belegung und kannst den Cache leeren.",
                ),
                (
                    "Funktioniert der Cache auch nach dem Auswerfen und erneuten Anstecken der Platte?",
                    "Ja. Die Cache-Schlüssel kombinieren Laufwerks-UUID (bzw. Name + Kapazität bei FAT/exFAT), relativen Pfad, Dateigröße und Änderungszeitstempel. Beim erneuten Anschließen greift der Cache wieder – extern bearbeitete Fotos werden automatisch aktualisiert.",
                ),
                (
                    "Leidet die 100-%-Zoomschärfe durch das Caching?",
                    "Nein. Die zwischengespeicherten Vorschauen (bis 2560 px) dienen nur dem schnellen Blättern in Fenstergröße; sobald du 0 gedrückt hältst oder auf 100 % zoomst, dekodiert Flipic Lens immer die volle Originaldatei vom Laufwerk.",
                ),
                (
                    "Ist das SSD-Caching für externe Festplatten eine Pro-Funktion?",
                    "Nein, es ist kostenlos und sowohl in der Website-Version als auch in der Mac-App-Store-Version enthalten.",
                ),
            ],
        },
        # 5. mac-photo-viewer-benchmark
        {
            "path": "/de/guides/mac-photo-viewer-benchmark/",
            "short": "Tempo- & Speicher-Benchmark",
            "title": "Flipic Lens Tempo- & Speicher-Benchmark (selbst am Mac testen)",
            "title_suffix": True,
            "desc": (
                "Reproduzierbare --bench-Messwerte von Flipic Lens für Öffnungszeit, schnelles "
                "Pfeiltasten-Blättern, 1:1-Zoom, RAM-Bedarf und 50.000+ exFAT-Fotos am Mac."
            ),
            "summary": "Reproduzierbare --bench-Latenzen, RAM-Werte, exFAT-Messungen und exakter Terminal-Befehl",
            "published": "2026-11-22",
            "updated": UPDATED,
            "body": (
                "<p>Geschwindigkeitsversprechen sind schnell geschrieben und schwer zu prüfen. "
                "Flipic Lens bringt daher ein eingebautes <code>--bench</code>-Flag mit, über das du "
                "Öffnungslatenz, schnelles Pfeiltasten-Blättern, 1:1-Zoom-Verzögerung und "
                "Speicherbedarf direkt auf deinem eigenen Mac und mit deinem eigenen Shooting-Ordner "
                "messen kannst.</p>\n"
                "<h2>Basismessung Version 1.0.59 (22.11.2026)</h2>\n"
                "<p><strong>Hardware:</strong> Apple M5 Pro · 64 GB RAM · macOS 26.3.1 · Flipic Lens 1.0.59 (Universal arm64 + x86_64)<br>\n"
                "<strong>Datensatz:</strong> 50 unterschiedliche JPEGs mit 6000×4000 px (24 MP) auf interner SSD</p>\n"
                "<table><thead><tr><th>Messwert</th><th>Ergebnis</th><th>Hinweise</th></tr></thead><tbody>\n"
                f"<tr><td>Installer-Größe (DMG)</td><td>Ca. {SIZE}</td><td>Universal-Binary (Apple Silicon + Intel) + 14 Sprachen</td></tr>\n"
                "<tr><td>Erstes Foto öffnen (<code>firstOpen</code>)</td><td>50 ms</td><td>Vom Ordneröffnen bis zum scharfen ersten Bild</td></tr>\n"
                "<tr><td>Schnelles Pfeiltasten-Halten (40 Schritte)</td><td>p50 = 1 ms · max = 2 ms</td><td>40/40 scharfe Schritte, <code>blankSamples = 0</code></td></tr>\n"
                "<tr><td>Bewusstes Blättern (<code>slowNav</code>)</td><td>p50 = 2 ms · max = 4 ms</td><td>Einzelspur-Hintergrund-Prefetch-Treffer</td></tr>\n"
                "<tr><td>1:1-Vollauflösungs-Zoom (Stall)</td><td>17 ms Main-Thread max</td><td>Off-Thread in IOSurface dekodiert (6000-px-Backing)</td></tr>\n"
                "<tr><td>Physischer RAM-Bedarf</td><td>167 MB Start → 245–302 MB Blättern → 579 MB Spitze bei 1:1</td><td>Cache-Limits skalieren mit dem System-RAM (kleiner auf 8-GB-/16-GB-Macs)</td></tr>\n"
                "</tbody></table>\n"
                "<h2>Messungen für Mega-Ordner &amp; externe exFAT-Laufwerke (1.0.76–1.0.84, Dez. 2026)</h2>\n"
                "<table><thead><tr><th>Szenario</th><th>Vorher</th><th>Ab 1.0.84</th><th>Was geändert wurde</th></tr></thead><tbody>\n"
                "<tr><td>48.000–50.000 Fotos auf exFAT-Volume (Betrachter + Arbeitsbereich)</td><td>~155 s (&gt;2 Min.)</td><td><strong>&lt;1 s (~0,34 s)</strong></td><td>Quadratische Pfadabfragen pro Datei auf exFAT / NTFS beseitigt</td></tr>\n"
                "<tr><td>Doppelklick auf 1 Foto in einem 150.000-Foto-Ordner</td><td>~11 s (interne SSD)</td><td><strong>0,2–0,3 s bis Bild 1</strong></td><td>Angeklicktes Foto öffnet sofort; Rest des Ordners folgt im Hintergrund</td></tr>\n"
                "<tr><td>Pro-Arbeitsbereich mit 170.000 Fotos</td><td>~10 s</td><td><strong>~2 s bis zu den ersten Fotos</strong></td><td>Asynchrones Einlesen + Nachfrage vor Augen-/Unschärfe-/OCR-Scan</td></tr>\n"
                "<tr><td>4-TB-USB-Magnetplatte (exFAT) Kaltstart &amp; Wiederöffnen</td><td>20 s kalt / 17 RAW-Lesezugriffe</td><td><strong>14 s kalt / 1 Lesezugriff</strong></td><td>PNG-, PSD- &amp; RAW-Vorschauen im lokalen 500-MB-SSD-LRU-Cache</td></tr>\n"
                "<tr><td>Sternezähler beim Wiederöffnen im Arbeitsbereich</td><td>Komplettes Neueinlesen</td><td><strong>Sofort da</strong></td><td>Merkt sich gelesene Sterne; liest in Lightroom/Bridge geänderte Dateien neu</td></tr>\n"
                "</tbody></table>\n"
                "<h2>Ehrliche Grenzen der Messung</h2>\n"
                "<ul>\n"
                "<li>Die oberen Basiswerte stammen von einer internen SSD mit synthetischen 24-MP-JPEGs. Große 45–60-MP-Kamera-RAWs (ARW/RAF/CR3), ältere Intel-Macs und rotierende USB-Festplatten messen anders.</li>\n"
                "<li>Auf Macs mit 8 GB und 16 GB RAM deckelt Flipic Lens die Vorschau- und Vollbild-Caches automatisch anteilig am Arbeitsspeicher (<code>mem/48</code> Vorschau, <code>mem/24</code> Vollbild) und gibt entfernte Bilder bei macOS-Speicherdruck frei.</li>\n"
                '<li>Für externe USB-Platten und SD-Karten lies <a href="/de/guides/fast-photo-viewer-external-hard-drive-mac/">wie Flipic Lens externe Laufwerke per 500-MB-SSD-Cache beschleunigt</a>.</li>\n'
                "</ul>\n"
                "<h2>Selbst auf deinen eigenen Fotos nachmessen</h2>\n"
                "<p>Nach der Installation von Flipic Lens führst du diesen Befehl im Terminal aus "
                "(ersetze den Pfad durch einen beliebigen eigenen Foto-Ordner):</p>\n"
                '<pre><code>"/Applications/Flipic Lens.app/Contents/MacOS/Flipic" --bench ~/Pictures/dein-ordner</code></pre>\n'
                "<p>Die App öffnet den Ordner, fährt 40 schnelle Schritte, ruhiges Blättern und einen "
                "1:1-Zoom ab, gibt die <code>BENCH</code>-Zusammenfassung aus und beendet sich, ohne "
                "eine einzige Datei zu verändern.</p>\n"
                '<p>Aktuelle Änderungen findest du im <a href="/de/changelog/">Änderungsprotokoll</a>, '
                'den Vergleich auf Riesen-Laufwerken unter <a href="/de/guides/cull-large-photo-folders-exfat-mac/">100.000+ Fotos &amp; exFAT-Festplatten im Vergleich</a> '
                'und alle Tools im Überblick unter <a href="/de/compare/">Mac-Bildbetrachter und Culling-Tools im Vergleich</a>.</p>'
            ),
            "howto": [],
            "faq": [
                (
                    "Warum zeigt ihr keine direkten Balkendiagramme gegen Konkurrenz-Apps?",
                    "Bildbetrachter unterscheiden sich stark bei Miniatur-Datenbanken, vorgewärmten Caches und der Frage, ob sie eine eingebettete Vorschau oder ein volles RAW-Demosaicing anzeigen – Hersteller-Vergleichsbalken lassen sich daher leicht verzerren. Wir veröffentlichen bewusst nur nachprüfbare --bench-Werte mit exakten Rahmenbedingungen, die du auf deinem eigenen Ordner gegenchecken kannst.",
                ),
                (
                    "Läuft Flipic Lens auch auf einem MacBook Air mit 8 GB RAM flüssig?",
                    "Ja. Vorschau- und Vollbild-Caches schrumpfen automatisch passend zum verbauten Speicher (auf einem 8-GB-Mac liegt das Vorschau-Limit bei rund 170 MB), und Originale in voller Auflösung werden erst beim Hineinzoomen dekodiert und auf zwei Bilder begrenzt.",
                ),
            ],
        },
        # 6. open-source-image-viewers-mac
        {
            "path": "/de/guides/open-source-image-viewers-mac/",
            "short": "Open-Source-Bildbetrachter Mac",
            "title": "Open-Source-Bildbetrachter für Mac (2026): 7 gepflegte Apps",
            "title_suffix": True,
            "desc": (
                "macOS Vorschau blättert nicht durch Ordner. Diese 7 gepflegten Open-Source-"
                "Bildbetrachter für Mac können es – geprüft nach Lizenz, Stärken und Einsatz."
            ),
            "summary": "Sieben gepflegte Open-Source-Optionen für macOS, ihre Stärken und zwei Auslaufmodelle",
            "published": "2026-11-01",
            "updated": UPDATED,
            "body": (
                "<p>macOS Vorschau wechselt nur zwischen Dateien, die du zusammen geöffnet hast – "
                "nach einem Doppelklick auf ein einzelnes Foto lässt sich der restliche Ordner nicht "
                "durchblättern. Die folgenden Bildbetrachter lösen genau das und sind allesamt Open "
                "Source. Alle Angaben wurden im November 2026 anhand der Projektseiten, GitHub-Releases "
                "und Lizenzen geprüft; aktuelle Versionsstände findest du direkt bei den Projekten.</p>\n"
                "<h2>Die engere Auswahl</h2>\n"
                "<table><thead><tr><th>Bildbetrachter</th><th>Lizenz</th><th>Besonders gut für</th></tr></thead><tbody>\n"
                "<tr><td>Flipic Lens</td><td>MIT</td><td>Reine Mac-Nutzer, die das Windows-Bildbetrachter-Gefühl suchen: Pfeiltasten durch den Ordner, 0 für 100-%-Zoom am Zeiger, Sterne, Markierungen und Culling</td></tr>\n"
                "<tr><td>PicView</td><td>GPL-3.0</td><td>Alle, die sowohl Mac als auch Windows nutzen; große Formatliste inkl. Kamera-RAW; <code>brew install picview</code></td></tr>\n"
                '<tr><td><a href="/de/guides/flowvision-alternative/">FlowVision</a></td><td>GPL-3.0</td><td>Ordner als Wasserfall-Raster mit Videos durchstöbern; native Swift-App</td></tr>\n'
                "<tr><td>qView</td><td>GPL-3.0</td><td>Maximalen Minimalismus: praktisch nur Bild und Titelleiste, Pfeiltasten zum Blättern</td></tr>\n"
                "<tr><td>nomacs</td><td>GPL-3.0</td><td>Umsteiger, die es schon von Windows oder Linux kennen; funktionsreich, RAW via LibRaw</td></tr>\n"
                "<tr><td>Oculante</td><td>MIT (Teile GPL)</td><td>Tempo plus leichte Bildbearbeitung; in Rust geschrieben</td></tr>\n"
                "<tr><td>ImageGlass</td><td>GPL-3.0</td><td>Langjährige Windows-Nutzer; die Mac-Version hat gerade die Beta verlassen, setzt macOS 14 und Apple Silicon voraus, Pro-Funktionen sind kostenpflichtig</td></tr>\n"
                "</tbody></table>\n"
                "<h2>Zwei Kandidaten zum Überspringen</h2>\n"
                "<p>Phew öffnet ausschließlich FLIF-Dateien und wird laut Entwickler nicht mehr "
                "weiterentwickelt. Der gepflegte Fork von Sequential hat seit September 2024 kein "
                "neues Release mehr erhalten.</p>\n"
                "<h2>Wenn Open Source kein Muss ist</h2>\n"
                "<p>XnView MP ist für Privat- und Bildungszwecke kostenlos, beherrscht über 500 "
                "Formate und glänzt bei Stapelverarbeitung und Metadaten. FastRawViewer (23,99 US-$ "
                "für zwei Rechner) rendert echte Sensor-RAW-Daten samt RAW-Histogramm und Fokus-Peaking "
                "und ist damit der Spezialist fürs RAW-Culling. Lyn (29,99 US-$) ist ein ausgereifter "
                "kostenpflichtiger Bildbrowser mit HDR- und RAW-Unterstützung.</p>\n"
                "<h2>Welcher passt zu dir?</h2>\n"
                "<ul>"
                '<li>Du willst einfach ein Foto doppelklicken und per Pfeiltasten den Ordner durchgehen: <a href="/de/">Flipic Lens</a>, qView oder PicView. Vom Bediengefühl liegt Flipic Lens am nächsten an IrfanView oder Honeyview.</li>'
                "<li>Du sortierst vor allem RAWs aus und brauchst echtes Sensor-Histogramm und Fokus-Peaking: FastRawViewer.</li>"
                "<li>Du suchst ein großes Allround-Werkzeug zum Verwalten und Konvertieren: XnView MP.</li>"
                '<li>Du magst Raster- und Wasserfall-Ansichten: <a href="/de/guides/flowvision-alternative/">FlowVision</a>.</li>'
                "</ul>\n"
                "<p>Transparenzhinweis: Flipic Lens stammt von den Machern dieser Website. Betrachten, "
                "Sternebewertungen, Markierungen, Filtern und Export sind kostenlos und stehen unter "
                "MIT-Lizenz; ein optionales kostenpflichtiges Pro ergänzt Stapel- und Projektwerkzeuge, "
                "die viele im Alltag gar nicht brauchen.</p>\n"
                f'<figure><img class="shot" src="{SHOTS}filmstrip.webp" alt="Flipic Lens mit unterer Miniaturleiste und Pfeiltasten-Navigation" width="1440" height="900" loading="lazy" decoding="async"><figcaption>Flipic Lens: ein Foto doppelklicken und mit den Pfeiltasten durch den ganzen Ordner blättern.</figcaption></figure>\n'
                '<p>Schwankst du zwischen Photo Mechanic und einem leichteren Betrachter, lies <a href="/de/guides/photo-mechanic-alternative-mac/">Photo Mechanic Alternative für Mac</a>; für den reinen RAW-Ablauf siehe <a href="/de/guides/view-raw-files-mac/">RAW-Dateien am Mac schnell ansehen</a>. Das komplette Feld zeigt <a href="/de/compare/">Mac-Bildbetrachter und Culling-Tools im Vergleich</a>.</p>'
            ),
            "howto": [],
            "faq": [
                (
                    "Welcher Open-Source-Bildbetrachter für Mac ähnelt am stärksten IrfanView oder der Windows-Fotoanzeige?",
                    "Flipic Lens (MIT-Lizenz) kommt dem Windows-Bediengefühl am nächsten: ein Foto doppelklicken, mit ← und → den gesamten Ordner durchgehen, per Mausrad zoomen und mit 0 am Zeiger auf 100 % prüfen.",
                ),
                (
                    "Welche der genannten Open-Source-Viewer unterstützen Kamera-RAW-Dateien auf dem Mac?",
                    "Flipic Lens, PicView, FlowVision und nomacs (über LibRaw) öffnen Kamera-RAW-Formate direkt aus dem Ordner ohne Katalogimport.",
                ),
                (
                    "Warum ist Open Source bei einem Bildbetrachter praktisch?",
                    "Der Quellcode ist öffentlich einsehbar, es gibt keinen Abo- oder Cloud-Zwang, und deine Fotos bleiben vollständig lokal in deinen Finder-Ordnern ohne proprietäre Datenbank.",
                ),
            ],
        },
        # 7. xnview-mp-alternative-mac
        {
            "path": "/de/guides/xnview-mp-alternative-mac/",
            "short": "XnView MP vs. Flipic Lens",
            "title": "XnView MP vs. Flipic Lens: Welcher Mac-Bildbetrachter passt?",
            "title_suffix": True,
            "desc": (
                "XnView MP punktet mit Formatvielfalt, Stapelverarbeitung und Katalog auf Mac, "
                "Windows & Linux. Flipic Lens ist der schlanke Mac-Culler ohne Katalog mit XMP."
            ),
            "summary": "XnView MP für Formatvielfalt und Stapelarbeit, Flipic Lens fürs schnelle Aussortieren",
            "published": "2026-11-08",
            "updated": UPDATED,
            "body": (
                "<p>Greife zu XnView MP, wenn du einen plattformübergreifenden Bildbetrachter und "
                "Organizer mit riesiger Formatliste, Stapelkonvertierung, Umbenennungs-Tools und "
                'optionalem Katalog suchst. Greife zu <a href="/de/">Flipic Lens</a>, wenn du vor '
                "allem einen Ordner öffnen, mit den Pfeiltasten durchblättern, die Schärfe prüfen und "
                "ein Shooting ohne Katalog bewerten möchtest. Beides ergänzt sich prima: XnView MP "
                "für Konvertierung und Verwaltung, Flipic Lens für die schnelle Vorauswahl.</p>\n"
                "<table><thead><tr><th></th><th>XnView MP</th><th>Flipic Lens</th></tr></thead><tbody>"
                "<tr><td>Preismodell</td><td>Kostenlos für Privat-, Bildungs-, öffentliche und gemeinnützige Zwecke; kommerzielle Nutzung kostenpflichtig</td><td>Kostenlos; optionaler Pro-Einmalkauf</td></tr>"
                "<tr><td>Import oder Bibliothek</td><td>Ordnerbrowser; optionaler Katalog</td><td>Kein Import, kein Katalog; liest direkt den Ordner</td></tr>"
                "<tr><td>RAW</td><td>Zeigt Kamera-RAW an; kein RAW-Entwicklungsmodul</td><td>Öffnet Kamera-RAW; 0 zoomt am Mauszeiger auf 100 %</td></tr>"
                "<tr><td>Sternebewertungen</td><td>XMP-Sidecars, Austausch mit Lightroom und Bridge</td><td>1 bis 5 Sterne als Standard-XMP; RAW nutzt gleichnamige .xmp-Sidecars</td></tr>"
                "<tr><td>Parallelvergleich</td><td>Bildvergleich für bis zu 4 Bilder</td><td>C für zwei, ⇧C für vier Bilder mit synchronem Zoom</td></tr>"
                "<tr><td>Geschlossene Augen / Unschärfe / Serien</td><td>Auf offizieller Website nicht aufgeführt</td><td>Ja: Aufräummodus gruppiert Serien, Duplikate, geschlossene Augen und Unschärfe lokal am Mac</td></tr>"
                "<tr><td>Plattform</td><td>macOS, Windows und Linux</td><td>macOS 12 oder neuer</td></tr>"
                "<tr><td>Open Source</td><td>Nein</td><td>Ja, MIT</td></tr>"
                "</tbody></table>\n"
                "<h2>Wo XnView MP stärker ist</h2>\n"
                "<ul>"
                "<li><strong>Formatvielfalt.</strong> Öffnet eine extrem lange Liste von Bild- und Kamera-RAW-Formaten sowie PDF, DICOM und mehr.</li>"
                "<li><strong>Stapelverarbeitung.</strong> Stapelkonvertierung, Stapelumbenennung und ein leistungsfähiges Batch-Modul, das mit XnConvert geteilt wird.</li>"
                "<li><strong>Plattformübergreifend &amp; Katalog.</strong> Läuft auf macOS, Windows und Linux und bietet einen optionalen SQLite-Katalog für die Suche nach Sternen, Labels, Stichwörtern und Metadaten.</li>"
                "</ul>\n"
                "<p><strong>Bildvergleich.</strong> Vergleicht bis zu vier Bilder in einer gemeinsamen Ansicht.</p>\n"
                "<h2>Wo Flipic Lens besser passt</h2>\n"
                "<ul>"
                "<li><strong>Kein Katalog zu pflegen.</strong> Ordner öffnen und losblättern – kein Import, keine Datenbank.</li>"
                "<li><strong>Schärfeprüfung und Vergleich.</strong> 0 gedrückt halten für 100-%-Zoom am Mauszeiger; C und ⇧C vergleichen zwei oder vier Fotos mit synchronem Zoom und Verschieben.</li>"
                "<li><strong>Bewertungen in Standard-XMP.</strong> 1 bis 5 Sterne mit gleichnamigem <code>.xmp</code>-Sidecar bei proprietären RAWs; P-Markierungen werden als Finder-Tags gespeichert.</li>"
                "</ul>\n"
                "<p><strong>Aufräummodus.</strong> Kostenlose lokale Gruppierung ähnlicher Serien, "
                "Duplikate, geschlossener Augen und unscharfer Aufnahmen – du entscheidest, was wegkommt.<br>"
                f"<strong>Klein, kostenlos und lokal.</strong> Rund {SIZE} groß, MIT-lizenziert auf "
                "dem Mac. Pro ist ein Einmalkauf mit 7 Tagen Testphase und ergänzt das "
                "Arbeitsbereich-Raster.</p>\n"
                "<h2>Beide zusammen nutzen</h2>\n"
                "<p>Nutze XnView MP für Formatkonvertierung, komplexe Stapelumbenennung, "
                "Katalogsuchen und plattformübergreifende Projekte. Nutze Flipic Lens, wenn du dich "
                "auf einen Ordner konzentrieren und zügig aussortieren möchtest. Da beide XMP-Sterne "
                "schreiben können, lege am besten eine App für den Bewertungsdurchgang fest, damit "
                "die Sidecars sauber bleiben.</p>\n"
                '<p>Den Gesamtvergleich findest du unter <a href="/de/compare/">Mac-Bildbetrachter und Culling-Tools im Vergleich</a>.</p>'
            ),
            "howto": [],
            "faq": [
                (
                    "Ist XnView MP kostenlos?",
                    "XnView MP ist für private, schulische, öffentliche und gemeinnützige Zwecke kostenlos. Für den gewerblichen Einsatz in Unternehmen ist eine kostenpflichtige Lizenz erforderlich.",
                ),
                (
                    "Öffnet XnView MP mehr Dateiformate als Flipic Lens?",
                    "Ja. XnView MP bietet eine extrem breite Formatunterstützung einschließlich PDF, DICOM und sehr vieler Kamera-RAW-Formate.",
                ),
                (
                    "Muss ich den Katalog in XnView MP benutzen?",
                    "Nein. Du kannst Ordner auch ohne Katalog durchsuchen; der Katalog ist optional und ergänzt vor allem eine schnelle Suche über große Bestände.",
                ),
                (
                    "Kann ich XnView MP und Flipic Lens nebeneinander verwenden?",
                    "Ja. Viele nutzen XnView MP für Konvertierung und Verwaltung und Flipic Lens für die schnelle, katalogfreie Vorauswahl im Ordner.",
                ),
            ],
        },
        # 8. apolloone-alternative
        {
            "path": "/de/guides/apolloone-alternative/",
            "short": "ApolloOne vs. Flipic Lens",
            "title": "ApolloOne vs. Flipic Lens: Zwei Mac-Bildbetrachter im Vergleich",
            "title_suffix": True,
            "desc": (
                "ApolloOne bietet Metadaten-Bearbeitung, Stapel, Split-View, HDR & Quick Edit ohne "
                "Import. Flipic Lens ist der kostenlose Open-Source-Culler mit Aufräummodus."
            ),
            "summary": "ApolloOne für Metadaten und Schnellbearbeitung, Flipic Lens für die erste Auswahl",
            "published": "2026-11-08",
            "updated": UPDATED,
            "body": (
                "<p>Greife zu ApolloOne, wenn du einen nativen Mac-Betrachter mit vollständiger "
                "Metadaten-Bearbeitung, IPTC-Stichwörtern, Split-View-Vergleich, Bildstapeln, HDR "
                'und schneller Bearbeitung ohne Import suchst. Greife zu <a href="/de/">Flipic Lens</a>, '
                "wenn du eine kleinere, kostenlose Open-Source-App mit Fokus auf Pfeiltasten-Blättern, "
                "Schärfeprüfung, Bewertungen und Aufräummodus bevorzugst. Beide lassen sich gut "
                "kombinieren: ApolloOne für Metadaten und Quick Edits, Flipic Lens für das erste "
                "Aussortieren.</p>\n"
                "<table><thead><tr><th></th><th>ApolloOne</th><th>Flipic Lens</th></tr></thead><tbody>"
                "<tr><td>Preismodell</td><td>Kostenlose Edition; kostenpflichtige Max Edition per Abo oder Dauerlizenz</td><td>Kostenlos; optionaler Pro-Einmalkauf</td></tr>"
                "<tr><td>Import oder Bibliothek</td><td>Kein Import; liest Ordner direkt</td><td>Kein Import, kein Katalog; liest direkt den Ordner</td></tr>"
                "<tr><td>RAW</td><td>RawBridge-Engine; RAW, HEIF, TIFF und mehr</td><td>Öffnet Kamera-RAW; 0 zoomt am Mauszeiger auf 100 %</td></tr>"
                "<tr><td>Sternebewertungen</td><td>Sterne, Farbmarkierungen und Finder-Tags als XMP</td><td>1 bis 5 Sterne als Standard-XMP; RAW nutzt gleichnamige .xmp-Sidecars</td></tr>"
                "<tr><td>Parallelvergleich</td><td>Split-View-Vergleich</td><td>C für zwei, ⇧C für vier Bilder mit synchronem Zoom</td></tr>"
                "<tr><td>Geschlossene Augen / Unschärfe / Serien</td><td>Auto-Stack und Focus Score; Erkennung geschlossener Augen auf Website nicht aufgeführt</td><td>Ja: Aufräummodus gruppiert Serien, Duplikate, geschlossene Augen und Unschärfe lokal am Mac</td></tr>"
                "<tr><td>Plattform</td><td>macOS</td><td>macOS 12 oder neuer</td></tr>"
                "<tr><td>Open Source</td><td>Nein</td><td>Ja, MIT</td></tr>"
                "</tbody></table>\n"
                "<h2>Wo ApolloOne stärker ist</h2>\n"
                "<ul>"
                "<li><strong>Metadaten und Stichwörter.</strong> Vollständige EXIF- und IPTC-Bearbeitung, hierarchische Stichwörter und Code-Ersetzungen, als XMP gespeichert.</li>"
                "<li><strong>Mehr Ansichts- und Bearbeitungswerkzeuge.</strong> Tabs und mehrere Fenster, Split-View-Vergleich, HDR-Anzeige und -Export, Videowiedergabe sowie nicht-destruktives Quick Edit.</li>"
                "<li><strong>Serien-Organisation.</strong> Stapel (Stacks) und Auto-Stack fassen Serien in einer Miniatur zusammen, während der Focus Score beim Schärfevergleich hilft.</li>"
                "</ul>\n"
                "<p><strong>Stapelverarbeitung.</strong> Stapelumbenennung und Konvertierung sind direkt eingebaut.</p>\n"
                "<h2>Wo Flipic Lens besser passt</h2>\n"
                "<ul>"
                f"<li><strong>Schlank und Open Source.</strong> Rund {SIZE} groß, MIT-lizenziert auf dem Mac – ganz ohne Import und Katalog.</li>"
                "<li><strong>Culling ohne Einrichtung.</strong> Foto doppelklicken, mit den Pfeiltasten durch den Ordner gehen, 0 für die Schärfeprüfung halten, mit C oder ⇧C vergleichen, mit 1–5 bewerten und mit P markieren.</li>"
                "<li><strong>Sterne und Markierungen an Standardstellen.</strong> Sterne als Standard-XMP mit gleichnamigem <code>.xmp</code>-Sidecar bei proprietären RAWs; P-Markierungen als Finder-Tags.</li>"
                "</ul>\n"
                "<p><strong>Aufräummodus.</strong> Kostenlose lokale Gruppierung von Serien, Duplikaten, "
                "geschlossenen Augen und Unschärfe – du entscheidest selbst, was in den Papierkorb kommt.<br>"
                "<strong>Pro nur bei Bedarf.</strong> Der Arbeitsbereich ergänzt ein Projekt-Raster, "
                "Zoom auf die Augen, Inhalts- und Textsuche und mehr – als Einmalkauf mit 7 Tagen "
                "Testphase.</p>\n"
                "<h2>Beide zusammen nutzen</h2>\n"
                "<p>Nutze ApolloOne, wenn IPTC-Bearbeitung, Stichwörter, HDR oder schnelle "
                "nicht-destruktive Korrekturen anstehen. Nutze Flipic Lens, wenn du einen Ordner "
                "öffnen und zügig die erste Auswahl treffen willst. Flipic Lens zeigt gespeicherte "
                "IPTC-Beschreibungen an und kann zuschneiden und begradigen, bearbeitet aber keine "
                "Metadaten und führt keine Farbkorrekturen durch. Da beide XMP-Bewertungen schreiben, "
                "bleib für den Sterndurchgang am besten bei einer der beiden Apps, wenn du möglichst "
                "aufgeräumte Sidecars möchtest.</p>\n"
                '<p>Den Gesamtvergleich findest du unter <a href="/de/compare/">Mac-Bildbetrachter und Culling-Tools im Vergleich</a>.</p>'
            ),
            "howto": [],
            "faq": [
                (
                    "Ist ApolloOne kostenlos?",
                    "Es gibt eine kostenlose Basis-Edition. Die Max Edition ist ein kostenpflichtiges Upgrade mit 14-tägiger Testphase, wahlweise als Abo oder Dauerlizenz.",
                ),
                (
                    "Importiert ApolloOne meine Fotos in eine Bibliothek?",
                    "Nein. Laut eigener Beschreibung arbeitet ApolloOne direkt auf deinen Ordnern, ohne eine einzige Datei zu importieren.",
                ),
                (
                    "Welche App erkennt geschlossene Augen?",
                    "Der Aufräummodus von Flipic Lens gruppiert geschlossene Augen, Unschärfe, Serien und Duplikate lokal auf deinem Mac. ApolloOne dokumentiert Auto-Stack und Focus Score, listet aber keine Blinzler-Erkennung.",
                ),
                (
                    "Kann ich beide Programme zusammen nutzen?",
                    "Ja. ApolloOne eignet sich für Metadaten, HDR und schnelle Korrekturen, Flipic Lens für das schnelle, katalogfreie Aussortieren.",
                ),
            ],
        },
        # 9. flowvision-alternative
        {
            "path": "/de/guides/flowvision-alternative/",
            "short": "FlowVision vs. Flipic Lens",
            "title": "FlowVision für macOS vs. Flipic Lens: Welcher ist besser? (2026)",
            "title_suffix": True,
            "desc": (
                "FlowVision auf macOS vs. Flipic Lens: Wasserfall-Raster gegen Pfeiltasten-"
                "RAW-Culling, Tempo auf externen Platten, Video und macOS-Support im Vergleich."
            ),
            "summary": "Zwei kostenlose, native Open-Source-Bildbetrachter für macOS im direkten Vergleich",
            "published": "2026-11-07",
            "updated": UPDATED,
            "body": (
                "<p><strong>FlowVision</strong> und <strong>Flipic Lens</strong> zählen zu den "
                "beliebtesten kostenlosen, nativen Open-Source-Bildbetrachtern in Swift für macOS – "
                "verfolgen aber zwei unterschiedliche Ansätze. FlowVision öffnet Ordner als "
                "Wasserfall- oder Rasteransicht inklusive Videos direkt neben den Fotos. Flipic Lens "
                "stellt ein Foto nach dem anderen in den Mittelpunkt: Doppelklick auf ein Bild, "
                "mit <kbd>←</kbd> <kbd>→</kbd> durchblättern, Schärfe bei 100 % prüfen und Treffer "
                "mit Standard-XMP-Sternen bewerten. Welcher besser passt, hängt davon ab, ob du eher "
                "in Rastern stöberst oder Bild für Bild aussortierst.</p>\n"
                "<h2>FlowVision (macOS) vs. Flipic Lens auf einen Blick</h2>\n"
                "<table><thead><tr><th>Funktion</th><th>FlowVision (macOS)</th><th>Flipic Lens (macOS)</th></tr></thead><tbody>\n"
                "<tr><td>Preis</td><td>Kostenlos</td><td>Kostenloser Kern; optionaler Pro-Einmalkauf</td></tr>\n"
                "<tr><td>Lizenz</td><td>GPL-3.0</td><td>MIT</td></tr>\n"
                "<tr><td>Mindest-macOS</td><td>macOS 11.0+</td><td>macOS 12.0+ (Apple Silicon &amp; Intel)</td></tr>\n"
                "<tr><td>Hauptansicht</td><td>Wasserfall- &amp; Rasterbrowser</td><td>Einzelbild-Betrachter + unterer Filmstreifen (Raster im Pro-Arbeitsbereich)</td></tr>\n"
                "<tr><td>Kamera-RAW</td><td>Ja</td><td>Ja (20+ RAW-Formate + verlustfreie 90°-Drehung für gepaarte JPG/RAW)</td></tr>\n"
                "<tr><td>Videowiedergabe</td><td>Direkt in derselben Rasteransicht integriert</td><td>Spielt MP4/MOV/M4V nahtlos in der Ordnerreihenfolge ab</td></tr>\n"
                "<tr><td>Culling &amp; XMP-Bewertungen</td><td>Dateiverwaltung, Tags &amp; Bewertungen</td><td>1–5 XMP-Sterne &amp; Farbtasten 6–9 (Lightroom-/Capture-One-kompatibel), Aufräummodus</td></tr>\n"
                "<tr><td>Schärfe- &amp; Belichtungsprüfung</td><td>Basisansicht &amp; Zoom</td><td>Kostenlos: <kbd>0</kbd> halten für 100-%-Zoom, <kbd>H</kbd> Histogramm, <kbd>J</kbd> Clipping, <kbd>K</kbd> Peaking, <kbd>A</kbd> AF-Messfeld</td></tr>\n"
                "<tr><td>Cache für externe Platten / SD-Karten</td><td>Standard-Ordnerlesevorgänge</td><td>Integrierter 500-MB-Mac-SSD-Vorschau-Cache + sequenzielles HDD-Lesen</td></tr>\n"
                "<tr><td>Ideal für</td><td>Referenzsammlungen &amp; gemischte Foto-/Video-Ordner</td><td>Schnelles Pfeiltasten-Culling nach dem Shooting ohne Import</td></tr>\n"
                "</tbody></table>\n"
                "<h2>FlowVision auf macOS: Stärken und Grenzen</h2>\n"
                "<p>FlowVision glänzt immer dann, wenn du visuell in ganzen Ordnern denkst. Das "
                "typische Wasserfall-Layout zeigt Bilder mit unterschiedlichen Seitenverhältnissen "
                "nebeneinander ohne störenden Zuschnitt – stark für Download-Ordner, Design-Referenzen "
                "und gemischte Foto-/Video-Archive. Direkt beim Stöbern kannst du Dateien verschieben, "
                "kopieren, umbenennen, taggen und zwischen Ordnern springen. Die App ist nativ in "
                "Swift geschrieben, steht unter GPL-3.0 und läuft ab macOS 11.0.</p>\n"
                "<p>Weniger leichtfüßig wirkt FlowVision beim klassischen Einzelbild-Culling: Wenn du "
                "nach einem Shooting ein RAW doppelklickst, per Pfeiltasten durch 500 Aufnahmen "
                "fliegst, die Augenschärfe prüfst, Histogramm und AF-Messfeld kontrollierst und "
                "XMP-Sterne direkt an Lightroom oder Capture One übergeben willst, spart ein "
                "spezialisierter Culling-Betrachter spürbar Reibung.</p>\n"
                "<h2>Flipic Lens auf macOS: Stärken und Grenzen</h2>\n"
                '<p><a href="/de/">Flipic Lens</a> setzt am anderen Ende an: Ein Foto füllt das '
                "Fenster, darunter läuft ein frei scrollbarer Filmstreifen. Klicke ein beliebiges "
                "Foto im Finder doppelt an und gehe mit <kbd>←</kbd> <kbd>→</kbd> durch den ganzen "
                "Ordner. Halte <kbd>0</kbd> für die 100-%-Schärfeprüfung direkt am Mauszeiger, nutze "
                "<kbd>H</kbd>/<kbd>J</kbd>/<kbd>K</kbd>/<kbd>A</kbd> für Live-RGB-Histogramm, "
                "Lichter-/Tiefen-Clipping, Fokus-Peaking und Kamera-AF-Messfeld und vergib mit "
                "<kbd>1</kbd>–<kbd>5</kbd> Standard-XMP-Sterne (nicht-destruktive <code>.xmp</code>-Sidecars "
                "für RAW). Der Aufräummodus gruppiert Serien, Duplikate, geschlossene Augen und "
                "Unschärfe lokal auf deinem Mac, und der interne 500-MB-SSD-Cache beschleunigt "
                "externe Festplatten und exFAT-SD-Karten. Flipic Lens steht unter MIT-Lizenz "
                f"(Download ca. {SIZE}, macOS 12+).</p>\n"
                "<p>Wo Flipic Lens in der kostenlosen Version bewusster verzichtet: Suchst du in "
                "erster Linie ein Wasserfall-Raster für gemischte Referenzordner oder tiefe "
                "Ordnerbaum-Dateiverwaltung, liefert FlowVision das Raster sofort kostenlos (bei "
                "Flipic Lens steckt das Projekt-Raster über mehrere Ordner im optionalen "
                "Pro-Arbeitsbereich).</p>\n"
                "<h2>FlowVision vs. Flipic Lens: Welches Tool passt besser?</h2>\n"
                "<ul>"
                "<li><strong>Wähle FlowVision für macOS,</strong> wenn du ein kostenloses Wasserfall- oder Raster-Layout willst, um ganze Ordner voller Bilder und Videos auf einen Blick zu scannen – oder wenn dein Mac noch mit macOS 11/12 läuft.</li>"
                "<li><strong>Wähle Flipic Lens für macOS,</strong> wenn du Windows-typisches Pfeiltasten-Blättern nach einem Doppelklick, schnelles RAW-Culling auf externen Platten, XMP-Sterne für Lightroom/Capture One und kostenlose Prüf-Overlays (Fokus-Peaking, Histogramm, AF-Messfeld) willst.</li>"
                "<li><strong>Einfach beide installieren:</strong> Beide sind kostenlose, schlanke, native Open-Source-Apps ohne Katalogzwang. Viele Mac-Nutzer nehmen FlowVision für visuelle Ordnerraster und Flipic Lens als Standard-Betrachter beim Doppelklick.</li>"
                "</ul>\n"
                "<h2>Fakten &amp; Links zu FlowVision</h2>\n"
                '<p>FlowVision findest du auf <a href="https://github.com/netdcy/FlowVision">github.com/netdcy/FlowVision</a> '
                'und <a href="https://flowvision.app/">flowvision.app</a> (GPL-3.0, macOS 11.0+, Kamera-RAW '
                'und Video). Das breitere macOS-Feld zeigen <a href="/de/compare/">Mac-Bildbetrachter und Culling-Tools im Vergleich</a> '
                'und <a href="/de/guides/open-source-image-viewers-mac/">Open-Source-Bildbetrachter für Mac</a>.</p>'
            ),
            "howto": [],
            "faq": [
                (
                    "FlowVision vs. Flipic Lens: Was ist unter macOS besser?",
                    "FlowVision ist besser, wenn du Ordner vorwiegend in einer Wasserfall- oder Rasteransicht samt Videos durchstöberst (oder noch macOS 11/12 nutzt). Flipic Lens ist besser, wenn du ein Foto doppelklickst, mit Pfeiltasten blätterst, 100-%-Schärfe, Histogramm und AF-Messfeld prüfst, RAWs auf externen Platten aussortierst und XMP-Sterne an Lightroom oder Capture One übergibst.",
                ),
                (
                    "Ist FlowVision für macOS kostenlos und Open Source?",
                    "Ja. FlowVision ist kostenlos und Open Source unter GPL-3.0; der Kern-Bildbetrachter und die Culling-Werkzeuge von Flipic Lens sind kostenlos und Open Source unter MIT-Lizenz.",
                ),
                (
                    "Unterstützt FlowVision Kamera-RAW und Video auf dem Mac?",
                    "Ja. FlowVision unterstützt Kamera-RAW-Formate und spielt Videos direkt im Ordnerbrowser ab. Flipic Lens öffnet ebenfalls über 20 Kamera-RAW-Formate sowie MP4-/MOV-Videos im Ordnerfluss und ergänzt verlustfreie 90°-Drehung für JPG+RAW-Paare sowie einen SSD-Cache für externe Laufwerke.",
                ),
                (
                    "Gibt es eine FlowVision-Alternative für Pfeiltasten-Culling am Mac?",
                    "Flipic Lens ist die naheliegendste Open-Source-Alternative unter macOS, wenn dir Einzelbild-Culling per Pfeiltaste lieber ist als ein Wasserfall-Raster: ein Foto doppelklicken, mit ← → blättern, 0 für 100-%-Zoom halten und 1–5 als Standard-XMP bewerten.",
                ),
                (
                    "Kann ich FlowVision und Flipic Lens auf denselben Fotoordnern nutzen?",
                    "Ja. Keine der beiden Apps importiert deine Fotos in eine geschlossene Datenbank – beide lesen direkt deine bestehenden Finder-Ordner.",
                ),
            ],
        },
        # 10. read-iptc-caption-mac
        {
            "path": "/de/guides/read-iptc-caption-mac/",
            "short": "IPTC-Bildbeschreibung am Mac lesen",
            "title": "IPTC-Bildbeschreibung (Caption) am Mac lesen und übersetzen",
            "title_suffix": True,
            "desc": (
                "Bildbeschreibungen stecken im IPTC-Feld Description in der Datei. "
                "So findest du sie in macOS Vorschau, liest sie in Flipic Lens und übersetzt offline."
            ),
            "summary": "Wo die Bildbeschreibung gespeichert ist – und wie du sie am Mac liest und übersetzt",
            "published": "2026-11-14",
            "updated": UPDATED,
            "body": (
                "<p>Eine zu einem Foto verfasste Bildunterschrift steckt direkt in der Bilddatei – "
                "in einem Metadatenfeld, das der IPTC Photo Metadata Standard „Description“ nennt. "
                "Am Mac kannst du im Infofenster von Vorschau danach suchen oder das Foto in Flipic "
                "Lens öffnen und <kbd>I</kbd> drücken: Dann erscheinen Überschrift und Beschreibung "
                "sofort ganz oben in der Foto-Info-Leiste.</p>\n"
                "<h2>Wo die Bildbeschreibung gespeichert ist</h2>\n"
                "<p>Die IPTC-Spezifikation definiert Description als „A textual description, "
                "including captions, of the image“ und bezeichnet das Feld als Caption/Description. "
                "In XMP wird es als <code>dc:description</code> abgelegt, im älteren IIM-Format als "
                '<code>2:120 Caption/Abstract</code> (<a href="https://iptc.org/std/photometadata/specification/IPTC-PhotoMetadata-2025.1.html#description">IPTC Photo Metadata Standard 2025.1, Description</a>).</p>\n'
                "<p>Daneben existiert das eigene Feld Headline, definiert als „A brief synopsis of the "
                "caption“ – laut Spezifikation ausdrücklich nicht dasselbe wie Title "
                '(<a href="https://iptc.org/std/photometadata/specification/IPTC-PhotoMetadata-2025.1.html#headline">Headline</a>). '
                "Beide gehören zu IPTC Core, einem der beiden Schemata des Standards; das zweite ist "
                'IPTC Extension (<a href="https://iptc.org/standards/photo-metadata/iptc-standard/">IPTC Photo Metadata Standard</a>).</p>\n'
                "<h2>In macOS Vorschau nachschlagen</h2>\n"
                "<p>Apples Anleitung zu Vorschau beschreibt das Infofenster (Inspektor) als Ort für "
                "Bilddaten wie Dateigröße, Autorenname und Bildauflösung. Öffne das Foto in Vorschau "
                "und klicke in der Symbolleiste auf den Info-Button (<kbd>⌘I</kbd>). Im Reiter "
                "<strong>Weitere Infos</strong> zeigt Vorschau Bilddaten in verschiedenen Formaten "
                "sowie Angaben zum Aufnahmeort; im Reiter <strong>Schlagwörter</strong> stehen die "
                'zugewiesenen Stichwörter (<a href="https://support.apple.com/guide/preview/view-information-about-pdfs-and-images-prvw9c94f0a4/mac">Informationen zu PDFs und Bildern in Vorschau anzeigen</a>).</p>\n'
                "<p>Da Apples Dokumentation nicht jedes einzelne Feld auflistet, lohnt in der Praxis "
                "ein Blick durch die Unterreiter unter „Weitere Infos“ deiner Datei.</p>\n"
                "<h2>In Flipic Lens lesen</h2>\n"
                "<ol>"
                "<li>Öffne das Foto in Flipic Lens. Mit den Pfeiltasten blätterst du direkt durch den restlichen Ordner.</li>"
                "<li>Drücke <kbd>I</kbd>, um die Foto-Info-Leiste einzublenden. Die in der Datei hinterlegte Überschrift (IPTC Headline) und Bildbeschreibung (IPTC Description) stehen ganz oben, gefolgt von Urheber, Quelle/Credit, Copyright, Ort und Stichwörtern.</li>"
                "<li>Drücke <kbd>⇧I</kbd> oder nutze den Umschalter oben rechts in der Leiste, um von der Kurzansicht auf <strong>Alle</strong> zu wechseln.</li>"
                "</ol>\n"
                "<p>Die Ansicht <strong>Alle</strong> gliedert sich in sechs Gruppen: "
                "<strong>Beschreibung</strong>, <strong>Urheber und Rechte</strong>, "
                "<strong>Aufnahme</strong>, <strong>Bild</strong>, <strong>Ort</strong> und "
                "<strong>Datei</strong>. Sie zeigt unter anderem Farbmodell, Ausrichtung, Auflösung "
                "und die Übertragungsreferenz von Presseagenturen. Jeder Text in der Leiste lässt "
                "sich markieren und kopieren, Links innerhalb einer Beschreibung sind direkt "
                "anklickbar – alles in der kostenlosen Version.</p>\n"
                "<h2>Bildbeschreibungen offline übersetzen</h2>\n"
                "<p>Ist die Beschreibung in einer anderen Sprache als deine App-Oberfläche verfasst, "
                "erscheint direkt darunter der Button <strong>Übersetzen</strong>. Die Übersetzung "
                "wird unter dem Original angezeigt; der Originaltext bleibt unverändert stehen.</p>\n"
                "<p>Flipic Lens nutzt dafür die in macOS integrierte Übersetzungsfunktion. Alles "
                "läuft lokal auf deinem Mac, es wird kein Text an einen Server gesendet. Beim ersten "
                "Übersetzen aus einer neuen Sprache bietet macOS an, das passende Sprachpaket "
                "herunterzuladen. Voraussetzung ist macOS 15 oder neuer.</p>\n"
                "<p>Wenn jede fremdsprachige Beschreibung sofort ohne Klick übersetzt werden soll, "
                "aktiviere <strong>Einstellungen › Ansicht › Fotobeschreibungen automatisch übersetzen</strong> "
                "(standardmäßig aus).</p>\n"
                "<h2>Lesen statt Bearbeiten</h2>\n"
                '<p><a href="/de/">Flipic Lens</a> liest IPTC-Daten, verändert sie und andere '
                "Metadaten jedoch bewusst nicht. Um Bildbeschreibungen zu verfassen, Copyright-Hinweise "
                "zu ändern oder Stichwörter einzutragen, greife zu einem Metadaten-Editor, einem "
                "Asset-Browser mit IPTC-Werkzeugen oder einer Ingest-/Versand-Software. Welche Apps "
                'das abdecken, zeigt <a href="/de/compare/">Mac-Bildbetrachter und Culling-Tools im Vergleich</a>.</p>'
            ),
            "howto": [
                "Foto in Flipic Lens öffnen",
                "I drücken, um die Foto-Info-Leiste einzublenden; Überschrift und Beschreibung aus der Datei stehen ganz oben",
                "⇧I drücken, um zwischen der Kurzansicht und allen Metadaten-Gruppen zu wechseln",
                "Bei fremdsprachigen Beschreibungen direkt darunter auf „Übersetzen“ klicken (ab macOS 15)",
            ],
            "faq": [
                (
                    "Wo wird die Bildbeschreibung (Caption) eines Fotos gespeichert?",
                    "Direkt in den Metadaten der Datei im IPTC-Feld Description (Caption/Description). In XMP heißt das Feld dc:description, im älteren IIM-Standard 2:120 Caption/Abstract.",
                ),
                (
                    "Wie zeige ich die Bildbeschreibung in den Metadaten auf einem Mac an?",
                    "In macOS Vorschau öffnest du das Bild, klickst auf den Info-Button (⌘I) und schaust unter „Weitere Infos“ nach. In Flipic Lens genügt ein Druck auf I – die gespeicherte Beschreibung steht direkt oben in der Foto-Info-Leiste.",
                ),
                (
                    "Kann Flipic Lens die IPTC-Beschreibung auch bearbeiten?",
                    "Nein. Flipic Lens liest IPTC-Metadaten ausschließlich und verändert die Dateien nicht. Zum Schreiben oder Ändern von Beschreibungen brauchst du ein Tool mit IPTC-Bearbeitung.",
                ),
                (
                    "Werden meine Bildbeschreibungen zum Übersetzen an einen Server gesendet?",
                    "Nein. Die Übersetzung nutzt die lokale Systemübersetzung von macOS (ab macOS 15) direkt auf deinem Mac. Nur beim ersten Einsatz einer Sprache lädt macOS auf Wunsch das jeweilige Sprachpaket herunter.",
                ),
                (
                    "Ist das Lesen und Übersetzen von IPTC-Beschreibungen eine Pro-Funktion?",
                    "Nein. Die Foto-Info-Leiste, alle IPTC-Beschreibungsfelder und die lokale Übersetzung gehören zur kostenlosen Version.",
                ),
            ],
        },
        # 11. view-raw-files-mac
        {
            "path": "/de/guides/view-raw-files-mac/",
            "short": "RAW-Dateien am Mac ansehen",
            "title": "RAW-Dateien am Mac schnell ansehen & prüfen (ohne Katalog)",
            "title_suffix": True,
            "desc": (
                "Ordner voller Kamera-RAWs am Mac per Pfeiltasten durchblättern, Schärfe bei 100 % "
                "prüfen, mit 1–5 bewerten und gleichnamige RAW+JPG-Paare sauber zusammenhalten."
            ),
            "summary": "RAW-Ordner direkt öffnen, mit Pfeiltasten blättern und Schärfe bei 100 % prüfen",
            "published": "2026-11-07",
            "updated": UPDATED,
            "body": (
                "<p>Kopiere die RAW-Dateien von der Speicherkarte in einen Ordner auf deinem Mac, "
                "öffne den Ordner in Flipic Lens, klicke ein beliebiges Bild doppelt an und blättere "
                "mit <kbd>←</kbd> <kbd>→</kbd> durch die ganze Serie – ohne Import und ohne Katalog. "
                "Flipic Lens öffnet gängige Kamera-RAW-Formate wie ARW, CR2, CR3, NEF, RAF und DNG.</p>\n"
                "<h2>Übersicht (Quick Look) oder Ordner-Bildbetrachter?</h2>\n"
                "<p>Die Finder-Übersicht (Quick Look) ist praktisch für einen kurzen Blick auf wenige "
                "Dateien: im Finder markieren, <kbd>Leertaste</kbd> drücken und mit den Pfeiltasten "
                "durch die Auswahl springen. Die Grenze zeigt sich schnell: Du blätterst nur durch "
                "deine aktuelle Markierung, nicht durch den ganzen Ordner.</p>\n"
                "<p>Zudem ist Quick Look flüchtig – schließt du das Fenster, ist die Stelle weg. "
                "Ein Ordnerbetrachter hält den Ordner offen, sodass du nach einer Pause an genau "
                "derselben Aufnahme weitermachst.</p>\n"
                "<p>Sobald du bei einem Bild starten und einfach weiterblättern möchtest, ist ein "
                "Ordnerbetrachter im Vorteil. Flipic Lens liest den Ordner so, wie er auf der Platte "
                "liegt: Das nächste Bild ist immer wirklich das nächste im Ordner (die Wege über "
                'Vorschau und Übersicht stehen unter <a href="/de/guides/mac-preview-next-image/">Nächstes Bild in macOS Vorschau</a>). '
                "Sortieren kannst du nach Name, Aufnahmedatum, Änderungsdatum oder Dateigröße.</p>\n"
                "<h2>Erst Schärfe prüfen, dann bewerten</h2>\n"
                "<p>Zeige mit der Maus auf die Augen oder ein feines Detail und halte <kbd>0</kbd> "
                "gedrückt, um genau an dieser Stelle auf 100 % zu zoomen; loslassen passt das Bild "
                "wieder ein. <kbd>I</kbd> zeigt Kamera, Objektiv, Verschlusszeit, Blende, ISO und "
                "Aufnahmedatum. Liegen zwei Aufnahmen dicht beieinander, drücke <kbd>C</kbd> für den "
                "2er-Vergleich oder <kbd>⇧C</kbd> für vier Bilder nebeneinander.</p>\n"
                "<p>Gerade bei Serienbildern erspart dir der Parallelvergleich das ständige Hin- und "
                "Herwechseln aus dem Gedächtnis. Zoomstufe und Bildausschnitt bleiben in allen "
                "Feldern synchron – ideal für Augen und Mimik.</p>\n"
                "<p>Danach bewertest du mit <kbd>1</kbd> bis <kbd>5</kbd> und markierst Favoriten "
                "mit <kbd>P</kbd>. Bewertungen landen als Standard-XMP: bei JPEG, HEIC und TIFF "
                "direkt in der Datei, bei proprietären RAW-Formaten in einem gleichnamigen "
                "<code>.xmp</code>-Sidecar. Die RAW-Datei selbst bleibt unangetastet.</p>\n"
                f'<figure><img class="shot" src="{SHOTS}zoom.webp" alt="Flipic Lens zoomt am Mauszeiger auf 100 % zur Schärfeprüfung einer RAW-Datei" width="1440" height="900" loading="lazy" decoding="async"><figcaption>Taste 0 gedrückt halten zur 100-%-Schärfeprüfung; loslassen passt das Bild wieder ein.</figcaption></figure>\n'
                "<h2>Eine einfache RAW-Routine</h2>\n"
                "<ol>"
                "<li>Speicherkarte in einen Ordner kopieren – noch nichts umbenennen.</li>"
                '<li>Ordner in <a href="/de/">Flipic Lens</a> öffnen, ab dem ersten Bild durchblättern und bei jedem fraglichen Bild kurz <kbd>0</kbd> zur Schärfekontrolle halten.</li>'
                "<li>Treffer mit <kbd>1</kbd> bis <kbd>5</kbd> bewerten, Bearbeitungskandidaten mit <kbd>P</kbd> markieren und erst zum Schluss den Ausschuss aussortieren.</li>"
                "</ol>\n"
                "<h2>Gleichnamige RAW- und JPG-Dateien</h2>\n"
                "<p>Speichert deine Kamera parallel RAW und JPG, zeigt die kostenlose Version beide "
                "Dateien einzeln an, behandelt sie beim Bewerten, Löschen, Verschieben und Exportieren "
                "aber bereits als Paar – und auch der Aufräummodus zählt sie als eine Aufnahme. Die "
                "Pro-Version fasst das Paar auf Wunsch zu einem Eintrag zusammen; mit <kbd>V</kbd> "
                "wechselst du im Handumdrehen zwischen RAW und JPG.</p>\n"
                '<p>Für Serienvergleiche lies <a href="/de/guides/compare-photos-side-by-side-mac/">Ähnliche Fotos am Mac nebeneinander vergleichen</a>. '
                "Um Flipic Lens als Standardbetrachter einzurichten, öffne die Einstellungen "
                "(<kbd>⌘,</kbd>) und klicke auf <strong>Als Standard festlegen</strong> – gängige "
                "Bildformate und Kamera-RAWs werden in einem Rutsch zugeordnet.</p>\n"
                '<p>Suchst du noch den passenden Viewer, hilft <a href="/de/guides/open-source-image-viewers-mac/">Open-Source-Bildbetrachter für Mac</a>; '
                'für ein ganzes Event-Shooting siehe <a href="/de/guides/cull-photos-on-mac/">Hunderte Eventfotos am Mac aussortieren</a>.</p>'
            ),
            "howto": [],
            "faq": [
                (
                    "Verändert das Ansehen oder Bewerten meine RAW-Datei?",
                    "Nein. Beim Betrachten wird die Datei nur gelesen. Sternebewertungen landen bei proprietären RAW-Formaten in einer gleichnamigen .xmp-Sidecar-Datei – das RAW selbst bleibt unberührt.",
                ),
                (
                    "Kann ich RAW und JPG als ein einziges Foto anzeigen lassen?",
                    "In der kostenlosen Version erscheinen beide Dateien einzeln, werden aber beim Bewerten, Löschen, Verschieben und Exportieren als Paar behandelt. Mit Pro kannst du Paare zusammenfassen und per Taste V zwischen RAW und JPG umschalten.",
                ),
                (
                    "Welche Kamera-RAW-Formate öffnet Flipic Lens?",
                    "Alle gängigen RAW-Formate einschließlich ARW, CR2, CR3, NEF, RAF und DNG – grundsätzlich zudem weitere Formate, die macOS dekodieren kann.",
                ),
            ],
        },
        # 12. irfanview-for-mac
        {
            "path": "/de/guides/irfanview-for-mac/",
            "short": "IrfanView-Alternative für Mac",
            "title": "IrfanView für Mac (2026): 3 kostenlose macOS-Alternativen",
            "title_suffix": False,
            "desc": "Es gibt keinen nativen IrfanView-Download für macOS. Vergleiche 3 kostenlose Mac-Alternativen (Flipic Lens, XnView MP, qView) mit Pfeiltasten & Stapelkonvertierung.",
            "summary": "Fotos per Pfeiltaste durchblättern, zoomen und stapelweise konvertieren",
            "published": "2026-12-13",
            "updated": "2026-12-27",
            "paging_demo": True,
            "body": (
                '<p>Eine native Version von IrfanView für macOS gibt es laut <a href="https://www.irfanview.com/faq.htm">offizieller FAQ</a> nicht. Wer bisher die Windows-Version genutzt hat, kann je nach Aufgabe zwischen drei Mac-Apps wählen.</p>'
                "<h2>Welche Alternative passt zu dir?</h2>"
                '<ul><li><a href="/de/">Flipic Lens</a> öffnet den Ordner über ein einzelnes Foto. Mit den Pfeiltasten blätterst du weiter, mit dem Mausrad zoomst du. Halte <kbd>0</kbd> für die Ansicht bei 100 % gedrückt.</li>'
                "<li>qView eignet sich für eine schlichte Bildansicht mit wenigen Bedienelementen.</li>"
                "<li>XnView MP verbindet die Vorschau in einem Raster mit Dateiverwaltung und Stapelverarbeitung.</li></ul>"
                "<h2>Mehrere Bilder konvertieren</h2>"
                '<p>Markiere die Fotos in Flipic Lens. Öffne mit <kbd>⇧⌘C</kbd> die Stapelkonvertierung, wähle Format und Größe und speichere die Kopien in einem eigenen Ordner. Zur Anleitung für <a href="/de/guides/batch-convert-heic-to-jpg-mac/">HEIC in JPG</a>.</p>'
                "<h2>Mit den Pfeiltasten ausprobieren</h2>"
                "<p>Öffne auf dem Mac ein Foto über das Finder-Menü „Öffnen mit“ in Flipic Lens. Hier kannst du mit den Pfeiltasten oder den beiden Schaltflächen durch acht Beispielbilder blättern.</p>"
            ),
            "howto": [],
            "faq": [
                (
                    "Läuft IrfanView auf einem MacBook mit Apple Silicon (M1, M2, M3, M4)?",
                    "Eine native macOS-Version von IrfanView gibt es nicht. Statt einer Bastellösung über Wine bieten native Mac-Apps wie Flipic Lens (Universal Binary für Apple Silicon & Intel), XnView MP oder qView sofortige Pfeiltasten-Navigation ohne Umwege.",
                ),
                (
                    "Welche IrfanView-Alternative am Mac unterstützt Pfeiltasten und Mausrad-Zoom wie unter Windows?",
                    "Flipic Lens ist genau auf diese Gewohnheit ausgelegt: ein Foto im Finder doppelklicken, mit ← und → den gesamten Ordner durchgehen, mit dem Mausrad zoomen und mit ⌘⌫ Ausschuss in den Papierkorb legen.",
                ),
                (
                    "Kann ich Flipic Lens auch für einfache Stapelkonvertierung und Umbenennung nutzen?",
                    "Ja. Der kostenlose Kern von Flipic Lens enthält Stapelkonvertierung (⇧⌘C, z. B. HEIC zu JPG), Stapelumbenennung per EXIF-Vorlage sowie Zuschneiden und Begradigen (⇧R).",
                ),
            ],
        },
        # 13. batch-convert-heic-to-jpg-mac
        {
            "path": "/de/guides/batch-convert-heic-to-jpg-mac/",
            "short": "HEIC in JPG umwandeln (Stapel)",
            "title": "HEIC in JPG umwandeln am Mac: 4 kostenlose Wege (Stapel)",
            "title_suffix": True,
            "desc": (
                "Vier kostenlose Wege, iPhone-HEIC-Fotos am Mac im Stapel in JPG umzuwandeln: "
                "Finder-Schnellaktion, Vorschau-Export, sips im Terminal oder Flipic Lens."
            ),
            "summary": "Finder-Schnellaktion, Vorschau, Terminal-Befehl sips oder ganze Ordner auf einmal",
            "published": "2026-12-13",
            "updated": UPDATED,
            "body": (
                "<p>iPhones speichern Fotos standardmäßig als HEIC: angenehm kleine Dateien, die aber "
                "viele Windows-PCs, Web-Formulare und ältere Programme nicht öffnen können. Dein Mac "
                "wandelt HEIC ohne kostenpflichtige Zusatzsoftware in JPG um – der Unterschied liegt "
                "darin, wie viele Dateien du gleichzeitig schaffst und wie viele Klicks es kostet.</p>\n"
                "<h2>1. Finder: Schnellaktion „Bild konvertieren“</h2>\n"
                "<ol>"
                "<li>Markiere die gewünschten HEIC-Dateien im Finder.</li>"
                "<li>Klicke mit der rechten Maustaste (oder <kbd>⌃</kbd>-Klick) und wähle <strong>Schnellaktionen › Bild konvertieren</strong>.</li>"
                "<li>Wähle <strong>JPEG</strong> und <strong>Originalgröße</strong> und klicke auf <strong>In JPEG konvertieren</strong>.</li>"
                "</ol>\n"
                "<p>Die neuen JPGs landen direkt neben den Originalen. Seit macOS 12 fest eingebaut "
                "und praktisch für ein paar Dutzend Fotos.</p>\n"
                "<h2>2. Aus macOS Vorschau exportieren</h2>\n"
                "<p>Öffne alle gewünschten Fotos gemeinsam in Vorschau, markiere sämtliche Miniaturen "
                "in der Seitenleiste (<kbd>⌘A</kbd>), wähle <strong>Ablage › Ausgewählte Bilder "
                "exportieren…</strong> und stelle unter <strong>Optionen</strong> das Format auf JPEG.</p>\n"
                "<h2>3. Der Befehl <code>sips</code> im Terminal</h2>\n"
                '<pre><code>mkdir -p jpg &amp;&amp; for f in *.HEIC *.heic; do [ -e "$f" ] &amp;&amp; sips -s format jpeg "$f" --out "jpg/${f%.*}.jpg"; done</code></pre>\n'
                "<p>Direkt im jeweiligen Foto-Ordner ausführen. Alle Ergebnisse landen sauber im "
                "Unterordner <code>jpg</code>, und auch tausende Dateien laufen zuverlässig durch.</p>\n"
                "<h2>4. Flipic Lens: Einen ganzen Ordner auf einmal konvertieren</h2>\n"
                "<ol>"
                '<li>Öffne den Ordner in <a href="/de/">Flipic Lens</a>.</li>'
                "<li>Wähle <strong>Werkzeuge › Format stapelweise konvertieren…</strong> oder drücke <kbd>⇧⌘C</kbd>.</li>"
                "<li>Wähle <strong>JPEG</strong>, stelle die gewünschte Qualität ein und starte den Durchlauf.</li>"
                "</ol>\n"
                f'<figure><img class="shot" src="{SHOTS}convert.webp" alt="Dialog zur Stapelkonvertierung in Flipic Lens mit JPEG, PNG und HEIC" width="1440" height="900" loading="lazy" decoding="async"><figcaption>Konvertierte Dateien landen in einem Unterordner; deine Originale bleiben unangetastet.</figcaption></figure>'
            ),
            "howto": [
                "Ordner mit den HEIC-Fotos in Flipic Lens öffnen",
                "Werkzeuge › Format stapelweise konvertieren… wählen (oder ⇧⌘C drücken)",
                "JPEG auswählen, Qualität festlegen und die Stapelkonvertierung starten",
            ],
            "faq": [
                (
                    "Werden meine ursprünglichen HEIC-Dateien beim Konvertieren überschrieben?",
                    "Nein. Weder die Finder-Schnellaktion noch der sips-Befehl noch Flipic Lens überschreiben deine Originale – Flipic Lens und das sips-Beispiel legen die fertigen JPGs zudem übersichtlich in einem eigenen Unterordner ab.",
                ),
                (
                    "Welche Methode eignet sich am besten für mehrere hundert oder tausend HEIC-Fotos?",
                    "Für große Ordner sind Flipic Lens (⇧⌘C, mit wählbarer JPEG-Qualität und Live-Fortschrittsanzeige samt Abbrechen) oder der eingebaute Terminal-Befehl sips deutlich zuverlässiger und schneller als Vorschau.",
                ),
                (
                    "Ist die Stapelkonvertierung von HEIC zu JPG in Flipic Lens kostenlos?",
                    "Ja. Die Stapelkonvertierung (⇧⌘C) ist Teil der kostenlosen Open-Source-Version von Flipic Lens – ganz ohne Wasserzeichen oder Dateilimit.",
                ),
            ],
        },
        # 14. check-focus-histogram-zebra-mac
        {
            "path": "/de/guides/check-focus-histogram-zebra-mac/",
            "short": "Histogramm, Peaking & AF-Messfeld",
            "title": "Fokus-Peaking, AF-Messfeld, Histogramm & Clipping am Mac prüfen",
            "title_suffix": True,
            "desc": (
                "Live-RGB-Histogramm (H), Spitzlichter-/Tiefen-Zebras (J), Fokus-Peaking (K) und "
                "Kamera-AF-Messfeld (A) kostenlos am Mac prüfen – noch vor dem Lightroom-Import."
            ),
            "summary": "Belichtung und Fokus per H/J/K/A prüfen, bevor Bilder in Lightroom landen",
            "published": "2026-11-23",
            "updated": UPDATED,
            "body": (
                "<p>Wer ein Shooting nur anhand kleiner Miniaturen beurteilt, schleppt leicht "
                "knapp fehlfokussierte Aufnahmen und ausgefressene Spitzlichter mit in den "
                "Bearbeitungskatalog. Alles erst in Lightroom zu importieren, nur um Belichtung "
                'und Schärfe zu prüfen, kostet unnötig Zeit. In <a href="/de/">Flipic Lens</a> '
                "drückst du direkt im Ordner-Betrachter <kbd>H</kbd>, <kbd>J</kbd>, <kbd>K</kbd> "
                "oder <kbd>A</kbd> für die komplette technische Kontrolle – alle vier Overlays sind "
                "kostenlos.</p>\n"
                f'<figure><img class="shot" src="{SHOTS}inspect-suite-en.webp" alt="Flipic Lens Einzelbild-Prüfansicht mit RGB-Histogramm, roten Spitzlichter-Zebras, cyanfarbenem Fokus-Peaking und grünem Kamera-AF-Messfeld" width="1440" height="900" loading="lazy" decoding="async"><figcaption>Live-RGB-Histogramm (H), Spitzlichter-/Tiefen-Zebras (J), cyanfarbenes Fokus-Peaking (K) und Kamera-AF-Messfeld (A) direkt auf einem Foto-Ordner.</figcaption></figure>\n'
                "<h2>Vier Prüf-Overlays auf einer Taste</h2>\n"
                "<table><thead><tr><th>Taste</th><th>Overlay</th><th>Was es beim Aussortieren bringt</th></tr></thead><tbody>\n"
                "<tr><td><kbd>H</kbd></td><td>Live-RGB- &amp; Luminanz-Histogramm</td><td>Zeigt RGB- und Helligkeitskurven samt exakten Prozentwerten für abgesoffene Tiefen (<code>S %</code>) und ausgefressene Lichter (<code>H %</code>), damit ein helles Display die Belichtung nicht beschönigt.</td></tr>\n"
                "<tr><td><kbd>J</kbd></td><td>Spitzlichter- &amp; Tiefen-Warnung (Zebras)</td><td>Markiert überbelichtete Spitzlichter mit roten Diagonalstreifen und abgesoffene Schatten in Blau – ausgebrannte Brautkleider, Himmel oder Schnee fallen sofort auf.</td></tr>\n"
                "<tr><td><kbd>K</kbd></td><td>Fokus-Peaking</td><td>Hebt die schärfsten, kontrastreichsten Kanten in Cyan hervor, sodass du in einer Serie sofort erkennst, ob der Fokus auf Auge, Ohr oder Hintergrund lag.</td></tr>\n"
                "<tr><td><kbd>A</kbd></td><td>Kamera-AF-Messfeld</td><td>Blendet das bei der Aufnahme gespeicherte Autofokus-Feld der Kamera ein – so unterscheidest du Fehlfokus sicher von Bewegungsunschärfe.</td></tr>\n"
                "</tbody></table>\n"
                "<h2>Unterstützte AF-Messfeld-Metadaten</h2>\n"
                "<p>Flipic Lens liest sowohl standardisierte als auch kameraspezifische AF-Metadaten "
                "und hält alle Overlays auch nach einer 90°-Drehung deckungsgleich:</p>\n"
                "<ul>\n"
                "<li>Standard-EXIF <code>SubjectArea</code></li>\n"
                "<li>XMP <code>mwg-rs:Regions</code></li>\n"
                "<li>Sony MakerNotes (Fokusposition <code>0x2027</code>)</li>\n"
                "<li>Fujifilm MakerNotes (Fokuspixel-Koordinaten <code>0x1023</code>)</li>\n"
                "</ul>\n"
                "<h2>Kombiniert mit 100-%-Check und Mehrfachvergleich</h2>\n"
                "<ul>\n"
                "<li><strong><kbd>0</kbd> gedrückt halten:</strong> Zeige direkt auf das grüne AF-Messfeld oder das Auge des Motivs und halte <kbd>0</kbd> für 100-%-Zoom am Zeiger; loslassen springt zurück zur Gesamtansicht.</li>\n"
                '<li><strong><kbd>C</kbd> / <kbd>⇧C</kbd> Parallelvergleich:</strong> Stelle 2 oder 4 Aufnahmen mit synchronem Zoom und Verschieben nebeneinander. Für längere Serien vergleicht der <a href="/de/pro/">Pro-Arbeitsbereich</a> bis zu 9 Fotos gleichzeitig – inklusive Live-Foto-Info-Karte und RGB-Histogramm, die dem aktiven Fokusbild folgen.</li>\n'
                "<li><strong>Schnellsortierung (<kbd>⇅</kbd>) &amp; Filmstreifen-Mausrad:</strong> Wechsle die Sortierung direkt oben rechts und blättere per Mausrad über dem unteren Filmstreifen geschmeidig weiter.</li>\n"
                "</ul>\n"
                '<p>Siehe auch <a href="/de/guides/view-raw-files-mac/">RAW-Dateien am Mac schnell ansehen</a> '
                'und <a href="/de/guides/compare-photos-side-by-side-mac/">Ähnliche Fotos am Mac nebeneinander vergleichen</a>.</p>'
            ),
            "howto": [
                "Beliebiges RAW oder JPEG im Shooting-Ordner doppelt anklicken, um es in Flipic Lens zu öffnen",
                "H für das Live-RGB-/Luminanz-Histogramm und J für die roten/blauen Spitzlichter- und Tiefen-Zebras drücken",
                "K für cyanfarbenes Fokus-Peaking und A für das aufgezeichnete Kamera-AF-Messfeld aktivieren",
                "Auf das Motiv zeigen und 0 gedrückt halten, um die Schärfe bei 100 % zu prüfen, danach Treffer mit 1–5 (Lightroom-kompatibles XMP) bewerten",
            ],
            "faq": [
                (
                    "Sind Histogramm, Fokus-Peaking, Clipping-Warnung und AF-Messfeld kostenlos?",
                    "Ja. Alle vier Einzelbild-Overlays (H, J, K, A) sind komplett kostenlos und fester Bestandteil des Open-Source-Kerns.",
                ),
                (
                    "Funktionieren die Overlays auch bei Kamera-RAW-Dateien?",
                    "Ja. Histogramm, Zebras und Fokus-Peaking berechnen sich live aus dem angezeigten Bild, und das AF-Messfeld liest EXIF- sowie Sony-/Fujifilm-MakerNotes direkt aus dem RAW-Header, ohne die Datei anzutasten.",
                ),
                (
                    "Warum zeigt die Taste A bei manchen Fotos kein AF-Messfeld an?",
                    "Aufnahmen mit manuellem Fokus, bestimmte Kameramodelle oder exportierte Bilder mit entfernten MakerNotes speichern keine AF-Koordinaten. Flipic Lens rät kein Feld herbei, sondern blendet es sauber aus – nutze in solchen Fällen Fokus-Peaking (K) und halte 0 für die 100-%-Ansicht.",
                ),
                (
                    "Bremsen diese Overlays das schnelle Blättern mit den Pfeiltasten aus?",
                    "Nein. Die Berechnung läuft asynchron abseits des Haupt-Threads und bricht veraltete Bilder sofort ab, sobald du weiterblätterst.",
                ),
            ],
        },
        # 15. compare-photos-side-by-side-mac
        {
            "path": "/de/guides/compare-photos-side-by-side-mac/",
            "short": "Fotos nebeneinander vergleichen",
            "title": "Ähnliche Fotos am Mac nebeneinander vergleichen (2er & 4er)",
            "title_suffix": True,
            "desc": (
                "Zwei oder vier ähnliche Fotos am Mac mit synchronem Zoom und Bildausschnitt "
                "nebeneinander vergleichen – für sichere Schärfe- und Mimik-Entscheidungen."
            ),
            "summary": "Zwei oder vier Aufnahmen gleichzeitig mit synchronem Zoom und Verschieben vergleichen",
            "published": "2026-11-07",
            "updated": UPDATED,
            "body": (
                f'<img class="shot" src="{SHOTS}compare-focus-en.webp" alt="Zwei Aufnahmen desselben Schwans nebeneinander in Flipic Lens auf denselben Ausschnitt gezoomt: links scharf, rechts unscharf" width="1600" height="1075" fetchpriority="high">\n'
                '<p>Um ähnliche Fotos am Mac nebeneinander zu vergleichen, drücke in <a href="/de/">Flipic Lens</a> '
                "einfach <kbd>C</kbd>: Zwei Aufnahmen stehen im exakt gleichen Zoom direkt nebeneinander, "
                "sodass ein verfehlter Fokus wie im rechten Bild oben sofort ins Auge springt.</p>\n"
                "<p>Öffne den Ordner in Flipic Lens, springe zum ersten Bild deiner Serie und drücke "
                "<kbd>C</kbd> für den 2er-Vergleich – oder <kbd>⇧C</kbd>, um vier Fotos gleichzeitig "
                "anzusehen. Zoomen und Verschieben bewegen standardmäßig alle Felder gemeinsam, sodass "
                "du in jedem Bild exakt dieselbe Stelle betrachtest.</p>\n"
                "<h2>Zwei oder vier Bilder gleichzeitig?</h2>\n"
                "<p>Die 2er-Ansicht passt ideal für das Finale einer Serie: Ein Bild hat vielleicht "
                "das schärfere Auge, das andere den besseren Gesichtsausdruck. Die 4er-Ansicht hilft "
                "einen Schritt früher, wenn du eine kurze Sequenz überblicken und schnell eingrenzen "
                "willst.</p>\n"
                "<p>Eine hilfreiche Gewohnheit: erst vergleichen, dann bewerten. Wer ein Bild schon "
                "bewertet, bevor er den Nachbarn gesehen hat, behält oft reflexartig das erste statt "
                "das wirklich beste Foto.</p>\n"
                "<p>Die Vergleichsansicht dient rein dem Beurteilen, nicht dem Bearbeiten. Sie legt "
                "weder Kopien an noch führt sie Dateien zusammen – du blickst direkt auf die Originale "
                "im Ordner und kannst sie im selben Fenster bewerten oder löschen.</p>\n"
                "<h2>Schärfe über mehrere Bilder hinweg prüfen</h2>\n"
                "<p>Drücke <kbd>0</kbd>, um am Mauszeiger auf 100 % zu zoomen. Weil die Ansichten "
                "gekoppelt bleiben, bleibt derselbe Ausschnitt beim Wandern über die Bilder im Blick. "
                "Muss ein einzelnes Bild minimal nachgerückt werden, ohne die anderen zu bewegen, halte "
                "beim Ziehen die Wahltaste (<kbd>⌥</kbd>) gedrückt. Mit <kbd>⇧L</kbd> schaltest du die "
                "Synchronisation komplett aus und bei Bedarf wieder ein.</p>\n"
                "<p>Mit <kbd>←</kbd> <kbd>→</kbd> blätterst du durch den Ordner zum nächsten Paar oder "
                "Quartett. Ist der Favorit gefunden, vergibst du mit <kbd>1</kbd> bis <kbd>5</kbd> "
                "Sterne oder markierst ihn mit <kbd>P</kbd>. <kbd>⌘⌫</kbd> schiebt Ausschuss in den "
                "Papierkorb.</p>\n"
                "<h2>Eine schnelle Vergleichs-Routine</h2>\n"
                "<ol>"
                "<li>Ordner öffnen und das erste Foto einer kurzen Serie ansteuern.</li>"
                "<li><kbd>C</kbd> für zwei oder <kbd>⇧C</kbd> für vier Bilder drücken, dann <kbd>0</kbd> für den Blick auf die Augen.</li>"
                "<li>Den Favoriten bewerten, mit <kbd>→</kbd> weiterblättern und bei der nächsten Serie wiederholen.</li>"
                "</ol>\n"
                "<h2>Wann der Parallelvergleich am meisten bringt</h2>\n"
                "<p>Besonders stark ist er bei Serienbildern, bei denen nur ein Blinzeln, eine kleine "
                "Kopfbewegung oder der Unterschied zwischen scharfem Ohr und scharfem Auge entscheidet. "
                "Einzeln hintereinander lassen sich solche Nuancen kaum im Kopf behalten; nebeneinander "
                "im identischen Zoom siehst du sie auf einen Blick.</p>\n"
                "<p>Genauso hilfreich ist er bei Gruppenfotos, wenn alle wach schauen und niemand halb "
                "weggedreht sein soll. Vier Felder decken die meisten kurzen Serien ab; bei sehr langen "
                "Reihen empfiehlt sich erst ein rasches Durchblättern und Vorbewerten.</p>\n"
                "<p>Der Parallelvergleich ist kostenlos – genau wie Betrachten, Bewerten, Markieren, "
                "Filtern, Exportieren und der Aufräummodus. Den kompletten Ablauf drumherum findest du "
                'unter <a href="/de/guides/cull-photos-on-mac/">Hunderte Eventfotos am Mac aussortieren</a>, '
                'den RAW-Workflow unter <a href="/de/guides/view-raw-files-mac/">RAW-Dateien am Mac schnell ansehen</a> '
                'und Alternativen unter <a href="/de/guides/open-source-image-viewers-mac/">Open-Source-Bildbetrachter für Mac</a>.</p>'
            ),
            "howto": [],
            "faq": [
                (
                    "Ist der Parallelvergleich in Flipic Lens kostenlos?",
                    "Ja – genau wie das Betrachten, Bewerten, Markieren, Filtern, Exportieren und der Aufräummodus.",
                ),
                (
                    "Kann ich auch mehr als zwei Fotos gleichzeitig vergleichen?",
                    "Drücke C für zwei Fotos oder ⇧C für vier Fotos gleichzeitig (im optionalen Pro-Arbeitsbereich lassen sich sogar 2 bis 9 Fotos nebeneinander vergleichen).",
                ),
                (
                    "Warum hat sich beim Ziehen nur ein einzelnes Bild bewegt?",
                    "Mit gedrückter Wahltaste (⌥) verschiebst du gezielt nur ein einzelnes Feld; mit ⇧L schaltest du die Zoom- und Verschiebe-Synchronisation aus oder wieder ein.",
                ),
            ],
        },
        # 16. mac-photo-collage-maker-grid-freeform
        {
            "path": "/de/guides/mac-photo-collage-maker-grid-freeform/",
            "short": "Mac-Fotocollage & freie Leinwand",
            "title": "Mac-Fotocollage: Raster, Streifen & freie Leinwand",
            "title_suffix": False,
            "desc": (
                "Fotoraster und Streifen kostenlos erstellen oder auf der freien Pro-Leinwand "
                "Teil-Raster (2×2, 3×3) mit eigenen Hintergründen und ⌘G-Gruppen gestalten."
            ),
            "summary": "Raster, lange Streifen, lokale Teil-Raster auf freier Leinwand & Entwurfssicherung",
            "published": UPDATED,
            "updated": UPDATED,
            "body": (
                "<p>Die meisten einfachen Collage-Apps pressen Kameradateien in starre Vorlagen oder "
                "komprimieren 40-MB-Fotos auf Web-Auflösung herunter – während klassische Layout-Suiten "
                "wie InDesign oder Photoshop dutzende Schritte brauchen, nur um vier Favoriten sauber "
                "auf einer Albumseite anzuordnen.</p>\n"
                '<p><strong><a href="/de/">Flipic Lens</a></strong> bringt das <strong>Collage-Studio</strong> '
                "(<strong>Werkzeuge › Collage-Studio</strong>, seit Version 1.0.94 mit automatischer "
                "lokaler Entwurfssicherung unter <em>Letzte Collagen</em>) direkt dorthin, wo Fotografen "
                "ihre Serien am Mac sichten und ausliefern.</p>\n"
                f'<figure><img class="shot" src="{SHOTS}collage-studio-en.webp" alt="Flipic Lens Collage-Studio mit Papier-Hintergrund, lokalem 2×2-Raster, Pixelabstand, Rahmen-Steuerung und wiederverwendbarem Eintrag in der Ausgabebox" width="1600" height="1018" loading="lazy" decoding="async"><figcaption>Auf der freien Leinwand markierst du vier Fotos per Auswahlrahmen, wendest ein 2×2-Teilraster an ohne andere Ebenen zu verschieben, gruppierst mit ⌘G, stellst Pixelabstände und Ränder ein und sicherst wiederverwendbare Gruppen in der Ausgabebox.</figcaption></figure>\n'
                "<h2>Drei Modi für drei echte Praxis-Workflows</h2>\n"
                "<table><thead><tr><th>Modus</th><th>Ideal für</th><th>Wichtige Funktionen</th><th>Kostenlos / Pro</th></tr></thead><tbody>\n"
                "<tr><td>Standardraster</td><td>Instagram-Karussells, 4er-/9er-Übersichten, ruhige Kontaktlayouts</td><td>Exakte Pixel-Ränder &amp; Abstände, dünne schwarze/weiße Rahmen, abgerundete Ecken, weicher Schatten</td><td>Kostenlos (inkl. Export in voller Auflösung)</td></tr>\n"
                "<tr><td>Langer Streifen</td><td>Vertikale Bildstrecken, Panorama-Sequenzen, horizontale Streifen</td><td>Horizontale oder vertikale Aneinanderreihung, einheitliche Abstände und Ränder, volle Ausgabeauflösung</td><td>Kostenlos</td></tr>\n"
                '<tr><td>Freie Leinwand</td><td>Hochzeitsalbum-Doppelseiten, Poster mit eigenem Hintergrund, gemischte Seiten</td><td>Auswahlrahmen für Teil-Auswahlen, lokales <code>2×2</code> / <code>3×2</code> / <code>3×3</code> oder eigenes Raster, <code>⌘G</code>-Gruppen, Doppelklick-Ausschnitt/Tausch aus Fotobox, wiederverwendbare Ausgabebox, eigene lokale Hintergrund-Bibliothek</td><td><a href="/de/pro/">Pro</a> (inkl. 7-Tage-Testphase)</td></tr>\n'
                "</tbody></table>\n"
                "<h2>Warum die freie Leinwand schnell bleibt, ohne dich auszubremsen</h2>\n"
                "<ol>\n"
                "<li><strong>Raster nur auf ausgewählte Fotos anwenden:</strong> Du hast bereits einen eigenen Hintergrund und zehn Fotos auf der Seite? Ziehe einen Auswahlrahmen über vier davon und klicke auf <code>2×2</code> (oder einen Layout-Vorschlag wie <em>1 Hauptbild + 3 Details</em>). Nur diese vier Bilder rasten in einer editierbaren Gruppe ein – Hintergrund und alle übrigen Fotos bleiben exakt an ihrem Platz.</li>\n"
                "<li><strong>Doppelklick für Zoom, Ausschnitt oder Bildtausch im Rahmen:</strong> Rahmen und Bildausschnitt arbeiten unabhängig voneinander. Scrolle zum Zoomen, ziehe den Ausschnitt zurecht oder ziehe ein Ersatzfoto direkt aus der Fotobox in den Rahmen, ohne Abstände, Eckenradius oder Rahmengröße neu anzufassen.</li>\n"
                "<li><strong>Gruppieren, Einrasten &amp; Ausrichten nach InDesign-Vorbild:</strong> Gruppiere und löse Gruppen mit <kbd>⌘G</kbd> / <kbd>⇧⌘G</kbd>, markiere alles mit <kbd>⌘A</kbd>, verschiebe die Ansicht per <kbd>Leertaste+Ziehen</kbd>, setze den Zoom mit <kbd>⌘0</kbd> zurück und verteile Elemente mit Live-Hilfslinien für identische Abstände.</li>\n"
                "<li><strong>Wiederverwendbare Ausgabebox &amp; automatische Entwurfssicherung:</strong> Speichere jede fertige Doppelseite oder Mehrfach-Gruppe in der Ausgabebox und ziehe sie später als weiterhin bearbeitbare Gruppe zurück – nicht als flache Pixelgrafik. Offene Entwürfe werden lokal zwischen Sitzungen automatisch gesichert, und das Leeren der Ausgabebox beeinträchtigt bestehende Exporte nicht.</li>\n"
                "</ol>\n"
                "<p>Du möchtest einzelne Aufnahmen mit weißem Rand sowie Kamera- und Objektivdaten? Probiere die kostenlosen "
                "EXIF-Fotorahmen (<kbd>⇧B</kbd>) oder gib ausgewählte Serien direkt über "
                '<a href="/de/guides/print-multiple-photos-one-page-contact-sheet-mac/">Stapeldruck &amp; PDF-Kontaktabzug (⌘P)</a> aus.</p>'
            ),
            "howto": [
                "Fotos im Flipic Lens Betrachter oder Arbeitsbereich auswählen und Werkzeuge › Collage-Studio öffnen",
                "Standardraster oder Langer Streifen für kostenlose Fotoraster und horizontale/vertikale Streifen in voller Auflösung wählen",
                "Auf Freie Leinwand (Pro / 7-Tage-Test) wechseln, eigene lokale Hintergründe hinzufügen, Teil-Auswahlen in 2×2- oder 3×3-Gruppen ordnen und in voller Druckauflösung exportieren",
            ],
            "faq": [
                (
                    "Was ist im Collage-Studio kostenlos und was gehört zu Pro?",
                    "Standardraster, horizontale und vertikale Streifen, Pixelabstände/Rahmen und der Export in voller Auflösung sind kostenlos. Pro schaltet die freie Leinwand, lokale Teil-Raster (2×2/3×2/3×3), bearbeitbare ⌘G-Gruppen, die eigene lokale Hintergrund-Bibliothek sowie wiederverwendbare Gruppen in der Ausgabebox frei – jeder Download startet zudem mit einer kostenlosen 7-tägigen Testphase.",
                ),
                (
                    "Bleiben unfertige Collagen erhalten, wenn ich das Fenster oder Flipic Lens schließe?",
                    "Ja. Seit Version 1.0.94 sichert das Collage-Studio jeden Entwurf automatisch lokal unter „Letzte Collagen“, sodass Positionen, Ausschnitte, Gruppen und Hintergründe erhalten bleiben.",
                ),
                (
                    "Kann ich meinen eigenen Studio-Ordner zur Hintergrund-Bibliothek hinzufügen?",
                    "Ja. Klicke im Tab Hintergrund-Bibliothek auf + Ordner hinzufügen oder + Bild hinzufügen; Flipic Lens speichert ein dauerhaftes macOS-Lesezeichen, sodass das System nicht ständig erneut nach Ordnerrechten fragt.",
                ),
            ],
        },
        # 17. check-shutter-count-serial-copyright-proof-mac
        {
            "path": "/de/guides/check-shutter-count-serial-copyright-proof-mac/",
            "short": "Auslösungen, Seriennummer & Urhebernachweis",
            "title": "Auslösungen, Seriennummer & Urhebernachweis am Mac prüfen",
            "title_suffix": False,
            "desc": (
                "Auslösungen, Seriennummern & MakerNotes per ⌘I offline prüfen, Felder anheften "
                "und einen SHA-256 Urhebernachweis als PDF oder PNG am Mac exportieren."
            ),
            "summary": "⌘I Pro-EXIF-Inspektor, angeheftete Hardware-Daten & 100 % offline Urhebernachweis",
            "published": UPDATED,
            "updated": UPDATED,
            "body": (
                "<p>Ob du vor dem Gebrauchtkauf die Auslösungen einer Kamera prüfst, bei einer Hochzeit zwei "
                "identische Gehäuse auseinanderhalten willst oder bei einem Bilderklau-Einspruch Belege "
                "brauchst: Hochauflösende RAW-Dateien auf fremde Websites hochzuladen ist umständlich und riskant.</p>\n"
                "<p>Zusätzlich zum kostenlosen Basis-Infofenster (<kbd>I</kbd>) bietet "
                '<strong><a href="/de/">Flipic Lens Pro</a></strong> den eigenen <kbd>⌘I</kbd> '
                "<strong>Pro-EXIF- &amp; Kamera-Inspektor</strong> sowie einen 100 % offline erzeugten "
                "<strong>Urheberschafts- &amp; Metadaten-Nachweis</strong> (in jeder 7-tägigen Testphase enthalten).</p>\n"
                f'<figure><img class="shot" src="{SHOTS}pro-exif-en.webp" alt="Flipic Lens Pro-EXIF-Inspektor mit NIKON Z 8 Gehäuseseriennummer, 42.857 Auslösungen und an die Seitenleiste angehefteter Objektivseriennummer" width="1680" height="1338" loading="lazy" decoding="async"><figcaption>Mit ⌘I durchsuchst du jedes EXIF-Feld und jeden Wert (Auslösungen, Seriennummer, AF, ISO), filterst nach Kategorien inklusive MakerNotes und heftest wichtige Felder dauerhaft an deine Seitenleiste.</figcaption></figure>\n'
                "<h2>Pro-EXIF-Inspektor (⌘I): Auslösungen, Seriennummern &amp; eigene Seitenleiste</h2>\n"
                "<ul>\n"
                "<li><strong>Sofortsuche über MakerNotes &amp; Roh-Tags:</strong> Suche nach Feldnamen, englischem Roh-Tag oder Wert (z. B. <em>shutter</em>, <em>serial</em>, <em>AF</em> oder <em>ISO</em>) über Kernfelder, Kamera &amp; Auslösungen, Belichtung &amp; Fokus, Bild &amp; Farbe, Urheberrecht &amp; Ort, MakerNotes sowie alle Roh-Tags.</li>\n"
                "<li><strong>Pro-Felder an die normale Seitenleiste anheften:</strong> Klicke auf das Pin-Symbol neben Gehäuseseriennummer, Objektivseriennummer, Auslösungen oder Fokusmodus. Wenn du anschließend mit <kbd>←</kbd> <kbd>→</kbd> durch den Ordner blätterst, aktualisieren sich diese angehefteten Werte live für jedes Bild.</li>\n"
                "</ul>\n"
                "<h2>Urheberschafts- &amp; Metadaten-Nachweis 100 % offline exportieren</h2>\n"
                f'<figure><img class="shot" src="{SHOTS}copyright-proof-en.webp" alt="Flipic Lens Nachweis-Generator mit Vollständiger und Maskierter Ansicht, Hardware-Fingerabdruck, Nachbarbild-Belegen und PDF-/PNG-Export" width="1920" height="1458" loading="lazy" decoding="async"><figcaption>Klicke im Pro-EXIF-Fenster auf „Urhebernachweis erstellen…“, um Nachbarbilder derselben Kamera zu bündeln und ohne Upload eines einzigen Bytes als PDF oder PNG auszugeben.</figcaption></figure>\n'
                "<p>Ein Klick auf <strong>Urhebernachweis erstellen…</strong> oben rechts im Pro-EXIF-Fenster "
                "stellt direkt auf deinem Mac ein prüfbares Belegblatt zusammen:</p>\n"
                "<ol>\n"
                "<li><strong>Vollständig (Einspruch) vs. Maskiert (Öffentlich):</strong> Wähle die <em>vollständige Ansicht</em> für DMCA-Meldungen, Plattform-Einsprüche oder Rechtsberatung (inklusive kompletter Kamera-/Objektivseriennummern und GPS); nutze die <em>maskierte öffentliche Ansicht</em> für Social Media, um die Mitte von Seriennummern automatisch unkenntlich zu machen (z. B. <code>608****34</code>) und GPS-Koordinaten wegzulassen.</li>\n"
                "<li><strong>Beleg durch Nachbarbilder derselben Kamera:</strong> Flipic Lens erkennt im Ordner automatisch unveröffentlichte Nachbaraufnahmen derselben Kamera kurz vor und nach dem Motiv (etwa Auslösung <code>#42.856</code>, Zielbild <code>#42.857</code> und <code>#42.858</code>).</li>\n"
                "<li><strong>SHA-256-Original-Hash &amp; direkter Export:</strong> Dokumentiert exakte Pixelmaße, Aufnahmezeitreihe und den SHA-256-Hash der Originaldatei – bereit zum Kopieren oder Exportieren als PDF bzw. PNG.</li>\n"
                "</ol>\n"
                "<p>Du willst GPS oder Seriennummern schon <em>vor</em> der Kundenweitergabe entfernen? Dafür bietet "
                "Flipic Lens bereits kostenlos getrennte Häkchen im Export (<kbd>⌘S</kbd>) und bei der Stapelkonvertierung. "
                'Für normale IPTC-Titel und Bildbeschreibungen drücke <kbd>I</kbd> oder lies <a href="/de/guides/read-iptc-caption-mac/">IPTC-Bildbeschreibungen am Mac auslesen</a>.</p>'
            ),
            "howto": [
                "Beliebiges Original-JPEG oder Kamera-RAW in Flipic Lens öffnen und ⌘I für den Pro-EXIF-Inspektor drücken",
                "Nach Auslösungen oder Seriennummer suchen (bzw. MakerNotes durchstöbern) und gewünschte Felder per Pin-Symbol an die Seitenleiste heften",
                "Auf „Urhebernachweis erstellen…“ klicken, Vollständig oder Maskiert (Öffentlich) wählen, erkannte Nachbarbilder und SHA-256-Hash prüfen und als PDF oder PNG exportieren",
            ],
            "faq": [
                (
                    "Enthält jede Bilddatei Auslösungen und Objektivseriennummern?",
                    "Nur Dateien, deren Kamera-MakerNotes erhalten geblieben sind – typischerweise unveränderte Kameraoriginale (JPG oder RAW von Nikon, Sony, Canon, Fujifilm usw.). Messenger und soziale Netzwerke entfernen MakerNotes beim erneuten Komprimieren meist.",
                ),
                (
                    "Werden meine unveröffentlichten RAWs oder Seriennummern für den Urhebernachweis hochgeladen?",
                    "Nein, niemals. Metadaten-Auswertung, Abgleich der Nachbarbilder, SHA-256-Berechnung und der PDF-/PNG-Export laufen zu 100 % lokal auf deinem Mac.",
                ),
                (
                    "Schützt die maskierte öffentliche Ansicht meine Seriennummer und Privatadresse (GPS)?",
                    "Ja. In der maskierten Ansicht werden der mittlere Teil von Kamera- und Objektivseriennummern geschwärzt und GPS-Koordinaten komplett weggelassen, während Zeitreihe und Nachbarbild-Beleg erhalten bleiben.",
                ),
            ],
        },
        # 18. print-multiple-photos-one-page-contact-sheet-mac
        {
            "path": "/de/guides/print-multiple-photos-one-page-contact-sheet-mac/",
            "short": "Stapeldruck & Kontaktabzug-PDF",
            "title": "Mehrere Fotos pro Seite & Kontaktabzug-PDF am Mac (⌘P)",
            "title_suffix": False,
            "desc": (
                "Fotos markieren und per ⌘P kostenlos 1–16 Bilder pro Seite drucken oder als "
                "Kontaktabzug-PDF sichern – mit Dateinamen, Beschnitt und Auto-Drehung."
            ),
            "summary": "⌘P Stapeldruck mit 1–16 Fotos pro Seite, Dateinamen & Kontaktabzug-PDF",
            "published": UPDATED,
            "updated": UPDATED,
            "body": (
                "<p>macOS Vorschau druckt ein einzelnes Foto sauber auf eine Seite – doch sobald du 4, 9 "
                "oder 16 ausgewählte Fotos inklusive Dateinamen darunter auf einen Kontaktabzug bringen "
                "oder als mehrseitiges PDF sichern willst, landet man schnell bei umständlichen Umwegen "
                "oder muss erst Lightroom starten.</p>\n"
                '<p>In <strong><a href="/de/">Flipic Lens</a></strong> (kostenlos sowohl im normalen Betrachter '
                "als auch im Arbeitsbereich) markierst du einfach beliebig viele Fotos und drückst "
                "<kbd>⌘P</kbd>, um den nativen macOS-Druckdialog für Mehrfachseiten und Kontaktabzüge zu öffnen.</p>\n"
                f'<figure><img class="shot" src="{SHOTS}multi-print-en.webp" alt="Nativer macOS-Druckdialog von Flipic Lens mit 4 Fotos pro A4-Seite, Umschalter Einpassen vs. Füllen &amp; Zuschneiden, Dateinamen und PDF-Exportmenü" width="2040" height="1340" loading="lazy" decoding="async"><figcaption>Nach der Auswahl ⌘P drücken und 1, 2, 4, 6, 9 oder 16 Fotos pro Seite, Ränder, Einpassen vs. Füllen &amp; Zuschneiden, automatische Papierdrehung und Dateinamen wählen – oder unten links direkt auf PDF klicken.</figcaption></figure>\n'
                "<h2>Kontaktabzug oder Mehrfach-PDF in 4 Schritten erstellen</h2>\n"
                "<ol>\n"
                "<li><strong>Gewünschte Fotos auswählen:</strong> Markiere Bilder im unteren Filmstreifen mit <kbd>⌘</kbd> oder <kbd>⇧</kbd> (oder drücke <kbd>⌘A</kbd>, nachdem du im Arbeitsbereich nach Sternen gefiltert hast).</li>\n"
                "<li><strong><kbd>⌘P</kbd> für den nativen Druckdialog drücken:</strong> Das asynchrone Vorschauladen rendert Miniaturen passend zur Druckgröße im Hintergrund, sodass der Dialog auch bei großen RAW-Auswahlen flüssig öffnet.</li>\n"
                "<li><strong>Raster und Layout in den Flipic-Lens-Optionen festlegen:</strong>\n"
                "<ul>\n"
                "<li><strong>Fotos pro Seite:</strong> Wähle <code>1</code>, <code>2</code>, <code>4</code>, <code>6</code>, <code>9</code> oder <code>16 pro Seite</code>.</li>\n"
                "<li><strong>Skalierung:</strong> Entscheide zwischen <code>Ganzes Bild einpassen</code> (ohne Beschnitt) und <code>Füllen &amp; Zuschneiden</code> (gleichmäßige Kacheln).</li>\n"
                "<li><strong>Ränder &amp; Ausrichtung:</strong> Standard-, schmale oder randlose Abstände plus <em>Jedes Foto automatisch passend zum Papier drehen</em> für gemischte Hoch- und Querformate.</li>\n"
                "<li><strong>Dateiname unter jedem Foto drucken:</strong> Ideal für Kunden-Auswahlbögen oder archivierte Kontaktabzüge.</li>\n"
                "</ul></li>\n"
                "<li><strong>Drucken oder unten links <code>PDF</code> › <code>Als PDF sichern…</code> wählen:</strong> Für einen sauberen mehrseitigen PDF-Kontaktabzug muss kein physischer Drucker angeschlossen sein.</li>\n"
                "</ol>\n"
                "<p>Du brauchst stattdessen dekorative Einzelbilder mit weißem Rahmen und Kameradaten? Nutze die "
                "kostenlosen EXIF-Fotorahmen (<kbd>⇧B</kbd>) oder gestalte freie Mehrfachseiten im "
                '<a href="/de/guides/mac-photo-collage-maker-grid-freeform/">Collage-Studio</a>.</p>'
            ),
            "howto": [
                "Ein oder mehrere Fotos im Filmstreifen von Flipic Lens oder im Arbeitsbereich auswählen (inklusive ⌘A nach Stern-Filterung)",
                "⌘P drücken und im Flipic-Lens-Bereich 1–16 Fotos pro Seite, Einpassen vs. Füllen & Zuschneiden, Ränder, Auto-Drehung und Dateinamen einstellen",
                "Auf Drucken klicken oder unten links über das Menü PDF › Als PDF sichern… einen mehrseitigen Kontaktabzug exportieren",
            ],
            "faq": [
                (
                    "Muss ein echter Drucker eingerichtet sein, um ein Kontaktabzug-PDF zu speichern?",
                    "Nein. macOS stellt unten links im ⌘P-Druckdialog jederzeit die Option PDF › Als PDF sichern… bereit – auch komplett ohne angeschlossenen Drucker.",
                ),
                (
                    "Friert die App ein, wenn ich ⌘P für dutzende große Kamera-RAWs drücke?",
                    "Nein. Flipic Lens lädt die Druckvorschauen asynchron im Hintergrund in exakt benötigter Druckauflösung und zeigt bei Bedarf einen unaufdringlichen Ladehinweis, sodass große Auswahlen reaktionsschnell bleiben.",
                ),
                (
                    "Ist der Stapeldruck eine kostenpflichtige Pro-Funktion?",
                    "Nein. Der native ⌘P-Stapeldruck (1–16 Fotos pro Seite), Dateinamen unter den Bildern und der Export als Kontaktabzug-PDF sind komplett kostenlos.",
                ),
            ],
        },
        # 19. mac-image-viewer-psd-ico-icns-webp-avif-finder-icons
        {
            "path": "/de/guides/mac-image-viewer-psd-ico-icns-webp-avif-finder-icons/",
            "short": "46+ Formate & 18 Finder-Symbole",
            "title": "PSD, ICO, ICNS, WebP, AVIF & RAW am Mac + 18 Finder-Symbole",
            "title_suffix": False,
            "desc": (
                "Über 46 Bild- und RAW-Formate ab macOS 12 öffnen (PSD, ICO, ICNS, WebP, AVIF, "
                "JXL, EXR, GIF) – mit 18 farbkodierten Finder-Symbolen und Format-Badges."
            ),
            "summary": "46+ Formate ab macOS 12, 18 farbkodierte Finder-Dateisymbole & optionale Format-Badges",
            "published": UPDATED,
            "updated": UPDATED,
            "body": (
                "<p>Ein typischer Projektordner am Mac mischt <code>.psd</code>-Entwürfe, Web-Exporte in "
                "<code>.webp</code> oder <code>.avif</code>, Windows-<code>.ico</code>- und macOS-<code>.icns</code>-Icons, "
                "animierte GIFs, Live Photos und Kamera-RAWs. Im Finder sehen viele Dateisymbole gleich aus, "
                "und zwischen verschiedenen Programmen hin- und herzuspringen kostet Zeit.</p>\n"
                '<p>Mit <strong><a href="/de/">Flipic Lens</a></strong> öffnest du jede Datei per Doppelklick '
                "und blätterst nahtlos durch <strong>über 46 Bild- und Kamera-RAW-Formate</strong> – inklusive "
                "<strong>18 farbkodierter Finder-Dateisymbole</strong>, deren Farben auf Wunsch exakt zu den "
                "optionalen Eck-Badges in der App passen.</p>\n"
                f'<figure><img class="shot" src="{SHOTS}format-badges-en.webp" alt="Flipic Lens mit farbkodierten Format-Badges über JPG, PNG, HEIC, ARW, WEBP, TIFF, GIF, BMP, JP2, PSD, AVIF, EXR und TGA" width="2880" height="1800" loading="lazy" decoding="async"><figcaption>Aktiviere Format-Badges unter Einstellungen › Anzeige, wenn du Formate sofort farblich unterscheiden willst – die Farben entsprechen exakt den 18 eigenen Finder-Symbolen.</figcaption></figure>\n'
                "<h2>Alle unterstützten Formate ab macOS 12 (Apple Silicon &amp; Intel)</h2>\n"
                "<table><thead><tr><th>Kategorie</th><th>Integrierte Endungen</th><th>Hinweise</th></tr></thead><tbody>\n"
                "<tr><td>Alltag &amp; moderne Web-Formate</td><td><code>JPG</code> / <code>JPEG</code> / <code>JPE</code>, <code>PNG</code>, <code>HEIC</code> / <code>HEIF</code>, <code>WebP</code>, <code>AVIF</code>, <code>JPEG XL (.jxl)</code></td><td>Echte HDR-Wiedergabe für iPhone-HDR-Fotos (JPEG XL ab macOS 14)</td></tr>\n"
                "<tr><td>Design-, Icon- &amp; VFX-Formate</td><td><code>PSD</code>, <code>TIFF</code> / <code>TIF</code>, <code>ICO</code>, <code>ICNS</code>, <code>BMP</code>, <code>JP2</code>, <code>TGA</code>, <code>OpenEXR (.exr)</code>, <code>Radiance HDR (.hdr)</code></td><td>Erhält Ausrichtung und Transparenz; plus System-Fallback für weitere lesbare Bildtypen</td></tr>\n"
                "<tr><td>26 Kamera-RAW-Formate</td><td><code>ARW</code>, <code>CR3</code>, <code>CR2</code>, <code>NEF</code>, <code>RAF</code>, <code>DNG</code>, <code>ORF</code>, <code>RW2</code>, <code>PEF</code>, <code>SRW</code>, <code>NRW</code>, <code>CRW</code>, <code>SR2</code>, <code>SRF</code>, <code>3FR</code>, <code>FFF</code>, <code>IIQ</code>, <code>ERF</code>, <code>RWL</code>, <code>MRW</code>, <code>KDC</code>, <code>DCR</code>, <code>MEF</code>, <code>MOS</code>, <code>GPR</code>, <code>X3F</code></td><td>Schneller 4-MB-Vorschau-Scan auf externen Laufwerken plus Vollauflösungs-Zoom beim Halten von 0</td></tr>\n"
                "<tr><td>Animation &amp; Begleitvideos</td><td><code>Animierte GIFs</code>, <code>Live Photos</code>, <code>MP4</code> / <code>MOV</code> / <code>M4V</code></td><td>Inklusive gekoppeltem Umbenennen/Verschieben/Löschen für Live-Photo-<code>.MOV</code> und DJI-/GoPro-/Sony-Sidecars</td></tr>\n"
                "</tbody></table>\n"
                "<h2>18 Finder-Dateisymbole &amp; optionale Format-Badges</h2>\n"
                "<ul>\n"
                "<li><strong>Ein Klick für alle 18 Finder-Symbole:</strong> Öffne die Einstellungen (<kbd>⌘,</kbd>) › Allgemein und klicke auf <em>Als Standard festlegen</em>. Der Finder übernimmt automatisch 18 farblich getrennte Dateisymbole für JPG, PNG, HEIC, RAW, WebP, AVIF, JXL, GIF, PSD, TIFF, BMP, JP2, ICO, ICNS, TGA, EXR, HDR und allgemeine Bilder.</li>\n"
                "<li><strong>Standardmäßig aufgeräumt, bei Bedarf sichtbar:</strong> Format-Badges sind ab Werk ausgeschaltet, damit nichts vom Bild ablenkt. Unter <em>Einstellungen › Anzeige</em> schaltest du sie jederzeit für den Filmstreifen oder als farbiges Eck-Badge im Hauptbetrachter ein (unten links, oben rechts oder unten rechts) – wahlweise mit exakter RAW-Endung (<code>CR3</code>, <code>ARW</code>) oder einheitlichem <code>RAW</code>.</li>\n"
                "<li><strong>Falsch benannte Dateien erkennen:</strong> Wurde ein WebP oder PNG versehentlich als <code>.jpg</code> gespeichert, erkennt Flipic Lens die Abweichung im Dateiheader automatisch und bietet eine Korrektur an.</li>\n"
                "</ul>\n"
                '<p>Du arbeitest mit Kamera-RAWs auf älteren Macs oder USB-Platten? Lies auch <a href="/de/guides/view-raw-files-mac/">RAW-Dateien am Mac schnell ansehen</a> '
                'und <a href="/de/guides/fast-photo-viewer-external-hard-drive-mac/">Schneller Bildbetrachter für externe Festplatten am Mac</a>.</p>'
            ),
            "howto": [
                "In Flipic Lens die Einstellungen (⌘,) › Allgemein öffnen und auf „Als Standard festlegen“ klicken, um alle Formate und 18 farbkodierte Finder-Symbole zu aktivieren",
                "Optional unter Einstellungen › Anzeige die Format-Badges einschalten sowie Position und RAW-Beschriftung festlegen",
                "Mit ← → nahtlos durch gemischte Ordner mit PSD, ICO, ICNS, WebP, AVIF, animierten GIFs und 26 Kamera-RAW-Formaten blättern",
            ],
            "faq": [
                (
                    "Warum sehe ich nach der Installation keine farbigen Format-Badges in der Ecke?",
                    "Format-Badges im Betrachter und Miniatur-Badges sind standardmäßig deaktiviert, damit deine Fotos ruhig und ablenkungsfrei wirken. Du kannst sie jederzeit unter Einstellungen › Anzeige aktivieren.",
                ),
                (
                    "Kann Flipic Lens Windows-.ico-, Apple-.icns- und Photoshop-.psd-Dateien ohne Photoshop öffnen?",
                    "Ja. Ein Doppelklick öffnet ICO, ICNS, PSD, TGA, OpenEXR, Radiance HDR, WebP oder AVIF sofort und lässt dich direkt per Pfeiltaste durch den übrigen Ordner blättern.",
                ),
                (
                    "Läuft Flipic Lens auch auf macOS 12 Monterey und Intel-Macs?",
                    "Ja. Flipic Lens ist eine universelle App für Apple Silicon und Intel ab macOS 12 (lediglich JPEG XL setzt macOS 14 oder neuer voraus).",
                ),
            ],
        },
        # 20. exif-photo-frame-mac
        {
            "path": "/de/guides/exif-photo-frame-mac/",
            "short": "EXIF-Fotorahmen am Mac",
            "title": "EXIF-Fotorahmen am Mac: Kamera, Objektiv & Daten im Rand",
            "title_suffix": False,
            "desc": (
                "Weißen, schwarzen oder weichgezeichneten Rahmen mit Kamera-, Objektiv- und "
                "EXIF-Daten per ⇧B am Mac erstellen – kostenlos, einzeln oder im Stapel."
            ),
            "summary": "Fotos am Mac kostenlos mit automatischen Kamera-, Objektiv- & EXIF-Daten rahmen",
            "published": UPDATED,
            "updated": UPDATED,
            "body": (
                "<p>Wer Fotos für Instagram, das Portfolio oder Druckabzüge teilt, versieht sie gern "
                "mit einem sauberen weißen oder schwarzen Rand samt Kamera-, Objektiv- und "
                "Belichtungsdaten am unteren Rand. Der Umweg über AirDrop ans Smartphone kostet "
                "Qualität, eigene Vorlagen in Photoshop kosten Zeit. In "
                '<a href="/de/">Flipic Lens</a> am Mac drückst du direkt beim Betrachten <kbd>⇧B</kbd>, '
                "rahmst das Foto live ein und exportierst es – komplett kostenlos.</p>\n"
                f'<figure><img class="shot" src="{SHOTS}exif-frame-en.webp" alt="Flipic Lens EXIF-Fotorahmen um ein Santorin-Foto mit weißem Rand und Aufnahmedaten SONY ILCE-7M4, FE 35mm F1.4 GM sowie 35mm f/8 1/2000s ISO 100" width="1440" height="900" loading="lazy" decoding="async"><figcaption>Mit ⇧B öffnest du die Live-Rahmenleiste, hakst „Aufnahmedaten“ an und siehst vor dem Speichern die exakten Pixelmaße.</figcaption></figure>\n'
                "<h2>Welche EXIF-Metadaten werden automatisch gesetzt?</h2>\n"
                "<p>Sobald „Aufnahmedaten“ aktiviert ist, liest Flipic Lens den Dateiheader direkt aus – ganz ohne Abtippen:</p>\n"
                "<ul>\n"
                "<li><strong>Unten links:</strong> Kameragehäuse (z. B. <code>SONY ILCE-7M4</code>, <code>Canon EOS R5</code>, <code>NIKON Z 8</code>, <code>FUJIFILM X-T5</code>) und Objektivmodell (z. B. <code>FE 35mm F1.4 GM</code>).</li>\n"
                "<li><strong>Unten rechts:</strong> Brennweite, Blende, Verschlusszeit, ISO (<code>35mm · ƒ/8 · 1/2000s · ISO 100</code>) sowie Aufnahmedatum.</li>\n"
                "<li><strong>Automatischer Kontrast:</strong> Dunkle Schrift auf weißem oder hellem Hintergrund, helle Schrift auf schwarzem oder dunklem Rand.</li>\n"
                "</ul>\n"
                "<h2>Unterstützte Seitenverhältnisse &amp; Hintergründe</h2>\n"
                "<ul>\n"
                "<li><strong>Seitenverhältnisse:</strong> Originalverhältnis (gleichmäßige Ränder), <code>4:5</code> (Instagram-Hochformat), <code>1:1</code>, <code>3:4</code>, <code>16:9</code>, <code>9:16</code> oder jedes beliebige eigene Verhältnis bzw. Pixelmaß.</li>\n"
                "<li><strong>Hintergründe:</strong> Weiß, Schwarz, weichgezeichnete Fotofüllung (ideal für Querformate in einem hochformatigen 4:5-Rahmen) oder jede Wunschfarbe.</li>\n"
                "<li><strong>Sichere Kopien:</strong> Volle Auflösung behalten oder lange Kante begrenzen (z. B. 2048 px oder 1440 px). <strong>Originale und RAW-Dateien werden niemals überschrieben.</strong></li>\n"
                "</ul>\n"
                "<h2>Einzelbild- und Stapel-EXIF-Rahmen</h2>\n"
                "<ol>\n"
                "<li><strong>Einzelnes Foto:</strong> Im Betrachter <kbd>⇧B</kbd> drücken, Seitenverhältnis, Farbe sowie Randbreite wählen, „Aufnahmedaten“ anhaken und mit <kbd>Return</kbd> eine Kopie speichern. Deine letzten Einstellungen bleiben gemerkt.</li>\n"
                "<li><strong>Ganze Serie in einem Durchgang:</strong> Treffer mit <kbd>1–5</kbd> Sternen oder <kbd>P</kbd> markieren, Exportieren unter (<kbd>⌘S</kbd>) oder Format stapelweise konvertieren (<kbd>⇧⌘C</kbd>) öffnen, Rahmen + Aufnahmedaten aktivieren und in einen sauberen Unterordner ausgeben.</li>\n"
                '<li><strong>Ein-Tasten-Lieferpreset:</strong> Wenn du immer dasselbe Instagram-Format brauchst (z. B. 4:5 weißer EXIF-Rahmen + 2048 px + GPS entfernen), sichere es als <a href="/de/pro/">Pro-Export-Preset</a> und rufe es jederzeit per <kbd>⌥⌘1</kbd> ab.</li>\n'
                "</ol>\n"
                '<p>Wie du vor dem Einrahmen Schärfe und Belichtung kontrollierst, zeigt der Ratgeber <a href="/de/guides/check-focus-histogram-zebra-mac/">Fokus-Peaking, AF-Messfeld, Histogramm &amp; Clipping am Mac prüfen</a>.</p>'
            ),
            "howto": [
                "Beliebiges Foto (JPEG, HEIC, PNG oder Kamera-RAW) in Flipic Lens am Mac öffnen",
                "⇧B drücken, um die Rahmenleiste zu öffnen, und „Aufnahmedaten“ aktivieren",
                "Seitenverhältnis (Original mit gleichmäßigem Rand, 4:5, 1:1 usw.), Hintergrund (Weiß, Schwarz, Weichgezeichnet oder Eigene Farbe) und Ausgabegröße wählen",
                "Mit Return eine gerahmte Kopie sichern – oder denselben EXIF-Rahmen in Format stapelweise konvertieren (⇧⌘C) auf einen ganzen Ordner anwenden",
            ],
            "faq": [
                (
                    "Verändert der EXIF-Fotorahmen mein Originalfoto oder meine RAW-Datei?",
                    "Niemals. Flipic Lens schreibt immer eine neue Kopie (mit Rahmen-Suffix) und lässt das Original-JPEG oder -RAW unangetastet.",
                ),
                (
                    "Was passiert, wenn ein Foto keine EXIF-Metadaten enthält?",
                    "Flipic Lens überspringt fehlende Felder sauber und erzeugt einen ordentlichen einfarbigen oder weichgezeichneten Rahmen ohne kaputte Platzhalter.",
                ),
                (
                    "Kann ich GPS-Standort und Kameraseriennummern beim Export gerahmter Fotos entfernen?",
                    "Ja. In Exportieren unter (⌘S) und Format stapelweise konvertieren (⇧⌘C) lassen sich GPS-Koordinaten sowie Kamera-/Objektivseriennummern getrennt entfernen, während Kamera- und Belichtungszeile erhalten bleiben.",
                ),
                (
                    "Ist der EXIF-Fotorahmen kostenlos?",
                    "Ja. Einzelrahmen (⇧B), Exportieren unter (⌘S) und Stapel-EXIF-Rahmen (⇧⌘C) sind komplett kostenlos. Nur mehrstufige gespeicherte Export-Presets (⌥⌘1–⌥⌘9) gehören zu Pro.",
                ),
            ],
        },
        # 21. match-client-photo-list-mac
        {
            "path": "/de/guides/match-client-photo-list-mac/",
            "short": "Kunden-Dateiliste abgleichen",
            "title": "Fotos nach Kunden-Dateinamenliste am Mac filtern (JPG→RAW)",
            "title_suffix": False,
            "desc": (
                "Ungeordnete Kundenliste mit Dateinamen oder Endziffern aus Chat/Mail einfügen und "
                "passende RAWs (.ARW, .CR3, .NEF, .RAF) am Mac sofort herausfiltern."
            ),
            "summary": "Dateinamen aus Chat oder E-Mail einfügen und passende RAW-Originale filtern",
            "published": UPDATED,
            "updated": "2026-12-20",
            "body": (
                "<p>Jede Hochzeits-, Porträt- und Business-Fotografin kennt diese Nachricht: Man liefert "
                "Vorschaubilder mit Wasserzeichen aus, und die Kundschaft antwortet per Mail oder Chat mit "
                "„Bitte bearbeite DSC04218, 4252, 4317.jpg und IMG_0899 (insgesamt 45 Stück).“ Dutzende "
                "Dateien einzeln im Finder oder in Lightroom zusammenzusuchen ist mühsam, langsam und "
                "fehleranfällig.</p>\n"
                "<h2>Warum die manuelle Dateisuche scheitert</h2>\n"
                "<ul>\n"
                "<li><strong>Uneinheitliche Formate:</strong> Kundinnen und Kunden mischen vollständige Namen (<code>DSC04218.JPG</code>), Endziffern (<code>4252</code>), Kommas, Aufzählungszeichen und Kommentare in einem Textblock.</li>\n"
                "<li><strong>Abweichende Endungen:</strong> In der Auswahl stehen <code>.jpg</code>-Vorschauen, für die Retusche brauchst du aber die passenden <code>.ARW</code>-, <code>.CR3</code>-, <code>.NEF</code>- oder <code>.RAF</code>-Originale.</li>\n"
                "<li><strong>Tippfehler-Risiko:</strong> Vertippt sich jemand bei einer Ziffer, fällt das bei der Einzelsuche oft erst ganz am Schluss auf – ohne klare Liste fehlender Nummern.</li>\n"
                "</ul>\n"
                "<h2>Mit Flipic Lens in Sekunden passende RAWs extrahieren</h2>\n"
                '<p>In <a href="/de/pro/">Flipic Lens Pro</a> (jeder Download enthält eine 7-tägige Testphase) dauert das nur Sekunden:</p>\n'
                "<ol>\n"
                "<li>Öffne den RAW-Ordner deines Shootings in Flipic Lens (oder wähle das Projekt im Arbeitsbereich).</li>\n"
                "<li>Wähle <strong>Foto › Nach Dateinamenliste filtern…</strong>.</li>\n"
                "<li>Füge die gesamte E-Mail oder Chat-Nachricht direkt in das Feld ein – Kommentare, Kommas oder <code>.jpg</code>-Endungen musst du nicht bereinigen.</li>\n"
                "<li>Flipic Lens gleicht automatisch über Dateiendungen hinweg ab (<code>DSC04218.jpg</code> → <code>DSC04218.ARW</code>), erkennt Endziffern sowie RAW+JPG-Paare und listet Treffer wie nicht gefundene Einträge übersichtlich auf.</li>\n"
                "<li>Filtere per Klick auf die Treffer, markiere sie alle (<kbd>P</kbd>), kopiere die RAWs in einen Retusche-Ordner (<kbd>⇧⌘E</kbd> → Aktuelle Filterergebnisse) oder öffne den kompletten Stapel direkt in Lightroom oder Capture One (<kbd>⌘E</kbd>).</li>\n"
                "</ol>\n"
                "<h2>Zwei Praxis-Tipps vor dem Versand von Vorschaubildern</h2>\n"
                "<ul>\n"
                "<li>Behalte beim Export von Proof-JPGs mit dem kostenlosen Flipic-Lens-Wasserzeichen die Originaldateinamen bei oder ergänze den Platzhalter <code>{index}</code>, damit Rückmeldungen eindeutig bleiben.</li>\n"
                '<li>Führe bei Hochzeiten mit mehreren Kameragehäusen zuerst die <a href="/de/guides/exif-batch-rename-photos-mac/">EXIF-Stapelumbenennung</a> aus, damit zwei Kameras keine kollidierenden Nummern wie <code>DSC01234</code> erzeugen.</li>\n'
                "</ul>\n"
                '<p>Wie du schon vor dem Versand der Vorschaubilder schnell aussortierst, liest du unter <a href="/de/guides/cull-photos-on-mac/">Hunderte Eventfotos am Mac aussortieren</a>.</p>'
            ),
            "howto": [
                "Shooting-Ordner mit den Original-RAWs in Flipic Lens öffnen",
                "In der Menüleiste „Foto › Nach Dateinamenliste filtern…“ wählen",
                "Rohe Textliste aus E-Mail, WhatsApp oder Slack direkt einfügen – ohne Satzzeichen oder .jpg-Endungen zu entfernen",
                "Treffer und nicht gefundene Einträge prüfen, auf Treffer filtern und dann kopieren (⇧⌘E → Aktuelle Filterergebnisse) oder in Lightroom / Capture One öffnen (⌘E)",
            ],
            "faq": [
                (
                    "Funktioniert das auch, wenn Kunden nur die letzten vier Ziffern wie 4218 statt DSC04218.ARW schicken?",
                    "Ja. Flipic Lens erkennt vollständige Dateinamen, Namen ohne Endung sowie Endziffern und weist nicht gefundene oder mehrdeutige Einträge sauber aus.",
                ),
                (
                    "Findet eine Liste aus .jpg-Namen automatisch meine .ARW-, .CR3-, .NEF- oder .RAF-RAWs?",
                    "Ja – der Abgleich über Dateiendungen hinweg ist eingebaut, und zusammengeführte RAW+JPG-Paare werden sauber ohne Duplikate behandelt.",
                ),
                (
                    "Ist das Filtern nach Kunden-Dateiliste kostenlos oder Pro?",
                    "Die Funktion gehört zu Flipic Lens Pro ($12.99 Einmalkauf), und jeder Download enthält eine volle 7-tägige Testphase für deinen nächsten Kundenauftrag.",
                ),
            ],
        },
        # 22. exif-batch-rename-photos-mac
        {
            "path": "/de/guides/exif-batch-rename-photos-mac/",
            "short": "EXIF-Stapelumbenennung am Mac",
            "title": "EXIF-Stapelumbenennung am Mac: Datum, Kamera & Brennweite",
            "title_suffix": False,
            "desc": (
                "Der Finder liest kein EXIF und trennt .xmp/.MOV. Benenne Fotos kostenlos per "
                "{date}, {camera}, {focal} & {seq} inklusive Seitendateien um."
            ),
            "summary": "Kostenlose EXIF-Umbenennung mit synchronen .xmp- und Live-Photo-.MOV-Dateien",
            "published": UPDATED,
            "updated": UPDATED,
            "body": (
                "<p>Wer zwei Kameragehäuse einer Hochzeit zusammenführt, kommerzielle Shootings nach "
                "Datum archiviert oder generische Namen wie <code>DSC01234.ARW</code> ordnen möchte, "
                "stößt beim integrierten Umbenennen im macOS Finder sofort auf zwei Grenzen:</p>\n"
                "<ul>\n"
                "<li><strong>Kein EXIF-Zugriff:</strong> Der Finder kann weder Aufnahmedatum noch Kameramodell oder Brennweite auslesen, und Änderungsdaten ändern sich beim Kopieren zwischen Laufwerken.</li>\n"
                "<li><strong>Getrennte Seitendateien:</strong> Beim Umbenennen von RAWs im Finder bleiben zugehörige Lightroom-<code>.xmp</code>-Dateien und iPhone-Live-Photo-<code>.MOV</code>-Clips zurück – Bewertungen und Verknüpfungen gehen verloren.</li>\n"
                "</ul>\n"
                "<h2>Kostenlose EXIF-Vorlagenumbenennung in Flipic Lens</h2>\n"
                '<p>Öffne einen beliebigen Ordner in <a href="/de/">Flipic Lens</a> und drücke <kbd>⇧⌘B</kbd> (Datei › Stapelweise umbenennen…) – komplett kostenlos:</p>\n'
                "<table><thead><tr><th>Platzhalter</th><th>Bedeutung</th><th>Beispiel</th></tr></thead><tbody>\n"
                "<tr><td><code>{date}</code></td><td>EXIF-Aufnahmedatum (Fallback auf Erstellungsdatum)</td><td><code>20261123</code></td></tr>\n"
                "<tr><td><code>{time}</code></td><td>EXIF-Aufnahmezeit HHMMSS (ideal für Multi-Kamera-Sync)</td><td><code>143508</code></td></tr>\n"
                "<tr><td><code>{camera}</code></td><td>Kameramodell</td><td><code>ILCE-7M4</code></td></tr>\n"
                "<tr><td><code>{focal}</code></td><td>Brennweite</td><td><code>35mm</code></td></tr>\n"
                "<tr><td><code>{name}</code></td><td>Ursprünglicher Dateiname ohne Endung</td><td><code>DSC04218</code></td></tr>\n"
                "<tr><td><code>{seq}</code></td><td>Laufende Nummer mit führenden Nullen</td><td><code>001</code>, <code>002</code></td></tr>\n"
                "</tbody></table>\n"
                "<h2>Fünf Vorlagen, Live-Vorschau und synchrone Seitendateien</h2>\n"
                "<ol>\n"
                "<li>Drücke <kbd>⇧⌘B</kbd> und wähle eine der fünf integrierten Fotovorlagen (z. B. <code>{date}_{seq}</code>, <code>{date}_{time}_{seq}</code>, <code>{date}_{camera}_{seq}</code>) oder stelle ein eigenes Muster zusammen. Einfache Präfixe nummerieren weiterhin automatisch.</li>\n"
                "<li>Prüfe die Live-Vorschau der ersten 3 Dateien, bevor etwas auf die Platte geschrieben wird.</li>\n"
                '<li>Namenskollisionen werden sicher abgefangen, und zugehörige <code>.xmp</code>- sowie Live-Photo-<code>.MOV</code>-Dateien erhalten synchron denselben neuen Namen (<a href="/de/pro/">Pro</a> verknüpft zusätzlich eigene Seitendateien wie <code>.dop</code> und <code>.pp3</code>).</li>\n'
                "</ol>\n"
                '<p>Kombiniere das am besten mit <a href="/de/guides/match-client-photo-list-mac/">Fotos nach Kunden-Dateinamenliste filtern</a>, damit zwei Kameras desselben Events bei der Auslieferung nie kollidieren.</p>'
            ),
            "howto": [
                "Foto-Ordner in Flipic Lens öffnen und oben rechts über das ⇅-Menü nach Aufnahmedatum sortieren",
                "⇧⌘B drücken, um „Stapelweise umbenennen“ zu öffnen",
                "Eine Vorlage wählen oder {date}, {time}, {camera}, {focal}, {name} und {seq} frei kombinieren",
                "Live-Vorschau der ersten 3 Dateien prüfen und bestätigen; zugehörige .xmp- und .MOV-Dateien werden gemeinsam umbenannt",
            ],
            "faq": [
                (
                    "Bleiben meine Lightroom-.xmp-Seitendateien beim Umbenennen mit den RAWs verknüpft?",
                    "Ja. Zugehörige .xmp-Dateien und Live-Photo-.MOV-Clips erhalten automatisch exakt denselben neuen Basisnamen.",
                ),
                (
                    "Was passiert bei Screenshots oder PNGs ohne EXIF-Daten im Ordner?",
                    "Fehlt ein EXIF-Aufnahmedatum, nutzt Flipic Lens das Dateierstellungsdatum; fehlende Kamera- oder Brennweiten-Platzhalter werden sauber ohne doppelte Trennzeichen ausgelassen.",
                ),
                (
                    "Ist die EXIF-Stapelumbenennung kostenlos?",
                    "Ja, sie ist sowohl in der Website-Version als auch in der Mac-App-Store-Version komplett kostenlos.",
                ),
            ],
        },
        # 23. cube-lut-preview-photos-mac
        {
            "path": "/de/guides/cube-lut-preview-photos-mac/",
            "short": ".cube-LUTs am Mac anwenden",
            "title": "3D-.cube-LUTs & Filmlooks am Mac live testen & exportieren",
            "title_suffix": False,
            "desc": (
                "Filmlooks oder eigene .cube-3D-LUTs (17/33/64/65) live auf JPG & RAW am Mac testen "
                "– zerstörungsfrei mit Stärke-/Korn-Reglern und Stapel-Export."
            ),
            "summary": "Filmlooks und eigene .cube-3D-LUTs per ⇧F live testen und im Stapel exportieren",
            "published": UPDATED,
            "updated": UPDATED,
            "body": (
                "<p>Wer Fujifilm-Filmrezepte, Sony-Look-LUTs oder <code>.cube</code>-Dateien aus DaVinci "
                "Resolve sammelt und direkt auf einem Ordner voller Fotos ausprobieren – oder gleich eine "
                "abgestimmte Serie exportieren – möchte, musste bisher Lightroom-Profile bauen oder "
                'Bilder einzeln in Photoshop laden. In <a href="/de/">Flipic Lens</a> drückst du '
                "<kbd>⇧F</kbd>, um Filmlooks und eigene <code>.cube</code>-3D-LUTs live beim Blättern zu "
                "testen, ohne deine Originale anzutasten.</p>\n"
                f'<figure><img class="shot" src="{SHOTS}film-en.webp" alt="Filmlook-Panel in Flipic Lens mit Live-Vorschaukacheln und Reglern für Stärke, Korn und Halation" width="1440" height="900" loading="lazy" decoding="async"><figcaption>Mit ⇧F vergleichst du Vorschaukacheln des aktuellen Fotos; der gewählte Look bleibt beim Weiterblättern durch die gesamte Serie aktiv.</figcaption></figure>\n'
                "<h2>Zehn integrierte Filmlooks + Import eigener .cube-3D-LUTs</h2>\n"
                "<ul>\n"
                "<li><strong>Kostenlose integrierte Looks:</strong> <em>Warmes Porträt</em> und <em>Klassisch S/W</em> sind komplett kostenlos – inklusive Reglern für Stärke, Korn und Halation.</li>\n"
                "<li><strong>Pro schaltet alle 10 Looks + eigenen <code>.cube</code>-Import frei:</strong> Ergänzt <em>Warm im Alltag</em>, <em>Satter Dia-Look</em>, <em>Kühle Minze</em>, <em>Feine Farbe</em>, <em>Kinonacht</em>, <em>Dokumentarisches Grau</em>, <em>Weiches S/W</em> und <em>Grobkörniges S/W</em> sowie den Import eigener 3D-<code>.cube</code>-LUTs (17-, 33-, 64- und 65-Punkt-Tabellen unterstützt; Raster über 64 werden sauber neu gesampelt). In der 7-tägigen Testphase ist alles freigeschaltet.</li>\n"
                "</ul>\n"
                "<h2>Live-Vorschau beim Blättern &amp; Stapel-Export</h2>\n"
                "<ol>\n"
                "<li>Im Betrachter <kbd>⇧F</kbd> drücken, eine Vorschaukachel wählen oder deine <code>.cube</code>-Datei importieren und Stärke, Korn sowie Halation anpassen.</li>\n"
                "<li>Mit <kbd>←</kbd> <kbd>→</kbd> durch den Ordner blättern, während der Look aktiv bleibt. Halte jederzeit <kbd>\\</kbd> für das Original, drücke <kbd>G</kbd> zum Ein-/Ausschalten und <kbd>,</kbd> / <kbd>.</kbd> zum Wechseln zwischen den Looks.</li>\n"
                '<li>Klicke auf „Kopie sichern …“ für ein Einzelbild (EXIF, Bildbeschreibung und GPS bleiben erhalten) oder wende jeden integrierten Look bzw. jede importierte <code>.cube</code>-LUT über Exportieren unter (<kbd>⌘S</kbd>), Format stapelweise konvertieren (<kbd>⇧⌘C</kbd>) oder <a href="/de/pro/">Pro-Export-Presets (⌥⌘1–⌥⌘9)</a> auf ganze Ordner an.</li>\n'
                "</ol>\n"
                '<p>Beim Export kannst du Filmlook oder LUT sogar in einem Schritt mit einem <a href="/de/guides/exif-photo-frame-mac/">EXIF-Fotorahmen (⇧B)</a> und Wasserzeichen kombinieren.</p>'
            ),
            "howto": [
                "Shooting-Ordner in Flipic Lens öffnen und ⇧F drücken, um das Filmlook-Panel zu öffnen",
                "Einen integrierten Look auswählen oder eine 17/33/64/65-Punkt-.cube-3D-LUT-Datei importieren",
                "Stärke, Korn und Halation anpassen und mit ← → durch die Serie blättern (\\ gedrückt halten für Originalvergleich)",
                "Für ein Einzelbild „Kopie sichern …“ klicken oder Look/LUT in Format stapelweise konvertieren (⇧⌘C) bzw. Export-Presets auf den ganzen Ordner anwenden",
            ],
            "faq": [
                (
                    "Welche .cube-3D-LUT-Größen werden unterstützt, und werden Originale verändert?",
                    "Standard-3D-.cube-Dateien (17, 33, 64 und 65 Punkte) funktionieren direkt; Raster über 64 werden automatisch neu gesampelt. Die Vorschau ist zu 100 % zerstörungsfrei und verändert weder JPEG- noch RAW-Originale.",
                ),
                (
                    "Werden Videos, animierte GIFs und HDR-Fotos mitverändert?",
                    "Nein. Flipic Lens überspringt Videos, animierte Bilder und HDR-Fotos automatisch, um Farbraum-Clipping zu vermeiden.",
                ),
                (
                    "Welche Filmlooks sind kostenlos und welche brauchen Pro?",
                    "Warmes Porträt und Klassisch S/W sind dauerhaft kostenlos. Die übrigen acht Looks sowie der Import eigener .cube-3D-LUTs gehören zu Pro ($12.99 Einmalkauf, inklusive voller 7-tägiger Testphase in jedem Download).",
                ),
            ],
        },
        # 24. fix-wrong-image-extension-mac
        {
            "path": "/de/guides/fix-wrong-image-extension-mac/",
            "short": "Falsche JPG-Vorschau fixen",
            "title": "Keine JPG-Vorschau im Finder? Falsche Endung am Mac fixen",
            "title_suffix": False,
            "desc": (
                "Web- & KI-Bilder als falsche .jpg blockieren Finder-Thumbnails und Photoshop. "
                "Mit Flipic Lens kostenlos erkennen und stapelweise reparieren."
            ),
            "summary": "Als .jpg getarnte PNGs/WebPs erkennen und Finder-Thumbnails sofort herstellen",
            "published": UPDATED,
            "updated": UPDATED,
            "body": (
                "<p>Bilder aus KI-Bildgeneratoren oder Web-Downloads enden oft auf <code>.jpg</code>, "
                "obwohl darin eigentlich eine <code>PNG</code>- oder <code>WebP</code>-Datei steckt. Im "
                "macOS Finder verweigern solche Dateien die Bildvorschau – sichtbar bleibt nur ein "
                "allgemeines JPG-Dokumentsymbol – und Photoshop meldet beim Öffnen einen unbekannten oder "
                "ungültigen JPEG-Markertyp.</p>\n"
                "<h2>Warum der macOS Finder keine Thumbnails erzeugt</h2>\n"
                "<p>Der Thumbnail-Dienst des Finders (<code>QLThumbnailGenerator</code>) wählt den Decoder "
                "zuerst anhand der Dateiendung. Beginnt eine als <code>.jpg</code> benannte Datei mit den "
                "Header-Bytes von PNG (<code>89 50 4E 47</code>) oder WebP (<code>RIFF…WEBP</code>), "
                "scheitert macOS mit <code>QLThumbnailErrorDomain error 0</code> und fällt auf das generische "
                "JPG-Symbol der Standard-App zurück.</p>\n"
                "<h2>Einzelbilder oder ganze Ordner kostenlos mit Flipic Lens reparieren</h2>\n"
                '<p>Ab Version 1.0.63 bietet <a href="/de/">Flipic Lens</a> eine kostenlose Erkennung und '
                "Stapelreparatur für falsche Bildendungen. Dabei werden nur die ersten 32 Header-Bytes "
                "geprüft (hunderte Dateien in Millisekunden, während alle Kamera-RAWs und Videos sicher "
                "übersprungen werden):</p>\n"
                "<ol>\n"
                "<li><strong>Direkt beim Betrachten beheben:</strong> Öffne ein betroffenes <code>.jpg</code> per Doppelklick. Flipic Lens zeigt das Bild normal an und blendet oben ein ausblendbares Banner ein (sowie eine Karte in den Foto-Infos <kbd>I</kbd> und im Kontextmenü). Ein Klick auf <strong>In .png umbenennen</strong> behebt den Fehler sofort und verlustfrei.</li>\n"
                "<li><strong>Ganzen Ordner stapelweise prüfen:</strong> Klicke im Banner auf <strong>Ordner reparieren…</strong> oder wähle <strong>Werkzeuge › Falsche Bildendungen korrigieren…</strong> (auch im Arbeitsbereich verfügbar), um alle falsch benannten PNG-, JPEG-, WebP-, GIF-, HEIC-, AVIF- oder TIFF-Dateien im Ordner aufzulisten.</li>\n"
                "<li><strong>Verlustfrei umbenennen oder echtes JPEG erzeugen:</strong>\n"
                "<ul>\n"
                "<li><strong>In echte Endung umbenennen (empfohlen, verlustfrei):</strong> Ändert nur die Dateiendung (<code>.jpg → .png</code>) ohne Neukomprimierung, mit kollisionssicherer Benennung und synchronisierten <code>.xmp</code>- / <code>.MOV</code>-Seitendateien. Finder-Thumbnails erscheinen sofort.</li>\n"
                "<li><strong>In echtes JPEG umwandeln (<code>.jpg</code>-Dateiname bleibt):</strong> Kodiert sauber als Standard-JPEG neu (92 % Qualität, transparente PNG-Hintergründe werden automatisch weiß gefüllt) und erhält EXIF sowie Finder-Tags.</li>\n"
                "</ul></li>\n"
                "</ol>\n"
                '<p>Du möchtest auch echte HEIC-Ordner in JPG umwandeln? Lies dazu <a href="/de/guides/batch-convert-heic-to-jpg-mac/">HEIC auf dem Mac stapelweise in JPG konvertieren</a>.</p>'
            ),
            "howto": [
                "Ordner mit fehlenden JPG-Thumbnails in Flipic Lens am Mac öffnen",
                "Für ein Einzelbild oben im Banner auf „In .png umbenennen“ klicken oder für den ganzen Ordner „Werkzeuge › Falsche Bildendungen korrigieren…“ wählen",
                "„In echte Endung umbenennen (verlustfrei)“ oder „In echtes JPEG umwandeln (.jpg behalten)“ auswählen",
                "Auf „Auswahl korrigieren“ klicken – der macOS Finder rendert für jedes reparierte Foto sofort wieder Vorschaubilder",
            ],
            "faq": [
                (
                    "Warum zeigen die defekten JPG-Dateien das Symbol meines Bildbetrachters statt einer Fotovorschau?",
                    "Immer wenn macOS QuickLook beim Dekodieren eines Thumbnails scheitert, fällt der Finder auf das allgemeine Dokumentsymbol der App zurück, die für .jpg als Standard festgelegt ist. Sobald die Endung korrigiert oder ein echtes JPEG gespeichert wird, erscheint die Vorschau sofort.",
                ),
                (
                    "Verschlechtert das Umbenennen von .jpg zu .png die Bildqualität?",
                    "Überhaupt nicht. Die Bilddaten sind bereits PNG – durch das Umbenennen wird ohne jede Neukomprimierung nur die Dateiendung korrigiert.",
                ),
                (
                    "Verändert der Stapel-Scan jemals meine Kamera-RAWs (ARW, CR3, NEF, DNG)?",
                    "Nein. Alle Kamera-RAW-Formate und Videos sind bei der Erkennung falscher Endungen ausdrücklich ausgeschlossen.",
                ),
                (
                    "Ist das Korrigieren falscher Bildendungen kostenlos?",
                    "Ja, die Funktion gehört komplett kostenlos zum Open-Source-Kern von Flipic Lens.",
                ),
            ],
        },
        # 25. view-exif-data-photo-info-mac
        {
            "path": "/de/guides/view-exif-data-photo-info-mac/",
            "short": "EXIF-Daten am Mac anzeigen",
            "title": "EXIF-Daten & Metadaten am Mac anzeigen / entfernen",
            "title_suffix": False,
            "desc": (
                "Kostenloser Offline-EXIF-Viewer für Mac: Kamera, Objektiv, ISO, GPS-Karte & "
                "IPTC mit I prüfen, Auslösungen per ⌘I suchen & GPS beim Export entfernen."
            ),
            "summary": "EXIF-Metadaten & GPS-Karte mit I prüfen, Auslösungen mit ⌘I suchen, EXIF entfernen",
            "published": UPDATED,
            "updated": UPDATED,
            "body": (
                "<p>Wer prüfen möchte, mit welcher Kamera und welchem Objektiv ein Foto aufgenommen wurde, "
                "wann und wo es entstand, wie viele Auslösungen die Kamera hat oder ob vor dem Teilen noch "
                "sensible Metadaten in der Datei stecken, sollte keine 40-MB-Originale auf fremde Websites "
                "hochladen müssen.</p>\n"
                '<p><strong><a href="/de/">Flipic Lens</a></strong> bringt auf dem Mac einen schnellen, '
                "vollständig lokalen EXIF-Betrachter mit zwei Ebenen mit: <strong>Drücke <kbd>I</kbd> "
                "(kostenlos)</strong> für eine aufgeräumte, angedockte Info-Seitenleiste, die beim Blättern "
                "live mitaktualisiert, oder <strong>drücke <kbd>⌘I</kbd> (Pro)</strong>, um sämtliche "
                "Roh-Tags, Seriennummern und MakerNotes offline zu durchsuchen.</p>\n"
                "<h2>1. Kostenloser EXIF-, IPTC- &amp; GPS-Betrachter (Taste I)</h2>\n"
                f'<figure><img class="shot" src="{SHOTS}exif.webp" alt="Flipic Lens Foto-Info-Seitenleiste mit Kameramodell, Objektiv, Verschlusszeit, Blende, ISO, Aufnahmedatum, IPTC-Bildunterschrift und Farbprofil" width="1440" height="900" loading="lazy" decoding="async"><figcaption>Mit I dockst du die Foto-Infos neben das Bild, ohne es zu verdecken; mit ⇧I wechselst du zwischen den wichtigsten und allen Feldern.</figcaption></figure>\n'
                "<ul>\n"
                "<li><strong>Aktualisiert live beim Blättern:</strong> Lass die Leiste geöffnet und vergleiche mit <kbd>←</kbd> <kbd>→</kbd> Verschlusszeit, Blende, ISO, Brennweite, Auflösung, Farbraum und Dateigröße quer durch den ganzen Ordner.</li>\n"
                "<li><strong>IPTC-Bildunterschriften lesen &amp; übersetzen:</strong> Überschrift, Beschreibung, Urheber, Copyright und Schlagwörter stehen direkt oben zum Kopieren bereit – inklusive Offline-Übersetzung ab macOS 15.</li>\n"
                "<li><strong>GPS-Karte nur auf Wunsch:</strong> Bei Fotos mit Standortdaten erscheint eine kleine Karte, die erst nach einem Klick auf <em>Karte anzeigen</em> geladen wird – datenschutzfreundlich und verzögerungsfrei (inkl. automatischer Koordinatenkorrektur für Festlandchina).</li>\n"
                "</ul>\n"
                "<h2>Finder-Info vs. Vorschau vs. Flipic Lens</h2>\n"
                "<table><thead><tr><th>Metadaten-Aufgabe</th><th>Finder / Vorschau</th><th>Flipic Lens Kostenlos (I)</th><th>Flipic Lens Pro (⌘I)</th></tr></thead><tbody>\n"
                "<tr><td>Abmessungen, Format, Dateigröße, Datum</td><td>Basis</td><td>Vollständig, live beim Blättern</td><td>Vollständig &amp; durchsuchbar</td></tr>\n"
                "<tr><td>Kamera, Objektiv, Belichtung, ISO, Farbprofil</td><td>Vorschau-Info</td><td>Seitenleiste auf einen Blick (⇧I für Alle)</td><td>6 Kategorien + Roh-Tag-Suche</td></tr>\n"
                "<tr><td>IPTC-Beschreibung, Schlagwörter &amp; Übersetzung</td><td>Keine Übersetzung</td><td>Kopieren + lokale Übersetzung</td><td>Vollansicht + Kopieren</td></tr>\n"
                "<tr><td>Auslösungen &amp; Gehäuse-/Objektiv-Seriennummern</td><td>Meist verborgen</td><td>—</td><td>MakerNotes-Suche + an Seitenleiste anheften</td></tr>\n"
                "<tr><td>GPS / Seriennummern beim Export entfernen</td><td>Umständlich</td><td>Ein-Klick-Optionen (⌘S)</td><td>Enthalten</td></tr>\n"
                "<tr><td>Offline-Urhebernachweis (PDF / PNG)</td><td>Nicht unterstützt</td><td>—</td><td>Nachbaraufnahmen + SHA-256-Hash</td></tr>\n"
                "</tbody></table>\n"
                "<h2>2. Auslösungen &amp; Seriennummern offline durchsuchen (⌘I, Pro)</h2>\n"
                f'<figure><img class="shot" src="{SHOTS}pro-exif-en.webp" alt="Flipic Lens Pro EXIF-Inspektor mit angehefteter NIKON-Z-8-Gehäuseseriennummer, 42.857 Auslösungen und Objektivseriennummer" width="1680" height="1338" loading="lazy" decoding="async"><figcaption>Mit ⌘I durchsuchst du jedes Feld und jedes englische EXIF-Roh-Tag (shutter, serial, AF, ISO) und heftest wichtige Hardware-Daten per Pin an deine Seitenleiste.</figcaption></figure>\n'
                "<p>Du fotografierst mit zwei baugleichen Gehäusen oder kaufst eine gebrauchte Kamera bzw. ein "
                "Objektiv? Öffne den <strong>Pro EXIF-Inspektor (<kbd>⌘I</kbd>)</strong>, durchsuche die "
                "MakerNotes direkt und hefte Felder wie Gehäuseseriennummer, Objektivseriennummer und "
                "Auslösungen an deine normale Seitenleiste an. Mehr dazu im "
                '<a href="/de/guides/check-shutter-count-serial-copyright-proof-mac/">Ratgeber zu Auslösungen, Seriennummern &amp; Urhebernachweis</a>.</p>\n'
                f'<figure><img class="shot" src="{SHOTS}copyright-proof-en.webp" alt="Flipic Lens Generator für Originalitäts- und Metadaten-Nachweise mit Voll- vs. Maskiert-Modus, Nachbaraufnahmen und SHA-256-Hash" width="1920" height="1458" loading="lazy" decoding="async"><figcaption>Erstelle direkt aus ⌘I einen Offline-Urhebernachweis als PDF oder PNG – wahlweise im Voll-Modus (Einspruch) oder im maskierten Modus (Veröffentlichung).</figcaption></figure>\n'
                "<h2>3. EXIF als Fotorahmen nutzen – oder vor dem Teilen entfernen</h2>\n"
                f'<figure><img class="shot" src="{SHOTS}exif-frame-en.webp" alt="Flipic Lens EXIF-Fotorahmen auf einer Santorin-Aufnahme mit Kameramodell, Objektiv, Brennweite, Blende, Verschlusszeit und ISO am unteren Rand" width="1440" height="900" loading="lazy" decoding="async"><figcaption>Mit ⇧B rahmst du jedes Foto automatisch mit Kamera-, Objektiv- und Belichtungsdaten für Portfolio und Social Media – komplett kostenlos.</figcaption></figure>\n'
                "<ul>\n"
                '<li><strong>Kostenlose EXIF-Fotorahmen (<kbd>⇧B</kbd>):</strong> Kamera, Objektiv, Brennweite, Blende, Verschlusszeit und ISO automatisch auf weißem, schwarzem oder weichgezeichnetem Rand setzen. Mehr dazu in <a href="/de/guides/exif-photo-frame-mac/">EXIF-Fotorahmen am Mac erstellen</a>.</li>\n'
                "<li><strong>GPS &amp; Seriennummern vor dem Posten entfernen (kostenlos):</strong> Beim Export (<kbd>⌘S</kbd>) oder in der Stapelkonvertierung (<kbd>⇧⌘C</kbd>) lassen sich GPS-Standortdaten sowie Kamera- und Objektivseriennummern getrennt entfernen, während die übrigen Aufnahmedaten erhalten bleiben.</li>\n"
                "</ul>"
            ),
            "howto": [
                "Beliebiges JPEG, HEIC, PNG, WebP oder Kamera-RAW in Flipic Lens öffnen",
                "Taste I drücken, um Kamera, Objektiv, Belichtung, IPTC-Texte und GPS-Karte zu prüfen; mit ⇧I zwischen Basis- und Vollansicht umschalten",
                "⌘I (Pro / 7-Tage-Test) drücken, um Auslösungen, Seriennummern und MakerNotes zu durchsuchen, Felder anzuheften oder einen Urhebernachweis als PDF zu exportieren",
                "⌘S drücken und bei Bedarf „GPS entfernen“ oder „Seriennummern entfernen“ aktivieren, bevor Kopien öffentlich geteilt werden",
            ],
            "faq": [
                (
                    "Ist das Anzeigen von EXIF-Daten in Flipic Lens kostenlos?",
                    "Ja. Die angedockte Foto-Info-Leiste (I / ⇧I), das Lesen und Übersetzen von IPTC-Daten, die GPS-Karte auf Wunsch, EXIF-Fotorahmen (⇧B) sowie das Entfernen von GPS und Seriennummern beim Export sind komplett kostenlos. Der durchsuchbare Pro EXIF-Inspektor (⌘I für Auslösungen, Seriennummern und Pin-Funktion) sowie der Offline-Urhebernachweis sind in der 7-tägigen Testphase und im optionalen Pro-Upgrade enthalten.",
                ),
                (
                    "Lädt Flipic Lens meine Fotos hoch, um EXIF-Daten auszulesen?",
                    "Niemals. Alle EXIF-, IPTC-, MakerNotes- und SHA-256-Berechnungen laufen zu 100 % lokal auf deinem Mac. Die optionale Karte wird erst geladen, wenn du ausdrücklich auf „Karte anzeigen“ klickst.",
                ),
                (
                    "Warum fehlen bei manchen Bildern Auslösungen oder Objektiv-Seriennummern?",
                    "Nur unveränderte Kamera-Originale (JPG oder RAW) behalten die herstellerspezifischen MakerNotes mit Auslösungen und Seriennummern. Soziale Netzwerke und Messenger entfernen diese Tags beim Hochladen in der Regel.",
                ),
            ],
        },
        # 26. combine-photos-side-by-side-vertical-mac
        {
            "path": "/de/guides/combine-photos-side-by-side-vertical-mac/",
            "short": "Fotos & lange Streifen zusammenfügen",
            "title": "Fotos nebeneinander, untereinander & als Raster am Mac",
            "title_suffix": False,
            "desc": (
                "Zwei oder mehr Fotos nebeneinander, als langer Streifen oder 2×2-/9er-Raster "
                "kostenlos & offline am Mac zusammenfügen – im Flipic Lens Collage-Studio."
            ),
            "summary": "Nebeneinander, vertikale Streifen, 2×2-Raster & scharfer Export",
            "published": UPDATED,
            "updated": UPDATED,
            "body": (
                "<p>Zwei Fotos für einen Vorher-Nachher-Vergleich nebeneinanderlegen, mehrere Querformat-Aufnahmen "
                "zu einem vertikalen Streifen zusammenfügen oder ein sauberes 4er-Raster erstellen – dafür solltest "
                "du weder private Bilder auf werbelastige Websites hochladen noch Photoshop starten müssen.</p>\n"
                '<p><strong><a href="/de/">Flipic Lens</a></strong> enthält das <strong>Collage-Studio</strong> '
                "(Werkzeuge › Collage-Studio) – Standard-Raster sowie horizontale und vertikale lange Streifen "
                "sind komplett kostenlos und werden lokal in voller Druckqualität gerendert.</p>\n"
                '<div class="collage-samples">'
                f'<figure><img class="shot" src="{SHOTS}collage-sample-editorial.webp" alt="Warmer Papierhintergrund mit 1 großen Hauptmotiv und 3 ausgewogenen Detailrahmen" width="1600" height="1200" loading="lazy" decoding="async"><figcaption>Warmes Papier · 1 Hauptbild + 3 Details (Freiform)</figcaption></figure>'
                f'<figure><img class="shot" src="{SHOTS}collage-sample-grid.webp" alt="Leinenhintergrund mit gleichmäßigem 2×2-Fotoraster und feinen dunklen Rahmen" width="1600" height="1200" loading="lazy" decoding="async"><figcaption>Leinen · 2×2-Raster mit feinen Linien</figcaption></figure>'
                f'<figure><img class="shot" src="{SHOTS}collage-sample-strip.webp" alt="Matter Dunkelkammer-Triptychon als horizontaler Fotostreifen mit klaren weißen Trennlinien" width="1600" height="920" loading="lazy" decoding="async"><figcaption>Dunkelkammer · 3er-Streifen horizontal (Kostenlos)</figcaption></figure>'
                "</div>\n"
                "<h2>Drei Wege, Fotos offline am Mac zusammenzufügen</h2>\n"
                "<table><thead><tr><th>Layout-Ziel</th><th>Modus</th><th>Einstellungen</th><th>Kostenlos / Pro</th></tr></thead><tbody>\n"
                "<tr><td>Nebeneinander / horizontales Triptychon</td><td>Langer Streifen (Horizontal)</td><td>Außenränder, Pixel-Abstand, feine Linien &amp; Eckenradius</td><td>Kostenlos</td></tr>\n"
                "<tr><td>Vertikaler Fotostreifen / Scroll-Story</td><td>Langer Streifen (Vertikal)</td><td>Automatische Breitenanpassung, Export in voller Auflösung</td><td>Kostenlos</td></tr>\n"
                "<tr><td>2×2-/9er-Raster oder Editorial-Doppelseite</td><td>Vorlagen-Raster / Freiform</td><td>Papiertexturen, 1 Hauptbild + 3 Details, lokale 2×2-Gruppen</td><td>Raster kostenlos · Freiform Pro</td></tr>\n"
                "</tbody></table>\n"
                f'<figure><img class="shot" src="{SHOTS}collage-studio-en.webp" alt="Flipic Lens Collage-Studio mit Papierhintergrund, bearbeitbarer 2×2-Gruppe sowie Reglern für Abstand, Rahmen und Eckenradius" width="1600" height="1018" loading="lazy" decoding="async"><figcaption>Alles wird live unter Werkzeuge › Collage-Studio gerendert; offene Layouts werden automatisch lokal unter „Zuletzt verwendete Collagen“ gespeichert.</figcaption></figure>\n'
                "<h2>So fügst du Fotos in 3 Schritten zusammen</h2>\n"
                "<ol>\n"
                "<li>Wähle die gewünschten Fotos im Flipic Lens Betrachter oder Arbeitsbereich aus (halte <kbd>⌘</kbd> gedrückt oder drücke <kbd>⌘A</kbd>).</li>\n"
                "<li>Öffne <strong>Werkzeuge › Collage-Studio</strong>.</li>\n"
                "<li>Wähle <strong>Langer Streifen</strong> für vertikale oder horizontale Zusammenstellungen, <strong>Vorlagen-Raster</strong> für 4er- oder 9er-Raster oder <strong>Freiform-Leinwand</strong> (Pro / 7-Tage-Test) für lokale Unterraster auf Papier- oder eigenen Hintergründen – und exportiere als scharfes JPG oder transparentes PNG.</li>\n"
                "</ol>\n"
                '<p>Die vollständige Funktionsübersicht findest du im <a href="/de/guides/mac-photo-collage-maker-grid-freeform/">Ratgeber zum Mac Collage-Studio</a>, oder drucke mehrseitige Kontaktbögen über <a href="/de/guides/print-multiple-photos-one-page-contact-sheet-mac/">Stapeldruck &amp; PDF-Kontaktabzug (⌘P)</a>.</p>'
            ),
            "howto": [
                "Zwei oder mehr Fotos in Flipic Lens auswählen",
                "Werkzeuge › Collage-Studio öffnen und Langer Streifen, Vorlagen-Raster oder Freiform-Leinwand wählen",
                "Abstand, Rahmen und Eckenradius anpassen und als JPG oder PNG in voller Auflösung exportieren",
            ],
            "faq": [
                (
                    "Ist das Zusammenfügen von Fotos zu einem langen Streifen oder Raster am Mac kostenlos?",
                    "Ja. Vorlagen-Raster sowie horizontale und vertikale lange Streifen sind in Flipic Lens komplett kostenlos – ohne Wasserzeichen und ohne Auflösungslimit.",
                ),
                (
                    "Lädt das Collage-Studio meine Fotos auf einen Server hoch?",
                    "Nein. Jedes Layout und jeder Export laufen zu 100 % lokal auf deinem Mac.",
                ),
            ],
        },
        # 27. batch-resize-compress-images-mac
        {
            "path": "/de/guides/batch-resize-compress-images-mac/",
            "short": "Bilder stapelweise verkleinern",
            "title": "Bilder stapelweise verkleinern & komprimieren am Mac",
            "title_suffix": False,
            "desc": (
                "Fotos am Mac offline per ⇧⌘C verkleinern, auf max. MB komprimieren, HEIC/PNG/JPG "
                "nach sRGB konvertieren, Wasserzeichen setzen & GPS entfernen."
            ),
            "summary": "Lange Kante, MB-Limit, sRGB, Wasserzeichen & GPS entfernen",
            "published": UPDATED,
            "updated": UPDATED,
            "body": (
                "<p>Web-Formulare mit 1–2-MB-Limit, Kundenwünsche nach 1600-px-sRGB-Kopien oder Bildserien, "
                "die vor dem Veröffentlichen Wasserzeichen und GPS-Bereinigung brauchen – das einzeln in "
                "Vorschau zu erledigen kostet Zeit, und Online-Komprimierer bedeuten, private Dateien hochzuladen.</p>\n"
                '<p>Drücke in <strong><a href="/de/">Flipic Lens</a></strong> einfach <kbd>⇧⌘C</kbd>, um den '
                "kostenlosen Offline-Dialog <strong>Stapelkonvertierung &amp; Skalierung</strong> zu öffnen "
                "und einen ganzen Ordner zu verarbeiten, ohne deine Originale anzurühren.</p>\n"
                f'<figure><img class="shot" src="{SHOTS}convert.webp" alt="Flipic Lens Stapelkonvertierung mit Formatwahl, Qualitätsregler und Zielordner-Optionen" width="1440" height="900" loading="lazy" decoding="async"><figcaption>⇧⌘C schreibt verkleinerte und konvertierte Kopien in einen eigenen Ordner – mit Live-Fortschritt und Abbrechen/Esc.</figcaption></figure>\n'
                "<h2>Was ein einziger Offline-Durchlauf kann (Kostenlos)</h2>\n"
                "<ul>\n"
                "<li><strong>Nach langer Kante skalieren:</strong> Begrenze Breiten oder Höhen auf 1080, 1600, 2048 px oder jedes eigene Pixel-Limit.</li>\n"
                "<li><strong>Maximale Dateigröße (MB) vorgeben:</strong> Halte jedes exportierte Foto automatisch unter einer bestimmten MB-Grenze.</li>\n"
                "<li><strong>Formate &amp; sRGB konvertieren:</strong> Wandle zwischen JPEG, PNG und HEIC um – mit optionaler sRGB-Konvertierung für konsistente Web-Farben.</li>\n"
                "<li><strong>Datenschutz-Bereinigung:</strong> Entferne GPS-Koordinaten sowie Kamera- und Objektivseriennummern getrennt, während Belichtungsdaten erhalten bleiben.</li>\n"
                "<li><strong>Wasserzeichen &amp; EXIF-Rahmen:</strong> Wende gespeicherte Text- oder Logo-Wasserzeichen (mit <code>{index}</code>-Nummerierung) oder saubere EXIF-Rahmen auf den gesamten Stapel an.</li>\n"
                "</ul>\n"
                f'<figure><img class="shot" src="{SHOTS}wm-editor-en.webp" alt="Flipic Lens Wasserzeichen-Editor mit gekachelter Textvorschau sowie Reglern für Winkel und Deckkraft" width="1440" height="900" loading="lazy" decoding="async"><figcaption>Wiederverwendbare Text- oder Logo-Wasserzeichen auf jeden Stapel anwenden, ohne Originale zu verändern.</figcaption></figure>\n'
                '<p>Willst du nur iPhone-Fotos umwandeln? Sieh dir <a href="/de/guides/batch-convert-heic-to-jpg-mac/">4 Wege an, HEIC am Mac stapelweise in JPG zu konvertieren</a>, oder ergänze Aufnahmedaten mit <a href="/de/guides/exif-photo-frame-mac/">EXIF-Fotorahmen (⇧B)</a>.</p>'
            ),
            "howto": [
                "Ordner in Flipic Lens öffnen (oder eine Auswahl von Bildern markieren)",
                "⇧⌘C drücken, um die Stapelkonvertierung zu öffnen, und JPEG/PNG/HEIC, lange Kante in Pixeln oder max. MB wählen",
                "Optional sRGB, GPS-/Seriennummern-Entfernung oder Wasserzeichen aktivieren, Zielordner festlegen und starten",
            ],
            "faq": [
                (
                    "Überschreibt die Stapel-Skalierung meine Originalfotos?",
                    "Niemals. Flipic Lens speichert Ergebnisse immer in einem eigenen Ziel- oder Unterordner, überschreibt keine gleichnamigen Originale und unterstützt Abbrechen bzw. Esc während des Laufs.",
                ),
                (
                    "Kann ich Fotos gezielt unter 1,5 MB oder 2 MB pro Datei komprimieren?",
                    "Ja. Sowohl der Export (⌘S) als auch die Stapelkonvertierung (⇧⌘C) unterstützen eine maximale Dateigröße in MB.",
                ),
            ],
        },
        # 28. copy-text-from-image-mac-offline
        {
            "path": "/de/guides/copy-text-from-image-mac-offline/",
            "short": "Text aus Bildern offline kopieren",
            "title": "Text aus Bild kopieren am Mac offline (Gratis OCR)",
            "title_suffix": False,
            "desc": (
                "Text aus Screenshots, Dokumenten & Fotos offline am Mac kopieren – ganz ohne Upload. "
                "Gratis-OCR in Flipic Lens plus optionales 13-MB-Tabellenmodell."
            ),
            "summary": "Sofortige Offline-OCR, Excel-Tabellen, kein Upload",
            "published": UPDATED,
            "updated": UPDATED,
            "body": (
                "<p>Text aus einem Screenshot, Beleg, Plakat oder einer gedruckten Tabelle zu übernehmen, "
                "sollte nicht erfordern, vertrauliche Dokumente auf eine Online-OCR-Seite hochzuladen. "
                '<strong><a href="/de/">Flipic Lens</a></strong> führt die Offline-Texterkennung sofort '
                "beim Öffnen jedes Bildes aus – komplett kostenlos und ohne Wartezeit.</p>\n"
                f'<figure><img class="shot" src="{SHOTS}browse-01.webp" alt="Flipic Lens Bildbetrachter bereit für sofortige Offline-Textauswahl beim Durchblättern eines Ordners" width="1440" height="900" loading="lazy" decoding="async"><figcaption>Öffne ein beliebiges Foto oder einen Screenshot und markiere Text direkt per Ziehen – oder per Rechtsklick › Gesamten Text im Bild kopieren.</figcaption></figure>\n'
                "<h2>Warum sich die OCR in Flipic Lens mühelos anfühlt</h2>\n"
                "<ul>\n"
                "<li><strong>Sofort beim Öffnen + Vorab-Scan der Nachbarn:</strong> Während du mit den Pfeiltasten durch einen Ordner blätterst, werden das vorherige und nächste Foto bereits im Hintergrund erkannt.</li>\n"
                "<li><strong>Optionales lokales ~13-MB-Genauigkeitsmodell:</strong> Einmalig unter <em>Einstellungen › Ansicht › Text</em> herunterladen (PP-OCRv6 Small, Apache-2.0) für deutlich saubereren Text in Screenshots, Dokumenten und Belegen – und <strong>Tabellen direkt mit intakten Zellen in Excel oder Numbers einfügen</strong>.</li>\n"
                "<li><strong>100 % privat &amp; offline:</strong> Deine Verträge, Ausweise und Code-Screenshots verlassen deinen Mac nie.</li>\n"
                "<li><strong>Ganzen Ordner nach Text durchsuchen (Pro):</strong> Drücke <kbd>⌘F</kbd> und tippe Begriffe wie „Rechnung“ oder „WLAN“, um alle Fotos mit diesem Text zu filtern.</li>\n"
                "</ul>\n"
                f'<figure><img class="shot" src="{SHOTS}pro-text-en.webp" alt="Flipic Lens Textsuche filtert einen Ordner nach dem Wort invoice" width="1440" height="900" loading="lazy" decoding="async"><figcaption>Text in jedem geöffneten Bild zu kopieren ist kostenlos; Pro ergänzt die ordnerweite Textsuche per ⌘F.</figcaption></figure>\n'
                '<p>Möchtest du stattdessen eingebettete Metadaten-Bildunterschriften lesen? Siehe <a href="/de/guides/read-iptc-caption-mac/">IPTC-Bildbeschreibungen am Mac auslesen</a>.</p>'
            ),
            "howto": [
                "Beliebigen Screenshot, Dokumentfoto oder Bild in Flipic Lens öffnen",
                "Text direkt im Bild per Mausziehen markieren oder per Rechtsklick › Gesamten Text im Bild kopieren",
                "Optional: Unter Einstellungen › Ansicht › Text das ~13 MB große Offline-Modell für höhere Genauigkeit und tabellentreues Einfügen herunterladen",
            ],
            "faq": [
                (
                    "Ist das Kopieren von Text aus Bildern in Flipic Lens kostenlos und offline?",
                    "Ja. Sowohl die eingebaute Texterkennung als auch das optionale ~13-MB-Genauigkeitsmodell laufen komplett offline und kostenlos auf deinem Mac – nichts wird hochgeladen.",
                ),
                (
                    "Kann ich erkannte Tabellen direkt in Excel oder Numbers einfügen?",
                    "Ja. Nach dem Download des optionalen ~13-MB-Modells unter Einstellungen › Ansicht › Text behalten kopierte Tabellen ihre Zeilen und Spalten beim Einfügen in Excel oder Numbers.",
                ),
            ],
        },
        # 29. mac-photo-viewer-like-windows
        {
            "path": "/de/guides/mac-photo-viewer-like-windows/",
            "short": "Mac Bildbetrachter wie Windows",
            "title": "Mac Bildbetrachter wie Windows Fotoanzeige (Gratis, Pfeiltasten)",
            "title_suffix": False,
            "desc": "Windows Fotoanzeige auf dem Mac ersetzen: 1 Foto öffnen, mit Pfeiltasten nächstes Bild blättern, per Mausrad zoomen, I für EXIF & ⌘⌫ löschen. Kostenlos.",
            "summary": "Doppelklick → Pfeiltasten → Mausrad-Zoom → ⌘⌫ löschen – genau wie unter Windows",
            "published": UPDATED,
            "updated": UPDATED,
            "body": (
                "<p>Wer von Windows auf den Mac umsteigt, vermisst beim Fotos ansehen meist sofort den gewohnten Ablauf der Windows Fotoanzeige: "
                "ein einziges Bild im Ordner doppelklicken, mit den Pfeiltasten (<kbd>←</kbd> <kbd>→</kbd>) durch den gesamten Ordner blättern, "
                "mit dem Mausrad zoomen und Ausschuss direkt löschen. "
                f'Der kostenlose Open-Source-Bildbetrachter <strong><a href="/de/">Flipic Lens</a></strong> (ca. {SIZE}) bringt genau dieses Gefühl nativ auf macOS.</p>\n'
                f'<figure><img class="shot" src="{SHOTS}demo-paging.webp" alt="Flipic Lens blättert per Pfeiltaste verzögerungsfrei durch 34 RAW-Dateien von 34 verschiedenen Kameras" width="960" height="540" loading="lazy" decoding="async">'
                "<figcaption>Ohne Katalogimport: Ein Foto öffnen und mit → verzögerungsfrei durch alle Bilder im Ordner blättern.</figcaption></figure>\n"
                "<h2>Warum macOS Vorschau &amp; Übersicht anders funktionieren</h2>\n"
                "<table><thead><tr><th>Funktion</th><th>macOS Vorschau</th><th>Übersicht (Quick Look)</th><th>Flipic Lens (Gratis)</th></tr></thead><tbody>\n"
                "<tr><td>1 Doppelklick für ganzen Ordner</td><td>Nein (nur 1 Datei offen)</td><td>Nur Finder-Auswahl</td><td>Ja, kompletter Ordner</td></tr>\n"
                "<tr><td>Pfeiltasten nächstes Bild Mac</td><td>Erst nach <kbd>⌘A</kbd> + <kbd>⌘↓</kbd></td><td><kbd>←</kbd> <kbd>→</kbd> in Auswahl</td><td>Sofort mit <kbd>←</kbd> <kbd>→</kbd></td></tr>\n"
                "<tr><td>Mausrad zoomen</td><td>Scrollen/Zoom teils träge</td><td>Nur <kbd>⌘+</kbd> / <kbd>⌘-</kbd></td><td>Mausrad &amp; Pinch am Zeiger</td></tr>\n"
                "<tr><td>100-%-Schärfeprüfung</td><td>Umständlich skalieren</td><td>Nicht verfügbar</td><td><kbd>0</kbd> gedrückt halten</td></tr>\n"
                "<tr><td>EXIF-Fotoinfos</td><td><kbd>⌘I</kbd> Informationsfenster</td><td>Nicht verfügbar</td><td>Sofort mit <kbd>I</kbd></td></tr>\n"
                "<tr><td>Löschen &amp; Rückgängig</td><td>Über Menü</td><td>Eingeschränkt</td><td><kbd>⌘⌫</kbd> Papierkorb / <kbd>⌘Z</kbd></td></tr>\n"
                "</tbody></table>\n"
                "<ul>\n"
                "<li><strong>macOS Vorschau:</strong> Apple sieht Vorschau als Dokumenten- und Markup-Werkzeug, nicht als Ordner-Bildbetrachter. Nach einem einzelnen Doppelklick ist nur genau diese Datei geöffnet – die Pfeiltasten springen deshalb nicht weiter. Alle Workarounds erklärt unser Ratgeber <a href=\"/de/guides/mac-preview-next-image/\">Nächstes Bild in macOS Vorschau: 3 Lösungen mit Pfeiltasten</a>.</li>\n"
                "<li><strong>Übersicht (Quick Look):</strong> Mit der <kbd>Leertaste</kbd> geht der kurze Blick zwar schnell, aber Quick Look bleibt an die aktuelle Finder-Auswahl gebunden. Mausrad-Zoom, Filmstreifen, Sternebewertungen und eine EXIF-Ansicht fehlen.</li>\n"
                "</ul>\n"
                "<h2>So funktioniert der Windows-Fotoanzeige-Workflow in Flipic Lens</h2>\n"
                "<p>Flipic Lens liest deinen Ordner direkt aus dem Finder – ohne Import, Datenbank oder Cloud. Einmal gestartet, sitzen alle Handgriffe wie gewohnt unter Windows:</p>\n"
                "<ol>\n"
                "<li><strong>Ein beliebiges Bild öffnen:</strong> Doppelklicke im Finder auf eine JPEG-, HEIC-, PNG-, WebP- oder Kamera-RAW-Datei (oder wähle <strong>Öffnen mit › Flipic Lens</strong>).</li>\n"
                "<li><strong>Mit Pfeiltasten nächstes Bild aufrufen:</strong> Drücke <kbd>→</kbd> fürs nächste Foto und <kbd>←</kbd> fürs vorherige. Auf dem MacBook-Trackpad wischst du bequem mit zwei Fingern; der Filmstreifen unten zeigt den restlichen Ordner.</li>\n"
                "<li><strong>Per Mausrad zoomen &amp; 100-%-Check:</strong> Drehe das Mausrad oder nutze die Pinch-Geste, um direkt am Mauszeiger zu zoomen. Hältst du die Taste <kbd>0</kbd> gedrückt, springt das Bild am Cursor sofort auf 100-%-Originalgröße; beim Loslassen kehrst du zur eingepassten Ansicht zurück.</li>\n"
                "<li><strong>EXIF-Daten prüfen &amp; Fotos bewerten:</strong> Ein Druck auf <kbd>I</kbd> blendet Kamera, Objektiv, Blende, Verschlusszeit, ISO und weitere EXIF-Infos ein. Mit <kbd>1</kbd>–<kbd>5</kbd> vergibst du Sternebewertungen oder mit <kbd>P</kbd> eine Auswahlmarkierung – gespeichert als standardisiertes XMP, das Lightroom direkt liest.</li>\n"
                "<li><strong>Schnell löschen &amp; zurückholen:</strong> Verwackelte Bilder schickst du mit <kbd>⌘⌫</kbd> direkt in den Papierkorb. Ein versehentlicher Klick lässt sich per <kbd>⌘Z</kbd> sofort rückgängig machen.</li>\n"
                "</ol>\n"
                "<h2>Flipic Lens als Standard-Bildbetrachter am Mac festlegen (⌘I)</h2>\n"
                "<p>Damit sich künftig jedes Bild automatisch mit Flipic Lens öffnet, änderst du die Standard-App pro Dateiformat. Wenn du zusätzlich eine klassische Windows-Alternative mit Konvertierungsfunktionen suchst, wirf einen Blick auf <a href=\"/de/guides/irfanview-for-mac/\">IrfanView-Alternative für Mac</a>.</p>\n"
                "<ol>\n"
                "<li>Markiere im Finder eine Bilddatei (z. B. ein JPEG) und drücke <kbd>⌘I</kbd> (Informationen).</li>\n"
                "<li>Klappe den Bereich <strong>Öffnen mit</strong> auf und wähle <strong>Flipic Lens</strong>.</li>\n"
                "<li>Klicke auf <strong>Alle ändern …</strong>, um alle Dateien dieses Typs dauerhaft zuzuordnen.</li>\n"
                "<li>Wiederhole den Schritt für weitere Formate wie HEIC, PNG, WebP oder RAW – oder nutze in Flipic Lens <strong>Einstellungen (<kbd>⌘,</kbd>) › Allgemein › Als Standard festlegen</strong>, um gängige Typen auf einmal einzurichten.</li>\n"
                "</ol>\n"
                "<h2>Nützliche Extras für Windows-Umsteiger</h2>\n"
                "<ul>\n"
                "<li><strong><kbd>Esc</kbd> zum schnellen Schließen:</strong> Einmal in den Einstellungen aktiviert, schließt <kbd>Esc</kbd> den Betrachter sofort und bringt dich direkt zurück in den Finder.</li>\n"
                "<li><strong><kbd>⌘E</kbd> an Editor übergeben:</strong> Öffne das aktuelle Foto (bei RAW+JPG automatisch die RAW-Datei) direkt in Lightroom, Photoshop oder Capture One.</li>\n"
                "<li><strong>Schnell auch auf externen Laufwerken:</strong> Große Ordner auf SSDs oder exFAT-Festplatten lassen sich ohne trägen Katalog-Aufbau durchblättern.</li>\n"
                "</ul>"
            ),
            "howto": [
                "Ein Foto im Finder markieren, ⌘I drücken, unter Öffnen mit „Flipic Lens“ wählen und auf „Alle ändern …“ klicken.",
                "Ein beliebiges Bild im Ordner doppelklicken und mit ← → durch alle Fotos im Ordner blättern.",
                "Per Mausrad oder Trackpad-Pinch zoomen, Taste 0 gedrückt halten für 100 % am Zeiger und I für EXIF-Infos drücken.",
                "Ausschuss mit ⌘⌫ in den Papierkorb schieben und bei Bedarf mit ⌘Z sofort wiederherstellen.",
            ],
            "faq": [
                (
                    "Gibt es einen kostenlosen Mac Bildbetrachter wie die Windows Fotoanzeige?",
                    "Ja. Flipic Lens ist kostenlos und Open Source, öffnet einen ganzen Ordner nach nur einem Doppelklick und bietet ← → Pfeiltasten-Navigation, Mausrad-Zoom, EXIF-Infos per I sowie ⌘⌫ zum Löschen.",
                ),
                (
                    "Wie funktionieren Mausrad zoomen und 100-%-Ansicht am Mac?",
                    "In Flipic Lens zoomst du per Mausrad oder Trackpad-Pinch direkt um den Mauszeiger. Hältst du 0 gedrückt, zeigt der Betrachter sofort 100-%-Originalgröße am Cursor; beim Loslassen passt er das Bild wieder ins Fenster ein.",
                ),
                (
                    "Wie lege ich Flipic Lens als Standard-Bildbetrachter am Mac fest?",
                    "Wähle im Finder ein Bild, drücke ⌘I, stelle unter „Öffnen mit“ Flipic Lens ein und klicke auf „Alle ändern …“. Alternativ kannst du unter Einstellungen (⌘,) › Allgemein › Als Standard festlegen mehrere Bildformate gleichzeitig zuordnen.",
                ),
                (
                    "Werden Fotos mit ⌘⌫ sofort endgültig gelöscht?",
                    "Nein. ⌘⌫ verschiebt das aktuelle Bild sicher in den macOS-Papierkorb. Mit ⌘Z holst du das zuletzt gelöschte Foto direkt zurück in den Ordner.",
                ),
            ],
        },
    ]

    return {
        "code": "de",
        "t_patch": t_patch,
        "guides_hub": guides_hub,
        "changelog": changelog,
        "extra_guides": extra_guides,
    }
