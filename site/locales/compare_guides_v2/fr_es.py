"""French (fr) and Spanish (es) editions of Wave 2 comparison guides:
- FastStone Image Viewer & ACDSee alternative for Mac (fr + es)
- Lightroom Classic culling & filter companion / alternative (fr + es)
"""

GUIDES_ADD = {
    "fr": [
        {
            "path": "/fr/guides/faststone-acdsee-alternative-mac/",
            "title": "Alternative à FastStone et ACDSee sur Mac (2026)",
            "short": "FastStone et ACDSee sur Mac",
            "desc": "Passé sur Mac et nostalgique de FastStone ou ACDSee ? Comparez ACDSee Mac, XnView MP et Flipic Lens : flèches, 26 RAW, loupe 100 % et export par lot.",
            "summary": "Comparatif pratique entre FastStone, ACDSee Photo Studio for Mac, XnView MP et Flipic Lens pour retrouver un visionnage rapide sur macOS.",
            "updated": "2026-12-28",
            "published": "2026-12-28",
            "title_suffix": False,
            "body": """<p>Quand on passe de Windows à macOS, deux utilitaires photo reviennent presque toujours dans la liste des regrets : <strong>FastStone Image Viewer</strong> et <strong>ACDSee</strong>. Tous deux reposent sur le même réflexe immédiat : double-cliquer sur un fichier, parcourir tout le dossier aux touches fléchées, maintenir un bouton pour vérifier la netteté à 100 %, jeter un œil à l’EXIF et à l’histogramme, puis convertir un lot sans jamais importer dans une base de données.</p>
<p>FastStone n’a jamais eu de version macOS, et ACDSee Photo Studio for Mac reste plus lourd et nettement plus coûteux. Voici un comparatif direct avec <strong>XnView MP</strong> et la visionneuse native open source <strong>Flipic Lens</strong>.</p>

<h2>FastStone vs ACDSee Mac vs XnView MP vs Flipic Lens</h2>
<table>
<thead><tr><th>Critère</th><th>FastStone Image Viewer</th><th>ACDSee Photo Studio for Mac</th><th>XnView MP</th><th>Flipic Lens (natif Mac)</th></tr></thead>
<tbody>
<tr><td>Application native macOS</td><td>Non (Windows uniquement)</td><td>Oui</td><td>Multiplateforme (Qt)</td><td><strong>Natif Swift / AppKit (~17 Mo, ouverture instantanée)</strong></td></tr>
<tr><td>Double-clic et touches fléchées</td><td>Point fort historique</td><td>Flux centré sur l’explorateur</td><td>Pris en charge, démarrage plus lent</td><td><strong>Un double-clic suffit pour parcourir tout le dossier aux flèches</strong></td></tr>
<tr><td>RAW appareil et disques externes</td><td>RAW courants pris en charge</td><td>RAW complet, indexation plus lourde</td><td>Très large liste de formats</td><td><strong>26 formats RAW sans import</strong> ; dossier exFAT de 170 000 photos ouvert en ~2 s</td></tr>
<tr><td>Loupe 100 % au maintien</td><td>Maintien clic gauche</td><td>Zoom 1:1 et histogramme</td><td>Bascule de zoom classique</td><td><strong>Maintenir <kbd>0</kbd> pour vérifier le point à 100 % sous le curseur</strong> + aides gratuites <kbd>H/J/K/A</kbd> (histogramme, zébras, peaking, point AF)</td></tr>
<tr><td>Filtres, collage et cadres EXIF</td><td>Retouches simples et planche-contact</td><td>Éditeur complet + gestionnaire DAM</td><td>Filtres et bandes basiques</td><td><strong>24 rendus argentiques (8 gratuits + Black Mist / vignettage)</strong>, Studio Collage et cadres photo EXIF gratuits</td></tr>
<tr><td>Tarif et licence</td><td>Gratuit (usage personnel)</td><td>Payant / abonnement (99 $+)</td><td>Gratuit (usage personnel)</td><td><strong>Cœur gratuit open source MIT</strong> ; option Pro en achat unique ($12.99, essai 7 jours)</td></tr>
</tbody>
</table>

<h2>Quelle alternative choisir sur Mac ?</h2>
<ul>
<li><strong>Choisissez ACDSee Photo Studio for Mac</strong> si vous recherchez un gestionnaire d’actifs complet doublé d’un développeur RAW non destructif pour remplacer Lightroom Classic.</li>
<li><strong>Choisissez XnView MP</strong> si vous travaillez à la fois sous Windows, Linux et macOS ou si vous devez ouvrir des formats graphiques anciens très rares.</li>
<li><strong>Choisissez Flipic Lens</strong> si ce qui vous manque avant tout dans FastStone, c’est la légèreté immédiate : double-clic, défilement fluide des RAW aux flèches, maintien de <kbd>0</kbd> pour contrôler la mise au point à 100 %, notation XMP standard pour Lightroom/Capture One, conversion par lot HEIC/JPG et impression de planches-contacts sans catalogue.</li>
</ul>

<figure><img class="shot" src="{{SHOTS}}inspect-suite-en.webp" alt="Suite de contrôle gratuite de Flipic Lens : histogramme en direct, zébras de surexposition, focus peaking et point AF appareil" width="1600" height="992" loading="lazy"><figcaption>La vivacité de FastStone sur macOS, enrichie des aides de contrôle gratuites H/J/K/A et de 26 formats RAW natifs</figcaption></figure>

<p>Vous utilisiez plutôt IrfanView ou Honeyview sous Windows ? Consultez aussi nos comparatifs <a href="/fr/guides/irfanview-for-mac/">alternatives à IrfanView sur Mac</a> et <a href="/fr/guides/honeyview-bandiview-alternative-mac/">alternative à Honeyview / Bandiview sur Mac</a>.</p>""",
            "faq": [
                ("Existe-t-il une version officielle de FastStone Image Viewer pour Mac ?", "Non. FastStone Image Viewer reste exclusivement disponible sur Windows. Flipic Lens reprend sur macOS le même esprit de parcours instantané par dossiers, de loupe 100 %, de lecture RAW et d’outils par lot en application native."),
                ("Flipic Lens propose-t-il le contrôle de netteté à 100 % en maintenant une touche comme FastStone ?", "Oui. Placez le curseur sur un œil ou un détail et maintenez la touche 0 pour zoomer instantanément à 100 % à cet endroit ; relâchez pour revenir à la vue ajustée. Option + glisser permet aussi un zoom continu depuis le centre."),
                ("Flipic Lens est-il gratuit comme FastStone ?", "Tout le cœur de l’application — navigation aux flèches, 26 formats RAW, aides H/J/K/A, 8 rendus argentiques, grilles et bandes standard dans Studio Collage, cadres EXIF, conversion par lot, planches-contacts et OCR hors ligne — est gratuit à vie et open source MIT."),
            ],
        },
        {
            "path": "/fr/guides/lightroom-culling-alternative-mac/",
            "title": "Lightroom Classic trop lent au tri ? Associez Flipic Lens",
            "short": "Tri photo avant Lightroom",
            "desc": "Marre d’attendre les aperçus 1:1 de Lightroom Classic ? Comparez le tri dans Lightroom vs Flipic Lens : zéro import, étoiles XMP, 24 filtres et collage.",
            "summary": "Gardez Lightroom pour l’étalonnage tout en allégeant votre catalogue : comparez le pré-tri RAW, les 24 rendus argentiques et les collages locaux dans Flipic Lens.",
            "updated": "2026-12-28",
            "published": "2026-12-28",
            "title_suffix": False,
            "body": """<p>Demandez à n’importe quel photographe de mariage, d’événement ou de voyage sur Mac ce qui ralentit le plus son après-reportage : presque tous pointent la même étape. Importer 3 000 RAW d’un coup dans <strong>Lightroom Classic</strong>, attendre le rendu des aperçus 1:1, voir le catalogue <code>.lrcat</code> et son cache enfler de dizaines de gigaoctets, puis subir un temps de chargement à chaque pression sur la flèche droite.</p>
<p>Inutile d’abandonner Lightroom pour la retouche colorimétrique. Il suffit de sortir le <strong>premier tri, les aperçus rapides pour clients et les collages</strong> hors de Lightroom vers une visionneuse native sans import pour gagner plusieurs heures par reportage et garder un catalogue léger.</p>

<h2>Après le shooting : Lightroom Classic vs Flipic Lens</h2>
<table>
<thead><tr><th>Étape du flux</th><th>Tout importer dans Lightroom Classic</th><th>Pré-tri dans Flipic Lens → retouche dans Lightroom</th></tr></thead>
<tbody>
<tr><td>Ouvrir la carte SD ou le SSD externe</td><td>Importation obligatoire dans le catalogue et création d’aperçus standard / 1:1</td><td><strong>Zéro import, zéro catalogue</strong> ; disque exFAT de 170 000 photos ouvert en ~2 s</td></tr>
<tr><td>Défilement RAW aux flèches et mise au point</td><td>Latence de chargement tant que les aperçus 1:1 ne sont pas générés</td><td>Passage instantané sur 26 formats RAW ; <strong>maintenir <kbd>0</kbd> pour vérifier le point sur l’œil à 100 %</strong></td></tr>
<tr><td>Rafales, yeux fermés et images floues</td><td>Zoom et comparaison manuels image par image</td><td><strong>Apple Vision en local</strong> regroupe les rafales et repère les yeux fermés ou flous hors ligne</td></tr>
<tr><td>Étoiles et libellés de couleur</td><td>Stockés dans le catalogue Lightroom sauf écriture manuelle en XMP</td><td><strong>Écrits directement dans les fichiers annexes <code>.xmp</code> standard</strong> et tags Finder ; importez seulement vos 3★+ et toutes les notes suivent</td></tr>
<tr><td>Filtres combinés étoiles + couleurs</td><td>Barre de filtres complète (<code>≥</code> / <code>≤</code> / <code>=</code>)</td><td>L’Atelier Pro ajoute la <strong>sélection multiple par puces <code>★1–★5</code></strong> (ex. exporter <code>1★ + 2★</code> ensemble), le filtre <code>≤ N★</code> et les libellés de couleur</td></tr>
<tr><td>Aperçus rapides et planches clients</td><td>Modules Développement + Impression plus lourds</td><td><strong>24 rendus argentiques intégrés (8 gratuits) + Black Mist / vignettage</strong> et <strong>Studio Collage</strong> local (dimensions en pixels sur mesure, masques vectoriels, modèles réutilisables)</td></tr>
<tr><td>Coût</td><td>Abonnement Adobe mensuel</td><td>Cœur visionneuse + étoiles XMP + 8 filtres gratuits (MIT) ; Pro en achat unique ($12.99, essai 7 jours)</td></tr>
</tbody>
</table>

<h2>Un flux mariage et voyage en 3 étapes sans lourdeur</h2>
<ol>
<li><strong>Trier directement sur le SSD externe</strong> : ouvrez le dossier du reportage dans Flipic Lens (ou dans l’Atelier Pro <kbd>⌥⌘B</kbd>), maintenez <kbd>0</kbd> pour vérifier la netteté sur les yeux, notez avec <kbd>1</kbd>–<kbd>5</kbd>, appliquez les couleurs avec <kbd>6</kbd>–<kbd>9</kbd> et lancez le tri hors ligne des yeux fermés sur vos rafales.</li>
<li><strong>Envoyer des aperçus le jour même</strong> : appuyez sur <kbd>⇧F</kbd> pour essayer 24 rendus argentiques (avec Black Mist et vignettage GPU) ou envoyez vos favoris dans Studio Collage pour monter des planches multipages et des cadres EXIF en quelques minutes.</li>
<li><strong>N’importer que les photos retenues dans Lightroom Classic</strong> : filtrez sur 3★ et plus, puis appuyez sur <kbd>⌘E</kbd> (ou n’importez que le dossier sélectionné). Votre catalogue Lightroom reste 70 à 85 % plus compact et sensiblement plus réactif.</li>
</ol>

<figure><img class="shot" src="{{SHOTS}}pro-workbench-en.webp" alt="Atelier Pro de Flipic Lens : dossiers multi-projets, filtres par étoiles et couleurs, bande de vignettes et panneau Infos photo ancré" width="1600" height="992" loading="lazy"><figcaption>Triez vos reportages directement sur disque externe avec étoiles et libellés XMP avant même d’ouvrir Lightroom</figcaption></figure>

<p>Vous hésitez aussi avec un outil de tri dédié ? Consultez nos comparatifs <a href="/fr/guides/photo-mechanic-alternative-mac/">Photo Mechanic vs Flipic Lens</a> et <a href="/fr/guides/fastrawviewer-alternative-mac/">FastRawViewer vs Flipic Lens</a>.</p>""",
            "faq": [
                ("Lightroom Classic lit-il les étoiles et couleurs attribuées dans Flipic Lens ?", "Oui. Flipic Lens écrit des fichiers annexes .xmp conformes au standard Adobe pour les RAW (sans jamais altérer le RAW) et du XMP intégré pour les JPEG/HEIC : Lightroom Classic, Bridge et Capture One récupèrent automatiquement étoiles et couleurs."),
                ("Le pré-tri dans Flipic Lens évite-t-il vraiment de faire gonfler le catalogue Lightroom ?", "Oui. Au lieu d’importer 3 000 RAW et de générer des gigaoctets d’aperçus 1:1 pour des rafales écartées, vous n’importez dans Lightroom que les 200 à 400 images retenues pour l’étalonnage."),
                ("Faut-il payer la version Pro pour pré-trier avant Lightroom ?", "Non. La lecture de dossiers RAW, la loupe 100 % sur la touche 0, les notes 1–5★ et couleurs 6–9 en XMP, les aides gratuites H/J/K/A, 8 rendus argentiques et l’export filtré sont tous inclus dans le cœur gratuit open source MIT."),
            ],
        },
    ],
    "es": [
        {
            "path": "/es/guides/faststone-acdsee-alternative-mac/",
            "title": "Alternativa a FastStone y ACDSee para Mac (2026)",
            "short": "FastStone y ACDSee en Mac",
            "desc": "¿Echas de menos FastStone o ACDSee en Mac? Compara ACDSee Mac, XnView MP y Flipic Lens gratis: flechas, 26 RAW, lupa al 100 % y exportación por lotes.",
            "summary": "Comparativa práctica entre FastStone, ACDSee Photo Studio for Mac, XnView MP y Flipic Lens para recuperar la agilidad al ver y elegir fotos en macOS.",
            "updated": "2026-12-28",
            "published": "2026-12-28",
            "title_suffix": False,
            "body": """<p>Entre quienes pasan de Windows a macOS, hay dos programas que casi todos los fotógrafos echan de menos desde el primer día: <strong>FastStone Image Viewer</strong> y <strong>ACDSee</strong>. Ambos se ganaron esa fidelidad con una promesa muy directa: hacer doble clic en un archivo, recorrer toda la carpeta con las flechas, mantener pulsado para comprobar el foco al 100 %, consultar EXIF e histograma y convertir por lotes sin importar nada a una base de datos.</p>
<p>FastStone nunca ha lanzado versión para macOS, y ACDSee Photo Studio for Mac resulta más pesado y caro. Así quedan frente a frente con <strong>XnView MP</strong> y el visor nativo de código abierto <strong>Flipic Lens</strong>.</p>

<h2>FastStone vs ACDSee Mac vs XnView MP vs Flipic Lens</h2>
<table>
<thead><tr><th>Aspecto</th><th>FastStone Image Viewer</th><th>ACDSee Photo Studio for Mac</th><th>XnView MP</th><th>Flipic Lens (nativo Mac)</th></tr></thead>
<tbody>
<tr><td>App nativa de macOS</td><td>No (solo Windows)</td><td>Sí</td><td>Multiplataforma (Qt)</td><td><strong>Nativo en Swift / AppKit (~17 MB, apertura al instante)</strong></td></tr>
<tr><td>Doble clic y teclas de flecha</td><td>Su mayor seña de identidad</td><td>Flujo centrado en el navegador</td><td>Compatible, arranque más lento</td><td><strong>Doble clic en una foto y recorrido fluido de toda la carpeta con ← →</strong></td></tr>
<tr><td>RAW de cámara y discos externos</td><td>Buen soporte de RAW habituales</td><td>RAW completo, indexado más pesado</td><td>Lista amplísima de formatos</td><td><strong>26 formatos RAW sin importar</strong>; carpeta exFAT de 170 000 fotos abierta en ~2 s</td></tr>
<tr><td>Lupa al 100 % al mantener pulsado</td><td>Mantener clic izquierdo</td><td>Zoom 1:1 e histograma</td><td>Conmutador de zoom clásico</td><td><strong>Mantener <kbd>0</kbd> para ver el 100 % exacto bajo el cursor</strong> + ayudas gratis <kbd>H/J/K/A</kbd> (histograma, cebras, peaking y punto AF)</td></tr>
<tr><td>Filtros, collage y marcos EXIF</td><td>Ajustes básicos y hoja de contacto</td><td>Editor completo + gestor DAM</td><td>Filtros y tiras básicas</td><td><strong>24 estilos de película (8 gratis + Black Mist / viñeta)</strong>, Estudio de collage y marcos EXIF gratuitos</td></tr>
<tr><td>Precio y licencia</td><td>Gratis para uso personal</td><td>Pago / suscripción ($99+)</td><td>Gratis para uso personal</td><td><strong>Núcleo gratuito de código abierto MIT</strong>; Pro opcional en pago único ($12.99, prueba de 7 días)</td></tr>
</tbody>
</table>

<h2>¿Qué alternativa encaja mejor con tu forma de trabajar?</h2>
<ul>
<li><strong>Elige ACDSee Photo Studio for Mac</strong> si buscas un gestor completo de biblioteca con revelado RAW no destructivo para sustituir a Lightroom Classic.</li>
<li><strong>Elige XnView MP</strong> si necesitas exactamente la misma app en Windows, Linux y macOS o abres formatos gráficos heredados poco frecuentes.</li>
<li><strong>Elige Flipic Lens</strong> si lo que realmente extrañas de FastStone es esa sensación ligera e inmediata: doble clic, pasar archivos RAW con flechas, mantener <kbd>0</kbd> para comprobar el enfoque al 100 %, escribir estrellas XMP estándar para Lightroom o Capture One y convertir lotes HEIC/JPG o imprimir hojas de contacto sin catálogos.</li>
</ul>

<figure><img class="shot" src="{{SHOTS}}inspect-suite-en.webp" alt="Suite gratuita de inspección de Flipic Lens: histograma en vivo, cebras de altas luces, focus peaking y punto AF de la cámara" width="1600" height="992" loading="lazy"><figcaption>Agilidad al estilo FastStone en macOS con superposiciones gratuitas H/J/K/A y 26 formatos RAW nativos</figcaption></figure>

<p>¿Vienes más bien de IrfanView o Honeyview? Revisa también nuestras guías de <a href="/es/guides/irfanview-for-mac/">alternativas a IrfanView para Mac</a> y <a href="/es/guides/honeyview-bandiview-alternative-mac/">alternativa a Honeyview / Bandiview en Mac</a>.</p>""",
            "faq": [
                ("¿Existe una versión oficial de FastStone Image Viewer para Mac?", "No. FastStone Image Viewer solo existe para Windows. Flipic Lens traslada a macOS de forma nativa esa misma navegación instantánea por carpetas, lupa al 100 %, soporte RAW y herramientas por lotes."),
                ("¿Tiene Flipic Lens la lupa al 100 % al mantener pulsado como FastStone?", "Sí. Coloca el puntero sobre un ojo o detalle y mantén pulsada la tecla 0 para acercar al 100 % en ese punto; al soltar vuelve al encuadre completo. También puedes usar Option + arrastrar para hacer zoom fluido desde el centro."),
                ("¿Es Flipic Lens gratis como FastStone?", "Todo el núcleo —navegación con flechas, 26 formatos RAW, ayudas H/J/K/A, 8 estilos de película, cuadrículas y tiras estándar en Estudio de collage, marcos EXIF, conversión por lotes, impresión en hoja de contacto y OCR sin conexión— es gratis para siempre y de código abierto MIT."),
            ],
        },
        {
            "path": "/es/guides/lightroom-culling-alternative-mac/",
            "title": "¿Lightroom lento al elegir fotos? Combínalo con Flipic Lens",
            "short": "Selección rápida pre-Lightroom",
            "desc": "¿Cansado de importar miles de RAW en Lightroom Classic? Compara la selección en Lightroom vs Flipic Lens: sin catálogo, estrellas XMP y 24 estilos.",
            "summary": "Conserva Lightroom para el revelado fino, pero evita inflar tu catálogo: compara la preselección RAW, los 24 estilos de película y los collages locales en Flipic Lens.",
            "updated": "2026-12-28",
            "published": "2026-12-28",
            "title_suffix": False,
            "body": """<p>Pregunta a cualquier fotógrafo de bodas, eventos o viajes en Mac qué parte del trabajo le hace perder más tiempo al volver de una sesión y la respuesta casi siempre coincide: importar 3 000 archivos RAW de golpe en <strong>Lightroom Classic</strong>, esperar a que genere las previsualizaciones 1:1, ver cómo el catálogo <code>.lrcat</code> y su caché engordan decenas de gigabytes y sufrir pausas cada vez que pulsas la flecha derecha.</p>
<p>No hace falta abandonar Lightroom para el ajuste de color. Basta con sacar la <strong>primera selección, los adelantos rápidos y los collages para clientes</strong> a un visor nativo sin importación para ahorrar horas en cada reportaje y mantener tu catálogo ligero.</p>

<h2>Flujo tras la sesión: Lightroom Classic vs Flipic Lens</h2>
<table>
<thead><tr><th>Paso del flujo</th><th>Importar todo en Lightroom Classic</th><th>Preselección en Flipic Lens → edición en Lightroom</th></tr></thead>
<tbody>
<tr><td>Abrir tarjeta SD o SSD externo</td><td>Obliga a importar al catálogo y generar vistas previas estándar / 1:1</td><td><strong>Cero importación, cero catálogo</strong>; discos exFAT de 170 000 fotos se abren en ~2 s</td></tr>
<tr><td>Pasar RAW con flechas y comprobar foco</td><td>Breve pausa de carga si las vistas 1:1 aún no terminaron</td><td>Avance instantáneo en 26 formatos RAW; <strong>mantén <kbd>0</kbd> para comprobar el enfoque en el ojo al 100 %</strong></td></tr>
<tr><td>Detectar ráfagas y ojos cerrados</td><td>Ampliación y comparación manual foto a foto</td><td><strong>Apple Vision local en el equipo</strong> agrupa ráfagas y señala ojos cerrados o tomas trepidadas sin conexión</td></tr>
<tr><td>Estrellas y etiquetas de color</td><td>Se guardan dentro del catálogo salvo que escribas XMP manualmente</td><td><strong>Escritas al instante en archivos <code>.xmp</code> estándar</strong> y etiquetas del Finder; importa solo tus 3★+ y cada marca llega intacta</td></tr>
<tr><td>Filtros combinados de estrellas y color</td><td>Barra completa de filtros (<code>≥</code> / <code>≤</code> / <code>=</code>)</td><td>La Mesa de trabajo suma <strong>chips de selección múltiple <code>★1–★5</code></strong> (p. ej. exportar <code>1★ + 2★</code> juntos), filtro <code>≤ N★</code> y colores combinados</td></tr>
<tr><td>Adelantos rápidos y pliegos para clientes</td><td>Módulos Revelar + Imprimir más pesados</td><td><strong>24 estilos de película integrados (8 gratis) + Black Mist / viñeta</strong> y <strong>Estudio de collage</strong> local (tamaño en píxeles a medida, máscaras vectoriales y plantillas)</td></tr>
<tr><td>Coste</td><td>Suscripción mensual de Adobe</td><td>Visor base + estrellas XMP + 8 estilos gratis (MIT); Pro pago único ($12.99, prueba de 7 días)</td></tr>
</tbody>
</table>

<h2>Un flujo ágil en 3 pasos para bodas y viajes</h2>
<ol>
<li><strong>Selecciona directo desde el SSD externo</strong>: abre la carpeta de la sesión en Flipic Lens (o en la Mesa de trabajo Pro con <kbd>⌥⌘B</kbd>), mantén <kbd>0</kbd> para confirmar el foco en los ojos, puntúa con <kbd>1</kbd>–<kbd>5</kbd>, etiqueta colores con <kbd>6</kbd>–<kbd>9</kbd> y pasa el filtro local de ojos cerrados en tus ráfagas.</li>
<li><strong>Entrega adelantos el mismo día</strong>: pulsa <kbd>⇧F</kbd> para probar 24 estilos de película (con Black Mist y viñeta acelerados por GPU) o envía tus favoritas a Estudio de collage para exportar pliegos multipágina y marcos EXIF al momento.</li>
<li><strong>Importa en Lightroom Classic solo las elegidas</strong>: filtra a 3★ o más y pulsa <kbd>⌘E</kbd> (o importa únicamente esa selección). Tu catálogo de Lightroom pesa entre un 70 % y un 85 % menos y responde con mucha más soltura.</li>
</ol>

<figure><img class="shot" src="{{SHOTS}}pro-workbench-en.webp" alt="Mesa de trabajo Pro de Flipic Lens: múltiples carpetas de sesión, filtros por estrellas y color, tira de miniaturas e inspector de datos acoplado" width="1600" height="992" loading="lazy"><figcaption>Preselecciona reportajes directamente desde discos externos con estrellas y colores XMP antes de tocar Lightroom</figcaption></figure>

<p>¿Quieres compararlo también con selectores dedicados? Mira nuestras comparativas <a href="/es/guides/photo-mechanic-alternative-mac/">Photo Mechanic vs Flipic Lens</a> y <a href="/es/guides/fastrawviewer-alternative-mac/">FastRawViewer vs Flipic Lens</a>.</p>""",
            "faq": [
                ("¿Reconoce Lightroom Classic las estrellas y colores marcados en Flipic Lens?", "Sí. Flipic Lens guarda archivos sidecar .xmp según el estándar de Adobe para RAW (sin modificar el archivo RAW) y XMP incrustado en JPEG/HEIC, de modo que Lightroom Classic, Bridge y Capture One leen estrellas y etiquetas automáticamente."),
                ("¿Evita realmente la preselección en Flipic Lens que crezca el catálogo de Lightroom?", "Sí. En vez de importar 3 000 fotos RAW y crear gigabytes de previsualizaciones 1:1 para descartes y ráfagas repetidas, solo importas en Lightroom las 200–400 tomas finales que vas a revelar."),
                ("¿Necesito comprar Pro para usar Flipic Lens como preselector antes de Lightroom?", "No. Navegar carpetas RAW, la lupa 100 % con la tecla 0, las valoraciones XMP 1–5★, etiquetas de color 6–9, ayudas H/J/K/A, 8 estilos de película y la exportación filtrada están incluidos en el núcleo gratuito de código abierto MIT."),
            ],
        },
    ],
}
