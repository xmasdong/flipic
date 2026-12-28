"""French (fr) locale pack for Flipic Lens."""


def get_locale(SIZE: str, UPDATED: str, SHOTS: str, STORE_NAME: str = "") -> dict:
    store_former = f" (lancé à l’origine sous le nom {STORE_NAME})" if STORE_NAME else ""
    T = {
        "lang": "fr",
        "home": "/fr/",
        "features": "Fonctions",
        "guides": "Guides",
        "faq": "FAQ",
        "other": "English",
        "download": "Télécharger gratuitement pour Mac",
        "github_alt": (
            'ou via <a href="{gh}/releases/latest">GitHub</a> ou le '
            '<a href="{store}">Mac App Store</a> (installé depuis le Store ? '
            '<a href="{review}">laisser un avis</a>)'
        ),
        "facts": [
            "Gratuit et open source",
            f"Environ {SIZE} à télécharger",
            "macOS 12 ou ultérieur",
            "Apple Silicon et Intel",
            "Notarisé par Apple",
            "Aucun compte requis",
        ],
        "phone": (
            "Flipic Lens est une app Mac et ne s’installe pas sur téléphone. "
            "Copiez l’adresse et ouvrez-la dans un navigateur sur votre Mac."
        ),
        "phone_btn": "Copier flipic.app",
        "phone_done": "Copié. Collez-le sur votre Mac.",
        "crumbs_home": "Flipic Lens",
        "crumbs_guides": "Guides",
        "updated": f"Mis à jour le {UPDATED}",
        "cta": (
            "Flipic Lens est une visionneuse photo gratuite et open source pour Mac : "
            "double-cliquez sur une photo et parcourez tout le dossier avec les flèches du clavier."
        ),
        "related": "Autres guides",
        "footer_credit": (
            "Photos des captures d’écran issues de Wikimedia Commons (toutes en CC0) : "
            "Santorin par Aidan Meyer et Anthony Delanoix, lac de Bled par Aleš Krivec, "
            "Hallstatt par Fineas Anton et Martin Horák, Islande par Alexandre Godreau, "
            "Yosemite par John Salzarulo, Yangshuo par Manon Boyer."
        ),
        "footer_line": "Flipic Lens {v} · Licence MIT · anciennement PixDeck",
        "src": "Code source",
        "feedback": "Retours",
        "releases": "Notes de version",
        "privacy": "Confidentialité",
        "terms": "Conditions",
        "og_locale": "fr_FR",
        "skip": "Aller au contenu",
        "gh_label": "Mettre une étoile à Flipic Lens sur GitHub",
        "brew": "Ou via Homebrew : ",
        "stage_label": "Démo produit",
        "tab_reel": "▶ Démo produit (42 s)",
        "tab_deck": "← → Essayer les flèches (8 photos)",
        "reel_meta": (
            "Démo réelle de 42 s : défilement RAW instantané, maintien sur 0 pour vérifier la netteté à 100 %, "
            "outils de contrôle H/J/K/A gratuits, Mode tri local pour les yeux fermés, Atelier Pro, "
            "rendus argentiques / LUTs &amp; cadres photo EXIF (activez le son en bas à droite pour les clics clavier)."
        ),
        "video_name": "Flipic Lens : démo produit 42 s (visionneuse Mac, tri RAW, 24 filtres & Studio Collage)",
        "video_desc": (
            "Démo réelle de 42 secondes : double-cliquez pour parcourir plus de 20 formats RAW aux flèches, "
            "maintenez 0 pour vérifier la netteté à 100 %, notez de 1 à 5 étoiles en XMP pour Lightroom, "
            "contrôle gratuit H/J/K/A, Mode tri local, Atelier Pro avec comparaison multiple, "
            "rendus argentiques / LUTs et cadres photo EXIF."
        ),
        "updated_prefix": "Mis à jour le ",
        "wm_tail": " et un filigrane",
        "media_lang": "fr",
        "pro_path": "/fr/pro/",
        "legal_prefix": "/en",
        "app_features": [
            "Parcours de dossiers photo et RAW appareil aux flèches du clavier, sans catalogue ni importation",
            "Maintenir 0 pour zoomer à 100 % sous le curseur ; C / ⇧C pour comparer 2 ou 4 vues en zoom synchronisé",
            "Notes par étoiles (1 à 5★) et libellés de couleur en XMP standard (lus par Lightroom et Capture One)",
            "Outils de contrôle gratuits en vue simple : H histogramme, J écrêtage, K focus peaking, A collimateur AF",
            "Mode tri local pour regrouper rafales, doublons, yeux fermés et photos floues",
            "Cache d’aperçus sur SSD interne (500 Mo LRU) pour disques externes et lecture rapide des 4 premiers Mo des RAW",
            "Cadres photo EXIF, renommage par lot avec variables EXIF, conversion par lot, filigranes et retrait des numéros de série",
            "Pro en option : Atelier en grille, zoom sur les yeux, filtrage par liste de noms client, LUTs 3D .cube personnalisées",
        ],
    }

    HOME = {
        "title": "Flipic Lens : visionneuse photo Mac gratuite, rapide et légère",
        "desc": (
            "Visionneuse photo Mac gratuite et légère : 46+ formats aux flèches, infos EXIF (I), "
            "copie de texte, collage, impression par lot et tri RAW/XMP."
        ),
        "eyebrow": "Visionneuse photo Mac gratuite, rapide et légère",
        "h1": "Votre visionneuse photo Mac,<br>rapide et aux flèches",
        "lede": (
            "Flipic Lens est une visionneuse photo gratuite et légère pour Mac. Aperçu ne fait défiler que les fichiers "
            "ouverts ensemble, et Lightroom impose d’importer dans un catalogue. Flipic Lens ouvre le dossier tel quel : "
            "double-cliquez sur une image, parcourez plus de 46 formats aux flèches, appuyez sur I pour les infos EXIF, "
            "copiez le texte d’une photo, créez un collage ou imprimez par lot. Et pour vos RAW, maintenez 0 pour vérifier "
            "la netteté à 100 % et notez de 1 à 5★ en XMP pour Lightroom et Capture One."
        ),
        "deck_hint": "Voici la vraie fenêtre de Flipic Lens. Appuyez sur <kbd>←</kbd><kbd>→</kbd> au clavier pour faire défiler",
        "deck_alt": "Flipic Lens affichant la photo {n} d’un dossier",
        "prev": "Précédente",
        "next": "Suivante",
        "features": [
            [
                "filmstrip.webp",
                "Bande de vignettes et flèches de navigation de Flipic Lens",
                "Parcourez votre carte mémoire, sans importation",
                (
                    "<p>Double-cliquez sur n’importe quelle photo du dossier et passez à la suivante avec <kbd>→</kbd> "
                    "ou à la précédente avec <kbd>←</kbd>. Cliquez sur <kbd>⇅</kbd> en haut à droite (ou clic droit › Trier par) "
                    "pour basculer à la volée entre Comme dans le Finder, Nom, Date de prise de vue, Date d’ajout, Taille ou Note ; "
                    "faites défiler librement la bande de vignettes en bas à la molette ou au trackpad, et changez de photo avec "
                    "les boutons latéraux de la souris.</p>"
                    "<p>Les photos suivantes sont préparées en arrière-plan, et les aperçus de vos disques durs externes ou cartes SD "
                    "exFAT sont mis en cache sur le SSD interne du Mac pour retrouver une fluidité proche du stockage local à la "
                    "réouverture. Appuyez sur <kbd>Espace</kbd> pour ajuster la fenêtre aux proportions exactes de la photo.</p>"
                ),
            ],
            [
                "zoom.webp",
                "Zoom à 100 % sous le curseur dans Flipic Lens pour contrôler la mise au point",
                "Maintenez 0 pour vérifier la netteté",
                (
                    "<p>Placez le curseur sur les yeux ou le détail qui doit être net et maintenez <kbd>0</kbd> pour zoomer "
                    "à 100 % sur ce point précis ; vous voyez aussitôt si la mise au point est juste. Relâchez pour revenir à "
                    "la vue d’ensemble. Le pincement et la molette zooment aussi autour du curseur.</p>"
                    "<p>Vous hésitez entre plusieurs vues d’une rafale ? Appuyez sur <kbd>C</kbd> pour comparer deux photos "
                    "côte à côte (<kbd>⇧C</kbd> pour quatre) : le zoom et le déplacement sont synchronisés afin d’inspecter "
                    "exactement la même zone.</p>"
                ),
            ],
            [
                "inspect-suite-en.webp",
                "Outils de contrôle de Flipic Lens : histogramme RVB en bas à gauche, zébras rouges sur les hautes lumières écrêtées, focus peaking cyan, collimateur AF vert et barre supérieure Atelier / Tri rapide",
                "Histogramme, écrêtage, focus peaking &amp; collimateur AF",
                (
                    "<p>Faites un contrôle technique complet avant même d’importer ailleurs : appuyez sur <kbd>H</kbd> pour "
                    "afficher un histogramme RVB et de luminance en temps réel (avec pourcentage d’écrêtage des ombres et des "
                    "hautes lumières), <kbd>J</kbd> pour les zébras rouges (surexposé) et bleus (bouché), <kbd>K</kbd> pour le "
                    "focus peaking cyan, et <kbd>A</kbd> pour superposer le collimateur AF du boîtier.</p>"
                    "<p>L’app lit les métadonnées EXIF SubjectArea, XMP MWG-RS ainsi que les MakerNotes AF Sony et Fujifilm, "
                    "et conserve l’alignement des repères après une rotation de 90°. Les quatre outils sont entièrement gratuits.</p>"
                ),
            ],
            [
                "settings-en.webp",
                "Fenêtre Réglages de Flipic Lens avec raccourcis clavier personnalisables",
                "Des notes et marques reconnues par Lightroom",
                (
                    "<p>Appuyez sur <kbd>1</kbd> à <kbd>5</kbd> pour noter (rappuyer sur le même chiffre efface la note, "
                    "option désactivable dans Réglages), <kbd>6</kbd> à <kbd>9</kbd> pour les libellés de couleur rouge, jaune, "
                    "vert ou bleu, et <kbd>P</kbd> pour marquer les photos retenues. Les notes et libellés s’enregistrent en "
                    "XMP standard (dont <code>xmp:Label</code>), lus par Lightroom, Bridge et Capture One ; les métadonnées "
                    "JPEG et HEIC se mettent à jour sans recompression, et les notes RAW vont dans un fichier annexe "
                    "<code>.xmp</code> (sidecar) du même nom.</p>"
                    "<p>Une fois le tri terminé, <kbd>⇧P</kbd> n’affiche que les photos marquées (ou filtrez sur une note "
                    "minimale). Appuyez sur <kbd>⇧⌘E</kbd> et choisissez « Résultats du filtre actuel » pour tout copier dans un autre dossier. Chaque raccourci est modifiable dans Réglages.</p>"
                ),
            ],
            [
                "cleanup-en.webp",
                "Mode tri de Flipic Lens regroupant les rafales similaires",
                "Rafales, yeux fermés et flous repérés pour vous",
                (
                    "<p>Après un reportage, appuyez sur <kbd>⇧⌘K</kbd> pour lancer le Mode tri. Flipic Lens analyse le dossier "
                    "localement sur votre Mac et regroupe les rafales similaires, les doublons exacts, les yeux fermés et les "
                    "vues floues, en signalant la photo la plus nette de chaque série.</p>"
                    "<p>Vous gardez le dernier mot. Rien n’est supprimé tant que vous ne cliquez pas sur Placer dans la corbeille, "
                    "et <kbd>⌘Z</kbd> annule immédiatement. Les fichiers RAW et JPG portant le même nom sont traités ensemble.</p>"
                ),
            ],
            [
                "exif.webp",
                "Panneau Infos photo de Flipic Lens affichant boîtier, objectif et exposition",
                "Les réglages de prise de vue quand vous les voulez",
                (
                    "<p>Par défaut, la fenêtre n’affiche que la photo. Appuyez sur <kbd>I</kbd> pour voir le boîtier, "
                    "l’objectif, la vitesse, l’ouverture, les ISO, la date de prise de vue, les légendes IPTC et le profil "
                    "colorimétrique sur le côté droit ; l’image se décale sans être recouverte. Appuyez sur <kbd>Échap</kbd> "
                    "pour refermer.</p>"
                    "<p>Les photos géolocalisées disposent d’une mini-carte qui ne se charge que si vous cliquez sur Afficher "
                    "la carte, avec recalage automatique des coordonnées pour la Chine continentale. Les photos HDR de l’iPhone "
                    "s’affichent en véritable HDR sur les écrans compatibles.</p>"
                ),
            ],
            [
                "exif-frame-en.webp",
                "Cadre photo EXIF de Flipic Lens sur une photo de Santorin dans une marge blanche, affichant SONY ILCE-7M4, FE 35mm F1.4 GM et 35mm f/8 1/2000s ISO 100 en bas",
                "Cadres photo EXIF en un raccourci",
                (
                    "<p>Appuyez sur <kbd>⇧B</kbd> pour encadrer une photo pour Instagram, votre portfolio ou un aperçu "
                    "d’impression, et cochez Infos EXIF pour composer automatiquement le boîtier, l’objectif, la focale, "
                    "l’ouverture, la vitesse, les ISO et la date dans la marge inférieure.</p>"
                    "<p>Choisissez une marge régulière au format d’origine ou des formats sociaux 4:5, 1:1 et 16:9 sur fond "
                    "blanc, noir, flouté ou personnalisé — le contraste du texte s’adapte tout seul. Fonctionne en sauvegarde "
                    "unitaire, dans Exporter sous (⌘S), Conversion par lot et les préréglages d’export Pro, gratuitement.</p>"
                ),
            ],
        ],
        "film_feature": [
            "film-en.webp",
            "Panneau Rendus argentiques de Flipic Lens : dix vignettes de la photo actuelle avec curseurs Intensité, Grain et Halation",
            "Donnez à vos photos la couleur de l’argentique",
            (
                "<p>Appuyez sur <kbd>⇧F</kbd> pour ouvrir le panneau Rendus argentiques. Chaque vignette montre la photo "
                "actuelle avec ce rendu, et un clic suffit pour l’appliquer. Dix styles sont inclus : un portrait chaud, "
                "une chaleur du quotidien, une diapositive plus soutenue, une menthe fraîche, des couleurs fines, une nuit "
                "de cinéma, un gris sobre documentaire et trois noirs et blancs.</p>"
                "<p>Trois curseurs ajustent Intensité, Grain et Halation. Le rendu reste actif pendant que vous faites "
                "défiler le dossier pour juger toute une série. Maintenez <kbd>\\</kbd> pour voir l’original, appuyez sur "
                "<kbd>G</kbd> pour activer/désactiver, et sur <kbd>,</kbd> / <kbd>.</kbd> pour passer au rendu précédent "
                "ou suivant.</p>"
                "<p>Seul l’affichage change : vos originaux ne sont jamais modifiés. Pour conserver le résultat, cliquez sur "
                "Enregistrer une copie… ; données boîtier, légende et position sont préservées. L’export, la conversion par "
                "lot et les préréglages d’export peuvent aussi appliquer un rendu à toute une série. Les vidéos, images "
                "animées et photos HDR ne sont pas modifiées.</p>"
                "<p>Portrait chaud et N&amp;B classique sont gratuits. Les huit autres styles ainsi que l’import de LUTs 3D "
                "<code>.cube</code> personnalisées font partie de Pro, et tout fonctionne pendant l’essai gratuit de 7 jours.</p>"
            ),
        ],
        "wm_feature": [
            "wm-editor-en.webp",
            "Fenêtre Filigranes d’export de Flipic Lens : aperçu d’un filigrane texte en mosaïque sur un exemple de pièce d’identité",
            "Ajoutez un filigrane aux copies exportées",
            (
                "<p>Besoin d’envoyer une copie de pièce d’identité ou une planche d’épreuves à un client ? Ajoutez un "
                "filigrane sur la copie exportée : texte ou image personnelle (logo), en mosaïque diagonale sur toute la "
                "photo ou placé une seule fois à l’une des neuf positions. Taille, opacité, couleur et angle sont réglables.</p>"
                "<p>Trois modèles sont intégrés : Pour vérification, Épreuve et Signature. Le texte accepte une variable "
                "<code>{index}</code> de numérotation automatique pour les épreuves clients, et vous pouvez saisir une "
                "mention ponctuelle pour un seul export sans toucher à votre filigrane enregistré.</p>"
                "<p>Sélectionnez-le dans Exporter sous (⌘S), Convertir le format par lot ou les préréglages d’export Pro, "
                "ou passez directement par Fichier › Exporter avec filigrane…. Les originaux restent intacts, et les vidéos "
                "ou images animées sont ignorées. Un filigrane dissuade la réutilisation mais ne l’empêche pas totalement : "
                "ne vous y fiez pas seul pour un document sensible.</p>"
            ),
        ],
        "more_title": "Autres fonctions",
        "more": [
            [
                "Sélectionner et copier le texte d’une photo (gratuit)",
                "Le texte présent dans une image est reconnu dès l’ouverture : sélectionnez-le à la souris pour le copier ou le chercher, ou faites clic droit › Copier tout le texte de l’image. Pour les captures, documents et tableaux, un modèle facultatif d’environ 13 Mo (Réglages › Affichage › Texte) améliore nettement la précision ; les tableaux se collent directement dans Numbers ou Excel avec leurs cellules intactes. Tout s’exécute localement sur votre Mac.",
            ],
            [
                "Tri rapide (⇅) + bande de vignettes à défilement libre",
                "La barre supérieure droite de la visionneuse (plus clic droit › Trier par) et les 5 vues de l’Atelier proposent un menu ⇅ pour trier Comme dans le Finder, par Nom, Date de prise de vue, Date d’ajout, Taille ou Note. Parcourez la bande de vignettes en bas à la molette ou au trackpad sans changer la grande image (cliquez sur une vignette pour l’afficher, ou utilisez les boutons latéraux 3/4 de la souris).",
            ],
            [
                "Détecter et corriger les extensions d’images erronées (gratuit)",
                "Un PNG ou un WebP enregistré en .jpg casse les vignettes du Finder et bloque Photoshop. Flipic Lens signale l’anomalie dès l’ouverture dans un bandeau supérieur et dans Infos photo ; Outils › Corriger les extensions erronées… scanne tout un dossier en quelques millisecondes pour renommer sans perte (en synchronisant .xmp / .MOV) ou convertir en vrai JPEG sur fond blanc.",
            ],
            [
                "Accélération de lecture à froid sur exFAT et disques externes",
                "Sur disques durs externes, cartes SD exFAT et partages réseau : lectures POSIX séquentielles par gros blocs, entrées/sorties sérielles prioritaires par volume, extraction d’aperçu sur les 4 premiers Mo des RAW, zéro accès parasite aux tags Finder/AppleDouble, plus un cache d’aperçus et vignettes de 500 Mo sur le SSD interne du Mac (activable ou vidable dans Réglages › Affichage).",
            ],
            [
                "Carte GPS recalée en Chine continentale",
                "Appuyez sur I pour situer une photo géolocalisée. Les clichés pris en Chine continentale sont convertis dans le système de coordonnées local afin que le repère ne soit pas décalé de plusieurs centaines de mètres ; Hong Kong, Macao, Taïwan et le reste du monde restent inchangés. La carte ne charge que sur demande.",
            ],
            [
                "Comparaison à 4 dans la visionneuse, 2 à 9 dans l’Atelier et export par lot",
                "Appuyez sur ⇧C dans la visionneuse pour comparer quatre vues de rafale côte à côte en zoom et déplacement synchronisés ; l’Atelier Pro permet de sélectionner 2 à 9 photos en grille adaptative synchronisée avec la fiche Infos photo à droite. Visionneuse et Atelier gèrent ⌘A Tout sélectionner ainsi que l’export par lot (⌘S), le redimensionnement, les filigranes et les préréglages.",
            ],
            [
                "Ouvrir dans votre logiciel de retouche",
                "⌘E ouvre la photo affichée dans Photoshop, Lightroom ou Capture One — ou directement son fichier RAW s’il en existe un du même nom.",
            ],
            [
                "RAW et JPG regroupés en une seule photo (Pro)",
                "Si vous shootez en RAW + JPG, les deux fichiers du même nom s’affichent comme une seule photo ; appuyez sur V pour basculer de l’un à l’autre. Notes, marques et suppressions s’appliquent ensemble.",
            ],
            [
                "Filtrer à partir d’une liste de noms client (Pro)",
                "Collez la liste brute de noms de fichiers ou de numéros envoyée par un client par e-mail ou messagerie (Photo › Filtrer par liste de noms…) pour retrouver les photos correspondantes quelles que soient les extensions (.JPG → .ARW) et paires RAW+JPG, puis filtrer, marquer ou exporter.",
            ],
            [
                "Import de LUTs 3D .cube personnalisées (Pro)",
                "Importez vos LUTs 3D .cube en 17/33/64/65 points (Sony, Fujifilm, DaVinci Resolve, Adobe) directement dans le panneau Rendus argentiques (⇧F), avec aperçus en direct, curseur Intensité, export et préréglages.",
            ],
            [
                "Comparaison avant / après (Pro)",
                "Superposez un export retouché sur son original : maintenez \\ pour voir l’original, relâchez pour voir la retouche.",
            ],
            [
                "Classer par note dans des dossiers (Pro)",
                "Une fois le tri fini, répartissez le dossier en sous-dossiers par étoiles en une seule opération, ou envoyez une photo vers vos dossiers favoris avec ⌥1 à ⌥9.",
            ],
            [
                "Garder au premier plan et partager",
                "Cliquez sur l’épingle en haut à droite pour garder la fenêtre au-dessus des autres apps (pratique pour une image de référence en retouche). Le bouton Partager envoie par AirDrop, Messages ou Mail.",
            ],
            [
                "Diaporama",
                "Réglez l’affichage entre 1 et 10 secondes par photo et ajustez la durée du fondu enchaîné. Cliquez pour mettre en pause ; pendant la pause, vous pouvez naviguer et noter.",
            ],
            [
                "Convertir un dossier HEIC en JPG par lot",
                "Convertissez tout un dossier en JPEG, PNG ou HEIC. Choisissez le dossier de destination ; les fichiers existants ne sont jamais écrasés, les originaux restent intacts et vous pouvez annuler en cours de route.",
            ],
            [
                "Rotation 90° sans perte synchronisée JPG + RAW, recadrage et redressement",
                "Les rotations de 90° ne modifient que l’orientation dans les métadonnées pour JPEG, HEIC et 20 formats RAW (dont Canon .CR3), sans réencodage. Si un dossier contient un duo JPG/HEIC + RAW, enregistrer la rotation sur l’original met à jour les deux fichiers ensemble. ⇧R recadre et redresse (un RAW recadré s’enregistre en copie JPEG sans toucher au RAW).",
            ],
            [
                "Légendes IPTC enregistrées dans le fichier",
                "Appuyez sur I pour lire le titre et la légende IPTC tout en haut du panneau d’infos, avant l’auteur, le crédit, le copyright, le lieu et les mots-clés. Le texte peut être copié. ⇧I bascule entre Essentiel et Tout. Flipic Lens lit ces données sans les modifier.",
            ],
            [
                "Traduire une légende",
                "Lorsqu’une légende est dans une autre langue que l’interface, un bouton Traduire apparaît dessous et affiche la traduction juste sous l’original. S’appuie sur la traduction locale intégrée à macOS (macOS 15 ou ultérieur).",
            ],
            [
                "Renommage par lot EXIF et suivi des fichiers vidéo compagnons",
                "Renommez vos dossiers avec les variables {date}, {time}, {camera}, {focal}, {name} et {seq}, 5 modèles et un aperçu en direct, tout en gardant synchronisés les fichiers .xmp / .MOV ainsi que les compagnons vidéo DJI (.LRF/.SRT), GoPro (.LRV/.THM) et Sony (.XML) lors des suppressions, déplacements, copies et renommages. L’export affiche une estimation du poids avant validation.",
            ],
            [
                "Limites de taille, suppression du GPS et des numéros de série à l’export",
                "Exporter sous (⌘S) et Conversion par lot permettent de borner le grand côté en pixels, de viser un poids maximal en Mo et de convertir en sRGB. Les infos de prise de vue restent conservées par défaut, tandis que la position GPS et les numéros de série boîtier/objectif peuvent être retirés séparément.",
            ],
            [
                "Libellés de couleur (XMP + Finder)",
                "Appuyez sur 6, 7, 8 ou 9 pour rouge, jaune, vert ou bleu (appuyez à nouveau pour retirer). Écrit à la fois les tags Finder et le champ standard xmp:Label afin que Lightroom et Capture One les reconnaissent.",
            ],
            [
                "Clic droit sur les vignettes",
                "Sélectionnez une ou plusieurs photos dans la bande de vignettes et faites un clic droit pour les envoyer dans votre éditeur ; lorsqu’un éditeur est configuré, la première entrée affiche son nom et le nombre de photos. Ouvrir avec, notes, étiquettes, marques, copie, partage et Corbeille y sont aussi accessibles.",
            ],
            [
                "Le recadrage mémorise le ratio",
                "Le recadrage suivant démarre avec le dernier format utilisé : un 3:2 sur une photo horizontale passe automatiquement en 2:3 sur une photo verticale.",
            ],
            [
                "Préréglages d’export (Pro)",
                "Enregistrez vos réglages habituels et livrez un lot en une étape : format, qualité, limites de taille, destination, modèle de nom, rendu argentique/LUT, filigrane et cadre EXIF sont mémorisés. Raccourcis ⌥⌘1 à ⌥⌘9.",
            ],
            [
                "Langues",
                "14 langues d’interface, calées automatiquement sur la langue de macOS.",
            ],
        ],
        "vs_title": "Ce qui change par rapport à Aperçu",
        "vs_head": ["", "Aperçu", "Flipic Lens"],
        "vs": [
            ["Image suivante après en avoir ouvert une", "Revenir tout sélectionner dans le Finder", "Appuyer sur ← →"],
            ["Zoom 100 % sous le curseur", "Aucune touche directe", "Appuyer sur 0"],
            ["Notes par étoiles lues par Lightroom", "Non", "Appuyer sur 1–5"],
            ["Repérer rafales, yeux fermés et flous", "Non", "Mode tri"],
            ["Paires RAW + JPG traitées ensemble", "Non", "Suppression, rotation 90° et tri"],
            ["Conversion par lot HEIC vers JPG", "Oui, export étape par étape", "Tout un dossier d’un coup"],
        ],
        "keys_title": "Raccourcis clavier",
        "keys": [
            ["← →", "Photo précédente / suivante"],
            ["Espace", "Ajuster la fenêtre à la photo"],
            ["0", "Zoom 100 % sous le curseur ; maintenir pour un aperçu rapide"],
            ["I / ⇧I", "Infos photo (Essentiel / Tout)"],
            ["H / J / K / A", "Histogramme / écrêtage / focus peaking / collimateur AF"],
            ["⇧R / ⇧B", "Recadrer et redresser / Cadre photo EXIF"],
            ["1–5", "Noter de 1 à 5 étoiles ; répéter pour effacer"],
            ["6–9", "Libellés rouge, jaune, vert, bleu (XMP + Finder)"],
            ["C / ⇧C", "Comparer 2 ou 4 photos côte à côte"],
            ["⌘E", "Ouvrir dans votre éditeur photo"],
            ["⇧⌘K", "Mode tri"],
            ["⇧F", "Rendus argentiques & LUTs .cube"],
            ["⌘⌫", "Placer dans la corbeille"],
            ["⌘,", "Réglages ; personnaliser tous les raccourcis"],
        ],
        "guides_title": "Guides",
        "faq": [
            [
                "Flipic Lens est-il gratuit ?",
                (
                    "L’affichage, les notes, le marquage, le filtrage, l’export, le Mode tri et deux rendus argentiques sont "
                    "gratuits, sans publicité ni compte, et le code est sous licence MIT sur GitHub. Il existe une mise à niveau "
                    '<a href="/fr/pro/">Pro</a> facultative en achat unique ($12.99), avec 7 jours d’essai inclus dans chaque '
                    "téléchargement. Elle ajoute les outils par lot, les huit autres rendus argentiques et quelques fonctions "
                    "avancées ; la plupart des utilisateurs n’en auront pas besoin."
                ),
            ],
            [
                "Flipic Lens est-il la même app que Flipic sur l’App Store ?",
                (
                    "Non. Flipic Lens s’appelait auparavant Flipic (et PixDeck avant cela) et est une app Mac de tri photo. "
                    "« Flipic: Photo Organizer » sur l’App Store est une app iPhone d’un autre développeur. Nous avons adopté "
                    "le nom Flipic Lens en novembre 2026 pour éviter toute confusion ; les liens de téléchargement, clés de "
                    "licence et réglages restent inchangés."
                ),
            ],
            [
                "Flipic Lens est-il disponible sur le Mac App Store ?",
                (
                    'Oui. Recherchez Flipic Lens sur le <a href="https://apps.apple.com/app/id6829623097">Mac App Store</a>'
                    f"{store_former} ; le téléchargement est gratuit (indisponible en Chine continentale). Les nouvelles "
                    "installations incluent un aperçu Pro gratuit de 7 jours sans paiement requis, revenant automatiquement "
                    "à la version gratuite permanente le 8e jour ; Pro est proposé via Apple en abonnement mensuel, annuel ou "
                    "achat unique. L’achat est indépendant de la version du site web : une clé flipic.app ne fonctionne pas dans "
                    "la version App Store, et un achat App Store ne se transfère pas sur la version du site."
                ),
            ],
            [
                "Le téléchargement est-il sûr ?",
                (
                    "L’application est signée avec un Developer ID et notarisée par Apple ; macOS la vérifie à l’installation. "
                    "Flipic Lens ne demande aucun compte et laisse vos photos en local sur votre Mac."
                ),
            ],
            [
                "Peut-il remplacer Lightroom pour le tri photo ?",
                (
                    "Pour le dérushage et le tri, oui ; pour la retouche, non. Parcourez le dossier, contrôlez la netteté, "
                    "notez, marquez et supprimez les ratés dans Flipic Lens, puis laissez Lightroom ou Capture One lire les "
                    "étoiles. Retouchez dans votre logiciel habituel ; ⌘E ouvre directement la photo en cours dedans."
                ),
            ],
            [
                "Quelle différence avec Bridge, Photo Mechanic ou Lightroom ?",
                (
                    "Bridge est un gestionnaire de fichiers et métadonnées, Photo Mechanic est taillé pour l’ingestion, "
                    "l’IPTC et la livraison, et Lightroom Classic s’appuie sur un catalogue importé. Flipic Lens couvre la "
                    "première passe sans catalogue : ouvrir un dossier, défiler, vérifier la netteté, noter, marquer et nettoyer, "
                    'puis envoyer les bonnes vues dans votre éditeur. Voir le <a href="/fr/compare/">comparatif complet</a>.'
                ),
            ],
            [
                "Puis-je lire la légende ou les données IPTC d’une photo ?",
                (
                    "Oui. Appuyez sur I : le titre (IPTC Headline) et la légende (IPTC Description) inscrits dans le fichier "
                    "apparaissent en haut du panneau d’infos, suivis de l’auteur, du crédit, du copyright, du lieu et des "
                    "mots-clés. Le texte se copie, les liens sont cliquables et ⇧I alterne entre Essentiel et Tout. Si la "
                    "légende est dans une autre langue que l’interface, un bouton Traduire affiche la traduction en local via "
                    "macOS (dès macOS 15), sans rien envoyer sur un serveur. Flipic Lens lit uniquement l’IPTC sans le modifier. "
                    'Détails dans <a href="/fr/guides/read-iptc-caption-mac/">comment lire une légende IPTC sur Mac</a>.'
                ),
            ],
            [
                "Pourquoi la position d’une photo est-elle décalée de quelques centaines de mètres sur la carte ?",
                (
                    "En Chine continentale, les cartes utilisent un système de coordonnées différent du GPS standard enregistré "
                    "dans les photos, ce qui décale le repère de plusieurs centaines de mètres. Flipic Lens convertit les "
                    "coordonnées des photos prises sur place avant de poser le repère et avant d’ouvrir Plans. Les coordonnées "
                    "affichées en texte restent les valeurs d’origine du fichier."
                ),
            ],
            [
                "Comment passer à l’image suivante sur Mac ?",
                (
                    "Double-cliquez sur une photo dans Flipic Lens, puis utilisez la flèche droite pour la suivante et la "
                    "flèche gauche pour la précédente sur tout le dossier."
                ),
            ],
            [
                "Comment en faire ma visionneuse par défaut ?",
                (
                    "Ouvrez Réglages (⌘,) et cliquez sur Définir par défaut dans Général : les formats d’image courants "
                    "et les RAW d’appareils photo sont associés en un clic."
                ),
            ],
            [
                "Puis-je voir plusieurs photos en même temps, en grille ?",
                (
                    "La version gratuite inclut une bande de vignettes à défilement libre, l’histogramme en vue simple (H), "
                    "les zébras d’écrêtage (J), le focus peaking (K), le collimateur AF (A) et le tri rapide (⇅). Pro ajoute "
                    "l’Atelier (⌥⌘B) : un projet par séance avec barre latérale repliable (⌃⌘S), compteurs par étoiles en "
                    "direct, cinq modes de vue dont Pellicule (T) et comparaison de 2 à 9 photos, et une fiche Infos photo "
                    "complète sur un écran à droite (I), avec 7 jours d’essai inclus dans chaque téléchargement."
                ),
            ],
            [
                "Est-ce rapide avec des photos sur un disque dur externe ?",
                (
                    "Pour les disques durs externes, cartes SD et partages réseau, Flipic Lens met en cache des aperçus à la "
                    "taille de l’écran et les vignettes sur le SSD interne du Mac (jusqu’à 500 Mo avec purge LRU automatique ; "
                    "réglable ou vidable dans Réglages › Affichage › Disques externes), ne lit que les 4 premiers Mo des RAW "
                    "pour extraire leur aperçu intégré, et passe en lecture séquentielle sur les supports lents. Rouvrir ou "
                    "rebrancher le même disque offre une fluidité quasi locale, tandis que le zoom 100 % lit toujours l’original. "
                    'Voir <a href="/fr/guides/fast-photo-viewer-external-hard-drive-mac/">pourquoi les photos s’ouvrent lentement depuis un disque externe sur Mac</a>.'
                ),
            ],
            [
                "Quels formats sont pris en charge ?",
                (
                    "JPEG, PNG, HEIC, WebP, GIF animé, TIFF, AVIF, JPEG XL (macOS 14 ou ultérieur) et les fichiers RAW "
                    "d’appareils Sony, Canon, Nikon, Fujifilm et autres."
                ),
            ],
            [
                "Fonctionne-t-il sur les Mac Intel ?",
                "Oui. Flipic Lens est une app universelle Apple Silicon et Intel, compatible dès macOS 12.",
            ],
        ],
        "wm_faq": [
            [
                "Puis-je ajouter un filigrane aux photos exportées ?",
                (
                    "Oui, et c’est gratuit. Choisissez un filigrane dans Exporter sous (⌘S) ou Convertir le format par lot, "
                    "ou passez par Fichier › Exporter avec filigrane…. Il peut s’agir de texte ou de votre propre image, "
                    "en mosaïque ou sur l’une des neuf positions, avec taille, opacité, couleur et angle réglables. Les "
                    "originaux ne sont jamais modifiés, et les vidéos ou images animées sont ignorées. Un filigrane complique "
                    "la réutilisation mais ne l’empêche pas."
                ),
            ],
        ],
        "end": "Télécharger Flipic Lens",
    }

    HOME_PRO = (
        "La version gratuite suffit-elle ?",
        (
            "Oui. Tout ce qui précède — affichage, outils de contrôle, notes, cadres photo EXIF et outils par lot — est "
            "gratuit et le restera. Si vous triez régulièrement des centaines ou des milliers de photos par séance, "
            "jetez un œil à Pro : il ajoute l’Atelier à 5 vues (avec comparaison 2 à 9 photos et fiche Infos photo "
            "ancrée), le zoom sur les yeux, le filtrage par liste de noms client, les LUTs 3D .cube personnalisées, "
            "les huit autres rendus argentiques et les préréglages d’export, en achat unique."
        ),
        "/fr/pro/",
        "Voir ce qu’apporte Pro",
    )

    WAITLIST = {
        "h": "Envie d’une version Windows ?",
        "p": (
            "Flipic Lens ne fonctionne pour l’instant que sur Mac. Il n’y a pas encore de version Windows, ni de "
            "promesse qu’elle verra le jour. Si vous l’utiliseriez, laissez votre e-mail : si suffisamment de personnes "
            "le demandent, nous la développerons et nous vous enverrons un seul message lorsqu’elle sera prête. "
            "Votre adresse ne servira à rien d’autre."
        ),
        "label": "E-mail",
        "ph": "Votre e-mail",
        "btn": "Me prévenir",
        "link": "Sur Windows ?",
        "sending": "Envoi…",
        "ok": "Bien noté. Nous vous écrirons si la version Windows sort.",
        "invalid": "Cette adresse e-mail ne semble pas valide. Vérifiez-la et réessayez.",
        "error": "L’envoi n’a pas abouti. Réessayez dans un instant.",
        "busy": "Trop d’inscriptions aujourd’hui. Réessayez demain.",
        "nojs": "JavaScript doit être activé pour envoyer ce formulaire.",
    }

    VOICES = {
        "title": "Ce qu’en disent les utilisateurs",
        "note": (
            'Traduit du chinois. Les témoignages d’origine figurent sur la '
            '<a href="/#voices" hreflang="zh-CN">page en chinois</a>.'
        ),
        "items": [
            [
                "J’ai envoyé quelques idées de fonctions à l’auteur et elles sont sorties deux ou trois jours plus tard. Impressionnant ! … Pour un photographe ou un designer, c’est sans doute la meilleure visionneuse photo gratuite du moment.",
                "Extrait d’une recommandation sur Xiaohongshu (RedNote)",
            ],
            [
                "J’ai l’impression que cette app est déjà toute proche de la perfection. Je ne vois même pas ce qu’il faudrait vraiment améliorer.",
                "Photographe",
            ],
            [
                "Votre app est la plus redoutable que j’aie jamais utilisée.",
                "Journaliste",
            ],
            [
                "J’ai ouvert 170 000 photos et ça n’a même pas ramé. Dingue.",
                "Utilisateur avec 170 000 photos sur disque dur externe",
            ],
            [
                "C’est en gros une version survitaminée de la visionneuse qui accompagnait Picasa sous Windows.",
                "Utilisateur Xiaohongshu (RedNote)",
            ],
            [
                "Très légère et simple à prendre en main. En plus de pivoter et recadrer, la molette zoome sur l’image, et l’app complète ne pèse que 11,5 Mo une fois installée.",
                "Extrait d’une recommandation sur Xiaohongshu (RedNote)",
            ],
        ],
    }

    PRO = {
        "path": "/fr/pro/",
        "title": "Flipic Lens Pro : outils par lot pour le tri intensif",
        "desc": (
            "La version gratuite de Flipic Lens suffit à la majorité des utilisateurs. Pro ajoute un Atelier pour vos "
            "séances, le zoom sur les yeux, la recherche par contenu ou par texte dans l’image, et la comparaison avant/après. "
            "Achat unique, essai de 7 jours inclus dans chaque téléchargement."
        ),
        "eyebrow": "Pour les photographes qui trient beaucoup",
        "h1": "Flipic Lens Pro",
        "lede": (
            "Quelques outils supplémentaires pour celles et ceux qui passent en revue des centaines ou des milliers "
            "de photos à la fois. Achat unique, avec 7 jours d’essai inclus dans chaque téléchargement."
        ),
        "try": "Télécharger et essayer 7 jours",
        "hero_alt": (
            "Atelier Flipic Lens Pro : barre latérale repliable des projets à gauche, vue Pellicule avec compteurs "
            "d’étoiles en direct et tri rapide ⇅ au centre, et fiche Infos photo sur un écran à droite avec histogramme "
            "RVB, EXIF boîtier/objectif et carte"
        ),
        "honest_title": "D’abord, la version gratuite suffit à la plupart des gens",
        "honest": [
            "L’affichage, l’aperçu RAW instantané, les contrôles histogramme/focus peaking/collimateur AF, les cadres photo EXIF, les notes, les marques, le filtrage par note, l’export vers un dossier, la comparaison côte à côte et le nettoyage des rafales ou photos floues sont gratuits, le code est open source, et rien de tout cela ne deviendra payant.",
            "Pro vise celles et ceux qui trient souvent des centaines ou des milliers d’images d’un coup. Si vous consultez surtout vos photos et en sélectionnez quelques-unes de temps en temps, vous ne vous en servirez pas : inutile d’acheter. Les licences Pro financent le développement de Flipic Lens, et la version gratuite continue de recevoir des mises à jour.",
        ],
        "skip_title": "Vous n’avez pas besoin de Pro si vous",
        "skip": [
            "voulez simplement double-cliquer sur une photo et parcourir le dossier",
            "notez ou marquez quelques images de temps en temps pour les exporter",
            "nettoyez des doublons ou des photos floues prises au téléphone",
        ],
        "workbench": {
            "h": "Atelier : 5 vues &amp; une fiche Infos photo sur un seul écran",
            "body": [
                (
                    "Une fenêtre dédiée pour suivre vos séances (Fenêtre › Atelier, ou <kbd>⌥⌘B</kbd>). Chaque dossier de "
                    "séance à gauche devient un projet que vous pouvez épingler, regrouper, étiqueter en couleur et suivre "
                    "selon son statut — À trier, Tri en cours ou Livré — avec barre latérale repliable à tout moment via "
                    "<kbd>⌃⌘S</kbd>."
                ),
                (
                    "Basculez entre cinq vues : Grille, Grille + aperçu, Pellicule (<kbd>T</kbd>, avec défilement horizontal "
                    "libre à la molette ou au trackpad sur la bande inférieure), Seule et Comparer de 2 à 9 photos. Les "
                    "compteurs par étoile en direct (★1–★5) filtrent une note exacte en un clic, <kbd>⇅</kbd> change le tri "
                    "à la volée, et <kbd>ⓘ</kbd> ou <kbd>I</kbd> ancre une fiche Infos photo complète à droite (histogramme "
                    "RVB, EXIF boîtier/objectif, IPTC + traduction et carte sur un seul écran, passant en panneau flottant "
                    "sur fenêtre étroite). Inclut <kbd>⌘A</kbd> Tout sélectionner ainsi que Exporter sous (<kbd>⌘S</kbd>), "
                    "Redimensionner, Filigrane et Préréglages d’export par lot."
                ),
                (
                    "Filtrez en un clic par Marquées, Yeux fermés, Floues ou Rafales : Yeux fermés isole chaque vue "
                    "concernée et encadre le visage détecté."
                ),
            ],
            "img": "pro-closed-eyes-en.webp",
            "alt": "Atelier filtré sur Yeux fermés : quatre photos restantes, chaque visage aux yeux fermés encadré en orange",
        },
        "compare": {
            "h": "Comparer de 2 à 9 photos côte à côte",
            "body": (
                "Sélectionnez 2 à 9 vues d’une rafale dans l’Atelier pour les comparer dans une grille adaptative bord à bord "
                "(5 photos s’affichent en 3 en haut et 2 en bas sans espace perdu). Zoomez, déplacez et appuyez sur "
                "<kbd>E</kbd> pour zoomer sur les yeux de façon synchronisée sur tous les volets, changez de cadre actif "
                "avec <kbd>Tab</kbd> ou les flèches pour noter et marquer, pendant que la fiche Infos photo et l’histogramme "
                "RVB à droite suivent l’image active en direct."
            ),
            "img": "pro-compare-en.webp",
            "alt": "Atelier Flipic Lens Pro comparant cinq photos de Santorin côte à côte (trois en haut, deux en pleine largeur en bas) avec la fiche Infos photo ancrée synchronisée sur l’image active encadrée de blanc",
        },
        "eyes": {
            "h": "Zoom sur les yeux",
            "body": (
                "Appuyez sur <kbd>E</kbd> pour zoomer directement entre les yeux du sujet. En passant à la photo suivante, "
                "la zone de zoom reste verrouillée pour contrôler la netteté sur toute une rafale."
            ),
            "shots": [
                ["pro-eyes-fit.webp", "Une mariée ajustée à la fenêtre", "Photo entière"],
                ["pro-eyes-zoom.webp", "Après avoir appuyé sur E, zoom direct sur les yeux de la mariée", "Après appui sur E"],
            ],
        },
        "search": {
            "h": "Retrouver une photo par son contenu",
            "body": [
                (
                    "Appuyez sur <kbd>⌘F</kbd> et tapez « cat », « beach » ou « night » pour isoler les photos "
                    "correspondantes dans le dossier. La bande de vignettes n’affiche plus que les résultats."
                ),
                (
                    "Après un téléchargement unique de 141 Mo dans Réglages, vous pouvez aussi chercher des races précises "
                    "ou des phrases complètes (optimisé pour le chinois). La reconnaissance tourne sur votre Mac ; aucune "
                    "image n’est envoyée en ligne."
                ),
            ],
            "img": "pro-search-en.webp",
            "alt": "Recherche de cat dans un dossier mêlant chats, chiens et plats ; seuls les chats restent dans la bande",
        },
        "text": {
            "h": "Retrouver une photo par le texte qu’elle contient",
            "body": [
                (
                    "Cherchez « invoice », « notes de réunion » ou « mot de passe Wi-Fi » pour faire remonter en premier "
                    "les photos portant ces mots. Menus, affiches et reçus photographiés retrouvés sans tout faire défiler."
                ),
            ],
            "img": "pro-text-en.webp",
            "alt": "Une recherche sur invoice retrouve la photo d’une facture imprimée",
        },
        "ba": {
            "h": "Avant / après",
            "body": (
                "L’original et la version retouchée sont superposés. Maintenez <kbd>\\</kbd> pour afficher l’original et "
                "relâchez pour revoir la retouche. Vous pouvez aussi faire glisser une ligne de séparation ou régler "
                "l’opacité de la retouche. Flipic Lens repère la paire par nom de fichier, comme IMG_1234.RAF et "
                "IMG_1234-Edit.jpg, ou un fichier du même nom dans un dossier d’export."
            ),
            "img": "pro-before-after-en.webp",
            "alt": "Vue scindée avant/après : l’original à gauche, une retouche plus lumineuse et fraîche à droite",
        },
        "film": {
            "h": "Les dix rendus argentiques + LUTs 3D .cube personnalisées",
            "body": [
                (
                    "Sur les dix rendus intégrés au panneau Rendus argentiques, Portrait chaud et N&amp;B classique sont "
                    "gratuits. Les huit autres font partie de Pro : Chaleur du quotidien, Diapositive saturée, Menthe "
                    "fraîche, Couleurs fines, Nuit de cinéma, Gris sobre, N&amp;B doux et N&amp;B à gros grain. Pro importe "
                    "également vos propres LUTs 3D <code>.cube</code> (fichiers 17/33/64/65 points de Sony, Fujifilm, "
                    "DaVinci Resolve ou Adobe ; les grilles au-delà de 64 sont rééchantillonnées automatiquement). Tout "
                    "fonctionne pendant l’essai de 7 jours."
                ),
                (
                    "Appuyez sur <kbd>⇧F</kbd> pour ouvrir le panneau. Intensité, Grain et Halation sont réglables, le rendu "
                    "reste actif d’une photo à l’autre et vos originaux restent intacts. Enregistrer une copie, Exporter "
                    "sous (⌘S), Conversion par lot et les préréglages d’export prennent tous en charge les rendus intégrés "
                    "comme vos LUTs .cube."
                ),
            ],
            "img": "film-en.webp",
            "alt": "Panneau Rendus argentiques : dix vignettes de la photo actuelle au-dessus des curseurs Intensité, Grain et Halation",
        },
        "small_title": "Et aussi",
        "small": [
            [
                "Filtrer par liste de noms client",
                "Collez la liste brute de noms de photos ou de fins de numéros reçue par message ou e-mail (Photo › Filtrer par liste de noms…) pour faire correspondre entre extensions (.JPG → .ARW/RAW) et paires RAW+JPG, puis filtrer, tout marquer ou exporter les originaux.",
            ],
            [
                "Préréglages d’export",
                "Enregistrez vos réglages habituels et livrez un lot en une étape ; raccourcis ⌥⌘1 à ⌥⌘9. En plus du format, de la qualité, des limites de taille et du modèle de nom, un préréglage peut embarquer un rendu argentique/LUT, un cadre EXIF{wm}.",
            ],
            [
                "Afficher JPG et RAW comme une seule photo",
                "Si votre boîtier enregistre à la fois le JPG et le RAW, chaque paire ne compte que pour une photo afin de ne pas doubler le décompte. Appuyez sur V pour basculer entre les deux. Notes, marques, export et suppression traitent la paire d’un bloc.",
            ],
            [
                "Classer par note dans des dossiers",
                "Après notation, copiez ou déplacez les photos du dossier dans des sous-dossiers comme « 5 étoiles » et « 4 étoiles ».",
            ],
            [
                "Dossiers favoris",
                "Définissez jusqu’à neuf dossiers, puis appuyez sur ⌥1 à ⌥9 pendant la consultation pour y copier ou déplacer la photo affichée.",
            ],
            [
                "Supprimer les photos non retenues",
                "Après marquage ou notation, placez toutes les autres photos dans la corbeille en une fois — et restaurez-les aussitôt en cas d’erreur.",
            ],
            [
                "Ouvrir plusieurs photos dans votre éditeur",
                "Ouvrez d’un coup votre sélection filtrée dans Lightroom, Photoshop ou Capture One, en passant le fichier RAW lorsqu’il existe.",
            ],
            [
                "Fichiers associés de même nom",
                "Choisissez quels fichiers portant le même nom accompagnent la photo lors d’une copie, d’un déplacement ou d’une suppression, comme les sidecars .xmp, .dop et .pp3, ou le duo JPG + RAW.",
            ],
        ],
        "buy": "Acheter Pro",
        "price_note": (
            "Achat unique, mises à jour futures incluses. Votre clé s’affiche juste après le paiement. Aucun compte. "
            "La clé est réservée à votre usage personnel sur 2 de vos Mac au maximum."
        ),
        "trial": "Chaque téléchargement inclut 7 jours d’essai ; passé ce délai, les fonctions gratuites continuent de marcher.",
        "free_title": "Gratuit et Pro",
        "free_head": ["Fonction", "Gratuit", "Pro"],
        "free_rows": [
            ["Affichage, RAW instantané, cache SSD disques externes, HDR, diaporama", "Oui", "Oui"],
            ["Histogramme (H), écrêtage (J), focus peaking (K), collimateur AF (A)", "Oui", "Oui"],
            ["Notes par étoiles, libellés de couleur (XMP + Finder), marques, filtres", "Oui", "Oui"],
            ["Export vers un dossier, cadre photo EXIF, côte à côte, Mode tri", "Oui", "Oui"],
            ["Conversion par lot, renommage EXIF, filigranes et retrait des n° de série", "Oui", "Oui"],
            ["Atelier (5 vues, comparaison 2–9 photos, fiche Infos photo)", "", "Oui"],
            ["Zoom sur les yeux", "", "Oui"],
            ["Recherche par contenu ou texte dans l’image", "", "Oui"],
            ["Filtrage par liste de noms client", "", "Oui"],
            ["Avant / après", "", "Oui"],
            ["Fusionner JPG et RAW", "", "Oui"],
            ["Classer par note dans des dossiers", "", "Oui"],
            ["Dossiers favoris ⌥1–⌥9", "", "Oui"],
            ["Supprimer les photos non retenues", "", "Oui"],
            ["Envoyer tout un lot vers l’éditeur", "", "Oui"],
            ["Extensions liées personnalisées", "", "Oui"],
            ["Rendus argentiques : Portrait chaud, N&B classique", "Oui", "Oui"],
            ["Rendus argentiques : les huit autres + LUTs 3D .cube", "", "Oui"],
            ["Préréglages d’export", "", "Oui"],
        ],
        "faq": [
            [
                "Comment activer Pro ?",
                "La page de confirmation de paiement affiche votre clé ainsi qu’un bouton Activer dans Flipic Lens. Vous pouvez aussi copier la clé et la coller dans Flipic Lens › Réglages › Pro.",
            ],
            [
                "Faut-il une connexion Internet ?",
                "Uniquement lors de la première activation pour lier la clé à ce Mac (seuls des empreintes de la commande et de l’identifiant matériel sont transmis). Ensuite, l’app fonctionne hors ligne et vérifie de temps en temps ; après une longue période hors ligne (60 jours), une simple reconnexion rétablit la licence.",
            ],
            [
                "Sur combien de Mac puis-je l’activer ?",
                "Une clé est destinée à l’usage personnel de l’acheteur sur 2 de vos propres Mac au maximum. En cas de changement de Mac, désactivez-la sur l’ancien dans Réglages › Pro pour libérer l’emplacement. Si l’ancien Mac est hors service, écrivez-nous depuis À propos › Envoyer un avis dans l’app pour que nous la libérions.",
            ],
            [
                "J’ai perdu ma clé",
                'Passez par <a href="https://pay.flipic.app/recover?lang=en">Récupérer ma clé</a> avec l’adresse e-mail d’achat et les quatre derniers chiffres de votre carte.',
            ],
            [
                "J’ai téléchargé Flipic Lens sur le Mac App Store. Puis-je utiliser une clé achetée ici ?",
                (
                    'Non. Dans la <a href="https://apps.apple.com/app/id6829623097">version Mac App Store</a>, Pro '
                    "s’achète via Apple directement dans l’app (mensuel, annuel ou achat unique) et reste séparé des clés "
                    "flipic.app ; les deux ne se transfèrent pas. Pour utiliser une clé du site, téléchargez la version "
                    "proposée sur cette page."
                ),
            ],
            [
                "Flipic Lens reste-t-il open source ?",
                "Oui. La visionneuse et les fonctions de tri principales restent open source sous licence MIT. Le code de Pro n’est pas dans le dépôt public.",
            ],
        ],
    }

    GUIDES = [
        {
            "path": "/fr/compare/",
            "title": "Comparatif des visionneuses et logiciels de tri photo sur Mac",
            "short": "Comparatif outils photo Mac",
            "desc": (
                "Comparatif de Flipic Lens, Aperçu, Photos, Bridge, Photo Mechanic, FastRawViewer, XnView MP, "
                "ApolloOne, FlowVision et Lightroom Classic par modèle de prix et usage principal."
            ),
            "summary": "Panorama des visionneuses, outils de tri photo et catalogues sur Mac",
            "body": (
                "<p>Aucun logiciel ne convient à tous les flux photo sur Mac. Ce tableau sert de carte : choisissez selon "
                "la tâche à accomplir, puis ouvrez le comparatif détaillé qui vous concerne. Flipic Lens vise l’ouverture "
                "directe d’un dossier et le tri aux flèches ; les autres outils prennent l’avantage dès qu’il faut un "
                "catalogue, une gestion poussée des métadonnées, une analyse RAW capteur ou un flux de livraison.</p>\n"
                "<table><thead><tr><th>Outil</th><th>Modèle tarifaire</th><th>Import / catalogue</th><th>Meilleur usage</th></tr></thead><tbody>"
                '<tr><td><a href="/fr/">Flipic Lens</a></td><td>Gratuit ; Pro en option (achat unique)</td><td>Sans importation ; lit le dossier</td><td>Tri photo rapide sans catalogue aux flèches, étoiles XMP, marques et Mode tri.</td></tr>'
                '<tr><td><a href="/fr/guides/mac-preview-next-image/">Aperçu (Preview)</a></td><td>Inclus dans macOS</td><td>Sans bibliothèque ; ouvre les fichiers</td><td>Consulter ou annoter quelques images ou PDF, pas parcourir un dossier.</td></tr>'
                '<tr><td><a href="https://support.apple.com/guide/photos/welcome/mac">Photos</a></td><td>Inclus dans macOS</td><td>Importe dans une photothèque</td><td>Photothèque personnelle synchronisée entre appareils Apple, pas un outil de dérushage.</td></tr>'
                '<tr><td><a href="/fr/guides/adobe-bridge-alternative-mac/">Adobe Bridge</a></td><td>Gratuit</td><td>Explorateur de dossiers ; Photo Downloader en option</td><td>Métadonnées, mots-clés, Camera Raw et traitements par lot Adobe.</td></tr>'
                '<tr><td><a href="/fr/guides/photo-mechanic-alternative-mac/">Photo Mechanic</a></td><td>Licence payante ; abonnement ou perpétuelle</td><td>Basé sur les dossiers ; ingestion en option ; Plus ajoute un catalogue</td><td>Ingestion haute cadence, IPTC, mots-clés et livraison presse/clients.</td></tr>'
                '<tr><td><a href="/fr/guides/fastrawviewer-alternative-mac/">FastRawViewer</a></td><td>Licence payante</td><td>Sans catalogue ; parcours de dossiers</td><td>Histogramme RAW réel, contrôle d’exposition et focus peaking.</td></tr>'
                '<tr><td><a href="/fr/guides/xnview-mp-alternative-mac/">XnView MP</a></td><td>Gratuit (usage perso / non commercial) ; licence pro payante</td><td>Explorateur de dossiers ; catalogue optionnel</td><td>Liste immense de formats, conversion par lot et usage multiplateforme.</td></tr>'
                '<tr><td><a href="/fr/guides/apolloone-alternative/">ApolloOne</a></td><td>Version gratuite ; Max Edition payante</td><td>Sans importation ; lit les dossiers</td><td>Métadonnées natives Mac, HDR, piles, vue scindée et retouches rapides.</td></tr>'
                '<tr><td><a href="/fr/guides/flowvision-alternative/">FlowVision</a></td><td>Gratuit, open source (GPL-3.0)</td><td>Explorateur de dossiers</td><td>Parcours en mur d’images ou en grille de photos et vidéos.</td></tr>'
                '<tr><td><a href="/fr/guides/cull-before-lightroom/">Lightroom Classic</a></td><td>Abonnement</td><td>Importation requise dans un catalogue</td><td>Développement RAW, retouche et gestion de catalogue à long terme.</td></tr>'
                "</tbody></table>\n"
                "<h2>Comment choisir rapidement</h2>\n"
                "<ul>"
                "<li><strong>Ouvrir un dossier et trier sans attendre :</strong> Flipic Lens, sans importation et avec notes XMP. Aperçu ouvre un fichier mais ne parcourt pas un dossier tout seul.</li>"
                "<li><strong>Métadonnées, mots-clés ou flux Adobe :</strong> Adobe Bridge.</li>"
                "<li><strong>Ingestion à haut débit, IPTC et livraison :</strong> Photo Mechanic.</li>"
                "</ul>\n"
                "<p><strong>Histogramme RAW capteur, exposition et focus peaking :</strong> FastRawViewer.<br>"
                "<strong>Nombreux formats, conversion par lot ou Linux :</strong> XnView MP.<br>"
                "<strong>Métadonnées natives Mac, HDR, piles et retouches rapides :</strong> ApolloOne.<br>"
                "<strong>Navigation mur d’images / grille avec vidéo :</strong> FlowVision.<br>"
                "<strong>Développement et catalogue longue durée :</strong> Lightroom Classic.</p>\n"
                "<h2>Ce que couvre Flipic Lens (mis à jour pour 1.0.86)</h2>\n"
                "<p>Flipic Lens lit le dossier ouvert sans rien importer : double-cliquez sur une photo et faites défiler "
                "aux flèches. Maintenez 0 pour zoomer à 100 % sous le curseur, appuyez sur C ou ⇧C pour comparer deux ou "
                "quatre vues en zoom synchronisé, H/J/K/A pour l’histogramme, l’écrêtage, le focus peaking et le collimateur "
                "AF, 1 à 5 pour noter (avec une option pour empêcher un second appui d’effacer les étoiles), 6 à 9 (y compris "
                "au pavé numérique) pour les libellés de couleur, P pour marquer, ⇧D pour filtrer par période en un instant, "
                "et une pile chronologique ⌘Z Annuler / ⇧⌘Z Rétablir couvrant notes, couleurs, marques, rotations et Corbeille. "
                "Exporter vers un dossier permet de choisir chaque format RAW/JPG individuellement (CR3, ARW ou JPG + "
                "<code>.xmp</code> en option) avec barre de progression en direct et Annuler. Sur disque externe exFAT/NTFS, "
                "un dossier de 50 000 photos se liste en moins d’une seconde et 170 000 photos s’ouvrent dans l’Atelier en "
                "environ 2 secondes, grâce au cache d’aperçus de 500 Mo sur le SSD interne. Le Mode tri regroupe rafales, "
                f"doublons, yeux fermés et flous localement sur votre Mac. L’app pèse environ {SIZE}, est sous licence MIT "
                "et garde vos photos en local. Pro est un achat unique (7 jours d’essai) ajoutant la grille de l’Atelier, "
                "les filtres type de fichier + étoiles, la mémorisation des compteurs d’étoiles, le zoom sur les yeux, "
                "la recherche par contenu/texte, le filtrage par liste de noms client et les LUTs 3D .cube personnalisées.</p>\n"
                '<p>Comparatifs par scénario : <a href="/fr/guides/cull-large-photo-folders-exfat-mac/">100 000+ photos et disques externes exFAT comparés</a> · '
                '<a href="/fr/guides/multi-camera-raw-jpg-culling-export-mac/">Tri multi-boîtiers RAW+JPG et export sélectif comparés</a> · '
                '<a href="/fr/guides/mac-photo-viewer-benchmark/">Benchmarks reproductibles vitesse et mémoire</a>.</p>\n'
                "<h2>Ce que ce tableau ne couvre pas</h2>\n"
                "<p>Les tarifs exacts, la prise en charge des nouveaux boîtiers et les écosystèmes de plugins évoluent. "
                "Ce tableau compare uniquement le modèle tarifaire et l’usage principal de chaque logiciel ; vérifiez le site "
                "de l’éditeur avant d’acheter. Pour les détails ligne par ligne, ouvrez les comparatifs individuels ci-dessus.</p>\n"
                '<p>Pour la liste complète des projets libres, voir <a href="/fr/guides/open-source-image-viewers-mac/">les visionneuses open source sur Mac</a>.</p>'
            ),
            "howto": None,
            "faq": [
                [
                    "Quelle application choisir pour trier un dossier photo sur Mac ?",
                    "Commencez par Flipic Lens si vous voulez ouvrir un dossier, défiler aux flèches, vérifier la netteté et noter sans importer. Passez sur Bridge, Photo Mechanic ou Lightroom Classic si la même étape impose déjà des métadonnées poussées, de l’ingestion ou un catalogue.",
                ],
                [
                    "Faut-il importer dans Lightroom avant de faire le tri ?",
                    "Non. Vous pouvez faire le premier tri dans Flipic Lens et n’importer que les photos retenues dans Lightroom Classic ; les notes XMP suivent automatiquement avec les fichiers.",
                ],
                [
                    "Lesquels de ces logiciels proposent une vue en grille ?",
                    "L’Atelier Pro de Flipic Lens dispose d’une grille par projet ; Bridge, XnView MP, ApolloOne et FlowVision proposent aussi une vue grille ou vignettes. La version gratuite de Flipic Lens inclut déjà une bande de vignettes.",
                ],
                [
                    "Les prix exacts sont-ils indiqués ici ?",
                    "Non. Le tableau n’indique que le modèle tarifaire. Consultez chaque éditeur pour les tarifs et licences en vigueur.",
                ],
            ],
            "title_suffix": True,
            "updated": UPDATED,
            "published": "2026-11-08",
        },
        {
            "path": "/fr/guides/cull-large-photo-folders-exfat-mac/",
            "title": "Meilleure visionneuse photo Mac pour 100 000+ photos et disques exFAT (comparatif 2026)",
            "short": "100 000+ photos et disques exFAT",
            "desc": (
                "Comparatif de Flipic Lens, Photo Mechanic, Adobe Bridge, FastRawViewer et Lightroom Classic "
                "pour ouvrir 50 000 à 170 000 photos sur disque externe exFAT ou NTFS sur Mac."
            ),
            "summary": "Comment les logiciels de tri Mac gèrent 50 000 à 170 000 photos sur exFAT et disques externes",
            "body": (
                "<p>La plupart des visionneuses photo sur Mac semblent rapides sur 200 JPEG posés sur le SSD interne. "
                "Mettez 50 000 à 170 000 photos dans un seul dossier sur un disque dur externe exFAT ou NTFS, et le décor "
                "change radicalement : le listage bloque pendant plusieurs minutes, les vignettes restent noires ou une "
                "indexation en arrière-plan sature la bande passante USB avant même la première image.</p>\n"
                '<p>Ce guide compare comment <strong><a href="/fr/">Flipic Lens</a> (1.0.84–1.0.87)</strong>, '
                "<strong>Photo Mechanic / Plus</strong>, <strong>Adobe Bridge</strong>, <strong>FastRawViewer</strong>, "
                "<strong>Lightroom Classic</strong> et le <strong>Finder de macOS</strong> abordent les très gros dossiers "
                "et disques externes — pour choisir l’outil adapté à vos archives ou reportages sur plusieurs jours.</p>\n"
                "<h2>Comparatif côte à côte sur gros dossiers et disques externes</h2>\n"
                "<table><thead><tr><th>Capacité</th><th>Flipic Lens (1.0.87)</th><th>Photo Mechanic / Plus</th><th>Adobe Bridge</th><th>FastRawViewer</th><th>Lightroom Classic</th></tr></thead><tbody>\n"
                "<tr><td>Catalogue / importation requis</td><td>Non (dossier direct)</td><td>Non (Plus ajoute un catalogue optionnel pour 1 M+ photos)</td><td>Non (dossier direct)</td><td>Non (dossier direct)</td><td>Oui (importation catalogue requise)</td></tr>\n"
                "<tr><td>Listage gros dossier exFAT / NTFS</td><td>50 000 photos en &lt;1 s (évite les requêtes par fichier) ; 1re vue sur 150k en 0,2–0,3 s ; Atelier 170k en ~2 s</td><td>Lecteur rapide d’aperçus intégrés ; Camera Bits recommande un SSD pour 100k bruts ou le catalogue Plus</td><td>Explorateur de dossiers ; Adobe recommande un SSD local pour le travail actif plutôt qu’un disque externe lent</td><td>Lecture directe dossier et aperçus/RAW ; licence payante</td><td>Rapide après import, mais l’import initial et les aperçus prennent du temps</td></tr>\n"
                "<tr><td>Cache d’aperçus disque externe</td><td>Cache LRU 500 Mo intégré sur SSD interne du Mac + préfixe RAW 4 Mo + I/O séquentiel mono-voie</td><td>Disk Cache, Sort Cache et RAM Cache configurables (éviter de surdimensionner le cache disque au démarrage)</td><td>Cache central sur le disque système + Export du cache dans le dossier en option pour disques nomades</td><td>RAM et threads de décodage RAW configurables</td><td>Aperçus stockés à côté du catalogue (SSD local recommandé)</td></tr>\n"
                "<tr><td>Compteurs d’étoiles à la réouverture</td><td>L’Atelier mémorise les notes déjà lues et les affiche tout de suite ; relit les fichiers modifiés dans Lightroom/Bridge</td><td>Lit XMP/IPTC ; Plus indexe les métadonnées en base</td><td>Lit depuis le cache central/dossier et XMP</td><td>Lit les fichiers annexes XMP par dossier</td><td>Instantané dans le catalogue une fois importé</td></tr>\n"
                "<tr><td>Filtre par période sur 100k+ photos</td><td>Intégré (<kbd>⇧D</kbd>) par date de modif/création/ajout + raccourcis (Aujourd’hui, 7 j, 30 j, Cette année), instantané</td><td>Tri/filtre/recherche en planche-contact et catalogue Plus</td><td>Panneau Filtre (date création/modif, type, note)</td><td>Navigation et tri ; filtre par plage de dates non mentionné sur le site officiel</td><td>Barre de filtre Bibliothèque par date de prise de vue</td></tr>\n"
                "<tr><td>Analyse IA / texte en arrière-plan</td><td>Demande avant de scanner au-delà de 10 000 photos internes / 3 000 externes ; peut scanner le filtre actif seul</td><td>Aucune détection IA yeux fermés/flou listée sur le site officiel</td><td>Aucune détection IA yeux fermés/flou listée sur le site officiel</td><td>Aucune détection IA yeux fermés/flou listée sur le site officiel</td><td>Tri assisté dans la Bibliothèque / fenêtre d’importation</td></tr>\n"
                f"<tr><td>Modèle tarifaire</td><td>Cœur MIT gratuit ; Pro optionnel en achat unique ({SIZE})</td><td>Payant (abonnement ou perpétuelle)</td><td>Gratuit</td><td>Licence payante</td><td>Abonnement</td></tr>\n"
                "</tbody></table>\n"
                "<h2>Pourquoi les disques externes exFAT et NTFS mettent à genoux les visionneuses Mac classiques</h2>\n"
                "<p>Fin 2026, nous avons analysé de vraies archives de photographes montant jusqu’à 170 000 photos sur des "
                "disques USB exFAT de 4 To sous macOS 26 et 27. Quatre pièges système expliquaient l’essentiel des blocages "
                "de plusieurs minutes et des vignettes noires :</p>\n"
                "<ol>\n"
                "<li><strong>Recherches quadratiques de répertoire sur exFAT / NTFS :</strong> énumérer un dossier macOS en "
                "ignorant les fichiers cachés ou appeler des résolutions de chemin par fichier (<code>statfs</code>, "
                "<code>faccessat</code> via <code>standardizedFileURL</code>) force les pilotes non-APFS à parcourir "
                "linéairement la table des noms à chaque entrée — transformant 50 000 fichiers en plus de deux minutes "
                "(ou des heures sur 170 000 fichiers). Flipic Lens 1.0.77–1.0.84 a supprimé ces sondes par fichier dans "
                "la visionneuse comme dans l’Atelier, faisant passer le listage de 50 000 photos exFAT d’environ 155 s à "
                "moins d’une seconde.</li>\n"
                "<li><strong>Bloquer la première photo derrière le scan complet :</strong> ouvrir une image dans un dossier "
                "de 150 000 fichiers figeait autrefois l’écran pendant ~11 secondes le temps de tout lister. Flipic Lens "
                "affiche désormais la photo cliquée en 0,2–0,3 s pendant que le reste du dossier se charge en arrière-plan ; "
                "l’Atelier Pro ouvre 170 000 photos en ~2 secondes.</li>\n"
                "<li><strong>Scans automatiques sur disques géants :</strong> lancer d’office la détection yeux fermés, "
                "flous, rafales ou OCR sur 100 000 fichiers externes sature n’importe quel disque USB. Depuis la 1.0.82, "
                "Flipic Lens marque automatiquement une pause au-delà de 3 000 photos externes (10 000 en interne) et vous "
                "demande si vous voulez analyser seulement la tranche filtrée — par exemple les 7 derniers jours (<kbd>⇧D</kbd>) "
                "ou les 3★+ — ou ne pas analyser du tout.</li>\n"
                "<li><strong>Lectures à zéro depuis le cache macOS sur certains volumes exFAT :</strong> sur les versions "
                "récentes de macOS, certains disques externes exFAT renvoient parfois des octets à zéro depuis le cache "
                "fichier système alors que le fichier est intact. Flipic Lens 1.0.80 repère ces lectures nulles et relance "
                "automatiquement avec <code>F_NOCACHE</code> au lieu d’afficher une image noire.</li>\n"
                "</ol>\n"
                "<h2>Où chaque outil prend l’avantage</h2>\n"
                "<ul>\n"
                "<li><strong>Choisissez Flipic Lens</strong> si vous branchez un gros disque d’archives exFAT/NTFS ou un "
                "reportage de plusieurs jours sur Mac, que vous voulez les photos à l’écran en moins de 2 secondes sans "
                "catalogue, un cache automatique de 500 Mo sur SSD interne, les compteurs d’étoiles mémorisés dans l’Atelier "
                "et le filtre par période <kbd>⇧D</kbd> instantané, le tout en logiciel MIT gratuit (avec Pro optionnel en "
                "achat unique).</li>\n"
                "<li><strong>Choisissez Photo Mechanic / Photo Mechanic Plus</strong> si vous ingérez vos cartes sous "
                "pression de bouclage, saisissez des légendes/mots-clés IPTC à grande échelle, livrez directement en FTP/"
                "galeries ou avez besoin d’une base multi-disques indexant plus d’un million d’images.</li>\n"
                "<li><strong>Choisissez Adobe Bridge</strong> si vous voulez un explorateur gratuit très lié à Camera Raw, "
                "aux modèles de métadonnées/mots-clés et aux traitements Creative Cloud — idéalement en travaillant sur un "
                "SSD rapide ou avec cache exporté dans le dossier.</li>\n"
                "<li><strong>Choisissez FastRawViewer</strong> si votre priorité est d’évaluer l’histogramme RAW capteur "
                "avant dématriçage et la marge de récupération des hautes lumières avant d’ouvrir votre dérawtiseur.</li>\n"
                "<li><strong>Choisissez Lightroom Classic</strong> lorsque vient le moment de développer, masquer et gérer "
                "un catalogue sur le long terme ; faire le premier tri dans Flipic Lens évite d’encombrer le catalogue avec "
                "les RAW rejetés tout en conservant vos étoiles XMP standard.</li>\n"
                "</ul>\n"
                '<p>Retrouvez les mesures détaillées et la commande CLI reproductible dans le <a href="/fr/guides/mac-photo-viewer-benchmark/">benchmark vitesse et mémoire Flipic Lens</a>, '
                'consultez notre <a href="/fr/guides/fast-photo-viewer-external-hard-drive-mac/">guide de dépannage des disques externes</a>, '
                'ou comparez les flux d’export multi-boîtiers dans <a href="/fr/guides/multi-camera-raw-jpg-culling-export-mac/">Tri multi-boîtiers RAW+JPG et export sélectif sur Mac</a>. '
                'Vue d’ensemble : <a href="/fr/compare/">comparatif des visionneuses et logiciels de tri photo Mac</a>.</p>'
            ),
            "howto": None,
            "faq": [
                [
                    "Pourquoi un dossier de 50 000 photos sur un disque exFAT s’ouvre-t-il si lentement sur Mac ?",
                    "Sur exFAT, FAT et NTFS, les interrogations de chemin par fichier (statfs, faccessat ou vérification des attributs cachés) évoluent de façon linéaire à chaque entrée du répertoire, transformant des dizaines de milliers de fichiers en minutes d’E/S. Supprimer ces sondes par fichier et mettre les aperçus en cache sur le SSD interne du Mac ramène le listage sous la seconde.",
                ],
                [
                    "Flipic Lens peut-il ouvrir 170 000 photos sans les importer dans un catalogue ?",
                    "Oui. Flipic Lens n’importe jamais et ne construit aucun catalogue. Double-cliquer sur une image dans un dossier de 150 000 photos l’affiche en 0,2–0,3 s pendant que le reste se charge en arrière-plan, et l’Atelier Pro ouvre 170 000 photos en environ 2 secondes.",
                ],
                [
                    "Flipic Lens va-t-il lancer tout seul une analyse IA ou OCR sur mon archive de 100 000 photos ?",
                    "Non. Au-delà de 10 000 photos sur disque interne ou 3 000 sur disque externe, Flipic Lens demande confirmation avant de lancer la détection des yeux fermés, du flou, des rafales ou du texte, et permet de n’analyser que le sous-ensemble filtré (par exemple après un filtre par période avec ⇧D).",
                ],
                [
                    "Si je modifie mes étoiles plus tard dans Lightroom ou Bridge, Flipic Lens affichera-t-il d’anciennes notes ?",
                    "Non. Même si l’Atelier mémorise les étoiles déjà lues pour afficher les compteurs dès la réouverture, il vérifie les dates de modification des fichiers et des .xmp et relit automatiquement toute photo renotée dans un autre logiciel.",
                ],
            ],
            "title_suffix": True,
            "updated": UPDATED,
            "published": "2026-12-13",
        },
        {
            "path": "/fr/guides/multi-camera-raw-jpg-culling-export-mac/",
            "title": "Tri photo multi-boîtiers RAW+JPG et export sélectif sur Mac : comparatif (2026)",
            "short": "Tri multi-boîtiers RAW+JPG & export",
            "desc": (
                "Comparatif de Flipic Lens 1.0.87, Photo Mechanic, FastRawViewer, Adobe Bridge et Lightroom Classic "
                "sur le filtrage CR3/ARW, l’export sélectif RAW/JPG avec .xmp, les tags couleur, la barre de progression "
                "et l’annulation chronologique."
            ),
            "summary": "Filtrage RAW+JPG multi-boîtiers, export sélectif, libellés couleur et Annuler fiable comparés",
            "body": (
                "<p>Un mariage, un concert ou une commande corporate sort rarement d’un seul boîtier aujourd’hui. Un même "
                "dossier réunit souvent des Canon <code>.CR3</code>, Sony <code>.ARW</code>, Fuji <code>.RAF</code> et "
                "leurs <code>.JPG</code> ou <code>.HEIC</code> associés — et après le tri, il faut remettre "
                "<em>uniquement</em> les Canon CR3 notés 5 étoiles (avec leurs fichiers annexes <code>.xmp</code>) à un "
                "retoucheur, ou exporter seulement les JPG associés pour une sélection client rapide, sans réencoder un "
                "seul octet.</p>\n"
                '<p>Ce comparatif met face à face <strong><a href="/fr/">Flipic Lens</a> (1.0.83–1.0.87)</strong>, '
                "<strong>Photo Mechanic</strong>, <strong>FastRawViewer</strong>, <strong>Adobe Bridge</strong> et "
                "<strong>Lightroom Classic</strong> sur les détails concrets de tri et de livraison que les photographes "
                "rencontrent chaque semaine.</p>\n"
                "<h2>Comparatif détaillé du tri et de l’export sélectif</h2>\n"
                "<table><thead><tr><th>Point de flux</th><th>Flipic Lens (1.0.87)</th><th>Photo Mechanic</th><th>FastRawViewer</th><th>Adobe Bridge</th><th>Lightroom Classic</th></tr></thead><tbody>\n"
                "<tr><td>Filtrer par format RAW précis + étoiles</td><td>L’Atelier combine Type de fichier (CR3, ARW, JPG…) avec les étoiles et marques</td><td>Filtre/tri par extension, notes, classes couleur et tags</td><td>Vue dossier avec paires RAW+JPEG ; filtre par note/libellé</td><td>Panneau Filtre combinant Type, Note et Libellé couleur (logique ET)</td><td>Filtre de bibliothèque (Type / Appareil + Note / Libellé) après import</td></tr>\n"
                "<tr><td>Export dossier RAW seul / JPG seul (sans réencodage)</td><td>Exporter vers un dossier n’affiche que les formats présents avec leurs effectifs ; cochez CR3/ARW séparément + option <code>.xmp</code> ; ou JPG/HEIC/PNG seuls</td><td>Copier/Déplacer gère RAW+JPEG (Paire / RAW seul / JPEG seul) avec <code>.xmp</code> automatique</td><td>Copie/Déplacement vers <code>_Selected</code> / dossier choisi en gardant la paire RAW+JPEG</td><td>Filtrer par type dans le panneau puis copier/déplacer la sélection</td><td>Module Export (Original + Paramètres copie RAW + <code>.xmp</code>)</td></tr>\n"
                "<tr><td>Progression d’export par lot et Annuler</td><td>Feuille de progression avec compteur, %, fichier en cours et Annuler / <kbd>Échap</kbd> sur Export dossier, Classer par note et Conversion par lot</td><td>Fenêtre de tâches/progression avec annulation sur Copie/Déplacement et Ingestion</td><td>Progression et arrêt sur les copies/déplacements par lot</td><td>Progression de copie/export en arrière-plan</td><td>Barre de progression en haut à gauche avec croix d’annulation</td></tr>\n"
                "<tr><td>Libellés couleur et pavé numérique</td><td>6–9 (Rouge/Jaune/Vert/Bleu) en rangée principale et pavé numérique, attribution par lot dans Visionneuse + Atelier, écriture XMP + tags Finder</td><td>Classes couleur par raccourcis configurables (et pavé numérique) en XMP/IPTC</td><td>Libellés couleur par raccourcis configurables en XMP</td><td>Libellés couleur 6–9 (XMP)</td><td>Libellés couleur 6–9 (Catalogue / XMP)</td></tr>\n"
                "<tr><td><kbd>⌘Z</kbd> Annuler &amp; <kbd>⇧⌘Z</kbd> Rétablir chronologiques</td><td>Chronologie unifiée dans Visionneuse et Atelier sur notes, couleurs, marques, rotations et Corbeille</td><td>Annulation sur tags, notes et planche-contact</td><td>Annulation sur métadonnées et déplacements de rejet</td><td>Annulation sur notes, libellés et opérations fichier</td><td>Historique Annuler/Rétablir du catalogue</td></tr>\n"
                "<tr><td>Empêcher un double appui étoile d’effacer la note</td><td>Option dans Réglages › Affichage › Note (désactivée, rappuyer sur <kbd>2</kbd> garde 2★ ; le raccourci « 0 étoile » personnalisable ou <kbd>⌘Z</kbd> efface ; <kbd>0</kbd> reste dédié au zoom 100 %)</td><td>Rappuyer sur la même note la conserve (0 efface)</td><td>Touches de notation configurables ; 0 efface</td><td>1–5 fixe la note (0 efface)</td><td>1–5 fixe la note (0 efface)</td></tr>\n"
                f"<tr><td>Modèle tarifaire</td><td>Cœur MIT gratuit ; Pro optionnel en achat unique ({SIZE})</td><td>Payant (abonnement ou perpétuelle)</td><td>Licence payante</td><td>Gratuit</td><td>Abonnement</td></tr>\n"
                "</tbody></table>\n"
                "<h2>Quatre détails pratiques ajoutés dans Flipic Lens 1.0.83–1.0.87</h2>\n"
                "<ol>\n"
                "<li><strong>Export sélectif par boîtier sans toucher aux originaux (1.0.85) :</strong> dans la visionneuse "
                "gratuite comme dans l’Atelier Pro, <strong>Exporter vers un dossier</strong> inspecte la sélection en cours "
                "et ne liste que les formats réellement présents avec leur nombre exact — par exemple <em>CR3 (142)</em> et "
                "<em>ARW (88)</em> sous « RAW uniquement », ou <em>JPG / HEIC / PNG</em> sous « JPG uniquement ». Les "
                "fichiers annexes <code>.xmp</code> portant vos notes et libellés sont inclus par défaut et désactivables "
                "en un clic. Combinez cela avec le nouveau filtre Type de fichier de l’Atelier pour isoler « 5★ + CR3 » "
                "avant l’export.</li>\n"
                "<li><strong>Barre de progression en temps réel avec Annuler (1.0.83) :</strong> copier des centaines de RAW "
                "de 60 Mo vers un SSD client ne se fait plus à l’aveugle. Exporter vers un dossier, Classer par note et "
                "Convertir le format par lot affichent tous une feuille de progression avec compteur, pourcentage et nom du "
                "fichier en cours, plus un bouton Annuler (ou <kbd>Échap</kbd>) qui termine proprement le fichier en cours "
                "avant de s’arrêter. Les petites copies de 1 à 3 photos se font sans faire clignoter de fenêtre.</li>\n"
                "<li><strong>Raccourcis couleur 6–9 + pavé numérique + <kbd>⌘Z</kbd> / <kbd>⇧⌘Z</kbd> unifiés (1.0.83 &amp; 1.0.86) :</strong> "
                "Visionneuse et Atelier gèrent désormais 6 (rouge), 7 (jaune), 8 (vert) et 9 (bleu) sur la rangée supérieure "
                "comme sur le pavé numérique — y compris l’attribution par lot sur sélection multiple, avec pastilles de "
                "couleur sur les vignettes et grands aperçus. Chaque note, libellé couleur, marque, rotation et suppression "
                "rejoint une même pile chronologique Annuler/Rétablir : appuyer sur <kbd>⌘Z</kbd> après avoir effacé une "
                "note rétablit toujours la note, sans ressortir par surprise une vieille photo supprimée de la Corbeille.</li>\n"
                "<li><strong>Protection optionnelle contre l’effacement par double appui (1.0.83) :</strong> certains "
                "photographes aiment taper deux fois sur <kbd>2</kbd> pour remettre à zéro d’une seule main ; d’autres "
                "effacent accidentellement des 2★ en harmonisant un lot mêlant 1★ et 2★. Dans <strong>Réglages › Affichage › "
                "Note</strong>, Flipic Lens permet désormais de décocher « Appuyer à nouveau sur la même touche d’étoile "
                "efface la note » — les deux habitudes coexistent sans rien imposer.</li>\n"
                "</ol>\n"
                "<h2>Comment choisir le bon outil</h2>\n"
                "<ul>\n"
                "<li><strong>Choisissez Flipic Lens</strong> si vous shootez en multi-boîtiers RAW+JPG sur Mac et cherchez "
                "un tri gratuit sans catalogue, l’export sélectif CR3/ARW/JPG avec <code>.xmp</code> et progression annulable, "
                "les libellés couleur 6–9 au pavé numérique, un Annuler chronologique fiable, et en option la grille de "
                "l’Atelier + filtre par type de fichier en achat unique.</li>\n"
                "<li><strong>Choisissez Photo Mechanic</strong> si vous avez aussi besoin de l’ingestion multi-cartes "
                "simultanée, des Code Replacements IPTC, de mots-clés structurés et de l’envoi direct FTP/galeries.</li>\n"
                "<li><strong>Choisissez Adobe Bridge</strong> si vous voulez un navigateur gratuit intégré à l’univers Adobe "
                "avec modèles de métadonnées riches, collections et passage direct dans Camera Raw.</li>\n"
                "<li><strong>Choisissez FastRawViewer</strong> si le contrôle de l’histogramme RAW capteur avant dématriçage "
                "et la remontée des ombres (Shadow Boost) priment sur la répartition multi-boîtiers.</li>\n"
                "<li><strong>Choisissez Lightroom Classic</strong> pour le développement RAW complet et le catalogage à long "
                "terme — n’y importer que vos sélections notées/exportées depuis Flipic Lens garde un catalogue léger.</li>\n"
                "</ul>\n"
                '<p>Vous manipulez aussi 50 000 à 170 000 photos sur disque dur externe ? Lisez <a href="/fr/guides/cull-large-photo-folders-exfat-mac/">Meilleure visionneuse photo Mac pour 100 000+ photos et disques exFAT</a>, '
                'ou parcourez les dix outils dans <a href="/fr/compare/">le comparatif des visionneuses et outils de tri photo sur Mac</a>.</p>'
            ),
            "howto": None,
            "faq": [
                [
                    "Flipic Lens peut-il exporter uniquement les Canon CR3 ou uniquement les Sony ARW d’un dossier mixte ?",
                    "Oui. Depuis la version 1.0.85, Exporter vers un dossier détecte les formats présents dans votre sélection et permet de cocher individuellement chaque format RAW (CR3, ARW…) avec son compteur, tout en embarquant les fichiers annexes .xmp correspondants si souhaité.",
                ],
                [
                    "Exporter vers un dossier réencode-t-il mes fichiers RAW ou JPG ?",
                    "Non. Exporter vers un dossier copie ou déplace les originaux à l’octet près avec leurs .xmp optionnels, accompagné d’une barre de progression en direct et du bouton Annuler. Utilisez Conversion par lot ou Exporter sous lorsque vous souhaitez volontairement redimensionner ou réencoder.",
                ],
                [
                    "Les libellés couleur 6–9 fonctionnent-ils au pavé numérique et dans Lightroom ?",
                    "Oui. Depuis la 1.0.86, la visionneuse et l’Atelier prennent en charge les touches 6 à 9 sur la rangée principale et sur le pavé numérique (en unitaire ou par lot), en écrivant les libellés couleur XMP standard et les tags Finder.",
                ],
                [
                    "Comment empêcher qu’un second appui sur la même touche d’étoile remette ma note à 0 ?",
                    "Ouvrez Réglages › Affichage › Note et décochez « Appuyer à nouveau sur la même touche d’étoile efface la note ». Une fois désactivée, appuyer deux fois sur 2 laisse la photo à 2 étoiles ; utilisez le raccourci « 0 étoile » (personnalisable dans Raccourcis) ou ⌘Z pour effacer (0 reste le zoom 100 %).",
                ],
            ],
            "title_suffix": True,
            "updated": UPDATED,
            "published": "2026-12-13",
        },
        {
            "path": "/fr/guides/photo-mechanic-alternative-mac/",
            "title": "Alternative à Photo Mechanic sur Mac : une visionneuse de tri gratuite",
            "short": "Alternative à Photo Mechanic",
            "desc": (
                "Photo Mechanic est un outil pro payant bien plus complet. Flipic Lens est une visionneuse Mac gratuite "
                "et open source pour défiler vite, contrôler la netteté, noter et marquer."
            ),
            "summary": "Une option plus légère et gratuite pour parcourir, vérifier la netteté, noter et marquer",
            "body": (
                "<p>Photo Mechanic est un navigateur photo professionnel payant et éprouvé édité par Camera Bits. Il est "
                "conçu pour les flux à fort volume — ingestion, sélection, métadonnées et envoi — et fait bien plus que "
                '<a href="/fr/">Flipic Lens</a>. Si votre besoin principal est d’ouvrir un dossier, parcourir vos images, '
                "contrôler la netteté, noter et marquer, Flipic Lens constitue une alternative gratuite et open source pour "
                "ce périmètre plus resserré.</p>\n"
                "<h2>Ce pour quoi Photo Mechanic est conçu</h2>\n"
                "<p>Photo Mechanic est un véritable outil de production complet. Il met en avant la copie de cartes avec tri "
                "pendant l’ingestion, une planche-contact rapide, la saisie de mots-clés et de métadonnées IPTC, la copie/"
                "suppression/renommage en série, la comparaison côte à côte et l’envoi direct vers des galeries ou serveurs. "
                "Sa déclinaison Plus ajoute une base d’images pour cataloguer vos fichiers sur plusieurs disques.</p>\n"
                "<p>Cette richesse est sa raison d’être. Si vous shootez pour des clients ou agences avec ingestion, "
                "légendage et livraison dans un seul outil, Photo Mechanic reste le logiciel le plus complet. C’est un "
                "logiciel payant avec version d’essai ; consultez Camera Bits pour ses licences actuelles.</p>\n"
                "<h2>Ce que couvre Flipic Lens</h2>\n"
                "<p>Flipic Lens part d’un dossier, pas d’un catalogue. Copiez la carte vous-même, double-cliquez sur une "
                "photo et appuyez sur <kbd>←</kbd> <kbd>→</kbd> pour parcourir le dossier. Aucune étape d’importation, "
                "aucune bibliothèque à entretenir. La promesse est plus modeste que celle de Photo Mechanic, et c’est voulu.</p>\n"
                "<p>Pour le tri photo, les touches essentielles répondent présent. Maintenez <kbd>0</kbd> pour zoomer à "
                "100 % sous le curseur et juger la mise au point. Appuyez sur <kbd>1</kbd> à <kbd>5</kbd> pour noter, "
                "<kbd>P</kbd> pour marquer vos sélections. Appuyez sur <kbd>C</kbd> pour comparer deux photos côte à côte "
                "ou <kbd>⇧C</kbd> pour quatre, avec zoom et déplacement synchronisés. Le Mode tri regroupe rafales "
                "similaires, doublons exacts, yeux fermés et photos floues sur votre Mac avant de décider quoi supprimer. "
                "L’affichage, les notes, les marques, la comparaison et le Mode tri sont gratuits.</p>\n"
                f'<figure><img class="shot" src="{SHOTS}filmstrip.webp" alt="Bande de vignettes et navigation aux flèches dans Flipic Lens" width="1440" height="900" loading="lazy" decoding="async"><figcaption>Flipic Lens : ouvrez une photo, puis parcourez tout le dossier aux flèches.</figcaption></figure>\n'
                "<h2>Où se situent les différences</h2>\n"
                "<p>Photo Mechanic garde l’avantage dès qu’il faut automatiser l’ingestion, éditer des métadonnées "
                "détaillées, gérer des mots-clés et livrer. Flipic Lens prend l’avantage pour ouvrir un dossier sur-le-champ "
                "— même 50 000 à 170 000 photos sur un disque externe exFAT — et juger les images une par une sans catalogue. "
                "Depuis les versions 1.0.83–1.0.87, Flipic Lens ajoute aussi l’export sélectif RAW/JPG par format (choisir "
                "CR3, ARW ou JPG séparément avec fichiers annexes <code>.xmp</code> en option), une barre de progression "
                "d’export en direct avec Annuler, les filtres par type de fichier et par période (<kbd>⇧D</kbd>) dans "
                "l’Atelier, les libellés couleur 6–9 y compris au pavé numérique, une pile chronologique <kbd>⌘Z</kbd> "
                "Annuler / <kbd>⇧⌘Z</kbd> Rétablir, ainsi qu’une option pour empêcher un double appui étoile d’effacer une "
                "note. Il affiche le titre et la légende IPTC enregistrés et peut traduire la légende, mais n’édite pas les "
                f"métadonnées. Flipic Lens est exclusif au Mac, sous licence MIT, pèse environ {SIZE} et demande macOS 12 "
                "ou ultérieur.</p>\n"
                "<p>Photo Mechanic n’est pas le seul poids lourd, et Flipic Lens ne cherche pas à le remplacer. Si vous "
                "utilisez déjà Photo Mechanic pour l’ingestion de cartes, les modèles IPTC et l’envoi FTP, gardez-le. "
                "Utilisez Flipic Lens lorsque vous voulez un tri rapide, gratuit et sans catalogue sur Mac — voir nos "
                'comparatifs dédiés aux <a href="/fr/guides/cull-large-photo-folders-exfat-mac/">100 000+ photos sur disques exFAT</a> '
                'et au <a href="/fr/guides/multi-camera-raw-jpg-culling-export-mac/">tri multi-boîtiers RAW+JPG et export sélectif</a>.</p>\n'
                "<h2>Peut-on utiliser les deux ?</h2>\n"
                "<p>Oui. Vous pouvez garder un outil complet pour l’ingestion et les métadonnées, puis ouvrir le dossier "
                "dans une visionneuse plus légère pour une passe rapide. Flipic Lens n’importe, ne copie et ne catalogue "
                "rien, et ouvrir un dossier ne déplace aucun fichier. Sauf rotation ou recadrage de votre part, la seule "
                "donnée qu’il écrit concerne les notes et libellés couleur en XMP standard ; les marques sont stockées en "
                "tags Finder. Les autres logiciels lisent vos notes. Si vous repassez ensuite sur un flux plus complet, "
                "aucune migration n’est nécessaire.</p>\n"
                '<p>Pour élargir la comparaison, consultez <a href="/fr/guides/open-source-image-viewers-mac/">les visionneuses open source sur Mac</a>. '
                'Pour une méthode de tri qui commence par écarter les ratés, voir <a href="/fr/guides/cull-photos-on-mac/">comment trier des centaines de photos d’événement sur Mac</a>. '
                'Comparatif général : <a href="/fr/compare/">visionneuses et outils de tri photo Mac</a>.</p>'
            ),
            "howto": None,
            "faq": [
                [
                    "Flipic Lens remplace-t-il Photo Mechanic point par point ?",
                    "Non. Photo Mechanic couvre l’ingestion, les métadonnées, les mots-clés et la livraison ; Flipic Lens est une visionneuse plus légère dédiée au parcours, à la netteté, aux notes, aux marques et au tri. Si vous avez besoin du flux complet, gardez Photo Mechanic.",
                ],
                [
                    "Flipic Lens est-il gratuit ?",
                    "Oui, gratuit et open source (licence MIT). Une option Pro payante ajoute des outils par lot ; la consultation, les notes, les marques, la comparaison côte à côte et le Mode tri sont gratuits.",
                ],
                [
                    "Flipic Lens importe-t-il ou catalogue-t-il les photos ?",
                    "Non. Il lit directement le dossier ouvert sans créer de bibliothèque ni copier vos fichiers.",
                ],
            ],
            "title_suffix": True,
            "updated": UPDATED,
            "published": "2026-11-07",
        },
        {
            "path": "/fr/guides/fastrawviewer-alternative-mac/",
            "title": "FastRawViewer vs Flipic Lens : quel outil RAW choisir sur Mac ?",
            "short": "FastRawViewer vs Flipic Lens",
            "desc": (
                "FastRawViewer lit les données RAW capteur pour l’histogramme, l’exposition et le focus peaking. "
                "Flipic Lens est une visionneuse Mac gratuite orientée tri, notes et rapidité."
            ),
            "summary": "Contrôle des données RAW capteur dans FastRawViewer, tri rapide dans Flipic Lens",
            "body": (
                "<p>Choisissez FastRawViewer si vous devez évaluer les données RAW au niveau du capteur avant dématriçage : "
                "vrai histogramme RAW, marge de récupération des hautes lumières, Shadow Boost et contrôle de correction "
                'd’exposition. Choisissez <a href="/fr/">Flipic Lens</a> si vous préférez un outil de tri sur dossiers '
                "gratuit et plus léger sur Mac avec histogramme d’affichage (<kbd>H</kbd>), alerte d’écrêtage (<kbd>J</kbd>), "
                "focus peaking (<kbd>K</kbd>), collimateur AF (<kbd>A</kbd>), comparaison côte à côte synchronisée, notes "
                "et libellés couleur XMP, Mode tri et cache SSD pour disques externes. Les deux cohabitent très bien : "
                "FastRawViewer pour juger la dynamique RAW, Flipic Lens pour le dérushage courant.</p>\n"
                "<table><thead><tr><th></th><th>FastRawViewer</th><th>Flipic Lens</th></tr></thead><tbody>"
                "<tr><td>Modèle tarifaire</td><td>Licence payante</td><td>Gratuit ; Pro en option (achat unique)</td></tr>"
                "<tr><td>Import / catalogue</td><td>Sans catalogue ; parcours direct des dossiers</td><td>Sans importation, sans catalogue ; lit le dossier</td></tr>"
                "<tr><td>RAW et contrôle</td><td>Décode les données RAW capteur ; vrai histogramme RAW, Shadow Boost, vue par canal, focus peaking</td><td>Ouvre les RAW d’appareils ; 0 zoome à 100 % ; histogramme RVB d’affichage (H), écrêtage (J), focus peaking (K), collimateur AF (A)</td></tr>"
                "<tr><td>Notes et libellés</td><td>Notes et libellés en fichiers annexes XMP</td><td>1 à 5 étoiles et libellés couleur en XMP standard ; sidecar .xmp de même nom pour les RAW</td></tr>"
                "<tr><td>Comparaison côte à côte</td><td>Vue grille et image seule ; vue double synchronisée non listée sur son site</td><td>C pour deux, ⇧C pour quatre, zoom synchronisé</td></tr>"
                "<tr><td>Yeux fermés / flous / rafales</td><td>Non listé sur son site officiel</td><td>Oui : le Mode tri regroupe rafales, doublons, yeux fermés et flous sur votre Mac</td></tr>"
                "<tr><td>Plateforme</td><td>macOS et Windows</td><td>macOS 12 ou ultérieur</td></tr>"
                "<tr><td>Open source</td><td>Non</td><td>Oui, licence MIT</td></tr>"
                "</tbody></table>\n"
                "<h2>Où FastRawViewer est plus fort</h2>\n"
                "<ul>"
                "<li><strong>Données RAW capteur, pas un aperçu intégré.</strong> Il rend directement le RAW et calcule un véritable histogramme et des statistiques RAW avant mappage tonal.</li>"
                "<li><strong>Outils de marge d’exposition.</strong> Shadow Boost, vue par canal et compensation d’exposition montrent combien d’IL un dérawtiseur pourra encore récupérer.</li>"
                "<li><strong>Flux RAW+JPEG multiplateforme.</strong> Fonctionne sur macOS comme sur Windows sans catalogue.</li>"
                "</ul>\n"
                "<h2>Où Flipic Lens excelle</h2>\n"
                "<ul>"
                "<li><strong>Navigation fluide et contrôle au quotidien.</strong> Double-cliquez sur une photo et défilez aux flèches ; appuyez sur <kbd>H</kbd> pour l’histogramme RVB, <kbd>J</kbd> pour l’écrêtage, <kbd>K</kbd> pour le focus peaking, <kbd>A</kbd> pour le collimateur AF, et <kbd>0</kbd> pour zoomer à 100 % sous le curseur.</li>"
                "<li><strong>Comparaison synchronisée et cache disque externe.</strong> C et ⇧C comparent deux ou quatre vues en zoom et déplacement synchronisés ; les aperçus des disques externes sont mis en cache sur le SSD interne du Mac.</li>"
                "<li><strong>Notes et libellés couleur en XMP standard.</strong> 1 à 5 étoiles et libellés couleur écrivent en XMP standard (sidecar pour les RAW propriétaires) ; les marques P utilisent les tags Finder.</li>"
                "</ul>\n"
                "<p><strong>Mode tri.</strong> Regroupement local gratuit des rafales, doublons, yeux fermés et vues floues, "
                "où vous choisissez ce qui part à la corbeille.<br>"
                f"<strong>Léger, local et prêt pour le multi-boîtiers.</strong> Environ {SIZE}, licence MIT sur Mac ; inclut "
                "l’export sélectif RAW/JPG par format (CR3, ARW, JPG + <code>.xmp</code> en option), barre de progression "
                "d’export avec Annuler, libellés couleur 6–9 au pavé numérique, <kbd>⌘Z</kbd> Annuler / <kbd>⇧⌘Z</kbd> "
                "Rétablir chronologiques et ouverture de 50 000 photos exFAT en moins d’une seconde. Pro (achat unique, "
                "7 jours d’essai) ajoute la grille de l’Atelier, les filtres par type de fichier, les LUTs 3D .cube et "
                "le filtrage par liste de noms client.</p>\n"
                "<h2>Les utiliser ensemble</h2>\n"
                "<p>Ouvrez une séance dans FastRawViewer lorsque vous avez besoin d’un vrai histogramme RAW avant "
                "dématriçage pour savoir si des hautes lumières brûlées restent récupérables. Utilisez Flipic Lens pour le "
                "gros du tri : parcourir, contrôler la netteté, noter, étiqueter en couleur, filtrer par format RAW et "
                "exporter vos sélections avec barre de progression. Voir "
                '<a href="/fr/guides/multi-camera-raw-jpg-culling-export-mac/">le comparatif tri multi-boîtiers RAW+JPG et export sélectif</a>.</p>\n'
                '<p>Comparatif complet : <a href="/fr/compare/">visionneuses et logiciels de tri photo sur Mac</a>.</p>'
            ),
            "howto": None,
            "faq": [
                [
                    "FastRawViewer est-il gratuit ?",
                    "Non. Il s’agit d’une licence payante accompagnée d’un essai complet de 30 jours ; consultez LibRaw pour les tarifs en vigueur.",
                ],
                [
                    "En quoi l’histogramme de Flipic Lens diffère-t-il de celui de FastRawViewer ?",
                    "FastRawViewer calcule un histogramme sur les données RAW du capteur avant mappage tonal pour évaluer la vraie réserve dans les hautes lumières. Flipic Lens affiche un histogramme RVB et de luminance rapide basé sur l’image rendue (H), complété par les zébras d’écrêtage (J), le focus peaking (K) et le collimateur AF (A).",
                ],
                [
                    "Peut-on utiliser FastRawViewer et Flipic Lens ensemble ?",
                    "Oui. FastRawViewer pour vérifier l’exposition sur données RAW capteur, et Flipic Lens pour le parcours rapide, les notes, les marques, l’export sélectif RAW/JPG et le Mode tri.",
                ],
                [
                    "Écrivent-ils tous deux les notes et libellés en XMP ?",
                    "Oui. Les deux écrivent des notes et libellés couleur XMP standard, en utilisant des fichiers annexes .xmp du même nom pour les formats RAW propriétaires.",
                ],
            ],
            "title_suffix": True,
            "updated": UPDATED,
            "published": "2026-11-08",
        },
        {
            "path": "/fr/guides/adobe-bridge-alternative-mac/",
            "title": "Adobe Bridge vs Flipic Lens : lequel choisir pour trier sur Mac ?",
            "short": "Bridge vs Flipic Lens",
            "desc": (
                "Adobe Bridge est un navigateur de ressources gratuit très complet sur les métadonnées et les lots. "
                "Flipic Lens est un outil de tri Mac léger qui ouvre un dossier et se parcourt aux flèches."
            ),
            "summary": "Bridge pour les métadonnées et lots Adobe, Flipic Lens pour un tri rapide sur dossier",
            "body": (
                "<p>Choisissez Adobe Bridge si vous voulez un explorateur de ressources gratuit doté d’une édition "
                "approfondie des métadonnées, des mots-clés, des collections et des traitements par lot au cœur de "
                'l’écosystème Adobe. Choisissez <a href="/fr/">Flipic Lens</a> si vous voulez ouvrir un dossier, faire '
                "défiler vos photos aux flèches, contrôler la netteté et noter sans catalogue. Vous pouvez tout à fait "
                "utiliser les deux : Bridge pour les métadonnées et les traitements par lot, Flipic Lens pour une première "
                "passe de tri rapide.</p>\n"
                "<table><thead><tr><th></th><th>Adobe Bridge</th><th>Flipic Lens</th></tr></thead><tbody>"
                "<tr><td>Modèle tarifaire</td><td>Gratuit</td><td>Gratuit ; Pro en option (achat unique)</td></tr>"
                "<tr><td>Import / catalogue</td><td>Explorateur de dossiers ; Photo Downloader en option ; sans catalogue</td><td>Sans importation, sans catalogue ; lit le dossier</td></tr>"
                "<tr><td>RAW</td><td>Ouvre les RAW dans Adobe Camera Raw depuis Bridge</td><td>Ouvre les RAW d’appareils ; 0 zoome à 100 % sous le curseur</td></tr>"
                "<tr><td>Notes par étoiles</td><td>Étoiles dans les métadonnées XMP</td><td>1 à 5 étoiles en XMP standard ; sidecar .xmp du même nom pour les RAW</td></tr>"
                "<tr><td>Comparaison côte à côte</td><td>Grille et aperçu ; double vue synchronisée non listée sur son site</td><td>C pour deux, ⇧C pour quatre, zoom synchronisé</td></tr>"
                "<tr><td>Yeux fermés / flous / rafales</td><td>Non listé sur son site officiel</td><td>Oui : le Mode tri regroupe rafales, doublons, yeux fermés et flous sur votre Mac</td></tr>"
                "<tr><td>Plateforme</td><td>macOS et Windows</td><td>macOS 12 ou ultérieur</td></tr>"
                "<tr><td>Open source</td><td>Non</td><td>Oui, licence MIT</td></tr>"
                "</tbody></table>\n"
                "<h2>Où Adobe Bridge est plus fort</h2>\n"
                "<ul>"
                "<li><strong>Métadonnées et gestion de ressources.</strong> Bridge édite les métadonnées, ajoute mots-clés, libellés et notes, et retrouve les fichiers par filtres, collections et recherche sur métadonnées.</li>"
                "<li><strong>Adobe Camera Raw.</strong> Bridge ouvre les RAW dans Camera Raw et s’intègre directement à Photoshop et au reste de Creative Cloud.</li>"
                "<li><strong>Traitements par lot.</strong> Renommage et export par lot, planches-contacts PDF et publication vers Adobe Stock ou Portfolio.</li>"
                "</ul>\n"
                "<h2>Où Flipic Lens excelle</h2>\n"
                "<ul>"
                "<li><strong>Aucune étape d’importation.</strong> Ouvrez le dossier, double-cliquez sur une photo et utilisez les flèches. Aucun catalogue à créer ni à maintenir.</li>"
                "<li><strong>Netteté et comparaison.</strong> Maintenez 0 pour zoomer à 100 % sous le curseur ; appuyez sur C pour comparer deux photos ou ⇧C pour quatre, en zoom et déplacement synchronisés.</li>"
                "<li><strong>Notes et marques liées au fichier.</strong> Les notes de 1 à 5 étoiles sont écrites en XMP standard, avec fichier annexe .xmp du même nom pour les RAW propriétaires. Les marques P sont des tags Finder.</li>"
                "</ul>\n"
                "<p><strong>Mode tri.</strong> Regroupement local gratuit des rafales similaires, doublons, yeux fermés et "
                "clichés flous. Rien n’est supprimé tant que vous ne cliquez pas sur Placer dans la corbeille.<br>"
                f"<strong>Léger, local et à l’aise sur gros disques.</strong> Environ {SIZE}, licence MIT sur Mac ; ouvre "
                "un dossier exFAT de 50 000 photos en moins d’une seconde et 170 000 photos dans l’Atelier en ~2 s, avec "
                "export sélectif RAW/JPG par format, barre de progression d’export avec Annuler et <kbd>⌘Z</kbd> Annuler / "
                "<kbd>⇧⌘Z</kbd> Rétablir chronologiques. Pro (achat unique, 7 jours d’essai) ajoute la grille de projets de "
                "l’Atelier et les filtres par type de fichier.</p>\n"
                "<h2>Les utiliser ensemble</h2>\n"
                "<p>Utilisez Bridge dès que le travail porte sur les métadonnées, les mots-clés, Adobe Camera Raw ou les "
                "sorties par lot Adobe. Utilisez Flipic Lens pour ouvrir ce même dossier — en particulier sur un gros disque "
                "dur externe — et dérusher sans importer. Flipic Lens écrit des notes et libellés couleur XMP standard, et "
                "relit automatiquement les étoiles modifiées dans Bridge. Voir aussi "
                '<a href="/fr/guides/cull-large-photo-folders-exfat-mac/">100 000+ photos sur disques externes exFAT comparés</a> '
                'et <a href="/fr/guides/multi-camera-raw-jpg-culling-export-mac/">le tri multi-boîtiers RAW+JPG et export sélectif</a>.</p>\n'
                '<p>Comparatif complet : <a href="/fr/compare/">visionneuses et logiciels de tri photo sur Mac</a>.</p>'
            ),
            "howto": None,
            "faq": [
                [
                    "Adobe Bridge est-il gratuit ?",
                    "Oui. Adobe propose Bridge en téléchargement gratuit, indépendamment des abonnements payants Creative Cloud.",
                ],
                [
                    "Faut-il Photoshop pour utiliser Bridge ?",
                    "Non. Bridge est un explorateur de fichiers et gestionnaire de ressources autonome qui s’intègre aux applications Adobe si vous les utilisez.",
                ],
                [
                    "Bridge et Flipic Lens peuvent-ils tous deux noter les photos ?",
                    "Oui. Les deux attribuent notes par étoiles et libellés de couleur ; Flipic Lens écrit en XMP standard et relit automatiquement les étoiles modifiées dans Bridge.",
                ],
                [
                    "Lequel choisir pour le tri photo ?",
                    "Prenez Bridge si les métadonnées, les mots-clés et les traitements par lot Adobe font partie de la même passe. Prenez Flipic Lens si vous voulez une ouverture de dossier rapide, le parcours aux flèches, la vitesse sur disque externe exFAT et un premier tri sans catalogue.",
                ],
            ],
            "title_suffix": True,
            "updated": UPDATED,
            "published": "2026-11-08",
        },
    ]

    return {
        "code": "fr",
        "T": T,
        "HOME": HOME,
        "HOME_PRO": HOME_PRO,
        "WAITLIST": WAITLIST,
        "VOICES": VOICES,
        "PRO": PRO,
        "GUIDES": GUIDES,
    }
