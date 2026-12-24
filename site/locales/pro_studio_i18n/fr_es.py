"""French (fr) and Spanish (es) Pro showcase blocks (Collage Studio & Pro EXIF)."""

DATA = {
    "fr": {
        "collage": {
            "h": "Canevas libre, formes vectorielles et modèles réutilisables",
            "body": (
                "Les grilles classiques et les bandes longues sont gratuites. Pro débloque le <strong>canevas libre</strong> : "
                "tracez un lasso autour de quelques photos pour les ranger en grille locale 2×2 ou 3×3 sans déplacer le fond ni les autres images, "
                "choisissez un fond papier, un dégradé ou votre propre dossier d’images, et enregistrez vos groupes dans le bac de sorties pour les réutiliser. "
                "Ajoutez des rectangles, ellipses, arches, capsules, étoiles, lignes ou cadres fins évidés : glissez une photo dans n’importe quelle forme fermée pour la masquer, "
                "réglez l’interligne, l’ombre, le contour, le cartouche semi-transparent ou le bandeau EXIF automatique de vos titres, "
                "et exportez des modèles <code>.flipiclayout</code> dont les zones masquées se remplissent dans l’ordre lors du reportage suivant."
            ),
            "cta_href": "/fr/features/#collage",
            "shots": [
                (
                    "collage-poster-shapes.webp",
                    "Outils de formes vectorielles, blocs de texte d’affiche et panneau d’aspect sur le canevas libre",
                    "Formes vectorielles et mise en page d’affiches",
                ),
                (
                    "collage-poster-template.webp",
                    "Modèle .flipiclayout exporté : cadres décoratifs et textes conservés, photos en arche et en cercle converties en emplacements numérotés",
                    "Modèles .flipiclayout réutilisables",
                ),
            ],
        },
        "exif": {
            "h": "EXIF Pro, barre latérale personnalisée et preuve d’auteur hors ligne",
            "body": (
                "Appuyez sur <kbd>I</kbd> à tout moment pour voir gratuitement les réglages de prise de vue. "
                "Si vous travaillez avec deux boîtiers identiques ou avez besoin d’une preuve matérielle, appuyez sur <kbd>⌘I</kbd> dans Pro "
                "pour rechercher parmi plus de 60 champs EXIF et MakerNotes, dont les numéros de série boîtier/objectif et le compteur de déclenchements. "
                "Épinglez ou désépinglez les champs pour personnaliser Essentiels et Tous dans la barre latérale, ou exportez hors ligne une "
                "Attestation de droits et métadonnées en PDF ou PNG avec empreintes matérielles, vues adjacentes non publiées du même boîtier et hachages SHA-256."
            ),
            "cta_href": "/fr/features/#exif",
            "shots": [
                (
                    "pro-exif-en.webp",
                    "Inspecteur EXIF Pro (⌘I) affichant la recherche des numéros de série boîtier/objectif, le nombre de déclenchements et les champs épinglés",
                    "⌘I : numéros de série et déclenchements",
                ),
                (
                    "copyright-proof-en.webp",
                    "Attestation de droits et métadonnées PDF générée localement hors ligne sur Mac",
                    "Preuve d’auteur PDF hors ligne",
                ),
            ],
        },
    },
    "es": {
        "collage": {
            "h": "Lienzo libre, formas vectoriales y plantillas reutilizables",
            "body": (
                "Las cuadrículas estándar y las tiras largas son gratis. Pro desbloquea el <strong>lienzo libre</strong>: "
                "selecciona unas cuantas fotos para ordenarlas en una cuadrícula local de 2×2 o 3×3 sin mover el fondo ni el resto de imágenes, "
                "elige fondos de papel, degradados o tu propia carpeta local y guarda grupos reutilizables en la caja de salidas. "
                "Añade rectángulos, elipses, arcos, cápsulas, estrellas, líneas o marcos finos huecos: arrastra cualquier foto dentro de una forma cerrada para enmascararla, "
                "ajusta interlineado, sombra, contorno, pastillas de fondo y etiquetas EXIF automáticas en tus textos, "
                "y exporta plantillas <code>.flipiclayout</code> cuyos huecos numerados se rellenan en orden en tu siguiente sesión."
            ),
            "cta_href": "/es/features/#collage",
            "shots": [
                (
                    "collage-poster-shapes.webp",
                    "Herramientas de formas vectoriales, bloques de texto para carteles e inspector en vivo en el lienzo libre",
                    "Formas vectoriales y diseño de carteles",
                ),
                (
                    "collage-poster-template.webp",
                    "Plantilla .flipiclayout exportada que conserva marcos decorativos y texto mientras convierte fotos en arco y círculo en huecos numerados",
                    "Plantillas .flipiclayout reutilizables",
                ),
            ],
        },
        "exif": {
            "h": "EXIF Pro, barra lateral a medida y prueba de autoría sin conexión",
            "body": (
                "Pulsa <kbd>I</kbd> cuando quieras para consultar gratis los datos básicos de cámara. "
                "Si trabajas con dos cuerpos del mismo modelo o necesitas demostrar el origen de una toma, pulsa <kbd>⌘I</kbd> en Pro "
                "para buscar entre más de 60 etiquetas EXIF y MakerNotes, incluidos los números de serie de cuerpo/objetivo y el recuento de disparos. "
                "Fija o quita campos para personalizar Esenciales y Todos en la barra lateral, o exporta sin conexión una "
                "Prueba de autoría y metadatos en PDF o PNG con huellas del equipo, tomas adyacentes sin publicar de la misma cámara y hashes SHA-256."
            ),
            "cta_href": "/es/features/#exif",
            "shots": [
                (
                    "pro-exif-en.webp",
                    "Inspector EXIF Pro (⌘I) buscando números de serie de cuerpo/objetivo y disparos con campos fijados en la barra lateral",
                    "⌘I: números de serie y disparos",
                ),
                (
                    "copyright-proof-en.webp",
                    "PDF de Prueba de autoría y metadatos generado en local sin conexión en Mac",
                    "Prueba de autoría en PDF sin conexión",
                ),
            ],
        },
    },
}
