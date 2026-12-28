"""Italian (it) lite locale pack for Flipic Lens."""


def get_locale(SIZE: str, UPDATED: str, SHOTS: str, STORE_NAME: str = "") -> dict:
    store_former = f" (pubblicata inizialmente come {STORE_NAME})" if STORE_NAME else ""
    T = {
        "lang": "it",
        "home": "/it/",
        "guides_hub_path": "/it/guides/",
        "changelog_path": "/en/changelog/",
        "features": "Funzioni",
        "guides": "Guide",
        "faq": "FAQ",
        "other": "English",
        "download": "Scarica gratis per Mac",
        "github_alt": (
            'oppure scaricalo da <a href="{gh}/releases/latest">GitHub</a> o dal '
            '<a href="{store}">Mac App Store</a> (installato da lì? '
            '<a href="{review}">lascia una recensione</a>)'
        ),
        "facts": [
            "Gratis e open source",
            f"Circa {SIZE} di download",
            "macOS 12 o successivo",
            "Apple Silicon e Intel",
            "Notarizzato da Apple",
            "Nessun account",
        ],
        "phone": (
            "Flipic Lens è un'app per Mac e non si può installare su telefono. "
            "Copia l'indirizzo e aprilo nel browser del tuo Mac."
        ),
        "phone_btn": "Copia flipic.app",
        "phone_done": "Copiato. Incollalo sul tuo Mac.",
        "crumbs_home": "Flipic Lens",
        "crumbs_guides": "Guide",
        "updated": f"Aggiornato il {UPDATED}",
        "cta": (
            "Flipic Lens è un visualizzatore di immagini gratuito e open source per Mac: "
            "fai doppio clic su una foto e scorri l'intera cartella con i tasti freccia."
        ),
        "related": "Altre guide",
        "footer_credit": (
            "Le foto negli screenshot provengono da Wikimedia Commons, tutte in licenza CC0: "
            "Santorini di Aidan Meyer e Anthony Delanoix, lago di Bled di Aleš Krivec, "
            "Hallstatt di Fineas Anton e Martin Horák, Islanda di Alexandre Godreau, "
            "Yosemite di John Salzarulo e Yangshuo di Manon Boyer."
        ),
        "footer_line": "Flipic Lens {v} · Licenza MIT · già PixDeck",
        "src": "Codice sorgente",
        "feedback": "Feedback",
        "releases": "Note di rilascio",
        "privacy": "Privacy",
        "terms": "Termini",
        "og_locale": "it_IT",
        "skip": "Vai al contenuto",
        "gh_label": "Metti una stella a Flipic Lens su GitHub",
        "brew": "Oppure con Homebrew: ",
        "stage_label": "Demo del prodotto",
        "tab_reel": "▶ Video da 42 s",
        "tab_deck": "← → Prova le frecce (8 foto)",
        "reel_meta": (
            "Demo reale da 42 s: scorrimento istantaneo dei RAW, tieni premuto 0 per la messa a fuoco al 100 %, "
            "strumenti gratuiti H/J/K/A, Modalità pulizia locale per occhi chiusi, Banco di lavoro Pro, "
            "stili pellicola/LUT e cornici EXIF (attiva l'audio in basso a destra per sentire i tasti)."
        ),
        "video_name": "Flipic Lens: video da 42 s (visualizzatore foto Mac, selezione RAW, 24 filtri e collage)",
        "video_desc": (
            "Demo reale di 42 secondi: doppio clic per scorrere oltre 20 formati RAW di fotocamera, "
            "tieni premuto 0 per controllare il fuoco al 100 %, valuta da 1 a 5 stelle in XMP per Lightroom, "
            "usa gli strumenti gratuiti H/J/K/A, Modalità pulizia locale, Banco di lavoro Pro con multiconfronto, "
            "stili pellicola/LUT e cornici con dati EXIF."
        ),
        "updated_prefix": "Aggiornato il ",
        "wm_tail": " e filigrana",
        "media_lang": "it",
        "pro_path": "/it/pro/",
        "legal_prefix": "/en",
        "app_features": [
            "Scorrimento diretto delle cartelle e dei RAW con le frecce, senza importare né creare cataloghi",
            "Tieni premuto 0 per lo zoom al 100 % sul puntatore; C e ⇧C per confrontare 2 o 4 foto sincronizzate",
            "Valutazioni da 1 a 5 stelle ed etichette colore in XMP standard (compatibili con Lightroom e Capture One)",
            "Ispezione gratuita nel visualizzatore: H istogramma, J avviso di ritaglio, K focus peaking, A punto AF della fotocamera",
            "Modalità pulizia locale per raggruppare raffiche, duplicati, occhi chiusi e foto sfocate",
            "Cache locale da 500 MB su SSD interno per dischi esterni e scansione rapida dei primi 4 MB dei RAW",
            "Cornici con dati EXIF, rinomina in blocco con modelli EXIF, conversione in blocco, filigrane e rimozione metadati",
            "Pro opzionale: Banco di lavoro a griglia, zoom sugli occhi, filtro per lista del cliente e LUT 3D .cube personalizzate",
        ],
    }

    HOME = {
        "title": "Flipic Lens: visualizzatore foto gratis e veloce per Mac",
        "desc": (
            "Visualizzatore foto gratis e leggero per Mac: frecce, 46+ formati, EXIF (I), copia testo, collage e stampa, "
            "più selezione RAW e stelle XMP."
        ),
        "eyebrow": "Visualizzatore foto veloce, gratuito e leggero per Mac",
        "h1": "Il visualizzatore foto su Mac<br>come dovrebbe essere",
        "lede": (
            "Flipic Lens è un visualizzatore di foto gratuito, rapido e leggero per Mac. "
            "Fai doppio clic su qualsiasi immagine e scorri l'intera cartella con i tasti freccia in oltre 46 formati "
            "(JPG, PNG, HEIC, WebP, AVIF, PSD e più di 20 RAW). Premi I per leggere i dati EXIF, copia testo direttamente "
            "dalla foto, crea collage o stampa più immagini per pagina; e al rientro da uno scatto, tieni premuto 0 per "
            "controllare il fuoco al 100 % e valuta da 1 a 5 stelle in XMP compatibile con Lightroom e Capture One."
        ),
        "deck_hint": "Questa è la vera finestra di Flipic Lens. Premi <kbd>←</kbd><kbd>→</kbd> sulla tastiera per sfogliare le foto",
        "deck_alt": "Flipic Lens che mostra la foto {n} di una cartella",
        "prev": "Precedente",
        "next": "Successiva",
        "features": [
            [
                "filmstrip.webp",
                "Striscia di miniature in basso e frecce di navigazione in Flipic Lens",
                "Scorri la scheda senza importare nulla",
                (
                    "<p>Fai doppio clic su una foto qualsiasi nella cartella e premi <kbd>→</kbd> per passare alla successiva "
                    "o <kbd>←</kbd> per tornare alla precedente. Fai clic su <kbd>⇅</kbd> in alto a destra (o clic destro › Ordina per) "
                    "per passare al volo tra Come nel Finder, Nome, Data di scatto, Data di aggiunta, Dimensione o Valutazione; "
                    "scorri liberamente la striscia di miniature in basso con la rotella o il trackpad e usa i tasti laterali del mouse per sfogliare.</p>"
                    "<p>Le foto successive vengono preparate in background e le anteprime provenienti da dischi esterni o "
                    "schede SD in exFAT restano in cache sull'SSD interno del Mac, così riaprire o ricollegare l'unità è quasi "
                    "istantaneo. Premi <kbd>Spazio</kbd> per adattare la finestra alle proporzioni esatte della foto.</p>"
                ),
            ],
            [
                "zoom.webp",
                "Zoom al 100 % sotto il puntatore in Flipic Lens per verificare la messa a fuoco",
                "Tieni premuto 0 per verificare il fuoco",
                (
                    "<p>Punta sugli occhi o sull'area che deve essere nitida e tieni premuto <kbd>0</kbd> per ingrandire al 100 % "
                    "in quel punto: vedi subito se lo scatto è a fuoco. Rilascia per tornare all'intera foto. Anche il pizzico sul trackpad "
                    "e la rotella del mouse ingrandiscono verso il puntatore.</p>"
                    "<p>Indeciso tra più scatti di una raffica? Premi <kbd>C</kbd> per affiancarne due (<kbd>⇧C</kbd> per quattro): "
                    "zoom e inquadratura si muovono in modo sincronizzato per confrontare esattamente lo stesso dettaglio.</p>"
                ),
            ],
            [
                "inspect-suite-en.webp",
                "Pannello di ispezione nel visualizzatore singolo di Flipic Lens con istogramma RGB in basso a sinistra, avviso rosso sulle alte luci, focus peaking ciano, riquadro verde del punto AF e barra superiore con Banco di lavoro e ordinamento rapido",
                "Istogramma, ritaglio, focus peaking e punto AF",
                (
                    "<p>Esegui un controllo tecnico completo prima di importare altrove: premi <kbd>H</kbd> per l'istogramma RGB e "
                    "di luminanza in tempo reale (con percentuale di ombre e luci bruciate), <kbd>J</kbd> per le zebre rosse delle "
                    "alte luci e blu delle ombre, <kbd>K</kbd> per il focus peaking in ciano e <kbd>A</kbd> per sovrapporre il riquadro "
                    "del punto di messa a fuoco AF della fotocamera.</p>"
                    "<p>Legge i metadati AF da EXIF SubjectArea, XMP MWG-RS e MakerNotes di Sony e Fujifilm, mantenendo tutti i livelli "
                    "allineati anche dopo una rotazione di 90°. Tutti e quattro gli strumenti di ispezione sono completamente gratuiti.</p>"
                ),
            ],
            [
                "settings-en.webp",
                "Finestra Impostazioni di Flipic Lens con scorciatoie da tastiera personalizzabili",
                "Stelle e selezioni riconosciute da Lightroom",
                (
                    "<p>Premi da <kbd>1</kbd> a <kbd>5</kbd> per valutare (premere di nuovo lo stesso numero rimuove la valutazione), "
                    "da <kbd>6</kbd> a <kbd>9</kbd> per le etichette colore rosso, giallo, verde o blu, e <kbd>P</kbd> per contrassegnare "
                    "gli scatti scelti. Stelle ed etichette vengono salvate in XMP standard (incluso <code>xmp:Label</code>), letto da "
                    "Lightroom, Bridge e Capture One; sui file JPEG e HEIC i metadati vengono aggiornati senza ricompressione, "
                    "mentre per i RAW viene scritto un file sidecar .xmp con lo stesso nome.</p>"
                    "<p>Al termine, <kbd>⇧P</kbd> mostra solo le foto contrassegnate — oppure filtra per punteggio minimo — e "
                    "con <kbd>⇧⌘E</kbd> scegli «Risultati del filtro attuale» per copiarle tutte in un'altra cartella. Ogni scorciatoia è modificabile nelle Impostazioni.</p>"
                ),
            ],
            [
                "cleanup-en.webp",
                "Modalità pulizia di Flipic Lens che raggruppa raffiche simili",
                "Raffiche, occhi chiusi e foto sfocate, raggruppati per te",
                (
                    "<p>Dopo un evento, premi <kbd>⇧⌘K</kbd> per aprire la Modalità pulizia. Flipic Lens analizza la cartella "
                    "direttamente sul tuo Mac e raggruppa raffiche simili, duplicati esatti, occhi chiusi e foto sfocate, segnalando "
                    "lo scatto più nitido di ogni gruppo.</p>"
                    "<p>Decidi sempre tu cosa tenere e cosa eliminare. Nulla viene cancellato finché non fai clic su Sposta nel Cestino, "
                    "e <kbd>⌘Z</kbd> annulla subito l'operazione. Le coppie RAW e JPG con lo stesso nome vengono gestite insieme.</p>"
                ),
            ],
            [
                "exif.webp",
                "Pannello informazioni foto di Flipic Lens con fotocamera, obiettivo ed esposizione",
                "Dati di scatto solo quando ti servono",
                (
                    "<p>Di default la finestra mostra solo la foto. Premi <kbd>I</kbd> per vedere fotocamera, obiettivo, "
                    "tempo di scatto, diaframma, ISO, data di scatto, didascalie IPTC e profilo colore sulla destra; la foto si "
                    "sposta per restare sempre visibile. Premi <kbd>Esc</kbd> per chiudere.</p>"
                    "<p>Le foto con GPS mostrano una piccola mappa caricata solo quando fai clic su Mostra mappa, con correzione "
                    "automatica delle coordinate per gli scatti realizzati nella Cina continentale. Le foto HDR di iPhone vengono "
                    "riprodotte in HDR reale sugli schermi compatibili.</p>"
                ),
            ],
            [
                "exif-frame-en.webp",
                "Cornice con dati EXIF di Flipic Lens su una foto di Santorini con bordo bianco da galleria, che mostra SONY ILCE-7M4, FE 35mm F1.4 GM e 35mm f/8 1/2000s ISO 100 nel margine inferiore",
                "Cornici con dati EXIF in una sola scorciatoia",
                (
                    "<p>Premi <kbd>⇧B</kbd> per incorniciare una foto per Instagram, portfolio o provini di stampa e attiva "
                    "Dati EXIF per impaginare automaticamente corpo macchina, obiettivo, focale, apertura, tempo di scatto, "
                    "ISO e data sul bordo inferiore.</p>"
                    "<p>Scegli margini uniformi nel formato originale oppure proporzioni social come 4:5, 1:1 e 16:9 con sfondo "
                    "bianco, nero, sfocato o personalizzato: il contrasto del testo si adatta in automatico. Funziona nel salvataggio "
                    "singolo, in Esporta come (⌘S), in Conversione in blocco e nei predefiniti Pro, tutto gratis.</p>"
                ),
            ],
        ],
        "film_feature": [
            "film-en.webp",
            "Pannello Stili pellicola di Flipic Lens: dieci miniature della foto attuale con cursori per Intensità, Grana e Halation",
            "Dai alle tue foto il colore della pellicola",
            (
                "<p>Premi <kbd>⇧F</kbd> per aprire il pannello Stili pellicola. Ogni anteprima mostra la foto corrente con quel "
                "look e si applica con un clic. Include dieci stili: un ritratto caldo, un caldo quotidiano, colore intenso da "
                "diapositiva, menta fresca, colore fine e vivace, un look notturno cinematografico, un grigio documentario "
                "sobrio e tre varianti in bianco e nero.</p>"
                "<p>Tre cursori regolano Intensità, Grana e Halation. Lo stile resta attivo mentre scorri la cartella, così "
                "vedi subito come funziona sull'intera serie. Tieni premuto <kbd>\\</kbd> per l'originale, premi <kbd>G</kbd> "
                "per attivare o disattivare lo stile e <kbd>,</kbd> / <kbd>.</kbd> per passare al precedente o al successivo.</p>"
                "<p>Cambia solo ciò che vedi: gli originali non vengono mai toccati. Per salvare il risultato, scegli Salva una "
                "copia…; dati della fotocamera, didascalia e posizione restano intatti. Esporta, Conversione formato in blocco "
                "e i predefiniti di esportazione applicano lo stile sull'intera selezione. Video, immagini animate e HDR restano invariati.</p>"
                "<p>Ritratto caldo e B/N classico sono gratuiti. Gli altri otto stili e l'importazione di LUT 3D .cube "
                "personalizzate fanno parte di Pro, e tutto è attivo durante la prova di 7 giorni.</p>"
            ),
        ],
        "wm_feature": [
            "wm-editor-en.webp",
            "Finestra Filigrane di esportazione di Flipic Lens: anteprima di una filigrana testuale ripetuta su un documento di esempio",
            "Filigrana sulle copie che esporti",
            (
                "<p>Devi inviare copia di un documento o dei provini a un cliente? Aggiungi una filigrana alla copia esportata: "
                "testo oppure una tua immagine (come un logo), ripetuta in diagonale o posizionata in uno dei nove punti, "
                "con dimensioni, opacità, colore e angolazione regolabili.</p>"
                "<p>Include tre modelli pronti: Solo per verifica, Provino e Firma. Il testo supporta la numerazione "
                "automatica <code>{index}</code> per i provini numerati dei clienti, e puoi inserire una riga al volo per una "
                "singola esportazione senza modificare il modello salvato.</p>"
                "<p>Sceglila in Esporta come (⌘S), in Conversione formato in blocco e, con Pro, nei predefiniti di esportazione, "
                "oppure vai direttamente su File › Esporta con filigrana…. Gli originali non vengono mai modificati e video o "
                "immagini animate vengono saltati. Una filigrana scoraggia l'uso improprio, ma non lo impedisce del tutto: "
                "non affidarti solo a quella per documenti sensibili.</p>"
            ),
        ],
        "more_title": "Altre funzioni",
        "more": [
            [
                "Seleziona e copia il testo in qualsiasi foto (gratis)",
                "Il testo nella foto viene riconosciuto all'apertura: trascina per selezionare, copiare o cercare, oppure clic destro › Copia tutto il testo dall'immagine. Per screenshot, documenti e tabelle, scarica il modello opzionale da ~13 MB in Impostazioni › Visualizzazione › Testo per una precisione ancora maggiore; le tabelle si incollano in Numbers o Excel mantenendo le celle. Tutto avviene sul tuo Mac senza caricare nulla.",
            ],
            [
                "Ordinamento rapido (⇅) + striscia inferiore a scorrimento libero",
                "Sia la barra superiore destra del Visualizzatore (e clic destro › Ordina per) sia le 5 viste del Banco di lavoro offrono il menu rapido ⇅ per ordinare Come nel Finder, per Nome, Data di scatto, Data di aggiunta, Dimensione o Valutazione. Scorri la striscia di miniature con rotella o trackpad senza cambiare la foto visualizzata (clic su una miniatura per aprirla o tasti laterali 3/4 del mouse per sfogliare).",
            ],
            [
                "Rileva e correggi le estensioni immagine errate (gratis)",
                "File PNG o WebP salvati come .jpg rompono le miniature del Finder e danno errore in Photoshop. Flipic Lens segnala la discrepanza all'apertura e in Informazioni foto; Strumenti › Correggi estensioni errate… analizza l'intera cartella in pochi millisecondi per rinominare senza perdite (sincronizzando .xmp/.MOV) o convertire in JPEG reale su sfondo bianco.",
            ],
            [
                "Accelerazione profonda per exFAT e dischi esterni",
                "Su dischi rigidi esterni, schede SD exFAT e cartelle di rete: letture sequenziali POSIX a blocchi ampi, coda I/O seriale per volume, lettura rapida dei primi 4 MB del RAW per l'anteprima incorporata, zero query su tag Finder o file AppleDouble, più una cache locale da 500 MB sull'SSD del Mac (regolabile o svuotabile in Impostazioni › Visualizzazione › Dischi esterni).",
            ],
            [
                "Mappa posizione allineata in Cina",
                "Premi I e le foto con GPS mostrano il luogo di scatto. Gli scatti effettuati nella Cina continentale convertono automaticamente le coordinate nel sistema locale evitando errori di centinaia di metri; Hong Kong, Macao, Taiwan e il resto del mondo non richiedono conversione. La mappa si carica solo su richiesta.",
            ],
            [
                "4 foto nel Visualizzatore, 2–9 nel Banco di lavoro ed esportazione in blocco",
                "Premi ⇧C nel Visualizzatore per confrontare 4 scatti di una raffica affiancati con zoom e panning sincronizzati; il Banco di lavoro Pro permette di scegliere da 2 a 9 foto in una griglia adattiva sincronizzata con la scheda Informazioni foto sulla destra. Entrambi supportano ⌘A Seleziona tutto insieme a Esporta come (⌘S), Ridimensiona, Filigrana e Predefiniti in blocco.",
            ],
            [
                "Apri nel tuo editor",
                "⌘E apre la foto corrente in Photoshop, Lightroom o Capture One — oppure il relativo file RAW se ne esiste uno con lo stesso nome.",
            ],
            [
                "RAW e JPG come una sola foto (Pro)",
                "Se scatti in RAW + JPG, entrambi i file con lo stesso nome vengono mostrati come un'unica foto; premi V per passare dall'uno all'altro. Valutazioni, selezioni ed eliminazioni si applicano una sola volta alla coppia.",
            ],
            [
                "Filtra per lista di nomi del cliente (Pro)",
                "Incolla l'elenco disordinato di nomi file o numeri finali ricevuto dal cliente via chat o email (Foto › Filtra per lista di nomi…) per abbinare i file tra estensioni (.JPG → .ARW) e coppie RAW+JPG, quindi filtrare, contrassegnare o esportare gli originali.",
            ],
            [
                "Importa LUT 3D .cube personalizzate (Pro)",
                "Importa file LUT 3D .cube da 17/33/64/65 punti di Sony, Fujifilm, DaVinci Resolve o Adobe direttamente in Stili pellicola (⇧F), con anteprime dal vivo, cursore Intensità, esportazione e supporto nei predefiniti.",
            ],
            [
                "Prima e dopo (Pro)",
                "Sovrapponi un'esportazione modificata al suo originale: tieni premuto \\ per vedere l'originale e rilascia per l'immagine modificata.",
            ],
            [
                "Ordina in cartelle per valutazione (Pro)",
                "A selezione completata, suddividi l'intera cartella in sottocartelle per numero di stelle in un solo passaggio, oppure invia le foto alle cartelle preferite con ⌥1–⌥9.",
            ],
            [
                "Sempre in primo piano e condivisione",
                "Fai clic sulla puntina in alto a destra per mantenere la finestra sopra le altre app, ideale come riferimento mentre modifichi. Il pulsante Condividi invia la foto con AirDrop, Messaggi o Mail.",
            ],
            [
                "Presentazione",
                "Ogni foto resta visibile da 1 a 10 secondi e puoi regolare la durata della dissolvenza. Fai clic per mettere in pausa; in pausa puoi scorrere e valutare.",
            ],
            [
                "Converti HEIC in JPG in blocco",
                "Converti un'intera cartella in JPEG, PNG o HEIC. Scegli dove salvare i file: nessun file esistente viene sovrascritto, gli originali restano intatti e puoi annullare in qualsiasi momento.",
            ],
            [
                "Rotazione 90° senza perdite su coppie JPG + RAW, ritaglio e raddrizzamento",
                "Le rotazioni di 90° aggiornano solo il tag di orientamento in JPEG, HEIC e 20 formati RAW (incluso Canon .CR3) senza ricodifica. Se c'è una coppia JPG/HEIC + RAW, salvare la rotazione di 90° sincronizza entrambi i file. ⇧R ritaglia e raddrizza (i ritagli dei RAW vengono salvati come JPEG senza modificare il RAW).",
            ],
            [
                "Didascalie salvate nel file",
                "Premi I per leggere titolo e didascalia (IPTC) in cima al pannello informazioni, sopra autore, credito, copyright, luogo e parole chiave. Il testo è selezionabile e copiabile. ⇧I alterna tra Base e Tutto. Flipic Lens legge questi dati senza modificarli.",
            ],
            [
                "Traduci una didascalia",
                "Quando una didascalia è in un'altra lingua, sotto di essa compare il pulsante Traduci che mostra la traduzione inline. Usa la traduzione integrata di macOS sul tuo Mac e richiede macOS 15 o successivo.",
            ],
            [
                "Rinomina in blocco con modelli EXIF e file compagni video",
                "Rinomina le cartelle con le variabili {date}, {time}, {camera}, {focal}, {name} e {seq}, 5 predefiniti e anteprima dal vivo (i prefissi semplici continuano a numerarsi da soli), sincronizzando .xmp/.MOV e file accessori DJI (.LRF/.SRT), GoPro (.LRV/.THM) e Sony (.XML) quando elimini, sposti, copi o rinomini. Esporta mostra prima la dimensione stimata.",
            ],
            [
                "Limite dimensione, rimozione GPS e numeri di serie in esportazione",
                "Esporta come (⌘S) e Conversione in blocco possono limitare il lato lungo in pixel, puntare a un peso massimo in MB e convertire in sRGB. I dati di scatto restano di default, mentre GPS e numeri di serie di fotocamera e obiettivo possono essere rimossi separatamente.",
            ],
            [
                "Etichette colore (XMP + Finder)",
                "Premi 6, 7, 8 o 9 per rosso, giallo, verde o blu; premi di nuovo per rimuovere. Scrive sia i tag del Finder sia xmp:Label standard così anche Lightroom e Capture One li leggono.",
            ],
            [
                "Menu contestuale sulle miniature",
                "Seleziona una o più foto nella striscia di miniature e fai clic destro per aprirle nel tuo editor; se ne hai impostato uno, la prima voce mostra nome e conteggio. Apri con consente di scegliere un'altra app al volo, e puoi valutare, etichettare, contrassegnare, copiare, condividere o spostare nel Cestino.",
            ],
            [
                "Il ritaglio ricorda le proporzioni",
                "Il ritaglio successivo parte dall'ultimo rapporto usato: un 3:2 su una foto orizzontale passa automaticamente a 2:3 su una verticale.",
            ],
            [
                "Predefiniti di esportazione (Pro)",
                "Salva le tue impostazioni di consegna abituali ed esporta lotti in un solo passaggio: formato, qualità, limiti di dimensione, destinazione, modello nome, stile pellicola/LUT, filigrana e cornice EXIF restano memorizzati. Scorciatoie da ⌥⌘1 a ⌥⌘9.",
            ],
            [
                "Lingue",
                "Interfaccia tradotta in più lingue, che segue automaticamente la lingua del sistema.",
            ],
        ],
        "vs_title": "Cosa cambia rispetto ad Anteprima",
        "vs_head": ["", "Anteprima", "Flipic Lens"],
        "vs": [
            ["Foto successiva dopo averne aperta una", "Tornare nel Finder e selezionare tutto", "Basta premere ← →"],
            ["Zoom al 100 % sul puntatore", "Nessun tasto dedicato", "Premi 0"],
            ["Stelle lette da Lightroom", "No", "Premi 1–5"],
            ["Rileva raffiche, occhi chiusi, sfocature", "No", "Modalità pulizia"],
            ["Coppie RAW e JPG gestite insieme", "No", "Elimina, ruota 90° e pulizia"],
            ["Conversione HEIC in JPG in blocco", "Solo esportando passo dopo passo", "Tutta la cartella insieme"],
        ],
        "keys_title": "Scorciatoie da tastiera",
        "keys": [
            ["← →", "Foto precedente / successiva"],
            ["Spazio", "Adatta la finestra alla foto"],
            ["0", "Zoom al 100 % sul puntatore; tieni premuto per controllare"],
            ["I / ⇧I", "Informazioni foto (Base / Tutto)"],
            ["H / J / K / A", "Istogramma / ritaglio / peaking / punto AF"],
            ["⇧R / ⇧B", "Ritaglia e raddrizza / cornice con dati EXIF"],
            ["1–5", "Valuta da 1 a 5 stelle; premi di nuovo per togliere"],
            ["6–9", "Etichette rosso, giallo, verde e blu (XMP + Finder)"],
            ["C / ⇧C", "Confronta 2 o 4 foto affiancate"],
            ["⌘E", "Modifica nel tuo editor foto"],
            ["⇧⌘K", "Modalità pulizia"],
            ["⇧F", "Stili pellicola e LUT .cube"],
            ["⌘⌫", "Sposta nel Cestino"],
            ["⌘,", "Impostazioni; personalizza ogni scorciatoia"],
        ],
        "guides_title": "Guide",
        "faq": [
            [
                "Flipic Lens è gratuito?",
                'Sì. Visualizzazione, stelle, selezioni, filtri, esportazione, Modalità pulizia e due stili pellicola sono gratuiti, senza pubblicità né account, con codice MIT su GitHub. Esiste un upgrade opzionale a <a href="/it/pro/">Pro</a>, pagamento unico ($12.99), con 7 giorni di prova inclusi in ogni download. Aggiunge strumenti batch, gli altri otto stili pellicola e funzioni avanzate; alla maggior parte delle persone non serve.',
            ],
            [
                "Flipic Lens è la stessa app di Flipic sull'App Store?",
                "No. Flipic Lens si chiamava in precedenza Flipic (e prima ancora PixDeck) ed è un'app Mac per sfogliare e selezionare foto. «Flipic: Photo Organizer» sull'App Store è un'app iPhone di un altro sviluppatore. Abbiamo cambiato nome in Flipic Lens a novembre 2026 per evitare confusione; link di download, licenze e impostazioni restano invariati.",
            ],
            [
                "Flipic Lens è sul Mac App Store?",
                (
                    f'Sì. Cerca Flipic Lens sul <a href="https://apps.apple.com/app/id6829623097">Mac App Store</a>{store_former}; '
                    "il download è gratuito (non disponibile nella Cina continentale). Le nuove installazioni includono un'anteprima "
                    "gratuita di Pro per 7 giorni senza pagamento, con ritorno automatico alla versione gratuita permanente all'ottavo "
                    "giorno; Pro è acquistabile con piano mensile, annuale o acquisto unico gestito da Apple. È separato dalla versione web: "
                    "una chiave di flipic.app non funziona sull'edizione App Store e viceversa."
                ),
            ],
            [
                "Il download è sicuro?",
                "È firmato con Developer ID e notarizzato da Apple; macOS lo verifica all'installazione. Flipic Lens non richiede account e mantiene tutte le foto localmente sul tuo Mac.",
            ],
            [
                "Può sostituire Lightroom per selezionare le foto?",
                "Per la scrematura e la selezione (culling), sì; per lo sviluppo e la post-produzione, no. Scorri la cartella, verifica il fuoco, valuta, contrassegna ed elimina gli scarti in Flipic Lens, e Lightroom o Capture One leggeranno subito le stelle. Continua a sviluppare nel tuo editor preferito: ⌘E apre la foto direttamente lì.",
            ],
            [
                "Posso leggere la didascalia o i dati IPTC salvati in un'immagine?",
                'Sì. Premi I e vedrai il titolo (IPTC Headline) e la didascalia (IPTC Description) in cima al pannello informazioni, seguiti da autore, credito, copyright, luogo e parole chiave. Il testo si può selezionare e copiare, i link sono cliccabili e ⇧I alterna tra Base e Tutto. Se la didascalia è in un\'altra lingua, il pulsante Traduci mostra la traduzione sotto usando il motore integrato di macOS sul tuo Mac (richiede macOS 15 o successivo). Per i dettagli sui metadati, leggi <a href="/it/guides/view-exif-data-photo-info-mac/">come vedere dati EXIF e info foto su Mac</a>.',
            ],
            [
                "Perché la posizione di una foto risulta spostata di qualche centinaio di metri?",
                "Nella Cina continentale le mappe usano un sistema di coordinate diverso dal GPS standard salvato dalle fotocamere, quindi un segnaposto diretto risulterebbe spostato di centinaia di metri. Flipic Lens converte automaticamente quelle coordinate prima di posizionare il pin e nell'apertura di Mappe. Le coordinate testuali restano i valori originali del file.",
            ],
            [
                "Come passo all'immagine successiva su Mac?",
                'Fai doppio clic su qualsiasi foto con Flipic Lens e premi la freccia destra per la successiva o la sinistra per la precedente, scorrendo tutta la cartella. Vedi anche la guida su <a href="/it/guides/mac-preview-next-image/">Anteprima Mac e freccia successiva</a>.',
            ],
            [
                "Come lo imposto come visualizzatore predefinito?",
                "Apri Impostazioni (⌘,) e fai clic su Usa come visualizzatore predefinito in Generali: i formati immagine più comuni e i RAW di fotocamera vengono associati in un clic.",
            ],
            [
                "Posso vedere molte foto insieme in una griglia?",
                "La versione gratuita include la striscia inferiore a scorrimento libero, istogramma nel visualizzatore (H), avviso di ritaglio (J), focus peaking (K), punto AF (A) e ordinamento rapido (⇅). Pro aggiunge il Banco di lavoro (⌥⌘B): un progetto per servizio con barra laterale richiudibile (⌃⌘S), contatori stelle in tempo reale, cinque viste — inclusa Striscia diapositive (T) e multiconfronto da 2 a 9 foto — e scheda laterale Informazioni foto in un'unica schermata (I), con 7 giorni di prova in ogni download.",
            ],
            [
                "È veloce con le foto su un disco esterno?",
                "Sì. Per dischi esterni, schede SD e unità di rete, Flipic Lens salva anteprime a schermo e miniature sull'SSD interno del Mac (fino a 500 MB con pulizia LRU automatica; configurabile in Impostazioni › Visualizzazione › Dischi esterni), legge solo i primi 4 MB di ogni RAW per l'anteprima incorporata e passa a I/O sequenziale a canale singolo sui dischi lenti. Riaprendo o ricollegando l'unità sfogli quasi a velocità locale, mentre lo zoom al 100 % legge sempre il file originale.",
            ],
            [
                "Quali formati supporta?",
                "JPEG, PNG, HEIC, WebP, GIF animate, TIFF, AVIF, JPEG XL (macOS 14 o successivo), PSD e file RAW di fotocamere Sony, Canon, Nikon, Fujifilm e altri marchi.",
            ],
            [
                "Funziona su Mac Intel?",
                "Sì. Flipic Lens è un'app universale per Apple Silicon e Intel e richiede macOS 12 o successivo.",
            ],
        ],
        "wm_faq": [
            [
                "Posso aggiungere una filigrana alle foto esportate?",
                "Sì, ed è gratis. Scegli una filigrana in Esporta come (⌘S) o Conversione formato in blocco, oppure usa File › Esporta con filigrana…. Può essere testo o immagine, ripetuta o in una delle nove posizioni, con dimensioni, opacità, colore e angolo regolabili. Gli originali restano invariati e video o animazioni vengono saltati.",
            ],
        ],
        "end": "Scarica Flipic Lens",
    }

    HOME_PRO = (
        "Basta la versione gratuita?",
        (
            "Sì. Tutto ciò che vedi sopra — visualizzazione, livelli di ispezione tecnica, valutazioni, cornici EXIF e strumenti "
            "batch — è gratuito e lo resterà. Se selezioni spesso centinaia o migliaia di foto per servizio, dai un'occhiata a Pro: "
            "aggiunge il Banco di lavoro a 5 viste (con confronto da 2 a 9 foto e scheda Informazioni foto agganciata), zoom sugli occhi, "
            "filtro per lista nomi cliente, LUT 3D .cube personalizzate, gli altri otto stili pellicola e predefiniti di esportazione "
            "con un pagamento unico."
        ),
        "/it/pro/",
        "Scopri cosa aggiunge Pro",
    )

    WAITLIST = {
        "h": "Vuoi una versione per Windows?",
        "p": (
            "Al momento Flipic Lens esiste solo per Mac. Non c'è ancora una versione Windows e non possiamo prometterla. "
            "Se ti interesserebbe, lascia la tua email. Se la chiedono abbastanza persone, la realizzeremo e ti invieremo una "
            "sola email quando sarà pronta. Non useremo il tuo indirizzo per nient'altro."
        ),
        "label": "Indirizzo email",
        "ph": "La tua email",
        "btn": "Avvisami",
        "link": "Usi Windows?",
        "sending": "Invio in corso",
        "ok": "Registrato. Ti faremo sapere se verrà realizzata.",
        "invalid": "Questo indirizzo email non sembra valido. Controllalo e riprova.",
        "error": "Invio non riuscito. Riprova tra poco.",
        "busy": "Troppe iscrizioni oggi. Riprova domani.",
        "nojs": "Per inviare il modulo devi attivare JavaScript.",
    }

    VOICES = {"title": "", "note": "", "items": []}

    PRO = {
        "path": "/it/pro/",
        "title": "Flipic Lens Pro: strumenti batch per selezione intensiva",
        "desc": (
            "La versione gratis basta alla maggior parte degli utenti. Pro aggiunge Banco di lavoro, zoom sugli occhi, "
            "ricerca visiva o testuale e prima/dopo. Pagamento unico e prova di 7 giorni."
        ),
        "eyebrow": "Per fotografi che selezionano grandi volumi",
        "h1": "Flipic Lens Pro",
        "lede": (
            "Un set di strumenti aggiuntivi per chi esamina centinaia o migliaia di scatti a ogni servizio. "
            "Pagamento unico, con 7 giorni di prova inclusi in ogni download."
        ),
        "try": "Scarica e prova per 7 giorni",
        "hero_alt": (
            "Banco di lavoro di Flipic Lens Pro: barra laterale richiudibile dei progetti a sinistra, vista Striscia diapositive "
            "con contatori stelle in tempo reale e ordinamento rapido ⇅ al centro, e scheda Informazioni foto a destra con "
            "istogramma RGB, EXIF di fotocamera/obiettivo e mappa"
        ),
        "honest_title": "Prima di tutto: alla maggior parte basta la versione gratuita",
        "honest": [
            "Visualizzazione, anteprime RAW rapide, istogramma/focus peaking/punto AF, cornici EXIF, valutazioni, selezioni, filtro per stelle, esportazione in cartella, confronto affiancato e Modalità pulizia sono gratuiti, open source e resteranno tali.",
            "Pro è pensato per chi scorre regolarmente centinaia o migliaia di foto per volta. Se guardi le foto e ne scegli qualcuna di tanto in tanto, non ti serve davvero. Le vendite di Pro finanziano lo sviluppo continuo di Flipic Lens, mentre la versione gratuita continua a ricevere aggiornamenti.",
        ],
        "skip_title": "Non ti serve Pro se",
        "skip": [
            "vuoi solo fare doppio clic su una foto e scorrere l'intera cartella con le frecce",
            "valuti o contrassegni qualche foto ogni tanto e la esporti in una cartella",
            "ripulisci foto duplicate o sfocate del telefono",
        ],
        "workbench": {
            "h": "Banco di lavoro: 5 viste e scheda Informazioni in una schermata",
            "body": [
                "Una finestra dedicata per organizzare i servizi (Finestra › Banco di lavoro o <kbd>⌥⌘B</kbd>). Ogni cartella a sinistra è un progetto che puoi fissare, raggruppare, etichettare per colore e segnare come Da selezionare, In selezione o Consegnato; richiudi la barra laterale quando vuoi con <kbd>⌃⌘S</kbd>.",
                "Passa tra cinque viste: Griglia, Griglia + anteprima, Striscia diapositive (<kbd>T</kbd>, con scorrimento orizzontale libero tramite rotella e trackpad), Singola e Confronto da 2 a 9 foto. I contatori in tempo reale per stella (★1–★5) filtrano i punteggi esatti con un clic, <kbd>⇅</kbd> cambia l'ordine all'istante e <kbd>ⓘ</kbd> o <kbd>I</kbd> aggancia la scheda completa Informazioni foto a destra (istogramma RGB, EXIF fotocamera e obiettivo, IPTC con traduzione e mappa in una sola schermata). Supporta <kbd>⌘A</kbd> Seleziona tutto ed Esporta come (<kbd>⌘S</kbd>), Ridimensiona, Filigrana e Predefiniti in blocco.",
                "Filtra per Selezionate, Occhi chiusi, Sfocate o Raffiche con un clic: Occhi chiusi isola ogni foto con battito di palpebre e riquadra il volto rilevato.",
            ],
            "img": "pro-closed-eyes-en.webp",
            "alt": "Banco di lavoro filtrato per Occhi chiusi: quattro foto visibili con ciascun volto con occhi chiusi riquadrato in arancione",
        },
        "compare": {
            "h": "Confronta da 2 a 9 foto affiancate",
            "body": (
                "Seleziona da 2 a 9 scatti di una raffica nel Banco di lavoro per confrontarli in una griglia adattiva senza "
                "spazio sprecato (con 5 foto: 3 sopra e 2 sotto a tutta larghezza). Ingrandisci, sposta l'inquadratura e premi "
                "<kbd>E</kbd> per andare agli occhi su tutti i pannelli sincronizzati, cambia il riquadro attivo con <kbd>Tab</kbd> "
                "o le frecce per valutare e contrassegnare, e osserva la scheda Informazioni foto e l'istogramma RGB aggiornarsi dal vivo."
            ),
            "img": "pro-compare-en.webp",
            "alt": "Banco di lavoro di Flipic Lens Pro che confronta cinque foto di Santorini affiancate (tre in alto e due a tutta larghezza in basso) con la scheda Informazioni foto sincronizzata sullo scatto attivo",
        },
        "eyes": {
            "h": "Zoom diretto sugli occhi",
            "body": (
                "Premi <kbd>E</kbd> per ingrandire direttamente lo spazio tra gli occhi del soggetto. Passando da uno scatto "
                "all'altro il punto resta invariato: perfetto per verificare la nitidezza lungo tutta la raffica."
            ),
            "shots": [
                ["pro-eyes-fit.webp", "Ritratto di una sposa adattato alla finestra", "Foto intera"],
                ["pro-eyes-zoom.webp", "Dopo aver premuto E, zoom diretto sugli occhi della sposa", "Dopo aver premuto E"],
            ],
        },
        "search": {
            "h": "Cerca le foto per ciò che contengono",
            "body": [
                "Premi <kbd>⌘F</kbd> e digita «cat», «beach» o «night» per trovare le foto corrispondenti nella cartella. La striscia di miniature mostra solo i risultati.",
                "Dopo un download unico da 141 MB nelle Impostazioni puoi cercare anche razze specifiche o frasi intere. Il riconoscimento gira localmente sul tuo Mac e nessuna foto viene caricata.",
            ],
            "img": "pro-search-en.webp",
            "alt": "Ricerca di cat in una cartella con gatti, cani e cibo; nella striscia restano solo le foto di gatti",
        },
        "text": {
            "h": "Cerca le foto per il testo presente",
            "body": [
                "Cerca «invoice», «meeting notes» o «WiFi password» e le foto che contengono quelle parole compaiono per prime. Trova menu, cartelli e ricevute fotografate senza sfogliare tutta la cartella.",
            ],
            "img": "pro-text-en.webp",
            "alt": "La ricerca di invoice mostra una foto di una fattura stampata",
        },
        "ba": {
            "h": "Prima e dopo",
            "body": (
                "L'originale e la versione modificata vengono sovrapposti con precisione. Tieni premuto <kbd>\\</kbd> per vedere "
                "l'originale e rilascia per l'immagine modificata. Puoi anche trascinare la tendina divisoria o regolare l'opacità. "
                "Flipic Lens abbina i file per nome — come IMG_1234.RAF e IMG_1234-Edit.jpg — oppure cerca un omonimo nella cartella di esportazione."
            ),
            "img": "pro-before-after-en.webp",
            "alt": "Vista divisa prima e dopo: originale a sinistra e versione più luminosa e fredda a destra",
        },
        "film": {
            "h": "Tutti e dieci gli stili pellicola + LUT 3D .cube personalizzate",
            "body": [
                "Dei dieci stili inclusi in Stili pellicola, Ritratto caldo e B/N classico sono gratuiti. Gli altri otto sono Pro: Caldo quotidiano, Diapositiva intensa, Menta fresca, Colore fine, Notte da cinema, Grigio documentario, B/N morbido e B/N a grana grossa. Pro importa anche le tue LUT 3D <code>.cube</code> (da 17/33/64/65 punti di Sony, Fujifilm, DaVinci Resolve o Adobe; le griglie superiori a 64 vengono ricampionate in automatico). Tutto è attivo durante i 7 giorni di prova.",
                "Premi <kbd>⇧F</kbd> per aprire il pannello. Puoi regolare Intensità, Grana e Halation, lo stile resta attivo scorrendo le foto e gli originali non vengono mai toccati. Salva una copia, Esporta come (⌘S), Conversione in blocco e i predefiniti supportano sia gli stili integrati sia le LUT .cube importate.",
            ],
            "img": "film-en.webp",
            "alt": "Pannello Stili pellicola: dieci miniature della foto corrente sopra i cursori Intensità, Grana e Halation",
        },
        "small_title": "E in più",
        "small": [
            [
                "Filtra per lista di nomi del cliente",
                "Incolla l'elenco disordinato ricevuto dal cliente via chat o email (Foto › Filtra per lista di nomi…) per abbinare i file tra estensioni (.JPG → .ARW/RAW) e coppie RAW+JPG, quindi filtrare, contrassegnare o esportare gli originali.",
            ],
            [
                "Predefiniti di esportazione",
                "Salva le tue impostazioni abituali ed esporta un lotto in un clic; scorciatoie da ⌥⌘1 a ⌥⌘9. Oltre a formato, qualità, limiti di dimensione e modello nome, ogni predefinito memorizza stile pellicola/LUT e cornice EXIF{wm}.",
            ],
            [
                "Mostra JPG e RAW come una sola foto",
                "Se la fotocamera salva JPG e RAW insieme, ogni coppia appare come un'unica foto senza raddoppiare il conteggio. Premi V per alternare tra i due. Valutazione, selezione, esportazione ed eliminazione valgono per la coppia.",
            ],
            [
                "Ordina in cartelle per valutazione",
                "Dopo la valutazione, copia o sposta le foto in sottocartelle come «5 stelle» e «4 stelle» in un solo comando.",
            ],
            [
                "Cartelle preferite",
                "Imposta fino a nove cartelle e premi da ⌥1 a ⌥9 mentre sfogli per copiare o spostare subito la foto corrente lì dentro.",
            ],
            [
                "Elimina le foto non scelte",
                "Dopo aver valutato o contrassegnato, manda tutte le altre nel Cestino in un colpo solo, con annullamento immediato.",
            ],
            [
                "Apri più foto nel tuo editor",
                "Apri in blocco in Lightroom, Photoshop o Capture One tutte le foto filtrate, usando il file RAW quando presente.",
            ],
            [
                "File con lo stesso nome",
                "Scegli quali file omonimi seguono ogni foto durante copia, spostamento o eliminazione — come sidecar xmp, dop e pp3 oppure JPG e RAW.",
            ],
        ],
        "buy": "Acquista Pro",
        "price_note": (
            "Pagamento unico con aggiornamenti futuri inclusi. Ricevi subito la chiave al termine del pagamento. Nessun account. "
            "La chiave è per uso personale su un massimo di 2 tuoi Mac."
        ),
        "trial": "Ogni download include 7 giorni di prova; alla scadenza, le funzioni gratuite continuano a funzionare per sempre.",
        "free_title": "Gratis e Pro",
        "free_head": ["Funzione", "Gratis", "Pro"],
        "free_rows": [
            ["Visualizzazione, RAW istantanei, cache SSD per dischi esterni, HDR e presentazione", "Sì", "Sì"],
            ["Istogramma (H), ritaglio (J), focus peaking (K) e punto AF (A)", "Sì", "Sì"],
            ["Stelle, etichette colore (XMP + Finder), selezioni e filtri", "Sì", "Sì"],
            ["Esporta in cartella, cornice EXIF, confronto affiancato e Modalità pulizia", "Sì", "Sì"],
            ["Conversione in blocco, rinomina EXIF, filigrane e rimozione numeri di serie", "Sì", "Sì"],
            ["Banco di lavoro (5 viste, confronto 2–9 foto, scheda Informazioni)", "", "Sì"],
            ["Zoom sugli occhi", "", "Sì"],
            ["Ricerca foto per contenuto o testo", "", "Sì"],
            ["Filtro per lista nomi del cliente", "", "Sì"],
            ["Prima e dopo", "", "Sì"],
            ["Unisci JPG e RAW", "", "Sì"],
            ["Ordina in cartelle per valutazione", "", "Sì"],
            ["Cartelle preferite ⌥1–⌥9", "", "Sì"],
            ["Elimina le foto non scelte", "", "Sì"],
            ["Invia un lotto all'editor", "", "Sì"],
            ["File collegati personalizzati", "", "Sì"],
            ["Stili pellicola: Ritratto caldo e B/N classico", "Sì", "Sì"],
            ["Stili pellicola: gli altri otto + LUT 3D .cube personalizzate", "", "Sì"],
            ["Predefiniti di esportazione", "", "Sì"],
        ],
        "faq": [
            [
                "Come si attiva?",
                "La pagina di conferma del pagamento mostra la tua chiave e il pulsante Attiva in Flipic Lens. Puoi anche copiarla e incollarla in Flipic Lens › Impostazioni › Pro.",
            ],
            [
                "Serve una connessione Internet?",
                "La prima attivazione si collega una volta per associare la chiave a questo Mac, inviando solo hash del numero d'ordine e dell'ID dispositivo. Poi funziona offline con controlli periodici; se resta offline molto a lungo (60 giorni), basta riconnettersi una volta.",
            ],
            [
                "Su quanti Mac posso usarlo?",
                "Ogni chiave è per uso personale dell'acquirente e può essere attivata su fino a 2 tuoi Mac. Quando cambi Mac, disattivala sul vecchio in Impostazioni › Pro per liberare lo slot. Se il vecchio Mac è guasto, scrivici da Informazioni su › Invia feedback nell'app.",
            ],
            [
                "Ho perso la mia chiave",
                'Usa <a href="https://pay.flipic.app/recover?lang=en">Recupera chiave</a> con l\'email del pagamento e le ultime quattro cifre della carta.',
            ],
            [
                "Ho scaricato Flipic Lens dal Mac App Store. Posso usare una chiave comprata qui?",
                'No. Nella <a href="https://apps.apple.com/app/id6829623097">versione Mac App Store</a> Pro si acquista tramite Apple dentro l\'app (mensile, annuale o acquisto unico) ed è separato dalle chiavi di flipic.app. Per usare una chiave, scarica l\'app da questo sito.',
            ],
            [
                "Flipic Lens è ancora open source?",
                "Sì. Il visualizzatore principale e le funzioni di selezione restano open source (licenza MIT). Il codice di Pro non è nel repository pubblico.",
            ],
        ],
    }

    GUIDES_HUB = {
        "title": "Guide foto per Mac: EXIF, collage, stampa e frecce",
        "desc": (
            "Guide pratiche per usare al meglio le foto su Mac: scorrere con le frecce, leggere i dati EXIF, "
            "creare collage, stampare più foto su un foglio e scegliere viewer open source."
        ),
        "h1": "Guide per foto su Mac",
        "lede": (
            "Procedure chiare e confronti concreti per chi lavora ogni giorno con le foto su Mac: "
            "da Anteprima e i tasti freccia fino a dati EXIF, collage, provini di stampa e visualizzatori open source."
        ),
        "categories": [
            (
                "Visualizzazione e metadati",
                [
                    "mac-preview-next-image",
                    "mac-photo-viewer-like-windows",
                    "view-raw-files-mac",
                    "view-exif-data-photo-info-mac",
                    "copy-text-from-image-mac-offline",
                    "open-source-image-viewers-mac",
                ],
            ),
            (
                "Collage, esportazione e stampa",
                [
                    "batch-convert-heic-to-jpg-mac",
                    "fix-wrong-image-extension-mac",
                    "mac-photo-collage-maker-grid-freeform",
                    "combine-photos-side-by-side-vertical-mac",
                    "batch-resize-compress-images-mac",
                    "print-multiple-photos-one-page-contact-sheet-mac",
                ],
            ),
        ],
    }

    GUIDES = [
        {
            "path": "/it/guides/mac-preview-next-image/",
            "title": "Anteprima Mac: foto successiva con frecce",
            "short": "Anteprima Mac: foto successiva",
            "desc": (
                "Perché Anteprima su Mac non passa alla foto successiva con le frecce e come sfogliare subito "
                "l'intera cartella con Quick Look o Flipic Lens."
            ),
            "summary": "Scorrere un'intera cartella di foto su Mac con i tasti freccia",
            "body": (
                "<p>Se provieni da Windows, è una delle prime sorprese su macOS: fai doppio clic su una foto nel Finder, "
                "si apre <strong>Anteprima</strong>, premi la freccia destra <code>→</code> e non succede nulla. "
                "Non è un errore del tuo Mac: Anteprima mostra solo i file che le hai passato in quel momento, non "
                "l'intera cartella.</p>\n"
                "<h2>Perché Anteprima non scorre la cartella</h2>\n"
                "<p>Quando fai doppio clic su una singola immagine, il Finder invia ad Anteprima un unico documento. "
                "Finché non le consegni più file insieme, Anteprima non sa nemmeno che esistano altre foto nella stessa cartella. "
                "Funziona bene per aprire un PDF o annotare due screenshot, ma è scomoda per sfogliare un album o una scheda SD.</p>\n"
                "<h2>Tre modi per vedere la foto successiva su Mac</h2>\n"
                "<h3>1. Anteprima: seleziona prima tutti i file</h3>\n"
                "<p>Nel Finder premi <code>⌘A</code> per selezionare tutte le foto della cartella, poi <code>⌘O</code> "
                "(oppure fai clic destro › Apri) per aprirle insieme in una finestra di Anteprima. Solo così funzionano le "
                "frecce su e giù. Lo svantaggio è che dovrai ripeterlo per ogni cartella e con molte foto o file RAW l'avvio rallenta.</p>\n"
                "<h3>2. Quick Look (Spazio nel Finder)</h3>\n"
                "<p>Seleziona la prima immagine nel Finder e premi <code>Spazio</code>. Poi usa i tasti freccia per passare "
                "da un file all'altro. È rapido e integrato in macOS, ma non offre zoom al 100 % su un tasto, istogramma, "
                "stelle per Lightroom né una striscia di miniature comoda per selezionare gli scatti migliori.</p>\n"
                "<h3>3. Usa un visualizzatore a cartella come Flipic Lens</h3>\n"
                '<p><a href="/it/">Flipic Lens</a> è gratuito e open source (licenza MIT). Fai doppio clic su una sola foto e '
                "premi <kbd>←</kbd> / <kbd>→</kbd> per scorrere tutta la cartella senza importazioni né cataloghi. "
                "Legge oltre 46 formati (JPG, PNG, HEIC, WebP, AVIF, PSD e più di 20 RAW) e mette in cache sull'SSD interno "
                "le anteprime provenienti da dischi esterni o schede SD.</p>\n"
                f'<figure><img class="shot" src="{SHOTS}filmstrip.webp" alt="Striscia di miniature in basso e scorrimento con tasti freccia in Flipic Lens" width="1440" height="900" loading="lazy" decoding="async"><figcaption>Con Flipic Lens apri una foto e usi subito le frecce sull\'intera cartella.</figcaption></figure>\n'
                "<h2>Come impostare Flipic Lens come predefinito</h2>\n"
                "<ol>\n"
                "<li>Scarica e apri Flipic Lens sul tuo Mac.</li>\n"
                "<li>Premi <kbd>⌘,</kbd> per aprire le <strong>Impostazioni</strong>.</li>\n"
                "<li>Nella scheda <strong>Generali</strong>, fai clic su <strong>Usa come visualizzatore predefinito</strong>.</li>\n"
                "</ol>\n"
                "<p>Da quel momento il doppio clic su un'immagine nel Finder aprirà la foto e ti permetterà di scorrere l'intera cartella "
                "con le frecce. Vuoi vedere anche i dati di scatto? Premi <kbd>I</kbd> o leggi la guida su "
                '<a href="/it/guides/view-exif-data-photo-info-mac/">come vedere i dati EXIF su Mac</a>. '
                'Per altre alternative libere, consulta <a href="/it/guides/open-source-image-viewers-mac/">i visualizzatori di immagini open source per Mac</a>.</p>'
            ),
            "howto": {
                "name": "Come passare alla foto successiva su Mac con i tasti freccia",
                "steps": [
                    "Installa e apri Flipic Lens su macOS 12 o successivo.",
                    "Apri Impostazioni (⌘,) › Generali e scegli Usa come visualizzatore predefinito.",
                    "Fai doppio clic su qualsiasi foto nel Finder e premi ← o → per scorrere l'intera cartella.",
                ],
            },
            "faq": [
                [
                    "Perché le frecce non funzionano in Anteprima su Mac?",
                    "Perché quando fai doppio clic su una singola foto, il Finder passa ad Anteprima solo quel file. Devi prima selezionare tutte le immagini con ⌘A e aprirle insieme, oppure usare Quick Look o un visualizzatore a cartella come Flipic Lens.",
                ],
                [
                    "Come si cambia la foto successiva in Quick Look?",
                    "Premi Spazio su un'immagine nel Finder e usa le frecce sulla tastiera per spostarti tra i file vicini. Quick Look non offre però zoom al 100 % su un tasto, stelle XMP o ispezione tecnica.",
                ],
                [
                    "Flipic Lens sostituisce anche per i file PDF?",
                    "No. Flipic Lens è pensato per le foto e i formati immagine (inclusi RAW e PSD). I PDF continuano ad aprirsi in Anteprima.",
                ],
            ],
            "title_suffix": False,
            "updated": UPDATED,
            "published": UPDATED,
        },
        {
            "path": "/it/guides/view-exif-data-photo-info-mac/",
            "title": "Dati EXIF e metadati su Mac: vedere e rimuovere GPS",
            "short": "Dati EXIF e metadati su Mac",
            "desc": (
                "Visualizzatore EXIF gratuito offline per Mac: leggi fotocamera, obiettivo, ISO, GPS e IPTC "
                "con I, scatti con ⌘I e rimuovi il GPS all'esportazione."
            ),
            "summary": "Leggere metadati EXIF, GPS, contatore scatti e rimuovere dati sensibili su Mac",
            "body": (
                "<p>Vuoi controllare con che obiettivo è stata scattata una foto, qual era l'ISO, se l'immagine contiene "
                "coordinate GPS o una didascalia IPTC? Su Mac puoi farlo con gli strumenti integrati, ma ogni metodo mostra "
                "un livello di dettaglio diverso. Ecco come leggere i dati EXIF in modo rapido e completo.</p>\n"
                "<h2>Confronto tra Finder, Anteprima e Flipic Lens</h2>\n"
                "<table><thead><tr><th>Funzione</th><th>Finder (⌘I)</th><th>Anteprima (⌘I)</th><th>Flipic Lens (I)</th></tr></thead><tbody>\n"
                "<tr><td>Fotocamera, obiettivo, tempo, f/, ISO</td><td>Base (a volte incompleto)</td><td>Sì, nella scheda EXIF</td><td>Sì, subito in un pannello laterale</td></tr>\n"
                "<tr><td>Istogramma RGB e info colore in diretta</td><td>No</td><td>No</td><td>Sì, nel pannello e con tasto H</td></tr>\n"
                "<tr><td>Scorrimento foto con pannello aperto</td><td>Sì, finestra statica</td><td>Scomodo su più file</td><td>Sì, si aggiorna mentre premi ← →</td></tr>\n"
                "<tr><td>Didascalia IPTC e traduzione locale</td><td>No</td><td>Solo lettura di base</td><td>Sì, selezionabile + Traduci (macOS 15+)</td></tr>\n"
                "<tr><td>Mappa GPS su richiesta</td><td>No</td><td>Scheda GPS separata</td><td>Sì, caricata solo su clic (con correzione Cina)</td></tr>\n"
                "<tr><td>Cornice estetica con dati EXIF (⇧B)</td><td>No</td><td>No</td><td>Sì, gratis</td></tr>\n"
                "</tbody></table>\n"
                "<h2>1. Leggere i dati di scatto con un tasto in Flipic Lens</h2>\n"
                '<p>Apri qualsiasi foto in <a href="/it/">Flipic Lens</a> e premi <kbd>I</kbd>. Sulla destra compare una scheda '
                "pulita con fotocamera, obiettivo, focale, apertura, tempo di scatto, ISO, data, profilo colore, didascalia IPTC "
                "e posizione GPS. Mentre premi <kbd>←</kbd> e <kbd>→</kbd>, i dati si aggiornano istantaneamente senza chiudere la scheda. "
                "Premi <kbd>⇧I</kbd> per passare dalla vista Base a Tutto.</p>\n"
                f'<figure><img class="shot" src="{SHOTS}exif.webp" alt="Pannello informazioni foto di Flipic Lens con fotocamera, obiettivo, esposizione e metadati" width="1440" height="900" loading="lazy" decoding="async"><figcaption>Premi I per aprire i dati di scatto accanto alla foto senza coprirla.</figcaption></figure>\n'
                "<h2>2. Dettagli completi di fotocamera, scatti e copyright</h2>\n"
                "<p>Quando devi verificare informazioni avanzate — ad esempio su un corpo macchina usato, un file consegnato da un "
                "cliente o uno scatto di cui vuoi controllare la provenienza — la vista estesa mostra i metadati tecnici completi, "
                "inclusi campi IPTC, copyright, credito, autore e profilo colore.</p>\n"
                f'<figure><img class="shot" src="{SHOTS}pro-exif-en.webp" alt="Vista estesa dei metadati EXIF e tecnici di una foto in Flipic Lens" width="1440" height="900" loading="lazy" decoding="async"><figcaption>La scheda dettagliata raccoglie esposizione, ottica, spazio colore e tag del file in un unico posto.</figcaption></figure>\n'
                "<h2>3. Controllare provenienza e copyright prima di condividere</h2>\n"
                "<p>Se pubblichi online o consegni immagini a un cliente, controlla sempre quali metadati sensibili sono salvati nel file. "
                "Flipic Lens rende leggibili autore, copyright e numeri di serie (quando presenti nel MakerNote) e ti permette di "
                "rimuovere GPS o numeri di serie di fotocamera e obiettivo al momento dell'esportazione con <kbd>⌘S</kbd>.</p>\n"
                f'<figure><img class="shot" src="{SHOTS}copyright-proof-en.webp" alt="Verifica dei dati di copyright, autore e metadati originali in Flipic Lens" width="1440" height="900" loading="lazy" decoding="async"><figcaption>Verifica autore, copyright e tag originali del file prima di archiviare o condividere uno scatto.</figcaption></figure>\n'
                "<h2>4. Creare una cornice con i dati EXIF</h2>\n"
                "<p>Vuoi mostrare camera, obiettivo ed esposizione sotto la foto per Instagram o per il portfolio? Premi <kbd>⇧B</kbd> "
                "in Flipic Lens e attiva <strong>Dati EXIF</strong>. L'app impagina automaticamente corpo macchina, ottica, focale, "
                "diaframma, tempo, ISO e data in un margine bianco, nero, sfocato o personalizzato, gratuito sia per il salvataggio "
                "singolo sia in esportazione batch.</p>\n"
                f'<figure><img class="shot" src="{SHOTS}exif-frame-en.webp" alt="Foto incorniciata con bordo bianco da galleria e dati EXIF in basso in Flipic Lens" width="1440" height="900" loading="lazy" decoding="async"><figcaption>Premi ⇧B per ottenere subito una cornice pulita con i dati di scatto estratti dal file.</figcaption></figure>\n'
                '<p>Non riesci ancora a scorrere la cartella con le frecce? Leggi <a href="/it/guides/mac-preview-next-image/">Anteprima Mac: foto successiva con frecce</a> '
                'oppure scopri come <a href="/it/guides/print-multiple-photos-one-page-contact-sheet-mac/">stampare più foto su una pagina su Mac</a>.</p>'
            ),
            "howto": {
                "name": "Come vedere i dati EXIF di una foto su Mac",
                "steps": [
                    "Apri la foto in Flipic Lens.",
                    "Premi I per mostrare fotocamera, obiettivo, esposizione, IPTC e GPS nella scheda laterale.",
                    "Premi ⇧I per passare da Base a Tutto, oppure ⇧B per aggiungere una cornice con i dati EXIF.",
                ],
            },
            "faq": [
                [
                    "Qual è la scorciatoia per vedere i dati EXIF in Flipic Lens?",
                    "Premi I per aprire o chiudere la scheda Informazioni foto. Premi ⇧I per alternare tra vista Base e Tutto.",
                ],
                [
                    "Posso rimuovere il GPS e i numeri di serie quando esporto una foto?",
                    "Sì. In Esporta come (⌘S) e in Conversione in blocco puoi mantenere i dati di scatto normali ma rimuovere separatamente la posizione GPS e i numeri di serie di fotocamera e obiettivo.",
                ],
                [
                    "Flipic Lens invia la posizione GPS online automaticamente?",
                    "No. La mappa viene caricata solo quando fai clic su Mostra mappa nel pannello Informazioni foto.",
                ],
            ],
            "title_suffix": False,
            "updated": UPDATED,
            "published": UPDATED,
        },
        {
            "path": "/it/guides/mac-photo-collage-maker-grid-freeform/",
            "title": "Creare collage foto su Mac: griglia o formato libero",
            "short": "Collage foto su Mac: griglia o libero",
            "desc": (
                "Come creare collage di foto su Mac senza pubblicità né caricamenti online: "
                "griglie, formato libero, margini ed esportazione locale."
            ),
            "summary": "Unire più foto in un collage a griglia o a mano libera direttamente sul Mac",
            "body": (
                "<p>Per un post sui social, una tavola di confronto o un ricordo di viaggio, non serve un'app online piena "
                "di filigrane né dover aprire un progetto complesso in Photoshop. Con <a href=\"/it/\">Flipic Lens</a> puoi "
                "combinare più foto direttamente sul tuo Mac, scegliendo tra griglie ordinate e composizione libera, e salvare "
                "il risultato alla risoluzione che ti serve.</p>\n"
                f'<figure><img class="shot" src="{SHOTS}collage-studio-en.webp" alt="Editor di collage foto in Flipic Lens con griglia, spaziatura, sfondo e anteprima dal vivo" width="1600" height="1018" loading="lazy" decoding="async"><figcaption>Lo studio collage di Flipic Lens permette di regolare layout, bordi, angoli e proporzioni in tempo reale.</figcaption></figure>\n'
                "<h2>Due modi per comporre il collage</h2>\n"
                "<ul>\n"
                "<li><strong>Modalità griglia:</strong> ideale per sequenze di viaggio, confronti prima/dopo o serie di prodotti. Scegli il numero di immagini, il formato finale (come 1:1, 4:5, 16:9 o personalizzato), lo spessore dei margini, il raggio degli angoli e il colore dello sfondo.</li>\n"
                "<li><strong>Modalità libera:</strong> perfetta per moodboard e raccolte creative in cui vuoi spostare, ridimensionare o sovrapporre liberamente le foto fino a trovare l'equilibrio visivo migliore.</li>\n"
                "</ul>\n"
                "<h2>Come creare un collage su Mac in pochi passaggi</h2>\n"
                "<ol>\n"
                "<li>Apri la cartella in Flipic Lens e seleziona le immagini nella striscia di miniature (tieni premuto <kbd>⌘</kbd> per scegliere foto non vicine).</li>\n"
                "<li>Avvia la funzione Collage dal menu o dalla barra strumenti.</li>\n"
                "<li>Scegli un modello a griglia oppure passa alla tela libera.</li>\n"
                "<li>Regola spaziatura, bordi arrotondati, proporzioni e colore di sfondo.</li>\n"
                "<li>Trascina le foto per riordinarle o ritaglia l'inquadratura all'interno di ciascuna cella.</li>\n"
                "<li>Esporta il collage in JPEG, PNG o HEIC direttamente sul disco, senza toccare gli originali.</li>\n"
                "</ol>\n"
                "<h2>Consigli pratici per un risultato pulito</h2>\n"
                "<ul>\n"
                "<li><strong>Usa lo stesso orientamento</strong> (tutte verticali o tutte orizzontali) nelle griglie strette per evitare ritagli eccessivi.</li>\n"
                "<li><strong>Lascia respiro tra le foto:</strong> un bordo sottile bianco o grigio chiaro separa meglio gli scatti con colori intensi.</li>\n"
                "<li><strong>Esporta solo quando serve:</strong> tutto resta locale sul Mac, quindi anche foto RAW o ad alta risoluzione restano nitide e private.</li>\n"
                "</ul>\n"
                '<p>Devi invece mettere molte foto ordinate su un foglio A4 da stampare o salvare come PDF? Vai alla guida su '
                '<a href="/it/guides/print-multiple-photos-one-page-contact-sheet-mac/">come stampare più foto su una pagina su Mac</a>. '
                'Per sfogliare velocemente le immagini prima di scegliere quali inserire, leggi '
                '<a href="/it/guides/mac-preview-next-image/">Anteprima Mac: foto successiva con frecce</a>.</p>'
            ),
            "howto": {
                "name": "Come creare un collage di foto su Mac",
                "steps": [
                    "Seleziona le foto che vuoi unire in Flipic Lens.",
                    "Apri lo studio Collage e scegli tra layout a griglia o modalità libera.",
                    "Regola proporzioni, margini, raggio degli angoli e colore di sfondo.",
                    "Esporta il risultato finale sul tuo Mac senza modificare i file originali.",
                ],
            },
            "faq": [
                [
                    "Le mie foto vengono caricate su un server per creare il collage?",
                    "No. La composizione e l'esportazione del collage avvengono interamente in locale sul tuo Mac.",
                ],
                [
                    "Posso modificare i file originali creando un collage?",
                    "No. Flipic Lens salva sempre il collage come nuova immagine e lascia intatti tutti gli scatti originali.",
                ],
                [
                    "Posso mescolare foto verticali e orizzontali?",
                    "Sì. Puoi scegliere proporzioni adattive oppure usare la modalità libera per sistemare liberamente ciascuna immagine senza tagli.",
                ],
            ],
            "title_suffix": False,
            "updated": UPDATED,
            "published": UPDATED,
        },
        {
            "path": "/it/guides/print-multiple-photos-one-page-contact-sheet-mac/",
            "title": "Stampare più foto su una pagina su Mac (PDF)",
            "short": "Stampare più foto su una pagina",
            "desc": (
                "Come stampare più foto su un solo foglio A4 o creare un provino a contatto (contact sheet) in PDF "
                "su Mac con Anteprima o Flipic Lens."
            ),
            "summary": "Impaginare più foto su un foglio A4 o esportare un provino a contatto in PDF su Mac",
            "body": (
                "<p>Stampare una foto per foglio spreca carta e inchiostro quando vuoi preparare un provino a contatto, "
                "una scheda di consegna per un cliente o un piccolo album domestico. Su Mac puoi impaginare più immagini "
                "sulla stessa pagina — sia verso la stampante fisica sia in <strong>PDF</strong> — in pochi clic.</p>\n"
                f'<figure><img class="shot" src="{SHOTS}multi-print-en.webp" alt="Finestra di stampa multipla e provino a contatto di Flipic Lens con griglia su foglio e anteprima PDF" width="2040" height="1340" loading="lazy" decoding="async"><figcaption>Impagina più foto su una pagina con controllo di griglia, margini, rotazione e nomi file prima di stampare o salvare in PDF.</figcaption></figure>\n'
                "<h2>Come stampare più foto su un foglio con Flipic Lens</h2>\n"
                "<ol>\n"
                '<li>Apri la cartella in <a href="/it/">Flipic Lens</a> e seleziona le immagini desiderate (oppure usa <kbd>⌘A</kbd> per tutta la cartella).</li>\n'
                "<li>Apri la finestra di stampa multipla (<kbd>⌘P</kbd> o dal menu File).</li>\n"
                "<li>Scegli il formato pagina (A4, A3, Lettera o personalizzato) e l'orientamento verticale/orizzontale.</li>\n"
                "<li>Imposta righe e colonne (ad esempio 2×2, 3×3 o 4×5 per un provino a contatto) e regola i margini.</li>\n"
                "<li>Se vuoi, attiva le etichette con nome file per identificare subito ogni scatto durante la revisione.</li>\n"
                "<li>Fai clic su <strong>Stampa</strong> oppure scegli <strong>Salva come PDF</strong> per ottenere un contact sheet pronto da inviare.</li>\n"
                "</ol>\n"
                "<h2>Alternativa integrata in macOS (senza installare nulla)</h2>\n"
                "<p>Puoi ottenere un risultato essenziale anche dal Finder: seleziona le foto, aprile tutte insieme in "
                "<strong>Anteprima</strong>, premi <kbd>⌘P</kbd>, apri la sezione <strong>Layout</strong> e imposta il numero "
                "di pagine per foglio. È gratuito e integrato, ma non offre lo stesso controllo su margini, ritagli, proporzioni "
                "della griglia o didascalie rispetto a uno strumento dedicato alla stampa fotografica.</p>\n"
                "<h2>Consigli per provini a contatto nitidi</h2>\n"
                "<ul>\n"
                "<li><strong>Scegli l'orientamento giusto:</strong> per foto in maggioranza orizzontali un foglio orizzontale riempie meglio lo spazio.</li>\n"
                "<li><strong>Usa il PDF come bozza:</strong> salva prima in PDF per controllare che ogni scatto sia leggibile e senza tagli indesiderati.</li>\n"
                "<li><strong>Abilita i nomi file per i clienti:</strong> così possono risponderti direttamente con i codici delle foto scelte.</li>\n"
                "</ul>\n"
                '<p>Cerchi invece una composizione grafica da condividere online? Leggi la guida su '
                '<a href="/it/guides/mac-photo-collage-maker-grid-freeform/">come creare collage foto su Mac</a>. '
                'Per leggere i dati EXIF di ciascuno scatto prima della stampa, vai a '
                '<a href="/it/guides/view-exif-data-photo-info-mac/">dati EXIF e info foto su Mac</a>.</p>'
            ),
            "howto": {
                "name": "Come stampare più foto su un solo foglio su Mac",
                "steps": [
                    "Seleziona le foto da impaginare in Flipic Lens.",
                    "Apri la finestra di stampa multipla e scegli formato carta, righe e colonne.",
                    "Regola margini ed etichette con nome file se stai preparando un provino a contatto.",
                    "Stampa direttamente oppure salva il risultato come PDF.",
                ],
            },
            "faq": [
                [
                    "Posso creare un provino a contatto in PDF senza stampare su carta?",
                    "Sì. Dalla finestra di stampa puoi sempre scegliere Salva come PDF per ottenere un file pronto da inviare via email o archiviare.",
                ],
                [
                    "Quante foto posso mettere in una pagina?",
                    "Dipende dalla griglia scelta: ad esempio 2×2 per stampe più grandi oppure 3×3 e 4×5 per provini a contatto compatti.",
                ],
                [
                    "È gratuito stampare più foto per pagina con Flipic Lens?",
                    "Sì. La stampa multipla e la creazione di provini a contatto sono inclusi nella versione gratuita.",
                ],
            ],
            "title_suffix": False,
            "updated": UPDATED,
            "published": UPDATED,
        },
        {
            "path": "/it/guides/open-source-image-viewers-mac/",
            "title": "Visualizzatori immagini open source per Mac (2026)",
            "short": "Visualizzatori open source per Mac",
            "desc": (
                "Confronto pratico tra i migliori visualizzatori di immagini open source e gratuiti per Mac: "
                "Flipic Lens, qView, FlowVision e XnView MP."
            ),
            "summary": "Confronto onesto tra Flipic Lens, qView, FlowVision e XnView MP su Mac",
            "body": (
                "<p>Se Anteprima ti sta stretta perché non scorre le cartelle con le frecce e non vuoi passare a un catalogo "
                "pesante a pagamento, esistono ottime alternative gratuite. Qui confrontiamo <strong>Flipic Lens</strong>, "
                "<strong>qView</strong>, <strong>FlowVision</strong> e <strong>XnView MP</strong> in base a velocità, "
                "licenza e uso quotidiano su macOS.</p>\n"
                "<table><thead><tr><th>App</th><th>Licenza</th><th>Stile di navigazione</th><th>Punto di forza</th></tr></thead><tbody>\n"
                '<tr><td><a href="/it/">Flipic Lens</a></td><td>Open source (MIT) + Pro opzionale</td><td>Cartella diretta, ← →, striscia miniature</td><td>Veloce su RAW e dischi esterni, zoom 100 % (0), EXIF (I), stelle XMP, Modalità pulizia</td></tr>\n'
                "<tr><td>qView</td><td>Open source (GPL-3.0)</td><td>Finestra minimale senza barre</td><td>Interfaccia essenziale e leggerissima per aprire un'immagine e sfogliare la cartella</td></tr>\n"
                "<tr><td>FlowVision</td><td>Open source (GPL-3.0)</td><td>Vista a cascata e griglia</td><td>Esplorazione visiva fluida di cartelle con foto e video insieme</td></tr>\n"
                "<tr><td>XnView MP</td><td>Freeware per uso personale (non open source)</td><td>Browser file completo + pannelli</td><td>Supporto enormemente ampio di formati e strumenti di conversione batch multipiattaforma</td></tr>\n"
                "</tbody></table>\n"
                "<h2>1. Flipic Lens</h2>\n"
                "<p>Pensato come visualizzatore nativo leggero per Mac (licenza MIT per il nucleo gratuito, circa "
                f"{SIZE} di download). Apri una foto e scorri l'intera cartella con le frecce in oltre 46 formati, inclusi "
                "HEIC, WebP, AVIF, PSD e più di 20 RAW. Aggiunge strumenti concreti che spesso mancano nei viewer minimali: "
                "zoom al 100 % sul puntatore con <kbd>0</kbd>, istogramma/focus peaking/punto AF gratuiti, copia testo offline, "
                "cornici EXIF (<kbd>⇧B</kbd>), collage, stampa multipla e stelle XMP compatibili con Lightroom.</p>\n"
                "<h2>2. qView</h2>\n"
                "<p>Perfetto se cerchi la semplicità assoluta. qView elimina quasi tutta l'interfaccia: vedi la foto, "
                "usi le frecce per cambiare immagine e hai poche opzioni chiare. È GPL-3.0 e multipiattaforma, ma non è "
                "pensato per valutazione fotografica, controllo del fuoco o strumenti come EXIF esteso e pulizia raffiche.</p>\n"
                "<h2>3. FlowVision</h2>\n"
                "<p>Un progetto open source (GPL-3.0) dedicato a macOS che punta molto sulla navigazione visiva a cascata "
                "(waterfall) e a griglia. È molto piacevole se ti piace vedere a colpo d'occhio decine di foto e video di "
                "una cartella prima di aprirli singolarmente.</p>\n"
                "<h2>4. XnView MP (nota sulla licenza)</h2>\n"
                "<p>XnView MP compare spesso negli elenchi di alternative gratuite e vale la pena conoscerlo perché supporta "
                "centinaia di formati e lavora su macOS, Windows e Linux. Va però chiarito che <strong>non è open source</strong>: "
                "è gratuito solo per uso personale e didattico, mentre in ambito aziendale o commerciale richiede una licenza.</p>\n"
                "<h2>Quale scegliere?</h2>\n"
                "<ul>\n"
                "<li><strong>Scegli Flipic Lens</strong> se vuoi un viewer nativo Mac veloce con frecce, EXIF, copia testo, collage, stampa multipla, RAW e stelle XMP senza cataloghi.</li>\n"
                "<li><strong>Scegli qView</strong> se desideri solo una cornice minimalista open source per guardare immagini.</li>\n"
                "<li><strong>Scegli FlowVision</strong> se preferisci sfogliare grandi cartelle di foto e video in stile bacheca a cascata.</li>\n"
                "<li><strong>Scegli XnView MP</strong> se lavori su più sistemi operativi e ti servono formati rari o conversioni avanzate (uso personale).</li>\n"
                "</ul>\n"
                '<p>Vuoi capire come sostituire il comportamento di Anteprima? Leggi '
                '<a href="/it/guides/mac-preview-next-image/">Anteprima Mac: foto successiva con frecce</a> '
                'oppure scopri <a href="/it/guides/view-exif-data-photo-info-mac/">come leggere i dati EXIF su Mac</a>.</p>'
            ),
            "howto": None,
            "faq": [
                [
                    "Qual è il miglior visualizzatore open source per Mac?",
                    "Dipende dalle esigenze: qView è perfetto per un'esperienza ultra-minimale, FlowVision per la vista a cascata di foto e video, e Flipic Lens se cerchi velocità con RAW, dati EXIF, copia testo, collage, stampa e stelle XMP.",
                ],
                [
                    "XnView MP è open source?",
                    "No. XnView MP è gratuito per uso personale ed educativo, ma il codice sorgente non è aperto e l'uso commerciale richiede una licenza a pagamento.",
                ],
                [
                    "Flipic Lens è davvero gratuito e open source?",
                    "Sì. Il visualizzatore principale, le funzioni di ispezione, le stelle XMP, le cornici EXIF, la copia testo e la Modalità pulizia sono gratuiti e rilasciati con licenza MIT. Esiste solo un pacchetto Pro opzionale per funzioni avanzate e batch.",
                ],
            ],
            "title_suffix": False,
            "updated": UPDATED,
            "published": UPDATED,
        },
        {
            "path": "/it/guides/combine-photos-side-by-side-vertical-mac/",
            "title": "Unire foto affiancate, striscia verticale e griglia su Mac",
            "short": "Unire foto e strisce verticali",
            "desc": (
                "Unisci due o più foto affiancate, crea una striscia verticale o una griglia 2×2 / 3×3 "
                "gratis e offline su Mac con Flipic Lens."
            ),
            "summary": "Foto affiancate, strisce verticali, griglie 2×2 ed esportazione nitida",
            "body": (
                "<p>Affiancare due foto per un confronto prima/dopo, unire più scatti orizzontali in una striscia verticale "
                "o comporre una griglia 2×2 pulita non dovrebbe costringerti a caricare immagini private su siti pieni di "
                "pubblicità né ad aprire Photoshop.</p>\n"
                '<p><strong><a href="/it/">Flipic Lens</a></strong> include <strong>Studio collage</strong> (Strumenti › Collage Studio): '
                "le griglie standard e la composizione di strisce orizzontali o verticali sono completamente gratuite ed "
                "esportate in locale alla massima nitidezza.</p>\n"
                '<div class="collage-samples">'
                f'<figure><img class="shot" src="{SHOTS}collage-sample-editorial.webp" alt="Sfondo carta calda con 1 ritratto principale e 3 dettagli bilanciati" width="1600" height="1200" loading="lazy" decoding="async"><figcaption>Carta calda · 1 foto principale + 3 dettagli (libero)</figcaption></figure>'
                f'<figure><img class="shot" src="{SHOTS}collage-sample-grid.webp" alt="Sfondo lino con griglia uniforme 2×2 e sottili bordi scuri" width="1600" height="1200" loading="lazy" decoding="async"><figcaption>Lino · griglia 2×2 con bordi sottili</figcaption></figure>'
                f'<figure><img class="shot" src="{SHOTS}collage-sample-strip.webp" alt="Trittico orizzontale su sfondo nero opaco con sottili linee bianche" width="1600" height="920" loading="lazy" decoding="async"><figcaption>Camera oscura · striscia orizzontale da 3 (gratis)</figcaption></figure>'
                "</div>\n"
                "<h2>Tre modi per unire foto offline su Mac</h2>\n"
                "<table><thead><tr><th>Obiettivo</th><th>Modalità</th><th>Controlli</th><th>Gratis / Pro</th></tr></thead><tbody>\n"
                "<tr><td>Affiancate / trittico orizzontale</td><td>Striscia lunga (Orizzontale)</td><td>Margini, spaziatura in pixel, bordi sottili e raggio</td><td>Gratis</td></tr>\n"
                "<tr><td>Striscia verticale / racconto a scorrimento</td><td>Striscia lunga (Verticale)</td><td>Allineamento automatico larghezza, piena risoluzione</td><td>Gratis</td></tr>\n"
                "<tr><td>Griglia 2×2 / 3×3 o pagina editoriale</td><td>Griglie modello / Libera</td><td>Texture carta, 1 principale + 3 dettagli, gruppi 2×2 locali</td><td>Griglie gratis · Libera Pro</td></tr>\n"
                "</tbody></table>\n"
                f'<figure><img class="shot" src="{SHOTS}collage-studio-en.webp" alt="Interfaccia di Collage Studio in Flipic Lens con sfondo carta, gruppo 2×2 modificabile, spaziatura, bordi e raggi" width="1600" height="1018" loading="lazy" decoding="async"><figcaption>Tutto si aggiorna dal vivo in Strumenti › Collage Studio; le bozze vengono salvate in locale in Collage recenti.</figcaption></figure>\n'
                "<h2>Come unire le foto in 3 passaggi</h2>\n"
                "<ol>\n"
                "<li>Seleziona le immagini da unire nel Visualizzatore o nel Banco di lavoro di Flipic Lens (tieni premuto <kbd>⌘</kbd> o premi <kbd>⌘A</kbd>).</li>\n"
                "<li>Apri <strong>Strumenti › Collage Studio</strong>.</li>\n"
                "<li>Scegli <strong>Striscia lunga</strong> per unioni orizzontali o verticali, <strong>Griglie modello</strong> per 4 o 9 foto, oppure <strong>Tela libera</strong> (Pro / prova di 7 giorni) per combinare sottogriglie su carta o sfondi personalizzati, poi esporta in JPG nitido o PNG trasparente.</li>\n"
                "</ol>\n"
                '<p>Per una panoramica completa sulle griglie, leggi la guida <a href="/it/guides/mac-photo-collage-maker-grid-freeform/">Creare collage foto su Mac</a>. '
                'Se invece devi impaginare provini da stampare o salvare in PDF, consulta <a href="/it/guides/print-multiple-photos-one-page-contact-sheet-mac/">Stampare più foto su una pagina (⌘P)</a>.</p>'
            ),
            "howto": {
                "name": "Come unire più foto affiancate o in verticale su Mac",
                "steps": [
                    "Seleziona due o più foto in Flipic Lens.",
                    "Apri Strumenti › Collage Studio e scegli Striscia lunga, Griglie modello o Tela libera.",
                    "Regola spaziatura, bordi e angoli arrotondati, poi esporta in JPG o PNG ad alta risoluzione.",
                ],
            },
            "faq": [
                [
                    "Unire foto in una striscia lunga o griglia è gratuito su Mac?",
                    "Sì. Le griglie modello e le strisce lunghe sia orizzontali sia verticali in Flipic Lens sono completamente gratuite, senza filigrana né limiti di risoluzione.",
                ],
                [
                    "Collage Studio carica le mie foto su un server?",
                    "No. Ogni composizione ed esportazione avviene al 100 % in locale sul tuo Mac.",
                ],
            ],
            "title_suffix": False,
            "updated": UPDATED,
            "published": UPDATED,
        },
        {
            "path": "/it/guides/batch-resize-compress-images-mac/",
            "title": "Ridimensiona e comprimi immagini in blocco su Mac (offline)",
            "short": "Ridimensiona e comprimi in blocco",
            "desc": (
                "Ridimensiona sul lato lungo, imposta un limite in MB, converti in sRGB, aggiungi filigrane "
                "e rimuovi GPS offline su Mac con ⇧⌘C in Flipic Lens."
            ),
            "summary": "Lato lungo, limite MB, sRGB, filigrane e rimozione GPS in blocco",
            "body": (
                "<p>Moduli web limitati a 1–2 MB, clienti che chiedono copie sRGB da 1600 px o cartelle a cui aggiungere "
                "filigrana e rimuovere i dati GPS prima della pubblicazione: farlo una foto alla volta in Anteprima fa "
                "perdere tempo, mentre i servizi online richiedono di caricare file privati.</p>\n"
                '<p>Premi <kbd>⇧⌘C</kbd> in <strong><a href="/it/">Flipic Lens</a></strong> per aprire la finestra gratuita '
                "e offline <strong>Conversione e ridimensionamento in blocco</strong> e processare l'intera cartella senza "
                "toccare gli originali.</p>\n"
                f'<figure><img class="shot" src="{SHOTS}convert.webp" alt="Finestra Conversione in blocco di Flipic Lens con scelta formato, cursore qualità e cartella di destinazione" width="1440" height="900" loading="lazy" decoding="async"><figcaption>⇧⌘C salva le copie ridimensionate e convertite in una cartella separata con avanzamento dal vivo e supporto Annulla/Esc.</figcaption></figure>\n'
                "<h2>Cosa puoi fare in un solo passaggio offline (gratis)</h2>\n"
                "<ul>\n"
                "<li><strong>Ridimensiona sul lato lungo:</strong> limita larghezza o altezza a 1080, 1600, 2048 px o a un valore personalizzato.</li>\n"
                "<li><strong>Peso massimo per file (MB):</strong> mantieni automaticamente ogni immagine esportata sotto la soglia in MB desiderata.</li>\n"
                "<li><strong>Conversione formato e sRGB:</strong> converti tra JPEG, PNG e HEIC con conversione opzionale in sRGB per colori coerenti sul web.</li>\n"
                "<li><strong>Rimozione metadati sensibili:</strong> elimina separatamente coordinate GPS e numeri di serie di fotocamera e obiettivo mantenendo i dati di esposizione.</li>\n"
                "<li><strong>Filigrane e cornici EXIF:</strong> applica filigrane di testo o logo (con numerazione <code>{index}</code>) oppure cornici EXIF pulite su tutto il lotto.</li>\n"
                "</ul>\n"
                f'<figure><img class="shot" src="{SHOTS}wm-editor-en.webp" alt="Editor filigrane di Flipic Lens con anteprima di testo ripetuto e cursori per angolazione e opacità" width="1440" height="900" loading="lazy" decoding="async"><figcaption>Applica filigrane riutilizzabili di testo o logo su qualsiasi lotto senza alterare gli originali.</figcaption></figure>\n'
                '<p>Vuoi solo controllare quali dati EXIF, GPS o copyright restano salvati nel file? Leggi la guida su '
                '<a href="/it/guides/view-exif-data-photo-info-mac/">come vedere i dati EXIF e info foto su Mac</a>. '
                'Per sfogliare subito la cartella esportata con le frecce, vedi <a href="/it/guides/mac-preview-next-image/">Anteprima Mac: foto successiva con frecce</a>.</p>'
            ),
            "howto": {
                "name": "Come ridimensionare e comprimere immagini in blocco su Mac",
                "steps": [
                    "Apri la cartella in Flipic Lens (oppure seleziona un gruppo di immagini).",
                    "Premi ⇧⌘C per aprire Conversione in blocco, scegli JPEG/PNG/HEIC, lato lungo in pixel o peso massimo in MB.",
                    "Attiva se necessario sRGB, rimozione GPS/numeri di serie o filigrana, scegli la cartella di uscita e avvia.",
                ],
            },
            "faq": [
                [
                    "Il ridimensionamento in blocco sovrascrive le foto originali?",
                    "Mai. Flipic Lens salva sempre i risultati in una cartella separata o in una sottocartella, non sovrascrive mai file omonimi e permette di annullare in qualsiasi momento con Annulla/Esc.",
                ],
                [
                    "Posso comprimere le foto per restare sotto 1,5 MB o 2 MB ciascuna?",
                    "Sì. Sia Esporta come (⌘S) sia Conversione in blocco (⇧⌘C) permettono di impostare un limite massimo di dimensione in MB.",
                ],
            ],
            "title_suffix": False,
            "updated": UPDATED,
            "published": UPDATED,
        },
        {
            "path": "/it/guides/copy-text-from-image-mac-offline/",
            "title": "Copiare testo da immagini su Mac offline (OCR e tabelle)",
            "short": "Copiare testo da immagini offline",
            "desc": (
                "Copia testo da screenshot, documenti e foto su Mac senza caricamenti online. "
                "OCR istantaneo gratuito in Flipic Lens e modello tabelle da 13 MB."
            ),
            "summary": "OCR offline istantaneo all'apertura, tabelle per Excel e zero caricamenti",
            "body": (
                "<p>Estrarre il testo da uno screenshot, uno scontrino, un cartello o una tabella stampata non dovrebbe "
                "richiedere il caricamento di documenti sensibili su un sito OCR online. "
                '<strong><a href="/it/">Flipic Lens</a></strong> esegue il riconoscimento del testo offline non appena apri '
                "qualsiasi immagine: gratis e senza attese.</p>\n"
                f'<figure><img class="shot" src="{SHOTS}browse-01.webp" alt="Visualizzatore immagini di Flipic Lens pronto per la selezione testo offline mentre sfogli una cartella" width="1440" height="900" loading="lazy" decoding="async"><figcaption>Apri una foto o uno screenshot e trascina subito per selezionare il testo, oppure clic destro › Copia tutto il testo dall\'immagine.</figcaption></figure>\n'
                "<h2>Perché l'OCR di Flipic Lens è immediato</h2>\n"
                "<ul>\n"
                "<li><strong>Istantaneo all'apertura e pre-scansione:</strong> mentre scorri la cartella con le frecce, le foto precedente e successiva vengono già analizzate in background.</li>\n"
                "<li><strong>Modello opzionale da ~13 MB sul dispositivo:</strong> scaricalo una sola volta in <em>Impostazioni › Visualizzazione › Testo</em> (PP-OCRv6 Small, Apache-2.0) per risultati ancora più precisi su screenshot, documenti e ricevute — e <strong>incolla le tabelle in Excel o Numbers mantenendo righe e colonne</strong>.</li>\n"
                "<li><strong>100 % privato e offline:</strong> contratti, documenti e screenshot di codice non lasciano mai il tuo Mac.</li>\n"
                "<li><strong>Ricerca testuale nell'intera cartella (Pro):</strong> premi <kbd>⌘F</kbd> e digita parole come «invoice» o «WiFi» per filtrare tutte le foto che contengono quel testo.</li>\n"
                "</ul>\n"
                f'<figure><img class="shot" src="{SHOTS}pro-text-en.webp" alt="Ricerca testuale di Flipic Lens che filtra una cartella per la parola invoice" width="1440" height="900" loading="lazy" decoding="async"><figcaption>Copiare il testo in ogni foto aperta è gratis; Pro aggiunge la ricerca nell\'intera cartella con ⌘F.</figcaption></figure>\n'
                '<p>Cerchi invece le didascalie IPTC già salvate nei metadati del file? Consulta la guida su '
                '<a href="/it/guides/view-exif-data-photo-info-mac/">come leggere dati EXIF e info foto su Mac</a>.</p>'
            ),
            "howto": {
                "name": "Come copiare testo da un'immagine su Mac offline",
                "steps": [
                    "Apri uno screenshot, un documento fotografato o qualsiasi immagine in Flipic Lens.",
                    "Trascina direttamente sul testo per selezionarlo e copiarlo, oppure fai clic destro › Copia tutto il testo dall'immagine.",
                    "Opzionale: scarica il modello da ~13 MB in Impostazioni › Visualizzazione › Testo per una precisione maggiore e tabelle pronte per Excel o Numbers.",
                ],
            },
            "faq": [
                [
                    "Copiare il testo dalle immagini è gratis e offline in Flipic Lens?",
                    "Sì. Sia il riconoscimento integrato sia il modello opzionale da ~13 MB ad alta precisione girano interamente offline sul tuo Mac in modo gratuito, senza caricare nulla.",
                ],
                [
                    "Posso incollare le tabelle riconosciute direttamente in Excel o Numbers?",
                    "Sì. Dopo aver scaricato il modello opzionale da ~13 MB in Impostazioni › Visualizzazione › Testo, le tabelle copiate mantengono righe e colonne quando le incolli in Excel o Numbers.",
                ],
            ],
            "title_suffix": False,
            "updated": UPDATED,
            "published": UPDATED,
        },
        {
            "path": "/it/guides/mac-photo-viewer-like-windows/",
            "title": "Visualizzatore foto Mac come Foto di Windows",
            "short": "Visualizzatore foto come Windows",
            "desc": (
                "Cerchi un visualizzatore foto per Mac simile a Foto di Windows? Sfoglia cartelle con le frecce, "
                "zooma con la rotella, elimina con ⌘⌫ e impostalo come predefinito."
            ),
            "summary": "Frecce sinistra/destra, zoom con rotella, ⌘⌫ e app predefinita su Mac",
            "body": (
                "<p>Chi passa da Windows a macOS si abitua quasi a tutto tranne che a sfogliare le immagini. "
                "Su Windows basta fare doppio clic su una foto e l'app <strong>Foto</strong> lascia scorrere "
                "l'intera cartella con le frecce, ingrandire con la rotella del mouse e cestinare gli scatti "
                "sbagliati con un tasto. Su Mac, invece, Anteprima apre soltanto il singolo file selezionato.</p>\n"
                "<p><strong><a href=\"/it/\">Flipic Lens</a></strong> è un visualizzatore gratuito pensato per "
                "ricreare esattamente quel flusso su macOS: apri una foto qualsiasi dal Finder e navighi subito "
                "tra tutte le immagini della cartella, senza importare librerie.</p>\n"
                f'<figure><img class="shot" src="{SHOTS}browse-01.webp" alt="Interfaccia di Flipic Lens per sfogliare una cartella di foto su Mac come Foto di Windows" width="1440" height="900" loading="lazy" decoding="async"><figcaption>Apri una sola immagine dal Finder e sfoglia l\'intera cartella con le frecce, senza importazioni.</figcaption></figure>\n'
                "<h2>Le 4 abitudini di Windows che ritrovi subito su Mac</h2>\n"
                "<ul>\n"
                "<li><strong>Frecce sinistra e destra su tutta la cartella:</strong> premi <code>←</code> e <code>→</code> "
                "per passare istantaneamente alla foto precedente o successiva. La pre-lettura in background rende "
                "fluido anche lo scorrimento di scatti pesanti.</li>\n"
                "<li><strong>Zoom con la rotella del mouse o il trackpad:</strong> usa la rotella del mouse o il "
                "gesto di pizzico per ingrandire direttamente attorno al cursore, oppure premi un tasto per tornare "
                "all'adattamento alla finestra.</li>\n"
                "<li><strong>Eliminazione rapida con <kbd>⌘⌫</kbd>:</strong> premi <kbd>⌘⌫</kbd> (o sposta nel Cestino "
                "dalla barra degli strumenti) per eliminare la foto corrente e passare automaticamente alla successiva, "
                "senza interrompere la selezione.</li>\n"
                "<li><strong>Anteprima filmstrip e zero librerie:</strong> lavora direttamente sulle tue cartelle nel Finder "
                "o su chiavette esterne e schede SD, senza duplicare file dentro la libreria di Foto di Apple.</li>\n"
                "</ul>\n"
                "<h2>Come impostarlo come app predefinita per le foto (<kbd>⌘I</kbd>)</h2>\n"
                "<p>Per fare in modo che ogni doppio clic su JPG, PNG, HEIC o WebP apra Flipic Lens al posto di Anteprima, "
                "segui la procedura standard di macOS:</p>\n"
                "<ol>\n"
                "<li>Nel Finder seleziona un file immagine del formato che vuoi associare (ad esempio una foto <code>.jpg</code>).</li>\n"
                "<li>Premi <kbd>⌘I</kbd> (oppure clic destro › <strong>Ottieni informazioni</strong>).</li>\n"
                "<li>Espandi la sezione <strong>Apri con</strong> e scegli <strong>Flipic Lens</strong> dal menu a tendina.</li>\n"
                "<li>Fai clic sul pulsante <strong>Modifica tutto…</strong> e conferma.</li>\n"
                "<li>Ripeti l'operazione una volta per ciascuna estensione che usi di più (<code>.png</code>, <code>.heic</code>, <code>.webp</code>).</li>\n"
                "</ol>\n"
                f'<figure><img class="shot" src="{SHOTS}filmstrip.webp" alt="Barra filmstrip inferiore in Flipic Lens per selezionare rapidamente le foto della cartella" width="1440" height="900" loading="lazy" decoding="async"><figcaption>La striscia di miniature in basso ti fa saltare a qualsiasi immagine della cartella con un clic.</figcaption></figure>\n'
                "<h2>Confronto rapido con Anteprima e Quick Look</h2>\n"
                "<p>Anteprima resta comoda per firmare PDF e annotare singoli screenshot, mentre Quick Look "
                "(barra spaziatrice nel Finder) va benissimo per un'occhiata veloce. Quando però devi controllare "
                "decine di foto di un viaggio o fare pulizia in una cartella Download, un visualizzatore dedicato "
                "con frecce, zoom da rotella e <kbd>⌘⌫</kbd> ti fa risparmiare minuti ad ogni sessione.</p>\n"
                "<p>Per approfondire il comportamento di Anteprima, leggi la guida su "
                '<a href="/it/guides/mac-preview-next-image/">Anteprima Mac: foto successiva con frecce</a>. '
                'Se lavori con file di fotocamera, scopri anche come <a href="/it/guides/view-raw-files-mac/">aprire file RAW su Mac</a> '
                'e confronta i <a href="/it/guides/open-source-image-viewers-mac/">visualizzatori di immagini open source per Mac</a>.</p>'
            ),
            "howto": {
                "name": "Come impostare un visualizzatore foto stile Windows su Mac",
                "steps": [
                    "Scarica e installa Flipic Lens sul tuo Mac.",
                    "Seleziona un file .jpg nel Finder e premi ⌘I per aprire Ottieni informazioni.",
                    "In Apri con seleziona Flipic Lens, poi fai clic su Modifica tutto… per confermare.",
                    "Fai doppio clic su qualsiasi foto nella cartella: usa ←/→ per sfogliare, la rotella per lo zoom e ⌘⌫ per cestinare.",
                ],
            },
            "faq": [
                [
                    "Devo importare le foto in una libreria come con l'app Foto di Apple?",
                    "No. Flipic Lens legge direttamente le cartelle del Finder, i dischi esterni e le schede SD senza copiare o spostare i file.",
                ],
                [
                    "Funziona sia con la rotella del mouse sia con il trackpad del Mac?",
                    "Sì. Puoi zoomare con la rotella del mouse oppure pizzicare sul trackpad; in entrambi i casi l'ingrandimento resta fluido e centrato sul puntatore.",
                ],
                [
                    "Eliminare con ⌘⌫ cancella subito la foto definitivamente?",
                    "No. La foto viene spostata nel Cestino di macOS, quindi puoi sempre recuperarla se cambi idea.",
                ],
                [
                    "Posso tornare ad Anteprima come app predefinita in qualsiasi momento?",
                    "Sì. Seleziona un file immagine, premi ⌘I, scegli Anteprima in Apri con e premi nuovamente Modifica tutto….",
                ],
            ],
            "title_suffix": False,
            "updated": UPDATED,
            "published": UPDATED,
        },
        {
            "path": "/it/guides/batch-convert-heic-to-jpg-mac/",
            "title": "Convertire HEIC in JPG in blocco su Mac (4 metodi)",
            "short": "Convertire HEIC in JPG in blocco",
            "desc": (
                "Come convertire foto HEIC di iPhone in JPG su Mac in blocco: Azione rapida del Finder, "
                "Anteprima, comando sips da Terminale e Flipic Lens con ⇧⌘C."
            ),
            "summary": "Azione rapida Finder, Anteprima, sips e conversione offline ⇧⌘C",
            "body": (
                "<p>Le foto scattate con iPhone vengono salvate di default in formato <strong>HEIC</strong>: "
                "occupano meno spazio ma molti portali web, gestionali, email aziendali e vecchi computer Windows "
                "richiedono ancora il classico <strong>JPG</strong>. Quando hai cinquanta o duecento scatti in una "
                "cartella, convertirli uno per uno è impensabile.</p>\n"
                "<p>Qui trovi quattro metodi affidabili e completamente offline per trasformare intere cartelle "
                "da HEIC a JPG direttamente su macOS, senza caricare immagini private su convertitori online.</p>\n"
                "<h2>1. Azione rapida del Finder (la più veloce per pochi file)</h2>\n"
                "<ol>\n"
                "<li>Apri la cartella con le foto HEIC nel Finder e selezionale con <kbd>⌘A</kbd>.</li>\n"
                "<li>Fai clic destro sulla selezione e scegli <strong>Azioni rapide › Converti immagine</strong>.</li>\n"
                "<li>Imposta <strong>JPEG</strong> come formato, scegli la dimensione (Piccola, Media, Grande o Dimensione effettiva) "
                "e decidi se conservare i metadati.</li>\n"
                "<li>Premi <strong>Converti in JPEG</strong>: il Finder salva le nuove copie nella stessa cartella lasciando intatti gli originali.</li>\n"
                "</ol>\n"
                "<p>È ideale per conversioni rapide, ma non permette di scegliere una qualità precisa, un limite in MB "
                "o una cartella di destinazione separata.</p>\n"
                "<h2>2. Anteprima (Esporta immagini selezionate)</h2>\n"
                "<ol>\n"
                "<li>Seleziona tutti i file HEIC nel Finder e aprili insieme in Anteprima.</li>\n"
                "<li>Premi <kbd>⌘A</kbd> nella barra laterale delle miniature.</li>\n"
                "<li>Apri <strong>File › Esporta immagini selezionate…</strong>, seleziona la cartella di uscita e fai clic su <strong>Mostra opzioni</strong>.</li>\n"
                "<li>Scegli <strong>JPEG</strong>, regola il cursore di qualità e conferma.</li>\n"
                "</ol>\n"
                "<h2>3. Comando <code>sips</code> nel Terminale</h2>\n"
                "<p>Se preferisci la riga di comando, macOS include già lo strumento nativo <code>sips</code>. "
                "Apri il Terminale nella cartella delle foto ed esegui questo ciclo per salvare i JPG in una "
                "sottocartella <code>jpg/</code> senza toccare gli HEIC:</p>\n"
                "<pre><code>mkdir -p jpg\nfor f in *.HEIC *.heic; do\n  [ -f \"$f\" ] || continue\n  sips -s format jpeg -s formatOptions 85 \"$f\" --out \"jpg/${f%.*}.jpg\"\ndone</code></pre>\n"
                "<h2>4. Flipic Lens (<kbd>⇧⌘C</kbd>): più controllo e zero sovrascritture</h2>\n"
                "<p>Quando devi consegnare JPG già pronti per il web o per un cliente, premi <kbd>⇧⌘C</kbd> in "
                "<strong><a href=\"/it/\">Flipic Lens</a></strong> per aprire la conversione in blocco gratuita e offline. "
                "In un solo passaggio puoi impostare formato JPEG, qualità, limite di peso massimo in MB, conversione "
                "colore in sRGB, ridimensionamento sul lato lungo e rimozione opzionale dei dati GPS.</p>\n"
                f'<figure><img class="shot" src="{SHOTS}convert.webp" alt="Finestra Conversione in blocco di Flipic Lens per convertire foto HEIC in JPG offline su Mac" width="1440" height="900" loading="lazy" decoding="async"><figcaption>Con ⇧⌘C converti intere cartelle HEIC in JPG in una cartella separata, con avanzamento in tempo reale.</figcaption></figure>\n'
                "<h2>Confronto rapido tra i 4 metodi</h2>\n"
                "<p>Se hai fretta e devi convertire solo cinque o sei foto da mandare per email, l'Azione rapida del Finder "
                "è immediata perché non richiede di aprire nessuna applicazione. Anteprima è preferibile quando vuoi "
                "regolare al volo il cursore di qualità senza installare nulla, anche se non permette di limitare il peso "
                "in megabyte. Il comando <code>sips</code> nel Terminale è perfetto per chi vuole automatizzare cartelle "
                "ricorrenti o integrare la conversione in uno script, mentre Flipic Lens offre l'equilibrio migliore tra "
                "velocità, sicurezza degli originali e controllo su qualità, sRGB e metadati.</p>\n"
                "<h2>Consiglio pratico prima di inviare i file</h2>\n"
                "<p>Prima di caricare un lotto di foto su un portale esterno, controlla sempre una copia esportata: "
                "verifica che l'orientamento verticale sia corretto, che i colori non sembrino spenti su Windows (in quel "
                "caso attiva la conversione sRGB) e che le coordinate GPS non siano presenti se vuoi tutelare la privacy. "
                "Vuoi anche ridurre il peso in megabyte o aggiungere una filigrana? Leggi la guida su come "
                '<a href="/it/guides/batch-resize-compress-images-mac/">ridimensionare e comprimere immagini in blocco su Mac</a>. '
                'Per controllare quali dati EXIF restano nei file esportati, guarda '
                '<a href="/it/guides/view-exif-data-photo-info-mac/">come vedere i dati EXIF su Mac</a>.</p>'
            ),
            "howto": {
                "name": "Come convertire foto HEIC in JPG in blocco su Mac",
                "steps": [
                    "Scegli il metodo: Azione rapida del Finder per pochi file, Anteprima per regolare la qualità, sips da Terminale o Flipic Lens con ⇧⌘C.",
                    "Con Flipic Lens apri la cartella HEIC e premi ⇧⌘C.",
                    "Seleziona JPEG, imposta qualità, eventuale lato lungo o limite in MB e scegli la cartella di destinazione.",
                    "Avvia la conversione: i file HEIC originali restano intatti e non vengono mai sovrascritti.",
                ],
            },
            "faq": [
                [
                    "La conversione da HEIC a JPG cancella i file originali di iPhone?",
                    "No. Sia l'Azione rapida del Finder, sia Anteprima, sia lo script sips e Flipic Lens creano nuove copie JPG lasciando intatti i file HEIC originali.",
                ],
                [
                    "Qual è il metodo migliore se devo rispettare un limite di 1 o 2 MB?",
                    "Usa Flipic Lens con ⇧⌘C: ti permette di impostare un limite massimo in MB e il ridimensionamento sul lato lungo per tutto il lotto.",
                ],
                [
                    "I dati EXIF come data di scatto e fotocamera vengono conservati?",
                    "Sì. Puoi mantenere i metadati di scatto e, se lo desideri, rimuovere solo le coordinate GPS o i numeri di serie prima di condividere i JPG.",
                ],
                [
                    "Posso evitare che iPhone scatti in HEIC in futuro?",
                    "Sì. Su iPhone vai in Impostazioni › Fotocamera › Formati e scegli Più compatibile per salvare direttamente in JPG.",
                ],
            ],
            "title_suffix": False,
            "updated": UPDATED,
            "published": UPDATED,
        },
        {
            "path": "/it/guides/view-raw-files-mac/",
            "title": "Aprire file RAW su Mac (CR3, ARW, NEF, DNG)",
            "short": "Aprire file RAW su Mac",
            "desc": (
                "Come aprire e selezionare file RAW CR3, ARW, NEF e DNG su Mac: frecce su cartella, "
                "zoom 100% sul fuoco, valutazioni XMP 1–5 stelle e coppie RAW+JPG."
            ),
            "summary": "Scorrimento rapido di CR3, ARW, NEF, DNG, zoom 100% e stelle XMP",
            "body": (
                "<p>Dopo una giornata di scatti con Canon, Sony, Nikon o Leica, tornare a casa e trovare una "
                "scheda SD piena di file <strong>CR3</strong>, <strong>ARW</strong>, <strong>NEF</strong> o "
                "<strong>DNG</strong> mette alla prova i programmi comuni. Importare tutto in un catalogo pesante "
                "solo per scartare i mossi richiede troppo tempo, mentre Anteprima non scorre la cartella con le frecce.</p>\n"
                "<p><strong><a href=\"/it/\">Flipic Lens</a></strong> apre nativamente i principali formati RAW su macOS "
                "direttamente dalla cartella, offrendoti gli strumenti essenziali per una selezione (culling) veloce e accurata.</p>\n"
                f'<figure><img class="shot" src="{SHOTS}browse-01.webp" alt="Visualizzazione di file fotografici RAW in una cartella con Flipic Lens su Mac" width="1440" height="900" loading="lazy" decoding="async"><figcaption>Sfoglia direttamente la scheda SD o la cartella RAW con le frecce, senza attendere lunghe importazioni.</figcaption></figure>\n'
                "<h2>Come selezionare i file RAW più velocemente su Mac</h2>\n"
                "<ol>\n"
                "<li><strong>Apri un solo RAW dal Finder:</strong> fai doppio clic su un file CR3, ARW, NEF o DNG per "
                "avere subito tutta la cartella pronta da sfogliare con <code>←</code> e <code>→</code>.</li>\n"
                "<li><strong>Controlla la nitidezza al 100%:</strong> fai zoom al 100% (o usa la rotella del mouse) sul "
                "punto di fuoco per verificare che occhi, dettagli e soggetti in movimento siano davvero nitidi.</li>\n"
                "<li><strong>Assegna valutazioni 1–5 stelle in XMP:</strong> premi i tasti numerici da <kbd>1</kbd> a <kbd>5</kbd> "
                "per votare i tuoi scatti preferiti. Le valutazioni vengono salvate nei sidecar <strong>XMP</strong> standard, "
                "così Lightroom, Capture One e altri editor le leggono subito.</li>\n"
                "<li><strong>Gestisci le coppie RAW+JPG senza doppioni:</strong> quando scatti in RAW+JPG, vedere due "
                "volte ogni foto raddoppia il lavoro. Flipic Lens raggruppa le coppie così scorri ogni scatto una sola volta "
                "mantenendo allineati entrambi i file.</li>\n"
                "</ol>\n"
                "<h2>Controllare parametri di scatto e metadati EXIF</h2>\n"
                "<p>Durante la selezione puoi aprire il pannello informativo per controllare subito diaframma, "
                "tempo di esposizione, ISO, lunghezza focale, obiettivo e istogramma. È utile per capire al volo se "
                "un mosso dipende da un tempo troppo lento o se le alte luci sono bruciate.</p>\n"
                f'<figure><img class="shot" src="{SHOTS}exif.webp" alt="Pannello EXIF con parametri di scatto di una foto RAW in Flipic Lens" width="1440" height="900" loading="lazy" decoding="async"><figcaption>Verifica diaframma, tempo, ISO, obiettivo e dati della fotocamera senza cambiare finestra.</figcaption></figure>\n'
                "<h2>Perché la velocità di culling conta più di quanto sembri</h2>\n"
                "<p>Molti fotografi perdono decine di minuti ogni settimana ad attendere la generazione delle anteprime "
                "in cataloghi enormi prima ancora di sapere quali foto tenere. Separare la fase di selezione rapida dalla "
                "sviluppo vero e proprio rende il flusso molto più leggero: sfogli la scheda SD in un attimo, scarti gli "
                "occhi chiusi e i mossi evidenti, dai 3–5 stelle agli scatti migliori e poi importi nel tuo editor "
                "preferito soltanto i file che meritano post-produzione.</p>\n"
                "<h2>Consigli pratici per gestire cartelle RAW pesanti</h2>\n"
                "<ul>\n"
                "<li><strong>Lavora su disco locale o SSD:</strong> leggere centinaia di CR3 o ARW da una scheda SD lenta "
                "rallenta qualsiasi visualizzatore; copiarli prima su SSD interno accelera sensibilmente lo zoom al 100%.</li>\n"
                "<li><strong>Tieni pulite le coppie RAW+JPG:</strong> quando confronti la nitidezza, assicurati di avere "
                "il raggruppamento attivo così ogni scatto compare una volta sola e le stelle si applicano in modo coerente.</li>\n"
                "<li><strong>Controlla sempre l'istogramma:</strong> un'anteprima luminosa su uno schermo molto brillante "
                "può nascondere alte luci bruciate; i metadati di esposizione ti aiutano a decidere quali file recuperare.</li>\n"
                "</ul>\n"
                "<h2>Quando passare ai JPG esportati</h2>\n"
                "<p>Una volta scelti i tuoi scatti migliori con le stelle, puoi aprire solo quelli nel tuo software di "
                "sviluppo oppure esportare rapidamente delle copie di anteprima per il cliente. "
                "Se vuoi approfondire i metadati salvati nei file, leggi "
                '<a href="/it/guides/view-exif-data-photo-info-mac/">come vedere i dati EXIF e info foto su Mac</a>. '
                'Per cambiare estensione o preparare le consegne in blocco, guarda '
                '<a href="/it/guides/batch-convert-heic-to-jpg-mac/">come convertire HEIC in JPG in blocco</a> e '
                '<a href="/it/guides/mac-photo-viewer-like-windows/">visualizzatore foto Mac come Foto di Windows</a>.</p>'
            ),
            "howto": {
                "name": "Come aprire e selezionare file RAW su Mac",
                "steps": [
                    "Apri un file CR3, ARW, NEF o DNG direttamente dalla scheda SD o dalla cartella in Flipic Lens.",
                    "Usa le frecce ← e → per passare da uno scatto all'altro senza importazioni.",
                    "Ingrandisci al 100% sul punto di messa a fuoco per controllare la nitidezza reale.",
                    "Premi i tasti 1–5 per salvare le valutazioni in XMP standard pronte per Lightroom o Capture One.",
                ],
            },
            "faq": [
                [
                    "Quali formati RAW di fotocamera sono supportati su macOS?",
                    "Puoi aprire i formati più diffusi come Canon CR3/CR2, Sony ARW, Nikon NEF, Fujifilm RAF, Olympus ORF e Adobe DNG.",
                ],
                [
                    "Le valutazioni 1–5 stelle vengono modificate dentro il file RAW originale?",
                    "No. Le stelle vengono scritte in un file sidecar XMP accanto al RAW, lasciando il negativo digitale completamente intatto.",
                ],
                [
                    "Lightroom e Capture One riconoscono le stelle assegnate?",
                    "Sì, perché Flipic Lens utilizza il formato standard XMP compatibile con i principali software di fotoritocco.",
                ],
                [
                    "Posso scorrere le coppie RAW+JPG senza vedere ogni foto due volte?",
                    "Sì. Il raggruppamento delle coppie RAW+JPG ti permette di esaminare ogni immagine una sola volta durante la selezione.",
                ],
            ],
            "title_suffix": False,
            "updated": UPDATED,
            "published": UPDATED,
        },
        {
            "path": "/it/guides/fix-wrong-image-extension-mac/",
            "title": "Miniature JPG mancanti su Mac: correggi estensione",
            "short": "Correggi estensioni immagini errate",
            "desc": (
                "File .jpg senza miniatura nel Finder perché in realtà sono PNG o WebP? "
                "Scopri come rilevare e correggere in blocco le estensioni errate gratis su Mac."
            ),
            "summary": "Rileva file JPG che sono in realtà PNG/WebP e rinominali in blocco gratis",
            "body": (
                "<p>Ti è mai capitato di scaricare una cartella di immagini dal web, da un gestionale e-commerce o da "
                "un'app di messaggistica e vedere solo icone generiche al posto delle miniature nel Finder? "
                "Quando provi ad aprirle, Photoshop o Anteprima restituiscono un errore di formato non valido.</p>\n"
                "<p>Spesso il file non è danneggiato: ha semplicemente <strong>l'estensione sbagliata</strong>. "
                "Molti siti servono un'immagine <strong>WebP</strong>, <strong>PNG</strong> o persino <strong>AVIF</strong> "
                "rinominata erroneamente come <code>.jpg</code>. Su macOS questo manda in crisi miniature, Quick Look e "
                "diversi editor.</p>\n"
                "<h2>Come controllare il vero formato di un file nel Terminale</h2>\n"
                "<p>Puoi verificare in un attimo il contenuto reale di un'immagine leggendo la sua firma interna "
                "(i cosiddetti <em>magic bytes</em>) con il comando integrato <code>file</code>:</p>\n"
                "<pre><code>file foto-misteriosa.jpg</code></pre>\n"
                "<p>Se l'output riporta <code>Web/P image</code> oppure <code>PNG image data</code> mentre il file "
                "finisce in <code>.jpg</code>, hai trovato il colpevole. Controllare un'intera cartella a mano è facile "
                "solo con pochi file; se hai decine di immagini miste serve un controllo rapido:</p>\n"
                "<pre><code>for f in *.jpg *.jpeg; do\n  [ -f \"$f\" ] || continue\n  file \"$f\" | grep -viE 'JPEG image' || true\ndone</code></pre>\n"
                "<h2>Come correggere le estensioni sbagliate in blocco (gratis)</h2>\n"
                "<ol>\n"
                "<li><strong>Apri la cartella con <a href=\"/it/\">Flipic Lens</a>:</strong> invece di fermarsi al nome "
                "del file, Flipic Lens riconosce il formato reale dai magic bytes e mostra subito l'immagine correttamente.</li>\n"
                "<li><strong>Rileva le estensioni incoerenti:</strong> se un file <code>.jpg</code> è in realtà un PNG, "
                "WebP o HEIC, puoi individuarlo e rinominarlo con l'estensione giusta senza riconvertire o perdere qualità.</li>\n"
                "<li><strong>Rinomina in sicurezza senza sovrascrivere:</strong> correggi solo l'estensione lasciando "
                "intatti pixel, trasparenza e profili colore.</li>\n"
                "<li><strong>Controlla nel Finder:</strong> appena i file hanno l'estensione corretta (<code>.webp</code>, "
                "<code>.png</code>, <code>.avif</code>), Finder e Quick Look ricreano subito le miniature.</li>\n"
                "</ol>\n"
                f'<figure><img class="shot" src="{SHOTS}browse-01.webp" alt="Cartella di immagini aperta in Flipic Lens che legge il formato reale dai magic bytes" width="1440" height="900" loading="lazy" decoding="async"><figcaption>Flipic Lens legge il formato reale del file e ti permette di sfogliare anche immagini con estensione errata.</figcaption></figure>\n'
                "<h2>Perché succede sempre più spesso sul web</h2>\n"
                "<p>Molti CDN e piattaforme e-commerce distribuiscono automaticamente formati moderni come WebP o AVIF "
                "per velocizzare il caricamento delle pagine, anche quando l'URL pubblico continua a terminare con "
                "<code>.jpg</code>. Quando salvi l'immagine sul Mac, il browser può mantenere la vecchia estensione del "
                "link invece di aggiornarla. Il risultato è una cartella apparentemente piena di JPEG che il Finder non "
                "riesce a mostrare in anteprima e che alcuni programmi aziendali rifiutano in blocco.</p>\n"
                "<h2>Un controllo preventivo prima di archiviare</h2>\n"
                "<p>Se raccogli immagini da fornitori, siti web o chat di gruppo, controllare la corrispondenza tra "
                "estensione e formato reale ti evita brutte sorprese in fase di impaginazione o stampa. Rinomina i file "
                "con la loro vera estensione prima di inserirli in presentazioni Keynote, PDF o librerie condivise con "
                "Windows: così chiunque riceva la cartella potrà aprire tutte le immagini al primo doppio clic.</p>\n"
                "<h2>Rinominare non basta? Converti davvero in JPG</h2>\n"
                "<p>Attenzione: cambiare il nome da <code>foto.jpg</code> a <code>foto.webp</code> risolve l'errore di "
                "apertura su Mac, ma se devi inviare le immagini a un programma o un sito che accetta <em>solo</em> veri "
                "JPEG dovrai esportarle in formato JPG. In quel caso segui la guida su come "
                '<a href="/it/guides/batch-convert-heic-to-jpg-mac/">convertire immagini in JPG in blocco su Mac</a> '
                'oppure <a href="/it/guides/batch-resize-compress-images-mac/">ridimensionare e comprimere immagini offline</a>.</p>\n'
                "<p>Vuoi controllare anche i metadati nascosti all'interno dei file sospetti? Consulta la guida "
                '<a href="/it/guides/view-exif-data-photo-info-mac/">come vedere i dati EXIF e info foto su Mac</a>.</p>'
            ),
            "howto": {
                "name": "Come rilevare e correggere estensioni JPG errate su Mac",
                "steps": [
                    "Esegui il comando file nel Terminale (oppure apri la cartella in Flipic Lens) per leggere il vero formato dai magic bytes.",
                    "Individua i file .jpg che in realtà contengono dati PNG, WebP, HEIC o AVIF.",
                    "Rinomina i file con l'estensione corrispondente al formato reale senza ricodificare i pixel.",
                    "Se ti serve un vero JPG per un portale web, esporta la cartella in JPEG con Conversione in blocco (⇧⌘C).",
                ],
            },
            "faq": [
                [
                    "Perché una foto .jpg si apre nel browser ma non nel Finder o in Photoshop?",
                    "I browser leggono l'intestazione reale del file e ignorano l'estensione. Il Finder e molti editor si fidano invece del suffisso .jpg e falliscono se il contenuto è WebP o PNG.",
                ],
                [
                    "Correggere l'estensione riduce la qualità dell'immagine?",
                    "No. Cambiare solo l'estensione non ricomprime né modifica i pixel originali del file.",
                ],
                [
                    "Come faccio a sapere se un file è corrotto invece di avere l'estensione sbagliata?",
                    "Usa il comando file nomefile.jpg nel Terminale: se mostra un tipo di immagine valido (PNG, WebP, HEIF), il file è sano ma rinominato male; se mostra solo data, potrebbe essere danneggiato.",
                ],
                [
                    "E se devo davvero consegnare file JPEG invece di WebP?",
                    "Dopo averli aperti correttamente in Flipic Lens, premi ⇧⌘C per convertirli in veri file JPEG mantenendo qualità e colori.",
                ],
            ],
            "title_suffix": False,
            "updated": UPDATED,
            "published": UPDATED,
        },
    ]

    return {
        "code": "it",
        "T": T,
        "HOME": HOME,
        "HOME_PRO": HOME_PRO,
        "WAITLIST": WAITLIST,
        "VOICES": VOICES,
        "PRO": PRO,
        "GUIDES_HUB": GUIDES_HUB,
        "GUIDES": GUIDES,
    }
