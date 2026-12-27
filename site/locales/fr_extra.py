"""Additional French (fr) guides, guides hub & changelog for Flipic Lens."""


def get_extra(SIZE: str, UPDATED: str, SHOTS: str, STORE_NAME: str = "") -> dict:
    return {
        "code": "fr",
        "t_patch": {
            "lang_aria": "Choisir la langue",
            "guides_hub_path": "/fr/guides/",
            "changelog_path": "/fr/changelog/",
            "all_guides_link": "Voir les 34 guides →",
        },
        "guides_hub": {
            "title": "Guides visionneuse photo Mac & tri RAW",
            "desc": (
                "Guides photo sur Mac : défiler aux flèches, ouvrir les RAW, trier sur disque externe exFAT, "
                "contrôler la netteté et comparer les visionneuses."
            ),
            "h1": "Guides visionneuse photo Mac & tri RAW",
            "lede": (
                "Tous nos guides pratiques pour parcourir vos dossiers photo aux flèches sur Mac, dérusher vos "
                "fichiers RAW sans catalogue, accélérer vos disques externes exFAT et comparer les principales "
                "visionneuses macOS."
            ),
            "categories": [
                (
                    "Navigation, RAW, formats & vitesse sur Mac",
                    [
                        "mac-preview-next-image",
                        "view-exif-data-photo-info-mac",
                        "view-raw-files-mac",
                        "mac-image-viewer-psd-ico-icns-webp-avif-finder-icons",
                        "fast-photo-viewer-external-hard-drive-mac",
                        "cull-large-photo-folders-exfat-mac",
                        "mac-photo-viewer-benchmark",
                        "irfanview-for-mac",
                        "mac-photo-viewer-like-windows",
                    ],
                ),
                (
                    "Comparatifs & alternatives sur Mac",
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
                    "Tri photo, collage, EXIF, impression & export",
                    [
                        "cull-photos-on-mac",
                        "cull-before-lightroom",
                        "multi-camera-raw-jpg-culling-export-mac",
                        "check-focus-histogram-zebra-mac",
                        "compare-photos-side-by-side-mac",
                        "mac-photo-collage-maker-grid-freeform",
                        "combine-photos-side-by-side-vertical-mac",
                        "batch-resize-compress-images-mac",
                        "copy-text-from-image-mac-offline",
                        "check-shutter-count-serial-copyright-proof-mac",
                        "print-multiple-photos-one-page-contact-sheet-mac",
                        "batch-convert-heic-to-jpg-mac",
                        "exif-photo-frame-mac",
                        "exif-batch-rename-photos-mac",
                        "cube-lut-preview-photos-mac",
                        "match-client-photo-list-mac",
                        "read-iptc-caption-mac",
                        "fix-wrong-image-extension-mac",
                    ],
                ),
            ],
        },
        "changelog": {
            "title": "Notes de version",
            "desc": (
                "Historique des versions de Flipic Lens : outils de contrôle photo, cadres EXIF, cache SSD "
                "disques externes, tri Finder, rendus argentiques et filigranes."
            ),
            "intro": (
                '<p>Version actuelle : <strong>{VERSION}</strong> (environ '
                + SIZE
                + '). Toutes les versions précédentes et archives sont disponibles sur '
                '<a href="https://github.com/xmasdong/flipic/releases">GitHub Releases</a>.</p>'
            ),
            "entries": [
                (
                    "1.0.87",
                    "2026-12-14",
                    [
                        (
                            "La pastille du nom de fichier en haut de la visionneuse reste désormais centrée et "
                            "visible par défaut avec un badge RAW / RAW+JPG net (affichant l’extension associée, "
                            "par exemple + CR3 ou + ARW, lorsque « Fusionner JPG et RAW » est activé : cliquez sur "
                            "le badge pour basculer sur place, ou réglez la visibilité dans Réglages › Affichage › "
                            "Nom de fichier et format). Les vignettes de la bande inférieure affichent aussi de "
                            "discrets badges d’angle RAW / R+J."
                        ),
                        (
                            "Les boutons d’accès rapide du haut (Atelier, Rendus argentiques, Tri, Infos photo, "
                            "Épingler, Partager) sont désormais découplés de la barre d’outils flottante inférieure : "
                            "masquer la barre du bas ne masque plus les boutons du haut. À l’ouverture d’une fenêtre, "
                            "la barre supérieure apparaît brièvement pendant 2,5 secondes, et Réglages › Affichage "
                            "ajoute l’option « Toujours afficher les boutons rapides du haut »."
                        ),
                        (
                            "Ajout d’un bouton symétrique « Visionneuse ↗ » dans l’en-tête de l’Atelier (ainsi que "
                            "le titre dynamique « Passer à la visionneuse » dans le menu), badges RAW / R+J dans "
                            "toute la grille, la pellicule et le grand aperçu de l’Atelier, en-tête de photo unique "
                            "épuré avec bouton de retour à la grille et barre de filtres repliée automatiquement, "
                            "plus une préférence optionnelle dans Réglages › Souris et trackpad pour revenir à la "
                            "grille en double-cliquant sur une photo."
                        ),
                    ],
                ),
                (
                    "1.0.86",
                    "2026-12-13",
                    [
                        (
                            "Correction d’un problème qui empêchait les raccourcis couleur de fonctionner dans "
                            "l’Atelier. Sélectionnez une photo et appuyez sur 6 pour rouge, 7 pour jaune, 8 pour "
                            "vert ou 9 pour bleu ; appuyez de nouveau sur la même touche pour retirer la couleur."
                        ),
                        (
                            "Appliquez des couleurs à plusieurs photos à la fois dans l’Atelier ou choisissez une "
                            "couleur depuis le menu clic droit. Les pastilles de couleur s’affichent sur les "
                            "vignettes et les grands aperçus. Appuyez sur ⌘Z pour annuler ou ⇧⌘Z pour rétablir."
                        ),
                        (
                            "Le pavé numérique prend désormais en charge les touches 6 à 9 pour les libellés "
                            "couleur dans l’Atelier comme dans la visionneuse. Vos raccourcis clavier personnalisés "
                            "restent prioritaires."
                        ),
                    ],
                ),
                (
                    "1.0.85",
                    "2026-12-13",
                    [
                        (
                            "« Exporter vers un dossier » permet désormais de choisir les formats de fichiers dans "
                            "la visionneuse comme dans l’Atelier. Après un reportage multi-boîtiers, sélectionnez "
                            "« RAW uniquement » pour cocher Canon CR3, Sony ARW ou les deux. La liste n’affiche que "
                            "les formats présents dans votre sélection, avec le décompte pour chacun."
                        ),
                        (
                            "Les exports RAW incluent par défaut les fichiers .xmp associés contenant vos notes et "
                            "libellés (option décochable). Sous « JPG uniquement », vous pouvez aussi sélectionner "
                            "individuellement d’autres formats d’image fixe comme HEIC et PNG."
                        ),
                        (
                            "Le nouveau filtre par type de fichier dans l’Atelier se combine aux notes et aux "
                            "marques : vous pouvez par exemple afficher uniquement vos photos CR3 notées 5 étoiles."
                        ),
                    ],
                ),
                (
                    "1.0.84",
                    "2026-12-13",
                    [
                        (
                            "Corrigé : l’Atelier pouvait rester longuement sur « Chargement » lors de l’ouverture "
                            "d’un gros dossier sur un disque externe formaté en exFAT, NTFS ou similaire. Un dossier "
                            "de 50 000 photos affiche désormais ses images en moins d’une seconde au lieu de plus de "
                            "deux minutes."
                        ),
                        (
                            "Amélioré : l’Atelier mémorise les notes par étoiles déjà lues, afin que les compteurs "
                            "1 étoile, 2 étoiles, etc. s’affichent aussitôt à la réouverture d’un dossier au lieu "
                            "d’attendre plusieurs minutes. Les photos renotées dans Lightroom ou Bridge sont relues "
                            "automatiquement afin de ne jamais afficher d’anciennes notes."
                        ),
                        (
                            "Corrigé : Aide › Exporter le diagnostic restait sans effet lorsque la fenêtre de "
                            "l’Atelier était au premier plan."
                        ),
                    ],
                ),
                (
                    "1.0.83",
                    "2026-12-12",
                    [
                        (
                            "Corrigé : ⌘Z Annuler remonte désormais vos actions récentes dans l’ordre au lieu de "
                            "sauter les changements de note, marque, étiquette ou rotation pour restaurer une photo "
                            "supprimée plus tôt. La visionneuse et l’Atelier prennent tous deux en charge ⌘Z Annuler "
                            "et ⇧⌘Z Rétablir chronologiques, et le menu Édition indique exactement l’action qui sera "
                            "annulée."
                        ),
                        (
                            "Nouveauté : l’export vers un dossier, le classement par note et la conversion par lot "
                            "affichent désormais une feuille de progression en temps réel avec compteur, pourcentage, "
                            "nom du fichier en cours et bouton Annuler (ou Échap) pour interrompre l’opération."
                        ),
                        (
                            "Nouveauté : ajout de l’option « Appuyer de nouveau sur la même touche d’étoile efface "
                            "la note » dans Réglages › Affichage › Notation (activée par défaut pour conserver "
                            "l’habitude existante). Désactivez-la afin qu’un second appui conserve la note sans "
                            "l’effacer par erreur ; utilisez le raccourci 0 étoile ou ⌘Z pour effacer."
                        ),
                    ],
                ),
                (
                    "1.0.82",
                    "2026-12-11",
                    [
                        (
                            "Amélioré : dans les très grands dossiers (plus de 10 000 photos sur disque interne, "
                            "plus de 3 000 sur disque externe), l’Atelier ne lance plus l’analyse des yeux fermés, "
                            "du flou et des rafales dès l’ouverture, et ⌘F ne démarre plus immédiatement la lecture "
                            "du texte dans toutes les photos. Flipic demande d’abord votre accord : vous pouvez "
                            "n’analyser que les photos filtrées, ou tout le dossier. L’analyse s’exécute en "
                            "arrière-plan pendant que vous continuez à filtrer, noter et parcourir, puis vous "
                            "avertit une fois terminée."
                        ),
                        (
                            "Amélioré : l’Atelier ouvre beaucoup plus rapidement les dossiers dépassant les "
                            "100 000 photos. 170 000 photos apparaissent désormais en environ 2 secondes au lieu "
                            "d’une dizaine, sans blocage, et les compteurs de photos et d’éléments marqués dans la "
                            "liste de projets s’actualisent rapidement."
                        ),
                        (
                            "Amélioré : la réouverture dans l’Atelier d’un dossier déjà analysé est plus rapide."
                        ),
                    ],
                ),
                (
                    "1.0.81",
                    "2026-12-10",
                    [
                        (
                            "Nouveauté : filtrage par plage de dates. « Plage de dates… » dans le menu (⇧D) "
                            "n’affiche que les photos de la période choisie selon la date de modification, de "
                            "création ou d’ajout, avec des préréglages pour aujourd’hui, les 7 derniers jours, les "
                            "30 derniers jours et cette année. Les résultats sont instantanés même au-delà de "
                            "100 000 photos. Le raccourci est modifiable dans Réglages."
                        ),
                    ],
                ),
            ],
        },
        "extra_guides": [
            # 1. mac-preview-next-image
            {
                "path": "/fr/guides/mac-preview-next-image/",
                "short": "Photo suivante dans Aperçu Mac",
                "title": "Photo suivante dans Aperçu Mac : 3 solutions (flèches)",
                "title_suffix": False,
                "desc": (
                    "Les flèches ne passent pas à la photo suivante dans Aperçu sur Mac ? Utilisez "
                    "⌘A + ⌘↓, Coup d’œil (Espace) ou Flipic Lens gratuit pour tout le dossier."
                ),
                "summary": "Pourquoi Aperçu s’arrête après une image, et 3 façons de défiler aux flèches sur Mac et MacBook",
                "published": "2026-11-01",
                "updated": UPDATED,
                "body": (
                    "<p>Double-cliquer sur une image dans le Finder n’ouvre que ce seul fichier dans Aperçu sur "
                    "macOS : appuyer sur les touches fléchées ne fait donc rien. Pour passer à la photo suivante "
                    "dans Aperçu tout de suite, sélectionnez d’abord les photos dans le Finder (<kbd>⌘A</kbd>) puis "
                    "appuyez sur <kbd>⌘↓</kbd>. Si vous voulez double-cliquer sur une seule photo et parcourir tout "
                    'le dossier avec <kbd>←</kbd> <kbd>→</kbd> comme sous Windows, utilisez une visionneuse de '
                    'dossier comme <a href="/fr/">Flipic Lens</a>.</p>\n'
                    "<table><thead><tr><th>Méthode</th><th>Ouverture</th><th>Raccourci photo suivante</th><th>Lit tout le dossier en 1 clic ?</th></tr></thead><tbody>\n"
                    "<tr><td>Aperçu (1 fichier)</td><td>Double-clic sur une photo</td><td>Aucun (1 seul fichier ouvert)</td><td>Non</td></tr>\n"
                    "<tr><td>Aperçu (plusieurs fichiers)</td><td>Finder <kbd>⌘A</kbd> puis <kbd>⌘↓</kbd></td><td><kbd>→</kbd> / <kbd>↓</kbd> ou <kbd>Page suiv.</kbd></td><td>Uniquement les fichiers sélectionnés</td></tr>\n"
                    "<tr><td>Coup d’œil (Quick Look)</td><td>Sélectionner dans le Finder, puis <kbd>Espace</kbd></td><td><kbd>←</kbd> <kbd>→</kbd> (ou <kbd>↑</kbd> <kbd>↓</kbd> en vue liste)</td><td>Uniquement la sélection Finder</td></tr>\n"
                    '<tr><td><a href="/fr/">Flipic Lens</a> (gratuit)</td><td>Double-clic sur n’importe quelle photo</td><td><kbd>←</kbd> <kbd>→</kbd> ou balayage à deux doigts</td><td>Oui, tout le dossier</td></tr>\n'
                    "</tbody></table>\n"
                    "<h2>1. Passer à la photo suivante dans Aperçu sur Mac</h2>\n"
                    "<p>Aperçu ne change d’image que lorsque plusieurs photos sont ouvertes dans la même fenêtre :</p>\n"
                    "<ol>"
                    "<li>Ouvrez le dossier dans le Finder.</li>"
                    "<li>Appuyez sur <kbd>⌘A</kbd> pour tout sélectionner (ou ⌘-clic sur les photos souhaitées).</li>"
                    "<li>Appuyez sur <kbd>⌘↓</kbd> (ou Fichier › Ouvrir). Toutes les images sélectionnées se chargent dans une seule fenêtre Aperçu avec une barre latérale.</li>"
                    "<li>Appuyez sur <kbd>→</kbd>, <kbd>↓</kbd> ou <kbd>Page suiv.</kbd> pour la photo suivante, et sur <kbd>←</kbd>, <kbd>↑</kbd> ou <kbd>Page préc.</kbd> pour la précédente.</li>"
                    "</ol>\n"
                    "<p>Astuce : si Aperçu ouvre chaque image dans une fenêtre séparée, allez dans "
                    "<strong>Aperçu › Réglages › Images</strong> et choisissez <strong>Ouvrir des groupes de "
                    "fichiers dans la même fenêtre</strong>. Malgré cela, ouvrir des centaines de fichiers RAW "
                    "d’un coup reste lent et oblige à repasser par le Finder à chaque fois.</p>\n"
                    "<h2>Pourquoi les touches fléchées ne changent pas d’image dans Aperçu</h2>\n"
                    "<p>Apple conçoit Aperçu comme un lecteur de documents et un outil d’annotation, pas comme une "
                    'visionneuse de dossiers. D’après la <a href="https://support.apple.com/guide/preview/cpprvw0003/mac">'
                    "documentation Apple des raccourcis clavier d’Aperçu</a>, les flèches haut/bas parcourent les "
                    "vignettes de la barre latérale et <kbd>Page suiv.</kbd> passe à l’image suivante dans cette "
                    "fenêtre. Quand un seul fichier est ouvert, il n’y a aucune image suivante à atteindre "
                    '(<a href="https://macmost.com/use-quick-look-instead-of-preview-to-view-files.html">MacMost</a>).</p>\n'
                    "<h2>2. Passer à la photo suivante sur Mac sans ouvrir Aperçu (Coup d’œil)</h2>\n"
                    "<p>Coup d’œil (Quick Look) est intégré à macOS et évite de lancer Aperçu :</p>\n"
                    "<ol>"
                    "<li>Cliquez sur la première photo dans le Finder (ou faites <kbd>⌘A</kbd> pour sélectionner le dossier).</li>"
                    "<li>Appuyez sur <kbd>Espace</kbd> pour ouvrir la fenêtre Coup d’œil.</li>"
                    "<li>Utilisez <kbd>←</kbd> <kbd>→</kbd> (ou <kbd>↑</kbd> <kbd>↓</kbd> en présentation par liste) pour parcourir les images du dossier.</li>"
                    "<li>Appuyez sur <kbd>Espace</kbd> ou <kbd>Échap</kbd> pour fermer.</li>"
                    "</ol>\n"
                    '<p>Comme le détaille le <a href="https://support.apple.com/guide/mac-help/view-and-edit-files-with-quick-look-mh14119/mac">'
                    "guide Apple sur Coup d’œil</a>, c’est rapide pour un coup d’œil ponctuel, mais le zoom passe "
                    "par <kbd>⌘+</kbd> / <kbd>⌘-</kbd> au lieu de la molette, et il n’y a ni notation, ni panneau "
                    "EXIF, ni bande de vignettes complète du dossier.</p>\n"
                    "<h2>3. Défiler les photos sur MacBook (touches fléchées et gestes trackpad)</h2>\n"
                    "<p>Si vous voulez retrouver la fluidité de Photos Windows sur MacBook (double-cliquer sur une "
                    "image, passer à la suivante aux flèches, zoomer à la molette ou au pincement, supprimer les "
                    'ratées), <a href="/fr/">Flipic Lens</a> est une visionneuse Mac native, gratuite et open source '
                    f"(environ {SIZE}) conçue précisément pour cela :</p>\n"
                    "<ul>"
                    "<li><strong>Touches fléchées sur Mac et MacBook :</strong> double-cliquez sur n’importe quelle photo du dossier et appuyez sur <kbd>→</kbd> pour la suivante ou <kbd>←</kbd> pour la précédente, sans passer par <kbd>⌘A</kbd>.</li>"
                    "<li><strong>Gestes trackpad MacBook :</strong> balayez vers la gauche à deux doigts pour la photo suivante, vers la droite pour la précédente, pincez pour zoomer, ou double-cliquez pour basculer entre ajusté à la fenêtre et 100 %.</li>"
                    "<li><strong>Contrôle de netteté et suppression rapides :</strong> maintenez <kbd>0</kbd> pour vérifier la netteté à 100 % sous le curseur, faites défiler librement la bande de vignettes en bas pour sauter plus loin, et appuyez sur <kbd>⌘⌫</kbd> pour placer un cliché raté dans la Corbeille (<kbd>⌘Z</kbd> annule l’action).</li>"
                    "</ul>\n"
                    f'<figure><img class="shot" src="{SHOTS}demo-paging.webp" alt="Flipic Lens parcourant aux flèches 34 fichiers RAW provenant de 34 appareils photo différents" width="960" height="540" loading="lazy" decoding="async"><figcaption>Capture en temps réel : défilement avec → à travers 34 fichiers RAW issus de 34 boîtiers différents, sans aucune importation.</figcaption></figure>\n'
                    "<h3>Définir Flipic Lens comme visionneuse photo par défaut sur Mac</h3>\n"
                    "<p>Ouvrez <strong>Réglages (<kbd>⌘,</kbd>) › Général</strong> et cliquez sur "
                    "<strong>Définir par défaut</strong> pour associer JPEG, HEIC, PNG, WebP et RAW d’appareil en "
                    "un seul clic. Vous pouvez aussi faire Contrôle-clic sur une photo dans le Finder, maintenir "
                    "<kbd>⌥</kbd> et choisir <strong>Toujours ouvrir avec › Flipic Lens</strong>. Activez l’option "
                    "<strong>Échap ferme la fenêtre</strong> dans Réglages pour revenir directement au Finder d’une "
                    "pression sur <kbd>Échap</kbd>.</p>\n"
                    '<p>Vous venez de Windows ? Consultez aussi <a href="/fr/guides/irfanview-for-mac/">les '
                    "alternatives gratuites à IrfanView et aux visionneuses Windows sur Mac</a>.</p>"
                ),
                "howto": [
                    "Double-cliquez sur n’importe quelle image dans le Finder pour l’ouvrir dans Flipic Lens",
                    "Appuyez sur la flèche droite (→) ou balayez vers la gauche à deux doigts sur le trackpad d’un MacBook pour la photo suivante",
                    "Maintenez 0 pour zoomer à 100 % sous le curseur et relâchez pour revenir à la vue complète",
                    "Appuyez sur ⌘⌫ pour placer une photo ratée dans la Corbeille ou sur Échap pour revenir au Finder",
                ],
                "faq": [
                    (
                        "Comment passer à la photo suivante dans Aperçu sur Mac ?",
                        "Sélectionnez d’abord toutes les photos dans le Finder avec ⌘A, appuyez sur ⌘↓ pour les ouvrir dans une seule fenêtre Aperçu, puis utilisez →, ↓ ou Page suiv. Aperçu ne peut pas passer à la photo suivante d’un dossier si vous ne double-cliquez que sur un seul fichier.",
                    ),
                    (
                        "Quel est le raccourci pour l’image suivante dans Aperçu macOS ?",
                        "Dans une fenêtre Aperçu contenant plusieurs images, appuyez sur →, ↓ ou Page suiv. pour la photo suivante, et sur ←, ↑ ou Page préc. pour la précédente. Si un seul fichier est ouvert, aucune de ces touches n’avance.",
                    ),
                    (
                        "Comment faire défiler les photos sur Mac sans tout sélectionner avant ?",
                        "Utilisez Coup d’œil (sélectionnez une photo dans le Finder, appuyez sur Espace puis utilisez les flèches) ou définissez une visionneuse de dossier comme Flipic Lens par défaut afin qu’un simple double-clic permette à ← → de parcourir tout le dossier.",
                    ),
                    (
                        "Comment passer à la photo suivante sur un MacBook ?",
                        "Dans le Finder, appuyez sur Espace pour Coup d’œil puis utilisez les flèches. Dans Flipic Lens, double-cliquez sur une photo et appuyez sur → ou balayez vers la gauche à deux doigts sur le trackpad du MacBook.",
                    ),
                    (
                        "Que faire si Aperçu ouvre chaque photo dans une nouvelle fenêtre ?",
                        "Ouvrez Aperçu › Réglages › Images et sélectionnez « Ouvrir des groupes de fichiers dans la même fenêtre ». Sélectionnez ensuite plusieurs photos dans le Finder et appuyez sur ⌘↓ pour naviguer entre elles aux flèches.",
                    ),
                    (
                        "Quelle visionneuse photo Mac gratuite permet de défiler aux flèches dès un double-clic ?",
                        "Flipic Lens est gratuite et open source (licence MIT) : double-cliquer sur n’importe quel fichier JPEG, HEIC, PNG ou RAW permet immédiatement à ← et → de parcourir tout le dossier.",
                    ),
                ],
            },
            # 2. cull-before-lightroom
            {
                "path": "/fr/guides/cull-before-lightroom/",
                "short": "Trier avant Lightroom",
                "title": "Dérusher avant Lightroom : pourquoi utiliser un outil de tri séparé ?",
                "title_suffix": True,
                "desc": (
                    "Vous utilisez Lightroom Classic ? Un premier tri dans Flipic Lens évite d’importer les ratées, "
                    "enregistre vos étoiles en XMP et garde un catalogue léger."
                ),
                "summary": "Évitez d’importer vos clichés ratés : notez d’abord en XMP, importez seulement vos sélections",
                "published": "2026-11-08",
                "updated": UPDATED,
                "body": (
                    "<p>Si vous travaillez déjà avec Lightroom Classic, vous pouvez bien sûr tout importer puis trier "
                    "dedans. Mais l’importation crée une entrée de catalogue et des aperçus pour chaque photo, y "
                    'compris toutes celles que vous allez rejeter. Faire le premier dérushage dans <a href="/fr/">'
                    "Flipic Lens</a> vous permet d’ouvrir le dossier tel quel, de noter et marquer vos images, puis "
                    "de n’importer que les photos retenues. Lightroom Classic propose aussi le tri assisté (Assisted "
                    "Culling), qui classe les clichés selon la netteté du sujet et des yeux, les yeux ouverts et "
                    "l’exposition : c’est une bonne option si vous préférez tout faire dans le catalogue. Utilisez "
                    "Flipic Lens pour la première passe quand vous ne voulez pas encombrer votre catalogue avec les "
                    "rejets, et Lightroom Classic pour le développement et l’archivage.</p>\n"
                    "<table><thead><tr><th></th><th>Lightroom Classic</th><th>Flipic Lens</th></tr></thead><tbody>"
                    "<tr><td>Modèle tarifaire</td><td>Abonnement</td><td>Gratuit ; Pro en option (achat unique)</td></tr>"
                    "<tr><td>Importation / catalogue</td><td>Importation obligatoire dans un catalogue</td><td>Sans importation, sans catalogue ; lit directement le dossier</td></tr>"
                    "<tr><td>RAW</td><td>Développement RAW via Camera Raw</td><td>Ouvre les RAW d’appareils ; maintenir 0 zoome à 100 % sous le curseur</td></tr>"
                    "<tr><td>Notes par étoiles</td><td>Métadonnées du catalogue, écrites en XMP ou fichiers annexes</td><td>1 à 5 étoiles en XMP standard ; sidecar .xmp du même nom pour les RAW</td></tr>"
                    "<tr><td>Comparaison côte à côte</td><td>Mode Comparaison (2 photos) ; Ensemble pour davantage</td><td>C pour deux, ⇧C pour quatre, zoom synchronisé</td></tr>"
                    '<tr><td>Yeux fermés / flous / rafales</td><td>Le tri assisté évalue la netteté du sujet et des yeux, l’ouverture des yeux et l’exposition dans Bibliothèque et Importation (<a href="https://www.adobe.com/learn/lightroom-cc/web/ai-assisted-culling-lightroom">Adobe</a>)</td><td>Oui : le Mode tri regroupe rafales, doublons, yeux fermés et flous localement sur votre Mac</td></tr>'
                    "<tr><td>Plateforme</td><td>macOS et Windows</td><td>macOS 12 ou ultérieur</td></tr>"
                    "<tr><td>Open source</td><td>Non</td><td>Oui, licence MIT</td></tr>"
                    "</tbody></table>\n"
                    "<h2>Où Lightroom Classic est plus fort</h2>\n"
                    "<ul>"
                    "<li><strong>Retouche et développement RAW.</strong> Réglages du module Développement, retouches locales, paramètres prédéfinis, masques IA et toute la chaîne de post-traitement Lightroom.</li>"
                    "<li><strong>Le catalogue.</strong> Collections, mots-clés, collections dynamiques, historique et recherche sur une photothèque de plusieurs années.</li>"
                    "<li><strong>Sorties.</strong> Impression, livres, diaporamas, galeries web et paramètres d’exportation avancés.</li>"
                    "</ul>\n"
                    "<p><strong>Comparaison et Ensemble.</strong> Mode Comparaison pour deux images et mode Ensemble "
                    "pour arbitrer une série plus large.</p>\n"
                    "<h2>Là où Flipic Lens brille avant Lightroom</h2>\n"
                    "<ul>"
                    "<li><strong>Aucune importation des rejets.</strong> Ouvrez le dossier et parcourez-le aux touches fléchées : il n’y a aucune entrée superflue à purger ensuite du catalogue.</li>"
                    "<li><strong>Netteté et comparaison immédiates.</strong> Maintenez 0 pour zoomer à 100 % sous le curseur ; C et ⇧C comparent deux ou quatre vues en zoom et déplacement synchronisés.</li>"
                    "<li><strong>Des notes lues directement par Lightroom.</strong> Les notes de 1 à 5 étoiles sont enregistrées en XMP standard, avec un fichier annexe .xmp de même nom pour les RAW propriétaires. Lightroom Classic les récupère dès l’importation.</li>"
                    "</ul>\n"
                    "<p><strong>Mode tri et rapidité sur gros disques.</strong> Regroupement local gratuit des rafales, "
                    "doublons, yeux fermés et flous (les très gros dossiers demandent confirmation avant l’analyse afin "
                    "de ne scanner que le sous-ensemble filtré) ; ouverture de 50 000 photos sur disque externe exFAT en "
                    "moins d’une seconde et de 170 000 photos dans l’Atelier en environ 2 secondes.<br>"
                    "<strong>Pro si vous voulez une grille de projet.</strong> L’Atelier ajoute une grille par reportage, "
                    "des filtres par type de fichier et note, des compteurs d’étoiles mémorisés (avec relecture "
                    "automatique des changements faits dans Lightroom), l’export sélectif RAW/JPG par format et les "
                    "libellés couleur 6–9, en achat unique avec 7 jours d’essai.</p>\n"
                    "<h2>Un flux simple : dérusher d’abord, importer ensuite</h2>\n"
                    "<p>Copiez la carte mémoire dans un dossier (SSD interne ou disque externe exFAT). Ouvrez-le dans "
                    "Flipic Lens, filtrez par plage de dates (<kbd>⇧D</kbd>) ou format d’appareil si nécessaire, "
                    "contrôlez la netteté, notez (avec <kbd>⌘Z</kbd> Annuler chronologique et protection facultative "
                    "contre l’effacement par double appui) puis attribuez vos libellés couleur. Exportez uniquement "
                    "les clichés retenus — RAW seul, JPG seul ou les deux avec <code>.xmp</code> — avec barre de "
                    "progression en direct, puis n’importez que cette sélection dans Lightroom Classic. Voir aussi "
                    '<a href="/fr/guides/cull-large-photo-folders-exfat-mac/">100 000+ photos sur disques externes '
                    'exFAT comparés</a> et <a href="/fr/guides/multi-camera-raw-jpg-culling-export-mac/">le tri '
                    "multi-boîtiers RAW+JPG et export sélectif</a>.</p>\n"
                    '<p>Consultez le comparatif complet : <a href="/fr/compare/">visionneuses et logiciels de tri '
                    "photo sur Mac</a>.</p>"
                ),
                "howto": [],
                "faq": [
                    (
                        "Dois-je importer toutes mes photos dans Lightroom avant de trier ?",
                        "Non. Vous pouvez faire le premier tri dans Flipic Lens — même sur un disque externe exFAT de 100 000 photos — puis n’exporter ou n’importer que vos sélections dans Lightroom Classic.",
                    ),
                    (
                        "Lightroom Classic lit-il les notes attribuées dans Flipic Lens ?",
                        "Oui. Flipic Lens enregistre les notes par étoiles et les libellés de couleur en XMP standard, et Lightroom Classic lit directement les métadonnées XMP ainsi que les fichiers annexes .xmp du même nom. Les notes modifiées dans Lightroom sont aussi relues automatiquement par Flipic Lens.",
                    ),
                    (
                        "Cela fonctionne-t-il aussi pour le JPEG et le HEIC ?",
                        "Oui. Flipic Lens écrit les notes directement dans les métadonnées des fichiers JPEG, HEIC et TIFF, et utilise un fichier annexe .xmp pour les RAW propriétaires.",
                    ),
                    (
                        "Puis-je quand même retoucher mes sélections dans Lightroom ?",
                        "Oui. Importez uniquement vos photos retenues, ou configurez Lightroom comme éditeur externe dans Flipic Lens puis appuyez sur ⌘E sur la photo affichée.",
                    ),
                ],
            },
            # 3. cull-photos-on-mac
            {
                "path": "/fr/guides/cull-photos-on-mac/",
                "short": "Trier un reportage photo sur Mac",
                "title": "Comment trier des centaines de photos d’événement sur Mac",
                "title_suffix": True,
                "desc": (
                    "Méthode rapide de dérushage photo sur Mac : écartez rafales, yeux fermés et flous en local, "
                    "notez vos sélections de 1 à 5★, puis ouvrez-les dans Lightroom."
                ),
                "summary": "Écartez les ratées, notez les meilleures de 1 à 5★, transmettez à votre éditeur",
                "published": "2026-11-07",
                "updated": UPDATED,
                "body": (
                    "<p>Après un mariage, un concert ou un reportage, le plus long n’est pas la retouche : c’est de "
                    "trouver les cinquante bonnes photos au milieu de plusieurs centaines de déclenchements. Toute "
                    'cette méthode fonctionne directement dans <a href="/fr/">Flipic Lens</a>, sans importer dans un '
                    "catalogue.</p>\n"
                    "<h2>1. Laissez l’app repérer les rejets évidents</h2>\n"
                    "<p>Ouvrez le dossier dans Flipic Lens et appuyez sur <kbd>⇧⌘K</kbd> pour lancer le Mode tri. "
                    "Il analyse chaque photo localement sur votre Mac et regroupe les rafales similaires, les "
                    "doublons exacts, les visages aux yeux fermés et les clichés flous ou ratés, tout en suggérant "
                    "la vue la plus nette aux yeux ouverts dans chaque rafale.</p>\n"
                    f'<figure><img class="shot" src="{SHOTS}cleanup-en.webp" alt="Mode tri de Flipic Lens regroupant les rafales et suggérant la meilleure vue" width="1440" height="967" loading="lazy" decoding="async"><figcaption>Les visages détectés aux yeux fermés sont encadrés ; Espace zoome pour vérifier.</figcaption></figure>\n'
                    "<p>Rien n’est effacé tant que vous ne cliquez pas sur Placer dans la corbeille, et <kbd>⌘Z</kbd> "
                    "annule l’opération. Comme toute détection automatique peut se tromper, jetez toujours un œil "
                    "avant de supprimer.</p>\n"
                    "<h2>2. Faites défiler et notez</h2>\n"
                    "<p>Avancez avec <kbd>→</kbd> dans les clichés restants et notez de <kbd>1</kbd> à <kbd>5</kbd> "
                    "(si les touches fléchées s’arrêtent après une seule photo dans Aperçu, voyez "
                    '<a href="/fr/guides/mac-preview-next-image/">comment passer à la photo suivante sur Mac</a>). '
                    "Placez le curseur sur un visage et maintenez <kbd>0</kbd> pour contrôler la netteté à 100 %. "
                    "Vous pouvez aussi lancer un diaporama, cliquer pour mettre en pause sur une belle image, la "
                    "noter, puis cliquer pour reprendre.</p>\n"
                    "<p>Les notes sont enregistrées en XMP standard : dans le fichier lui-même pour JPEG et HEIC, "
                    "et dans un fichier annexe <code>.xmp</code> du même nom pour les RAW propriétaires, sans jamais "
                    "altérer le RAW d’origine.</p>\n"
                    "<h2>3. Transmettez les sélections à votre éditeur</h2>\n"
                    "<p>Choisissez Lightroom, Photoshop ou Capture One dans Réglages puis appuyez sur <kbd>⌘E</kbd> "
                    "sur une photo pour l’y ouvrir — le RAW est envoyé en priorité s’il accompagne un JPEG. "
                    "Lightroom récupère automatiquement vos étoiles à l’importation, vous permettant de filtrer "
                    "vos favoris immédiatement.</p>\n"
                    '<p>Pour comparer plusieurs vues d’une rafale, consultez <a href="/fr/guides/compare-photos-side-by-side-mac/">'
                    "comment comparer des photos similaires côte à côte sur Mac</a>.</p>"
                ),
                "howto": [
                    "Ouvrez le dossier dans Flipic Lens et appuyez sur ⇧⌘K pour lancer le Mode tri",
                    "Passez en revue les rafales, yeux fermés et clichés flous détectés, puis placez les rejets dans la Corbeille",
                    "Parcourez les photos restantes aux flèches et notez-les de 1 à 5",
                    "Appuyez sur ⌘E pour ouvrir vos sélections dans Lightroom ou Photoshop",
                ],
                "faq": [
                    (
                        "Le Mode tri envoie-t-il mes photos dans le cloud pour détecter les yeux fermés et les flous ?",
                        "Non. Toute l’analyse (rafales, doublons, yeux fermés et flou) s’exécute localement sur votre Mac, sans compte ni téléversement. Le Mode tri est inclus gratuitement.",
                    ),
                    (
                        "Le Mode tri supprime-t-il automatiquement des photos ?",
                        "Jamais. Flipic Lens propose des regroupements et des suggestions, mais aucun fichier ne bouge tant que vous ne cliquez pas sur Placer dans la corbeille — et ⌘Z annule l’action.",
                    ),
                    (
                        "Mes notes 1 à 5 étoiles sont-elles conservées si j’ouvre ensuite le dossier dans Lightroom ou Capture One ?",
                        "Oui. Les étoiles sont écrites en XMP standard (intégrées aux JPEG/HEIC et dans un sidecar .xmp de même nom pour les RAW), format lu nativement par Lightroom et Capture One.",
                    ),
                ],
            },
            # 4. fast-photo-viewer-external-hard-drive-mac
            {
                "path": "/fr/guides/fast-photo-viewer-external-hard-drive-mac/",
                "short": "Visionneuse rapide sur disque externe",
                "title": "Pourquoi les photos s’ouvrent lentement depuis un disque dur externe sur Mac",
                "title_suffix": True,
                "desc": (
                    "Pourquoi vos photos et RAW rament sur disque externe Mac (réveil HDD, NTFS, Spotlight, "
                    "décodage RAW) et comment le cache SSD local règle le problème."
                ),
                "summary": "Causes des lenteurs sur disque dur externe Mac et gain du cache SSD interne",
                "published": "2026-11-22",
                "updated": UPDATED,
                "body": (
                    "<p>Si un double-clic sur une photo stockée sur un disque dur externe USB prend plusieurs "
                    "secondes dans toutes les visionneuses Mac que vous essayez, le souci vient rarement d’une seule "
                    "application. Il résulte le plus souvent du cumul entre la mécanique d’un disque à plateaux, "
                    "le surcoût du système de fichiers, l’indexation en arrière-plan et le décodage complet des RAW "
                    "via USB.</p>\n"
                    "<h2>Pourquoi toutes les visionneuses semblent lentes sur disque externe</h2>\n"
                    "<ul>"
                    "<li><strong>Réveil du disque mécanique (HDD) et faibles IOPS aléatoires :</strong> un disque portable à plateaux parque ses têtes après quelques minutes d’inactivité (3 à 8 secondes pour redémarrer) et n’offre que 80 à 150 IOPS aléatoires contre plus de 100 000 sur le SSD interne d’un Mac. Les lectures multithread de vignettes et métadonnées provoquent des allers-retours incessants des têtes.</li>"
                    "<li><strong>Système de fichiers et pilotes NTFS tiers :</strong> les disques NTFS montés via un pilote tiers sur macOS ajoutent un lourd surcoût à chaque appel système. En exFAT, interroger les attributs étendus du Finder déclenche des milliers d’accès disque pour chercher les fichiers cachés AppleDouble <code>._*</code>.</li>"
                    "<li><strong>Indexation Spotlight (<code>mds_stores</code>) au montage :</strong> juste après le branchement d’un disque, macOS l’analyse souvent en arrière-plan et sature la bande passante USB.</li>"
                    "<li><strong>Dématriçage RAW complet sur USB :</strong> lire un fichier RAW complet de 50 à 100 Mo via USB simplement pour l’adapter à l’écran peut facilement prendre 5 à 10 secondes par vue.</li>"
                    "</ul>\n"
                    "<h2>Comment Flipic Lens accélère les disques externes et gros dossiers (jusqu’à 1.0.84)</h2>\n"
                    '<p>Des versions 1.0.59 à 1.0.84, <a href="/fr/">Flipic Lens</a> a mis en place une chaîne '
                    "gratuite dédiée aux disques externes USB, volumes exFAT/NTFS, cartes SD et partages réseau "
                    "(partagée par la visionneuse et l’Atelier Pro) :</p>\n"
                    "<ol>"
                    "<li><strong>Suppression des vérifications quadratiques par fichier sur exFAT / NTFS (1.0.77–1.0.84) :</strong> évite les contrôles macOS par chemin (<code>.skipsHiddenFiles</code>, <code>statfs</code> et <code>faccessat</code> par fichier) qui ralentissent proportionnellement au nombre d’entrées sur exFAT/NTFS. Lister un dossier de 50 000 photos en exFAT est passé de plus de deux minutes à moins d’une seconde dans la visionneuse comme dans l’Atelier ; double-cliquer sur une photo au milieu d’un dossier de 150 000 images l’affiche en 0,2–0,3 s pendant que le reste du dossier se charge en arrière-plan.</li>"
                    "<li><strong>Cache d’aperçus persistant sur SSD interne (500 Mo LRU) et notes mémorisées :</strong> les aperçus à taille d’écran (jusqu’à 2560 px) et les vignettes sont mis en cache sur le SSD interne du Mac dans <code>~/Library/Caches</code> (plafond de 500 Mo, éviction des plus anciens en premier). Depuis 1.0.84, l’Atelier mémorise aussi les étoiles déjà lues afin que les compteurs 1–5★ apparaissent immédiatement à la réouverture, tout en relisant automatiquement tout fichier modifié dans Lightroom ou Bridge. Le zoom à 100 % lit toujours l’original.</li>"
                    "<li><strong>Lectures séquentielles POSIX + préfixe RAW de 4 Mo + reprise sur lecture nulle :</strong> extrait l’aperçu boîtier intégré dans les 4 premiers Mo des fichiers RAW, sérialise les entrées/sorties sur chaque volume lent pour donner la priorité absolue à la photo affichée, et retente automatiquement avec <code>F_NOCACHE</code> si une version récente de macOS renvoie un bloc rempli de zéros depuis un disque exFAT (1.0.80).</li>"
                    "<li><strong>Demande avant de scanner les très gros dossiers (1.0.82) :</strong> au-delà de 3 000 photos sur disque externe (10 000 en interne), l’Atelier et <kbd>⌘F</kbd> demandent confirmation avant de lancer la détection des yeux fermés/flous/rafales ou l’OCR, afin que vous puissiez ne scanner que les images déjà filtrées par étoiles ou par plage de dates (<kbd>⇧D</kbd>).</li>"
                    "</ol>\n"
                    "<h2>Trois réglages système utiles côté macOS</h2>\n"
                    "<ul>"
                    "<li><strong>Utilisez APFS pour un disque de travail 100 % Mac :</strong> le listage des dossiers et la lecture des métadonnées sont nettement plus rapides en APFS qu’en exFAT ou NTFS.</li>"
                    "<li><strong>Préférez exFAT aux pilotes NTFS tiers pour les disques Mac + Windows :</strong> exFAT est géré nativement par les deux systèmes sans passerelle FUSE.</li>"
                    "<li><strong>Excluez les disques durs d’archive de Spotlight :</strong> ajoutez vos disques d’archivage rarement recherchés dans Réglages Système › Spotlight › Confidentialité de la recherche afin que <code>mds_stores</code> ne concurrence pas votre visionneuse au branchement.</li>"
                    "</ul>\n"
                    '<p>Découvrez le comparatif complet sur gros volumes dans <a href="/fr/guides/cull-large-photo-folders-exfat-mac/">'
                    "Meilleure visionneuse photo Mac pour 100 000+ photos et disques exFAT</a>, ou consultez nos "
                    '<a href="/fr/guides/mac-photo-viewer-benchmark/">benchmarks reproductibles de vitesse et '
                    'mémoire</a> ainsi que <a href="/fr/guides/view-raw-files-mac/">comment visualiser rapidement des '
                    "fichiers RAW sur Mac</a>.</p>"
                ),
                "howto": [
                    "Mettez à jour vers Flipic Lens 1.0.84 ou ultérieur et vérifiez que Réglages › Affichage › Cache des disques externes est activé (actif par défaut)",
                    "Ouvrez un dossier sur votre disque externe (même de 50 000 à 170 000 photos) : Flipic Lens liste sans accès parasites par fichier, affiche la première photo grâce à la lecture des 4 premiers Mo RAW et met les aperçus en cache sur le SSD du Mac",
                    "Rouvrez le dossier ou rebranchez le disque plus tard pour naviguer depuis le cache SSD local avec des compteurs d’étoiles instantanés dans l’Atelier ; maintenez 0 pour contrôler l’original à 100 %",
                    "Excluez éventuellement vos gros disques mécaniques d’archive dans Réglages Système › Spotlight › Confidentialité de la recherche",
                ],
                "faq": [
                    (
                        "Le cache pour disques externes risque-t-il de remplir le SSD de mon Mac ?",
                        "Non. Il est stocké dans le dossier Caches standard de macOS avec un plafond de 500 Mo, et purge automatiquement les aperçus les moins récemment utilisés pour redescendre à 400 Mo. Vous pouvez consulter l’espace utilisé ou cliquer sur Vider le cache à tout moment dans Réglages › Affichage.",
                    ),
                    (
                        "Le cache fonctionne-t-il encore après avoir éjecté puis rebranché le disque ?",
                        "Oui. Les clés utilisent l’UUID du volume (ou le nom et la capacité sur FAT/exFAT), le chemin relatif, la taille et la date de modification du fichier : le cache reste donc valide à la reconnexion, et toute photo modifiée par une autre app est rafraîchie automatiquement.",
                    ),
                    (
                        "Le cache réduit-il la netteté en zoom 100 % ?",
                        "Non. Les aperçus mis en cache (jusqu’à 2560 px) servent uniquement à l’affichage ajusté à la fenêtre ; maintenir 0 ou zoomer à 100 % décode toujours l’original pleine définition depuis le disque.",
                    ),
                    (
                        "Le cache SSD pour disques externes est-il une fonction Pro ?",
                        "Non, il est gratuit et inclus dans la version du site web comme dans la version Mac App Store.",
                    ),
                ],
            },
            # 5. mac-photo-viewer-benchmark
            {
                "path": "/fr/guides/mac-photo-viewer-benchmark/",
                "short": "Benchmarks vitesse & mémoire",
                "title": "Benchmark vitesse et mémoire de Flipic Lens (reproductible sur votre Mac)",
                "title_suffix": True,
                "desc": (
                    "Mesures réelles --bench de Flipic Lens 1.0.59 à 1.0.84 : latence d’ouverture, défilement "
                    "rapide aux flèches, zoom 1:1, RAM, exFAT 50 000 photos et commande CLI."
                ),
                "summary": "Mesures reproductibles --bench : latence de défilement, mémoire, exFAT et commande exacte",
                "published": "2026-11-22",
                "updated": UPDATED,
                "body": (
                    "<p>Les promesses de rapidité sont faciles à écrire et difficiles à vérifier. Flipic Lens intègre "
                    "une option <code>--bench</code> permettant de mesurer la latence d’ouverture, le défilement "
                    "rapide aux touches fléchées, le temps de blocage du zoom 1:1 et l’empreinte mémoire directement "
                    "sur votre propre Mac et votre propre dossier de photos.</p>\n"
                    "<h2>Mesure de référence 1.0.59 (22 novembre 2026)</h2>\n"
                    "<p><strong>Matériel :</strong> Apple M5 Pro · 64 Go RAM · macOS 26.3.1 · Flipic Lens 1.0.59 "
                    "(binaire universel arm64 + x86_64)<br>\n"
                    "<strong>Jeu de test :</strong> 50 JPEG distincts en 6000×4000 (24 MP) sur SSD interne</p>\n"
                    "<table><thead><tr><th>Indicateur</th><th>Mesuré</th><th>Notes</th></tr></thead><tbody>\n"
                    f"<tr><td>Taille de l’installeur (DMG)</td><td>Environ {SIZE}</td><td>Binaire universel (Apple Silicon + Intel) + 14 langues</td></tr>\n"
                    "<tr><td>Ouverture première photo (<code>firstOpen</code>)</td><td>50 ms</td><td>De l’ouverture du dossier à la première image nette à l’écran</td></tr>\n"
                    "<tr><td>Défilement rapide flèche maintenue (40 pas)</td><td>p50 = 1 ms · max = 2 ms</td><td>40/40 vues nettes, <code>blankSamples = 0</code></td></tr>\n"
                    "<tr><td>Navigation pas à pas (<code>slowNav</code>)</td><td>p50 = 2 ms · max = 4 ms</td><td>Préchargement en arrière-plan mono-voie</td></tr>\n"
                    "<tr><td>Blocage zoom 1:1 pleine définition</td><td>17 ms max sur le thread principal</td><td>Décodage hors thread principal vers IOSurface (tampon 6000 px)</td></tr>\n"
                    "<tr><td>Empreinte mémoire physique</td><td>167 Mo à l’ouverture → 245–302 Mo en navigation → 579 Mo pic à 1:1</td><td>Les plafonds de cache s’adaptent à la RAM du Mac (plus bas sur 8 Go / 16 Go)</td></tr>\n"
                    "</tbody></table>\n"
                    "<h2>Mesures sur gros dossiers et disques externes exFAT (1.0.76–1.0.84, déc. 2026)</h2>\n"
                    "<table><thead><tr><th>Scénario</th><th>Avant</th><th>1.0.84+</th><th>Ce qui a changé</th></tr></thead><tbody>\n"
                    "<tr><td>48 000–50 000 photos sur volume exFAT (Visionneuse + Atelier)</td><td>~155 s (&gt;2 min)</td><td><strong>&lt;1 s (~0,34 s)</strong></td><td>Suppression des vérifications quadratiques de chemins par fichier sur exFAT / NTFS</td></tr>\n"
                    "<tr><td>Double-clic sur une photo dans un dossier de 150 000 photos</td><td>~11 s (SSD interne)</td><td><strong>0,2–0,3 s première image</strong></td><td>La photo cliquée s’affiche aussitôt ; le reste du dossier se charge en arrière-plan</td></tr>\n"
                    "<tr><td>Ouverture de 170 000 photos dans l’Atelier Pro</td><td>~10 s</td><td><strong>~2 s avant les premières photos</strong></td><td>Listage asynchrone + confirmation avant scan yeux fermés / flou / OCR</td></tr>\n"
                    "<tr><td>HDD USB 4 To à plateaux (exFAT) à froid et réouverture</td><td>20 s à froid / 17 lectures RAW</td><td><strong>14 s à froid / 1 lecture</strong></td><td>Aperçus PNG, PSD et RAW mis en cache dans le cache SSD local LRU de 500 Mo</td></tr>\n"
                    "<tr><td>Réouverture des compteurs d’étoiles de l’Atelier</td><td>Relecture complète du dossier</td><td><strong>Instantané</strong></td><td>Mémorise les étoiles lues ; relit les fichiers modifiés dans Lightroom ou Bridge</td></tr>\n"
                    "</tbody></table>\n"
                    "<h2>Limites mesurées en toute transparence</h2>\n"
                    "<ul>"
                    "<li>Ces chiffres servent de base de référence sur SSD interne avec des JPEG synthétiques de 24 MP. De gros fichiers RAW de 45 à 60 MP (ARW/RAF/CR3), des Mac Intel plus anciens et des disques mécaniques USB donneront des temps différents.</li>"
                    "<li>Sur les Mac dotés de 8 Go ou 16 Go de RAM, les caches d’aperçus et d’images complètes se plafonnent automatiquement en proportion de la mémoire physique (<code>mem/48</code> pour les aperçus, <code>mem/24</code> pour le plein format) et libèrent les images éloignées dès que macOS signale une pression mémoire.</li>"
                    '<li>Pour les disques externes USB et cartes SD, consultez <a href="/fr/guides/fast-photo-viewer-external-hard-drive-mac/">comment Flipic Lens accélère les disques externes grâce au cache SSD local de 500 Mo</a>.</li>'
                    "</ul>\n"
                    "<h2>Reproduire le test sur vos propres photos</h2>\n"
                    "<p>Après avoir installé Flipic Lens, exécutez cette commande dans Terminal (en indiquant le chemin "
                    "vers n’importe quel dossier contenant vos photos) :</p>\n"
                    '<pre><code>"/Applications/Flipic Lens.app/Contents/MacOS/Flipic" --bench ~/Pictures/your-folder</code></pre>\n'
                    "<p>La commande ouvre le dossier, enchaîne 40 pas rapides, une navigation lente et un zoom 1:1, "
                    "affiche le résumé <code>BENCH</code> puis quitte sans modifier aucun fichier.</p>\n"
                    '<p>Consultez les améliorations récentes dans les <a href="/fr/changelog/">Notes de version</a>, '
                    'comparez les outils sur gros disques dans <a href="/fr/guides/cull-large-photo-folders-exfat-mac/">'
                    '100 000+ photos et disques exFAT comparés</a>, ou parcourez le <a href="/fr/compare/">comparatif '
                    "complet des visionneuses et logiciels de tri photo sur Mac</a>.</p>"
                ),
                "howto": [],
                "faq": [
                    (
                        "Pourquoi ne pas publier de graphiques comparatifs face aux concurrents ?",
                        "Les visionneuses diffèrent fortement par leurs bases de vignettes, l’état de leurs caches et le choix entre aperçu intégré et dématriçage RAW complet : les graphiques réalisés par un éditeur sont faciles à biaiser. Nous publions uniquement des mesures --bench reproductibles dans des conditions exactes afin que vous puissiez tester sur votre propre dossier.",
                    ),
                    (
                        "Flipic Lens tourne-t-il bien sur un MacBook Air avec 8 Go de RAM ?",
                        "Oui. Les caches d’aperçus et d’images complètes s’ajustent automatiquement à la mémoire du système (plafond d’environ 170 Mo pour les aperçus sur un Mac 8 Go), et les originaux pleine définition ne sont décodés qu’au zoom et conservés pour deux vues maximum.",
                    ),
                ],
            },
            # 6. open-source-image-viewers-mac
            {
                "path": "/fr/guides/open-source-image-viewers-mac/",
                "short": "Visionneuses open source Mac",
                "title": "Visionneuses d’images open source pour Mac (2026)",
                "title_suffix": True,
                "desc": (
                    "Aperçu ne parcourt pas un dossier. Voici 7 visionneuses photo open source maintenues sur Mac "
                    "(nov. 2026), leurs licences et pour quel usage les choisir."
                ),
                "summary": "Sept options maintenues, les points forts de chacune, et deux projets à éviter",
                "published": "2026-11-01",
                "updated": UPDATED,
                "body": (
                    "<p>Aperçu ne navigue qu’entre les fichiers ouverts ensemble : après un double-clic sur une photo, "
                    "impossible de faire défiler le reste du dossier. Les visionneuses ci-dessous corrigent ce point et "
                    "sont toutes open source. Chaque entrée a été vérifiée en novembre 2026 sur le site officiel, les "
                    "versions GitHub et la licence du projet ; vérifiez toujours les pages des projets pour les "
                    "versions les plus récentes.</p>\n"
                    "<h2>La sélection</h2>\n"
                    "<table><thead><tr><th>Visionneuse</th><th>Licence</th><th>Idéale pour</th></tr></thead><tbody>\n"
                    "<tr><td>Flipic Lens</td><td>MIT</td><td>Utilisateurs Mac cherchant les réflexes des visionneuses Windows : flèches dans tout le dossier, 0 pour zoomer à 100 % sous le curseur, notes, marques et dérushage</td></tr>\n"
                    "<tr><td>PicView</td><td>GPL-3.0</td><td>Utilisateurs à la fois sur Mac et Windows ; longue liste de formats incluant les RAW ; <code>brew install picview</code></td></tr>\n"
                    '<tr><td><a href="/fr/guides/flowvision-alternative/">FlowVision</a></td><td>GPL-3.0</td><td>Parcourir un dossier en grille cascade avec vidéos intégrées ; application Swift native</td></tr>\n'
                    "<tr><td>qView</td><td>GPL-3.0</td><td>L’option la plus minimaliste : juste l’image et une barre de titre, navigation aux flèches</td></tr>\n"
                    "<tr><td>nomacs</td><td>GPL-3.0</td><td>Personnes qui l’utilisent déjà sous Windows ou Linux ; riche en fonctions, RAW via LibRaw</td></tr>\n"
                    "<tr><td>Oculante</td><td>MIT (parties GPL)</td><td>Vitesse et petites retouches rapides ; écrit en Rust</td></tr>\n"
                    "<tr><td>ImageGlass</td><td>GPL-3.0</td><td>Habitués de Windows de longue date ; la version Mac sort tout juste de bêta, requiert macOS 14 et Apple Silicon, et les fonctions Pro sont payantes</td></tr>\n"
                    "</tbody></table>\n"
                    "<h2>Deux projets à éviter</h2>\n"
                    "<p>Phew n’ouvre que les fichiers FLIF et son auteur indique qu’il n’est plus maintenu. Quant au "
                    "fork maintenu de Sequential, il n’a publié aucune nouvelle version depuis septembre 2024.</p>\n"
                    "<h2>Si l’open source n’est pas indispensable</h2>\n"
                    "<p>XnView MP est gratuit pour un usage privé et éducatif, gère plus de 500 formats et offre de "
                    "solides outils par lot et métadonnées. FastRawViewer (23,99 $ pour deux ordinateurs) décode "
                    "directement les données RAW avec histogrammes capteur et focus peaking, ce qui en fait le "
                    "spécialiste du tri RAW. Lyn (29,99 $) est un explorateur payant soigné prenant en charge le HDR "
                    "et les RAW.</p>\n"
                    "<h2>Comment choisir</h2>\n"
                    "<ul>"
                    '<li>Vous voulez simplement double-cliquer sur une photo et défiler aux flèches dans le dossier : <a href="/fr/">Flipic Lens</a>, qView ou PicView. Flipic Lens est celle dont les sensations se rapprochent le plus d’IrfanView ou Honeyview.</li>'
                    "<li>Vous dérushez surtout du RAW et avez besoin d’histogrammes RAW capteur : FastRawViewer.</li>"
                    "<li>Vous cherchez un gros outil tout-en-un qui organise et convertit aussi : XnView MP.</li>"
                    '<li>Vous préférez parcourir en grille visuelle : <a href="/fr/guides/flowvision-alternative/">FlowVision</a>.</li>'
                    "</ul>\n"
                    "<p>Transparence : Flipic Lens est développé par l’équipe derrière ce site. La visualisation, les "
                    "notes, les marques, le filtrage et l’export sont gratuits et sous licence MIT ; une option Pro "
                    "payante ajoute des outils avancés dont la plupart des utilisateurs n’auront pas besoin.</p>\n"
                    f'<figure><img class="shot" src="{SHOTS}filmstrip.webp" alt="Bande de vignettes et navigation aux flèches de Flipic Lens" width="1440" height="900" loading="lazy" decoding="async"><figcaption>Flipic Lens : double-cliquez sur une photo, puis parcourez tout le dossier aux flèches.</figcaption></figure>\n'
                    '<p>Vous hésitez entre Photo Mechanic et une visionneuse plus légère ? Voir <a href="/fr/guides/photo-mechanic-alternative-mac/">'
                    'Alternative à Photo Mechanic sur Mac</a> ; pour les fichiers RAW, consultez <a href="/fr/guides/view-raw-files-mac/">'
                    'comment visualiser rapidement des fichiers RAW sur Mac</a>. Le panorama complet figure dans le '
                    '<a href="/fr/compare/">comparatif des visionneuses et logiciels de tri photo sur Mac</a>.</p>'
                ),
                "howto": [],
                "faq": [
                    (
                        "Quelle est la visionneuse photo open source la plus proche d’IrfanView sur Mac ?",
                        "Flipic Lens (licence MIT) reprend le comportement attendu par les transfuges de Windows : un double-clic ouvre le dossier entier, ← → font défiler les images, la molette zoome et 0 affiche la netteté à 100 % sous le curseur.",
                    ),
                    (
                        "Ces visionneuses open source ouvrent-elles les fichiers RAW d’appareils photo ?",
                        "Oui pour la plupart : Flipic Lens, PicView, FlowVision et nomacs (via LibRaw) lisent les formats RAW courants. Flipic Lens ajoute le zoom 100 % instantané sur 0 et l’écriture de notes XMP en fichiers annexes .xmp sans toucher au RAW.",
                    ),
                    (
                        "Quelle visionneuse open source choisir pour un Mac sous macOS 11 ou 12 ?",
                        "FlowVision (GPL-3.0) prend en charge macOS 11.0 et ultérieur. Flipic Lens nécessite macOS 12 ou plus récent (Apple Silicon et Intel), tandis qu’ImageGlass sur Mac exige macOS 14 et une puce Apple Silicon.",
                    ),
                ],
            },
            # 7. xnview-mp-alternative-mac
            {
                "path": "/fr/guides/xnview-mp-alternative-mac/",
                "short": "XnView MP vs Flipic Lens",
                "title": "XnView MP vs Flipic Lens : quelle visionneuse choisir sur Mac ?",
                "title_suffix": True,
                "desc": (
                    "XnView MP brille par ses 500+ formats, ses outils par lot et son catalogue optionnel multiplateforme. "
                    "Flipic Lens mise sur le dérushage Mac léger en XMP."
                ),
                "summary": "XnView MP pour la richesse de formats et les lots, Flipic Lens pour un dérushage rapide",
                "published": "2026-11-08",
                "updated": UPDATED,
                "body": (
                    "<p>Choisissez XnView MP si vous avez besoin d’une visionneuse et d’un gestionnaire multiplateforme "
                    "avec une liste de formats gigantesque, la conversion par lot, le renommage avancé et un catalogue "
                    'optionnel. Choisissez <a href="/fr/">Flipic Lens</a> si vous voulez surtout ouvrir un dossier, '
                    "défiler aux touches fléchées, contrôler la netteté et noter une séance sans catalogue. Vous pouvez "
                    "garder XnView MP pour la conversion et l’organisation, et utiliser Flipic Lens pour le premier "
                    "tri.</p>\n"
                    "<table><thead><tr><th></th><th>XnView MP</th><th>Flipic Lens</th></tr></thead><tbody>"
                    "<tr><td>Modèle tarifaire</td><td>Gratuit pour un usage privé, éducatif, public et associatif ; licence payante pour un usage commercial</td><td>Gratuit ; Pro en option (achat unique)</td></tr>"
                    "<tr><td>Import / bibliothèque</td><td>Explorateur de dossiers ; catalogue optionnel</td><td>Sans importation, sans catalogue ; lit le dossier</td></tr>"
                    "<tr><td>RAW</td><td>Affiche les RAW d’appareils ; pas de module de développement RAW</td><td>Ouvre les RAW d’appareils ; 0 zoome à 100 % sous le curseur</td></tr>"
                    "<tr><td>Notes par étoiles</td><td>Sidecars XMP, notes échangées avec Lightroom et Bridge</td><td>1 à 5 étoiles en XMP standard ; sidecar .xmp du même nom pour les RAW</td></tr>"
                    "<tr><td>Comparaison côte à côte</td><td>Comparer des images jusqu’à 4 photos</td><td>C pour deux, ⇧C pour quatre, zoom synchronisé</td></tr>"
                    "<tr><td>Yeux fermés / flous / rafales</td><td>Non listé sur son site officiel</td><td>Oui : le Mode tri regroupe rafales, doublons, yeux fermés et flous sur votre Mac</td></tr>"
                    "<tr><td>Plateforme</td><td>macOS, Windows et Linux</td><td>macOS 12 ou ultérieur</td></tr>"
                    "<tr><td>Open source</td><td>Non</td><td>Oui, licence MIT</td></tr>"
                    "</tbody></table>\n"
                    "<h2>Où XnView MP est plus fort</h2>\n"
                    "<ul>"
                    "<li><strong>Largeur des formats pris en charge.</strong> Il ouvre une très longue liste de formats d’image et de RAW d’appareils, ainsi que les PDF, DICOM et bien d’autres.</li>"
                    "<li><strong>Outils par lot.</strong> Conversion par lot, renommage par lot et module de traitement par lot partagé avec XnConvert.</li>"
                    "<li><strong>Multiplateforme et catalogue.</strong> Fonctionne sous macOS, Windows et Linux, avec un catalogue SQLite facultatif pour rechercher par notes, libellés, mots-clés et métadonnées.</li>"
                    "</ul>\n"
                    "<p><strong>Comparaison d’images.</strong> Permet de comparer jusqu’à quatre photos dans une même "
                    "vue.</p>\n"
                    "<h2>Où Flipic Lens excelle</h2>\n"
                    "<ul>"
                    "<li><strong>Aucun catalogue à entretenir.</strong> Ouvrez le dossier et commencez à défiler : pas d’importation, pas de base de données.</li>"
                    "<li><strong>Netteté et comparaison.</strong> 0 zoome à 100 % sous le curseur ; C et ⇧C comparent deux ou quatre photos en zoom et déplacement synchronisés.</li>"
                    "<li><strong>Notes en XMP standard.</strong> 1 à 5 étoiles avec fichier annexe .xmp de même nom pour les RAW propriétaires ; les marques P utilisent les tags Finder.</li>"
                    "</ul>\n"
                    "<p><strong>Mode tri.</strong> Regroupement local gratuit des rafales similaires, doublons, yeux "
                    "fermés et flous, où vous gardez la main sur ce qui est supprimé.<br>"
                    f"<strong>Léger, gratuit et local.</strong> Environ {SIZE}, licence MIT sur Mac. Pro est un achat "
                    "unique avec 7 jours d’essai qui ajoute la grille de l’Atelier.</p>\n"
                    "<h2>Les utiliser ensemble</h2>\n"
                    "<p>Utilisez XnView MP pour la conversion de formats, le renommage par lot, la recherche en "
                    "catalogue et les flux multiplateformes. Utilisez Flipic Lens lorsque vous voulez vous poser sur un "
                    "dossier et trier vite. Les deux écrivant des notes en XMP, confiez de préférence la passe de "
                    "notation à une seule des deux apps pour garder des fichiers annexes propres.</p>\n"
                    '<p>Consultez le comparatif complet : <a href="/fr/compare/">visionneuses et logiciels de tri '
                    "photo sur Mac</a>.</p>"
                ),
                "howto": [],
                "faq": [
                    (
                        "XnView MP est-il gratuit ?",
                        "Il est gratuit pour un usage privé, éducatif, public et associatif. Une utilisation commerciale en entreprise nécessite une licence payante.",
                    ),
                    (
                        "XnView MP ouvre-t-il plus de formats que Flipic Lens ?",
                        "Oui. XnView MP propose une liste de formats très étendue, incluant PDF, DICOM et de nombreux formats RAW d’appareils photo.",
                    ),
                    (
                        "Faut-il utiliser le catalogue de XnView MP ?",
                        "Non. Vous pouvez parcourir vos dossiers sans lui ; le catalogue est optionnel et ajoute la recherche sur une vaste collection.",
                    ),
                    (
                        "Peut-on utiliser XnView MP et Flipic Lens ensemble ?",
                        "Oui. XnView MP pour la conversion et l’organisation, et Flipic Lens pour un dérushage rapide directement dans le dossier.",
                    ),
                ],
            },
            # 8. apolloone-alternative
            {
                "path": "/fr/guides/apolloone-alternative/",
                "short": "ApolloOne vs Flipic Lens",
                "title": "ApolloOne vs Flipic Lens : deux visionneuses photo Mac face à face",
                "title_suffix": True,
                "desc": (
                    "ApolloOne mise sur l’édition IPTC, les piles, la vue scindée, le HDR et les retouches rapides "
                    "sans import. Flipic Lens est un outil de tri Mac open source."
                ),
                "summary": "ApolloOne pour l’édition IPTC et le HDR, Flipic Lens pour le premier tri gratuit",
                "published": "2026-11-08",
                "updated": UPDATED,
                "body": (
                    "<p>Choisissez ApolloOne si vous voulez une visionneuse native Mac offrant une édition complète des "
                    "métadonnées, les mots-clés IPTC, la comparaison en vue scindée, les piles, le HDR et des retouches "
                    'rapides, le tout sans importation. Choisissez <a href="/fr/">Flipic Lens</a> si vous préférez une '
                    "application plus légère, gratuite et open source centrée sur le défilement aux flèches, le "
                    "contrôle de netteté, les notes et le Mode tri. Vous pouvez utiliser ApolloOne pour les métadonnées "
                    "et les retouches, et Flipic Lens pour le premier dérushage.</p>\n"
                    "<table><thead><tr><th></th><th>ApolloOne</th><th>Flipic Lens</th></tr></thead><tbody>"
                    "<tr><td>Modèle tarifaire</td><td>Édition gratuite ; Max Edition payante (abonnement ou licence perpétuelle)</td><td>Gratuit ; Pro en option (achat unique)</td></tr>"
                    "<tr><td>Import / bibliothèque</td><td>Sans importation ; lit les dossiers</td><td>Sans importation, sans catalogue ; lit le dossier</td></tr>"
                    "<tr><td>RAW</td><td>Moteur RawBridge ; RAW, HEIF, TIFF et autres</td><td>Ouvre les RAW d’appareils ; 0 zoome à 100 % sous le curseur</td></tr>"
                    "<tr><td>Notes par étoiles</td><td>Étoiles, libellés couleur et tags Finder écrits en XMP</td><td>1 à 5 étoiles en XMP standard ; sidecar .xmp du même nom pour les RAW</td></tr>"
                    "<tr><td>Comparaison côte à côte</td><td>Comparaison en vue scindée</td><td>C pour deux, ⇧C pour quatre, zoom synchronisé</td></tr>"
                    "<tr><td>Yeux fermés / flous / rafales</td><td>Auto-Stack et Focus Score ; détection des yeux fermés non listée sur son site</td><td>Oui : le Mode tri regroupe rafales, doublons, yeux fermés et flous sur votre Mac</td></tr>"
                    "<tr><td>Plateforme</td><td>macOS</td><td>macOS 12 ou ultérieur</td></tr>"
                    "<tr><td>Open source</td><td>Non</td><td>Oui, licence MIT</td></tr>"
                    "</tbody></table>\n"
                    "<h2>Où ApolloOne est plus fort</h2>\n"
                    "<ul>"
                    "<li><strong>Métadonnées et mots-clés.</strong> Édition complète EXIF et IPTC, mots-clés hiérarchiques et remplacements de codes écrits en XMP.</li>"
                    "<li><strong>Outils de visualisation étendus.</strong> Onglets et fenêtres, comparaison en vue scindée, affichage et export HDR, lecture vidéo et Quick Edit non destructif.</li>"
                    "<li><strong>Organisation des rafales.</strong> Les piles (Stacks et Auto-Stack) regroupent une rafale sous une seule vignette, tandis que Focus Score aide à comparer la netteté.</li>"
                    "</ul>\n"
                    "<p><strong>Traitements par lot.</strong> Le renommage et la conversion par lot sont intégrés.</p>\n"
                    "<h2>Où Flipic Lens excelle</h2>\n"
                    "<ul>"
                    f"<li><strong>Simple et open source.</strong> Environ {SIZE}, licence MIT sur Mac, sans importation ni catalogue.</li>"
                    "<li><strong>Tri immédiat sans configuration.</strong> Double-cliquez sur une photo, défilez aux flèches, appuyez sur 0 pour la netteté, C ou ⇧C pour comparer, 1 à 5 pour noter et P pour marquer.</li>"
                    "<li><strong>Notes et marques aux emplacements standard.</strong> Étoiles en XMP standard avec fichier annexe .xmp du même nom pour les RAW propriétaires ; marques P en tags Finder.</li>"
                    "</ul>\n"
                    "<p><strong>Mode tri.</strong> Regroupement local gratuit des rafales, doublons, yeux fermés et "
                    "flous, en vous laissant décider de ce qui part à la Corbeille.<br>"
                    "<strong>Pro uniquement si besoin.</strong> L’Atelier ajoute une grille de projets, le zoom sur les "
                    "yeux, la recherche par contenu et texte, etc., en achat unique avec 7 jours d’essai.</p>\n"
                    "<h2>Les utiliser ensemble</h2>\n"
                    "<p>Utilisez ApolloOne quand vous devez éditer l’IPTC, gérer des mots-clés, travailler en HDR ou "
                    "faire une retouche rapide non destructive. Utilisez Flipic Lens pour ouvrir un dossier et réaliser "
                    "une première sélection rapide. Flipic Lens affiche la légende IPTC enregistrée dans le fichier et "
                    "permet de recadrer et redresser, mais il n’édite pas les métadonnées ni la colorimétrie. Les deux "
                    "écrivant les notes en XMP, choisissez une seule app pour la passe de notation si vous souhaitez "
                    "garder vos sidecars bien ordonnés.</p>\n"
                    '<p>Consultez le comparatif complet : <a href="/fr/compare/">visionneuses et logiciels de tri '
                    "photo sur Mac</a>.</p>"
                ),
                "howto": [],
                "faq": [
                    (
                        "ApolloOne est-il gratuit ?",
                        "Il existe une édition gratuite. La Max Edition est une mise à niveau payante avec essai de 14 jours, proposée en abonnement ou en licence perpétuelle.",
                    ),
                    (
                        "ApolloOne importe-t-il les photos ?",
                        "Non. Sa propre présentation précise qu’il fonctionne sans importer un seul fichier.",
                    ),
                    (
                        "Quelle application détecte les yeux fermés ?",
                        "Le Mode tri de Flipic Lens regroupe les yeux fermés, les clichés flous, les rafales et les doublons localement sur votre Mac. ApolloOne documente les piles et Focus Score, pas la détection des yeux fermés.",
                    ),
                    (
                        "Peut-on utiliser les deux ?",
                        "Oui. ApolloOne pour les métadonnées, le HDR et les retouches rapides ; Flipic Lens pour un premier dérushage rapide et sans catalogue.",
                    ),
                ],
            },
            # 9. flowvision-alternative
            {
                "path": "/fr/guides/flowvision-alternative/",
                "short": "FlowVision macOS vs Flipic Lens",
                "title": "FlowVision sur macOS vs Flipic Lens : laquelle choisir ? (2026)",
                "title_suffix": True,
                "desc": (
                    "FlowVision macOS vs Flipic Lens : grille cascade ou tri RAW aux flèches, vitesse disque "
                    "externe, vidéo et compatibilité macOS. Laquelle vous convient ?"
                ),
                "summary": "Deux visionneuses macOS natives, gratuites et open source comparées point par point",
                "published": "2026-11-07",
                "updated": UPDATED,
                "body": (
                    "<p><strong>FlowVision</strong> et <strong>Flipic Lens</strong> comptent parmi les visionneuses "
                    "photo natives Swift les plus appréciées sur macOS — toutes deux gratuites et open source, mais "
                    "pensées autour de deux façons différentes d’aborder un dossier. FlowVision ouvre un dossier en "
                    "grille cascade avec les vidéos au milieu des photos. Flipic Lens affiche une photo à la fois afin "
                    "de double-cliquer sur n’importe quel cliché, défiler avec <kbd>←</kbd> <kbd>→</kbd>, contrôler la "
                    "netteté à 100 % et noter vos favoris en étoiles XMP standard. Aucune ne copie l’autre : le bon "
                    "choix dépend de votre préférence entre l’exploration en grille et le dérushage image par image.</p>\n"
                    "<h2>FlowVision sur macOS vs Flipic Lens en un coup d’œil</h2>\n"
                    "<table><thead><tr><th>Critère</th><th>FlowVision (macOS)</th><th>Flipic Lens (macOS)</th></tr></thead><tbody>\n"
                    "<tr><td>Tarif</td><td>Gratuit</td><td>Cœur gratuit ; Pro en option (achat unique)</td></tr>\n"
                    "<tr><td>Licence</td><td>GPL-3.0</td><td>MIT</td></tr>\n"
                    "<tr><td>macOS minimum</td><td>macOS 11.0+</td><td>macOS 12.0+ (Apple Silicon &amp; Intel)</td></tr>\n"
                    "<tr><td>Vue principale</td><td>Navigateur en cascade et grille</td><td>Vue photo unique + bande de vignettes (grille dans l’Atelier Pro)</td></tr>\n"
                    "<tr><td>RAW d’appareil</td><td>Oui</td><td>Oui (20+ formats RAW + rotation 90° sans perte des paires JPG/RAW)</td></tr>\n"
                    "<tr><td>Lecture vidéo</td><td>Intégrée à la même vue en grille</td><td>Lit MP4/MOV/M4V directement dans la séquence du dossier</td></tr>\n"
                    "<tr><td>Tri &amp; notes XMP</td><td>Gestion de fichiers, tags et notes</td><td>Étoiles XMP 1–5 et libellés couleur 6–9 (lus par Lightroom / Capture One), Mode tri</td></tr>\n"
                    "<tr><td>Contrôle netteté &amp; exposition</td><td>Affichage et zoom de base</td><td>Gratuits : <kbd>0</kbd> maintien 100 %, <kbd>H</kbd> histogramme, <kbd>J</kbd> écrêtage, <kbd>K</kbd> focus peaking, <kbd>A</kbd> collimateur AF</td></tr>\n"
                    "<tr><td>Cache disque externe / carte SD</td><td>Lectures dossier standard</td><td>Cache d’aperçus intégré de 500 Mo sur SSD local + lectures HDD séquentielles</td></tr>\n"
                    "<tr><td>Idéal pour</td><td>Explorer des banques de références et dossiers mixtes photo/vidéo</td><td>Dérusher rapidement aux flèches après une séance, sans importation</td></tr>\n"
                    "</tbody></table>\n"
                    "<h2>FlowVision sur macOS : points forts et limites</h2>\n"
                    "<p>FlowVision brille lorsque vous pensez visuellement à l’échelle d’un dossier complet. Sa mise en "
                    "page en cascade affiche des images aux ratios variés côte à côte sans recadrage forcé, ce qui en "
                    "fait un excellent navigateur macOS pour un dossier Téléchargements, des références graphiques ou "
                    "des archives mêlant photos et vidéos. Vous pouvez déplacer, copier, renommer, taguer et sauter "
                    "d’un dossier à l’autre directement en naviguant. L’application est écrite en Swift natif, sous "
                    "licence GPL-3.0, et fonctionne dès macOS 11.0.</p>\n"
                    "<p>Là où FlowVision se révèle moins adapté, c’est sur le dérushage photo image par image : si "
                    "votre objectif après une séance est de double-cliquer sur un RAW, de passer en revue 500 clichés "
                    "aux touches fléchées, de vérifier la mise au point sur l’œil, de contrôler histogrammes et "
                    "collimateurs AF puis d’envoyer vos étoiles XMP dans Lightroom ou Capture One, une visionneuse "
                    "dédiée au tri élimine beaucoup de frictions.</p>\n"
                    "<h2>Flipic Lens sur macOS : points forts et limites</h2>\n"
                    '<p><a href="/fr/">Flipic Lens</a> part du flux inverse : une photo remplit la fenêtre, avec une '
                    "bande de vignettes fluide en bas. Double-cliquez sur n’importe quelle photo dans le Finder et "
                    "appuyez sur <kbd>←</kbd> <kbd>→</kbd> pour parcourir tout le dossier. Maintenez <kbd>0</kbd> pour "
                    "vérifier la netteté à 100 % sous le curseur, appuyez sur <kbd>H</kbd>/<kbd>J</kbd>/<kbd>K</kbd>/"
                    "<kbd>A</kbd> pour l’histogramme RVB en direct, l’écrêtage des hautes lumières, le focus peaking et "
                    "le collimateur AF du boîtier, puis sur <kbd>1</kbd>–<kbd>5</kbd> pour écrire des étoiles XMP "
                    "standard (fichiers annexes <code>.xmp</code> non destructifs pour les RAW). Le Mode tri regroupe "
                    "rafales, doublons, yeux fermés et flous localement sur votre Mac, et un cache SSD interne de "
                    "500 Mo accélère les disques durs externes et cartes SD exFAT. Flipic Lens est sous licence MIT "
                    f"(environ {SIZE} à télécharger, macOS 12+).</p>\n"
                    "<p>Là où Flipic Lens en fait moins dans son édition gratuite : si vous cherchez avant tout une "
                    "grille en cascade pour explorer des dossiers de références ou gérer l’arborescence de vos "
                    "dossiers, FlowVision offre cette grille gratuitement dès l’ouverture (Flipic Lens réserve sa grille "
                    "de projets multi-dossiers à l’Atelier Pro en option).</p>\n"
                    "<h2>FlowVision vs Flipic Lens : laquelle est la meilleure ?</h2>\n"
                    "<ul>"
                    "<li><strong>Choisissez FlowVision sur macOS</strong> si vous voulez une vue cascade ou grille gratuite pour balayer d’un coup des dossiers entiers d’images et de vidéos, ou si vous utilisez macOS 11 ou 12.</li>"
                    "<li><strong>Choisissez Flipic Lens sur macOS</strong> si vous voulez un défilement aux flèches façon Windows dès un double-clic, un tri RAW rapide sur disque externe, des notes XMP pour Lightroom/Capture One et les aides gratuites focus peaking / histogramme / collimateur AF.</li>"
                    "<li><strong>Gardez les deux :</strong> ce sont deux apps macOS natives, gratuites, légères, open source et sans enfermement dans un catalogue ; de nombreux utilisateurs Mac gardent FlowVision pour les grilles visuelles et Flipic Lens comme visionneuse par défaut au double-clic.</li>"
                    "</ul>\n"
                    "<h2>Liens et informations FlowVision</h2>\n"
                    '<p>FlowVision est maintenu sur <a href="https://github.com/netdcy/FlowVision">github.com/netdcy/FlowVision</a> '
                    'et <a href="https://flowvision.app/">flowvision.app</a> (GPL-3.0, macOS 11.0+, RAW d’appareil et '
                    'vidéo). Pour une vue d’ensemble sur macOS, consultez <a href="/fr/compare/">le comparatif des '
                    'visionneuses et logiciels de tri photo Mac</a> ou <a href="/fr/guides/open-source-image-viewers-mac/">'
                    "les visionneuses d’images open source pour Mac</a>.</p>"
                ),
                "howto": [],
                "faq": [
                    (
                        "FlowVision vs Flipic Lens : laquelle est meilleure sur macOS ?",
                        "FlowVision est préférable si vous parcourez surtout vos dossiers en vue cascade ou grille avec des vidéos (ou si vous êtes sous macOS 11/12). Flipic Lens est meilleure si vous double-cliquez sur une photo pour défiler aux flèches, contrôler netteté à 100 % / histogrammes / collimateurs AF, dérusher des RAW sur disque externe et synchroniser vos étoiles XMP avec Lightroom ou Capture One.",
                    ),
                    (
                        "FlowVision est-il gratuit et open source sur macOS ?",
                        "Oui. FlowVision est gratuit et open source sous licence GPL-3.0, et le cœur de Flipic Lens (visionneuse et outils de tri) est gratuit et open source sous licence MIT.",
                    ),
                    (
                        "FlowVision prend-il en charge les RAW d’appareil et les vidéos sur macOS ?",
                        "Oui. FlowVision prend en charge les formats RAW et lit les vidéos directement dans son navigateur de dossiers macOS. Flipic Lens ouvre aussi plus de 20 formats RAW et lit les vidéos MP4/MOV dans la séquence, en ajoutant la rotation 90° sans perte des paires JPG+RAW et un cache SSD pour disques externes.",
                    ),
                    (
                        "Existe-t-il une alternative à FlowVision sur macOS pour trier aux flèches ?",
                        "Flipic Lens est l’alternative open source macOS la plus proche si vous préférez le dérushage photo unique aux flèches plutôt qu’une grille en cascade : double-clic sur une photo, ← → pour défiler, maintenir 0 pour le 100 % et noter de 1 à 5 en XMP standard.",
                    ),
                    (
                        "Puis-je utiliser FlowVision et Flipic Lens sur les mêmes dossiers photo ?",
                        "Oui. Aucune des deux applications n’importe vos photos dans une base propriétaire : les deux lisent directement vos dossiers du Finder.",
                    ),
                ],
            },
            # 10. read-iptc-caption-mac
            {
                "path": "/fr/guides/read-iptc-caption-mac/",
                "short": "Lire une légende IPTC sur Mac",
                "title": "Comment lire une légende IPTC sur Mac",
                "title_suffix": True,
                "desc": (
                    "La légende d’une photo réside dans le champ IPTC Description. Comment la voir dans "
                    "l’Inspecteur d’Aperçu, la lire dans Flipic Lens et la traduire localement."
                ),
                "summary": "Où la légende est enregistrée dans le fichier, comment la lire et la traduire localement",
                "published": "2026-11-14",
                "updated": UPDATED,
                "body": (
                    "<p>La légende rédigée pour une photo est enregistrée à l’intérieur du fichier image, dans un champ "
                    "de métadonnées que la norme IPTC Photo Metadata Standard appelle Description. Sur Mac, vous pouvez "
                    "la chercher dans l’Inspecteur d’Aperçu, ou ouvrir la photo dans Flipic Lens et appuyer sur "
                    "<kbd>I</kbd> pour afficher immédiatement la légende en haut du panneau Infos photo.</p>\n"
                    "<h2>Où la légende est-elle enregistrée ?</h2>\n"
                    "<p>La spécification IPTC définit Description comme une « description textuelle, incluant les "
                    "légendes, de l’image » et l’intitule Caption/Description. En XMP, elle est stockée dans "
                    "<code>dc:description</code> ; dans l’ancien format IIM, il s’agit de "
                    '<code>2:120 Caption/Abstract</code> (<a href="https://iptc.org/std/photometadata/specification/IPTC-PhotoMetadata-2025.1.html#description">'
                    "IPTC Photo Metadata Standard 2025.1, Description</a>).</p>\n"
                    "<p>Headline (Titre de dépêche) est un champ distinct juste à côté, défini comme un « bref résumé "
                    "de la légende », et la norme précise bien que Headline ne correspond pas au champ Title "
                    '(<a href="https://iptc.org/std/photometadata/specification/IPTC-PhotoMetadata-2025.1.html#headline">'
                    "Headline</a>). Tous deux appartiennent à IPTC Core, l’un des deux schémas de la norme avec "
                    'IPTC Extension (<a href="https://iptc.org/standards/photo-metadata/iptc-standard/">IPTC Photo '
                    "Metadata Standard</a>).</p>\n"
                    "<h2>La chercher dans Aperçu</h2>\n"
                    "<p>Le guide Apple d’Aperçu décrit l’Inspecteur comme l’endroit permettant d’afficher les "
                    "informations sur une image « telles que la taille du fichier, le nom de l’auteur et la résolution "
                    "de l’image ». Ouvrez la photo dans Aperçu et cliquez sur le bouton Infos dans la barre d’outils. "
                    "Parmi les onglets de l’Inspecteur, Plus d’infos sert à « consulter des informations sur une image "
                    "selon différents formats ainsi que le lieu de prise de vue », et l’inspecteur Mots-clés affiche "
                    'les mots-clés associés (<a href="https://support.apple.com/guide/preview/view-information-about-pdfs-and-images-prvw9c94f0a4/mac">'
                    "Afficher les informations sur des PDF et des images dans Aperçu</a>).</p>\n"
                    "<p>La page Apple ne listant pas chaque champ individuel, parcourez l’onglet Plus d’infos pour "
                    "repérer la description présente dans votre fichier.</p>\n"
                    "<h2>La lire dans Flipic Lens</h2>\n"
                    "<ol>"
                    "<li>Ouvrez la photo dans Flipic Lens. Les touches fléchées parcourent le reste du dossier.</li>"
                    "<li>Appuyez sur <kbd>I</kbd> pour ouvrir le panneau Infos photo. Le titre court (IPTC Headline) et la légende (IPTC Description) enregistrés dans le fichier apparaissent tout en haut, suivis du créateur, du crédit, du copyright, du lieu et des mots-clés.</li>"
                    "<li>Appuyez sur <kbd>⇧I</kbd>, ou cliquez sur le sélecteur en haut à droite du panneau, pour passer d’Essentiel à Tout.</li>"
                    "</ol>\n"
                    "<p>La vue Tout se répartit en six groupes : Description, Crédit et droits, Prise de vue, Image, "
                    "Lieu et Fichier. Elle inclut le modèle colorimétrique, l’orientation, la résolution et la référence "
                    "de transmission d’une agence de presse. Le texte du panneau peut être sélectionné et copié, et tout "
                    "lien présent dans une légende est cliquable. L’ensemble est inclus dans la version gratuite.</p>\n"
                    "<h2>Traduire une légende hors ligne</h2>\n"
                    "<p>Lorsque la légende est rédigée dans une autre langue que celle de l’interface, un bouton "
                    "Traduire apparaît dessous. La traduction s’affiche sous le texte d’origine, qui reste visible.</p>\n"
                    "<p>Flipic Lens utilise la traduction intégrée à macOS : elle s’exécute localement sur votre Mac "
                    "sans envoyer le texte à aucun serveur. Lors de la première traduction depuis une langue donnée, "
                    "macOS propose de télécharger le pack de langue correspondant. La traduction des légendes nécessite "
                    "macOS 15 ou ultérieur.</p>\n"
                    "<p>Pour traduire automatiquement chaque légende sans cliquer, activez Réglages › Affichage › "
                    "Traduire automatiquement les légendes photo (désactivé par défaut).</p>\n"
                    "<h2>Lecture seule, pas d’édition IPTC</h2>\n"
                    '<p><a href="/fr/">Flipic Lens</a> lit les données IPTC mais ne les modifie pas, pas plus que les '
                    "autres métadonnées. Pour rédiger une légende, changer une mention de copyright ou ajouter des "
                    "mots-clés, utilisez un outil capable d’écrire l’IPTC : un éditeur de métadonnées, un explorateur "
                    "de ressources complet ou un logiciel d’ingestion presse. Le "
                    '<a href="/fr/compare/">comparatif des visionneuses et logiciels de tri photo sur Mac</a> indique '
                    "quelles applications couvrent ce besoin.</p>"
                ),
                "howto": [
                    "Ouvrez la photo dans Flipic Lens",
                    "Appuyez sur I pour ouvrir le panneau Infos photo : le titre court et la légende du fichier figurent tout en haut",
                    "Appuyez sur ⇧I pour basculer le panneau entre Essentiel et Tout",
                    "Si la légende est dans une autre langue, cliquez sur Traduire dessous (macOS 15 ou ultérieur)",
                ],
                "faq": [
                    (
                        "Où la légende d’une photo est-elle enregistrée ?",
                        "Dans les métadonnées du fichier, au champ IPTC Description (intitulé Caption/Description). Elle est stockée sous dc:description en XMP et sous 2:120 Caption/Abstract dans l’ancien format IIM.",
                    ),
                    (
                        "Comment afficher la métadonnée de description d’une photo sur Mac ?",
                        "Dans Aperçu, ouvrez la photo, cliquez sur le bouton Infos de la barre d’outils pour ouvrir l’Inspecteur puis explorez Plus d’infos. Dans Flipic Lens, appuyez simplement sur I : la légende apparaît tout en haut du panneau Infos photo.",
                    ),
                    (
                        "Flipic Lens peut-il modifier une légende IPTC ?",
                        "Non. Il lit les métadonnées IPTC sans les éditer. Utilisez un outil prenant en charge l’écriture IPTC pour modifier une légende.",
                    ),
                    (
                        "La légende est-elle envoyée vers un serveur lors de la traduction ?",
                        "Non. La traduction repose sur le moteur intégré à macOS et tourne localement sur votre Mac. La première fois qu’une langue est traduite, macOS propose de télécharger ce pack de langue. Cette fonction requiert macOS 15 ou ultérieur.",
                    ),
                    (
                        "La lecture des légendes IPTC est-elle réservée à Pro ?",
                        "Non. Le panneau Infos photo, les légendes IPTC et leur traduction locale font partie de la version gratuite.",
                    ),
                ],
            },
            # 11. view-raw-files-mac
            {
                "path": "/fr/guides/view-raw-files-mac/",
                "short": "Ouvrir des fichiers RAW sur Mac",
                "title": "Comment visualiser rapidement des fichiers RAW sur Mac",
                "title_suffix": True,
                "desc": (
                    "Parcourez un dossier de RAW (ARW, CR3, NEF, RAF, DNG) sur Mac aux flèches, vérifiez la netteté "
                    "à 100 %, notez de 1 à 5★ et gérez les paires RAW+JPG."
                ),
                "summary": "Ouvrez un dossier de RAW sans catalogue, défilez aux flèches et vérifiez la mise au point",
                "published": "2026-11-07",
                "updated": UPDATED,
                "body": (
                    "<p>Copiez vos fichiers RAW dans un dossier sur votre Mac, ouvrez ce dossier dans Flipic Lens, "
                    "double-cliquez sur n’importe quelle photo puis naviguez avec <kbd>←</kbd> <kbd>→</kbd>. Aucune "
                    "importation, aucun catalogue. Flipic Lens ouvre les formats RAW d’appareils courants, notamment "
                    "ARW, CR2, CR3, NEF, RAF et DNG.</p>\n"
                    "<h2>Coup d’œil ou visionneuse de dossier ?</h2>\n"
                    "<p>Coup d’œil (Quick Look) dépanne pour jeter un regard rapide à quelques fichiers : sélectionnez-les "
                    "dans le Finder, appuyez sur <kbd>Espace</kbd> et parcourez la sélection aux flèches. C’est utile "
                    "quand vous savez déjà quels fichiers ouvrir, mais vous ne parcourez que votre sélection, pas "
                    "l’ensemble du dossier.</p>\n"
                    "<p>Coup d’œil est aussi éphémère : fermez la fenêtre et vous perdez votre avancée. Une visionneuse "
                    "de dossier garde la session ouverte afin de reprendre exactement au même endroit après une pause.</p>\n"
                    "<p>Une visionneuse de dossier est faite pour partir d’une image et dérouler toute la série. Flipic "
                    "Lens lit le dossier tel quel : la photo suivante est vraiment la suivante dans le dossier, pas "
                    "seulement l’élément suivant d’une sélection Finder (les méthodes Aperçu et Coup d’œil sont "
                    'détaillées dans <a href="/fr/guides/mac-preview-next-image/">comment passer à la photo suivante '
                    "sur Mac</a>). Vous pouvez trier par nom, date de prise de vue, date de modification ou taille de "
                    "fichier.</p>\n"
                    "<h2>Contrôler la netteté avant de noter</h2>\n"
                    "<p>Pointez sur les yeux ou un détail clé et maintenez <kbd>0</kbd> pour zoomer à 100 % à cet "
                    "endroit exact ; relâchez pour réajuster l’image à la fenêtre. Appuyez sur <kbd>I</kbd> pour voir "
                    "boîtier, objectif, vitesse, ouverture, ISO et date de prise de vue. Quand deux clichés se valent, "
                    "appuyez sur <kbd>C</kbd> pour en comparer deux côte à côte, ou <kbd>⇧C</kbd> pour quatre.</p>\n"
                    "<p>Sur une rafale, la comparaison côte à côte évite les allers-retours incessants où l’on oublie "
                    "la vue précédente. La vue comparative garde exactement le même zoom et le même cadrage : idéal "
                    "pour trancher sur la netteté de l’œil et l’expression.</p>\n"
                    "<p>Notez ensuite de <kbd>1</kbd> à <kbd>5</kbd> et marquez vos sélections avec <kbd>P</kbd>. Les "
                    "notes sont écrites en XMP standard : dans le fichier pour JPEG, HEIC et TIFF, et dans un fichier "
                    "annexe <code>.xmp</code> du même nom pour les RAW propriétaires. Le fichier RAW lui-même reste "
                    "strictement intact.</p>\n"
                    f'<figure><img class="shot" src="{SHOTS}zoom.webp" alt="Flipic Lens zoomant à 100 % sous le curseur pour vérifier la mise au point" width="1440" height="900" loading="lazy" decoding="async"><figcaption>Maintenez 0 pour vérifier la netteté ; relâchez pour revenir à la vue complète.</figcaption></figure>\n'
                    "<h2>Une routine RAW simple</h2>\n"
                    "<ol>"
                    "<li>Copiez la carte mémoire dans un dossier, sans rien renommer tout de suite.</li>"
                    '<li>Ouvrez le dossier dans <a href="/fr/">Flipic Lens</a> et parcourez-le depuis la première image en maintenant <kbd>0</kbd> sur tout cliché qui semble mou.</li>'
                    "<li>Notez les photos retenues de <kbd>1</kbd> à <kbd>5</kbd>, marquez celles à retoucher avec <kbd>P</kbd>, puis occupez-vous des rejets.</li>"
                    "</ol>\n"
                    "<h2>Paires RAW et JPG de même nom</h2>\n"
                    "<p>Si votre boîtier enregistre à la fois un RAW et un JPG, la version gratuite les affiche comme "
                    "deux images distinctes, tout en les traitant déjà comme une paire lorsque vous notez, supprimez, "
                    "déplacez ou exportez — et le Mode tri les compte pour une seule photo. La version Pro peut "
                    "fusionner la paire en une seule entrée ; appuyez sur <kbd>V</kbd> pour basculer entre le RAW et "
                    "le JPG.</p>\n"
                    '<p>Pour départager une rafale, voyez <a href="/fr/guides/compare-photos-side-by-side-mac/">'
                    "comment comparer des photos similaires côte à côte sur Mac</a>. Pour faire de Flipic Lens votre "
                    "visionneuse par défaut, ouvrez Réglages (<kbd>⌘,</kbd>) et cliquez sur Définir par défaut : tous "
                    "les formats d’image courants et les RAW d’appareil sont associés d’un coup.</p>\n"
                    '<p>Si vous comparez plusieurs outils, consultez <a href="/fr/guides/open-source-image-viewers-mac/">'
                    "les visionneuses open source pour Mac</a> ; pour le flux complet d’un reportage, voyez "
                    '<a href="/fr/guides/cull-photos-on-mac/">comment trier des centaines de photos d’événement sur '
                    "Mac</a>.</p>"
                ),
                "howto": [],
                "faq": [
                    (
                        "Visualiser un fichier RAW modifie-t-il l’original ?",
                        "Non. L’affichage ne fait que lire le fichier. Les notes sur les RAW propriétaires sont enregistrées dans un fichier annexe .xmp du même nom : le RAW lui-même n’est jamais modifié.",
                    ),
                    (
                        "Puis-je afficher une paire RAW+JPG comme une seule photo ?",
                        "La version gratuite les affiche séparément tout en les traitant en paire pour la notation, la suppression, le déplacement et l’export. La version Pro permet de fusionner la paire et de basculer avec V.",
                    ),
                    (
                        "Quels formats RAW Flipic Lens ouvre-t-il ?",
                        "Les formats RAW courants dont ARW, CR2, CR3, NEF, RAF et DNG. Les autres formats que macOS sait décoder s’ouvrent généralement aussi.",
                    ),
                ],
            },
            # 12. irfanview-for-mac
            {
                "path": "/fr/guides/irfanview-for-mac/",
                "short": "Alternatives à IrfanView sur Mac",
                "title": "IrfanView pour Mac : les meilleures alternatives gratuites",
                "title_suffix": True,
                "desc": (
                    "IrfanView et Honeyview n’existent que sur Windows. Vous passez sur Mac et cherchez flèches + "
                    "zoom molette ? Comparez Flipic Lens, XnView MP et qView."
                ),
                "summary": "Pas de version Mac officielle : choisissez selon vos réflexes et vos besoins",
                "published": "2026-12-13",
                "updated": UPDATED,
                "body": (
                    "<p>IrfanView, Honeyview et l’application Photos de Windows partagent tous le même réflexe : "
                    "ouvrir une image, appuyer sur les touches fléchées pour passer à la suivante, tourner la molette "
                    "pour zoomer. Aperçu sur Mac ne fonctionne pas ainsi, et c’est généralement la première chose qui "
                    "manque quand on quitte Windows.</p>\n"
                    "<h2>Existe-t-il un IrfanView pour Mac ?</h2>\n"
                    "<p>Non. IrfanView ne prend officiellement en charge que Windows, tout comme Honeyview de Bandisoft. "
                    "Tout fichier présenté comme « IrfanView pour Mac » est soit un autre logiciel, soit la version "
                    "Windows empaquetée dans Wine : méfiez-vous des installeurs non officiels.</p>\n"
                    "<h2>Des alternatives natives gratuites sur Mac</h2>\n"
                    f'<p><strong><a href="/fr/">Flipic Lens</a></strong> : gratuit et open source (environ {SIZE} à '
                    "télécharger). Double-cliquez sur une photo et parcourez tout le dossier avec <kbd>←</kbd> "
                    "<kbd>→</kbd> ; la molette zoome par défaut ; <kbd>0</kbd> zoome à 100 % sous le curseur. Tous les "
                    "raccourcis sont personnalisables, et si vous avez inversé le sens de la molette avec Mos, vous "
                    "pouvez aussi inverser le sens du zoom.</p>\n"
                    "<p><strong>XnView MP</strong> : une visionneuse et un gestionnaire multiplateforme très complet, "
                    "gratuit pour un usage personnel ; excellent pour les grosses conversions et les métadonnées, "
                    "avec une interface plus chargée.</p>\n"
                    "<p><strong>qView</strong> : une visionneuse open source minimaliste qui se limite presque à "
                    "l’image seule ; volontairement épurée.</p>\n"
                    "<h2>Ce qui fonctionne différemment sur Mac</h2>\n"
                    "<ul>"
                    "<li><strong>Visionneuse par défaut :</strong> cliquez sur Définir par défaut dans Réglages de Flipic Lens.</li>"
                    "<li><strong>Suppression :</strong> <kbd>⌘⌫</kbd> place la photo dans la Corbeille ; la touche Suppr seule ne suffit pas sur macOS.</li>"
                    "<li><strong>Sens de défilement :</strong> macOS active le défilement naturel, à l’inverse de Windows ; modifiez-le dans Réglages Système ou uniquement pour la souris via Mos.</li>"
                    "</ul>\n"
                    '<p>Pour retrouver le réflexe de Photos Windows dans le Finder et Aperçu, consultez aussi '
                    '<a href="/fr/guides/mac-preview-next-image/">Comment passer à la photo suivante sur Mac '
                    "(touches fléchées et trackpad)</a> et le <a href=\"/fr/compare/\">comparatif des visionneuses "
                    "photo Mac</a>.</p>\n"
                    f'<figure><img class="shot" src="{SHOTS}zoom.webp" alt="Flipic Lens zoomant à 100 % sous le curseur sur Mac" width="1440" height="900" loading="lazy" decoding="async"><figcaption>Maintenez 0 pour zoomer à 100 % sous le curseur ; relâchez pour réajuster.</figcaption></figure>'
                ),
                "howto": [],
                "faq": [
                    (
                        "Existe-t-il une version officielle d’IrfanView ou de Honeyview pour macOS ?",
                        "Non. IrfanView et Honeyview (Bandisoft) sont exclusivement Windows. Les téléchargements étiquetés « pour Mac » sont des logiciels tiers ou des versions Windows encapsulées dans Wine.",
                    ),
                    (
                        "Quelle alternative gratuite sur Mac permet de zoomer à la molette et de défiler aux flèches ?",
                        "Flipic Lens (gratuit, open source MIT) ouvre tout le dossier dès un double-clic, fait défiler avec ← →, zoome à la molette par défaut et propose l’inversion du sens de zoom si vous utilisez Mos.",
                    ),
                    (
                        "Pourquoi la touche Suppr ne supprime-t-elle pas une photo sur Mac ?",
                        "Sur macOS, le raccourci standard pour envoyer un fichier à la Corbeille est ⌘⌫ (Commande + Retour arrière), et non la touche Retour arrière seule. Dans Flipic Lens, ⌘⌫ déplace la photo vers la Corbeille et ⌘Z annule l’action.",
                    ),
                ],
            },
            # 13. batch-convert-heic-to-jpg-mac
            {
                "path": "/fr/guides/batch-convert-heic-to-jpg-mac/",
                "short": "Convertir HEIC en JPG par lot",
                "title": "Comment convertir des fichiers HEIC en JPG par lot sur Mac",
                "title_suffix": True,
                "desc": (
                    "Quatre méthodes gratuites pour convertir vos photos iPhone HEIC en JPG par lot sur Mac : "
                    "action rapide Finder, Aperçu, commande sips ou Flipic Lens."
                ),
                "summary": "Action rapide Finder, Aperçu, commande sips ou tout un dossier d’un coup",
                "published": "2026-12-13",
                "updated": UPDATED,
                "body": (
                    "<p>L’iPhone enregistre les photos au format HEIC : des fichiers compacts, mais de nombreux PC "
                    "Windows, formulaires web et logiciels anciens refusent de les ouvrir. Votre Mac sait les "
                    "convertir sans logiciel payant ; tout dépend du nombre de photos à traiter et du nombre de clics "
                    "acceptables.</p>\n"
                    "<h2>1. Finder : Convertir l’image</h2>\n"
                    "<ol>"
                    "<li>Sélectionnez les fichiers HEIC dans le Finder.</li>"
                    "<li>Faites Contrôle-clic (clic droit) et choisissez Actions rapides › Convertir l’image.</li>"
                    "<li>Choisissez JPEG et Taille réelle, puis cliquez sur Convertir en JPEG.</li>"
                    "</ol>\n"
                    "<p>Les JPG apparaissent à côté des originaux. Intégré depuis macOS 12 ; très pratique pour "
                    "quelques dizaines de photos.</p>\n"
                    "<h2>2. Exporter depuis Aperçu</h2>\n"
                    "<p>Ouvrez les photos ensemble dans Aperçu, sélectionnez toutes les vignettes dans la barre "
                    "latérale, choisissez Fichier › Exporter les images sélectionnées…, puis réglez le format sur "
                    "JPEG dans Options.</p>\n"
                    "<h2>3. La commande sips dans Terminal</h2>\n"
                    '<pre><code>mkdir -p jpg && for f in *.HEIC *.heic; do [ -e "$f" ] && sips -s format jpeg "$f" --out "jpg/${f%.*}.jpg"; done</code></pre>\n'
                    "<p>Exécutez-la depuis le dossier des photos. Les fichiers convertis sont enregistrés dans un "
                    "sous-dossier <code>jpg</code> et la commande gère sans peine plusieurs milliers d’images.</p>\n"
                    "<h2>4. Flipic Lens : tout un dossier en une fois</h2>\n"
                    "<ol>"
                    '<li>Ouvrez le dossier dans <a href="/fr/">Flipic Lens</a>.</li>'
                    "<li>Choisissez Outils › Conversion par lot, ou appuyez sur <kbd>⇧⌘C</kbd>.</li>"
                    "<li>Sélectionnez JPEG, réglez la qualité et lancez la conversion.</li>"
                    "</ol>\n"
                    f'<figure><img class="shot" src="{SHOTS}convert.webp" alt="Boîte de dialogue Conversion par lot de Flipic Lens avec JPEG, PNG et HEIC" width="1440" height="900" loading="lazy" decoding="async"><figcaption>Les fichiers convertis sont enregistrés dans un sous-dossier ; les originaux restent intacts.</figcaption></figure>'
                ),
                "howto": [
                    "Ouvrez le dossier dans Flipic Lens",
                    "Choisissez Outils › Conversion par lot (⇧⌘C)",
                    "Sélectionnez JPEG, réglez la qualité et démarrez la conversion",
                ],
                "faq": [
                    (
                        "La conversion HEIC vers JPG écrase-t-elle mes originaux ?",
                        "Non. Avec la commande sips proposée ci-dessus et avec Flipic Lens, les JPEG sont placés dans un sous-dossier et vos fichiers HEIC d’origine restent intacts ; avec le Finder, les JPEG sont créés à côté des originaux.",
                    ),
                    (
                        "Quelle méthode choisir pour convertir plusieurs centaines ou milliers de photos HEIC ?",
                        "Pour quelques dizaines de photos, l’action rapide du Finder suffit. Au-delà, utilisez la Conversion par lot de Flipic Lens (⇧⌘C, avec barre de progression et bouton Annuler) ou la commande sips dans Terminal.",
                    ),
                    (
                        "La Conversion par lot de Flipic Lens est-elle gratuite ?",
                        "Oui. La Conversion par lot (JPEG, PNG, HEIC avec réglage de qualité et options de redimensionnement ou filigrane) est incluse gratuitement dans Flipic Lens.",
                    ),
                ],
            },
            # 14. check-focus-histogram-zebra-mac
            {
                "path": "/fr/guides/check-focus-histogram-zebra-mac/",
                "short": "Histogramme, peaking & collimateur AF",
                "title": "Vérifier focus peaking, collimateur AF, histogramme et écrêtage sur Mac",
                "title_suffix": True,
                "desc": (
                    "Affichez gratuitement histogramme RVB (H), zébras d’écrêtage (J), focus peaking (K) et "
                    "collimateur AF (A) sur Mac avant d’importer dans Lightroom."
                ),
                "summary": "Contrôlez exposition et mise au point avec H/J/K/A avant d’importer dans Lightroom",
                "published": "2026-11-23",
                "updated": UPDATED,
                "body": (
                    "<p>Juger un reportage uniquement sur des vignettes laisse passer des mises au point légèrement "
                    "décalées en avant et des hautes lumières brûlées irrécupérables jusque dans votre catalogue de "
                    "retouche. Tout importer dans Lightroom juste pour contrôler exposition et netteté fait perdre un "
                    'temps précieux. Dans <a href="/fr/">Flipic Lens</a>, appuyez sur <kbd>H</kbd>, <kbd>J</kbd>, '
                    "<kbd>K</kbd> ou <kbd>A</kbd> directement dans la visionneuse de dossier pour effectuer un "
                    "contrôle technique complet : les quatre surimpressions sont gratuites.</p>\n"
                    f'<figure><img class="shot" src="{SHOTS}inspect-suite-en.webp" alt="Outils de contrôle en vue simple de Flipic Lens avec histogramme RVB, zébras rouges des hautes lumières, focus peaking cyan et cadre vert du collimateur AF" width="1440" height="900" loading="lazy" decoding="async"><figcaption>Histogramme RVB en direct (H), zébras d’écrêtage (J), focus peaking cyan (K) et réticule du collimateur AF (A) directement sur un dossier photo.</figcaption></figure>\n'
                    "<h2>Quatre contrôles en une touche</h2>\n"
                    "<table><thead><tr><th>Touche</th><th>Surimpression</th><th>Utilité pendant le dérushage</th></tr></thead><tbody>\n"
                    "<tr><td><kbd>H</kbd></td><td>Histogramme RVB et luminance en direct</td><td>Affiche les courbes RVB + luminance ainsi que les pourcentages exacts d’ombres bouchées (<code>S %</code>) et de hautes lumières écrêtées (<code>H %</code>), pour ne jamais être trompé par la luminosité de l’écran.</td></tr>\n"
                    "<tr><td><kbd>J</kbd></td><td>Zébras d’écrêtage hautes lumières / ombres</td><td>Colorie les hautes lumières brûlées en hachures diagonales rouges et les ombres bouchées en bleu : repérez aussitôt une robe de mariée, un ciel ou de la neige surexposés.</td></tr>\n"
                    "<tr><td><kbd>K</kbd></td><td>Focus peaking</td><td>Souligne en cyan les contours les plus nets à fort contraste afin de voir instantanément, sur une rafale, si le point est sur l’œil, l’oreille ou l’arrière-plan.</td></tr>\n"
                    "<tr><td><kbd>A</kbd></td><td>Collimateur AF de l’appareil</td><td>Superpose la zone autofocus enregistrée par le boîtier au déclenchement pour distinguer une erreur d’AF d’un flou de bougé.</td></tr>\n"
                    "</tbody></table>\n"
                    "<h2>Métadonnées de collimateur AF prises en charge</h2>\n"
                    "<p>Flipic Lens lit les métadonnées AF standard et propriétaires et conserve l’alignement parfait "
                    "de chaque surimpression lorsque vous faites pivoter une photo de 90° :</p>\n"
                    "<ul>"
                    "<li>EXIF standard <code>SubjectArea</code></li>"
                    "<li>XMP <code>mwg-rs:Regions</code></li>"
                    "<li>Sony MakerNotes (position de mise au point <code>0x2027</code>)</li>"
                    "<li>Fujifilm MakerNotes (coordonnées des pixels AF <code>0x1023</code>)</li>"
                    "</ul>\n"
                    "<h2>À combiner avec le zoom 100 % et la comparaison multiple</h2>\n"
                    "<ul>"
                    "<li><strong>Maintenir <kbd>0</kbd> :</strong> pointez directement sur le cadre AF vert ou sur l’œil du sujet et maintenez <kbd>0</kbd> pour zoomer à 100 % sous le curseur ; relâchez pour revenir au cadrage complet.</li>"
                    '<li><strong>Comparaison côte à côte <kbd>C</kbd> / <kbd>⇧C</kbd> :</strong> placez 2 ou 4 vues côte à côte en zoom et déplacement synchronisés. Pour les longues rafales, l’<a href="/fr/pro/">Atelier Pro</a> compare jusqu’à 9 photos à la fois avec une fiche Infos photo et un histogramme RVB qui suivent en direct l’image active.</li>'
                    "<li><strong>Tri rapide (<kbd>⇅</kbd>) et défilement à la molette :</strong> changez l’ordre de tri depuis la barre en haut à droite et faites rouler la molette sur la bande de vignettes inférieure pour parcourir le dossier avec fluidité.</li>"
                    "</ul>\n"
                    '<p>Voir aussi <a href="/fr/guides/view-raw-files-mac/">comment visualiser rapidement des fichiers '
                    'RAW sur Mac</a> et <a href="/fr/guides/compare-photos-side-by-side-mac/">comment comparer des '
                    "photos similaires côte à côte</a>.</p>"
                ),
                "howto": [
                    "Double-cliquez sur n’importe quel RAW ou JPEG de votre dossier pour l’ouvrir dans Flipic Lens",
                    "Appuyez sur H pour l’histogramme RVB/luminance en direct et sur J pour les zébras rouges/bleus d’écrêtage",
                    "Appuyez sur K pour le focus peaking cyan et sur A pour superposer le collimateur AF enregistré par le boîtier",
                    "Pointez sur le sujet et maintenez 0 pour confirmer la netteté à 100 %, puis notez vos sélections de 1 à 5 (XMP compatible Lightroom)",
                ],
                "faq": [
                    (
                        "L’histogramme, le focus peaking, les zébras d’écrêtage et le collimateur AF sont-ils gratuits ?",
                        "Oui. Les quatre surimpressions de contrôle en vue simple (H, J, K, A) sont entièrement gratuites et font partie du cœur open source.",
                    ),
                    (
                        "Fonctionnent-ils sur les fichiers RAW d’appareils photo ?",
                        "Oui. L’histogramme, les zébras et le focus peaking sont calculés en direct sur l’image affichée, et le réticule AF lit les données EXIF ainsi que les MakerNotes Sony/Fujifilm directement dans l’en-tête RAW sans modifier le fichier.",
                    ),
                    (
                        "Pourquoi la touche A n’affiche-t-elle aucun cadre AF sur certaines photos ?",
                        "Les prises de vue en mise au point manuelle, certains modèles d’appareils ou les fichiers exportés dont les MakerNotes ont été supprimées ne stockent pas de coordonnées AF. Flipic Lens s’abstient d’afficher un cadre au lieu de deviner ; utilisez alors le focus peaking (K) et le maintien de 0 à 100 %.",
                    ),
                    (
                        "Ces surimpressions ralentissent-elles le défilement rapide aux touches fléchées ?",
                        "Non. Leur calcul s’exécute de manière asynchrone hors du thread principal et annule immédiatement les images obsolètes dès que vous continuez à défiler.",
                    ),
                ],
            },
            # 15. compare-photos-side-by-side-mac
            {
                "path": "/fr/guides/compare-photos-side-by-side-mac/",
                "short": "Comparer des photos côte à côte",
                "title": "Comment comparer des photos similaires côte à côte sur Mac",
                "title_suffix": True,
                "desc": (
                    "Comparez deux ou quatre clichés similaires côte à côte sur Mac avec zoom et déplacement "
                    "synchronisés pour vérifier la netteté et les expressions."
                ),
                "summary": "Deux ou quatre vues à l’écran, en zoom et déplacement synchronisés",
                "published": "2026-11-07",
                "updated": UPDATED,
                "body": (
                    f'<img class="shot" src="{SHOTS}compare-focus-en.webp" alt="Deux photos du même cygne côte à côte dans Flipic Lens, zoomées au même endroit : celle de gauche est nette, celle de droite est floue" width="1600" height="1075" fetchpriority="high">\n'
                    '<p>Pour comparer des photos côte à côte sur Mac, appuyez sur <kbd>C</kbd> dans <a href="/fr/">'
                    "Flipic Lens</a> : deux vues s’affichent l’une à côté de l’autre au même grossissement, ce qui "
                    "rend immédiatement évidente celle dont la mise au point est ratée, comme sur l’image de droite "
                    "ci-dessus.</p>\n"
                    "<p>Ouvrez le dossier dans Flipic Lens, affichez la première vue à comparer et appuyez sur "
                    "<kbd>C</kbd> pour placer deux photos côte à côte, ou sur <kbd>⇧C</kbd> pour en comparer quatre "
                    "en même temps. Le zoom et le déplacement sont synchronisés par défaut sur tous les panneaux, "
                    "afin d’inspecter exactement la même zone sur chaque image.</p>\n"
                    "<h2>Deux ou quatre vues ?</h2>\n"
                    "<p>Deux vues suffisent quand vous hésitez entre les deux finalistes d’une rafale : l’une a "
                    "peut-être l’œil plus net, l’autre une meilleure expression. Quatre vues sont plus efficaces en "
                    "amont, devant une courte série de déclenchements proches que vous voulez embrasser d’un seul "
                    "regard avant d’affiner.</p>\n"
                    "<p>Un bon réflexe consiste à comparer avant de noter : si vous notez un cliché avant d’avoir vu "
                    "son voisin, on finit souvent par garder le premier par habitude plutôt que parce qu’il était "
                    "meilleur.</p>\n"
                    "<p>La vue comparative sert à arbitrer, pas à retoucher : elle ne fusionne aucun fichier et ne "
                    "crée aucune copie. Vous consultez directement les originaux du dossier, et vous pouvez noter ou "
                    "supprimer depuis cette même fenêtre.</p>\n"
                    "<h2>Vérifier la mise au point sur plusieurs images</h2>\n"
                    "<p>Appuyez sur <kbd>0</kbd> pour zoomer à 100 % sous le curseur. Comme les panneaux restent "
                    "synchronisés, la même zone reste centrée lorsque vous passez de l’un à l’autre. Si un panneau "
                    "demande un léger recadrage individuel sans bouger les autres, maintenez <kbd>⌥</kbd> en le "
                    "faisant glisser. Appuyez sur <kbd>⇧L</kbd> pour désactiver la synchronisation, puis de nouveau "
                    "pour la réactiver.</p>\n"
                    "<p>Utilisez <kbd>←</kbd> <kbd>→</kbd> pour avancer dans le dossier et charger une autre paire ou "
                    "un autre quatuor. Dès que vous avez trouvé la bonne image, appuyez sur <kbd>1</kbd> à "
                    "<kbd>5</kbd> pour la noter ou sur <kbd>P</kbd> pour la marquer. Appuyez sur <kbd>⌘⌫</kbd> pour "
                    "placer un cliché raté dans la Corbeille.</p>\n"
                    "<h2>Une routine de comparaison simple</h2>\n"
                    "<ol>"
                    "<li>Ouvrez le dossier et placez-vous sur la première image d’une courte rafale.</li>"
                    "<li>Appuyez sur <kbd>C</kbd> pour deux vues ou <kbd>⇧C</kbd> pour quatre, puis sur <kbd>0</kbd> pour contrôler les yeux.</li>"
                    "<li>Notez la photo retenue, avancez avec <kbd>→</kbd>, et répétez sur la série suivante.</li>"
                    "</ol>\n"
                    "<h2>Quand le côte à côte fait toute la différence</h2>\n"
                    "<p>Il est précieux sur les rafales où tout se joue à un clignement d’œil, une légère rotation de "
                    "tête ou une mise au point accrochée sur l’oreille plutôt que sur l’œil. En regardant les photos "
                    "une par une, ces nuances s’effacent vite de la mémoire ; deux panneaux au même zoom les rendent "
                    "flagrantes.</p>\n"
                    "<p>C’est aussi l’outil idéal pour les photos de groupe, afin de trouver l’image où tout le monde "
                    "regarde l’objectif avec les yeux ouverts. Quatre panneaux couvrent la majorité des courtes séries ; "
                    "sur de longues rafales, mieux vaut d’abord défiler et écrémer par notes.</p>\n"
                    "<p>La comparaison côte à côte est gratuite, au même titre que l’affichage, les notes, les marques, "
                    "le filtrage, l’export et le Mode tri. Pour tout le flux de dérushage autour, consultez "
                    '<a href="/fr/guides/cull-photos-on-mac/">comment trier des centaines de photos d’événement sur '
                    'Mac</a>. Pour le flux RAW, voyez <a href="/fr/guides/view-raw-files-mac/">comment visualiser '
                    'rapidement des fichiers RAW sur Mac</a>, et pour découvrir les autres outils, '
                    '<a href="/fr/guides/open-source-image-viewers-mac/">les visionneuses open source pour Mac</a>.</p>'
                ),
                "howto": [],
                "faq": [
                    (
                        "La comparaison côte à côte est-elle gratuite ?",
                        "Oui, tout comme la visualisation, les notes, les marques, le filtrage, l’export et le Mode tri.",
                    ),
                    (
                        "Puis-je comparer plus de deux photos à la fois ?",
                        "Appuyez sur C pour comparer deux photos ou sur ⇧C pour en comparer quatre.",
                    ),
                    (
                        "Pourquoi un seul panneau s’est-il déplacé ?",
                        "Maintenir Option (⌥) permet de recadrer un seul panneau indépendamment ; ⇧L désactive puis réactive la synchronisation.",
                    ),
                ],
            },
            # 16. mac-photo-collage-maker-grid-freeform
            {
                "path": "/fr/guides/mac-photo-collage-maker-grid-freeform/",
                "short": "Studio Collage : grilles et canevas libre",
                "title": "Collage photo sur Mac : grilles, bandes et canevas libre",
                "title_suffix": False,
                "desc": (
                    "Créez des grilles photo et bandes longues gratuites sur Mac, ou composez en canevas libre avec "
                    "sous-grilles 2×2/3×3, groupes et brouillons auto."
                ),
                "summary": "Grilles standard, bandes longues, canevas libre Pro et brouillons auto",
                "published": "2026-12-17",
                "updated": UPDATED,
                "body": (
                    "<p>La plupart des apps grand public enferment vos fichiers d’appareil photo dans des modèles rigides "
                    "ou compressent des clichés de 40 Mo en qualité web — tandis que des suites comme InDesign ou "
                    "Photoshop demandent des dizaines de manipulations juste pour aligner quatre photos sur une page "
                    "d’album.</p>\n"
                    '<p><strong><a href="/fr/">Flipic Lens</a></strong> intègre <strong>Studio Collage</strong> '
                    "(Outils › Studio Collage, avec récupération automatique des brouillons locaux dans "
                    "<em>Collages récents</em> depuis la version 1.0.94), pensé directement pour la façon dont les "
                    "photographes sélectionnent et livrent leurs séries sur Mac.</p>\n"
                    f'<figure><img class="shot" src="{SHOTS}collage-studio-en.webp" alt="Studio Collage de Flipic Lens affichant un fond papier, un groupe grille locale 2×2, les réglages d’espacement et bordures en pixels et le bac de sorties réutilisable" width="1600" height="1018" loading="lazy" decoding="async"><figcaption>Le canevas libre permet de sélectionner quatre photos au lasso, d’appliquer une sous-grille 2×2 sans déplacer les autres calques, de grouper avec ⌘G, de régler l’espacement/bordure au pixel et d’enregistrer des groupes réutilisables dans le bac de sorties.</figcaption></figure>\n'
                    "<h2>Trois modes pour trois vrais usages photo</h2>\n"
                    "<table><thead><tr><th>Mode</th><th>Idéal pour</th><th>Atouts clés</th><th>Gratuit / Pro</th></tr></thead><tbody>\n"
                    "<tr><td>Grilles standard</td><td>Carrousels Instagram, planches 4 ou 9 vues, mises en page équilibrées</td><td>Marges et espacements exacts en pixels, filets fins noir/blanc, coins arrondis, ombre douce</td><td>Gratuit (export pleine définition inclus)</td></tr>\n"
                    "<tr><td>Bande longue</td><td>Récits photo verticaux, séquences panoramiques, frises horizontales</td><td>Assemblage vertical ou horizontal, marges et gouttières unifiées, résolution d’export sans perte</td><td>Gratuit</td></tr>\n"
                    '<tr><td>Canevas libre</td><td>Doubles pages d’album mariage, affiches sur fond personnalisé, pages multi-grilles</td><td>Sélection multiple au lasso, grille locale <code>2×2</code> / <code>3×2</code> / <code>3×3</code> ou sur mesure sans déplacer le reste, groupes <code>⌘G</code>, double-clic pour recadrer ou remplacer depuis la boîte à photos, bac de sorties réutilisable, bibliothèque de fonds locale</td><td><a href="/fr/pro/">Pro</a> (essai 7 jours inclus)</td></tr>\n'
                    "</tbody></table>\n"
                    "<h2>Pourquoi le canevas libre reste fluide sans vous freiner</h2>\n"
                    "<ol>\n"
                    "<li><strong>Appliquer une grille à quelques photos seulement :</strong> vous avez déjà un fond et dix images sur la page ? Tracez un lasso autour de quatre d’entre elles et cliquez sur <code>2×2</code> (ou une disposition suggérée comme <em>1 principale + 3 détails</em>). Seules ces quatre photos s’alignent dans un groupe grille modifiable, sans toucher au fond ni aux autres clichés.</li>\n"
                    "<li><strong>Double-cliquer pour recadrer, zoomer ou remplacer dans le cadre :</strong> les cadres et le cadrage interne restent indépendants — faites défiler pour zoomer, glissez pour recadrer ou déposez une autre photo depuis la boîte à photos en conservant bordure, rayon et proportions du cadre.</li>\n"
                    "<li><strong>Groupes, magnétisme et répartition inspirés d’InDesign :</strong> groupez et dissociez avec <kbd>⌘G</kbd> / <kbd>⇧⌘G</kbd>, sélectionnez tout avec <kbd>⌘A</kbd>, déplacez la vue avec <kbd>Espace+glisser</kbd>, réinitialisez le zoom avec <kbd>⌘0</kbd> et alignez à intervalles égaux grâce aux repères dynamiques.</li>\n"
                    "<li><strong>Bac de sorties réutilisable et sauvegarde auto des brouillons :</strong> enregistrez n’importe quelle composition ou groupe multi-photos dans le bac de sorties et faites-le glisser plus tard en tant que groupe modifiable — jamais aplati. Depuis la v1.0.94, vos brouillons ouverts s’enregistrent automatiquement sur votre Mac dans <em>Collages récents</em>, et vider le bac de sorties ne casse aucun export existant.</li>\n"
                    "</ol>\n"
                    "<p>Besoin d’un tirage simple avec bordure et données EXIF boîtier/objectif ? Utilisez les cadres photo EXIF gratuits (<kbd>⇧B</kbd>), ou envoyez directement vos photos retenues vers une planche multi-vues avec "
                    '<a href="/fr/guides/print-multiple-photos-one-page-contact-sheet-mac/">l’impression multiple et planche-contact PDF (<kbd>⌘P</kbd>)</a>.</p>'
                ),
                "howto": [
                    "Sélectionnez vos photos dans la visionneuse ou le Mode tri de Flipic Lens et ouvrez Outils › Studio Collage",
                    "Choisissez Grilles standard ou Bande longue pour créer gratuitement des grilles et montages verticaux ou horizontaux en pleine définition",
                    "Passez au Canevas libre (Pro / essai gratuit de 7 jours) pour ajouter des fonds papier ou dossiers locaux, grouper des sélections au lasso en 2×2 ou 3×3 avec ⌘G et exporter en haute résolution",
                ],
                "faq": [
                    (
                        "Quelle est la différence entre la version gratuite et Pro dans Studio Collage ?",
                        "Les grilles standard, les bandes longues horizontales et verticales, l’espacement/bordure au pixel et l’export en haute résolution sont gratuits. Pro débloque le canevas libre, les sous-grilles locales sur une sélection, les groupes modifiables ⌘G, la bibliothèque de fonds locale et le bac de sorties réutilisable — avec 7 jours d’essai gratuit dès le téléchargement.",
                    ),
                    (
                        "Mes collages en cours sont-ils conservés si je ferme la fenêtre ou quitte Flipic Lens ?",
                        "Oui. Depuis la version 1.0.94, Studio Collage sauvegarde automatiquement chaque composition localement dans Collages récents afin de retrouver exactement vos positions, recadrages, groupes et fonds.",
                    ),
                    (
                        "Puis-je ajouter mon propre dossier de textures ou fonds studio dans la bibliothèque de fonds ?",
                        "Oui. Cliquez sur + Ajouter un dossier ou + Ajouter une image dans l’onglet Bibliothèque de fonds ; Flipic Lens enregistre un signet persistant pour éviter à macOS de redemander l’autorisation à chaque session.",
                    ),
                ],
            },
            # 17. check-shutter-count-serial-copyright-proof-mac
            {
                "path": "/fr/guides/check-shutter-count-serial-copyright-proof-mac/",
                "short": "Déclenchements, série & preuve d’auteur",
                "title": "Déclenchements, numéros de série et preuve d’auteur sur Mac",
                "title_suffix": False,
                "desc": (
                    "Consultez hors ligne déclenchements, n° de série boîtier/objectif et MakerNotes avec ⌘I, puis "
                    "exportez une preuve d’auteur SHA-256 en PDF ou PNG."
                ),
                "summary": "Inspecteur EXIF Pro ⌘I, déclenchements, numéros de série et attestation hors ligne",
                "published": "2026-12-17",
                "updated": UPDATED,
                "body": (
                    "<p>Que vous contrôliez le nombre de déclenchements d’un boîtier d’occasion, distinguiez deux "
                    "appareils identiques utilisés sur un même mariage ou montiez un dossier de réclamation lorsqu’une "
                    "de vos photos est republiée sans crédit, envoyer des fichiers RAW pleine définition sur des sites "
                    "inconnus est lent et risqué.</p>\n"
                    "<p>En complément du panneau d’informations de base gratuit (<kbd>I</kbd>), "
                    '<strong><a href="/fr/pro/">Flipic Lens Pro</a></strong> ajoute un inspecteur dédié '
                    "<kbd>⌘I</kbd> <strong>EXIF Pro et matériel</strong> ainsi que la génération hors ligne en un clic "
                    "d’une <strong>Attestation d’auteur et de métadonnées</strong> (inclus dans les 7 jours d’essai gratuit).</p>\n"
                    f'<figure><img class="shot" src="{SHOTS}pro-exif-en.webp" alt="Inspecteur EXIF Pro de Flipic Lens affichant le numéro de série du Nikon Z 8, 42 857 déclenchements et le numéro de série de l’objectif NIKKOR épinglés dans la barre latérale" width="1680" height="1338" loading="lazy" decoding="async"><figcaption>Appuyez sur ⌘I pour rechercher n’importe quelle balise ou valeur EXIF (shutter, serial, AF, ISO), filtrer parmi 6 catégories matériel/MakerNotes et épingler les champs clés à votre barre latérale.</figcaption></figure>\n'
                    "<h2>Inspecteur EXIF Pro (⌘I) : déclenchements, numéros de série et barre latérale</h2>\n"
                    "<ul>\n"
                    "<li><strong>Recherche instantanée dans les MakerNotes et balises brutes :</strong> filtrez par nom de champ, nom technique EXIF ou valeur (par exemple <em>shutter</em>, <em>serial</em>, <em>AF</em> ou <em>ISO</em>) dans Champs clés, Boîtier et obturateur, Exposition et mise au point, Image et couleur, Droits et lieu, MakerNotes et Toutes les balises brutes.</li>\n"
                    "<li><strong>Épingler des champs Pro à votre panneau quotidien :</strong> cliquez sur l’icône d’épingle à côté du numéro de série du boîtier, du numéro de série de l’objectif, du nombre de déclenchements ou du mode AF. En parcourant le dossier aux flèches (<kbd>←</kbd> <kbd>→</kbd>), ces mesures matérielles s’actualisent en direct pour chaque cliché.</li>\n"
                    "</ul>\n"
                    "<h2>Exporter une attestation d’auteur et de métadonnées 100 % hors ligne</h2>\n"
                    f'<figure><img class="shot" src="{SHOTS}copyright-proof-en.webp" alt="Générateur d’Attestation d’auteur et de métadonnées de Flipic Lens avec modes Complet et Masqué, empreinte matérielle, vues adjacentes et export PDF/PNG" width="1920" height="1458" loading="lazy" decoding="async"><figcaption>Cliquez sur Générer une attestation de droits… dans EXIF Pro pour associer les vues adjacentes du même boîtier et exporter une fiche justificative en PDF ou PNG sans rien téléverser.</figcaption></figure>\n'
                    "<p>Cliquez sur <strong>Générer une attestation de droits…</strong> en haut à droite de la fenêtre EXIF Pro pour produire une fiche justificative directement sur votre Mac :</p>\n"
                    "<ol>\n"
                    "<li><strong>Mode Complet (réclamation) vs Masqué (public) :</strong> utilisez le mode <em>Complet</em> pour les demandes DMCA, plateformes ou dossiers juridiques (numéros de série boîtier/objectif complets et coordonnées GPS inclus) ; passez en mode <em>Masqué</em> avant de publier sur les réseaux sociaux afin de masquer automatiquement le milieu des numéros de série (ex. <code>608****34</code>) et d’omettre les coordonnées GPS.</li>\n"
                    "<li><strong>Preuve par séquence continue du même boîtier :</strong> Flipic Lens repère automatiquement dans le dossier les vues adjacentes non publiées capturées avec le même boîtier quelques secondes avant et après l’image cible (par exemple déclenchement <code>#42 856</code>, cible <code>#42 857</code> et <code>#42 858</code>).</li>\n"
                    "<li><strong>Empreinte SHA-256 du fichier original et export immédiat :</strong> intègre les dimensions exactes en pixels, la chronologie de prise de vue et la somme SHA-256 du fichier — prête pour Copier l’image, Exporter en PDF… ou Enregistrer la preuve (PNG)….</li>\n"
                    "</ol>\n"
                    "<p>Vous souhaitez plutôt retirer les numéros de série ou le GPS <em>avant</em> d’envoyer vos fichiers clients ? Flipic Lens propose aussi gratuitement les cases dédiées dans Exporter (<kbd>⌘S</kbd>) et Conversion par lot. Pour lire les légendes IPTC standard, appuyez sur <kbd>I</kbd> ou consultez "
                    '<a href="/fr/guides/read-iptc-caption-mac/">comment lire une légende IPTC sur Mac</a>.</p>'
                ),
                "howto": [
                    "Ouvrez un JPEG original ou un RAW d’appareil dans Flipic Lens et appuyez sur ⌘I pour ouvrir l’inspecteur EXIF Pro",
                    "Recherchez shutter ou serial (ou ouvrez Boîtier et obturateur), puis cliquez sur l’icône d’épingle pour afficher ces données dans votre barre latérale",
                    "Cliquez sur Générer une attestation de droits…, choisissez le mode Complet (réclamation) ou Masqué (public), vérifiez les vues adjacentes et l’empreinte SHA-256, puis exportez en PDF ou PNG",
                ],
                "faq": [
                    (
                        "Tous les fichiers photo contiennent-ils le nombre de déclenchements et le numéro de série de l’objectif ?",
                        "Uniquement les fichiers conservant les métadonnées MakerNotes du fabricant — généralement les originaux non réenregistrés (JPG ou RAW Nikon, Sony, Canon, Fujifilm, etc.). Les messageries et réseaux sociaux suppriment ces données lors de la recompression.",
                    ),
                    (
                        "Mes RAW inédits ou mes numéros de série sont-ils envoyés en ligne lors de la génération de l’attestation ?",
                        "Jamais. L’analyse des métadonnées, la recherche des images adjacentes du même boîtier, le calcul de l’empreinte SHA-256 et le rendu PDF/PNG s’exécutent 100 % en local sur votre Mac.",
                    ),
                    (
                        "Le mode Masqué (public) protège-t-il mon numéro de série et mon GPS domicile si je publie la preuve en ligne ?",
                        "Oui. Le mode Masqué remplace automatiquement les chiffres centraux des numéros de série boîtier/objectif et retire les coordonnées GPS tout en conservant la chronologie et la preuve de séquence.",
                    ),
                ],
            },
            # 18. print-multiple-photos-one-page-contact-sheet-mac
            {
                "path": "/fr/guides/print-multiple-photos-one-page-contact-sheet-mac/",
                "short": "Impression multiple & planche-contact PDF",
                "title": "Imprimer plusieurs photos par page et planche-contact Mac",
                "title_suffix": False,
                "desc": (
                    "Appuyez sur ⌘P dans Flipic Lens pour imprimer 1 à 16 photos par page avec noms de fichiers, "
                    "rotation auto et export PDF multipage gratuit sur Mac."
                ),
                "summary": "⌘P gratuit : 1 à 16 photos par page, noms de fichiers et planche-contact PDF",
                "published": "2026-12-17",
                "updated": UPDATED,
                "body": (
                    "<p>Aperçu sur macOS imprime proprement une photo par page, mais placer 4, 9 ou 16 clichés choisis sur "
                    "une même planche-contact — avec le nom de fichier sous chaque vignette ou un export PDF multipage — "
                    "demande des manipulations fastidieuses à moins de passer par le module Impression de Lightroom.</p>\n"
                    '<p>Dans <strong><a href="/fr/">Flipic Lens</a></strong> (gratuit dans la visionneuse principale comme '
                    "dans le Mode tri / Worktable Pro), sélectionnez n’importe quelle série d’images et appuyez sur "
                    "<kbd>⌘P</kbd> pour ouvrir la fenêtre d’impression native macOS adaptée à l’impression multiple et aux "
                    "planches-contacts PDF.</p>\n"
                    f'<figure><img class="shot" src="{SHOTS}multi-print-en.webp" alt="Fenêtre d’impression macOS native de Flipic Lens configurée sur 4 photos par page A4, option Ajuster ou Remplir et recadrer, noms de fichiers et menu PDF" width="2040" height="1340" loading="lazy" decoding="async"><figcaption>Appuyez sur ⌘P après avoir sélectionné vos photos pour choisir 1, 2, 4, 6, 9 ou 16 photos par page, les marges, Ajuster ou Remplir et recadrer, la rotation automatique et le nom de fichier sous chaque image — ou cliquez sur PDF en bas à gauche.</figcaption></figure>\n'
                    "<h2>Imprimer une planche-contact ou un PDF multipage en 4 étapes</h2>\n"
                    "<ol>\n"
                    "<li><strong>Sélectionnez les photos à imprimer :</strong> maintenez <kbd>⌘</kbd> ou <kbd>⇧</kbd> dans la bande de vignettes (ou appuyez sur <kbd>⌘A</kbd> après avoir filtré vos favoris par étoiles).</li>\n"
                    "<li><strong>Appuyez sur <kbd>⌘P</kbd> pour ouvrir le panneau d’impression natif :</strong> le chargement asynchrone des miniatures à la taille d’impression évite tout blocage de l’interface, même sur de grands lots.</li>\n"
                    "<li><strong>Réglez la mise en page dans le volet Flipic Lens :</strong>\n"
                    "<ul>\n"
                    "<li><strong>Photos par page :</strong> choisissez <code>1</code>, <code>2</code>, <code>4</code>, <code>6</code>, <code>9</code> ou <code>16 par page</code>.</li>\n"
                    "<li><strong>Mise à l’échelle :</strong> optez pour <code>Ajuster</code> (image entière sans rognage) ou <code>Remplir et recadrer</code> (cases uniformes bord à bord).</li>\n"
                    "<li><strong>Marges et orientation :</strong> marges standard, étroites ou sans bordure, avec <em>Rotation automatique de chaque photo selon le papier</em> pour mélanger portraits et paysages.</li>\n"
                    "<li><strong>Nom de fichier sous chaque photo :</strong> cochez l’option pour envoyer une planche de sélection client ou archiver des tirages de contrôle.</li>\n"
                    "</ul></li>\n"
                    "<li><strong>Lancez l’impression ou cliquez sur <code>PDF</code> › <code>Enregistrer au format PDF…</code> :</strong> aucune imprimante physique n’est requise pour générer des planches-contacts PDF multipages.</li>\n"
                    "</ol>\n"
                    "<p>Pour encadrer une photo individuelle avec ses réglages EXIF avant partage, utilisez aussi les cadres photo EXIF gratuits (<kbd>⇧B</kbd>), ou composez des mises en page sur mesure dans "
                    '<a href="/fr/guides/mac-photo-collage-maker-grid-freeform/">Studio Collage</a>.</p>'
                ),
                "howto": [
                    "Sélectionnez une ou plusieurs photos dans la bande de vignettes ou le panneau de tri de Flipic Lens (⌘A compatible après filtrage)",
                    "Appuyez sur ⌘P et choisissez 1 à 16 photos par page, Ajuster ou Remplir et recadrer, les marges, la rotation automatique et l’affichage du nom de fichier",
                    "Cliquez sur Imprimer ou utilisez le menu PDF › Enregistrer au format PDF… en bas à gauche pour exporter une planche-contact sans imprimante",
                ],
                "faq": [
                    (
                        "Faut-il une imprimante configurée pour enregistrer une planche-contact en PDF ?",
                        "Non. macOS propose nativement le menu PDF › Enregistrer au format PDF… en bas à gauche de la boîte de dialogue ⌘P, même sans aucune imprimante installée.",
                    ),
                    (
                        "Appuyer sur ⌘P avec des dizaines de gros fichiers RAW fige-t-il l’application ?",
                        "Non : les aperçus d’impression sont générés de façon asynchrone à la résolution exacte d’impression avec un indicateur discret afin de garder l’interface fluide.",
                    ),
                    (
                        "L’impression multiple est-elle réservée à la version Pro ?",
                        "Non. L’impression de 1 à 16 photos par page, les noms de fichiers sous chaque cliché et l’export en planche-contact PDF via ⌘P sont entièrement gratuits.",
                    ),
                ],
            },
            # 19. mac-image-viewer-psd-ico-icns-webp-avif-finder-icons
            {
                "path": "/fr/guides/mac-image-viewer-psd-ico-icns-webp-avif-finder-icons/",
                "short": "46+ formats & icônes Finder",
                "title": "Ouvrir PSD, ICO, ICNS, WebP, AVIF & RAW + icônes Finder Mac",
                "title_suffix": False,
                "desc": (
                    "Ouvrez 46+ formats sur macOS 12+ (PSD, ICO, ICNS, WebP, AVIF, JXL, EXR, GIF, 26 RAW) avec 18 "
                    "icônes Finder couleur et pastilles optionnelles."
                ),
                "summary": "46+ formats, pastilles de format optionnelles et 18 icônes Finder en couleur",
                "published": "2026-12-17",
                "updated": UPDATED,
                "body": (
                    "<p>Un dossier de designer ou de photographe sur Mac mélange souvent maquettes <code>.psd</code>, exports "
                    "web <code>.webp</code> et <code>.avif</code>, icônes <code>.ico</code> ou <code>.icns</code>, GIF "
                    "animés, Live Photos et fichiers RAW d’appareil. Dans le Finder ou Aperçu, les icônes génériques se "
                    "ressemblent toutes et changer de type de fichier au milieu d’un dossier casse le rythme.</p>\n"
                    '<p><strong><a href="/fr/">Flipic Lens</a></strong> permet de double-cliquer sur n’importe quel fichier '
                    "pour parcourir aux flèches <strong>plus de 46 formats d’image et RAW</strong> — et inclut "
                    "<strong>18 icônes de documents Finder en couleur</strong> assorties à des pastilles de format "
                    "optionnelles dans l’application.</p>\n"
                    f'<figure><img class="shot" src="{SHOTS}format-badges-en.webp" alt="Flipic Lens affichant des pastilles de format en couleur sur des vignettes JPG, PNG, HEIC, ARW, WEBP, TIFF, GIF, BMP, JP2, PSD, AVIF, EXR et TGA" width="2880" height="1800" loading="lazy" decoding="async"><figcaption>Activez les pastilles de format dans Réglages › Affichage lorsque vous voulez distinguer chaque format d’un coup d’œil ; leurs couleurs correspondent aux 18 icônes Finder dédiées.</figcaption></figure>\n'
                    "<h2>Liste des formats pris en charge sur macOS 12+</h2>\n"
                    "<table><thead><tr><th>Catégorie</th><th>Extensions intégrées</th><th>Remarques</th></tr></thead><tbody>\n"
                    "<tr><td>Formats photo et web courants</td><td><code>JPG</code> / <code>JPEG</code> / <code>JPE</code>, <code>PNG</code>, <code>HEIC</code> / <code>HEIF</code>, <code>WebP</code>, <code>AVIF</code>, <code>JPEG XL (.jxl)</code></td><td>Rendu HDR fidèle pour les photos HDR d’iPhone (JPEG XL dès macOS 14)</td></tr>\n"
                    "<tr><td>Design, icônes et VFX</td><td><code>PSD</code>, <code>TIFF</code> / <code>TIF</code>, <code>ICO</code>, <code>ICNS</code>, <code>BMP</code>, <code>JP2</code>, <code>TGA</code>, <code>OpenEXR (.exr)</code>, <code>Radiance HDR (.hdr)</code></td><td>Préserve l’orientation et la transparence, avec repli UTType pour les autres types lisibles par macOS</td></tr>\n"
                    "<tr><td>26 formats RAW d’appareils</td><td><code>ARW</code>, <code>CR3</code>, <code>CR2</code>, <code>NEF</code>, <code>RAF</code>, <code>DNG</code>, <code>ORF</code>, <code>RW2</code>, <code>PEF</code>, <code>SRW</code>, <code>NRW</code>, <code>CRW</code>, <code>SR2</code>, <code>SRF</code>, <code>3FR</code>, <code>FFF</code>, <code>IIQ</code>, <code>ERF</code>, <code>RWL</code>, <code>MRW</code>, <code>KDC</code>, <code>DCR</code>, <code>MEF</code>, <code>MOS</code>, <code>GPR</code>, <code>X3F</code></td><td>Lecture rapide de l’aperçu intégré sur les 4 premiers Mo sur disque externe + zoom 100 % en maintenant 0</td></tr>\n"
                    "<tr><td>Animations et vidéos compagnon</td><td><code>GIF animés</code>, <code>Live Photos</code>, <code>MP4</code> / <code>MOV</code> / <code>M4V</code></td><td>Inclut le renommage, déplacement et suppression synchronisés des <code>.MOV</code> Live Photo et fichiers vidéo DJI / GoPro / Sony</td></tr>\n"
                    "</tbody></table>\n"
                    "<h2>18 icônes de fichiers Finder et pastilles de format personnalisables</h2>\n"
                    "<ul>\n"
                    "<li><strong>Jeu de 18 icônes Finder en un clic :</strong> ouvrez Réglages (<kbd>⌘,</kbd>) › Général et cliquez sur <em>Définir par défaut</em>. Le Finder attribue automatiquement 18 icônes en couleur distinctes aux fichiers JPG, PNG, HEIC, RAW, WebP, AVIF, JXL, GIF, PSD, TIFF, BMP, JP2, ICO, ICNS, TGA, EXR, HDR et images génériques.</li>\n"
                    "<li><strong>Épuré par défaut, activable à la demande :</strong> les pastilles de format sont désactivées par défaut afin de ne pas encombrer vos photos. Ouvrez <em>Réglages › Affichage</em> à tout moment pour activer les badges RAW sur les vignettes ou la pastille couleur dans la grande vue (Bas gauche, Haut droit ou Bas droit), avec libellé exact (<code>CR3</code>, <code>ARW</code>) ou <code>RAW</code> générique.</li>\n"
                    "<li><strong>Détection des fausses extensions <code>.jpg</code> :</strong> une image WebP ou PNG enregistrée en <code>.jpg</code> ? Flipic Lens repère automatiquement les incohérences d’en-tête pour éviter les erreurs à l’ouverture ou à la conversion (<a href=\"/fr/guides/batch-convert-heic-to-jpg-mac/\">convertir HEIC, WebP ou PNG en JPG</a>).</li>\n"
                    "</ul>\n"
                    "<p>Vous travaillez sur des RAW depuis un Mac plus ancien ou un disque externe ? Consultez "
                    '<a href="/fr/guides/view-raw-files-mac/">comment visualiser rapidement des fichiers RAW sur Mac</a> '
                    'et <a href="/fr/guides/fast-photo-viewer-external-hard-drive-mac/">pourquoi un disque externe ralentit les photos sur Mac</a>.</p>'
                ),
                "howto": [
                    "Ouvrez Réglages (⌘,) › Général dans Flipic Lens et cliquez sur Définir par défaut pour associer les formats et appliquer les 18 icônes Finder en couleur",
                    "Optionnel : dans Réglages › Affichage, activez les pastilles de format et choisissez leur coin ou l’affichage exact de l’extension RAW",
                    "Appuyez sur ← → pour parcourir sans coupure des dossiers mêlant PSD, ICO, ICNS, WebP, AVIF, GIF et 26 formats RAW sur macOS 12+ (Apple Silicon et Intel)",
                ],
                "faq": [
                    (
                        "Pourquoi les pastilles de format colorées ne s’affichent-elles pas juste après l’installation ?",
                        "Les pastilles d’angle et les badges RAW sur la bande de vignettes sont désactivés par défaut pour garder la vue photo épurée. Vous pouvez les activer à tout moment dans Réglages › Affichage.",
                    ),
                    (
                        "Flipic Lens peut-il afficher des fichiers Windows .ico, Apple .icns et Photoshop .psd sans Photoshop ?",
                        "Oui. Un double-clic sur un fichier ICO, ICNS, PSD, TGA, OpenEXR, Radiance HDR, WebP ou AVIF l’ouvre immédiatement et permet de passer aux fichiers suivants du dossier aux flèches.",
                    ),
                    (
                        "Est-ce compatible avec macOS 12 Monterey et les Mac Intel ?",
                        "Oui. Flipic Lens est une application universelle Apple Silicon + Intel compatible macOS 12 et ultérieur (seul le décodage JPEG XL nécessite macOS 14 ou plus récent).",
                    ),
                ],
            },
            # 20. exif-photo-frame-mac
            {
                "path": "/fr/guides/exif-photo-frame-mac/",
                "short": "Cadre photo EXIF sur Mac",
                "title": "Cadre photo EXIF sur Mac : boîtier, objectif et réglages",
                "title_suffix": False,
                "desc": (
                    "Ajoutez gratuitement sur Mac une bordure blanche, noire ou floutée avec boîtier, objectif, focale, "
                    "ouverture, vitesse et ISO EXIF, à l’unité ou par lot."
                ),
                "summary": "Cadres photo avec EXIF boîtier, objectif et exposition automatiques sur Mac",
                "published": UPDATED,
                "updated": UPDATED,
                "body": (
                    "<p>Pour publier sur Instagram, constituer un portfolio ou préparer des épreuves d’impression, "
                    "ajouter une bordure blanche ou noire épurée affichant boîtier, objectif et paramètres d’exposition "
                    "en bas de l’image est un grand classique. Passer par un iPhone oblige à transférer les fichiers "
                    "via AirDrop en perdant en qualité, et monter des gabarits dans Photoshop prend vite trop de temps. "
                    'Dans <a href="/fr/">Flipic Lens</a> sur Mac, appuyez sur <kbd>⇧B</kbd> pendant la lecture de '
                    "n’importe quelle photo pour générer le cadre en direct et l’exporter — entièrement gratuitement.</p>\n"
                    f'<figure><img class="shot" src="{SHOTS}exif-frame-en.webp" alt="Cadre photo EXIF de Flipic Lens sur une photo de Santorin avec bordure blanche affichant SONY ILCE-7M4, FE 35mm F1.4 GM et 35mm f/8 1/2000s ISO 100" width="1440" height="900" loading="lazy" decoding="async"><figcaption>Appuyez sur ⇧B pour ouvrir la barre de bordure en direct, cochez Infos photo et contrôlez les dimensions exactes en pixels avant l’enregistrement.</figcaption></figure>\n'
                    "<h2>Quelles métadonnées EXIF sont mises en page automatiquement ?</h2>\n"
                    "<p>Lorsque l’option Infos photo est cochée, Flipic Lens lit directement l’en-tête du fichier, sans aucune saisie manuelle :</p>\n"
                    "<ul>\n"
                    "<li><strong>En bas à gauche :</strong> modèle de boîtier (<code>SONY ILCE-7M4</code>, <code>Canon EOS R5</code>, <code>NIKON Z 8</code>, <code>FUJIFILM X-T5</code>…) et modèle d’objectif (comme <code>FE 35mm F1.4 GM</code>).</li>\n"
                    "<li><strong>En bas à droite :</strong> focale, ouverture, vitesse d’obturation, sensibilité ISO (<code>35mm · ƒ/8 · 1/2000s · ISO 100</code>) et date de prise de vue.</li>\n"
                    "<li><strong>Contraste automatique :</strong> typographie sombre sur fond blanc ou teinte claire, et typographie claire sur fond noir ou arrière-plan foncé.</li>\n"
                    "</ul>\n"
                    "<h2>Formats d’image et arrière-plans pris en charge</h2>\n"
                    "<ul>\n"
                    "<li><strong>Proportions :</strong> format d’origine (marges égales), <code>4:5</code> (portrait Instagram), <code>1:1</code>, <code>3:4</code>, <code>16:9</code>, <code>9:16</code>, ou ratio / dimensions en pixels sur mesure.</li>\n"
                    "<li><strong>Arrière-plans :</strong> blanc, noir, remplissage flouté à partir de la photo (idéal pour insérer un cadrage paysage dans un cadre vertical 4:5) ou couleur personnalisée.</li>\n"
                    "<li><strong>Copies non destructives :</strong> conservez la pleine résolution ou bornez le grand côté (par ex. 2048 px ou 1440 px). <strong>Les originaux et fichiers RAW ne sont jamais écrasés.</strong></li>\n"
                    "</ul>\n"
                    "<h2>Cadre EXIF à l’unité ou par lot</h2>\n"
                    "<ol>\n"
                    "<li><strong>Photo unique :</strong> appuyez sur <kbd>⇧B</kbd> dans la visionneuse, choisissez le ratio, la couleur, la largeur de marge et cochez Infos photo, puis appuyez sur <kbd>Entrée</kbd> pour enregistrer une copie. Vos derniers réglages sont mémorisés pour la fois suivante.</li>\n"
                    "<li><strong>Toute une série en une passe :</strong> filtrez vos clichés retenus avec les étoiles <kbd>1–5</kbd> ou la marque <kbd>P</kbd>, ouvrez Exporter sous (<kbd>⌘S</kbd>) ou Conversion par lot (<kbd>⇧⌘C</kbd>), activez Bordure + Infos photo et exportez dans un sous-dossier propre.</li>\n"
                    '<li><strong>Préréglage de livraison en une touche :</strong> si vous exportez toujours le même gabarit Instagram (par ex. cadre EXIF blanc 4:5 + 2048 px + retrait GPS), enregistrez-le comme <a href="/fr/pro/">préréglage d’export Pro</a> et déclenchez-le à tout moment avec <kbd>⌥⌘1</kbd>.</li>\n'
                    "</ol>\n"
                    "<p>Avant d’encadrer vos meilleures images, voyez comment vérifier la netteté et l’exposition dans "
                    '<a href="/fr/guides/check-focus-histogram-zebra-mac/">Vérifier focus peaking, collimateur AF, histogramme et écrêtage sur Mac</a>.</p>'
                ),
                "howto": [
                    "Ouvrez n’importe quelle photo (JPEG, HEIC, PNG ou RAW d’appareil) dans Flipic Lens sur Mac",
                    "Appuyez sur ⇧B pour afficher la barre de bordure et cochez Infos photo",
                    "Choisissez le ratio (bordure égale d’origine, 4:5, 1:1…), le fond (Blanc, Noir, Flouté ou Personnalisé) et la taille d’export",
                    "Appuyez sur Entrée pour enregistrer une copie encadrée, ou appliquez ce même cadre EXIF à tout un dossier via Conversion par lot (⇧⌘C)",
                ],
                "faq": [
                    (
                        "L’ajout d’un cadre EXIF modifie-t-il ma photo originale ou mon fichier RAW ?",
                        "Jamais. Flipic Lens écrit toujours une nouvelle copie (avec un suffixe de bordure) et laisse vos JPEG et RAW d’origine intacts.",
                    ),
                    (
                        "Que se passe-t-il si une photo ne contient aucune métadonnée EXIF ?",
                        "Flipic Lens ignore proprement les champs vides et génère une bordure unie ou floutée nette, sans texte cassé ni espace vide disgracieux.",
                    ),
                    (
                        "Puis-je supprimer les coordonnées GPS et numéros de série lors de l’export avec cadre ?",
                        "Oui. Dans Exporter sous (⌘S) et Conversion par lot (⇧⌘C), vous pouvez retirer indépendamment la position GPS et les numéros de série boîtier/objectif tout en conservant la légende de prise de vue.",
                    ),
                    (
                        "Le cadre photo EXIF est-il gratuit ?",
                        "Oui. L’encadrement unitaire (⇧B), Exporter sous (⌘S) et Conversion par lot (⇧⌘C) avec cadre EXIF sont entièrement gratuits. Seuls les préréglages d’export enregistrés multi-étapes (⌥⌘1–⌥⌘9) font partie de Pro.",
                    ),
                ],
            },
            # 21. match-client-photo-list-mac
            {
                "path": "/fr/guides/match-client-photo-list-mac/",
                "short": "Sélection par liste client",
                "title": "Retrouver les RAW depuis une liste de noms client sur Mac",
                "title_suffix": False,
                "desc": (
                    "Collez la liste brute de noms ou numéros d’un client sur Mac pour retrouver et extraire vos "
                    "fichiers RAW (.ARW, .CR3, .NEF, .RAF) en une étape."
                ),
                "summary": "Collez la liste du client depuis un e-mail pour extraire les RAW associés",
                "published": UPDATED,
                "updated": "2026-12-20",
                "body": (
                    "<p>Tout photographe de mariage, portrait ou reportage connaît ce message : vous livrez une galerie "
                    "de planches JPG filigranées, et le client vous répond par e-mail ou messagerie « Merci de retoucher "
                    "DSC04218, 4252, 4317.jpg et IMG_0899 (45 au total) ». Rechercher ces dizaines de fichiers un par un "
                    "dans le Finder ou Lightroom est long, fastidieux et source d’oublis.</p>\n"
                    "<h2>Pourquoi la recherche manuelle par nom de fichier atteint vite ses limites</h2>\n"
                    "<ul>\n"
                    "<li><strong>Mise en forme hétérogène :</strong> les clients mélangent noms complets (<code>DSC04218.JPG</code>), derniers chiffres (<code>4252</code>), virgules, puces et commentaires dans un même paragraphe.</li>\n"
                    "<li><strong>Écart d’extension :</strong> les clients lisent des épreuves <code>.jpg</code>, alors qu’il vous faut les originaux <code>.ARW</code>, <code>.CR3</code>, <code>.NEF</code> ou <code>.RAF</code> pour la retouche.</li>\n"
                    "<li><strong>Risque de faute de frappe :</strong> si le client inverse un chiffre, une recherche manuelle ne vous donne que rarement la liste claire des entrées non trouvées.</li>\n"
                    "</ul>\n"
                    "<h2>Associer et extraire les RAW en quelques secondes avec Flipic Lens</h2>\n"
                    '<p>Dans <a href="/fr/pro/">Flipic Lens Pro</a> (chaque téléchargement inclut 7 jours d’essai complet), l’opération ne prend que quelques secondes :</p>\n'
                    "<ol>\n"
                    "<li>Ouvrez le dossier RAW de votre séance dans Flipic Lens (ou sélectionnez le projet dans l’Atelier Pro).</li>\n"
                    "<li>Choisissez <strong>Photo › Associer depuis une liste de noms…</strong>.</li>\n"
                    "<li>Collez directement le message complet de l’e-mail ou du chat — inutile de nettoyer les commentaires, virgules ou extensions <code>.jpg</code>.</li>\n"
                    "<li>Flipic Lens associe automatiquement d’une extension à l’autre (<code>DSC04218.jpg</code> → <code>DSC04218.ARW</code>), gère les derniers chiffres ainsi que les paires RAW+JPG, et distingue clairement les fichiers trouvés des éventuelles fautes de frappe non appariées.</li>\n"
                    "<li>Filtrez sur les clichés correspondants, marquez-les tous (<kbd>P</kbd>), copiez les RAW vers un dossier de retouche (<kbd>⇧⌘E</kbd> → Résultats du filtre actuel) ou ouvrez directement tout le lot dans Lightroom ou Capture One (<kbd>⌘E</kbd>).</li>\n"
                    "</ol>\n"
                    "<h2>Deux conseils avant d’envoyer vos planches d’épreuves</h2>\n"
                    "<ul>\n"
                    "<li>Lors de l’export des JPG filigranés avec le filigrane d’export gratuit de Flipic Lens, conservez les noms de fichiers d’origine ou ajoutez le jeton séquentiel <code>{index}</code> afin que le client désigne chaque vue sans ambiguïté.</li>\n"
                    '<li>Sur un mariage à deux boîtiers, lancez d’abord un <a href="/fr/guides/exif-batch-rename-photos-mac/">renommage par lot selon modèle EXIF</a> pour éviter que deux appareils produisent le même numéro comme <code>DSC01234</code>.</li>\n'
                    "</ul>\n"
                    "<p>Pour un premier tri rapide avant d’envoyer vos épreuves, consultez "
                    '<a href="/fr/guides/cull-photos-on-mac/">comment trier des centaines de photos d’événement sur Mac</a>.</p>'
                ),
                "howto": [
                    "Ouvrez votre dossier contenant les fichiers RAW d’origine dans Flipic Lens",
                    "Sélectionnez Photo › Associer depuis une liste de noms… dans la barre de menus",
                    "Collez la liste brute du client depuis un e-mail, WhatsApp ou Slack sans retirer la ponctuation ni les extensions .jpg",
                    "Vérifiez les fichiers trouvés et non trouvés, filtrez la sélection puis copiez les RAW (⇧⌘E → Résultats du filtre actuel) ou ouvrez le lot dans Lightroom / Capture One (⌘E)",
                ],
                "faq": [
                    (
                        "Cela fonctionne-t-il si le client n’envoie que les quatre derniers chiffres comme 4218 au lieu de DSC04218.ARW ?",
                        "Oui. Flipic Lens reconnaît les noms complets, les radicaux sans extension et les chiffres finaux de séquence, tout en signalant clairement les entrées ambiguës ou introuvables.",
                    ),
                    (
                        "Une liste de noms en .jpg retrouve-t-elle mes RAW .ARW, .CR3, .NEF ou .RAF ?",
                        "Oui : la correspondance inter-extensions est intégrée, et les paires RAW+JPG fusionnées sont traitées proprement sans doublon.",
                    ),
                    (
                        "L’association depuis une liste de noms est-elle gratuite ou Pro ?",
                        "Elle fait partie de Flipic Lens Pro ($12.99 en achat unique), et chaque téléchargement inclut 7 jours d’essai complet pour tester sur une vraie livraison client.",
                    ),
                ],
            },
            # 22. exif-batch-rename-photos-mac
            {
                "path": "/fr/guides/exif-batch-rename-photos-mac/",
                "short": "Renommage par lot EXIF sur Mac",
                "title": "Renommage par lot EXIF sur Mac : date, boîtier et focale",
                "title_suffix": False,
                "desc": (
                    "Le Finder ignore les EXIF et casse les paires .xmp et Live Photo .MOV. Renommez vos photos par lot "
                    "avec {date}, {camera}, {focal} et {seq} gratuitement."
                ),
                "summary": "Renommage EXIF gratuit gardant .xmp et Live Photo .MOV synchronisés",
                "published": UPDATED,
                "updated": UPDATED,
                "body": (
                    "<p>Fusionner deux boîtiers sur un mariage, archiver des reportages commerciaux par date ou remplacer "
                    "des noms génériques <code>DSC01234.ARW</code> révèle vite deux limites majeures de l’outil Renommer "
                    "intégré au Finder de macOS :</p>\n"
                    "<ul>\n"
                    "<li><strong>Aucun accès aux EXIF :</strong> le Finder ne sait lire ni la date de prise de vue, ni le modèle de boîtier, ni la focale, et les dates de modification changent lors des copies entre disques.</li>\n"
                    "<li><strong>Fichiers annexes désynchronisés :</strong> renommer des RAW dans le Finder laisse sur place les fichiers annexes Lightroom <code>.xmp</code> et les vidéos Live Photo iPhone <code>.MOV</code>, rompant notes et retouches.</li>\n"
                    "</ul>\n"
                    "<h2>Renommage par lot gratuit par modèle EXIF dans Flipic Lens</h2>\n"
                    '<p>Ouvrez n’importe quel dossier dans <a href="/fr/">Flipic Lens</a> et appuyez sur <kbd>⇧⌘B</kbd> (Fichier › Renommer par lot…) — entièrement gratuit :</p>\n'
                    "<table><thead><tr><th>Jeton</th><th>Signification</th><th>Exemple</th></tr></thead><tbody>\n"
                    "<tr><td><code>{date}</code></td><td>Date de capture EXIF (repli sur la date de création)</td><td><code>20261123</code></td></tr>\n"
                    "<tr><td><code>{time}</code></td><td>Heure de capture EXIF HHMMSS (idéal en multi-boîtiers)</td><td><code>143508</code></td></tr>\n"
                    "<tr><td><code>{camera}</code></td><td>Modèle d’appareil</td><td><code>ILCE-7M4</code></td></tr>\n"
                    "<tr><td><code>{focal}</code></td><td>Longueur focale</td><td><code>35mm</code></td></tr>\n"
                    "<tr><td><code>{name}</code></td><td>Nom d’origine sans extension</td><td><code>DSC04218</code></td></tr>\n"
                    "<tr><td><code>{seq}</code></td><td>Numéro de séquence complété par des zéros</td><td><code>001</code>, <code>002</code></td></tr>\n"
                    "</tbody></table>\n"
                    "<h2>Cinq préréglages, aperçu en direct et synchronisation des annexes</h2>\n"
                    "<ol>\n"
                    "<li>Appuyez sur <kbd>⇧⌘B</kbd> et choisissez l’un des cinq préréglages photo intégrés (comme <code>{date}_{seq}</code>, <code>{date}_{time}_{seq}</code>, <code>{date}_{camera}_{seq}</code>) ou composez votre propre modèle. Les préfixes simples continuent de numéroter automatiquement.</li>\n"
                    "<li>Vérifiez l’aperçu en direct des 3 premiers fichiers avant de modifier le disque.</li>\n"
                    '<li>Les collisions de noms sont évitées en toute sécurité, et les fichiers annexes <code>.xmp</code> ainsi que les clips Live Photo <code>.MOV</code> associés sont renommés simultanément (<a href="/fr/pro/">Pro</a> permet aussi de lier des annexes personnalisées comme <code>.dop</code> et <code>.pp3</code>).</li>\n'
                    "</ol>\n"
                    '<p>Associez ce flux à <a href="/fr/guides/match-client-photo-list-mac/">l’extraction depuis une liste client</a> pour éviter tout conflit de numérotation entre deux boîtiers lors de la livraison.</p>'
                ),
                "howto": [
                    "Ouvrez votre dossier photo dans Flipic Lens et triez par Date de capture via le menu ⇅ en haut à droite",
                    "Appuyez sur ⇧⌘B pour ouvrir Renommer par lot",
                    "Choisissez un préréglage ou combinez les jetons {date}, {time}, {camera}, {focal}, {name} et {seq}",
                    "Contrôlez l’aperçu sur 3 fichiers et validez ; les fichiers annexes .xmp et .MOV associés sont renommés ensemble",
                ],
                "faq": [
                    (
                        "Le renommage par lot conserve-t-il le lien entre mes RAW et mes fichiers .xmp Lightroom ?",
                        "Oui. Les fichiers annexes .xmp et les vidéos Live Photo .MOV reçoivent automatiquement exactement le même nouveau nom de base.",
                    ),
                    (
                        "Que se passe-t-il si le dossier contient des captures d’écran ou des PNG sans EXIF ?",
                        "Une date EXIF absente se replie sur la date de création du fichier, et les jetons boîtier ou focale manquants sont omis proprement sans doubles séparateurs.",
                    ),
                    (
                        "Le renommage par lot selon modèle EXIF est-il gratuit ?",
                        "Oui, il est entièrement gratuit dans la version du site comme sur le Mac App Store.",
                    ),
                ],
            },
            # 23. cube-lut-preview-photos-mac
            {
                "path": "/fr/guides/cube-lut-preview-photos-mac/",
                "short": "Aperçu LUT .cube sur Mac",
                "title": "Prévisualiser et exporter des LUT 3D .cube sur photo Mac",
                "title_suffix": False,
                "desc": (
                    "Prévisualisez des rendus film ou vos LUT 3D .cube (17/33/64/65) en direct sur JPG et RAW sur Mac, "
                    "avec réglages d’intensité/grain et export par lot."
                ),
                "summary": "Rendus argentiques et LUT 3D .cube en direct sur Mac sans toucher aux originaux",
                "published": UPDATED,
                "updated": UPDATED,
                "body": (
                    "<p>Si vous collectionnez des recettes film Fujifilm, des LUT Sony ou des fichiers <code>.cube</code> "
                    "DaVinci Resolve et souhaitez voir leur rendu sur un dossier photo — ou exporter toute une série "
                    "étalonnée — il fallait jusqu’ici les convertir en profils Lightroom ou les appliquer un par un dans "
                    'Photoshop. Dans <a href="/fr/">Flipic Lens</a>, appuyez sur <kbd>⇧F</kbd> pour prévisualiser des '
                    "rendus argentiques et vos propres LUT 3D <code>.cube</code> en direct tout en parcourant votre "
                    "séance, sans jamais altérer les originaux.</p>\n"
                    f'<figure><img class="shot" src="{SHOTS}film-en.webp" alt="Panneau Rendus film de Flipic Lens affichant les vignettes en direct de la photo avec curseurs Intensité, Grain et Halation" width="1440" height="900" loading="lazy" decoding="async"><figcaption>Appuyez sur ⇧F pour comparer les vignettes sur la photo affichée ; le rendu reste actif pendant que vous parcourez toute la série.</figcaption></figure>\n'
                    "<h2>Dix rendus film intégrés + import de LUT 3D .cube personnalisées</h2>\n"
                    "<ul>\n"
                    "<li><strong>Rendus gratuits inclus :</strong> Portrait chaud et N&amp;B classique sont entièrement gratuits, avec curseurs d’Intensité, de Grain et de Halation.</li>\n"
                    "<li><strong>Pro débloque les 10 rendus + l’import <code>.cube</code> :</strong> ajoute Chaleur quotidienne, Diapo riche, Menthe fraîche, Couleur fine, Nuit cinéma, Gris feutré, N&amp;B doux et N&amp;B grain fort, plus l’import de vos LUT 3D <code>.cube</code> (tables 17, 33, 64 et 65 points prises en charge ; rééchantillonnage propre au-delà de 64). Tout est débloqué pendant l’essai de 7 jours.</li>\n"
                    "</ul>\n"
                    "<h2>Aperçu en direct sur la série et export par lot</h2>\n"
                    "<ol>\n"
                    "<li>Appuyez sur <kbd>⇧F</kbd> dans la visionneuse, choisissez une vignette ou importez votre fichier <code>.cube</code>, puis ajustez Intensité, Grain et Halation.</li>\n"
                    "<li>Parcourez le dossier avec <kbd>←</kbd> <kbd>→</kbd> tout en gardant le rendu actif. Maintenez <kbd>\\</kbd> pour voir l’original à tout moment, appuyez sur <kbd>G</kbd> pour activer/désactiver, et sur <kbd>,</kbd> / <kbd>.</kbd> pour passer d’un rendu à l’autre.</li>\n"
                    '<li>Cliquez sur Enregistrer une copie… pour une photo (EXIF, légendes et GPS restent préservés), ou appliquez n’importe quel rendu ou LUT <code>.cube</code> importée à tout un dossier via Exporter sous (<kbd>⌘S</kbd>), Conversion par lot (<kbd>⇧⌘C</kbd>) ou les <a href="/fr/pro/">préréglages d’export Pro (⌥⌘1–⌥⌘9)</a>.</li>\n'
                    "</ol>\n"
                    '<p>Vous pouvez même combiner un rendu film ou une LUT avec un <a href="/fr/guides/exif-photo-frame-mac/">cadre photo EXIF (⇧B)</a> et un filigrane en une seule passe d’export.</p>'
                ),
                "howto": [
                    "Ouvrez votre dossier photo dans Flipic Lens et appuyez sur ⇧F pour ouvrir le panneau Rendus film",
                    "Choisissez un rendu intégré ou importez un fichier LUT 3D .cube en 17/33/64/65 points",
                    "Réglez Intensité, Grain et Halation et parcourez la série avec ← → (maintenez \\ pour comparer à l’original)",
                    "Cliquez sur Enregistrer une copie… pour une vue, ou appliquez le rendu/LUT à tout un dossier dans Conversion par lot (⇧⌘C) ou les préréglages d’export",
                ],
                "faq": [
                    (
                        "Quelles tailles de LUT 3D .cube sont compatibles, et les originaux sont-ils modifiés ?",
                        "Les fichiers .cube 3D standard (17, 33, 64 et 65 points) fonctionnent directement ; les grilles supérieures à 64 sont rééchantillonnées automatiquement. L’aperçu est 100 % non destructif et ne modifie jamais vos JPEG ou RAW d’origine.",
                    ),
                    (
                        "Les vidéos, GIF animés et photos HDR sont-ils affectés ?",
                        "Non. Flipic Lens ignore automatiquement les vidéos, images animées et photos HDR pour éviter toute dérive ou écrêtage colorimétrique.",
                    ),
                    (
                        "Quels rendus film sont gratuits et lesquels demandent Pro ?",
                        "Portrait chaud et N&B classique sont gratuits pour toujours. Les huit autres rendus et l’import de LUT 3D .cube personnalisées font partie de Pro ($12.99 en achat unique, avec 7 jours d’essai complet inclus).",
                    ),
                ],
            },
            # 24. fix-wrong-image-extension-mac
            {
                "path": "/fr/guides/fix-wrong-image-extension-mac/",
                "short": "Réparer les faux JPG dans le Finder",
                "title": "Vignettes JPG absentes sur Mac : corriger les extensions",
                "title_suffix": False,
                "desc": (
                    "Des outils IA ou sites enregistrent des PNG/WebP en .jpg, bloquant les vignettes du Finder et "
                    "Photoshop. Détectez et réparez tout gratuitement sur Mac."
                ),
                "summary": "Détecter et réparer les PNG/WebP enregistrés en .jpg pour rétablir les vignettes Finder",
                "published": UPDATED,
                "updated": UPDATED,
                "body": (
                    "<p>Les images téléchargées depuis des générateurs IA ou certains sites web portent souvent "
                    "l’extension <code>.jpg</code> alors que le fichier contient en réalité du <code>PNG</code> ou du "
                    "<code>WebP</code>. Dans le Finder macOS, ces fichiers refusent d’afficher leur vignette — ne "
                    "montrant qu’une icône de document JPG générique — et Photoshop échoue à les ouvrir avec l’erreur « un "
                    "type de marqueur JPEG inconnu ou non valide a été trouvé ».</p>\n"
                    "<h2>Pourquoi le Finder macOS échoue à générer ces vignettes</h2>\n"
                    "<p>Le service de vignettes du Finder (<code>QLThumbnailGenerator</code>) choisit son décodeur "
                    "d’abord selon l’extension. Quand un fichier nommé <code>.jpg</code> commence par les octets "
                    "magiques PNG (<code>89 50 4E 47</code>) ou WebP (<code>RIFF…WEBP</code>), macOS échoue avec "
                    "<code>QLThumbnailErrorDomain error 0</code> et se replie sur l’icône JPG générique de l’application "
                    "par défaut.</p>\n"
                    "<h2>Réparer une photo ou tout un dossier gratuitement dans Flipic Lens</h2>\n"
                    '<p>Depuis la version 1.0.63, <a href="/fr/">Flipic Lens</a> intègre gratuitement la détection et la '
                    "réparation par lot des extensions erronées. Il n’inspecte que les 32 premiers octets d’en-tête "
                    "(analysant des centaines de fichiers en quelques millisecondes tout en ignorant les RAW d’appareil et vidéos) :</p>\n"
                    "<ol>\n"
                    "<li><strong>Corriger à la volée pendant la lecture :</strong> double-cliquez sur n’importe quel faux <code>.jpg</code>. Flipic Lens affiche normalement l’image et montre un bandeau discret en haut (ainsi qu’une carte dans Infos photo <kbd>I</kbd> et le menu contextuel). Cliquez sur <strong>Renommer en .png</strong> pour une correction instantanée sans perte.</li>\n"
                    "<li><strong>Réparer tout un dossier par lot :</strong> cliquez sur <strong>Réparer le dossier…</strong> dans le bandeau ou ouvrez <strong>Outils › Réparer les extensions erronées…</strong> (également disponible dans l’Atelier Pro) pour lister chaque PNG, JPEG, WebP, GIF, HEIC, AVIF ou TIFF mal nommé.</li>\n"
                    "<li><strong>Renommage sans perte ou véritable JPEG au choix :</strong>\n"
                    "<ul>\n"
                    "<li><strong>Renommer avec la vraie extension (recommandé, sans perte) :</strong> ne modifie que l’extension (<code>.jpg → .png</code>) sans aucune recompression, avec gestion sûre des doublons et synchronisation des fichiers annexes <code>.xmp</code> / <code>.MOV</code>. Les vignettes du Finder apparaissent aussitôt.</li>\n"
                    "<li><strong>Convertir en vrai JPEG (garder le nom <code>.jpg</code>) :</strong> réencode en JPEG standard (qualité 92 %, en aplatissant automatiquement les PNG transparents sur fond blanc) tout en conservant EXIF et tags Finder.</li>\n"
                    "</ul></li>\n"
                    "</ol>\n"
                    '<p>Besoin aussi de convertir de vrais dossiers HEIC en JPG ? Consultez <a href="/fr/guides/batch-convert-heic-to-jpg-mac/">comment convertir des fichiers HEIC en JPG par lot sur Mac</a>.</p>'
                ),
                "howto": [
                    "Ouvrez dans Flipic Lens sur Mac un dossier dont les vignettes JPG ne s’affichent pas",
                    "Cliquez sur Renommer en .png dans le bandeau supérieur pour un fichier isolé, ou sur Outils › Réparer les extensions erronées… pour tout le dossier",
                    "Choisissez Renommer avec la vraie extension (sans perte) ou Convertir en vrai JPEG (conserver .jpg)",
                    "Cliquez sur Réparer la sélection : le Finder macOS affiche immédiatement les vignettes de chaque photo corrigée",
                ],
                "faq": [
                    (
                        "Pourquoi ces fichiers JPG cassés affichent-ils l’icône de ma visionneuse au lieu d’un aperçu ?",
                        "Dès que macOS QuickLook ne parvient pas à décoder une vignette, le Finder se replie sur l’icône de document générique de l’application définie par défaut pour .jpg. Corriger l’extension ou convertir en vrai JPEG rétablit l’aperçu immédiatement.",
                    ),
                    (
                        "Renommer .jpg en .png réduit-il la qualité d’image ?",
                        "Pas du tout. Les pixels sont déjà encodés en PNG : le renommage corrige uniquement l’extension sans aucune recompression.",
                    ),
                    (
                        "L’analyse par lot risque-t-elle de toucher à mes fichiers RAW (ARW, CR3, NEF, DNG) ?",
                        "Non. Tous les formats RAW d’appareils photo et les vidéos sont explicitement exclus de la détection d’incohérence.",
                    ),
                    (
                        "La fonction Réparer les extensions erronées est-elle gratuite ?",
                        "Oui, elle est entièrement gratuite dans le cœur open source de Flipic Lens.",
                    ),
                ],
            },
            # 25. view-exif-data-photo-info-mac
            {
                "path": "/fr/guides/view-exif-data-photo-info-mac/",
                "short": "Voir les données EXIF sur Mac",
                "title": "Voir et supprimer les données EXIF / métadonnées sur Mac",
                "title_suffix": False,
                "desc": (
                    "Visionneuse EXIF gratuite hors ligne sur Mac : appareil, objectif, ISO, GPS et IPTC "
                    "avec I, déclenchements avec ⌘I et suppression GPS à l’export."
                ),
                "summary": "Lire les métadonnées EXIF et la carte GPS (I), chercher les déclenchements (⌘I) et retirer le GPS",
                "published": UPDATED,
                "updated": UPDATED,
                "body": (
                    "<p>Vérifier avec quel appareil et quel objectif une photo a été prise, lire sa date de prise de vue "
                    "et sa position GPS, contrôler le nombre de déclenchements ou vous assurer de ne pas divulguer de "
                    "métadonnées sensibles avant de partager en ligne ne devrait pas obliger à envoyer vos originaux de "
                    "40 Mo sur des sites web inconnus.</p>\n"
                    '<p><strong><a href="/fr/">Flipic Lens</a></strong> offre aux utilisateurs Mac une visionneuse EXIF '
                    "rapide, entièrement hors ligne et à deux niveaux : <strong>appuyez sur <kbd>I</kbd> (gratuit)</strong> "
                    "pour un panneau latéral épuré qui se met à jour au fil du dossier, ou <strong>appuyez sur <kbd>⌘I</kbd> "
                    "(Pro)</strong> pour rechercher chaque balise brute, numéro de série et MakerNote — tout s’exécute "
                    "localement sur votre Mac.</p>\n"
                    "<h2>1. Visionneuse EXIF, IPTC et GPS gratuite (touche I)</h2>\n"
                    f'<figure><img class="shot" src="{SHOTS}exif.webp" alt="Panneau d’infos photo de Flipic Lens affichant le modèle d’appareil, l’objectif, la vitesse, l’ouverture, les ISO, la date de prise de vue, la légende IPTC et le profil colorimétrique" width="1440" height="900" loading="lazy" decoding="async"><figcaption>Appuyez sur I pour ancrer les infos photo à côté de l’image sans la masquer ; appuyez sur ⇧I pour basculer entre Essentiel et Tous les champs.</figcaption></figure>\n'
                    "<ul>\n"
                    "<li><strong>Mise à jour en direct pendant la navigation :</strong> gardez le panneau ouvert tout en appuyant sur <kbd>←</kbd> <kbd>→</kbd> pour comparer vitesse, ouverture, ISO, focale, définition, espace colorimétrique et poids de chaque photo du dossier.</li>\n"
                    "<li><strong>Lecture et traduction des légendes IPTC :</strong> titre, description, auteur, copyright et mots-clés s’affichent en haut pour être copiés — avec traduction locale sur macOS 15+.</li>\n"
                    "<li><strong>Carte GPS à la demande :</strong> les photos géolocalisées affichent une petite carte qui ne se charge que lorsque vous cliquez sur <em>Afficher la carte</em>, afin de garder une navigation privée et instantanée (avec correction automatique des coordonnées en Chine continentale).</li>\n"
                    "</ul>\n"
                    "<h2>Finder Lire les informations vs Aperçu vs Flipic Lens</h2>\n"
                    "<table><thead><tr><th>Tâche sur les métadonnées</th><th>Finder / Aperçu</th><th>Flipic Lens Gratuit (I)</th><th>Flipic Lens Pro (⌘I)</th></tr></thead><tbody>\n"
                    "<tr><td>Dimensions, format, taille, date</td><td>Basique</td><td>Complet, en direct</td><td>Complet et interrogeable</td></tr>\n"
                    "<tr><td>Boîtier, objectif, exposition, ISO, profil couleur</td><td>Inspecteur d’Aperçu</td><td>Panneau latéral (⇧I pour Tout)</td><td>6 catégories + recherche brute</td></tr>\n"
                    "<tr><td>Légende IPTC, mots-clés et traduction</td><td>Sans traduction</td><td>Copie + traduction locale</td><td>Vue complète + copie</td></tr>\n"
                    "<tr><td>Déclenchements et numéros de série boîtier/objectif</td><td>Souvent masqués</td><td>—</td><td>Recherche MakerNotes + épinglage</td></tr>\n"
                    "<tr><td>Retirer GPS / numéros de série à l’export</td><td>Étapes supplémentaires</td><td>Cases à cocher (⌘S)</td><td>Inclus</td></tr>\n"
                    "<tr><td>Preuve d’auteur hors ligne (PDF / PNG)</td><td>Non pris en charge</td><td>—</td><td>Vues adjacentes + empreinte SHA-256</td></tr>\n"
                    "</tbody></table>\n"
                    "<h2>2. Rechercher déclenchements et numéros de série hors ligne (⌘I, Pro)</h2>\n"
                    f'<figure><img class="shot" src="{SHOTS}pro-exif-en.webp" alt="Inspecteur EXIF Pro de Flipic Lens affichant le numéro de série du boîtier NIKON Z 8, 42 857 déclenchements et le numéro de série de l’objectif épinglés au panneau latéral" width="1680" height="1338" loading="lazy" decoding="async"><figcaption>Appuyez sur ⌘I pour rechercher n’importe quel champ ou tag EXIF brut (shutter, serial, AF, ISO) et cliquez sur l’épingle pour garder les infos matérielles visibles dans votre panneau quotidien.</figcaption></figure>\n'
                    '<p>Vous photographiez avec deux boîtiers identiques ou achetez un objectif d’occasion ? Ouvrez '
                    "l’<strong>Inspecteur EXIF Pro (<kbd>⌘I</kbd>)</strong> pour fouiller directement les MakerNotes et "
                    "épingler les champs comme le numéro de série du boîtier, celui de l’objectif et le compteur de "
                    'déclenchements dans votre panneau habituel. Consultez aussi notre <a href="/fr/guides/check-shutter-count-serial-copyright-proof-mac/">guide sur le nombre de déclenchements et la preuve de paternité</a>.</p>\n'
                    f'<figure><img class="shot" src="{SHOTS}copyright-proof-en.webp" alt="Générateur de preuve d’auteur et de métadonnées de Flipic Lens avec modes Complet et Masqué, photos adjacentes et empreinte SHA-256" width="1920" height="1458" loading="lazy" decoding="async"><figcaption>Générez une preuve d’auteur et de métadonnées hors ligne en PDF ou PNG directement depuis ⌘I — avec modes de confidentialité Complet (recours) et Masqué (public).</figcaption></figure>\n'
                    "<h2>3. Transformer les EXIF en bordure photo — ou les retirer avant partage</h2>\n"
                    f'<figure><img class="shot" src="{SHOTS}exif-frame-en.webp" alt="Cadre photo EXIF de Flipic Lens sur une image de Santorin affichant boîtier, objectif, focale, ouverture, vitesse et ISO sur la bordure inférieure" width="1440" height="900" loading="lazy" decoding="async"><figcaption>Appuyez sur ⇧B pour encadrer n’importe quelle photo avec les infos boîtier, objectif et exposition pour vos portfolios et réseaux — entièrement gratuit.</figcaption></figure>\n'
                    "<ul>\n"
                    '<li><strong>Cadres photo EXIF gratuits (<kbd>⇧B</kbd>) :</strong> composez automatiquement boîtier, objectif, focale, ouverture, vitesse et ISO sur une bordure blanche, noire ou floutée. Voir aussi <a href="/fr/guides/exif-photo-frame-mac/">comment ajouter un cadre photo EXIF sur Mac</a>.</li>\n'
                    "<li><strong>Retirer le GPS et les numéros de série avant publication (gratuit) :</strong> depuis Exporter (<kbd>⌘S</kbd>) ou Conversion par lot (<kbd>⇧⌘C</kbd>), supprimez séparément la position GPS ou les numéros de série boîtier/objectif tout en conservant le reste des infos de prise de vue.</li>\n"
                    "</ul>"
                ),
                "howto": [
                    "Ouvrez n’importe quel JPEG, HEIC, PNG, WebP ou fichier RAW d’appareil photo dans Flipic Lens",
                    "Appuyez sur I pour consulter boîtier, objectif, exposition, légende IPTC et carte GPS ; appuyez sur ⇧I pour basculer entre Essentiel et Tous les champs",
                    "Appuyez sur ⌘I (Pro / essai de 7 jours) pour rechercher le nombre de déclenchements, les numéros de série et les MakerNotes, épingler des champs ou exporter une preuve d’auteur PDF",
                    "Appuyez sur ⌘S et cochez Retirer le GPS ou Retirer les numéros de série lors du partage public de vos copies",
                ],
                "faq": [
                    (
                        "La consultation des données EXIF est-elle gratuite dans Flipic Lens ?",
                        "Oui. Le panneau Infos photo ancré (I / ⇧I), la lecture et la traduction IPTC, la carte GPS à la demande, les cadres photo EXIF (⇧B) et le retrait du GPS ou des numéros de série à l’export sont entièrement gratuits. L’Inspecteur EXIF Pro interrogeable ⌘I (déclenchements, numéros de série, épinglage) et le PDF de preuve d’auteur hors ligne sont inclus dans l’essai de 7 jours et l’option Pro.",
                    ),
                    (
                        "Flipic Lens envoie-t-il mes photos sur un serveur pour lire les EXIF ?",
                        "Jamais. Tous les calculs EXIF, IPTC, MakerNotes et SHA-256 s’exécutent à 100 % en local sur votre Mac. La carte optionnelle ne se charge qu’après un clic sur Afficher la carte.",
                    ),
                    (
                        "Pourquoi certaines images n’ont-elles pas de nombre de déclenchements ou de numéro de série ?",
                        "Seuls les originaux d’appareil non nettoyés (JPG ou RAW) conservent les MakerNotes constructeur contenant les déclenchements et les numéros de série. Les réseaux sociaux et messageries suppriment généralement ces balises à l’envoi.",
                    ),
                ],
            },
            # 26. combine-photos-side-by-side-vertical-mac
            {
                "path": "/fr/guides/combine-photos-side-by-side-vertical-mac/",
                "short": "Combiner photos côte à côte et bandes",
                "title": "Combiner des photos côte à côte, en bande ou grille sur Mac",
                "title_suffix": False,
                "desc": (
                    "Assemblez des photos côte à côte, en bande verticale ou en grille 2×2/9 gratuitement et hors ligne "
                    "sur Mac avec Studio Collage de Flipic Lens."
                ),
                "summary": "Côte à côte, bandes verticales, grilles 2×2 et export pleine définition",
                "published": UPDATED,
                "updated": UPDATED,
                "body": (
                    "<p>Placer deux photos côte à côte pour un avant/après, assembler plusieurs paysages en bande verticale "
                    "ou composer une grille de 4 images ne devrait pas obliger à envoyer vos fichiers privés sur des sites "
                    "web truffés de publicités ni à ouvrir Photoshop.</p>\n"
                    '<p><strong><a href="/fr/">Flipic Lens</a></strong> intègre <strong>Studio Collage</strong> '
                    "(Outils › Studio Collage) : les grilles standard et l’assemblage en bande longue horizontale ou "
                    "verticale sont entièrement gratuits et générés localement en qualité d’impression.</p>\n"
                    '<div class="collage-samples">'
                    f'<figure><img class="shot" src="{SHOTS}collage-sample-editorial.webp" alt="Fond papier chaud avec 1 portrait principal et 3 vignettes de détail équilibrées" width="1600" height="1200" loading="lazy" decoding="async"><figcaption>Papier chaud · 1 photo principale + 3 détails (Canevas libre)</figcaption></figure>'
                    f'<figure><img class="shot" src="{SHOTS}collage-sample-grid.webp" alt="Fond lin avec une grille photo 2×2 uniforme et de fines bordures sombres" width="1600" height="1200" loading="lazy" decoding="async"><figcaption>Lin · Grille 2×2 avec fines bordures</figcaption></figure>'
                    f'<figure><img class="shot" src="{SHOTS}collage-sample-strip.webp" alt="Triptyque horizontal sur fond noir mat façon chambre noire avec fins filets blancs" width="1600" height="920" loading="lazy" decoding="async"><figcaption>Chambre noire · Bande horizontale 3 vues (Gratuit)</figcaption></figure>'
                    "</div>\n"
                    "<h2>Trois façons de combiner des photos hors ligne sur Mac</h2>\n"
                    "<table><thead><tr><th>Objectif de mise en page</th><th>Mode</th><th>Réglages</th><th>Gratuit / Pro</th></tr></thead><tbody>\n"
                    "<tr><td>Côte à côte / triptyque horizontal</td><td>Bande longue (Horizontale)</td><td>Marges, espacement en pixels, filets et arrondis</td><td>Gratuit</td></tr>\n"
                    "<tr><td>Bande verticale / récit à faire défiler</td><td>Bande longue (Verticale)</td><td>Alignement auto de la largeur, export pleine définition</td><td>Gratuit</td></tr>\n"
                    "<tr><td>Grille 2×2 / 9 vues ou page d’album</td><td>Grilles standard / Canevas libre</td><td>Textures papier, 1 photo principale + 3 détails, sous-grilles 2×2</td><td>Grilles gratuites · Canevas libre Pro</td></tr>\n"
                    "</tbody></table>\n"
                    f'<figure><img class="shot" src="{SHOTS}collage-studio-en.webp" alt="Interface de Studio Collage dans Flipic Lens avec fond papier, groupe 2×2 modifiable et réglages d’espacement, bordures et arrondis" width="1600" height="1018" loading="lazy" decoding="async"><figcaption>Tout s’affiche en direct dans Outils › Studio Collage ; vos compositions ouvertes s’enregistrent automatiquement en local dans Collages récents.</figcaption></figure>\n'
                    "<h2>Comment combiner des photos en 3 étapes</h2>\n"
                    "<ol>\n"
                    "<li>Sélectionnez les photos à assembler dans la visionneuse ou l’Atelier de Flipic Lens (maintenez <kbd>⌘</kbd> ou appuyez sur <kbd>⌘A</kbd>).</li>\n"
                    "<li>Choisissez <strong>Outils › Studio Collage</strong>.</li>\n"
                    "<li>Sélectionnez <strong>Bande longue</strong> pour un montage vertical ou horizontal, <strong>Grilles standard</strong> pour une grille de 4 ou 9 photos, ou <strong>Canevas libre</strong> (Pro / essai de 7 jours) pour combiner des sous-grilles sur papier ou fond personnalisé, puis exportez en JPG net ou en PNG transparent.</li>\n"
                    "</ol>\n"
                    '<p>Découvrez toutes les options dans notre <a href="/fr/guides/mac-photo-collage-maker-grid-freeform/">guide Studio Collage sur Mac</a>, '
                    'ou imprimez vos planches-contacts avec <a href="/fr/guides/print-multiple-photos-one-page-contact-sheet-mac/">Impression par lot et planches PDF (⌘P)</a>.</p>'
                ),
                "howto": [
                    "Sélectionnez deux photos ou plus dans Flipic Lens",
                    "Ouvrez Outils › Studio Collage et choisissez Bande longue, Grilles standard ou Canevas libre",
                    "Ajustez l’espacement, les bordures et les arrondis, puis exportez en JPG ou PNG pleine définition",
                ],
                "faq": [
                    (
                        "Assembler des photos en bande longue ou en grille est-il gratuit sur Mac ?",
                        "Oui. Les grilles standard et les bandes longues horizontales ou verticales dans Flipic Lens sont entièrement gratuites, sans filigrane ni limite de définition.",
                    ),
                    (
                        "Studio Collage envoie-t-il mes photos sur un serveur ?",
                        "Non. Toute la mise en page et l’exportation s’exécutent à 100 % en local sur votre Mac.",
                    ),
                ],
            },
            # 27. batch-resize-compress-images-mac
            {
                "path": "/fr/guides/batch-resize-compress-images-mac/",
                "short": "Redimensionner et compresser par lot",
                "title": "Redimensionner et compresser des images par lot sur Mac",
                "title_suffix": False,
                "desc": (
                    "Redimensionnez par grand côté, ciblez un poids max (Mo), convertissez HEIC/PNG/JPG en sRGB, "
                    "ajoutez un filigrane et retirez le GPS hors ligne (⇧⌘C)."
                ),
                "summary": "Grand côté, poids max en Mo, sRGB, filigranes et suppression GPS",
                "published": UPDATED,
                "updated": UPDATED,
                "body": (
                    "<p>Formulaires web limités à 1–2 Mo, clients demandant des copies sRGB de 1600 px ou lots à filigraner "
                    "et nettoyer du GPS avant publication : traiter chaque image une par une dans Aperçu fait perdre un "
                    "temps précieux, et les compresseurs en ligne obligent à envoyer vos fichiers privés.</p>\n"
                    '<p>Appuyez sur <kbd>⇧⌘C</kbd> dans <strong><a href="/fr/">Flipic Lens</a></strong> pour ouvrir la '
                    "boîte de dialogue gratuite et hors ligne <strong>Conversion et redimensionnement par lot</strong>, "
                    "afin de traiter tout un dossier sans jamais toucher à vos originaux.</p>\n"
                    f'<figure><img class="shot" src="{SHOTS}convert.webp" alt="Boîte de dialogue Conversion par lot de Flipic Lens affichant le choix du format, le curseur de qualité et le dossier de destination" width="1440" height="900" loading="lazy" decoding="async"><figcaption>⇧⌘C écrit les copies redimensionnées et converties dans un dossier séparé avec progression en direct et prise en charge d’Annuler/Échap.</figcaption></figure>\n'
                    "<h2>Ce qu’une seule passe hors ligne permet de faire (Gratuit)</h2>\n"
                    "<ul>\n"
                    "<li><strong>Redimensionner par grand côté :</strong> limitez la largeur ou la hauteur à 1080, 1600, 2048 px ou toute valeur personnalisée.</li>\n"
                    "<li><strong>Cibler un poids maximal (Mo) :</strong> maintenez automatiquement chaque photo exportée sous un seuil en Mo précis.</li>\n"
                    "<li><strong>Convertir les formats et en sRGB :</strong> convertissez entre JPEG, PNG et HEIC avec conversion sRGB en option pour des couleurs web fidèles.</li>\n"
                    "<li><strong>Protection de la vie privée :</strong> retirez séparément les coordonnées GPS et les numéros de série boîtier/objectif tout en gardant les données d’exposition.</li>\n"
                    "<li><strong>Filigranes et cadres EXIF :</strong> appliquez des filigranes texte ou logo enregistrés (avec numérotation <code>{index}</code>) ou des cadres EXIF épurés sur tout le lot.</li>\n"
                    "</ul>\n"
                    f'<figure><img class="shot" src="{SHOTS}wm-editor-en.webp" alt="Éditeur de filigrane de Flipic Lens montrant un aperçu en mosaïque avec curseurs d’angle et d’opacité" width="1440" height="900" loading="lazy" decoding="async"><figcaption>Appliquez des filigranes texte ou logo réutilisables sur n’importe quel lot sans altérer les originaux.</figcaption></figure>\n'
                    '<p>Vous convertissez uniquement des photos iPhone ? Consultez <a href="/fr/guides/batch-convert-heic-to-jpg-mac/">4 façons de convertir HEIC en JPG par lot sur Mac</a>, '
                    'ou ajoutez vos paramètres de prise de vue avec les <a href="/fr/guides/exif-photo-frame-mac/">Cadres photo EXIF (⇧B)</a>.</p>'
                ),
                "howto": [
                    "Ouvrez votre dossier dans Flipic Lens (ou sélectionnez un sous-ensemble d’images)",
                    "Appuyez sur ⇧⌘C pour ouvrir Conversion par lot, choisissez JPEG/PNG/HEIC, la taille du grand côté en pixels ou le poids max en Mo",
                    "Activez en option sRGB, la suppression du GPS/numéro de série ou un filigrane, choisissez un dossier de destination et lancez",
                ],
                "faq": [
                    (
                        "Le redimensionnement par lot écrase-t-il mes photos d’origine ?",
                        "Jamais. Flipic Lens enregistre toujours les résultats dans un dossier ou sous-dossier distinct, n’écrase jamais un original portant le même nom et permet d’annuler en cours de route avec Annuler/Échap.",
                    ),
                    (
                        "Puis-je compresser mes photos pour qu’elles restent sous 1,5 Mo ou 2 Mo chacune ?",
                        "Oui. Exporter (⌘S) comme Conversion par lot (⇧⌘C) permettent de définir un poids maximal cible en Mo.",
                    ),
                ],
            },
            # 28. copy-text-from-image-mac-offline
            {
                "path": "/fr/guides/copy-text-from-image-mac-offline/",
                "short": "Copier du texte d’une image hors ligne",
                "title": "Copier le texte d’une image sur Mac hors ligne (OCR gratuit)",
                "title_suffix": False,
                "desc": (
                    "Copiez le texte de vos captures, documents et photos sur Mac sans envoi en ligne. "
                    "OCR gratuit instantané dans Flipic Lens et modèle tableaux de 13 Mo."
                ),
                "summary": "OCR hors ligne instantané à l’ouverture, tableaux Excel et zéro envoi cloud",
                "published": UPDATED,
                "updated": UPDATED,
                "body": (
                    "<p>Récupérer du texte sur une capture d’écran, un reçu, une affiche ou un tableau imprimé ne devrait "
                    "pas obliger à envoyer des documents sensibles sur un site d’OCR en ligne. "
                    '<strong><a href="/fr/">Flipic Lens</a></strong> lance la reconnaissance de texte hors ligne dès '
                    "l’ouverture d’une image — gratuitement et sans aucune attente.</p>\n"
                    f'<figure><img class="shot" src="{SHOTS}browse-01.webp" alt="Visionneuse Flipic Lens prête pour la sélection instantanée de texte hors ligne lors de la navigation dans un dossier" width="1440" height="900" loading="lazy" decoding="async"><figcaption>Ouvrez n’importe quelle photo ou capture et sélectionnez le texte à la souris immédiatement, ou faites clic droit › Copier tout le texte de l’image.</figcaption></figure>\n'
                    "<h2>Pourquoi l’OCR de Flipic Lens est si fluide</h2>\n"
                    "<ul>\n"
                    "<li><strong>Instantané à l’ouverture + pré-analyse des voisines :</strong> pendant que vous parcourez un dossier aux flèches, les photos précédente et suivante sont déjà reconnues en arrière-plan.</li>\n"
                    "<li><strong>Modèle local de précision de ~13 Mo en option :</strong> téléchargez-le une fois dans <em>Réglages › Affichage › Texte</em> (PP-OCRv6 Small, Apache-2.0) pour un texte nettement plus propre sur les captures, documents et reçus — et <strong>collez vos tableaux directement dans Excel ou Numbers avec des cellules intactes</strong>.</li>\n"
                    "<li><strong>100 % privé et hors ligne :</strong> vos contrats, pièces d’identité et captures de code ne quittent jamais votre Mac.</li>\n"
                    "<li><strong>Rechercher par texte dans tout un dossier (Pro) :</strong> appuyez sur <kbd>⌘F</kbd> et tapez des mots comme « facture » ou « WiFi » pour filtrer chaque photo contenant ce texte.</li>\n"
                    "</ul>\n"
                    f'<figure><img class="shot" src="{SHOTS}pro-text-en.webp" alt="Recherche de texte de Flipic Lens filtrant un dossier sur le mot facture" width="1440" height="900" loading="lazy" decoding="async"><figcaption>Copier le texte dans n’importe quelle photo ouverte est gratuit ; Pro ajoute la recherche de texte dans tout le dossier avec ⌘F.</figcaption></figure>\n'
                    '<p>Vous voulez plutôt lire les légendes intégrées aux métadonnées ? Consultez '
                    '<a href="/fr/guides/read-iptc-caption-mac/">Comment lire les légendes IPTC sur Mac</a>.</p>'
                ),
                "howto": [
                    "Ouvrez une capture d’écran, une photo de document ou n’importe quelle image dans Flipic Lens",
                    "Sélectionnez le texte directement sur l’image à la souris ou faites clic droit › Copier tout le texte de l’image",
                    "Option : téléchargez le modèle local d’environ 13 Mo dans Réglages › Affichage › Texte pour une meilleure précision et le collage de tableaux dans un tableur",
                ],
                "faq": [
                    (
                        "Copier le texte d’une image est-il gratuit et hors ligne dans Flipic Lens ?",
                        "Oui. La reconnaissance de texte intégrée et le modèle haute précision optionnel d’environ 13 Mo s’exécutent tous deux intégralement hors ligne sur votre Mac et gratuitement — rien n’est jamais envoyé.",
                    ),
                    (
                        "Puis-je coller les tableaux reconnus directement dans Excel ou Numbers ?",
                        "Oui. Après avoir téléchargé le modèle optionnel d’environ 13 Mo dans Réglages › Affichage › Texte, les tableaux copiés conservent leurs lignes et colonnes une fois collés dans Excel ou Numbers.",
                    ),
                ],
            },
            # 29. mac-photo-viewer-like-windows
            {
                "path": "/fr/guides/mac-photo-viewer-like-windows/",
                "short": "Visionneuse photo comme Windows",
                "title": "Visionneuse photo Mac comme Windows (flèches & molette)",
                "title_suffix": False,
                "desc": (
                    "Habitué à Photos Windows ? Double-cliquez pour parcourir le dossier aux flèches, "
                    "zoom molette, 0 à 100 %, infos EXIF (I) et ⌘⌫ vers la Corbeille sur Mac."
                ),
                "summary": "Double-clic, flèches, zoom molette, EXIF et suppression comme sur Windows",
                "published": UPDATED,
                "updated": UPDATED,
                "body": (
                    "<p>Si vous passez d’un PC à macOS, l’une des premières frustrations concerne le visionnage d’images : "
                    "sur Windows, un simple double-clic sur une photo dans un dossier suffit pour enchaîner tout le dossier "
                    "avec les touches fléchées, faire un zoom molette autour du curseur et supprimer les clichés ratés à la volée. "
                    "Vous cherchez une <strong>visionneuse photo Mac comme Windows</strong> qui reproduit ce geste naturel sans "
                    "catalogue ni importation ? Ce guide explique pourquoi les outils intégrés à macOS s’arrêtent trop tôt et "
                    "comment retrouver exactement la boucle « double-clic → flèches → zoom → suppression » avec "
                    '<strong><a href="/fr/">Flipic Lens</a></strong>.</p>\n'
                    "<h2>Pourquoi Aperçu et Coup d’œil ne suffisent pas sur Mac</h2>\n"
                    "<p><strong>Aperçu</strong> est avant tout un éditeur et un lecteur de documents PDF, pas un navigateur de dossier. "
                    "Quand vous double-cliquez sur un seul fichier JPEG ou HEIC, Aperçu n’ouvre que cette image : les "
                    "<strong>flèches photo suivante Mac</strong> ne fonctionnent pas tant que vous n’avez pas tout sélectionné et ouvert "
                    "ensemble dans la même fenêtre (voir notre guide détaillé : "
                    '<a href="/fr/guides/mac-preview-next-image/">comment passer à l’image suivante dans Aperçu sur Mac</a>). '
                    "Même dans ce cas, le raccourci officiel d’Apple affecte les flèches haut/bas à la barre latérale et impose "
                    "<kbd>⌘+</kbd>/<kbd>⌘−</kbd> pour zoomer.</p>\n"
                    "<p><strong>Coup d’œil</strong> (la barre <kbd>Espace</kbd> dans le Finder) est plus proche, mais il reste lié "
                    "à votre sélection active : fermer la fenêtre met fin à la session, le zoom à la molette autour du pointeur "
                    "manque de précision et vous n’avez ni bande de vignettes persistante ni panneau EXIF dédié.</p>\n"
                    "<h2>La boucle style Photos Windows reconstruite avec Flipic Lens</h2>\n"
                    "<p>Flipic Lens est une visionneuse photo Mac gratuite et open source (MIT) qui lit directement le dossier "
                    "du fichier ouvert, sans importer vos photos dans une bibliothèque. Dès l’ouverture d’une image, toute la "
                    "pellicule du dossier apparaît discrètement en bas de la fenêtre et se précharge en arrière-plan.</p>\n"
                    "<ul>\n"
                    "<li><strong>Flèches gauche et droite (<kbd>←</kbd> / <kbd>→</kbd>) :</strong> parcourez instantanément la photo précédente et la suivante dans tout le dossier, dans l’ordre de tri choisi (nom, date de prise de vue ou modification).</li>\n"
                    "<li><strong>Zoom molette et pincement trackpad :</strong> faites tourner la molette de la souris (ou pincez sur le trackpad) pour zoomer directement autour du curseur, comme sous Photos Windows ou Honeyview.</li>\n"
                    "<li><strong>Aperçu 100 % instantané (<kbd>0</kbd>) :</strong> maintenez la touche <kbd>0</kbd> pour afficher la netteté à 100 % exactement sous le pointeur de la souris ; relâchez la touche pour revenir aussitôt à la vue ajustée à la fenêtre.</li>\n"
                    "<li><strong>Infos EXIF à la volée (<kbd>I</kbd>) :</strong> appuyez sur <kbd>I</kbd> pour ouvrir ou masquer le panneau d’informations photo (boîtier, objectif, focale, ouverture, vitesse, ISO, espace colorimétrique et date).</li>\n"
                    "<li><strong>Suppression vers la Corbeille (<kbd>⌘⌫</kbd>) :</strong> écartez un cliché flou ou en double avec <kbd>⌘⌫</kbd>. Le fichier rejoint la Corbeille de macOS (jamais supprimé définitivement d’un coup) et <kbd>⌘Z</kbd> annule la dernière suppression pour le remettre en place.</li>\n"
                    "<li><strong>Étoiles et tri légers (<kbd>1</kbd>–<kbd>5</kbd> et <kbd>P</kbd>) :</strong> si vous voulez retenir vos meilleures images, attribuez une note de 1 à 5 étoiles au clavier. Les notes sont écrites au format standard XMP, lisible directement dans Lightroom.</li>\n"
                    "</ul>\n"
                    "<h2>Étape par étape : configurer Flipic Lens comme visionneuse par défaut</h2>\n"
                    "<p>Pour que chaque double-clic dans le Finder ouvre vos images comme sur Windows, définissez Flipic Lens "
                    "comme application par défaut par type de fichier :</p>\n"
                    "<ol>\n"
                    "<li>Dans le Finder, cliquez une fois sur une photo (par exemple un fichier <code>.jpg</code>).</li>\n"
                    "<li>Appuyez sur <kbd>⌘I</kbd> pour ouvrir la fenêtre <strong>Lire les informations</strong>.</li>\n"
                    "<li>Dépliez la section <strong>Ouvrir avec</strong> et sélectionnez <strong>Flipic Lens</strong> dans la liste déroulante.</li>\n"
                    "<li>Cliquez sur le bouton <strong>Tout modifier</strong>, puis confirmez pour appliquer ce choix à toutes les images du même format.</li>\n"
                    "<li>Répétez l’opération pour les autres formats que vous ouvrez au quotidien : <code>.png</code>, <code>.heic</code>, <code>.webp</code>, <code>.avif</code> ou vos fichiers RAW (<code>.cr3</code>, <code>.arw</code>, <code>.nef</code>, <code>.dng</code>).</li>\n"
                    "</ol>\n"
                    "<h2>Bonnes habitudes pour les anciens utilisateurs Windows</h2>\n"
                    "<p>Une fois Flipic Lens défini par défaut, la majorité des automatismes acquis sous Windows reviennent immédiatement. "
                    "Vous pouvez même parcourir un grand dossier sur un disque externe ou une carte SD sans attendre l’importation "
                    "dans Apple Photos, vérifier la mise au point d’un œil avec <kbd>0</kbd>, consulter l’exposition avec <kbd>I</kbd> "
                    "et nettoyer vos doublons avec <kbd>⌘⌫</kbd> en toute sécurité grâce à <kbd>⌘Z</kbd>.</p>\n"
                    "<p>Si vous utilisiez aussi un utilitaire Windows avancé comme IrfanView pour la conversion rapide et les outils par lot, "
                    'consultez notre comparatif dédié : <a href="/fr/guides/irfanview-for-mac/">alternatives à IrfanView sur Mac</a>. '
                    "Vous y trouverez également la méthode pour convertir et redimensionner vos dossiers hors ligne avec <kbd>⇧⌘C</kbd>.</p>"
                ),
                "howto": [
                    "Sélectionnez une photo dans le Finder, appuyez sur ⌘I, choisissez Flipic Lens dans « Ouvrir avec » puis cliquez sur « Tout modifier »",
                    "Double-cliquez sur n’importe quelle photo pour l’ouvrir et utilisez les flèches ← et → pour parcourir tout le dossier",
                    "Utilisez la molette de la souris ou le pincement pour zoomer autour du curseur, et maintenez 0 pour vérifier la netteté à 100 %",
                    "Appuyez sur I pour afficher les données EXIF et sur ⌘⌫ pour envoyer une photo ratée vers la Corbeille (⌘Z pour annuler)",
                ],
                "faq": [
                    (
                        "Existe-t-il une visionneuse photo Mac gratuite qui fonctionne comme Photos Windows ?",
                        "Oui. Flipic Lens est gratuit et open source (MIT). Il lit directement le dossier de la photo ouverte sans importation, permet de passer aux images voisines avec les flèches et prend en charge le zoom molette autour du pointeur.",
                    ),
                    (
                        "Comment faire fonctionner les flèches pour voir la photo suivante sur Mac ?",
                        "Dans Aperçu, il faut d’abord ouvrir toutes les images dans la même fenêtre. Avec Flipic Lens, il suffit de double-cliquer sur une seule photo du dossier : les touches ← et → parcourent aussitôt tout le dossier.",
                    ),
                    (
                        "Comment zoomer à la molette et supprimer une photo comme sous Windows ?",
                        "Dans Flipic Lens, faites tourner la molette (ou pincez sur le trackpad) pour zoomer vers le curseur, maintenez 0 pour afficher 100 % sous le pointeur, et appuyez sur ⌘⌫ pour déplacer l’image vers la Corbeille. ⌘Z annule la dernière suppression.",
                    ),
                    (
                        "Comment voir les infos EXIF rapidement et définir Flipic Lens par défaut ?",
                        "Appuyez sur la touche I pendant la lecture d’une photo pour afficher ou masquer le panneau EXIF. Pour le définir par défaut, sélectionnez un fichier dans le Finder, appuyez sur ⌘I, choisissez Flipic Lens sous « Ouvrir avec » puis cliquez sur « Tout modifier ».",
                    ),
                ],
            },
        ],
    }
