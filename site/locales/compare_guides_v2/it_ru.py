"""Italian (it) and Russian (ru) editions of Wave 2 comparison & workflow guides (Flipic Lens 1.3.0):
- FastStone Image Viewer & ACDSee alternative for Mac
- Faster RAW culling before Lightroom Classic (XMP sync, no catalog bloat)
- ApolloOne vs Flipic Lens head-to-head
- 24 Film & Style Looks (8 free + GPU Black Mist/Vignette) & custom .cube 3D LUT live preview
- Free 100% focus check (0-key) + H/J/K/A histogram, highlight zebras, focus peaking & camera AF point
"""

GUIDES_ADD = {
    "it": [
        {
            "path": "/it/guides/faststone-acdsee-alternative-mac/",
            "title": "Alternative a FastStone e ACDSee per Mac: confronto 2026",
            "short": "Alternative FastStone e ACDSee",
            "desc": "Passi da Windows a Mac e rimpiangi FastStone o ACDSee? Confronto tra ACDSee Mac, XnView MP e Flipic Lens gratis: frecce, 26 RAW, zoom 100% e batch.",
            "summary": "Confronto pratico tra FastStone, ACDSee Photo Studio per Mac, XnView MP e Flipic Lens per ritrovare su macOS la rapidità di sfoglio e selezione di Windows.",
            "updated": "2026-12-28",
            "published": "2026-12-28",
            "title_suffix": False,
            "body": """<p>Chi passa da Windows a macOS dopo anni di fotografia rimpiange quasi subito due programmi storici: <strong>FastStone Image Viewer</strong> e <strong>ACDSee</strong>. Entrambi avevano reso naturale un flusso essenziale: doppio clic su una foto, scorrimento dell'intera cartella con i tasti freccia, pressione prolungata per verificare la messa a fuoco al 100%, lettura rapida di EXIF e istogramma e conversione in blocco senza importare nulla in un catalogo.</p>
<p>FastStone non ha mai avuto una versione nativa per macOS, mentre ACDSee Photo Studio for Mac è diventato più pesante e oneroso. Qui sotto trovi il confronto diretto con <strong>XnView MP</strong> e con <strong>Flipic Lens</strong>, visualizzatore nativo e open source per Mac.</p>

<h2>FastStone vs ACDSee Mac vs XnView MP vs Flipic Lens</h2>
<table>
<thead><tr><th>Criterio</th><th>FastStone Image Viewer</th><th>ACDSee Photo Studio for Mac</th><th>XnView MP</th><th>Flipic Lens (nativo Mac)</th></tr></thead>
<tbody>
<tr><td>App nativa macOS</td><td>No (solo Windows)</td><td>Sì</td><td>Multipiattaforma (interfaccia Qt)</td><td><strong>Swift / AppKit nativo (~17 MB, avvio istantaneo)</strong></td></tr>
<tr><td>Doppio clic e tasti freccia</td><td>Punto di forza storico</td><td>Passa prima dalla vista browser/archivio</td><td>Supportato, avvio più lento</td><td><strong>Doppio clic e sfoglio immediato con ← →</strong></td></tr>
<tr><td>RAW fotocamera e dischi esterni</td><td>RAW standard</td><td>Supporto RAW, indicizzazione più pesante</td><td>Amplissima lista di formati</td><td><strong>26 formati RAW senza importazione</strong>; 170.000 scatti su disco exFAT in ~2 s</td></tr>
<tr><td>Lente 100% e controllo fuoco</td><td>Tieni premuto clic sinistro</td><td>Zoom 1:1 e istogramma</td><td>Zoom standard</td><td><strong>Tieni premuto <kbd>0</kbd> per zoom 100% sul cursore</strong> + <kbd>H/J/K/A</kbd> gratis (istogramma, zebra, peaking, punto AF)</td></tr>
<tr><td>Filtri, collage e cornici EXIF</td><td>Ritocchi base e provini</td><td>Editor completo + gestione archivio</td><td>Filtri base e strisce</td><td><strong>24 stili pellicola (8 gratis) + Black Mist/Vignetta GPU</strong>, Studio collage e cornici EXIF gratis</td></tr>
<tr><td>Prezzo e licenza</td><td>Gratis uso personale</td><td>Licenza / abbonamento ($99+)</td><td>Gratis uso personale</td><td><strong>Core MIT open source gratis per sempre</strong>; Pro opzionale acquisto unico ($12.99, prova 7 giorni)</td></tr>
</tbody>
</table>

<h2>Quale sostituto scegliere su Mac</h2>
<ul>
<li><strong>Scegli ACDSee Photo Studio for Mac</strong> se cerchi un gestore di archivi completo con sviluppo RAW non distruttivo per sostituire buona parte di Lightroom Classic e accetti un costo superiore.</li>
<li><strong>Scegli XnView MP</strong> se lavori ogni giorno tra Windows, Linux e macOS oppure devi aprire formati grafici datati o di nicchia, pur accettando un'interfaccia Qt meno fluida su Mac.</li>
<li><strong>Scegli Flipic Lens</strong> se vuoi ritrovare la leggerezza immediata di FastStone: doppio clic, frecce tra 26 formati RAW, lente 100% tenendo premuto <kbd>0</kbd>, stelle XMP standard per Lightroom/Capture One, rotazione senza perdita sincronizzata JPG+RAW, OCR offline e conversione in blocco senza alcun database.</li>
</ul>

<figure><img class="shot" src="{{SHOTS}}inspect-suite-en.webp" alt="Suite di ispezione gratuita di Flipic Lens: istogramma RGB live, zebra alte luci, focus peaking e punto AF fotocamera" width="1600" height="992" loading="lazy"><figcaption>Velocità in stile FastStone su macOS con controllo tecnico gratuito H/J/K/A e apertura diretta di 26 formati RAW</figcaption></figure>

<p>Arrivi invece da IrfanView o Honeyview? Leggi anche le guide dedicate <a href="/it/guides/irfanview-for-mac/">Alternative a IrfanView per Mac</a>, <a href="/it/guides/honeyview-bandiview-alternative-mac/">Alternative a Honeyview e BandiView su Mac</a> e <a href="/it/guides/xnview-mp-alternative-mac/">XnView MP vs Flipic Lens</a>.</p>""",
            "faq": [
                (
                    "Esiste una versione ufficiale di FastStone Image Viewer per Mac?",
                    "No. FastStone è sempre rimasto esclusivo per Windows. Su macOS puoi ottenere la stessa rapidità senza catalogo — con tasti freccia, zoom 100% al volo, lettura RAW e strumenti batch — usando Flipic Lens nativo.",
                ),
                (
                    "Flipic Lens ha la lente 100% a pressione come FastStone?",
                    "Sì. Posiziona il cursore sugli occhi del soggetto e tieni premuto il tasto 0 per ingrandire subito al 100% in quel punto; al rilascio torni all'inquadratura intera. Con Opzione + trascinamento puoi anche zoomare in modo fluido dal centro.",
                ),
                (
                    "Quali funzioni tipiche di FastStone sono gratis in Flipic Lens?",
                    "Scorrimento con le frecce, 26 formati RAW, rotazione e ritaglio lossless, conversione in blocco (HEIC/JPG/PNG), stampa provini/PDF multipagina, dati e cornici EXIF, H/J/K/A, 8 stili pellicola e griglie collage sono gratuiti e open source MIT.",
                ),
            ],
        },
        {
            "path": "/it/guides/lightroom-culling-alternative-mac/",
            "title": "Lightroom Classic lento nella selezione? Usa Flipic Lens",
            "short": "Selezione RAW prima di Lightroom",
            "desc": "Stanco di attese, anteprime 1:1 e cataloghi Lightroom enormi? Confronto tra selezione RAW in Lightroom e Flipic Lens con stelle XMP, filtri e collage.",
            "summary": "Non serve abbandonare Lightroom per lo sviluppo colore: scopri come la pre-selezione RAW in Flipic Lens taglia i tempi morti ed evita cataloghi gonfi.",
            "updated": "2026-12-28",
            "published": "2026-12-28",
            "title_suffix": False,
            "body": """<p>Quasi ogni fotografo di matrimoni, eventi o reportage su Mac conosce lo stesso collo di bottiglia: dopo aver scaricato 3.000 file RAW dalla scheda, li importa tutti in <strong>Lightroom Classic</strong>, attende minuti interi per la generazione delle anteprime 1:1, sopporta micro-blocchi a ogni pressione della freccia destra e vede crescere il file <code>.lrcat</code> e la cache delle anteprime di decine di gigabyte a ogni stagione.</p>
<p>Non devi rinunciare a Lightroom per la post-produzione fine e le maschere locali. Spostare però <strong>prima scrematura, anteprime veloci per il cliente e collage</strong> fuori dal catalogo in un visualizzatore nativo senza importazione fa risparmiare ore a ogni servizio.</p>

<h2>Flusso post-scatto: Lightroom Classic vs Flipic Lens</h2>
<table>
<thead><tr><th>Fase di lavoro</th><th>Importare tutto subito in Lightroom Classic</th><th>Pre-selezione in Flipic Lens → sviluppo in Lightroom</th></tr></thead>
<tbody>
<tr><td>Apertura scheda SD / SSD esterno</td><td>Importazione obbligatoria nel catalogo e creazione anteprime standard/1:1</td><td><strong>Zero importazione, zero catalogo</strong>; cartelle da 170.000 foto su SSD exFAT pronte in ~2 s</td></tr>
<tr><td>Sfoglio RAW e controllo nitidezza</td><td>Attesa «Caricamento…» se le anteprime 1:1 non sono ancora pronte</td><td>Sfoglio istantaneo su 26 formati RAW; <strong>tieni premuto <kbd>0</kbd> per fuoco 100% sugli occhi</strong></td></tr>
<tr><td>Raffiche, occhi chiusi e mosso</td><td>Zoom manuale fotogramma per fotogramma</td><td><strong>Apple Vision in locale</strong> raggruppa le raffiche e segnala occhi chiusi e scatti mossi offline</td></tr>
<tr><td>Valutazioni e etichette colore</td><td>Salvate nel catalogo Lightroom (salvo scrittura XMP manuale)</td><td><strong>Scrittura diretta in file sidecar <code>.xmp</code> standard</strong> e tag del Finder: importi solo gli scatti 3★+ e stelle/colori arrivano intatti</td></tr>
<tr><td>Filtri multi-stella e colore</td><td>Barra filtri completa (<code>≥</code> / <code>≤</code> / <code>=</code>)</td><td>Workbench aggiunge <strong>chip multi-selezione <code>★1–★5</code></strong> (es. esportare insieme <code>1★ + 2★</code>), filtro <code>≤ N★</code> valutati ed etichette colore combinate</td></tr>
<tr><td>Anteprime veloci e impaginazioni</td><td>Moduli Sviluppo e Stampa pesanti per consegne lampo</td><td><strong>24 stili pellicola (8 gratis) + Black Mist/Vignetta GPU</strong> e <strong>Studio collage</strong> locale (pixel personalizzati, maschere vettoriali, modelli multipagina)</td></tr>
<tr><td>Costo</td><td>Abbonamento mensile Adobe Fotografia</td><td>Core, stelle XMP e 8 stili gratis (MIT); Pro acquisto unico ($12.99)</td></tr>
</tbody>
</table>

<h2>Un flusso snello in 3 passaggi per matrimoni e reportage</h2>
<ol>
<li><strong>Screma direttamente dall'SSD esterno</strong>: apri la cartella in Flipic Lens (o nel Workbench <kbd>⌥⌘B</kbd>), tieni premuto <kbd>0</kbd> per verificare il fuoco, assegna le stelle con <kbd>1</kbd>–<kbd>5</kbd> e i colori con <kbd>6</kbd>–<kbd>9</kbd>, poi esegui il controllo offline su raffiche e occhi chiusi.</li>
<li><strong>Invia subito qualche anteprima</strong>: premi <kbd>⇧F</kbd> per provare i 24 stili pellicola con Black Mist e Vignetta GPU, oppure invia i migliori allo Studio collage per tavole multipagina e cornici EXIF senza toccare i RAW.</li>
<li><strong>Importa in Lightroom solo gli scatti buoni</strong>: filtra i 3★+ e premi <kbd>⌘E</kbd> oppure importa solo la selezione finale in Lightroom Classic. Il catalogo resta del 70–85% più leggero e la navigazione nello Sviluppo torna reattiva.</li>
</ol>

<figure><img class="shot" src="{{SHOTS}}pro-workbench-en.webp" alt="Pro Workbench di Flipic Lens: cartelle multi-servizio, filtri stelle e colori, pellicola inferiore e pannello EXIF fisso" width="1600" height="992" loading="lazy"><figcaption>Seleziona interi servizi direttamente da dischi esterni scrivendo stelle ed etichette XMP prima ancora di aprire Lightroom</figcaption></figure>

<p>Vuoi confrontare Flipic Lens con altri software dedicati alla selezione RAW? Vedi <a href="/it/guides/photo-mechanic-alternative-mac/">Photo Mechanic vs Flipic Lens</a>, <a href="/it/guides/fastrawviewer-alternative-mac/">FastRawViewer vs Flipic Lens</a> e <a href="/it/guides/cull-before-lightroom/">Come selezionare le foto prima di Lightroom</a>.</p>""",
            "faq": [
                (
                    "Lightroom Classic legge davvero stelle ed etichette create in Flipic Lens?",
                    "Sì. Flipic Lens scrive file sidecar .xmp secondo lo standard Adobe per i RAW (senza mai alterare il RAW) e XMP incorporati per JPEG/HEIC: Lightroom Classic, Adobe Bridge e Capture One leggono automaticamente valutazioni ed etichette colore.",
                ),
                (
                    "Pre-selezionare in Flipic Lens riduce davvero le dimensioni del catalogo Lightroom?",
                    "Sì. Invece di importare 3.000 scatti e generare gigabyte di anteprime 1:1 per fotogrammi scartati, importi solo i 200–400 scatti che intendi davvero sviluppare.",
                ),
                (
                    "Serve la versione Pro per fare pre-selezione RAW prima di Lightroom?",
                    "No per il flusso singolo: sfoglio RAW diretto, zoom 100% con il tasto 0, stelle 1–5 e colori 6–9 in XMP, overlay H/J/K/A, 8 stili pellicola ed esportazione filtrata sono tutti gratuiti nel core open source.",
                ),
            ],
        },
        {
            "path": "/it/guides/apolloone-alternative/",
            "title": "ApolloOne vs Flipic Lens su Mac: confronto diretto 2026",
            "short": "ApolloOne vs Flipic Lens",
            "desc": "Confronto pratico tra ApolloOne e Flipic Lens su Mac: lettura RAW, punti AF, funzioni gratis H/J/K/A, 24 stili pellicola, collage e licenza unica.",
            "summary": "Testa a testa tra ApolloOne e Flipic Lens su macOS: cosa include la versione gratuita, controllo fuoco, filtri pellicola, studio collage e prezzi.",
            "updated": "2026-12-28",
            "published": "2026-12-28",
            "title_suffix": False,
            "body": """<p>Quando si cerca un visualizzatore veloce e nativo per scremare file RAW su macOS, <strong>ApolloOne</strong> e <strong>Flipic Lens</strong> finiscono quasi sempre nello stesso confronto: entrambi girano in modo nativo sul Mac, aprono le cartelle senza catalogo, mostrano il punto AF registrato dalla fotocamera e scrivono valutazioni XMP compatibili con Lightroom.</p>
<p>Dopo qualche giorno d'uso reale emergono però differenze nette su <strong>quante funzioni siano davvero gratuite, pulizia dell'interfaccia, strumenti creativi integrati (stili pellicola, LUT e collage) e trasparenza del prezzo</strong>.</p>

<h2>ApolloOne vs Flipic Lens a confronto</h2>
<table>
<thead><tr><th>Aspetto</th><th>ApolloOne</th><th>Flipic Lens</th></tr></thead>
<tbody>
<tr><td>Cosa è incluso gratis</td><td>Visualizzatore base gratuito; molte funzioni quotidiane (parte di EXIF, RAW avanzato, slideshow, strumenti) richiedono acquisti in-app</td><td><strong>Sfoglio, 26 RAW, ispezione H/J/K/A, 8 stili pellicola, griglie collage, cornici EXIF, conversione/stampa batch e OCR gratis e open source MIT</strong></td></tr>
<tr><td>Controllo fuoco e punto AF</td><td>Mostra punti AF e offre zoom automatico sui volti</td><td><strong>Tieni premuto <kbd>0</kbd> per 100% sul cursore</strong> + <kbd>H/J/K/A</kbd> gratis (istogramma, zebra alte luci, focus peaking, riquadro AF fotocamera)</td></tr>
<tr><td>Cartelle enormi su dischi esterni</td><td>Veloce, basato su cache miniature</td><td>Ottimizzato per dischi esterni exFAT: ~2 s su archivi da 170.000 foto con cache stelle persistente</td></tr>
<tr><td>Confronto multi-foto sincronizzato</td><td>Confronto affiancato in versione a pagamento</td><td>Confronto 2–4 foto nel visualizzatore (<kbd>C</kbd>/<kbd>⇧C</kbd>) e fino a <strong>9 scatti sincronizzati</strong> nel Pro Workbench con istogramma ed EXIF live</td></tr>
<tr><td>Filtri pellicola e LUT 3D .cube</td><td>Nessun sistema filtri pellicola né anteprima LUT .cube</td><td><strong>24 stili pellicola (8 gratis) + Black Mist/Vignetta GPU + importazione LUT 3D .cube</strong> su Visualizzatore, Workbench e Collage</td></tr>
<tr><td>Studio collage e impaginazione</td><td>Solo stampa provini a contatto di base</td><td><strong>Studio collage integrato</strong>: griglie e strisce gratis; Tela libera Pro, dimensioni in pixel, 8 forme vettoriali e modelli multipagina</td></tr>
<tr><td>Prezzo e distribuzione</td><td>Più acquisti in-app / abbonamenti su Mac App Store (pacchetto completo ~$29+)</td><td>Sito ufficiale (notarizzato Apple) e Mac App Store; Pro <strong>acquisto unico $12.99</strong> con prova di 7 giorni senza carta</td></tr>
</tbody>
</table>

<h2>Quale dei due conviene scegliere</h2>
<ul>
<li><strong>Scegli ApolloOne</strong> se dipendi dallo zoom automatico sequenziale sui volti per l'ispezione ritratti o se hai già acquistato in passato la sua licenza completa e preferisci la sua barra densa di comandi.</li>
<li><strong>Scegli Flipic Lens</strong> se desideri una <strong>versione gratuita completa senza blocchi sui controlli H/J/K/A e sui RAW</strong>, un'interfaccia macOS moderna e pulita, e la comodità di avere nella stessa app leggera anche <strong>24 stili pellicola con Black Mist, LUT .cube, Studio collage, cornici EXIF e pulizia offline degli occhi chiusi</strong>.</li>
</ul>

<figure><img class="shot" src="{{SHOTS}}pro-compare-en.webp" alt="Confronto sincronizzato multi-foto nel Pro Workbench di Flipic Lens con pannello EXIF e istogramma" width="1600" height="992" loading="lazy"><figcaption>Sfoglio RAW, ispezione tecnica, confronto sincronizzato fino a 9 scatti, 24 stili pellicola e collage in un'unica app nativa per Mac</figcaption></figure>

<p>Approfondisci le funzioni tecniche nelle guide <a href="/it/guides/check-focus-histogram-zebra-mac/">Verifica fuoco 100%, istogramma, zebra e punto AF su Mac</a> e <a href="/it/guides/compare-photos-side-by-side-mac/">Confrontare foto simili affiancate su Mac</a>.</p>""",
            "faq": [
                (
                    "Sia ApolloOne sia Flipic Lens mostrano il punto di messa a fuoco della fotocamera?",
                    "Sì. In Flipic Lens basta premere A per sovrapporre gratuitamente il riquadro AF registrato dalla fotocamera (EXIF SubjectArea, XMP, Sony e Fujifilm MakerNotes), insieme a H/J/K per istogramma, zebra e focus peaking.",
                ),
                (
                    "Le valutazioni a stelle create in Flipic Lens si leggono in ApolloOne e Lightroom?",
                    "Sì. Tutte e tre le applicazioni utilizzano lo standard XMP per stelle ed etichette colore, quindi il lavoro di selezione rimane pienamente interoperabile.",
                ),
            ],
        },
        {
            "path": "/it/guides/cube-lut-preview-photos-mac/",
            "title": "Anteprima LUT 3D .cube e 24 filtri pellicola su Mac",
            "short": "LUT .cube e 24 stili pellicola",
            "desc": "Applica su Mac 24 stili pellicola (8 gratis) con Black Mist e Vignetta GPU o LUT 3D .cube su Visualizzatore, Workbench e Collage, con export batch.",
            "summary": "Come usare i 24 stili pellicola integrati (8 gratis), gli effetti ottici GPU Black Mist/Vignetta e le LUT 3D .cube in Flipic Lens su Visualizzatore, Workbench e Collage.",
            "updated": "2026-12-28",
            "published": "2026-12-28",
            "title_suffix": False,
            "body": """<p>Se raccogli simulazioni pellicola Fujifilm, profili creativi Sony o LUT 3D <code>.cube</code> esportate da DaVinci Resolve e vuoi provarle subito su una cartella di JPG o RAW — o esportare in blocco una serie già colorata — fino a ieri dovevi creare profili in Lightroom oppure aprire Photoshop fotogramma per fotogramma. In <a href="/it/">Flipic Lens</a> basta premere <kbd>⇧F</kbd> per applicare in tempo reale <strong>24 stili pellicola e le tue LUT 3D <code>.cube</code></strong> in modo 100% non distruttivo, senza mai toccare i file originali.</p>

<figure><img class="shot" src="{{SHOTS}}film-en.webp" alt="Pannello Stili pellicola di Flipic Lens con 24 miniature suddivise per categoria e cursori Intensità, Black Mist, Vignetta, Grana e Halation" width="1600" height="992" loading="lazy"><figcaption>Premi ⇧F per confrontare le 24 miniature generate in tempo reale sulla foto corrente, con cursori GPU Black Mist, Vignetta, Grana e Halation</figcaption></figure>

<h2>24 stili in 5 categorie + Black Mist e Vignetta GPU + LUT .cube</h2>
<table>
<thead><tr><th>Funzione</th><th>Versione gratuita (open source MIT)</th><th>Flipic Lens Pro ($12.99 acquisto unico / prova 7 giorni)</th></tr></thead>
<tbody>
<tr><td>Stili pellicola integrati</td><td><strong>8 stili gratuiti</strong> distribuiti su tutte e 5 le categorie (Ritratto, Pellicola, Retro, Cinema, B/N)</td><td><strong>Tutti i 24 stili</strong> curati a mano nelle 5 categorie</td></tr>
<tr><td>Effetti ottici in tempo reale GPU</td><td><strong>Intensità, Black Mist (diffusione luci), Vignetta, Grana e Halation</strong> inclusi</td><td>Tutti i cursori ottici GPU attivi sia sui 24 stili sia sulle LUT importate</td></tr>
<tr><td>Importazione LUT 3D <code>.cube</code></td><td>Sbloccata durante la prova gratuita di 7 giorni</td><td><strong>Importazione illimitata di file <code>.cube</code></strong> (17 / 33 / 64 / 65 punti; griglie &gt;64 ricampionate automaticamente)</td></tr>
<tr><td>Aree di lavoro supportate</td><td>Visualizzatore singolo + Studio collage standard</td><td><strong>Visualizzatore, Photo Workbench</strong> (Griglia+Anteprima, Singolo, Pellicola, Confronto) e <strong>Studio collage</strong> (intera pagina, Applica a tutte le pagine o eccezione/Originale per singola foto)</td></tr>
<tr><td>Esportazione e salvataggio</td><td>Salva una copia, Esporta (<kbd>⌘S</kbd>) e Conversione in blocco (<kbd>⇧⌘C</kbd>)</td><td>Include anche i <strong>Predefiniti di esportazione Pro (<kbd>⌥⌘1–⌥⌘9</kbd>)</strong> combinabili con cornici EXIF e filigrana</td></tr>
</tbody>
</table>

<h2>Anteprima fluida sull'intero servizio ed export in blocco</h2>
<ol>
<li>Apri una cartella di foto (JPG, HEIC o RAW) e premi <kbd>⇧F</kbd> per aprire il pannello Stili pellicola e LUT; ogni miniatura renderizza in diretta lo scatto attuale.</li>
<li>Scegli uno dei 24 stili nelle 5 categorie oppure carica un file <code>.cube</code>, poi regola <strong>Intensità, Black Mist, Vignetta, Grana e Halation</strong> su GPU.</li>
<li>Scorri l'intera cartella con <kbd>←</kbd> <kbd>→</kbd>: lo stile resta attivo da uno scatto all'altro. Tieni premuto <kbd>\\</kbd> per confrontare al volo l'originale, premi <kbd>G</kbd> per attivare/disattivare l'effetto e <kbd>,</kbd> / <kbd>.</kbd> per passare allo stile precedente o successivo.</li>
<li>Nello <a href="/it/guides/mac-photo-collage-maker-grid-freeform/">Studio collage</a> puoi applicare un look uniforme a tutta la pagina o a tutte le pagine dell'album, lasciando una singola foto in «Mantieni originale» o con uno stile dedicato.</li>
<li>Per consegnare le immagini, usa «Salva una copia…» (EXIF, didascalie e GPS restano intatti) oppure applica lo stile/LUT all'intera selezione in <kbd>⌘S</kbd>, <kbd>⇧⌘C</kbd> o nei predefiniti <a href="/it/pro/">Pro</a>, combinandolo in un solo passaggio con una <a href="/it/guides/exif-photo-frame-mac/">cornice dati EXIF (<kbd>⇧B</kbd>)</a>.</li>
</ol>""",
            "faq": [
                (
                    "Quali formati di LUT 3D .cube sono supportati e gli originali vengono modificati?",
                    "Sono supportate tutte le LUT 3D .cube standard (17, 33, 64 e 65 punti; le tabelle oltre 64 vengono ricampionate automaticamente con alta precisione). L'anteprima è al 100% non distruttiva e non altera mai i tuoi JPEG o RAW.",
                ),
                (
                    "Gli stili pellicola e Black Mist funzionano anche in Workbench e Studio collage?",
                    "Sì. Dalla versione 1.3.0 il sistema dei 24 stili + Black Mist/Vignetta GPU è unificato su Visualizzatore, Photo Workbench (incluso il Confronto multi-foto) e Studio collage, con supporto per stile di pagina, Applica a tutte le pagine e override per singola foto.",
                ),
                (
                    "Video, GIF animate e foto HDR vengono alterati dai filtri?",
                    "No. Flipic Lens esclude automaticamente video, immagini animate e foto HDR per evitare alterazioni indesiderate dello spazio colore.",
                ),
            ],
        },
        {
            "path": "/it/guides/check-focus-histogram-zebra-mac/",
            "title": "Verifica fuoco 100%, istogramma, zebra e punto AF su Mac",
            "short": "Fuoco 100%, istogramma e AF",
            "desc": "Controlla gratis su Mac nitidezza al 100% col tasto 0, istogramma RGB (H), zebra alte luci (J), focus peaking (K) e punto AF (A) prima di Lightroom.",
            "summary": "Guida al controllo tecnico gratuito in Flipic Lens: zoom istantaneo 100% con il tasto 0 e i quattro overlay H/J/K/A per istogramma, zebra, focus peaking e punto AF.",
            "updated": "2026-12-28",
            "published": "2026-12-28",
            "title_suffix": False,
            "body": """<p>Valutare un servizio solo dalle miniature o a schermo intero fa scivolare nel catalogo di sviluppo scatti leggermente fuori fuoco o alte luci bruciate irrecuperabili. D'altra parte, importare centinaia di RAW in Lightroom solo per verificare esposizione e nitidezza spreca tempo prezioso. In <a href="/it/">Flipic Lens</a> puoi controllare nitidezza al 100% tenendo premuto <kbd>0</kbd> e attivare i quattro overlay <kbd>H</kbd>, <kbd>J</kbd>, <kbd>K</kbd> e <kbd>A</kbd> direttamente sulla cartella: <strong>tutto completamente gratis</strong>.</p>

<figure><img class="shot" src="{{SHOTS}}inspect-suite-en.webp" alt="Controllo tecnico gratuito in Flipic Lens: istogramma RGB con percentuali S% e H%, zebra alte luci rosse, focus peaking ciano e riquadro AF verde" width="1600" height="992" loading="lazy"><figcaption>Istogramma RGB live (H), zebra alte luci/ombre (J), focus peaking ciano (K) e punto AF fotocamera (A) attivi insieme senza importazione</figcaption></figure>

<h2>I 5 comandi chiave per il controllo tecnico gratuito</h2>
<table>
<thead><tr><th>Tasto</th><th>Strumento</th><th>A cosa serve durante la selezione</th></tr></thead>
<tbody>
<tr><td>Tieni <kbd>0</kbd></td><td>Lente istantanea al 100% sul cursore</td><td>Punta sugli occhi o sul dettaglio critico e tieni premuto <kbd>0</kbd> per ingrandire al 100% in quel punto esatto; rilascia per tornare subito a tutto schermo.</td></tr>
<tr><td><kbd>H</kbd></td><td>Istogramma RGB e luminanza live</td><td>Mostra le curve RGB + luminanza e le percentuali esatte di ombre chiuse (<code>S %</code>) e alte luci bruciate (<code>H %</code>), indipendentemente dalla luminosità del monitor.</td></tr>
<tr><td><kbd>J</kbd></td><td>Zebra alte luci e ombre</td><td>Evidenzia in rosso obliquo le aree bruciate e in blu le ombre completamente nere: abiti da sposa, neve e cieli in controluce si valutano in un istante.</td></tr>
<tr><td><kbd>K</kbd></td><td>Focus peaking</td><td>Disegna in ciano i bordi ad alto contrasto realmente a fuoco, perfetto per capire al volo lungo una raffica se il piano focale è sulle ciglia o sullo sfondo.</td></tr>
<tr><td><kbd>A</kbd></td><td>Riquadro punto AF fotocamera</td><td>Sovrappone la zona di messa a fuoco agganciata dalla fotocamera allo scatto, aiutando a distinguere un errore di AF dal micromosso.</td></tr>
</tbody>
</table>

<h2>Metadati del punto AF supportati (tasto A)</h2>
<p>Flipic Lens legge in sequenza sia i metadati standard sia i MakerNotes proprietari e riallinea automaticamente riquadro AF, zebra e focus peaking quando ruoti la foto di 90° con <kbd>R</kbd> o <kbd>L</kbd>:</p>
<ul>
<li>EXIF standard <code>SubjectArea</code> (es. iPhone e fotocamere compatibili)</li>
<li>XMP <code>mwg-rs:Regions</code> (aree soggetto e messa a fuoco)</li>
<li>Sony MakerNotes (tag posizione AF <code>0x2027</code>)</li>
<li>Fujifilm MakerNotes (coordinate pixel AF <code>0x1023</code>)</li>
</ul>

<h2>Combina il controllo tecnico con il confronto multi-foto</h2>
<ul>
<li><strong>Zoom fluido e rapido:</strong> oltre a tenere premuto <kbd>0</kbd>, puoi usare <kbd>Opzione</kbd> + trascinamento per ingrandire in modo continuo dal centro.</li>
<li><strong>Confronto affiancato (<kbd>C</kbd> / <kbd>⇧C</kbd>):</strong> metti 2 o 4 scatti fianco a fianco con zoom sincronizzato; per raffiche corpose, <a href="/it/pro/">Pro Workbench</a> confronta fino a 9 foto insieme con scheda EXIF e istogramma RGB live che seguono la foto selezionata.</li>
<li><strong>Zero rallentamenti nello sfoglio:</strong> il calcolo degli overlay gira in background su thread separati e annulla subito i fotogrammi superati mentre scorri rapidamente con le frecce.</li>
</ul>

<p>Continua con le guide <a href="/it/guides/view-raw-files-mac/">Aprire e visualizzare file RAW su Mac</a>, <a href="/it/guides/compare-photos-side-by-side-mac/">Confrontare foto affiancate su Mac</a> e <a href="/it/guides/exif-photo-frame-mac/">Cornici foto con dati EXIF su Mac</a>.</p>""",
            "faq": [
                (
                    "Lente 100% (tasto 0), istogramma, zebra, focus peaking e punto AF sono gratis?",
                    "Sì. Il tasto 0 e tutti e quattro gli overlay tecnici (H, J, K, A) sono completamente gratuiti e fanno parte del core open source MIT di Flipic Lens.",
                ),
                (
                    "Funzionano anche sui file RAW della fotocamera?",
                    "Sì. Istogramma, zebra e focus peaking sono calcolati in tempo reale sull'immagine visualizzata, mentre il riquadro AF legge EXIF e MakerNotes Sony/Fujifilm direttamente dall'intestazione del RAW senza modificare il file.",
                ),
                (
                    "Perché su alcune foto premere A non mostra alcun riquadro AF?",
                    "Scatti in messa a fuoco manuale, alcuni modelli di fotocamera o immagini esportate prive di MakerNotes non salvano coordinate AF. Flipic Lens evita di disegnare riquadri inventati: in quei casi puoi usare il focus peaking (K) e tenere premuto 0 al 100%.",
                ),
            ],
        },
    ],
    "ru": [
        {
            "path": "/ru/guides/faststone-acdsee-alternative-mac/",
            "title": "Альтернатива FastStone и ACDSee для Mac: обзор 2026",
            "short": "Замена FastStone и ACDSee",
            "desc": "Перешли с Windows на Mac и скучаете по FastStone или ACDSee? Сравнение ACDSee Mac, XnView MP и бесплатного Flipic Lens: стрелки, 26 RAW и 100% лупа.",
            "summary": "Подробное сравнение FastStone, ACDSee Photo Studio для Mac, XnView MP и Flipic Lens — как вернуть привычный быстрый просмотр и отбор фото на macOS.",
            "updated": "2026-12-28",
            "published": "2026-12-28",
            "title_suffix": False,
            "body": """<p>После перехода с Windows на Mac фотографы чаще всего скучают по двум программам — <strong>FastStone Image Viewer</strong> и <strong>ACDSee</strong>. Обе стали стандартом благодаря простой логике: двойной клик по файлу, мгновенное листание всей папки стрелками, лупа 100% по удержанию клавиши для проверки резкости, быстрая гистограмма с EXIF и пакетная конвертация без импорта в каталог.</p>
<p>У FastStone так и не появилась версия для macOS, а ACDSee Photo Studio for Mac оказался тяжеловесным и дорогим. Ниже — честное сравнение с <strong>XnView MP</strong> и нативным бесплатным просмотрщиком <strong>Flipic Lens</strong>.</p>

<h2>Сравнение FastStone, ACDSee Mac, XnView MP и Flipic Lens</h2>
<table>
<thead><tr><th>Критерий</th><th>FastStone Image Viewer</th><th>ACDSee Photo Studio for Mac</th><th>XnView MP</th><th>Flipic Lens (нативный Mac)</th></tr></thead>
<tbody>
<tr><td>Нативная поддержка macOS</td><td>Нет (только Windows)</td><td>Есть</td><td>Кроссплатформенный (Qt)</td><td><strong>Нативный Swift / AppKit (~17 МБ, мгновенный старт)</strong></td></tr>
<tr><td>Двойной клик и листание стрелками</td><td>Главная сильная сторона</td><td>Сначала браузер / медиатека</td><td>Есть, но запуск медленнее</td><td><strong>Открыл один кадр и сразу листаешь всю папку ← →</strong></td></tr>
<tr><td>RAW и внешние диски</td><td>Базовые RAW</td><td>Полный RAW, тяжёлая индексация</td><td>Огромный список форматов</td><td><strong>26 форматов RAW без импорта</strong>; 170 000 фото на exFAT-диске за ~2 с</td></tr>
<tr><td>Лупа 100% и контроль фокуса</td><td>Удержание ЛКМ</td><td>Масштаб 1:1 и гистограмма</td><td>Обычное переключение зума</td><td><strong>Удержание <kbd>0</kbd> — 100% масштаб под курсором</strong> + бесплатные <kbd>H/J/K/A</kbd> (гистограмма, зебра, пикинг, точка AF)</td></tr>
<tr><td>Фильтры, коллажи и EXIF-рамки</td><td>Базовая коррекция и контакт-лист</td><td>Полный редактор и каталогизатор</td><td>Простые фильтры и склейка</td><td><strong>24 плёночных фильтра (8 бесплатно) + GPU Black Mist/Виньетка</strong>, Студия коллажей и бесплатные EXIF-рамки</td></tr>
<tr><td>Цена и лицензия</td><td>Бесплатно для дома</td><td>Платно / подписка ($99+)</td><td>Бесплатно для личных задач</td><td><strong>Ядро MIT с открытым кодом бесплатно навсегда</strong>; Pro опционально $12.99 разово (7 дней триала)</td></tr>
</tbody>
</table>

<h2>Какую замену выбрать под ваши задачи</h2>
<ul>
<li><strong>ACDSee Photo Studio for Mac</strong> подойдёт, если вам нужен комбайн «каталог + полноценная проявка RAW» вместо части функций Lightroom Classic и бюджет не критичен.</li>
<li><strong>XnView MP</strong> хорош, если нужна одинаковая программа на Windows, Linux и macOS или приходится открывать редкие старые форматы графики, даже ценой менее отзывчивого интерфейса Qt.</li>
<li><strong>Flipic Lens</strong> — ближайший по мышечной памяти нативный аналог FastStone на Mac: двойной клик, мгновенное листание 26 форматов RAW, лупа 100% по удержанию <kbd>0</kbd>, синхронный поворот JPG+RAW без потерь, стандартные XMP-звёзды для Lightroom/Capture One, офлайн-OCR и пакетный экспорт без баз данных.</li>
</ul>

<figure><img class="shot" src="{{SHOTS}}inspect-suite-en.webp" alt="Бесплатная панель технической проверки Flipic Lens: живая гистограмма RGB, зебра пересветов, фокус-пикинг и точка автофокуса камеры" width="1600" height="992" loading="lazy"><figcaption>Лёгкость в духе FastStone на macOS плюс бесплатные инструменты H/J/K/A и прямое открытие 26 форматов RAW</figcaption></figure>

<p>Если раньше вы пользовались IrfanView или Honeyview, загляните также в обзоры <a href="/ru/guides/irfanview-for-mac/">Альтернативы IrfanView для Mac</a>, <a href="/ru/guides/honeyview-bandiview-alternative-mac/">Замена Honeyview и BandiView на Mac</a> и <a href="/ru/guides/xnview-mp-alternative-mac/">XnView MP или Flipic Lens</a>.</p>""",
            "faq": [
                (
                    "Есть ли официальный FastStone Image Viewer для macOS?",
                    "Нет, FastStone выпускается только для Windows. На Mac аналогичную скорость без каталогов — с листанием стрелками, 100% проверкой фокуса, RAW и пакетными инструментами — даёт нативный Flipic Lens.",
                ),
                (
                    "Есть ли в Flipic Lens мгновенная 100% лупа по удержанию клавиши, как в FastStone?",
                    "Да. Наведите курсор на глаза модели или мелкую деталь и удерживайте клавишу 0 — кадр мгновенно увеличится до 100% именно в этой точке, а при отпускании вернётся к экрану. Option + перетаскивание даёт плавный зум от центра.",
                ),
                (
                    "Какие функции из FastStone бесплатны в Flipic Lens?",
                    "Листание папки стрелками, 26 форматов RAW, поворот и кадрирование без потерь, пакетная конвертация (HEIC/JPG/PNG), печать контакт-листов и PDF, просмотр и рамки EXIF, H/J/K/A, 8 плёночных фильтров, сетки-коллажи и офлайн-OCR полностью бесплатны (лицензия MIT).",
                ),
            ],
        },
        {
            "path": "/ru/guides/lightroom-culling-alternative-mac/",
            "title": "Тормозит отбор в Lightroom Classic? Ускорьте с Flipic Lens",
            "short": "Быстрый отбор до Lightroom",
            "desc": "Устали от импорта, превью 1:1 и раздутых каталогов Lightroom? Сравнение отбора RAW в Lightroom и Flipic Lens: рейтинг XMP, 24 фильтра и коллажи.",
            "summary": "Не обязательно отказываться от цветокоррекции в Lightroom: перенесите первичный отбор RAW, быстрые превью и коллажи в Flipic Lens и ускорьте работу в разы.",
            "updated": "2026-12-28",
            "published": "2026-12-28",
            "title_suffix": False,
            "body": """<p>Почти каждый свадебный, репортажный или тревел-фотограф на Mac сталкивается с одной и той же болью: после съёмки на 2–3 тысячи RAW вы загружаете всю серию в <strong>Lightroom Classic</strong>, ждёте рендера превью 1:1, терпите паузы при каждом нажатии стрелки, а за сезон файл каталога <code>.lrcat</code> вместе с кэшем превью легко съедает десятки и сотни гигабайт SSD.</p>
<p>Оставляйте тонкую проявку, маски и цвет за Lightroom Classic, но <strong>первичный отбор, быструю отправку анонсов и сборку коллажей</strong> гораздо эффективнее вынести в лёгкий просмотрщик без каталога.</p>

<h2>После съёмки: Lightroom Classic vs Flipic Lens</h2>
<table>
<thead><tr><th>Этап работы</th><th>Сразу импортировать всё в Lightroom Classic</th><th>Отбор в Flipic Lens → проявка лучших в Lightroom</th></tr></thead>
<tbody>
<tr><td>Открытие SD-карты / внешнего SSD</td><td>Обязательный импорт в каталог и генерация превью 1:1</td><td><strong>Ноль импорта и без каталога</strong>; exFAT-диск на 170 000 кадров открывается за ~2 с</td></tr>
<tr><td>Листание RAW и проверка резкости</td><td>Задержка «Загрузка…», пока не готовы превью 1:1</td><td>Мгновенное листание 26 форматов RAW; <strong>удержание <kbd>0</kbd> — мгновенный 100% фокус по глазам</strong></td></tr>
<tr><td>Поиск морганий и смаза в сериях</td><td>Ручное увеличение каждого дубля</td><td><strong>Локальный Apple Vision</strong> офлайн группирует серии и помечает закрытые глаза и смаз</td></tr>
<tr><td>Звёзды и цветовые метки</td><td>Хранятся внутри каталога (пока не выгрузите XMP)</td><td><strong>Запись напрямую в стандартные sidecar-файлы <code>.xmp</code></strong> и теги Finder: импортируйте только 3★+, и все рейтинги подхватятся автоматически</td></tr>
<tr><td>Гибкая фильтрация по звёздам</td><td>Классическая панель фильтров (<code>≥</code> / <code>≤</code> / <code>=</code>)</td><td>В Рабочем столе доступны <strong>мультивыбор чипов <code>★1–★5</code></strong> (например, выгрузить вместе <code>1★ + 2★</code>), фильтр <code>≤ N★</code> среди оценённых и цветные метки</td></tr>
<tr><td>Быстрые анонсы и коллажи</td><td>Тяжёлые модули Develop и Print</td><td>Встроены <strong>24 плёночных фильтра (8 бесплатно) + GPU Black Mist/Виньетка</strong> и локальная <strong>Студия коллажей</strong> (точные пиксели, векторные маски, многостраничные шаблоны)</td></tr>
<tr><td>Стоимость</td><td>Ежемесячная подписка Adobe</td><td>Ядро, XMP-звёзды и 8 фильтров бесплатно (MIT); Pro — $12.99 разово</td></tr>
</tbody>
</table>

<h2>Быстрый 3-шаговый процесс для свадеб и репортажей</h2>
<ol>
<li><strong>Отберите серию прямо с внешнего SSD</strong>: откройте папку в Flipic Lens (или в Рабочем столе <kbd>⌥⌘B</kbd>), удерживайте <kbd>0</kbd> для проверки фокуса по глазам, ставьте рейтинг <kbd>1</kbd>–<kbd>5</kbd> и цветовые метки <kbd>6</kbd>–<kbd>9</kbd>, а серии прогоните через офлайн-поиск морганий.</li>
<li><strong>Соберите анонс в день съёмки</strong>: нажмите <kbd>⇧F</kbd> для примерки 24 плёночных фильтров (с Black Mist и виньеткой на GPU) или отправьте удачные кадры в Студию коллажей и EXIF-рамки.</li>
<li><strong>Передайте в Lightroom только отобранное</strong>: отфильтруйте кадры 3★+ и нажмите <kbd>⌘E</kbd> либо импортируйте в Lightroom Classic только папку с лучшими снимками. Каталог останется на 70–85% компактнее и заметно отзывчивее.</li>
</ol>

<figure><img class="shot" src="{{SHOTS}}pro-workbench-en.webp" alt="Рабочий стол Flipic Lens Pro: проекты по папкам, фильтры звёзд и цветовых меток, кинолента и закреплённая панель EXIF" width="1600" height="992" loading="lazy"><figcaption>Отбирайте съёмки напрямую с внешних дисков с записью XMP-звёзд и цветовых меток ещё до запуска Lightroom</figcaption></figure>

<p>Нужно сравнение со специализированными утилитами для отбора? Смотрите <a href="/ru/guides/photo-mechanic-alternative-mac/">Photo Mechanic или Flipic Lens</a>, <a href="/ru/guides/fastrawviewer-alternative-mac/">FastRawViewer или Flipic Lens</a> и <a href="/ru/guides/cull-before-lightroom/">Отбор фотографий до Lightroom на Mac</a>.</p>""",
            "faq": [
                (
                    "Увидит ли Lightroom Classic звёзды и цветовые метки из Flipic Lens?",
                    "Да. Flipic Lens пишет стандартные файлы .xmp рядом с RAW (сами RAW не трогаются) и встроенный XMP в JPEG/HEIC — Lightroom Classic, Adobe Bridge и Capture One считывают рейтинги и цвета автоматически.",
                ),
                (
                    "Действительно ли такой подход избавляет от раздувания каталога Lightroom?",
                    "Да. Вместо импорта 3 000 RAW и генерации гигабайт превью 1:1 для бракованных дублей в каталог попадают только 200–400 лучших кадров под финальную обработку.",
                ),
                (
                    "Обязательно ли покупать Pro для отбора RAW перед Lightroom?",
                    "Нет: просмотр RAW из папки, 100% лупа клавишей 0, XMP-рейтинг 1–5★, цветовые метки 6–9, инструменты H/J/K/A, 8 фильтров и экспорт отфильтрованного есть в бесплатной версии MIT.",
                ),
            ],
        },
        {
            "path": "/ru/guides/apolloone-alternative/",
            "title": "ApolloOne или Flipic Lens для Mac: честное сравнение",
            "short": "ApolloOne vs Flipic Lens",
            "desc": "Сравнение ApolloOne и Flipic Lens на Mac: просмотр RAW, точки автофокуса, бесплатные H/J/K/A, 24 плёночных фильтра, студия коллажей и разовая покупка.",
            "summary": "Очное сравнение ApolloOne и Flipic Lens на macOS: объём бесплатных функций, проверка фокуса, сравнение серий, 24 фильтра, коллажи и цена.",
            "updated": "2026-12-28",
            "published": "2026-12-28",
            "title_suffix": False,
            "body": """<p>При выборе нативного быстрого просмотрщика RAW для Mac в финале почти всегда оказываются <strong>ApolloOne</strong> и <strong>Flipic Lens</strong>. Обе программы написаны нативно под macOS, открывают папки без создания каталога, показывают точку автофокуса камеры и обмениваются XMP-рейтингами с Lightroom.</p>
<p>Но после недели реальной работы заметна существенная разница: <strong>сколько инструментов доступно бесплатно, насколько чист интерфейс и какие творческие задачи (фильтры, LUT, коллажи) закрываются в том же окне</strong>.</p>

<h2>ApolloOne vs Flipic Lens: ключевые отличия</h2>
<table>
<thead><tr><th>Параметр</th><th>ApolloOne</th><th>Flipic Lens</th></tr></thead>
<tbody>
<tr><td>Что доступно бесплатно</td><td>Базовый просмотр бесплатен; многие полезные функции (часть EXIF, расширенный RAW, слайд-шоу, инструменты) закрыты встроенными покупками</td><td><strong>Просмотр, 26 RAW, проверка H/J/K/A, 8 плёночных фильтров, сетки-коллажи, EXIF-рамки, пакетная конвертация/печать и OCR полностью бесплатны (MIT)</strong></td></tr>
<tr><td>Проверка резкости и точка AF</td><td>Показ точек AF и автоприближение к лицам</td><td><strong>Удержание <kbd>0</kbd> — 100% масштаб под курсором</strong> + бесплатные <kbd>H/J/K/A</kbd> (гистограмма, зебра, фокус-пикинг, рамка AF камеры)</td></tr>
<tr><td>Большие папки на внешних дисках</td><td>Быстро, опирается на кэш миниатюр</td><td>Оптимизирован под внешние exFAT-диски: ~2 с на архиве из 170 000 фото с сохранением кэша рейтингов</td></tr>
<tr><td>Синхронное сравнение дублей</td><td>Сравнение кадров в платной версии</td><td>Сравнение 2–4 фото в просмотрщике (<kbd>C</kbd>/<kbd>⇧C</kbd>) и до <strong>9 фото синхронно</strong> в Pro Рабочем столе с живой гистограммой и EXIF</td></tr>
<tr><td>Плёночные фильтры и .cube LUT</td><td>Нет встроенных плёночных стилей и LUT .cube</td><td><strong>24 плёночных и стилевых фильтра (8 бесплатно) + GPU Black Mist/Виньетка + свои 3D LUT .cube</strong> в Просмотрщике, Рабочем столе и Коллаже</td></tr>
<tr><td>Коллажи и макеты</td><td>Только базовый контакт-лист печати</td><td><strong>Студия коллажей</strong>: сетки и склейки бесплатно; в Pro — свободный холст, точные пиксели, 8 векторных масок и многостраничные шаблоны</td></tr>
<tr><td>Цена и каналы</td><td>Несколько покупок / подписок в Mac App Store (полный набор ~$29+)</td><td>Сайт (нотаризован Apple) и Mac App Store; Pro — <strong>$12.99 разово</strong>, 7 дней полного триала без карты</td></tr>
</tbody>
</table>

<h2>Что выбрать именно вам</h2>
<ul>
<li><strong>ApolloOne подойдёт</strong>, если вы активно пользуетесь автоматическим обходом лиц с зумом или уже давно оплатили полный пакет его функций и привыкли к плотному классическому интерфейсу.</li>
<li><strong>Flipic Lens выгоднее</strong>, если вы хотите <strong>полноценную бесплатную базу без ограничений на H/J/K/A и RAW</strong>, современный минималистичный интерфейс macOS и единый инструмент, где рядом с отбором живут <strong>24 плёночных фильтра с Black Mist, LUT .cube, Студия коллажей, EXIF-рамки и офлайн-отсев морганий</strong>.</li>
</ul>

<figure><img class="shot" src="{{SHOTS}}pro-compare-en.webp" alt="Синхронное сравнение серии кадров в Рабочем столе Flipic Lens Pro с панелью EXIF и гистограммой" width="1600" height="992" loading="lazy"><figcaption>Просмотр RAW, техническая проверка, синхронное сравнение до 9 дублей, 24 фильтра и коллажи в одном нативном приложении для Mac</figcaption></figure>

<p>Подробности о проверке резкости и сравнении кадров — в руководствах <a href="/ru/guides/check-focus-histogram-zebra-mac/">Проверка фокуса 100%, гистограмма, зебра и точка AF на Mac</a> и <a href="/ru/guides/compare-photos-side-by-side-mac/">Сравнение похожих фотографий рядом на Mac</a>.</p>""",
            "faq": [
                (
                    "Обе программы умеют показывать точку автофокуса камеры?",
                    "Да. В Flipic Lens клавиша A бесплатно накладывает точку автофокуса из EXIF SubjectArea, XMP и MakerNotes Sony/Fujifilm, а H/J/K включают гистограмму, зебру и фокус-пикинг без оплаты.",
                ),
                (
                    "Совместимы ли рейтинги Flipic Lens с ApolloOne и Lightroom?",
                    "Полностью. Все три программы используют стандарт XMP для звёзд и цветовых меток, поэтому оценки свободно переносятся между ними.",
                ),
            ],
        },
        {
            "path": "/ru/guides/cube-lut-preview-photos-mac/",
            "title": "Предпросмотр .cube 3D LUT и 24 плёночных фильтра на Mac",
            "short": "3D LUT .cube и 24 фильтра",
            "desc": "24 фильтра (8 бесплатно), GPU Black Mist и виньетка, а также свои 3D LUT .cube на Mac в Просмотрщике, Рабочем столе и Коллаже без изменения исходников.",
            "summary": "Как в реальном времени примерять 24 встроенных плёночных фильтра (8 бесплатно), оптические эффекты GPU Black Mist/Виньетка и свои .cube 3D LUT в Flipic Lens 1.3.0.",
            "updated": "2026-12-28",
            "published": "2026-12-28",
            "title_suffix": False,
            "body": """<p>Если у вас собрана коллекция плёночных рецептов Fujifilm, творческих профилей Sony или <code>.cube</code> 3D LUT из DaVinci Resolve и вы хотите сразу увидеть их на целой папке JPG или RAW — а затем пакетно выгрузить готовые снимки — раньше приходилось конвертировать профили для Lightroom или прогонять кадры в Photoshop. В <a href="/ru/">Flipic Lens</a> клавиша <kbd>⇧F</kbd> открывает <strong>24 встроенных плёночных и стилевых фильтра и ваши <code>.cube</code> 3D LUT</strong> в реальном времени, не изменяя ни одного байта исходников.</p>

<figure><img class="shot" src="{{SHOTS}}film-en.webp" alt="Панель плёночных фильтров Flipic Lens: 24 превью по 5 категориям и ползунки Сила, Black Mist, Виньетка, Зерно и Галяция" width="1600" height="992" loading="lazy"><figcaption>Нажмите ⇧F — каждая плитка рендерит текущий кадр в реальном времени, а ползунки GPU управляют Black Mist, виньеткой, зерном и галяцией</figcaption></figure>

<h2>24 фильтра по 5 категориям + GPU Black Mist/Виньетка + свои .cube LUT</h2>
<table>
<thead><tr><th>Возможность</th><th>Бесплатная версия (MIT)</th><th>Flipic Lens Pro ($12.99 разово / 7 дней триала)</th></tr></thead>
<tbody>
<tr><td>Встроенные фильтры</td><td><strong>8 бесплатных фильтров</strong> во всех 5 категориях (Портрет, Плёнка, Ретро, Кино, Ч/Б)</td><td><strong>Все 24 фильтра</strong> ручной настройки в 5 категориях</td></tr>
<tr><td>Оптические GPU-ползунки</td><td><strong>Сила, Black Mist (мягкое свечение), Виньетка, Зерно и Галяция</strong> доступны сразу</td><td>Все GPU-ползунки работают и для 24 фильтров, и для загруженных LUT</td></tr>
<tr><td>Импорт своих 3D LUT <code>.cube</code></td><td>Доступен в течение 7-дневного триала</td><td><strong>Любые стандартные <code>.cube</code> 3D LUT</strong> (17 / 33 / 64 / 65 точек; сетки &gt;64 качественно пересчитываются)</td></tr>
<tr><td>Где работает цветокоррекция</td><td>Просмотрщик + стандартные коллажи</td><td><strong>Просмотрщик, Рабочий стол</strong> (Сетка+Превью, Одиночный, Кинолента, Сравнение) и <strong>Студия коллажей</strong> (на всю страницу, «Применить ко всем страницам» или индивидуальный стиль / «Оставить оригинал» для отдельного кадра)</td></tr>
<tr><td>Экспорт и пресеты</td><td>«Сохранить копию…», Экспорт (<kbd>⌘S</kbd>) и Пакетная конвертация (<kbd>⇧⌘C</kbd>)</td><td>Плюс <strong>Пресеты экспорта Pro (<kbd>⌥⌘1–⌥⌘9</kbd>)</strong> в связке с EXIF-рамкой и водяным знаком</td></tr>
</tbody>
</table>

<h2>Живой предпросмотр всей серии и пакетная выгрузка</h2>
<ol>
<li>Откройте папку с JPG, HEIC или RAW и нажмите <kbd>⇧F</kbd>: в панели появятся живые превью текущего снимка для каждого стиля.</li>
<li>Выберите один из 24 фильтров или загрузите свой файл <code>.cube</code>, затем подстройте <strong>Силу, Black Mist, Виньетку, Зерно и Галяцию</strong> на GPU.</li>
<li>Листайте всю съёмку клавишами <kbd>←</kbd> <kbd>→</kbd> — выбранный стиль сохраняется на следующих кадрах. Удерживайте <kbd>\\</kbd> для сравнения с оригиналом, нажимайте <kbd>G</kbd> для быстрого вкл/выкл и <kbd>,</kbd> / <kbd>.</kbd> для переключения соседних фильтров.</li>
<li>В <a href="/ru/guides/mac-photo-collage-maker-grid-freeform/">Студии коллажей</a> стиль можно задать сразу для всей страницы или всех страниц альбома, а для отдельных фото — переопределить или оставить оригинал.</li>
<li>Для сохранения нажмите «Сохранить копию…» (EXIF, подписи и GPS сохраняются) либо примените фильтр/LUT сразу ко всей выборке в <kbd>⌘S</kbd>, <kbd>⇧⌘C</kbd> или пресетах <a href="/ru/pro/">Pro</a> — в один проход с <a href="/ru/guides/exif-photo-frame-mac/">EXIF-рамкой (<kbd>⇧B</kbd>)</a>.</li>
</ol>""",
            "faq": [
                (
                    "Какие размеры .cube 3D LUT поддерживаются и не портятся ли исходники?",
                    "Поддерживаются стандартные 3D-таблицы .cube на 17, 33, 64 и 65 точек (таблицы выше 64 автоматически ресемплируются под GPU). Предпросмотр полностью недеструктивный — оригиналы JPEG и RAW не изменяются.",
                ),
                (
                    "Работают ли 24 фильтра и Black Mist в Рабочем столе и Студии коллажей?",
                    "Да. В Flipic Lens 1.3.0 система 24 фильтров и GPU-ползунков Black Mist/Виньетка сквозная: она действует в Просмотрщике, Рабочем столе (включая Сравнение) и Студии коллажей с настройкой на страницу, все страницы или отдельный снимок.",
                ),
                (
                    "Накладываются ли фильтры на видео, GIF и HDR-фото?",
                    "Нет. Flipic Lens автоматически пропускает видео, анимированные GIF и HDR-снимки, чтобы избежать искажения цветового пространства.",
                ),
            ],
        },
        {
            "path": "/ru/guides/check-focus-histogram-zebra-mac/",
            "title": "Проверка фокуса 100%, гистограмма, зебра и точка AF на Mac",
            "short": "Фокус 100%, гистограмма, AF",
            "desc": "Бесплатно проверяйте резкость 100% клавишей 0, гистограмму (H), зебру пересветов (J), фокус-пикинг (K) и точку AF камеры (A) на Mac до Lightroom.",
            "summary": "Техническая проверка кадров в Flipic Lens бесплатно: мгновенный 100% зум клавишей 0 и четыре наложения H/J/K/A для гистограммы, зебры, пикинга и точки автофокуса.",
            "updated": "2026-12-28",
            "published": "2026-12-28",
            "title_suffix": False,
            "body": """<p>Если отбирать съёмку только по миниатюрам или общему плану, в рабочий каталог легко проскакивают кадры с лёгким промахом по фокусу или невосстановимыми пересветами. Импортировать сотни RAW в Lightroom только ради проверки резкости и экспозиции слишком долго. В <a href="/ru/">Flipic Lens</a> вы проверяете 100% масштаб удержанием <kbd>0</kbd> и включаете четыре технических слоя <kbd>H</kbd>, <kbd>J</kbd>, <kbd>K</kbd> и <kbd>A</kbd> прямо в папке — <strong>все инструменты полностью бесплатны</strong>.</p>

<figure><img class="shot" src="{{SHOTS}}inspect-suite-en.webp" alt="Техническая проверка в Flipic Lens: гистограмма RGB с процентами S% и H%, красная зебра пересветов, бирюзовый фокус-пикинг и зелёная рамка AF" width="1600" height="992" loading="lazy"><figcaption>Живая RGB-гистограмма (H), зебра пересветов и теней (J), фокус-пикинг (K) и точка автофокуса камеры (A) прямо в окне просмотра</figcaption></figure>

<h2>Пять клавиш для бесплатной технической проверки</h2>
<table>
<thead><tr><th>Клавиша</th><th>Инструмент</th><th>Как помогает при отборе</th></tr></thead>
<tbody>
<tr><td>Удерживать <kbd>0</kbd></td><td>Мгновенная лупа 100% под курсором</td><td>Наведите указатель на глаза или важную деталь и удерживайте <kbd>0</kbd> для 100% увеличения в этой точке; отпустите клавишу — кадр сразу вернётся в окно.</td></tr>
<tr><td><kbd>H</kbd></td><td>Живая гистограмма RGB и яркости</td><td>Показывает кривые RGB + яркость и точный процент проваленных теней (<code>S %</code>) и пересветов (<code>H %</code>) — яркость экрана больше не обманет глаз.</td></tr>
<tr><td><kbd>J</kbd></td><td>Зебра пересветов и глубоких теней</td><td>Помечает выбитые света красной штриховкой, а провалы в чёрный — синей: свадебное платье, снег и контровое небо оцениваются за долю секунды.</td></tr>
<tr><td><kbd>K</kbd></td><td>Фокус-пикинг (Focus Peaking)</td><td>Подсвечивает бирюзовым самые резкие контрастные контуры, чтобы в серии сразу видеть, легла ли резкость на ресницы, ухо или фон.</td></tr>
<tr><td><kbd>A</kbd></td><td>Точка автофокуса камеры (AF Point)</td><td>Отображает зону фокусировки, зафиксированную камерой в момент съёмки — легко отличить промах автофокуса от смаза.</td></tr>
</tbody>
</table>

<h2>Какие метаданные точки AF (A) поддерживаются</h2>
<p>Flipic Lens последовательно читает стандартные и фирменные метаданные автофокуса, а при повороте снимка на 90° (<kbd>R</kbd> / <kbd>L</kbd>) автоматически поворачивает рамку AF, зебру и фокус-пикинг вместе с кадром:</p>
<ul>
<li>Стандартный тег EXIF <code>SubjectArea</code> (iPhone и совместимые камеры)</li>
<li>XMP <code>mwg-rs:Regions</code> (области объекта и фокусировки)</li>
<li>Sony MakerNotes (тег позиции автофокуса <code>0x2027</code>)</li>
<li>Fujifilm MakerNotes (пиксельные координаты фокуса <code>0x1023</code>)</li>
</ul>

<h2>В паре с плавным зумом и сравнением дублей</h2>
<ul>
<li><strong>Гибкое масштабирование:</strong> помимо удержания <kbd>0</kbd>, используйте <kbd>Option</kbd> + перетаскивание мышью для плавного зума от центра.</li>
<li><strong>Сравнение рядом (<kbd>C</kbd> / <kbd>⇧C</kbd>):</strong> сравнивайте 2 или 4 кадра синхронно с общим зумом; для длинных серий в <a href="/ru/pro/">Рабочем столе Pro</a> доступно сравнение до 9 снимков на одном экране с живой карточкой EXIF и гистограммой активного кадра.</li>
<li><strong>Без тормозов при листании:</strong> расчёт всех слоёв идёт асинхронно в фоновых потоках и мгновенно отменяется при быстром перелистывании стрелками.</li>
</ul>

<p>Полезно рядом: <a href="/ru/guides/view-raw-files-mac/">Как быстро открывать RAW на Mac</a>, <a href="/ru/guides/compare-photos-side-by-side-mac/">Сравнение фото рядом на Mac</a> и <a href="/ru/guides/exif-photo-frame-mac/">Рамки с параметрами EXIF на Mac</a>.</p>""",
            "faq": [
                (
                    "Лупа 100% (клавиша 0), гистограмма, зебра, фокус-пикинг и точка AF бесплатны?",
                    "Да. Клавиша 0 и все четыре технических наложения (H, J, K, A) полностью бесплатны и входят в открытое ядро Flipic Lens (MIT).",
                ),
                (
                    "Работают ли эти инструменты с RAW-файлами камер?",
                    "Да. Гистограмма, зебра и пикинг рассчитываются в реальном времени по отображаемому изображению, а точка AF читается из EXIF и MakerNotes Sony/Fujifilm прямо в заголовке RAW без изменения файла.",
                ),
                (
                    "Почему на некоторых фото нажатие A не показывает рамку автофокуса?",
                    "При ручной фокусировке, в отдельных режимах съёмки или после экспорта с удалёнными MakerNotes координаты AF в файле отсутствуют. Flipic Lens не рисует фиктивную рамку — в таких случаях используйте фокус-пикинг (K) и удержание 0 на 100%.",
                ),
            ],
        },
    ],
}
