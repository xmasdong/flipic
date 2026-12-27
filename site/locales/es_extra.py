"""Additional Spanish (es) guides, guides hub and changelog for Flipic Lens."""


def get_extra(SIZE: str, UPDATED: str, SHOTS: str, STORE_NAME: str = "") -> dict:
    del STORE_NAME
    return {
        "code": "es",
        "t_patch": {
            "lang_aria": "Seleccionar idioma",
            "guides_hub_path": "/es/guides/",
            "changelog_path": "/es/changelog/",
            "all_guides_link": "Ver las 34 guías →",
        },
        "guides_hub": {
            "title": "Guías de visor de fotos y selección RAW en Mac",
            "desc": (
                "Todas las guías para ver fotos y archivos RAW en Mac: pasar con flechas en Vista Previa, "
                "discos externos exFAT, comparativas de visores y flujos de culling."
            ),
            "h1": "Guías de visor de fotos y selección RAW en Mac",
            "lede": (
                "Recorridos prácticos, comparativas honestas y pruebas reproducibles para navegar carpetas, "
                "revisar archivos RAW, acelerar discos externos y hacer tu selección de fotos en Mac sin catálogo."
            ),
            "categories": [
                (
                    "Navegación rápida, RAW y discos externos",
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
                    "Comparativas y alternativas para Mac",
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
                    "Flujos de selección, inspección y herramientas",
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
            "title": "Notas de versión",
            "desc": (
                "Novedades y mejoras de Flipic Lens para Mac: velocidad en exFAT, exportación selectiva "
                "RAW/JPG, etiquetas de color, deshacer cronológico e insignias RAW."
            ),
            "intro": (
                '<p>Versión actual: <strong>{VERSION}</strong> (aprox. '
                + SIZE
                + '). El historial completo y los instaladores están disponibles en '
                '<a href="https://github.com/xmasdong/flipic/releases">GitHub Releases</a>.</p>'
            ),
            "entries": [
                (
                    "1.0.87",
                    "2026-12-14",
                    [
                        "La cápsula del nombre de archivo en el visor ahora queda centrada arriba por defecto con una insignia nítida RAW / RAW+JPG (muestra extensiones emparejadas como + CR3 o + ARW cuando está activo «Combinar JPG y RAW»: haz clic en la insignia para alternar en el sitio o ajusta su visibilidad en Ajustes › Visualización › Nombre y formato de archivo). Las miniaturas de la tira inferior también muestran insignias compactas RAW / R+J en la esquina.",
                        "Se han desacoplado los botones rápidos superiores (Mesa de trabajo, Estilos de película, Ordenar, Información de foto, Fijar, Compartir) de la barra inferior flotante: ocultar la barra inferior ya no oculta los botones superiores. Las ventanas recién abiertas muestran brevemente la barra superior durante 2,5 segundos y Ajustes › Visualización añade la opción «Mostrar siempre los botones rápidos superiores».",
                        "Se ha añadido un botón simétrico «Visor ↗» en la cabecera de la Mesa de trabajo (y el título dinámico «Cambiar al Visor» en el menú), insignias RAW / R+J en la cuadrícula, la tira de miniaturas y la vista grande de la Mesa de trabajo, una cabecera más limpia en foto individual con el botón «Volver a la cuadrícula» y barra de filtros colapsada automáticamente, además de una preferencia opcional en Ajustes › Ratón y trackpad para hacer doble clic en una foto individual y volver a la vista de cuadrícula.",
                    ],
                ),
                (
                    "1.0.86",
                    "2026-12-13",
                    [
                        "Corregido un fallo que impedía usar los atajos de color en la Mesa de trabajo. Selecciona una foto y pulsa 6 para rojo, 7 para amarillo, 8 para verde o 9 para azul; vuelve a pulsar la misma tecla para quitar ese color.",
                        "Aplica colores a varias fotos a la vez en la Mesa de trabajo o elige un color desde el menú contextual (clic derecho). Los puntos de color aparecen en miniaturas y vistas grandes. Pulsa ⌘Z para deshacer o ⇧⌘Z para rehacer.",
                        "El teclado numérico ya admite las teclas 6–9 para etiquetas de color tanto en la Mesa de trabajo como en el visor. Tus atajos personalizados mantienen la prioridad.",
                    ],
                ),
                (
                    "1.0.85",
                    "2026-12-13",
                    [
                        "«Exportar a carpeta» ahora permite elegir formatos de archivo tanto en el visor como en la Mesa de trabajo. Tras una sesión multicámara, elige «Solo RAW» para marcar Canon CR3, Sony ARW o ambos; la lista muestra solo los formatos presentes en tu selección junto con el número de fotos de cada uno.",
                        "Las exportaciones RAW incluyen por defecto los archivos .xmp asociados con tus valoraciones y etiquetas (puedes desmarcar esta opción). En «Solo JPG» también puedes seleccionar de forma individual otros formatos de imagen fija como HEIC y PNG.",
                        "El nuevo filtro por tipo de archivo en la Mesa de trabajo funciona junto con valoraciones y marcas: por ejemplo, para mostrar solo tus fotos CR3 de cinco estrellas.",
                    ],
                ),
                (
                    "1.0.84",
                    "2026-12-13",
                    [
                        "Corregido: la Mesa de trabajo podía quedarse mucho tiempo en «Cargando» al abrir una carpeta grande en un disco externo con formato exFAT, NTFS o similar. Una carpeta de 50.000 fotos muestra ahora sus imágenes en menos de un segundo en lugar de más de dos minutos.",
                        "Mejorado: la Mesa de trabajo recuerda las valoraciones por estrellas ya leídas, de modo que al volver a abrir una carpeta los contadores de 1 estrella, 2 estrellas y demás aparecen de inmediato en vez de tardar varios minutos. Las fotos revaloradas en Lightroom o Bridge se vuelven a leer automáticamente para no mostrar puntuaciones antiguas.",
                        "Corregido: Ayuda › Exportar diagnóstico no hacía nada cuando la ventana de la Mesa de trabajo estaba en primer plano.",
                    ],
                ),
                (
                    "1.0.83",
                    "2026-12-12",
                    [
                        "Corregido: ⌘Z Deshacer ahora retrocede por tus acciones recientes en orden cronológico en lugar de saltarse cambios de valoración, marca, etiqueta o giro para restaurar una foto borrada antes. Tanto el visor como la Mesa de trabajo admiten ⌘Z Deshacer y ⇧⌘Z Rehacer cronológicos, y el menú Edición indica la acción exacta que se va a deshacer.",
                        "Nuevo: exportar a una carpeta, repartir por valoración en subcarpetas y convertir por lotes muestran ahora una hoja de progreso en vivo con recuento, porcentaje, nombre del archivo en curso y botón Cancelar (o Esc) para detener a mitad.",
                        "Nuevo: añadido el interruptor «Volver a pulsar la misma tecla de estrella borra la valoración» en Ajustes › Visualización › Valoración (activado por defecto para conservar el comportamiento habitual). Desactívalo para que repetir una tecla de estrella mantenga la valoración sin borrarla por error; usa el atajo de 0 estrellas o ⌘Z para quitarla.",
                    ],
                ),
                (
                    "1.0.82",
                    "2026-12-11",
                    [
                        "Mejorado: en carpetas muy grandes (más de 10.000 fotos en disco interno o más de 3.000 en uno externo), la Mesa de trabajo ya no empieza a buscar ojos cerrados, desenfoque y ráfagas nada más abrirse, y ⌘F ya no lanza de inmediato la lectura de texto de todas las fotos. Flipic pregunta primero: puedes analizar solo las fotos filtradas o todas. El análisis corre en segundo plano mientras sigues filtrando, puntuando y navegando, y avisa al concluir.",
                        "Mejorado: la Mesa de trabajo abre carpetas de más de 100.000 fotos mucho más rápido. 170.000 fotos aparecen ahora en unos 2 segundos en lugar de unos 10, sin bloqueos, y los contadores de fotos y marcadas en la lista de proyectos se muestran enseguida.",
                        "Mejorado: volver a abrir en la Mesa de trabajo una carpeta que ya fue analizada es ahora más rápido.",
                    ],
                ),
                (
                    "1.0.81",
                    "2026-12-10",
                    [
                        "Nuevo: filtrar por rango de fechas. «Rango de fechas…» en el menú (⇧D) muestra solo las fotos del periodo que elijas, según fecha de modificación, creación o incorporación, con preajustes para hoy, los últimos 7 días, los últimos 30 días y este año. Los resultados son instantáneos incluso en carpetas con más de 100.000 fotos. El atajo se puede personalizar en Ajustes.",
                    ],
                ),
            ],
        },
        "extra_guides": [
            {
                "path": "/es/guides/mac-preview-next-image/",
                "short": "Pasar a la siguiente foto en Vista Previa",
                "title": "Cómo pasar a la siguiente foto en Mac (Vista Previa y flechas)",
                "title_suffix": False,
                "desc": (
                    "¿Las teclas de flecha no avanzan en Vista Previa de Mac? Usa ⌘A + ⌘↓, "
                    "Vista Rápida (Espacio) o Flipic Lens gratis para recorrer toda la carpeta con un clic."
                ),
                "summary": "Por qué Vista Previa se detiene tras una foto y 3 formas de pasar a la siguiente en Mac y MacBook",
                "published": "2026-11-01",
                "updated": UPDATED,
                "body": (
                    "<p>Al hacer doble clic en una imagen desde el Finder, Vista Previa de macOS abre solo ese archivo, así que pulsar "
                    "las teclas de flecha no hace nada. Para pasar a la siguiente foto en Vista Previa ahora mismo, selecciona primero "
                    "las fotos en el Finder (<kbd>⌘A</kbd>) y pulsa <kbd>⌘↓</kbd>. Si quieres hacer doble clic en una sola foto y "
                    "recorrer toda la carpeta con <kbd>←</kbd> <kbd>→</kbd> como en Windows, usa un visor de carpetas como "
                    '<a href="/es/">Flipic Lens</a>.</p>\n'
                    "<table><thead><tr><th>Método</th><th>Cómo abrir</th><th>Atajo para foto siguiente</th><th>¿Lee toda la carpeta con 1 doble clic?</th></tr></thead><tbody>\n"
                    "<tr><td>Vista Previa (1 archivo)</td><td>Doble clic en una foto</td><td>Ninguno (solo hay 1 archivo abierto)</td><td>No</td></tr>\n"
                    "<tr><td>Vista Previa (varios archivos)</td><td>Finder <kbd>⌘A</kbd> y luego <kbd>⌘↓</kbd></td><td><kbd>→</kbd> / <kbd>↓</kbd> o <kbd>Re Pág / Av Pág</kbd></td><td>Solo los archivos seleccionados</td></tr>\n"
                    "<tr><td>Vista Rápida (Quick Look)</td><td>Seleccionar archivos en Finder y pulsar <kbd>Espacio</kbd></td><td><kbd>←</kbd> <kbd>→</kbd> (o <kbd>↑</kbd> <kbd>↓</kbd> en vista de lista)</td><td>Solo la selección del Finder</td></tr>\n"
                    '<tr><td><a href="/es/">Flipic Lens</a> (gratis)</td><td>Doble clic en cualquier foto</td><td><kbd>←</kbd> <kbd>→</kbd> o deslizar con dos dedos</td><td>Sí, la carpeta entera</td></tr>\n'
                    "</tbody></table>\n"
                    "<h2>1. Cómo ver y pasar a la siguiente foto en Vista Previa de Mac</h2>\n"
                    "<p>Vista Previa solo avanza a la imagen siguiente cuando abres varias fotos dentro de la misma ventana:</p>\n"
                    "<ol>"
                    "<li>Abre la carpeta en el Finder.</li>"
                    "<li>Pulsa <kbd>⌘A</kbd> para seleccionar todas las fotos (o mantén ⌘ al hacer clic en las que quieras).</li>"
                    "<li>Pulsa <kbd>⌘↓</kbd> (o Archivo › Abrir). Todas las fotos seleccionadas se cargarán en una sola ventana de Vista Previa con barra lateral.</li>"
                    "<li>Pulsa <kbd>→</kbd>, <kbd>↓</kbd> o <kbd>Av Pág</kbd> para ir a la foto siguiente, y <kbd>←</kbd>, <kbd>↑</kbd> o <kbd>Re Pág</kbd> para la anterior.</li>"
                    "</ol>\n"
                    "<p>Consejo: si Vista Previa abre cada foto en una ventana distinta en lugar de agruparlas, ve a "
                    "<strong>Vista Previa › Ajustes › Imágenes</strong> y elige <strong>Abrir grupos de archivos en la misma ventana</strong>. "
                    "Aun así, abrir cientos de archivos RAW de cámara juntos resulta lento y obliga a volver al Finder cada vez.</p>\n"
                    "<h2>Por qué las teclas de flecha no pasan a la siguiente foto en Vista Previa de macOS</h2>\n"
                    "<p>Apple concibe Vista Previa como un visor de documentos y herramienta de anotación, no como un explorador de "
                    'carpetas. Según los <a href="https://support.apple.com/guide/preview/cpprvw0003/mac">atajos de teclado de Vista Previa de Apple</a>, '
                    "las flechas arriba y abajo recorren las miniaturas de la barra lateral y <kbd>Av Pág</kbd> avanza a la siguiente "
                    "imagen dentro de esa ventana. Cuando solo hay un archivo abierto, no existe ninguna imagen siguiente en la barra "
                    'lateral a la que puedan pasar las flechas (<a href="https://macmost.com/use-quick-look-instead-of-preview-to-view-files.html">MacMost</a>).</p>\n'
                    "<h2>2. Cómo pasar a la siguiente foto en Mac sin abrir Vista Previa (Vista Rápida)</h2>\n"
                    "<p>Vista Rápida (Quick Look) viene integrada en macOS y evita abrir Vista Previa:</p>\n"
                    "<ol>"
                    "<li>Haz clic en la primera foto en el Finder (o pulsa <kbd>⌘A</kbd> para seleccionar la carpeta).</li>"
                    "<li>Pulsa <kbd>Espacio</kbd> para abrir la ventana de Vista Rápida.</li>"
                    "<li>Pulsa <kbd>←</kbd> <kbd>→</kbd> (o <kbd>↑</kbd> <kbd>↓</kbd> si el Finder está en vista de lista) para pasar a la siguiente foto de esa carpeta.</li>"
                    "<li>Pulsa <kbd>Espacio</kbd> o <kbd>Esc</kbd> para cerrar.</li>"
                    "</ol>\n"
                    '<p>Tal como indica la <a href="https://support.apple.com/guide/mac-help/view-and-edit-files-with-quick-look-mh14119/mac">guía oficial de Vista Rápida de Apple</a>, '
                    "es práctica para echar un vistazo rápido, aunque el zoom usa <kbd>⌘+</kbd> / <kbd>⌘-</kbd> en lugar de la rueda del "
                    "ratón y no ofrece valoraciones, panel EXIF ni tira de miniaturas de toda la carpeta.</p>\n"
                    "<h2>3. Cómo pasar a la siguiente foto en un MacBook (teclas de flecha y trackpad)</h2>\n"
                    "<p>Si buscas la dinámica clásica de Fotos de Windows en un MacBook (doble clic en una foto, flechas para pasar, "
                    f'rueda o pellizco para hacer zoom y borrar descartes), <a href="/es/">Flipic Lens</a> es un visor nativo para Mac '
                    f"gratuito y de código abierto (unos {SIZE}) pensado justo para eso:</p>\n"
                    "<ul>"
                    "<li><strong>Teclas de flecha en Mac o MacBook:</strong> haz doble clic en cualquier foto de una carpeta y pulsa <kbd>→</kbd> para pasar a la siguiente o <kbd>←</kbd> para la anterior, sin necesidad de pulsar <kbd>⌘A</kbd>.</li>"
                    "<li><strong>Gestos del trackpad en MacBook:</strong> desliza a la izquierda con dos dedos para ir a la foto siguiente, a la derecha para la anterior, pellizca para ampliar o haz doble clic para alternar entre ajustar a ventana y 100 %.</li>"
                    "<li><strong>Comprobación rápida de enfoque y descarte:</strong> mantén pulsado <kbd>0</kbd> para ver la nitidez al 100 % justo bajo el puntero, desplázate libremente por la tira inferior de miniaturas y pulsa <kbd>⌘⌫</kbd> para enviar un descarte a la papelera (<kbd>⌘Z</kbd> lo deshace).</li>"
                    "</ul>\n"
                    f'<figure><img class="shot" src="{SHOTS}demo-paging.webp" alt="Flipic Lens pasando 34 archivos RAW de 34 cámaras distintas con las flechas" width="960" height="540" loading="lazy" decoding="async">'
                    "<figcaption>Grabación real en pantalla: pulsando → a través de 34 archivos RAW de 34 cámaras distintas sin importar nada.</figcaption></figure>\n"
                    "<h3>Establecer Flipic Lens como tu visor de fotos predeterminado en Mac</h3>\n"
                    "<p>Abre <strong>Ajustes (<kbd>⌘,</kbd>) › General</strong> y haz clic en <strong>Establecer como visor predeterminado</strong> "
                    "para asociar JPEG, HEIC, PNG, WebP y RAW de cámara de una vez. También puedes hacer Control-clic en una foto del "
                    "Finder, mantener <kbd>⌥</kbd> y elegir <strong>Abrir siempre con › Flipic Lens</strong>. Si activas "
                    "<strong>Esc cierra la ventana</strong> en Ajustes, pulsar <kbd>Esc</kbd> te devuelve al instante al Finder.</p>\n"
                    '<p>¿Vienes de Windows? Consulta <a href="/es/guides/irfanview-for-mac/">alternativas gratuitas a IrfanView para Mac con teclas de flecha</a>.</p>'
                ),
                "howto": [
                    "Haz doble clic en cualquier imagen del Finder para abrirla en Flipic Lens",
                    "Pulsa la flecha derecha (→) o desliza hacia la izquierda con dos dedos en el trackpad del MacBook para ir a la siguiente foto",
                    "Mantén pulsado 0 para ampliar al 100 % bajo el puntero y suelta para volver al encuadre completo",
                    "Pulsa ⌘⌫ para trasladar un descarte a la papelera o Esc para volver al Finder",
                ],
                "faq": [
                    (
                        "¿Cómo paso a la siguiente foto en Vista Previa de Mac?",
                        "Selecciona primero todas las fotos en el Finder con ⌘A, pulsa ⌘↓ para abrirlas en una misma ventana de Vista Previa y luego usa →, ↓ o Av Pág. Vista Previa no puede pasar a la siguiente foto de la carpeta si solo abriste un archivo con doble clic.",
                    ),
                    (
                        "¿Cuál es el atajo de teclado para la imagen siguiente en Vista Previa de macOS?",
                        "Dentro de una ventana de Vista Previa con varias imágenes abiertas, pulsa →, ↓ o Av Pág para la foto siguiente, y ←, ↑ o Re Pág para la anterior. Si solo hay una foto abierta, ninguna de estas teclas avanzará.",
                    ),
                    (
                        "¿Cómo pasar a la siguiente foto en Mac sin seleccionar todos los archivos antes?",
                        "Usa Vista Rápida (selecciona una foto en el Finder, pulsa Espacio y navega con las flechas) o establece un visor de carpetas como Flipic Lens como predeterminado para que un doble clic te permita recorrer toda la carpeta con ← →.",
                    ),
                    (
                        "¿Cómo pasar fotos en un MacBook con el trackpad?",
                        "En el Finder, pulsa Espacio para abrir Vista Rápida y usa las teclas de flecha. En Flipic Lens, haz doble clic en cualquier foto y pulsa → o desliza hacia la izquierda con dos dedos en el trackpad para ver la siguiente foto.",
                    ),
                    (
                        "¿Qué hago si Vista Previa abre cada foto en una ventana nueva?",
                        "Abre Vista Previa › Ajustes › Imágenes y elige «Abrir grupos de archivos en la misma ventana». Después selecciona varias fotos en el Finder y pulsa ⌘↓ para moverte entre ellas con las flechas.",
                    ),
                    (
                        "¿Qué visor de fotos gratuito para Mac admite teclas de flecha con un solo doble clic?",
                        "Flipic Lens es gratuito y de código abierto (MIT): al hacer doble clic en cualquier archivo JPEG, HEIC, PNG o RAW, puedes recorrer toda la carpeta al instante con ← y →.",
                    ),
                ],
            },
            {
                "path": "/es/guides/cull-before-lightroom/",
                "short": "Seleccionar antes de Lightroom",
                "title": "Seleccionar fotos antes de Lightroom: ¿por qué usar otra app?",
                "title_suffix": True,
                "desc": (
                    "¿Ya usas Lightroom Classic? Una primera selección en Flipic Lens evita importar descartes, "
                    "guarda estrellas en XMP y lleva solo las fotos buenas al catálogo."
                ),
                "summary": "Evita importar descartes; puntúa primero en carpeta e importa solo las elegidas",
                "published": "2026-11-08",
                "updated": UPDATED,
                "body": (
                    "<p>Si ya trabajas con Lightroom Classic, puedes importarlo todo y hacer el descarte ahí dentro. Sin embargo, "
                    "importar crea un registro de catálogo para cada foto, incluidas las que vas a borrar. Seleccionar primero en "
                    '<a href="/es/">Flipic Lens</a> te permite abrir la carpeta tal cual está, puntuar y marcar, e importar luego '
                    "únicamente las elegidas. Lightroom Classic también incluye Selección asistida (Assisted Culling), que clasifica "
                    "las fotos por nitidez en ojos y sujeto, ojos abiertos y exposición; es una buena opción si prefieres descartar "
                    "dentro del catálogo. Usa Flipic Lens para la primera pasada cuando no quieras llenar el catálogo de descartes, y "
                    "reserva Lightroom Classic para revelar y archivar.</p>\n"
                    "<table><thead><tr><th></th><th>Lightroom Classic</th><th>Flipic Lens</th></tr></thead><tbody>"
                    "<tr><td>Modelo de precio</td><td>Suscripción</td><td>Gratis; Pro opcional de pago único</td></tr>"
                    "<tr><td>Importación o catálogo</td><td>Requiere importar en un catálogo</td><td>Sin importar, sin catálogo; lee la carpeta</td></tr>"
                    "<tr><td>RAW</td><td>Procesado RAW mediante Camera Raw</td><td>Abre RAW de cámara; 0 amplía al 100 % en el puntero</td></tr>"
                    "<tr><td>Valoraciones por estrellas</td><td>Metadatos de catálogo, escritos en XMP o sidecars</td><td>1 a 5 estrellas en XMP estándar; los RAW usan sidecar .xmp con el mismo nombre</td></tr>"
                    "<tr><td>Comparación lado a lado</td><td>Vista Comparación para dos; Encuesta para más</td><td>C para dos fotos, ⇧C para cuatro, con zoom sincronizado</td></tr>"
                    '<tr><td>Ojos cerrados / borrosas / ráfagas</td><td>Selección asistida puntúa nitidez de sujeto y ojos, ojos abiertos y exposición en Biblioteca y en Importación (<a href="https://www.adobe.com/learn/lightroom-cc/web/ai-assisted-culling-lightroom">Adobe</a>)</td><td>Sí: el Modo limpieza agrupa ráfagas, duplicados, ojos cerrados y fotos borrosas en tu Mac</td></tr>'
                    "<tr><td>Plataforma</td><td>macOS y Windows</td><td>macOS 12 o posterior</td></tr>"
                    "<tr><td>Código abierto</td><td>No</td><td>Sí, MIT</td></tr>"
                    "</tbody></table>\n"
                    "<h2>Dónde destaca Lightroom Classic</h2>\n"
                    "<ul>"
                    "<li><strong>Edición y revelado RAW.</strong> Controles de revelado, ajustes locales, ajustes preestablecidos, máscaras y el resto de herramientas de edición.</li>"
                    "<li><strong>El catálogo.</strong> Colecciones, palabras clave, colecciones inteligentes, historial y búsqueda a largo plazo en toda tu biblioteca.</li>"
                    "<li><strong>Salida y entrega.</strong> Impresión, libros, presentaciones, galerías web y preajustes de exportación.</li>"
                    "</ul>\n"
                    "<p><strong>Comparación y encuesta.</strong> Vista Comparación para dos fotografías y vista Encuesta para revisar un conjunto más amplio.</p>\n"
                    "<h2>Dónde encaja Flipic Lens antes de Lightroom</h2>\n"
                    "<ul>"
                    "<li><strong>Sin importar los descartes.</strong> Abre la carpeta y navega con las teclas de flecha; no queda ningún registro en el catálogo que limpiar después.</li>"
                    "<li><strong>Enfoque y comparación inmediata.</strong> Mantén <kbd>0</kbd> para ampliar al 100 % bajo el puntero; pulsa <kbd>C</kbd> o <kbd>⇧C</kbd> para comparar dos o cuatro fotos con zoom y desplazamiento sincronizados.</li>"
                    "<li><strong>Valoraciones que Lightroom lee directamente.</strong> Las 1 a 5 estrellas usan XMP estándar, con archivo sidecar <code>.xmp</code> homónimo para RAW propietarios. Lightroom Classic lee esos metadatos y sidecars al importar.</li>"
                    "</ul>\n"
                    "<p><strong>Modo limpieza y velocidad en discos grandes.</strong> Agrupación gratuita en local de ráfagas, duplicados, "
                    "ojos cerrados y desenfoque (en carpetas muy grandes pregunta antes de analizar para que puedas revisar solo el "
                    "subconjunto filtrado); abre carpetas exFAT de 50.000 fotos en menos de un segundo y de 170.000 fotos en la Mesa de "
                    "trabajo en ~2 s.<br>"
                    "<strong>Pro si necesitas una cuadrícula por proyecto.</strong> La Mesa de trabajo añade una vista de cuadrícula por "
                    "sesión, filtros combinados de tipo de archivo + valoración, contadores de estrellas recordados (que actualizan "
                    "automáticamente cambios hechos en Lightroom), exportación selectiva RAW/JPG por formato y etiquetas de color 6–9, "
                    "en pago único con prueba de 7 días.</p>\n"
                    "<h2>Un flujo sencillo de descarte previo</h2>\n"
                    "<p>Copia la tarjeta a una carpeta (en tu disco interno o en un disco externo exFAT). Ábrela en Flipic Lens, filtra "
                    "por rango de fechas (<kbd>⇧D</kbd>) o formato de cámara si hace falta, comprueba el enfoque, puntúa (con "
                    "<kbd>⌘Z</kbd> Deshacer cronológico y protección opcional contra pulsación repetida) y añade etiquetas de color. "
                    "Exporta únicamente las elegidas —solo RAW, solo JPG o ambos con <code>.xmp</code>— con barra de progreso en vivo, "
                    "e importa solo esas elegidas en Lightroom Classic. Consulta también "
                    '<a href="/es/guides/cull-large-photo-folders-exfat-mac/">más de 100.000 fotos en discos exFAT comparadas</a> y '
                    '<a href="/es/guides/multi-camera-raw-jpg-culling-export-mac/">exportación selectiva multicámara RAW+JPG</a>.</p>\n'
                    '<p>Consulta la comparativa completa en <a href="/es/compare/">visores de fotos y herramientas de culling para Mac</a>.</p>'
                ),
                "howto": [],
                "faq": [
                    (
                        "¿Tengo que importar todas las fotos en Lightroom antes de descartar?",
                        "No. Puedes hacer primero la selección en Flipic Lens —incluso desde un disco externo exFAT con 100.000 fotos— y exportar o importar únicamente las elegidas en Lightroom Classic.",
                    ),
                    (
                        "¿Leerá Lightroom Classic las valoraciones de Flipic Lens?",
                        "Sí. Flipic Lens guarda las valoraciones por estrellas y etiquetas de color en XMP estándar, y Lightroom Classic lee tanto los metadatos XMP incrustados como los archivos sidecar homónimos. Además, Flipic Lens detecta automáticamente si cambias estrellas en Lightroom.",
                    ),
                    (
                        "¿Funciona también con archivos JPEG y HEIC?",
                        "Sí. Flipic Lens escribe las valoraciones directamente en los metadatos de JPEG, HEIC y TIFF, y usa un archivo sidecar .xmp para archivos RAW propietarios.",
                    ),
                    (
                        "¿Puedo seguir revelando y editando las elegidas en Lightroom?",
                        "Sí. Importa las fotos elegidas en tu catálogo o configura Lightroom como editor en Flipic Lens y pulsa ⌘E sobre la foto actual.",
                    ),
                ],
            },
            {
                "path": "/es/guides/cull-photos-on-mac/",
                "short": "Seleccionar fotos de eventos en Mac",
                "title": "Cómo seleccionar y descartar cientos de fotos de eventos en Mac",
                "title_suffix": True,
                "desc": (
                    "Flujo rápido de selección de fotos en Mac: agrupa ráfagas, ojos cerrados y fotos borrosas "
                    "en local, puntúa del 1 al 5 en XMP y abre las elegidas en Lightroom."
                ),
                "summary": "Limpia los descartes, puntúa el resto y pásalas a tu editor sin catálogo",
                "published": "2026-11-07",
                "updated": UPDATED,
                "body": (
                    "<p>Lo que más tiempo consume tras un evento no es la edición, sino encontrar las cincuenta fotos aprovechables "
                    'entre cientos de disparos. Este flujo funciona íntegramente en <a href="/es/">Flipic Lens</a>, sin importar nada '
                    "a un catálogo.</p>\n"
                    "<h2>1. Deja que la app localice los descartes evidentes</h2>\n"
                    "<p>Abre la carpeta en Flipic Lens y pulsa <kbd>⇧⌘K</kbd> para entrar en el Modo limpieza. Analiza todas las fotos "
                    "directamente en tu Mac y agrupa ráfagas parecidas, duplicados exactos, ojos cerrados y tomas borrosas o fuera de "
                    "foco, sugiriendo la toma más nítida y sin parpadeos de cada ráfaga.</p>\n"
                    f'<figure><img class="shot" src="{SHOTS}cleanup-en.webp" alt="Modo limpieza de Flipic Lens agrupando ráfagas y sugiriendo la mejor foto" width="1440" height="967" loading="lazy" decoding="async">'
                    "<figcaption>Los rostros detectados con ojos cerrados aparecen marcados; pulsa Espacio para ampliar y comprobarlos.</figcaption></figure>\n"
                    "<p>No se elimina nada hasta que pulsas Trasladar a la papelera, y <kbd>⌘Z</kbd> lo deshace al instante. La "
                    "detección automática puede equivocarse, así que conviene revisar antes de borrar.</p>\n"
                    "<h2>2. Recorre la sesión y puntúa</h2>\n"
                    "<p>Avanza con <kbd>→</kbd> por las fotos restantes y puntúa de <kbd>1</kbd> a <kbd>5</kbd> (si en Vista Previa las "
                    'flechas se detienen tras una foto, mira <a href="/es/guides/mac-preview-next-image/">cómo pasar a la siguiente foto en Mac</a>). '
                    "Coloca el puntero sobre un rostro y mantén <kbd>0</kbd> para comprobar el enfoque al 100 %. También puedes lanzar "
                    "una presentación, hacer clic para pausar en una buena toma, puntuarla y volver a hacer clic para reanudar.</p>\n"
                    "<p>Las valoraciones se guardan como XMP estándar: dentro del propio archivo en JPEG y HEIC, y en un archivo sidecar "
                    "<code>.xmp</code> con el mismo nombre para RAW propietarios, dejando el RAW intacto.</p>\n"
                    "<h2>3. Envía las elegidas a tu editor</h2>\n"
                    "<p>Configura Lightroom, Photoshop o Capture One en Ajustes y pulsa <kbd>⌘E</kbd> sobre una foto para abrirla "
                    "directamente allí —el archivo RAW si acompaña al JPEG—. Lightroom reconoce las valoraciones por estrellas al "
                    "importar, así que puedes filtrar por ellas de inmediato.</p>\n"
                    '<p>Para la vista lado a lado, consulta <a href="/es/guides/compare-photos-side-by-side-mac/">cómo comparar fotos similares lado a lado en Mac</a>.</p>'
                ),
                "howto": [
                    "Abre la carpeta en Flipic Lens y pulsa ⇧⌘K para abrir el Modo limpieza",
                    "Revisa las ráfagas, los ojos cerrados y las tomas borrosas sugeridas y trasládalas a la papelera",
                    "Recorre el resto con las flechas y puntúa del 1 al 5",
                    "Pulsa ⌘E para abrir las elegidas en Lightroom o Photoshop",
                ],
                "faq": [
                    (
                        "¿El Modo limpieza borra fotos automáticamente sin preguntar?",
                        "No. Solo agrupa ráfagas, duplicados, ojos cerrados y fotos borrosas y marca sugerencias. Ningún archivo se mueve hasta que pulsas Trasladar a la papelera, y siempre puedes deshacerlo con ⌘Z.",
                    ),
                    (
                        "¿Se suben mis fotos a internet para detectar ojos cerrados o desenfoque?",
                        "No. Todo el análisis del Modo limpieza se ejecuta en local en tu Mac, sin cuenta ni envíos a la nube.",
                    ),
                    (
                        "¿Qué ocurre con las parejas RAW y JPG al hacer limpieza y puntuar?",
                        "Las parejas RAW+JPG con el mismo nombre se cuentan como una sola foto en el Modo limpieza y reciben juntas las valoraciones, marcas y borrados; en RAW propietario las estrellas se escriben en un sidecar .xmp sin tocar el archivo original.",
                    ),
                ],
            },
            {
                "path": "/es/guides/fast-photo-viewer-external-hard-drive-mac/",
                "short": "Ver fotos rápido en discos externos",
                "title": "Por qué las fotos tardan en abrirse desde un disco duro externo en Mac",
                "title_suffix": True,
                "desc": (
                    "Por qué las fotos y RAW abren lento en discos externos en Mac (giro HDD, drivers NTFS, "
                    "Spotlight, demosaicing RAW) y cómo lo soluciona la caché SSD local."
                ),
                "summary": "Causas de la lentitud en discos externos y cómo ayuda la caché local en el SSD",
                "published": "2026-11-22",
                "updated": UPDATED,
                "body": (
                    "<p>Si hacer doble clic en una foto de un disco duro USB externo tarda varios segundos en cualquier visor de Mac "
                    "que pruebes, el cuello de botella rara vez es solo una app. Suele ser la suma de la física del disco mecánico, "
                    "la sobrecarga del sistema de archivos, la indexación en segundo plano y la decodificación RAW completa por USB.</p>\n"
                    "<h2>Por qué todos los visores se sienten lentos en un disco duro externo</h2>\n"
                    "<ul>"
                    "<li><strong>Arranque del HDD y pocas IOPS aleatorias:</strong> un disco mecánico portátil aparca los cabezales tras unos minutos inactivo (tarda 3–8 segundos en despertar) y ofrece en torno a 80–150 IOPS aleatorias frente a más de 100.000 en el SSD interno del Mac. Leer miniaturas y metadatos en varios hilos a la vez provoca saltos continuos del cabezal.</li>"
                    "<li><strong>Sistema de archivos y drivers NTFS de terceros:</strong> los discos NTFS montados en macOS con controladores externos añaden una gran sobrecarga por llamada al sistema. En exFAT, consultar atributos extendidos del Finder dispara miles de búsquedas de archivos ocultos AppleDouble <code>._*</code>.</li>"
                    "<li><strong>Indexación de Spotlight (<code>mds_stores</code>) al conectar el disco:</strong> justo al montar una unidad, macOS suele escanearla en segundo plano saturando el ancho de banda USB.</li>"
                    "<li><strong>Demosaicing RAW completo por USB:</strong> leer un archivo RAW entero de 50–100 MB a través de USB solo para ajustarlo a la pantalla puede tardar fácilmente entre 5 y 10 segundos por foto.</li>"
                    "</ul>\n"
                    "<h2>Cómo acelera Flipic Lens los discos externos y carpetas grandes (hasta la 1.0.84)</h2>\n"
                    '<p>Entre las versiones 1.0.59 y 1.0.84, <a href="/es/">Flipic Lens</a> incorporó un motor gratuito para discos '
                    "externos y carpetas enormes en HDD USB, unidades exFAT/NTFS, tarjetas SD y recursos de red (compartido por el "
                    "Visor y la Mesa de trabajo Pro):</p>\n"
                    "<ol>"
                    "<li><strong>Elimina las búsquedas cuadráticas por archivo en exFAT / NTFS (1.0.77–1.0.84):</strong> evita comprobaciones por ruta de macOS (<code>.skipsHiddenFiles</code>, <code>statfs</code> y <code>faccessat</code> por archivo) que se degradan en exFAT y NTFS. Listar una carpeta de 50.000 fotos en exFAT pasó de más de dos minutos a menos de un segundo tanto en el Visor como en la Mesa de trabajo; hacer doble clic en una foto dentro de una carpeta de 150.000 fotos la muestra en 0,2–0,3 s mientras el resto se carga en segundo plano.</li>"
                    "<li><strong>Caché persistente de vistas previas en el SSD local (500 MB LRU) y estrellas recordadas:</strong> las vistas previas a tamaño de pantalla (hasta 2560 px) y las miniaturas se guardan en el SSD interno del Mac bajo <code>~/Library/Caches</code> (límite de 500 MB, descartando primero las más antiguas). Desde la 1.0.84, la Mesa de trabajo también recuerda las valoraciones ya leídas para mostrar al instante los contadores de 1–5★ al reabrir, volviendo a leer automáticamente cualquier archivo editado en Lightroom o Bridge. El zoom al 100 % siempre lee el original.</li>"
                    "<li><strong>Lecturas secuenciales POSIX + escaneo de prefijo RAW de 4 MB + respaldo ante lecturas en blanco:</strong> extrae la vista previa incrustada de cámara de los primeros 4 MB del archivo RAW, serializa la E/S en volúmenes lentos para que la foto activa siempre tenga prioridad y reintenta automáticamente con <code>F_NOCACHE</code> si una versión reciente de macOS devuelve datos vacíos desde caché en un disco exFAT (1.0.80).</li>"
                    "<li><strong>Pregunta antes de analizar carpetas gigantes (1.0.82):</strong> por encima de 3.000 fotos en discos externos (10.000 en internos), la Mesa de trabajo y <kbd>⌘F</kbd> preguntan antes de lanzar análisis de ojos cerrados/desenfoque/ráfagas u OCR, permitiéndote analizar solo las fotos filtradas por estrellas o rango de fechas (<kbd>⇧D</kbd>).</li>"
                    "</ol>\n"
                    "<h2>Tres comprobaciones útiles en macOS</h2>\n"
                    "<ul>"
                    "<li><strong>Usa APFS en discos de trabajo exclusivos de Mac:</strong> el listado de directorios y las consultas de metadatos son muchísimo más rápidos en APFS que en exFAT o NTFS.</li>"
                    "<li><strong>Prefiere exFAT antes que drivers NTFS de terceros si alternas Mac y Windows:</strong> exFAT es nativo en ambos sistemas y evita la sobrecarga de capas FUSE.</li>"
                    "<li><strong>Excluye tus HDD de archivo de Spotlight:</strong> añade los discos de archivo que rara vez buscas en Ajustes del Sistema › Spotlight › Privacidad de búsqueda para que <code>mds_stores</code> no compita con el visor al montarlos.</li>"
                    "</ul>\n"
                    '<p>Consulta cómo se comportan otras herramientas en discos enormes en <a href="/es/guides/cull-large-photo-folders-exfat-mac/">mejor visor de fotos en Mac para más de 100.000 fotos y discos exFAT</a>, '
                    'o revisa las <a href="/es/guides/mac-photo-viewer-benchmark/">pruebas reproducibles de velocidad y memoria</a> y '
                    '<a href="/es/guides/view-raw-files-mac/">cómo ver archivos RAW en Mac</a>.</p>'
                ),
                "howto": [
                    "Actualiza a Flipic Lens 1.0.84 o posterior y comprueba que Ajustes › Visualización › Caché para discos externos está activada (viene activa por defecto)",
                    "Abre una carpeta en tu disco duro externo (incluso de 50.000 a 170.000 fotos): Flipic Lens lista sin saltos por archivo, muestra la primera foto con escaneo RAW de 4 MB y guarda vistas previas en el SSD de tu Mac",
                    "Vuelve a abrir la carpeta o reconecta el disco más tarde para navegar desde la caché SSD local con recuento instantáneo de estrellas en la Mesa de trabajo; mantén 0 para inspeccionar el original al 100 %",
                    "Opcionalmente, excluye tus discos mecánicos de archivo en Ajustes del Sistema › Spotlight › Privacidad de búsqueda",
                ],
                "faq": [
                    (
                        "¿La caché para discos externos llenará el SSD de mi Mac?",
                        "No. Vive en la carpeta estándar Caches de macOS con un límite máximo de 500 MB y elimina automáticamente las vistas previas menos usadas hasta bajar a 400 MB. Puedes ver el uso actual o pulsar Vaciar caché en cualquier momento desde Ajustes › Visualización.",
                    ),
                    (
                        "¿Sigue funcionando la caché después de expulsar y volver a conectar el disco?",
                        "Sí. Las claves utilizan el UUID del volumen (o nombre + capacidad en FAT/exFAT), la ruta relativa, el tamaño del archivo y su fecha de modificación, así que al reconectar vuelve a acertar —y si editaste una foto en otra app, se actualiza sola.",
                    ),
                    (
                        "¿Afecta la caché a la nitidez del zoom al 100 %?",
                        "No. Las vistas previas cacheadas (hasta 2560 px) se usan para navegar ajustando a la ventana; al mantener 0 o ampliar al 100 %, Flipic Lens decodifica el archivo original a resolución completa desde el disco.",
                    ),
                    (
                        "¿La caché para discos externos es una función Pro?",
                        "No, es completamente gratuita y viene incluida tanto en la descarga web como en la versión de la Mac App Store.",
                    ),
                ],
            },
            {
                "path": "/es/guides/mac-photo-viewer-benchmark/",
                "short": "Pruebas de velocidad y memoria",
                "title": "Benchmark de velocidad y memoria de Flipic Lens (reproducible en tu Mac)",
                "title_suffix": True,
                "desc": (
                    "Mediciones reales y reproducibles con --bench de Flipic Lens en 50 JPEG de 24 MP: "
                    "latencia de apertura, paso con flechas, zoom 1:1, memoria y comando exacto."
                ),
                "summary": "Latencia de paso con --bench, consumo de memoria y comando exacto para tu Mac",
                "published": "2026-11-22",
                "updated": UPDATED,
                "body": (
                    "<p>Prometer velocidad es fácil; demostrarla, no tanto. Flipic Lens incluye el parámetro integrado "
                    "<code>--bench</code> para que puedas medir latencia de apertura, paso rápido con flechas, pausas al hacer zoom 1:1 "
                    "y consumo de memoria directamente en tu Mac y con tu propia carpeta de sesión.</p>\n"
                    "<h2>Medición de referencia 1.0.59 (22-11-2026)</h2>\n"
                    "<p><strong>Hardware:</strong> Apple M5 Pro · 64 GB RAM · macOS 26.3.1 · Flipic Lens 1.0.59 (universal arm64 + x86_64)<br>\n"
                    "<strong>Conjunto de prueba:</strong> 50 archivos JPEG distintos de 6000×4000 (24 MP) en el SSD interno</p>\n"
                    "<table><thead><tr><th>Métrica</th><th>Resultado medido</th><th>Notas</th></tr></thead><tbody>\n"
                    f"<tr><td>Tamaño del instalador (DMG)</td><td>Unos {SIZE}</td><td>Binario universal (Apple Silicon + Intel) + 14 idiomas</td></tr>\n"
                    "<tr><td>Apertura de la primera foto (<code>firstOpen</code>)</td><td>50 ms</td><td>Desde abrir la carpeta hasta el primer fotograma nítido en pantalla</td></tr>\n"
                    "<tr><td>Mantener flecha pulsada (40 pasos)</td><td>p50 = 1 ms · máx = 2 ms</td><td>40/40 pasos nítidos, <code>blankSamples = 0</code></td></tr>\n"
                    "<tr><td>Paso pausado (<code>slowNav</code>)</td><td>p50 = 2 ms · máx = 4 ms</td><td>Acierto de precarga en segundo plano de un solo carril</td></tr>\n"
                    "<tr><td>Pausa en zoom 1:1 a resolución completa</td><td>17 ms máx. en hilo principal</td><td>Decodificado fuera del hilo principal en IOSurface (respaldo de 6000 px)</td></tr>\n"
                    "<tr><td>Memoria física utilizada</td><td>167 MB al abrir → 245–302 MB pasando → 579 MB pico en 1:1</td><td>Los límites de caché se escalan según la RAM del equipo (más bajos en Mac de 8 GB / 16 GB)</td></tr>\n"
                    "</tbody></table>\n"
                    "<h2>Mediciones en carpetas grandes y discos externos exFAT (1.0.76–1.0.84, dic. 2026)</h2>\n"
                    "<table><thead><tr><th>Escenario</th><th>Antes</th><th>1.0.84+</th><th>Qué cambió</th></tr></thead><tbody>\n"
                    "<tr><td>48.000–50.000 fotos en volumen exFAT (Visor + Mesa de trabajo)</td><td>~155 s (&gt;2 min)</td><td><strong>&lt;1 s (~0,34 s)</strong></td><td>Eliminadas las búsquedas cuadráticas por archivo en exFAT / NTFS</td></tr>\n"
                    "<tr><td>Doble clic en una foto dentro de una carpeta de 150.000 fotos</td><td>~11 s (SSD interno)</td><td><strong>0,2–0,3 s primera foto</strong></td><td>La primera foto abre al instante; el resto de la carpeta entra en segundo plano</td></tr>\n"
                    "<tr><td>Mesa de trabajo Pro abriendo 170.000 fotos</td><td>~10 s</td><td><strong>~2 s hasta las primeras fotos</strong></td><td>Listado asíncrono + pregunta antes de analizar parpadeos/desenfoque/OCR</td></tr>\n"
                    "<tr><td>HDD USB mecánico de 4 TB (exFAT), lectura en frío y reapertura</td><td>20 s en frío / 17 lecturas RAW</td><td><strong>14 s en frío / 1 lectura</strong></td><td>Vistas previas de PNG, PSD y RAW cacheadas en el SSD local (500 MB LRU)</td></tr>\n"
                    "<tr><td>Reabrir contadores de estrellas en la Mesa de trabajo</td><td>Relectura completa de carpeta</td><td><strong>Instantáneo</strong></td><td>Recuerda estrellas leídas y relee automáticamente archivos modificados en Lightroom/Bridge</td></tr>\n"
                    "</tbody></table>\n"
                    "<h2>Límites honestos</h2>\n"
                    "<ul>"
                    "<li>Estas cifras son una referencia en SSD interno con archivos JPEG sintéticos de 24 MP. Archivos RAW grandes de 45–60 MP (ARW/RAF/CR3), Mac Intel antiguos y discos mecánicos USB arrojarán mediciones distintas.</li>"
                    "<li>En Mac de 8 GB y 16 GB, las cachés de vista previa y de imagen completa se limitan automáticamente a una fracción de la RAM física (<code>mem/48</code> para vistas previas, <code>mem/24</code> para originales) y liberan fotogramas lejanos ante presión de memoria de macOS.</li>"
                    '<li>Para discos USB externos y tarjetas SD, consulta <a href="/es/guides/fast-photo-viewer-external-hard-drive-mac/">cómo acelera Flipic Lens los discos externos con su caché SSD local de 500 MB</a>.</li>'
                    "</ul>\n"
                    "<h2>Reprodúcelo con tus propias fotos</h2>\n"
                    "<p>Después de instalar Flipic Lens, ejecuta este comando en Terminal (apuntando la ruta a cualquier carpeta de fotos tuya):</p>\n"
                    '<pre><code>"/Applications/Flipic Lens.app/Contents/MacOS/Flipic" --bench ~/Pictures/your-folder</code></pre>\n'
                    "<p>Abrirá la carpeta, ejecutará 40 pasos rápidos, navegación pausada y un zoom 1:1, imprimirá el resumen "
                    "<code>BENCH</code> y saldrá sin modificar ningún archivo.</p>\n"
                    '<p>Consulta los cambios recientes en las <a href="/es/changelog/">Notas de versión</a>, compara herramientas en '
                    'discos enormes en <a href="/es/guides/cull-large-photo-folders-exfat-mac/">más de 100.000 fotos y discos exFAT comparados</a> '
                    'o revisa todo el panorama en <a href="/es/compare/">visores de fotos y herramientas de culling para Mac</a>.</p>'
                ),
                "howto": [],
                "faq": [
                    (
                        "¿Por qué no publican gráficos de barras comparándose frente a competidores?",
                        "Cada visor gestiona de forma muy distinta las bases de miniaturas, las cachés en caliente y si muestra vista previa incrustada o revelado RAW completo, por lo que las gráficas hechas por el propio fabricante se sesgan con facilidad. Preferimos publicar cifras --bench reproducibles con condiciones exactas para que lo pruebes en tu propia carpeta.",
                    ),
                    (
                        "¿Funciona bien en un MacBook Air de 8 GB?",
                        "Sí. Las cachés de vista previa y de imagen completa se ajustan automáticamente a la memoria del equipo (unos 170 MB de tope para vistas previas en un Mac de 8 GB), y los originales a resolución completa solo se decodifican al hacer zoom manteniendo como máximo dos fotogramas.",
                    ),
                ],
            },
            {
                "path": "/es/guides/open-source-image-viewers-mac/",
                "short": "Visores de imágenes open source para Mac",
                "title": "Visores de imágenes de código abierto para Mac (2026)",
                "title_suffix": True,
                "desc": (
                    "Vista Previa no recorre toda una carpeta. Estos visores de imágenes de código abierto "
                    "para Mac sí lo hacen, revisados en noviembre de 2026 en sus repositorios."
                ),
                "summary": "Siete opciones activas, en qué destaca cada una y dos proyectos que conviene evitar",
                "published": "2026-11-01",
                "updated": UPDATED,
                "body": (
                    "<p>Vista Previa solo navega entre los archivos que abriste a la vez, de modo que si haces doble clic en una foto "
                    "no puedes pasar por el resto de la carpeta. Los visores de abajo resuelven eso y son todos de código abierto. "
                    "Toda la información se comprobó en noviembre de 2026 frente a la web oficial, lanzamientos en GitHub y licencias "
                    "de cada proyecto; consulta sus páginas para ver las versiones actuales.</p>\n"
                    "<h2>La selección recomendada</h2>\n"
                    "<table><thead><tr><th>Visor</th><th>Licencia</th><th>Ideal para</th></tr></thead><tbody>\n"
                    "<tr><td>Flipic Lens</td><td>MIT</td><td>Usuarios de Mac que buscan la sensación de un visor estilo Windows: flechas por la carpeta, 0 para zoom al 100 % en el puntero, valoraciones, marcas y selección</td></tr>\n"
                    "<tr><td>PicView</td><td>GPL-3.0</td><td>Quienes trabajan en Mac y Windows; amplísima lista de formatos incluidos RAW de cámara; <code>brew install picview</code></td></tr>\n"
                    '<tr><td><a href="/es/guides/flowvision-alternative/">FlowVision</a></td><td>GPL-3.0</td><td>Explorar carpetas en cuadrícula tipo cascada junto con vídeo; app nativa en Swift</td></tr>\n'
                    "<tr><td>qView</td><td>GPL-3.0</td><td>La opción más minimalista: solo la imagen y la barra de título, flechas para pasar</td></tr>\n"
                    "<tr><td>nomacs</td><td>GPL-3.0</td><td>Quienes ya lo usan en Windows o Linux; muy completo, soporte RAW mediante LibRaw</td></tr>\n"
                    "<tr><td>Oculante</td><td>MIT (partes GPL)</td><td>Rapidez con edición ligera; escrito en Rust</td></tr>\n"
                    "<tr><td>ImageGlass</td><td>GPL-3.0</td><td>Usuarios veteranos de Windows; la versión para Mac acaba de salir de beta, exige macOS 14 y Apple Silicon, y las funciones Pro son de pago</td></tr>\n"
                    "</tbody></table>\n"
                    "<h2>Dos opciones que conviene descartar</h2>\n"
                    "<p>Phew solo abre archivos FLIF y su propio autor indica que ya no tiene mantenimiento. El fork mantenido de "
                    "Sequential no publica una nueva versión desde septiembre de 2024.</p>\n"
                    "<h2>Si el código abierto no es un requisito</h2>\n"
                    "<p>XnView MP es gratuito para uso privado y educativo y abre más de 500 formatos, con potentes herramientas de "
                    "metadatos y proceso por lotes. FastRawViewer ($23.99 para dos equipos) renderiza los datos RAW directamente con "
                    "histogramas y focus peaking, convirtiéndolo en el especialista para seleccionar RAW. Lyn ($29.99) es un navegador "
                    "de pago cuidado con soporte HDR y RAW.</p>\n"
                    "<h2>Cómo elegir</h2>\n"
                    "<ul>"
                    '<li>Solo quieres hacer doble clic en una foto y pasar la carpeta con flechas: <a href="/es/">Flipic Lens</a>, qView o PicView. Flipic Lens es el que más se acerca al tacto de IrfanView o Honeyview.</li>'
                    "<li>Seleccionas sobre todo RAW y necesitas análisis de exposición e histograma RAW del sensor: FastRawViewer.</li>"
                    "<li>Quieres una gran herramienta que también organice y convierta formatos: XnView MP.</li>"
                    '<li>Prefieres navegar en cuadrícula visual: <a href="/es/guides/flowvision-alternative/">FlowVision</a>.</li>'
                    "</ul>\n"
                    "<p>Transparencia: Flipic Lens está desarrollado por el equipo detrás de este sitio. Ver fotos, puntuar, marcar, "
                    "filtrar y exportar son gratuitos y con licencia MIT; una edición Pro opcional añade herramientas avanzadas por "
                    "lotes que la mayoría de personas no necesitará.</p>\n"
                    f'<figure><img class="shot" src="{SHOTS}filmstrip.webp" alt="Tira de miniaturas y navegación con flechas en Flipic Lens" width="1440" height="900" loading="lazy" decoding="async">'
                    "<figcaption>Flipic Lens: haz doble clic en una foto y recorre la carpeta con las flechas.</figcaption></figure>\n"
                    '<p>Si dudas entre Photo Mechanic y un visor más ligero, consulta <a href="/es/guides/photo-mechanic-alternative-mac/">alternativa a Photo Mechanic para Mac</a>; '
                    'para el flujo con archivos RAW, mira <a href="/es/guides/view-raw-files-mac/">cómo ver archivos RAW rápidamente en Mac</a>. '
                    'Tienes la tabla completa en <a href="/es/compare/">visores de fotos y herramientas de culling para Mac</a>.</p>'
                ),
                "howto": [],
                "faq": [
                    (
                        "¿Cuál es el visor de código abierto para Mac más parecido a IrfanView o Fotos de Windows?",
                        "Flipic Lens (MIT) es el más cercano en experiencia: haces doble clic en una sola foto en el Finder, pasas toda la carpeta con ← →, haces zoom con la rueda o manteniendo 0 al 100 % y puedes borrar o puntuar sin catálogo.",
                    ),
                    (
                        "¿Estos visores open source abren archivos RAW de cámara?",
                        "Sí. Flipic Lens, PicView, FlowVision y nomacs (vía LibRaw) abren formatos RAW de cámara habituales sin obligarte a importarlos en una biblioteca.",
                    ),
                    (
                        "¿Puedo tener instalados más de uno a la vez en mi Mac?",
                        "Claro. Ninguno de estos visores de carpetas secuestra tus fotos en una base de datos cerrada; por ejemplo, muchos usuarios usan FlowVision para explorar carpetas en cascada y Flipic Lens como visor predeterminado al hacer doble clic.",
                    ),
                ],
            },
            {
                "path": "/es/guides/xnview-mp-alternative-mac/",
                "short": "XnView MP vs Flipic Lens",
                "title": "XnView MP vs Flipic Lens: ¿qué visor encaja mejor en Mac?",
                "title_suffix": True,
                "desc": (
                    "XnView MP suma cientos de formatos, procesos por lotes y catálogo opcional en Mac, Windows "
                    "y Linux. Flipic Lens es un visor Mac ligero para culling y XMP."
                ),
                "summary": "XnView MP para formatos y proceso por lotes, Flipic Lens para una selección rápida",
                "published": "2026-11-08",
                "updated": UPDATED,
                "body": (
                    "<p>Elige XnView MP si necesitas un visor y organizador multiplataforma con una lista enorme de formatos, "
                    "conversión por lotes, herramientas de renombrado y catálogo opcional. Elige "
                    '<a href="/es/">Flipic Lens</a> si principalmente quieres abrir una carpeta, pasar fotos con las teclas de flecha, '
                    "comprobar el enfoque y puntuar una sesión sin catálogo. Puedes conservar XnView MP para convertir y organizar, y "
                    "usar Flipic Lens para la primera selección.</p>\n"
                    "<table><thead><tr><th></th><th>XnView MP</th><th>Flipic Lens</th></tr></thead><tbody>"
                    "<tr><td>Modelo de precio</td><td>Gratis para uso privado, educativo, público y sin ánimo de lucro; licencia de pago para uso comercial</td><td>Gratis; Pro opcional de pago único</td></tr>"
                    "<tr><td>Importación o catálogo</td><td>Explorador de carpetas; catálogo opcional</td><td>Sin importar, sin catálogo; lee la carpeta</td></tr>"
                    "<tr><td>RAW</td><td>Muestra RAW de cámara; no es un módulo de revelado RAW</td><td>Abre RAW de cámara; 0 amplía al 100 % en el puntero</td></tr>"
                    "<tr><td>Valoraciones por estrellas</td><td>Sidecars XMP e intercambio de estrellas con Lightroom y Bridge</td><td>1 a 5 estrellas en XMP estándar; los RAW usan sidecar .xmp con el mismo nombre</td></tr>"
                    "<tr><td>Comparación lado a lado</td><td>Comparar imágenes hasta 4 fotos</td><td>C para dos fotos, ⇧C para cuatro, con zoom sincronizado</td></tr>"
                    "<tr><td>Ojos cerrados / borrosas / ráfagas</td><td>No figura en su web oficial</td><td>Sí: el Modo limpieza agrupa ráfagas, duplicados, ojos cerrados y fotos borrosas en tu Mac</td></tr>"
                    "<tr><td>Plataforma</td><td>macOS, Windows y Linux</td><td>macOS 12 o posterior</td></tr>"
                    "<tr><td>Código abierto</td><td>No</td><td>Sí, MIT</td></tr>"
                    "</tbody></table>\n"
                    "<h2>Dónde destaca XnView MP</h2>\n"
                    "<ul>"
                    "<li><strong>Amplitud de formatos.</strong> Abre una larguísima lista de formatos de imagen y RAW de cámara, además de PDF, DICOM y muchos más.</li>"
                    "<li><strong>Herramientas por lotes.</strong> Conversión masiva, renombrado por lotes y un motor de procesamiento compartido con XnConvert.</li>"
                    "<li><strong>Multiplataforma y catálogo.</strong> Funciona en macOS, Windows y Linux, con un catálogo SQLite opcional para buscar por estrellas, etiquetas, palabras clave y metadatos.</li>"
                    "</ul>\n"
                    "<p><strong>Comparación de imágenes.</strong> Permite comparar hasta cuatro imágenes en una misma vista.</p>\n"
                    "<h2>Dónde encaja Flipic Lens</h2>\n"
                    "<ul>"
                    "<li><strong>Sin catálogo que mantener.</strong> Abre la carpeta y empieza a pasar fotos; sin importación ni base de datos.</li>"
                    "<li><strong>Enfoque y comparación ágil.</strong> Mantén <kbd>0</kbd> para ampliar al 100 % en el puntero; pulsa <kbd>C</kbd> o <kbd>⇧C</kbd> para comparar dos o cuatro fotos con zoom y encuadre sincronizados.</li>"
                    "<li><strong>Valoraciones en XMP estándar.</strong> 1 a 5 estrellas, con sidecar <code>.xmp</code> homónimo para RAW propietarios; las marcas <kbd>P</kbd> son etiquetas del Finder.</li>"
                    "</ul>\n"
                    "<p><strong>Modo limpieza.</strong> Agrupación gratuita en tu Mac de ráfagas parecidas, duplicados, ojos cerrados y "
                    "desenfoque, siempre decidiendo tú qué se borra.<br>"
                    f"<strong>Ligero, gratuito y local.</strong> Unos {SIZE}, licencia MIT en Mac. Pro es un pago único con prueba de "
                    "7 días que añade la cuadrícula de la Mesa de trabajo.</p>\n"
                    "<h2>Usar ambos juntos</h2>\n"
                    "<p>Usa XnView MP para conversión de formatos, renombrado masivo, búsquedas en catálogo y trabajo entre sistemas "
                    "operativos. Usa Flipic Lens cuando quieras sentarte frente a una carpeta y hacer el descarte. Ambos escriben "
                    "estrellas en XMP, así que elige una sola app para la pasada de puntuación si quieres mantener los archivos sidecar "
                    "ordenados.</p>\n"
                    '<p>Consulta la comparativa completa en <a href="/es/compare/">visores de fotos y herramientas de culling para Mac</a>.</p>'
                ),
                "howto": [],
                "faq": [
                    (
                        "¿XnView MP es gratuito?",
                        "Es gratuito para uso privado, educativo, público y sin fines de lucro. El uso comercial dentro de una empresa requiere una licencia de pago.",
                    ),
                    (
                        "¿XnView MP abre más formatos que Flipic Lens?",
                        "Sí. XnView MP cuenta con una lista muy extensa de formatos, incluidos PDF, DICOM y numerosos archivos RAW de cámara.",
                    ),
                    (
                        "¿Es obligatorio usar el catálogo de XnView MP?",
                        "No. Puedes explorar carpetas sin activarlo; el catálogo es opcional y aporta búsqueda rápida sobre colecciones grandes.",
                    ),
                    (
                        "¿Puedo usar XnView MP y Flipic Lens juntos?",
                        "Sí. Puedes utilizar XnView MP para conversión y organización general, y Flipic Lens para una selección rápida carpeta por carpeta.",
                    ),
                ],
            },
            {
                "path": "/es/guides/apolloone-alternative/",
                "short": "ApolloOne vs Flipic Lens",
                "title": "ApolloOne vs Flipic Lens: dos visores de fotos nativos para Mac",
                "title_suffix": True,
                "desc": (
                    "ApolloOne ofrece edición de metadatos, pilas, vista dividida, HDR y edición rápida sin importar. "
                    "Flipic Lens es un visor open source para Mac con Modo limpieza."
                ),
                "summary": "ApolloOne para metadatos y retoque rápido, Flipic Lens para la primera selección",
                "published": "2026-11-08",
                "updated": UPDATED,
                "body": (
                    "<p>Elige ApolloOne si buscas un visor nativo de Mac con edición completa de metadatos, palabras clave IPTC, "
                    "comparación en vista dividida, pilas, HDR y ediciones rápidas sin importar archivos. Elige "
                    '<a href="/es/">Flipic Lens</a> si prefieres una app más pequeña, gratuita y de código abierto centrada en pasar '
                    "fotos, comprobar enfoque, puntuar y usar el Modo limpieza. Puedes usar ApolloOne para metadatos y retoques "
                    "rápidos, y Flipic Lens para la primera pasada de selección.</p>\n"
                    "<table><thead><tr><th></th><th>ApolloOne</th><th>Flipic Lens</th></tr></thead><tbody>"
                    "<tr><td>Modelo de precio</td><td>Edición gratuita; Max Edition de pago con suscripción o licencia perpetua</td><td>Gratis; Pro opcional de pago único</td></tr>"
                    "<tr><td>Importación o catálogo</td><td>Sin importar; lee carpetas</td><td>Sin importar, sin catálogo; lee la carpeta</td></tr>"
                    "<tr><td>RAW</td><td>Motor RawBridge; RAW, HEIF, TIFF y más</td><td>Abre RAW de cámara; 0 amplía al 100 % en el puntero</td></tr>"
                    "<tr><td>Valoraciones por estrellas</td><td>Estrellas, etiquetas de color y etiquetas del Finder en XMP</td><td>1 a 5 estrellas en XMP estándar; los RAW usan sidecar .xmp homónimo</td></tr>"
                    "<tr><td>Comparación lado a lado</td><td>Comparación en vista dividida</td><td>C para dos fotos, ⇧C para cuatro, con zoom sincronizado</td></tr>"
                    "<tr><td>Ojos cerrados / borrosas / ráfagas</td><td>Auto-Stack y Focus Score; su web no lista detección de ojos cerrados</td><td>Sí: el Modo limpieza agrupa ráfagas, duplicados, ojos cerrados y fotos borrosas en tu Mac</td></tr>"
                    "<tr><td>Plataforma</td><td>macOS</td><td>macOS 12 o posterior</td></tr>"
                    "<tr><td>Código abierto</td><td>No</td><td>Sí, MIT</td></tr>"
                    "</tbody></table>\n"
                    "<h2>Dónde destaca ApolloOne</h2>\n"
                    "<ul>"
                    "<li><strong>Metadatos y palabras clave.</strong> Edición completa de EXIF e IPTC, palabras clave jerárquicas y reemplazos de código guardados en XMP.</li>"
                    "<li><strong>Más herramientas de visualización.</strong> Pestañas y ventanas, comparación en vista dividida, visualización y exportación HDR, reproducción de vídeo y Quick Edit no destructivo.</li>"
                    "<li><strong>Organización de ráfagas.</strong> Las pilas y Auto-Stack agrupan una ráfaga en una sola miniatura, mientras Focus Score ayuda a comparar nitidez.</li>"
                    "</ul>\n"
                    "<p><strong>Trabajo por lotes.</strong> Incluye renombrado y conversión por lotes integrados.</p>\n"
                    "<h2>Dónde encaja Flipic Lens</h2>\n"
                    "<ul>"
                    f"<li><strong>Sencillo y de código abierto.</strong> Unos {SIZE}, licencia MIT en Mac, sin importación ni catálogo.</li>"
                    "<li><strong>Selección lista al instante.</strong> Haz doble clic en una foto, recorre la carpeta con las flechas, mantén <kbd>0</kbd> para verificar enfoque, <kbd>C</kbd> o <kbd>⇧C</kbd> para comparar, <kbd>1</kbd>–<kbd>5</kbd> para puntuar y <kbd>P</kbd> para marcar.</li>"
                    "<li><strong>Estrellas y marcas en formatos estándar.</strong> Las estrellas van en XMP estándar con sidecar <code>.xmp</code> homónimo para RAW propietarios; las marcas <kbd>P</kbd> son etiquetas del Finder.</li>"
                    "</ul>\n"
                    "<p><strong>Modo limpieza.</strong> Agrupación gratuita en local de ráfagas, duplicados, ojos cerrados y fotos "
                    "borrosas, dejando siempre en tus manos qué se elimina.<br>"
                    "<strong>Pro cuando haga falta.</strong> La Mesa de trabajo añade cuadrícula por proyecto, zoom directo a los ojos, "
                    "búsqueda por contenido y texto y más, mediante un pago único con prueba de 7 días.</p>\n"
                    "<h2>Usar ambos juntos</h2>\n"
                    "<p>Usa ApolloOne cuando necesites editar IPTC, gestionar palabras clave, exportar HDR o aplicar un ajuste rápido "
                    "no destructivo. Usa Flipic Lens cuando la tarea sea abrir una carpeta y hacer una primera selección. Flipic Lens "
                    "muestra el pie de foto IPTC del archivo y permite recortar y enderezar, pero no edita metadatos ni ajusta color. "
                    "Como ambos escriben valoraciones en XMP, decide qué app hace la pasada de puntuación si quieres mantener los "
                    "sidecars ordenados.</p>\n"
                    '<p>Consulta la comparativa completa en <a href="/es/compare/">visores de fotos y herramientas de culling para Mac</a>.</p>'
                ),
                "howto": [],
                "faq": [
                    (
                        "¿ApolloOne es gratis?",
                        "Dispone de una edición gratuita. La versión Max Edition es una mejora de pago con prueba de 14 días, disponible en modalidad de suscripción o licencia perpetua.",
                    ),
                    (
                        "¿ApolloOne importa las fotos a un catálogo?",
                        "No. Su propia descripción señala que trabaja directamente sobre carpetas sin importar un solo archivo.",
                    ),
                    (
                        "¿Qué aplicación detecta ojos cerrados?",
                        "El Modo limpieza de Flipic Lens agrupa ojos cerrados, desenfoque, ráfagas y duplicados en tu Mac. ApolloOne documenta pilas y Focus Score, pero no detección de ojos cerrados.",
                    ),
                    (
                        "¿Puedo usar las dos aplicaciones?",
                        "Sí. ApolloOne encaja muy bien para metadatos, HDR y ediciones rápidas; Flipic Lens, para hacer un descarte rápido sin catálogo.",
                    ),
                ],
            },
            {
                "path": "/es/guides/flowvision-alternative/",
                "short": "FlowVision macOS vs Flipic Lens",
                "title": "FlowVision para macOS vs Flipic Lens: ¿cuál es mejor? (2026)",
                "title_suffix": True,
                "desc": (
                    "FlowVision en macOS vs Flipic Lens: cuadrícula en cascada frente a selección RAW con flechas, "
                    "velocidad en discos externos, vídeo y compatibilidad macOS."
                ),
                "summary": "Dos visores de fotos open source y nativos en macOS comparados cara a cara",
                "published": "2026-11-07",
                "updated": UPDATED,
                "body": (
                    "<p><strong>FlowVision</strong> y <strong>Flipic Lens</strong> son dos de los visores de fotos nativos en Swift "
                    "gratuitos y de código abierto más populares en macOS, concebidos en torno a dos maneras distintas de mirar una "
                    "carpeta. FlowVision abre la carpeta como una cuadrícula en cascada con vídeos junto a las fotos. Flipic Lens abre "
                    "una foto cada vez para hacer doble clic, avanzar con <kbd>←</kbd> <kbd>→</kbd>, comprobar el enfoque al 100 % y "
                    "puntuar las elegidas en XMP estándar. Ninguno intenta copiar al otro: cuál conviene más depende de si exploras en "
                    "cuadrícula o seleccionas foto a foto.</p>\n"
                    "<h2>FlowVision en macOS vs Flipic Lens de un vistazo</h2>\n"
                    "<table><thead><tr><th>Característica</th><th>FlowVision (macOS)</th><th>Flipic Lens (macOS)</th></tr></thead><tbody>\n"
                    "<tr><td>Precio</td><td>Gratis</td><td>Núcleo gratuito; Pro opcional de pago único</td></tr>\n"
                    "<tr><td>Licencia</td><td>GPL-3.0</td><td>MIT</td></tr>\n"
                    "<tr><td>macOS mínimo</td><td>macOS 11.0+</td><td>macOS 12.0+ (Apple Silicon e Intel)</td></tr>\n"
                    "<tr><td>Vista principal</td><td>Navegador en cascada y cuadrícula</td><td>Visor individual + tira inferior de miniaturas (cuadrícula en Mesa de trabajo Pro)</td></tr>\n"
                    "<tr><td>RAW de cámara</td><td>Sí</td><td>Sí (más de 20 formatos RAW + giro de 90° sin pérdidas sincronizado en parejas JPG/RAW)</td></tr>\n"
                    "<tr><td>Reproducción de vídeo</td><td>Integrada en la misma cuadrícula</td><td>Reproduce MP4/MOV/M4V en línea dentro de la secuencia de la carpeta</td></tr>\n"
                    "<tr><td>Selección y estrellas XMP</td><td>Gestión de archivos, etiquetas y valoraciones</td><td>1–5 estrellas XMP y etiquetas de color 6–9 (legibles en Lightroom y Capture One), Modo limpieza</td></tr>\n"
                    "<tr><td>Control de enfoque y exposición</td><td>Vista básica y zoom</td><td>Gratis: mantener <kbd>0</kbd> para 100 %, <kbd>H</kbd> histograma, <kbd>J</kbd> recorte, <kbd>K</kbd> focus peaking, <kbd>A</kbd> punto AF</td></tr>\n"
                    "<tr><td>Caché para disco externo / tarjeta SD</td><td>Lectura estándar de carpetas</td><td>Caché SSD local integrada de 500 MB + lecturas secuenciales para HDD</td></tr>\n"
                    "<tr><td>Ideal para</td><td>Explorar bibliotecas de referencia y carpetas mixtas de foto y vídeo</td><td>Selección rápida con teclas de flecha tras una sesión sin importar</td></tr>\n"
                    "</tbody></table>\n"
                    "<h2>FlowVision en macOS: puntos fuertes y límites</h2>\n"
                    "<p>FlowVision brilla cuando piensas visualmente en carpetas enteras. Su característica vista en cascada muestra "
                    "imágenes de distintas proporciones una junto a otra sin recortes incómodos, ideal para carpetas de descargas, "
                    "referencias de diseño y archivos mixtos de foto y vídeo. Puedes mover, copiar, renombrar, etiquetar y saltar entre "
                    "carpetas mientras navegas. Está programado en Swift nativo, lleva licencia GPL-3.0 y funciona desde macOS 11.0.</p>\n"
                    "<p>Donde FlowVision resulta menos directo es en la selección fotográfica cuadro por cuadro: si tu objetivo tras "
                    "una sesión es hacer doble clic en un RAW, pasar 500 fotos con las flechas, comprobar el foco en los ojos, revisar "
                    "histogramas o puntos AF y llevar tus estrellas XMP directamente a Lightroom o Capture One, un visor dedicado al "
                    "culling elimina mucha fricción.</p>\n"
                    "<h2>Flipic Lens en macOS: puntos fuertes y límites</h2>\n"
                    '<p><a href="/es/">Flipic Lens</a> parte del flujo opuesto: una sola foto llena la ventana, acompañada de una tira '
                    "de miniaturas inferior con desplazamiento libre. Haz doble clic en cualquier foto del Finder y pulsa "
                    "<kbd>←</kbd> <kbd>→</kbd> para recorrer toda la carpeta. Mantén <kbd>0</kbd> para revisar nitidez al 100 % justo "
                    "bajo el puntero, pulsa <kbd>H</kbd>/<kbd>J</kbd>/<kbd>K</kbd>/<kbd>A</kbd> para histograma RGB en vivo, aviso de "
                    "altas luces, focus peaking y punto AF de la cámara, y pulsa <kbd>1</kbd>–<kbd>5</kbd> para guardar estrellas XMP "
                    "estándar (sidecars <code>.xmp</code> no destructivos en RAW). El Modo limpieza agrupa ráfagas, duplicados, ojos "
                    "cerrados y desenfoque en local en tu Mac, y la caché SSD interna de 500 MB acelera discos duros externos y "
                    f"tarjetas SD en exFAT. Flipic Lens tiene licencia MIT (descarga de unos {SIZE}, macOS 12+).</p>\n"
                    "<p>Dónde ofrece menos la edición gratuita de Flipic Lens: si sobre todo quieres una cuadrícula en cascada para "
                    "explorar carpetas de referencias o gestionar árboles de carpetas intensivamente, FlowVision te entrega esa "
                    "cuadrícula gratis desde el primer momento (Flipic Lens incluye su cuadrícula multi-carpeta en la Mesa de trabajo "
                    "Pro opcional).</p>\n"
                    "<h2>FlowVision vs Flipic Lens: ¿cuál conviene elegir?</h2>\n"
                    "<ul>"
                    "<li><strong>Elige FlowVision para macOS</strong> si buscas una vista gratuita en cascada o cuadrícula para revisar carpetas enteras de imágenes y vídeos de un vistazo, o si necesitas compatibilidad con macOS 11/12.</li>"
                    "<li><strong>Elige Flipic Lens para macOS</strong> si quieres navegación con flechas estilo Windows con un solo doble clic, selección RAW rápida en discos externos, valoraciones XMP para Lightroom/Capture One y capas gratuitas de focus peaking, histograma y punto AF.</li>"
                    "<li><strong>Conserva ambos instalados:</strong> las dos son apps nativas de macOS gratuitas, ligeras, open source y sin ataduras de catálogo, así que muchos usuarios usan FlowVision para cuadrículas visuales y Flipic Lens como visor predeterminado al hacer doble clic.</li>"
                    "</ul>\n"
                    "<h2>Datos y enlaces de FlowVision</h2>\n"
                    '<p>FlowVision se mantiene en <a href="https://github.com/netdcy/FlowVision">github.com/netdcy/FlowVision</a> y '
                    '<a href="https://flowvision.app/">flowvision.app</a> (GPL-3.0, macOS 11.0+, RAW de cámara y vídeo). Para ver el '
                    'panorama completo en macOS, consulta <a href="/es/compare/">comparativa de visores de fotos y culling para Mac</a> '
                    'o <a href="/es/guides/open-source-image-viewers-mac/">visores de imágenes de código abierto para Mac</a>.</p>'
                ),
                "howto": [],
                "faq": [
                    (
                        "FlowVision vs Flipic Lens: ¿cuál es mejor en macOS?",
                        "FlowVision es mejor si recorres carpetas principalmente en vista de cascada o cuadrícula junto con vídeos (o si usas macOS 11/12). Flipic Lens es mejor si haces doble clic en una foto para pasar con flechas, comprobar foco al 100 %/histogramas/punto AF, seleccionar sesiones RAW en discos externos y sincronizar estrellas XMP con Lightroom o Capture One.",
                    ),
                    (
                        "¿FlowVision es gratis y de código abierto para macOS?",
                        "Sí. FlowVision es gratuito y de código abierto bajo licencia GPL-3.0, y el visor principal y las herramientas de selección de Flipic Lens son gratuitos y de código abierto bajo licencia MIT.",
                    ),
                    (
                        "¿FlowVision admite archivos RAW de cámara y vídeo en macOS?",
                        "Sí. FlowVision admite formatos RAW de cámara y reproduce vídeos directamente en su explorador de carpetas de macOS. Flipic Lens también abre más de 20 formatos RAW y vídeos MP4/MOV en secuencia, añadiendo rotación sin pérdidas de 90° sincronizada en parejas JPG+RAW y caché SSD para discos externos.",
                    ),
                    (
                        "¿Hay una alternativa a FlowVision en macOS para seleccionar fotos con las teclas de flecha?",
                        "Flipic Lens es la alternativa open source más cercana en macOS si prefieres seleccionar foto a foto con flechas en lugar de una cuadrícula en cascada: doble clic en cualquier foto, paso con ← →, mantener 0 para 100 % y puntuación 1–5 en XMP estándar.",
                    ),
                    (
                        "¿Puedo usar FlowVision y Flipic Lens sobre las mismas carpetas de fotos?",
                        "Sí. Ninguna de las dos aplicaciones importa tus fotos a una base de datos propietaria; ambas leen directamente tus carpetas del Finder.",
                    ),
                ],
            },
            {
                "path": "/es/guides/read-iptc-caption-mac/",
                "short": "Leer pies de foto IPTC en Mac",
                "title": "Cómo leer un pie de foto IPTC en un Mac",
                "title_suffix": True,
                "desc": (
                    "El pie de foto se guarda en el campo IPTC Description del archivo. Cómo localizarlo en "
                    "Vista Previa, leerlo en Flipic Lens y traducirlo en local en Mac."
                ),
                "summary": "Dónde se almacena el pie de foto IPTC y cómo leerlo y traducirlo en Mac",
                "published": "2026-11-14",
                "updated": UPDATED,
                "body": (
                    "<p>Un pie de foto redactado para una imagen se almacena dentro del propio archivo, en un campo de metadatos que "
                    "el estándar IPTC Photo Metadata denomina <em>Description</em>. En un Mac puedes consultarlo en el Inspector de "
                    "Vista Previa, o abrir la foto en Flipic Lens y pulsar <kbd>I</kbd> para ver el pie de foto arriba del todo en el "
                    "panel de información de foto.</p>\n"
                    "<h2>Dónde se guarda el pie de foto</h2>\n"
                    '<p>La especificación IPTC define <em>Description</em> como «una descripción textual, incluidos pies de foto, de la imagen» '
                    "y etiqueta el campo como <em>Caption/Description</em>. En XMP se guarda como <code>dc:description</code>; en el formato "
                    'anterior IIM corresponde a <code>2:120 Caption/Abstract</code> (<a href="https://iptc.org/std/photometadata/specification/IPTC-PhotoMetadata-2025.1.html#description">IPTC Photo Metadata Standard 2025.1, Description</a>).</p>\n'
                    "<p><em>Headline</em> (titular) es un campo independiente junto al anterior, definido como «una breve sinopsis del pie de foto», "
                    'y la especificación aclara que <em>Headline</em> no equivale a <em>Title</em> (<a href="https://iptc.org/std/photometadata/specification/IPTC-PhotoMetadata-2025.1.html#headline">Headline</a>). '
                    'Ambos forman parte de IPTC Core, uno de los dos esquemas del estándar; el otro es IPTC Extension (<a href="https://iptc.org/standards/photo-metadata/iptc-standard/">IPTC Photo Metadata Standard</a>).</p>\n'
                    "<h2>Cómo buscarlo en Vista Previa</h2>\n"
                    "<p>La guía de Vista Previa de Apple describe la ventana Inspector como el lugar donde ver datos de una imagen "
                    "«como el tamaño del archivo, el nombre del autor y la resolución de la imagen». Abre la foto en Vista Previa y "
                    "pulsa el botón Información en la barra de herramientas. Entre las pestañas del Inspector, «Más información» sirve "
                    "para ver datos de la imagen en distintos formatos y el lugar donde se tomó, mientras que el inspector de Palabras "
                    'clave muestra las palabras clave asignadas (<a href="https://support.apple.com/guide/preview/view-information-about-pdfs-and-images-prvw9c94f0a4/mac">Ver información sobre archivos PDF e imágenes en Vista Previa</a>).</p>\n'
                    "<p>La página de Apple no enumera cada campo concreto, así que revisa las secciones de «Más información» para localizar la descripción dentro de tu archivo.</p>\n"
                    "<h2>Cómo leerlo en Flipic Lens</h2>\n"
                    "<ol>"
                    "<li>Abre la foto en Flipic Lens. Las teclas de flecha recorren el resto de la carpeta.</li>"
                    "<li>Pulsa <kbd>I</kbd> para abrir el panel de información de foto. El titular (IPTC Headline) y el pie de foto (IPTC Description) guardados en el archivo aparecen en la parte superior, seguidos de autor, crédito, copyright, ubicación y palabras clave.</li>"
                    "<li>Pulsa <kbd>⇧I</kbd>, o usa el control en la esquina superior derecha del panel, para alternar entre Básico y Todo.</li>"
                    "</ol>\n"
                    "<p>La vista Todo se organiza en seis grupos: Descripción, Crédito y derechos, Captura, Imagen, Ubicación y "
                    "Archivo. Incluye el modelo de color, la orientación, la resolución y la referencia de transmisión de agencia. "
                    "El texto del panel se puede seleccionar y copiar, y los enlaces dentro de un pie de foto son clicables. Todo esto "
                    "está incluido en la versión gratuita.</p>\n"
                    "<h2>Traducir un pie de foto</h2>\n"
                    "<p>Cuando el pie de foto está en un idioma distinto al de la interfaz, aparece un botón <strong>Traducir</strong> "
                    "justo debajo. La traducción se muestra bajo el texto original sin reemplazarlo.</p>\n"
                    "<p>Flipic Lens utiliza la traducción integrada de macOS: se ejecuta en tu propio Mac y el texto no se envía a "
                    "ningún servidor. La primera vez que traduzcas desde un idioma, macOS te pedirá descargar ese paquete de idioma. "
                    "La traducción de pies de foto requiere macOS 15 o posterior.</p>\n"
                    "<p>Si quieres traducir automáticamente todos los pies de foto sin hacer clic, activa "
                    "<strong>Ajustes › Visualización › Traducir automáticamente los pies de foto</strong> (desactivado por defecto).</p>\n"
                    "<h2>Lectura, no edición</h2>\n"
                    '<p><a href="/es/">Flipic Lens</a> lee los metadatos IPTC, pero no edita pies de foto ni otros campos de metadatos. '
                    "Para escribir un pie de foto, cambiar el aviso de copyright o añadir palabras clave, utiliza un editor de "
                    "metadatos, un explorador de activos con herramientas IPTC o una app de ingesta y entrega. La "
                    '<a href="/es/compare/">comparativa de visores de fotos y culling para Mac</a> indica qué aplicaciones cubren esa tarea.</p>'
                ),
                "howto": [
                    "Abre la foto en Flipic Lens",
                    "Pulsa I para abrir el panel de información de foto; el titular y el pie de foto del archivo aparecen arriba",
                    "Pulsa ⇧I para alternar el panel entre Básico y Todo",
                    "Si el pie de foto está en otro idioma, haz clic en Traducir justo debajo (macOS 15 o posterior)",
                ],
                "faq": [
                    (
                        "¿Dónde se guarda el pie de foto de una imagen?",
                        "En los metadatos del archivo, dentro del campo IPTC Description (etiquetado como Caption/Description). En XMP se almacena como dc:description y en el formato clásico IIM como 2:120 Caption/Abstract.",
                    ),
                    (
                        "¿Cómo ver la descripción o pie de foto en los metadatos en Mac?",
                        "En Vista Previa, abre la foto, pulsa el botón Información en la barra de herramientas para abrir el Inspector y busca en Más información. En Flipic Lens basta pulsar I para ver el pie de foto arriba del panel de información.",
                    ),
                    (
                        "¿Puede Flipic Lens editar el pie de foto?",
                        "No. Lee los datos IPTC pero no los modifica. Para editar pies de foto necesitas una herramienta que escriba metadatos IPTC.",
                    ),
                    (
                        "¿Se envía el texto a un servidor al traducir el pie de foto?",
                        "No. Emplea la traducción integrada de macOS y se ejecuta localmente en tu Mac. La primera vez que traduzcas desde un idioma, macOS te pedirá descargarlo. Requiere macOS 15 o posterior.",
                    ),
                    (
                        "¿Leer pies de foto IPTC es una función Pro?",
                        "No. El panel de información de foto, la lectura de pies de foto IPTC y su traducción forman parte de la versión gratuita.",
                    ),
                ],
            },
            {
                "path": "/es/guides/view-raw-files-mac/",
                "short": "Ver archivos RAW en Mac",
                "title": "Cómo ver archivos RAW rápidamente en un Mac",
                "title_suffix": True,
                "desc": (
                    "Explora una carpeta de archivos RAW en Mac con las teclas de flecha, comprueba el enfoque al 100 %, "
                    "puntúa de 1 a 5 en XMP y gestiona parejas RAW+JPG."
                ),
                "summary": "Abre una carpeta de archivos RAW, recorre con flechas y comprueba el enfoque",
                "published": "2026-11-07",
                "updated": UPDATED,
                "body": (
                    "<p>Copia tus archivos RAW a una carpeta en el Mac, abre esa carpeta en Flipic Lens, haz doble clic en cualquier "
                    "foto y muévete por toda la sesión con <kbd>←</kbd> <kbd>→</kbd>. No hay paso de importación ni catálogo. Flipic "
                    "Lens abre los formatos RAW de cámara habituales, incluidos ARW, CR2, CR3, NEF, RAF y DNG.</p>\n"
                    "<h2>Vista Rápida o un visor de carpetas</h2>\n"
                    "<p>Vista Rápida (Quick Look) sirve para echar un vistazo a unos pocos archivos: los seleccionas en el Finder, "
                    "pulsas <kbd>Espacio</kbd> y usas las flechas para recorrer esa selección. Va bien cuando ya sabes qué archivos "
                    "quieres abrir, pero su límite es que solo recorre la selección, no la carpeta entera.</p>\n"
                    "<p>Además, Vista Rápida es pasajera: en cuanto cierras la ventana pierdes el punto donde ibas. Un visor de "
                    "carpetas mantiene la sesión abierta para retomar exactamente en la misma foto tras una pausa.</p>\n"
                    "<p>Un visor de carpetas encaja cuando quieres empezar en una foto y seguir adelante. Flipic Lens lee la carpeta "
                    "tal cual está, así que la siguiente foto es la que sigue en la carpeta y no la siguiente que seleccionaste "
                    '(las opciones con Vista Previa y Vista Rápida están en <a href="/es/guides/mac-preview-next-image/">cómo pasar a la siguiente foto en Mac</a>). '
                    "Puedes ordenar por nombre, fecha de captura, fecha de modificación o tamaño.</p>\n"
                    "<h2>Comprueba el enfoque antes de puntuar</h2>\n"
                    "<p>Apunta a los ojos o a cualquier detalle y mantén pulsado <kbd>0</kbd> para ampliar al 100 % en ese punto; "
                    "suelta para volver al encuadre completo. Pulsa <kbd>I</kbd> para consultar cámara, objetivo, velocidad de "
                    "obturación, apertura, ISO y fecha de captura. Cuando dos fotos se parezcan mucho, pulsa <kbd>C</kbd> para "
                    "comparar dos lado a lado, o <kbd>⇧C</kbd> para ver cuatro.</p>\n"
                    "<p>Si disparas en ráfaga, comparar dos tomas juntas evita ir y venir intentando recordar la anterior. La vista "
                    "comparativa sincroniza el zoom y el encuadre, justo lo que hace falta para comparar ojos y expresiones.</p>\n"
                    "<p>Luego puntúa con <kbd>1</kbd>–<kbd>5</kbd> y marca las elegidas con <kbd>P</kbd>. Las valoraciones se escriben "
                    "en XMP estándar: dentro del archivo en JPEG, HEIC y TIFF, y en un archivo sidecar <code>.xmp</code> con el mismo "
                    "nombre para RAW propietarios. El archivo RAW original permanece intacto.</p>\n"
                    f'<figure><img class="shot" src="{SHOTS}zoom.webp" alt="Zoom al 100 % bajo el puntero en Flipic Lens para comprobar el enfoque" width="1440" height="900" loading="lazy" decoding="async">'
                    "<figcaption>Mantén 0 para comprobar el enfoque; suelta para ajustar a la ventana.</figcaption></figure>\n"
                    "<h2>Una rutina sencilla para archivos RAW</h2>\n"
                    "<ol>"
                    "<li>Copia la tarjeta a una carpeta. Todavía no renombres nada.</li>"
                    '<li>Abre la carpeta en <a href="/es/">Flipic Lens</a> y recorre desde la primera toma manteniendo <kbd>0</kbd> sobre todo lo que parezca ligeramente blando.</li>'
                    "<li>Puntúa las buenas de <kbd>1</kbd> a <kbd>5</kbd>, marca con <kbd>P</kbd> las que vas a revelar y después ocúpate de los descartes.</li>"
                    "</ol>\n"
                    "<h2>RAW y JPG con el mismo nombre</h2>\n"
                    "<p>Si tu cámara guarda a la vez un RAW y un JPG, la versión gratuita los muestra como dos fotos, pero los trata "
                    "como pareja al puntuar, borrar, mover o exportar, y el Modo limpieza los cuenta como una sola toma. La versión "
                    "Pro permite combinar la pareja en una sola foto y pulsar <kbd>V</kbd> para alternar entre el RAW y el JPG.</p>\n"
                    '<p>Para revisar una ráfaga, mira <a href="/es/guides/compare-photos-side-by-side-mac/">cómo comparar fotos similares lado a lado en Mac</a>. '
                    "Para establecer Flipic Lens como visor predeterminado, abre Ajustes (<kbd>⌘,</kbd>) y pulsa Establecer como "
                    "visor predeterminado: se asocian a la vez los formatos de imagen habituales y los RAW de cámara.</p>\n"
                    '<p>Si estás comparando opciones, consulta <a href="/es/guides/open-source-image-viewers-mac/">visores de imágenes de código abierto para Mac</a>. '
                    'Si vas a seleccionar una sesión completa, revisa <a href="/es/guides/cull-photos-on-mac/">cómo seleccionar cientos de fotos de eventos en Mac</a>.</p>'
                ),
                "howto": [],
                "faq": [
                    (
                        "¿Ver un archivo RAW modifica el archivo original?",
                        "No. Visualizarlo solo lo lee. En archivos RAW propietarios las valoraciones se escriben en un archivo sidecar .xmp con el mismo nombre, sin tocar el RAW.",
                    ),
                    (
                        "¿Puedo ver RAW y JPG como una sola foto?",
                        "La versión gratuita muestra ambos archivos pero los trata en pareja al puntuar, borrar, mover y exportar. La versión Pro puede fusionar la pareja en una sola entrada y alternar con la tecla V.",
                    ),
                    (
                        "¿Qué formatos RAW abre Flipic Lens?",
                        "Los RAW de cámara más comunes, incluidos ARW, CR2, CR3, NEF, RAF y DNG. En general también abre otros formatos RAW que macOS pueda decodificar.",
                    ),
                ],
            },
            {
                "path": "/es/guides/irfanview-for-mac/",
                "short": "Alternativas a IrfanView para Mac",
                "title": "IrfanView para Mac: alternativas gratuitas y nativas",
                "title_suffix": True,
                "desc": (
                    "IrfanView y Honeyview solo existen para Windows. Si pasaste a Mac y echas de menos "
                    "las teclas de flecha y el zoom con rueda, prueba Flipic Lens o XnView MP."
                ),
                "summary": "No existe versión oficial para Mac; elige alternativa según tacto y necesidades",
                "published": "2026-12-13",
                "updated": UPDATED,
                "body": (
                    "<p>IrfanView, Honeyview y el visor Fotos de Windows comparten la misma lógica: abres una imagen, pasas las demás "
                    "con las teclas de flecha y haces zoom con la rueda del ratón. Vista Previa en Mac no funciona así, y suele ser lo "
                    "primero que echan en falta quienes migran desde Windows.</p>\n"
                    "<h2>¿Existe IrfanView para Mac?</h2>\n"
                    "<p>No. IrfanView solo ofrece soporte oficial para Windows, y Honeyview de Bandisoft también es exclusivo de "
                    "Windows. Cualquier descarga anunciada como «IrfanView para Mac» es o bien otra aplicación distinta o la versión "
                    "de Windows empaquetada con Wine, así que conviene tener cuidado con instaladores no oficiales.</p>\n"
                    "<h2>Alternativas que funcionan de forma nativa en Mac</h2>\n"
                    f'<p><strong><a href="/es/">Flipic Lens</a></strong>: gratuito y de código abierto, descarga de unos {SIZE}. Haz '
                    "doble clic en una foto y recorre toda la carpeta con <kbd>←</kbd> <kbd>→</kbd>; la rueda del ratón hace zoom por "
                    "defecto y <kbd>0</kbd> amplía al 100 % justo bajo el puntero. Todos los atajos se pueden reasignar y, si invertiste "
                    "la rueda con Mos, puedes invertir también la dirección del zoom.</p>\n"
                    "<p><strong>XnView MP</strong>: visor y organizador multiplataforma muy completo, gratuito para uso personal; "
                    "excelente para conversiones exigentes y metadatos, aunque con una interfaz más cargada.</p>\n"
                    "<p><strong>qView</strong>: visor minimalista de código abierto que muestra poco más que la imagen; muy pocas "
                    "funciones por decisión de diseño.</p>\n"
                    "<h2>Cosas que funcionan distinto en Mac</h2>\n"
                    "<ul>"
                    "<li><strong>Visor predeterminado:</strong> haz clic en Establecer como visor predeterminado en los Ajustes de Flipic Lens.</li>"
                    "<li><strong>Borrar archivos:</strong> <kbd>⌘⌫</kbd> traslada la foto a la papelera; la tecla Borrar por sí sola no la elimina.</li>"
                    "<li><strong>Dirección de desplazamiento:</strong> macOS usa desplazamiento natural, inverso al de Windows; puedes cambiarlo en Ajustes del Sistema o solo para el ratón con Mos.</li>"
                    "</ul>\n"
                    '<p>Si lo que buscas es recuperar el paso con flechas desde el Finder, consulta también <a href="/es/guides/mac-preview-next-image/">cómo pasar a la siguiente foto en Vista Previa de Mac</a> '
                    'o revisa la <a href="/es/compare/">comparativa completa de visores de fotos para Mac</a>.</p>\n'
                    f'<figure><img class="shot" src="{SHOTS}zoom.webp" alt="Flipic Lens haciendo zoom al 100 % bajo el puntero" width="1440" height="900" loading="lazy" decoding="async">'
                    "<figcaption>Mantén 0 para ampliar al 100 % bajo el puntero; suelta para ajustar a ventana.</figcaption></figure>"
                ),
                "howto": [],
                "faq": [
                    (
                        "¿Existe una versión oficial de IrfanView o Honeyview para macOS?",
                        "No. Tanto IrfanView como Honeyview solo existen oficialmente para Windows. Para una experiencia fluida y segura en macOS conviene usar un visor nativo como Flipic Lens, XnView MP o qView.",
                    ),
                    (
                        "¿Qué visor gratuito para Mac se parece más a IrfanView en manejo con teclado y ratón?",
                        "Flipic Lens reproduce ese flujo directamente en Mac: abres una foto con doble clic, recorres toda la carpeta con ← →, haces zoom con la rueda del ratón o manteniendo 0 al 100 % y puedes personalizar todos los atajos.",
                    ),
                    (
                        "¿Por qué la tecla Suprimir/Borrar no elimina fotos en Mac como en Windows?",
                        "En macOS el atajo estándar para mover archivos a la papelera es ⌘⌫ (Comando + Retroceso) para evitar borrados accidentales; además, en Flipic Lens puedes deshacer el borrado al instante con ⌘Z.",
                    ),
                ],
            },
            {
                "path": "/es/guides/batch-convert-heic-to-jpg-mac/",
                "short": "Convertir HEIC a JPG por lotes",
                "title": "Cómo convertir fotos HEIC a JPG por lotes en Mac",
                "title_suffix": True,
                "desc": (
                    "Cuatro formas gratuitas de convertir fotos HEIC de iPhone a JPG por lotes en Mac: "
                    "Acción rápida del Finder, Vista Previa, el comando sips o Flipic Lens."
                ),
                "summary": "Acción rápida del Finder, Vista Previa, sips o una carpeta entera a la vez",
                "published": "2026-12-13",
                "updated": UPDATED,
                "body": (
                    "<p>Los iPhone guardan las fotos en formato HEIC: archivos ligeros, pero muchos PC con Windows, formularios web y "
                    "programas antiguos no pueden abrirlos. Tu Mac puede convertirlos sin software de pago; la diferencia está en "
                    "cuántos archivos quieras procesar de una vez y en cuántos clics.</p>\n"
                    "<h2>1. Finder: Convertir imagen</h2>\n"
                    "<ol>"
                    "<li>Selecciona los archivos HEIC en el Finder.</li>"
                    "<li>Haz Control-clic y elige Acciones rápidas › Convertir imagen.</li>"
                    "<li>Elige JPEG y Tamaño real, y pulsa Convertir a JPEG.</li>"
                    "</ol>\n"
                    "<p>Los JPG se guardan junto a los originales. Viene integrado desde macOS 12 y resulta muy práctico para unas cuantas decenas de archivos.</p>\n"
                    "<h2>2. Exportar desde Vista Previa</h2>\n"
                    "<p>Abre las fotos juntas en Vista Previa, selecciona todas las miniaturas en la barra lateral, elige "
                    "Archivo › Exportar las imágenes seleccionadas… y ajusta el formato a JPEG en Opciones.</p>\n"
                    "<h2>3. El comando sips en Terminal</h2>\n"
                    '<pre><code>mkdir -p jpg &amp;&amp; for f in *.HEIC *.heic; do [ -e "$f" ] &amp;&amp; sips -s format jpeg "$f" --out "jpg/${f%.*}.jpg"; done</code></pre>\n'
                    "<p>Ejecútalo dentro de la carpeta de fotos. Los resultados se guardan en una subcarpeta <code>jpg</code> y "
                    "funciona sin problemas incluso con miles de archivos.</p>\n"
                    "<h2>4. Flipic Lens: toda una carpeta de una sola vez</h2>\n"
                    "<ol>"
                    '<li>Abre la carpeta en <a href="/es/">Flipic Lens</a>.</li>'
                    "<li>Elige Herramientas › Conversión por lotes o pulsa <kbd>⇧⌘C</kbd>.</li>"
                    "<li>Selecciona JPEG, ajusta la calidad e inicia la conversión.</li>"
                    "</ol>\n"
                    f'<figure><img class="shot" src="{SHOTS}convert.webp" alt="Cuadro de conversión por lotes de Flipic Lens con JPEG, PNG y HEIC" width="1440" height="900" loading="lazy" decoding="async">'
                    "<figcaption>Los archivos convertidos se guardan en una subcarpeta; los originales quedan intactos.</figcaption></figure>"
                ),
                "howto": [
                    "Abre la carpeta en Flipic Lens",
                    "Elige Herramientas › Conversión por lotes (⇧⌘C)",
                    "Selecciona JPEG, ajusta la calidad e inicia la conversión",
                ],
                "faq": [
                    (
                        "¿Se modifican o borran mis archivos HEIC originales al convertirlos a JPG?",
                        "No. Tanto la acción rápida del Finder como el comando sips y la conversión por lotes de Flipic Lens generan archivos JPG nuevos y dejan intactos los HEIC originales.",
                    ),
                    (
                        "¿Qué método conviene más si tengo cientos o miles de fotos HEIC?",
                        "Para unas decenas de fotos la acción rápida del Finder es suficiente. Para cientos o miles de archivos conviene usar la conversión por lotes de Flipic Lens (⇧⌘C, con carpeta de destino, calidad ajustable y barra de progreso cancelable) o el comando sips en Terminal.",
                    ),
                    (
                        "¿La conversión por lotes en Flipic Lens es gratuita?",
                        "Sí. Convertir una carpeta entera a JPEG, PNG o HEIC con ⇧⌘C forma parte de las herramientas gratuitas de Flipic Lens.",
                    ),
                ],
            },
            {
                "path": "/es/guides/check-focus-histogram-zebra-mac/",
                "short": "Histograma, focus peaking y punto AF",
                "title": "Comprobar focus peaking, punto AF de cámara, histograma y recorte en Mac",
                "title_suffix": True,
                "desc": (
                    "Revisa gratis en Mac el histograma RGB (H), cebras de recorte (J), focus peaking (K) "
                    "y el punto AF de cámara (A) antes de importar tus fotos en Lightroom."
                ),
                "summary": "Inspecciona exposición y foco con H/J/K/A antes de importar en Lightroom",
                "published": "2026-11-23",
                "updated": UPDATED,
                "body": (
                    "<p>Revisar una sesión mirando solo miniaturas deja pasar fotos ligeramente desenfocadas por delante y altas luces "
                    "quemadas irrecuperables directo a tu catálogo de edición. Importarlo todo en Lightroom solo para comprobar "
                    'exposición y nitidez hace perder tiempo. Con <a href="/es/">Flipic Lens</a>, pulsa <kbd>H</kbd>, <kbd>J</kbd>, '
                    "<kbd>K</kbd> o <kbd>A</kbd> dentro del visor de carpetas para hacer una inspección técnica completa: las cuatro "
                    "capas son gratuitas.</p>\n"
                    f'<figure><img class="shot" src="{SHOTS}inspect-suite-en.webp" alt="Suite de inspección en visor único de Flipic Lens con histograma RGB, cebras rojas de altas luces, focus peaking en cian y recuadro verde del punto AF de cámara" width="1440" height="900" loading="lazy" decoding="async">'
                    "<figcaption>Histograma RGB en vivo (H), cebras de recorte de altas luces (J), focus peaking en cian (K) y retícula del punto AF de la cámara (A) directamente sobre una carpeta de fotos.</figcaption></figure>\n"
                    "<h2>Cuatro capas de inspección con una sola tecla</h2>\n"
                    "<table><thead><tr><th>Tecla</th><th>Capa</th><th>Cómo ayuda durante la selección</th></tr></thead><tbody>\n"
                    "<tr><td><kbd>H</kbd></td><td>Histograma RGB y de luminancia en vivo</td><td>Muestra las curvas RGB y de luminancia junto con el porcentaje exacto de sombras (<code>S %</code>) y altas luces (<code>H %</code>) recortadas, para que el brillo de la pantalla no engañe tu juicio.</td></tr>\n"
                    "<tr><td><kbd>J</kbd></td><td>Cebras de recorte de altas luces y sombras</td><td>Pinta las altas luces quemadas con rayas diagonales rojas y las sombras empastadas en azul: detectas al instante vestidos de novia, cielos o nieve sin detalle.</td></tr>\n"
                    "<tr><td><kbd>K</kbd></td><td>Focus peaking</td><td>Resalta en cian los bordes más nítidos de alto contraste para ver de inmediato en una ráfaga si el foco cayó en el ojo, la oreja o el fondo.</td></tr>\n"
                    "<tr><td><kbd>A</kbd></td><td>Retícula del punto AF de la cámara</td><td>Superpone el recuadro de enfoque automático registrado por la cámara al disparar para distinguir un fallo de AF de la trepidación por movimiento.</td></tr>\n"
                    "</tbody></table>\n"
                    "<h2>Metadatos de punto AF compatibles</h2>\n"
                    "<p>Flipic Lens lee metadatos AF estándar y específicos de cámara, y mantiene todas las capas alineadas incluso cuando giras fotos 90°:</p>\n"
                    "<ul>"
                    "<li>EXIF estándar <code>SubjectArea</code></li>"
                    "<li>XMP <code>mwg-rs:Regions</code></li>"
                    "<li>MakerNotes de Sony (posición de enfoque <code>0x2027</code>)</li>"
                    "<li>MakerNotes de Fujifilm (coordenadas de píxel de enfoque <code>0x1023</code>)</li>"
                    "</ul>\n"
                    "<h2>Combínalo con zoom al 100 % y comparación múltiple</h2>\n"
                    "<ul>"
                    "<li><strong>Mantén <kbd>0</kbd>:</strong> sitúa el puntero sobre el recuadro verde de AF o el ojo del sujeto y mantén <kbd>0</kbd> para ampliar al 100 % bajo el puntero; suelta para volver a encuadrar.</li>"
                    '<li><strong>Comparación lado a lado (<kbd>C</kbd> / <kbd>⇧C</kbd>):</strong> coloca 2 o 4 tomas juntas con zoom y encuadre sincronizados. Para ráfagas largas, la <a href="/es/pro/">Mesa de trabajo Pro</a> compara hasta 9 fotos a la vez con tarjeta de Información de foto e histograma RGB siguiendo a la toma activa.</li>'
                    "<li><strong>Orden rápido (<kbd>⇅</kbd>) y paso con rueda en la tira inferior:</strong> cambia el criterio de orden desde la esquina superior derecha y desplázate con la rueda del ratón sobre la tira inferior para avanzar con suavidad.</li>"
                    "</ul>\n"
                    '<p>Consulta también <a href="/es/guides/view-raw-files-mac/">cómo ver archivos RAW rápidamente en Mac</a> y '
                    '<a href="/es/guides/compare-photos-side-by-side-mac/">cómo comparar fotos similares lado a lado</a>.</p>'
                ),
                "howto": [
                    "Haz doble clic en cualquier archivo RAW o JPEG de tu carpeta de sesión para abrirlo en Flipic Lens",
                    "Pulsa H para ver el histograma RGB/luminancia en vivo y J para las cebras rojas y azules de recorte en luces y sombras",
                    "Pulsa K para el focus peaking en cian y A para superponer el recuadro del punto AF registrado por la cámara",
                    "Apunta al sujeto y mantén 0 para verificar nitidez al 100 %, luego puntúa las elegidas de 1 a 5 (guardado en XMP compatible con Lightroom)",
                ],
                "faq": [
                    (
                        "¿El histograma, el focus peaking, los avisos de recorte y el punto AF son gratis?",
                        "Sí. Las cuatro capas de inspección del visor individual (H, J, K y A) son completamente gratuitas y forman parte del núcleo open source.",
                    ),
                    (
                        "¿Funcionan con archivos RAW de cámara?",
                        "Sí. El histograma, las cebras y el focus peaking se calculan al vuelo sobre la imagen mostrada, y la retícula AF lee EXIF y MakerNotes de Sony o Fujifilm directamente de la cabecera del RAW sin modificar el archivo.",
                    ),
                    (
                        "¿Por qué pulsar A no muestra ningún recuadro AF en algunas fotos?",
                        "Las tomas con enfoque manual, ciertos modelos de cámara o las imágenes exportadas sin MakerNotes no guardan coordenadas AF. Flipic Lens omite el recuadro en lugar de adivinar; en esos casos usa focus peaking (K) y mantén 0 al 100 %.",
                    ),
                    (
                        "¿Ralentizan estas capas el paso rápido con las teclas de flecha?",
                        "No. El cálculo de las capas corre de forma asíncrona fuera del hilo principal y cancela de inmediato las fotos anteriores si sigues pasando rápido.",
                    ),
                ],
            },
            {
                "path": "/es/guides/compare-photos-side-by-side-mac/",
                "short": "Comparar fotos lado a lado",
                "title": "Cómo comparar fotos similares lado a lado en Mac",
                "title_suffix": True,
                "desc": (
                    "Compara dos o cuatro fotos parecidas lado a lado en Mac, con zoom y encuadre sincronizados, "
                    "para revisar enfoque y expresiones antes de elegir la mejor toma."
                ),
                "summary": "Dos o cuatro fotogramas a la vez, con zoom y desplazamiento sincronizados",
                "published": "2026-11-07",
                "updated": UPDATED,
                "body": (
                    f'<img class="shot" src="{SHOTS}compare-focus-en.webp" alt="Dos tomas del mismo cisne lado a lado en Flipic Lens ampliadas en el mismo punto: la izquierda está nítida y la derecha desenfocada" width="1600" height="1075" fetchpriority="high">\n'
                    '<p>Para comparar fotos lado a lado en Mac, pulsa <kbd>C</kbd> en <a href="/es/">Flipic Lens</a>: dos tomas se '
                    "colocan una junto a otra con el mismo zoom, de modo que la que perdió el foco salta a la vista, como en el panel "
                    "derecho de arriba.</p>\n"
                    "<p>Abre la carpeta en Flipic Lens, busca la primera toma que quieras comparar y pulsa <kbd>C</kbd> para poner dos "
                    "fotos lado a lado, o <kbd>⇧C</kbd> para comparar cuatro a la vez. Al hacer zoom o arrastrar se mueven todos los "
                    "paneles a la par por defecto, así que miras exactamente la misma zona en cada fotograma.</p>\n"
                    "<h2>¿Dos o cuatro fotos?</h2>\n"
                    "<p>Dos funcionan muy bien al decidir entre las dos últimas finalistas de una ráfaga: una puede tener el ojo más "
                    "nítido y la otra una expresión más natural. Cuatro resultan útiles un paso antes, cuando tienes una ráfaga corta "
                    "de disparos parecidos y quieres ver toda la secuencia antes de filtrar.</p>\n"
                    "<p>Una buena costumbre es comparar primero y puntuar después. Si puntúas una toma antes de mirar la siguiente, es "
                    "fácil quedarse con la primera por inercia en vez de haber elegido realmente la mejor.</p>\n"
                    "<p>La vista comparativa está pensada para decidir, no para editar: no fusiona archivos ni crea copias nuevas. "
                    "Sigues viendo los originales de la carpeta y puedes puntuar o borrar desde esa misma ventana.</p>\n"
                    "<h2>Cómo comprobar el enfoque entre varias tomas</h2>\n"
                    "<p>Pulsa <kbd>0</kbd> para ampliar al 100 % bajo el puntero. Como los paneles permanecen sincronizados, ves la "
                    "misma zona en cada foto. Si un panel necesita un pequeño ajuste sin mover los demás, mantén pulsada "
                    "<kbd>⌥</kbd> mientras lo arrastras. Pulsa <kbd>⇧L</kbd> para desactivar la sincronización y vuelve a pulsarlo "
                    "para activarla de nuevo.</p>\n"
                    "<p>Usa <kbd>←</kbd> <kbd>→</kbd> para avanzar por la carpeta y cargar otra pareja o grupo. Cuando encuentres una "
                    "foto elegida, puntúala de <kbd>1</kbd> a <kbd>5</kbd> o márcala con <kbd>P</kbd>. Pulsa <kbd>⌘⌫</kbd> para "
                    "enviar un descarte a la papelera.</p>\n"
                    "<h2>Una rutina sencilla de comparación</h2>\n"
                    "<ol>"
                    "<li>Abre la carpeta y sitúate en la primera foto de una ráfaga corta.</li>"
                    "<li>Pulsa <kbd>C</kbd> para dos o <kbd>⇧C</kbd> para cuatro, y luego pulsa <kbd>0</kbd> para comprobar los ojos.</li>"
                    "<li>Puntúa la elegida, avanza con <kbd>→</kbd> y repite con la siguiente serie.</li>"
                    "</ol>\n"
                    "<h2>Cuándo resulta más útil comparar lado a lado</h2>\n"
                    "<p>Ayuda muchísimo en ráfagas donde la diferencia es un parpadeo, un ligero giro de cabeza o un foco que cayó en "
                    "la oreja en vez del ojo. Mirar una foto cada vez hace difícil retener esos matices en la memoria; dos paneles con "
                    "el mismo zoom los vuelven evidentes.</p>\n"
                    "<p>También brilla con secuencias de fotos de grupo, donde buscas el fotograma en que todos salen con los ojos "
                    "abiertos y nadie está medio girado. Cuatro paneles bastan para la mayoría de series cortas; en secuencias largas "
                    "es más cómodo pasar y puntuar primero.</p>\n"
                    "<p>La comparación lado a lado es gratuita, igual que visualizar, puntuar, marcar, filtrar, exportar y el Modo "
                    'limpieza. Si buscas la rutina completa de descarte alrededor de esta vista, consulta <a href="/es/guides/cull-photos-on-mac/">cómo seleccionar cientos de fotos de eventos en Mac</a>. '
                    'Para el trabajo con RAW, mira <a href="/es/guides/view-raw-files-mac/">cómo ver archivos RAW rápidamente en Mac</a>, '
                    'y para ver más opciones, <a href="/es/guides/open-source-image-viewers-mac/">visores de imágenes de código abierto para Mac</a>.</p>'
                ),
                "howto": [],
                "faq": [
                    (
                        "¿La comparación lado a lado es gratuita?",
                        "Sí, junto con la visualización, valoraciones, marcas, filtros, exportación y el Modo limpieza.",
                    ),
                    (
                        "¿Puedo comparar más de dos fotos a la vez?",
                        "Pulsa C para comparar dos fotos o ⇧C para ver cuatro al mismo tiempo.",
                    ),
                    (
                        "¿Por qué se movió solo uno de los paneles?",
                        "Mantener Opción (⌥) permite ajustar un panel de forma independiente; ⇧L desactiva y vuelve a activar la sincronización entre paneles.",
                    ),
                ],
            },
            {
                "path": "/es/guides/mac-photo-collage-maker-grid-freeform/",
                "short": "Collage de fotos y lienzo libre",
                "title": "Collage en Mac: cuadrículas, tiras largas y lienzo libre",
                "title_suffix": False,
                "desc": (
                    "Crea gratis cuadrículas y tiras largas sin pérdida, o usa el lienzo libre con cuadrículas locales "
                    "2×2/3×3, grupos ⌘G, fondos y autoguardado en Mac."
                ),
                "summary": "Cuadrículas, tiras largas, cuadrículas locales en lienzo libre y borradores guardados",
                "published": "2026-12-17",
                "updated": UPDATED,
                "body": (
                    "<p>La mayoría de apps de collage para consumo fuerzan tus fotos en plantillas rígidas o comprimen archivos de "
                    "40 MB hasta dejarlos con calidad web, mientras que suites como InDesign o Photoshop exigen decenas de pasos "
                    "solo para componer cuatro seleccionadas en la página de un álbum.</p>\n"
                    '<p><strong><a href="/es/">Flipic Lens</a></strong> integra el <strong>Estudio de collage</strong> '
                    "(Herramientas › Estudio de collage, con recuperación automática de borradores locales en <em>Collages recientes</em> "
                    "desde la versión 1.0.94), pensado directamente para la forma en que los fotógrafos maquetan y entregan series en Mac.</p>\n"
                    f'<figure><img class="shot" src="{SHOTS}collage-studio-en.webp" alt="Estudio de collage de Flipic Lens mostrando un fondo de papel, un grupo de cuadrícula local 2×2, controles de espaciado en píxeles, borde y alineación, y un elemento reutilizable en la caja de salidas" width="1600" height="1018" loading="lazy" decoding="async">'
                    "<figcaption>El lienzo libre permite hacer una selección en blanco sobre cuatro fotos, aplicar una cuadrícula local 2×2 sin mover el resto de capas, agrupar con ⌘G, ajustar espaciado y bordes en píxeles y guardar grupos reutilizables en la caja de salidas.</figcaption></figure>\n"
                    "<h2>Tres modos para tres flujos reales</h2>\n"
                    "<table><thead><tr><th>Modo</th><th>Ideal para</th><th>Funciones clave</th><th>Gratis / Pro</th></tr></thead><tbody>\n"
                    "<tr><td>Cuadrículas básicas</td><td>Carruseles, pruebas de 4 o 9 fotos, láminas equilibradas</td><td>Márgenes y separación exactos en píxeles, bordes finos en blanco o negro, radio de esquina, sombra suave</td><td>Gratis (incluye exportación a resolución completa)</td></tr>\n"
                    "<tr><td>Tira larga</td><td>Reportajes verticales, secuencias panorámicas, tiras horizontales</td><td>Unión vertical u horizontal, márgenes y huecos uniformes, resolución de salida sin pérdida</td><td>Gratis</td></tr>\n"
                    '<tr><td>Lienzo libre</td><td>Pliegos de boda, carteles con fondo propio, páginas con varias cuadrículas mixtas</td><td>Selección en blanco de varias fotos, cuadrícula local <code>2×2</code> / <code>3×2</code> / <code>3×3</code> o personalizada sobre un subconjunto, grupos <code>⌘G</code>, doble clic para encuadrar o sustituir dentro del marco, caja de salidas reutilizable, biblioteca local de fondos</td><td><a href="/es/pro/">Pro</a> (incluye prueba gratuita de 7 días)</td></tr>\n'
                    "</tbody></table>\n"
                    "<h2>Cómo mantiene el ritmo el lienzo libre sin estorbarte</h2>\n"
                    "<ol>\n"
                    "<li><strong>Aplica una cuadrícula solo a unas pocas fotos del lienzo:</strong> ¿Ya tienes un fondo y diez fotos "
                    "colocadas en la página? Arrastra una selección en blanco sobre cuatro de ellas y haz clic en <code>2×2</code> "
                    "(o en una propuesta inteligente como <em>1 principal + 3 detalles</em>). Solo esas cuatro encajan en un grupo "
                    "editable mientras el fondo y el resto de fotos permanecen intactos.</li>\n"
                    "<li><strong>Doble clic para encuadrar, ampliar o sustituir dentro de cualquier marco:</strong> El marco y el "
                    "recorte de la foto funcionan por separado: usa la rueda para hacer zoom, arrastra para reencuadrar o suelta una "
                    "foto de reemplazo directamente desde la caja de fotos manteniendo el borde, el radio y la geometría del marco.</li>\n"
                    "<li><strong>Agrupación, guías y distribución al estilo maquetación profesional:</strong> Agrupa y desagrupa con "
                    "<kbd>⌘G</kbd> / <kbd>⇧⌘G</kbd>, selecciona todo con <kbd>⌘A</kbd>, desplázate con <kbd>Espacio+Arrastrar</kbd>, "
                    "restablece la vista con <kbd>⌘0</kbd> y alinea o reparte con guías activas de separación idéntica.</li>\n"
                    "<li><strong>Caja de salidas reutilizable y autoguardado de borradores:</strong> Guarda cualquier pliego o grupo "
                    "terminado en la caja de salidas y arrástralo más tarde de vuelta como grupo editable en vivo, no como un mapa de "
                    "bits acoplado. Desde la versión 1.0.94, los borradores abiertos se guardan automáticamente en tu Mac entre "
                    "sesiones en <em>Collages recientes</em>, y vaciar la caja de salidas nunca rompe las exportaciones que usen esos recursos.</li>\n"
                    "</ol>\n"
                    '<p>¿Prefieres enviar las fotos elegidas directamente a una hoja múltiple o contacto en PDF? Prueba la '
                    '<a href="/es/guides/print-multiple-photos-one-page-contact-sheet-mac/">impresión por lotes y hojas de contactos PDF (⌘P)</a>, '
                    'o revisa primero tus descartes en <a href="/es/guides/cull-photos-on-mac/">cómo seleccionar fotos de eventos en Mac</a>.</p>'
                ),
                "howto": [
                    "Selecciona las fotos en el visor o en la Mesa de trabajo de Flipic Lens y abre Herramientas › Estudio de collage",
                    "Elige Cuadrículas básicas o Tira larga para crear gratis cuadrículas y tiras verticales u horizontales a resolución completa",
                    "Cambia a Lienzo libre (Pro / prueba de 7 días) para añadir fondos locales, convertir subconjuntos con selección en blanco en cuadrículas locales 2×2 o 3×3, agrupar con ⌘G y exportar sin pérdida",
                ],
                "faq": [
                    (
                        "¿Qué incluye gratis Estudio de collage frente a la versión Pro?",
                        "Las cuadrículas básicas, las tiras largas horizontales y verticales, el ajuste de bordes/espaciado en píxeles y la exportación a máxima resolución son gratuitos. Pro desbloquea el lienzo libre, las cuadrículas locales sobre subconjuntos, los grupos editables con ⌘G, la biblioteca local de fondos y la caja de salidas reutilizable; cada descarga empieza con una prueba gratuita de 7 días.",
                    ),
                    (
                        "¿Se conservan los collages sin terminar si cierro la ventana o salgo de Flipic Lens?",
                        "Sí. Desde la versión 1.0.94, Estudio de collage guarda cada diseño automáticamente en local para que puedas retomarlo desde Collages recientes con posiciones, recortes, grupos y fondos intactos.",
                    ),
                    (
                        "¿Puedo añadir mi propia carpeta de fondos a la biblioteca local de fondos?",
                        "Sí. Haz clic en + Añadir carpeta o + Añadir imagen en la pestaña Biblioteca de fondos; Flipic Lens guarda un marcador persistente para que macOS no te vuelva a pedir permisos de carpeta.",
                    ),
                ],
            },
            {
                "path": "/es/guides/check-shutter-count-serial-copyright-proof-mac/",
                "short": "Disparos, números de serie y prueba de autoría",
                "title": "Ver disparos, número de serie y prueba de autoría en Mac",
                "title_suffix": False,
                "desc": (
                    "Consulta sin conexión disparos, serie de cámara/objetivo y MakerNotes con ⌘I, fija etiquetas a la "
                    "barra lateral y exporta prueba de autoría SHA-256."
                ),
                "summary": "Inspector EXIF Pro ⌘I, fijado en barra lateral y prueba de autoría sin conexión",
                "published": "2026-12-17",
                "updated": UPDATED,
                "body": (
                    "<p>Tanto si quieres comprobar el número de disparos de una cámara de segunda mano, distinguir dos cuerpos "
                    "idénticos de una boda o presentar una reclamación cuando alguien republica tu foto sin permiso, subir archivos "
                    "RAW a webs desconocidas es lento y arriesgado.</p>\n"
                    "<p>Además del panel básico gratuito con la tecla <kbd>I</kbd>, "
                    '<strong><a href="/es/">Flipic Lens Pro</a></strong> añade un inspector dedicado <strong>EXIF Pro</strong> '
                    '(<kbd>⌘I</kbd>) y un generador sin conexión en un clic de <strong>Prueba original de autoría y metadatos</strong> '
                    '(disponible también durante la prueba gratuita de 7 días de <a href="/es/pro/">Pro</a>).</p>\n'
                    f'<figure><img class="shot" src="{SHOTS}pro-exif-en.webp" alt="Inspector EXIF Pro de Flipic Lens mostrando número de serie del cuerpo NIKON Z 8, recuento de 42.857 disparos y número de serie del objetivo NIKKOR fijados a la barra lateral" width="1680" height="1338" loading="lazy" decoding="async">'
                    "<figcaption>Pulsa ⌘I para buscar cualquier etiqueta o valor EXIF (shutter, serial, AF, ISO), filtrar entre categorías de equipo y MakerNotes y fijar campos clave a la barra lateral de navegación.</figcaption></figure>\n"
                    "<h2>Inspector EXIF Pro (⌘I): disparos, números de serie y barra lateral</h2>\n"
                    "<ul>\n"
                    "<li><strong>Búsqueda instantánea en MakerNotes y etiquetas RAW:</strong> Filtra por nombre de campo, etiqueta EXIF "
                    "original o valor (como <em>shutter</em>, <em>serial</em>, <em>AF</em> o <em>ISO</em>) en Campos clave, Equipo y "
                    "obturador, Exposición y enfoque, Imagen y color, Copyright y ubicación, MakerNotes y Todas las etiquetas en bruto.</li>\n"
                    "<li><strong>Fija etiquetas Pro a tu barra lateral habitual:</strong> Haz clic en el icono de chincheta junto a "
                    "Número de serie del cuerpo, Número de serie del objetivo, Recuento de disparos o Modo de enfoque. Al avanzar por "
                    "la carpeta con <kbd>←</kbd> <kbd>→</kbd>, esos datos de equipo se actualizan en vivo en cada foto.</li>\n"
                    "</ul>\n"
                    "<h2>Exportar la «Prueba original de autoría y metadatos» 100 % sin conexión</h2>\n"
                    f'<figure><img class="shot" src="{SHOTS}copyright-proof-en.webp" alt="Generador de Prueba original de autoría y metadatos de Flipic Lens con modos Completo frente a Enmascarado, huella del equipo, tomas adyacentes y exportación a PDF o PNG" width="1920" height="1458" loading="lazy" decoding="async">'
                    "<figcaption>Haz clic en Generar prueba de autoría… dentro de EXIF Pro para emparejar tomas adyacentes de la misma cámara y exportar una ficha probatoria en PDF o PNG sin subir ni un byte.</figcaption></figure>\n"
                    "<p>Haz clic en <strong>Generar prueba de autoría…</strong> en la esquina superior derecha de la ventana EXIF Pro "
                    "para compilar una ficha de prueba directamente en tu Mac:</p>\n"
                    "<ol>\n"
                    "<li><strong>Modo Completo (reclamación) frente a Enmascarado (público):</strong> Usa <em>Completo (reclamación)</em> "
                    "para reclamaciones oficiales, plataformas o revisión legal (incluye los números de serie completos de cámara y "
                    "objetivo y las coordenadas GPS); cambia a <em>Enmascarado (público)</em> al publicar en redes para ocultar "
                    "automáticamente parte de los dígitos de serie (p. ej. <code>608****34</code>) y omitir el GPS.</li>\n"
                    "<li><strong>Prueba de secuencia continua de la misma cámara:</strong> Flipic Lens localiza automáticamente tomas "
                    "adyacentes sin publicar capturadas con el mismo cuerpo segundos antes y después de la foto en cuestión dentro de la "
                    "carpeta (por ejemplo disparo <code>#42.856</code>, obra objetivo <code>#42.857</code> y <code>#42.858</code>).</li>\n"
                    "<li><strong>Huella SHA-256 del archivo original y exportación directa:</strong> Incrusta las dimensiones exactas "
                    "en píxeles, la cronología de captura original y el hash <code>SHA-256</code> del archivo, listo para Copiar imagen, "
                    "Exportar PDF… o Guardar prueba (PNG)….</li>\n"
                    "</ol>\n"
                    "<p>¿Prefieres eliminar los números de serie o el GPS <em>antes</em> de entregar fotos a clientes? Flipic Lens incluye "
                    "también casillas gratuitas e independientes para borrar GPS y serie de cámara/objetivo en <kbd>⌘S</kbd> Exportar y "
                    "Conversión por lotes. Para leer titulares y pies de foto IPTC con <kbd>I</kbd>, consulta "
                    '<a href="/es/guides/read-iptc-caption-mac/">cómo leer pies de foto IPTC en Mac</a>.</p>'
                ),
                "howto": [
                    "Abre cualquier JPEG original o archivo RAW de cámara en Flipic Lens y pulsa ⌘I para abrir el inspector EXIF Pro",
                    "Busca shutter o serial (o entra en Equipo y obturador) y pulsa el icono de chincheta en los campos que quieras fijar en la barra lateral",
                    "Haz clic en Generar prueba de autoría…, elige modo Completo (reclamación) o Enmascarado (público), verifica las tomas adyacentes de la misma cámara y la huella SHA-256, y exporta en PDF o PNG",
                ],
                "faq": [
                    (
                        "¿Todos los archivos de imagen guardan el recuento de disparos y el número de serie del objetivo?",
                        "Solo los archivos que conservan metadatos MakerNotes de la cámara, normalmente originales sin recortar ni recomprimir (JPG o RAW de Nikon, Sony, Canon, Fujifilm, etc.). Las apps de mensajería y redes sociales suelen eliminar MakerNotes al subir la imagen.",
                    ),
                    (
                        "¿Se suben mis archivos RAW inéditos o números de serie al generar la prueba de autoría?",
                        "Nunca. El análisis de metadatos, la búsqueda de tomas adyacentes, el cálculo de la huella SHA-256 y la generación del PDF o PNG ocurren 100 % en local dentro de tu Mac.",
                    ),
                    (
                        "¿El modo Enmascarado (público) protege mi número de serie y el GPS de casa si publico la prueba?",
                        "Sí. El modo Enmascarado oculta automáticamente la parte central de los números de serie de cámara y objetivo y omite las coordenadas GPS, manteniendo intacta la línea temporal y las tomas adyacentes de prueba.",
                    ),
                ],
            },
            {
                "path": "/es/guides/print-multiple-photos-one-page-contact-sheet-mac/",
                "short": "Imprimir varias fotos y hoja de contactos PDF",
                "title": "Imprimir varias fotos en una hoja y contactos PDF en Mac",
                "title_suffix": False,
                "desc": (
                    "Pulsa ⌘P en Flipic Lens para imprimir 1–16 fotos por página con Ajustar o Rellenar, rotación "
                    "automática, nombres y guardar hoja de contactos PDF gratis."
                ),
                "summary": "⌘P gratis: 1–16 fotos por página, nombres debajo y hoja de contactos PDF",
                "published": "2026-12-17",
                "updated": UPDATED,
                "body": (
                    "<p>Vista Previa de macOS imprime bien una foto por hoja, pero colocar 4, 9 o 16 fotos elegidas en una misma hoja "
                    "de contactos —con el nombre de cada archivo debajo o guardada como PDF de varias páginas— obliga a dar rodeos "
                    "incómodos salvo que abras el módulo Imprimir de Lightroom.</p>\n"
                    '<p>En <strong><a href="/es/">Flipic Lens</a></strong> (gratis tanto en el visor principal como en la Mesa de '
                    "trabajo Pro), selecciona cualquier lote de fotos y pulsa <kbd>⌘P</kbd> para abrir el panel nativo de impresión "
                    "de macOS preparado para páginas múltiples y hojas de contactos en PDF.</p>\n"
                    f'<figure><img class="shot" src="{SHOTS}multi-print-en.webp" alt="Cuadro nativo de impresión de macOS en Flipic Lens mostrando 4 fotos por página A4, selector Ajustar o Rellenar y recortar, nombres de archivo y menú PDF" width="2040" height="1340" loading="lazy" decoding="async">'
                    "<figcaption>Pulsa ⌘P tras seleccionar las fotos para elegir 1, 2, 4, 6, 9 o 16 fotos por página, márgenes, Ajustar frente a Rellenar y recortar, rotación automática y nombre de archivo debajo, o haz clic en PDF abajo a la izquierda.</figcaption></figure>\n"
                    "<h2>Imprime una hoja de contactos o un PDF múltiple en 4 pasos</h2>\n"
                    "<ol>\n"
                    "<li><strong>Selecciona las fotos que quieres imprimir:</strong> Mantén <kbd>⌘</kbd> o <kbd>⇧</kbd> en la tira "
                    "inferior (o pulsa <kbd>⌘A</kbd> después de filtrar tus favoritas por estrellas en la Mesa de trabajo).</li>\n"
                    "<li><strong>Pulsa <kbd>⌘P</kbd> para abrir el panel nativo de impresión:</strong> La carga asíncrona en segundo "
                    "plano renderiza miniaturas al tamaño exacto de impresión para que los lotes grandes respondan sin bloquear la app.</li>\n"
                    "<li><strong>Ajusta la cuadrícula dentro del panel de Flipic Lens:</strong>\n"
                    "<ul>\n"
                    "<li><strong>Fotos por página:</strong> Elige <code>1</code>, <code>2</code>, <code>4</code>, <code>6</code>, <code>9</code> o <code>16 por página</code>.</li>\n"
                    "<li><strong>Escalado:</strong> Elige <code>Ajustar imagen completa</code> (sin recortes) o <code>Rellenar y recortar</code> (celdas uniformes de borde a borde).</li>\n"
                    "<li><strong>Márgenes y orientación:</strong> Márgenes estándar, estrechos o sin bordes más <em>Rotar automáticamente cada foto para ajustar al papel</em> en lotes mixtos verticales y horizontales.</li>\n"
                    "<li><strong>Imprimir nombre de archivo debajo de cada foto:</strong> Activa los nombres de archivo para entregar hojas de selección a clientes o archivar pruebas impresas.</li>\n"
                    "</ul></li>\n"
                    "<li><strong>Envía a la impresora o haz clic en <code>PDF</code> › <code>Guardar como PDF…</code>:</strong> No hace "
                    "falta tener ninguna impresora física conectada para generar hojas de contactos PDF de varias páginas.</li>\n"
                    "</ol>\n"
                    "<p>¿Necesitas componer láminas creativas con fondos propios o cuadrículas mixtas? Consulta la guía del "
                    '<a href="/es/guides/mac-photo-collage-maker-grid-freeform/">Estudio de collage en Mac</a>, o repasa primero tu '
                    'sesión en <a href="/es/guides/cull-photos-on-mac/">cómo seleccionar cientos de fotos de eventos en Mac</a>.</p>'
                ),
                "howto": [
                    "Selecciona una o varias fotos en la tira de miniaturas de Flipic Lens o en la Mesa de trabajo (admite ⌘A tras filtrar por estrellas)",
                    "Pulsa ⌘P y despliega las opciones de Flipic Lens para elegir de 1 a 16 fotos por página, Ajustar o Rellenar y recortar, márgenes, rotación automática y nombres debajo",
                    "Haz clic en Imprimir para sacar copias en papel o abre el menú PDF abajo a la izquierda para guardar una hoja de contactos PDF",
                ],
                "faq": [
                    (
                        "¿Necesito tener una impresora física configurada para exportar una hoja de contactos en PDF?",
                        "No. macOS incluye el botón PDF › Guardar como PDF… en la esquina inferior izquierda del diálogo ⌘P aunque no tengas ninguna impresora conectada.",
                    ),
                    (
                        "¿Se bloqueará la app si pulso ⌘P con decenas de archivos RAW pesados?",
                        "Desde la versión 1.0.91, las vistas previas de impresión se cargan de forma asíncrona al tamaño exacto de salida con un indicador de progreso no bloqueante para que las selecciones grandes se abran con fluidez.",
                    ),
                    (
                        "¿La impresión por lotes es una función de pago de Pro?",
                        "No. Imprimir varias fotos por hoja (de 1 a 16 por página), mostrar el nombre de archivo debajo y guardar hojas de contactos en PDF con ⌘P es completamente gratuito.",
                    ),
                ],
            },
            {
                "path": "/es/guides/mac-image-viewer-psd-ico-icns-webp-avif-finder-icons/",
                "short": "Más de 46 formatos e iconos en Finder",
                "title": "Abrir PSD, ICO, ICNS, WebP, AVIF y RAW en Mac con iconos",
                "title_suffix": False,
                "desc": (
                    "Abre 46+ formatos en macOS 12+ (PSD, ICO, ICNS, WebP, AVIF, JXL, EXR, TGA y 26 RAW) con 18 iconos "
                    "de color en Finder e insignias opcionales."
                ),
                "summary": "46+ formatos, insignias de formato opcionales y 18 iconos de documento en Finder",
                "published": "2026-12-17",
                "updated": UPDATED,
                "body": (
                    "<p>En la carpeta habitual de un diseñador o fotógrafo en Mac se mezclan bocetos <code>.psd</code>, exportaciones web "
                    "<code>.webp</code> y <code>.avif</code>, iconos <code>.ico</code> de Windows o <code>.icns</code> de macOS, "
                    "GIF animados, Live Photos y archivos RAW de cámara. En el Finder o en Vista Previa, los iconos genéricos se "
                    "confunden entre sí y cambiar de formato a mitad de carpeta rompe el ritmo.</p>\n"
                    '<p><strong><a href="/es/">Flipic Lens</a></strong> permite hacer doble clic en cualquier archivo y avanzar con las '
                    "flechas por <strong>más de 46 formatos de imagen y RAW de cámara</strong>, e incluye <strong>18 iconos de documento "
                    "en el Finder con código de color</strong> coordinados con una insignia de formato opcional dentro de la app.</p>\n"
                    f'<figure><img class="shot" src="{SHOTS}format-badges-en.webp" alt="Flipic Lens mostrando insignias de formato en color en las esquinas para miniaturas JPG, PNG, HEIC, ARW, WEBP, TIFF, GIF, BMP, JP2, PSD, AVIF, EXR y TGA" width="2880" height="1800" loading="lazy" decoding="async">'
                    "<figcaption>Activa las insignias de formato en Ajustes › Visualización cuando quieras distinguir formatos al instante; sus colores coinciden con los 18 iconos personalizados del Finder.</figcaption></figure>\n"
                    "<h2>Lista completa de formatos compatibles en macOS 12+</h2>\n"
                    "<table><thead><tr><th>Categoría</th><th>Extensiones integradas</th><th>Notas</th></tr></thead><tbody>\n"
                    "<tr><td>Uso diario y web moderno</td><td><code>JPG</code> / <code>JPEG</code> / <code>JPE</code>, <code>PNG</code>, <code>HEIC</code> / <code>HEIF</code>, <code>WebP</code>, <code>AVIF</code>, <code>JPEG XL (.jxl)</code></td><td>Reproducción HDR real para fotos HDR de iPhone (JPEG XL disponible desde macOS 14)</td></tr>\n"
                    "<tr><td>Diseño, iconos y VFX</td><td><code>PSD</code>, <code>TIFF</code> / <code>TIF</code>, <code>ICO</code>, <code>ICNS</code>, <code>BMP</code>, <code>JP2</code>, <code>TGA</code>, <code>OpenEXR (.exr)</code>, <code>Radiance HDR (.hdr)</code></td><td>Respeta orientación y transparencia; además incluye decodificación UTType de respaldo para otros tipos legibles por el sistema</td></tr>\n"
                    "<tr><td>26 formatos RAW de cámara</td><td><code>ARW</code>, <code>CR3</code>, <code>CR2</code>, <code>NEF</code>, <code>RAF</code>, <code>DNG</code>, <code>ORF</code>, <code>RW2</code>, <code>PEF</code>, <code>SRW</code>, <code>NRW</code>, <code>CRW</code>, <code>SR2</code>, <code>SRF</code>, <code>3FR</code>, <code>FFF</code>, <code>IIQ</code>, <code>ERF</code>, <code>RWL</code>, <code>MRW</code>, <code>KDC</code>, <code>DCR</code>, <code>MEF</code>, <code>MOS</code>, <code>GPR</code>, <code>X3F</code></td><td>Lectura rápida de vista previa incrustada (primeros 4 MB) en discos externos + zoom al 100 % manteniendo <kbd>0</kbd></td></tr>\n"
                    "<tr><td>Animación y vídeo complementario</td><td><code>GIF animados</code>, <code>Live Photos</code>, <code>MP4</code> / <code>MOV</code> / <code>M4V</code></td><td>Incluye renombrado, traslado y borrado sincronizado para sidecars <code>.MOV</code> de Live Photos y vídeo DJI / GoPro / Sony</td></tr>\n"
                    "</tbody></table>\n"
                    "<h2>18 iconos en el Finder e insignias de formato opcionales</h2>\n"
                    "<ul>\n"
                    "<li><strong>Juego de iconos del Finder en un clic:</strong> Abre Ajustes (<kbd>⌘,</kbd>) › General y haz clic en "
                    "<em>Definir como visor predeterminado</em>. El Finder aplica automáticamente 18 iconos de documento diferenciados por "
                    "color para JPG, PNG, HEIC, RAW, WebP, AVIF, JXL, GIF, PSD, TIFF, BMP, JP2, ICO, ICNS, TGA, EXR, HDR e imágenes genéricas.</li>\n"
                    "<li><strong>Limpio por defecto, visible cuando lo necesitas:</strong> Las insignias de formato en la esquina vienen "
                    "desactivadas por defecto para ver tus fotos sin distracciones. Abre <em>Ajustes › Visualización</em> cuando quieras "
                    "para activar las insignias RAW en tira/cuadrícula o las píldoras de color en el visor (Abajo izquierda, Arriba "
                    "derecha o Abajo derecha) y elegir entre la extensión RAW exacta (<code>CR3</code>, <code>ARW</code>) o <code>RAW</code> genérico.</li>\n"
                    "<li><strong>Compatible con Apple Silicon e Intel desde macOS 12:</strong> App universal nativa para macOS 12 "
                    "Monterey y posterior en Macs con Apple Silicon o procesador Intel (solo la decodificación de JPEG XL requiere macOS 14 o superior).</li>\n"
                    "</ul>\n"
                    '<p>¿Trabajas con archivos RAW en un Mac veterano o un disco externo? Consulta '
                    '<a href="/es/guides/view-raw-files-mac/">cómo ver archivos RAW rápidamente en Mac</a> y '
                    '<a href="/es/guides/fast-photo-viewer-external-hard-drive-mac/">por qué las fotos tardan en abrir desde un disco externo</a>.</p>'
                ),
                "howto": [
                    "Abre Ajustes (⌘,) › General en Flipic Lens y haz clic en Definir como visor predeterminado para registrar todos los formatos y aplicar los 18 iconos de color en Finder",
                    "Opcional: abre Ajustes › Visualización para activar las insignias de formato en el visor y elegir esquina o etiqueta RAW exacta",
                    "Pulsa ← → para recorrer sin interrupciones carpetas mixtas con PSD, ICO, ICNS, WebP, AVIF, GIF y 26 formatos RAW de cámara",
                ],
                "faq": [
                    (
                        "¿Por qué no veo píldoras de formato en las esquinas nada más instalar la app?",
                        "Tanto las insignias de formato en las esquinas del visor como las insignias RAW en miniaturas vienen desactivadas por defecto para mantener la vista limpia. Puedes activarlas en cualquier momento en Ajustes › Visualización.",
                    ),
                    (
                        "¿Flipic Lens puede abrir archivos .ico de Windows, .icns de Apple y .psd sin tener Photoshop?",
                        "Sí. Al hacer doble clic en cualquier archivo ICO, ICNS, PSD, TGA, OpenEXR, Radiance HDR, WebP o AVIF, se abre al instante y puedes seguir pasando el resto de la carpeta con las flechas.",
                    ),
                    (
                        "¿Sigue funcionando en macOS 12 Monterey y en Mac con chip Intel?",
                        "Sí. Flipic Lens es una app universal para Apple Silicon e Intel compatible con macOS 12 o posterior (únicamente la decodificación de JPEG XL requiere macOS 14 o superior).",
                    ),
                ],
            },
            {
                "path": "/es/guides/exif-photo-frame-mac/",
                "short": "Marco EXIF para fotos en Mac",
                "title": "Añadir marco EXIF a fotos en Mac (cámara, lente y ajustes)",
                "title_suffix": False,
                "desc": (
                    "Añade gratis un marco blanco, negro o difuminado con cámara, objetivo, focal, apertura, velocidad "
                    "e ISO automáticos en Mac, por unidad o por lotes."
                ),
                "summary": "Enmarca fotos en Mac con cámara, objetivo y exposición EXIF automáticos",
                "published": UPDATED,
                "updated": UPDATED,
                "body": (
                    "<p>Al compartir fotos en Instagram, portafolios o pruebas impresas, añadir un borde blanco o negro limpio "
                    "con los datos de cámara, objetivo y exposición en la parte inferior es todo un clásico. Hacerlo en el móvil "
                    "obliga a pasar archivos por AirDrop y perder calidad; montar plantillas en Photoshop lleva demasiado tiempo. "
                    'En <a href="/es/">Flipic Lens</a> para Mac, pulsa <kbd>⇧B</kbd> mientras ves cualquier foto para enmarcarla '
                    "en vivo y exportarla, totalmente gratis.</p>\n"
                    f'<figure><img class="shot" src="{SHOTS}exif-frame-en.webp" alt="Marco EXIF de Flipic Lens en una foto de Santorini dentro de un borde blanco mostrando SONY ILCE-7M4, FE 35mm F1.4 GM y 35mm f/8 1/2000s ISO 100" width="1440" height="900" loading="lazy" decoding="async">'
                    "<figcaption>Pulsa ⇧B para abrir la barra de borde en vivo, marca Info de foto y comprueba las dimensiones exactas en píxeles antes de guardar.</figcaption></figure>\n"
                    "<h2>¿Qué metadatos EXIF se maquetan automáticamente?</h2>\n"
                    "<p>Con Info de foto marcada, Flipic Lens lee la cabecera del archivo directamente, sin escribir nada a mano:</p>\n"
                    "<ul>\n"
                    "<li><strong>Abajo a la izquierda:</strong> Cuerpo de cámara (como <code>SONY ILCE-7M4</code>, <code>Canon EOS R5</code>, "
                    "<code>NIKON Z 8</code>, <code>FUJIFILM X-T5</code>) y modelo de objetivo (como <code>FE 35mm F1.4 GM</code>).</li>\n"
                    "<li><strong>Abajo a la derecha:</strong> Distancia focal, apertura, velocidad de obturación, ISO "
                    "(<code>35mm · ƒ/8 · 1/2000s · ISO 100</code>) y fecha de captura.</li>\n"
                    "<li><strong>Contraste automático:</strong> Tipografía oscura sobre bordes blancos o claros personalizados, "
                    "y tipografía clara sobre fondos negros u oscuros.</li>\n"
                    "</ul>\n"
                    "<h2>Relaciones de aspecto y fondos compatibles</h2>\n"
                    "<ul>\n"
                    "<li><strong>Relaciones de aspecto:</strong> Proporción original (márgenes uniformes), <code>4:5</code> "
                    "(retrato de Instagram), <code>1:1</code>, <code>3:4</code>, <code>16:9</code>, <code>9:16</code> o cualquier "
                    "proporción o tamaño en píxeles personalizado.</li>\n"
                    "<li><strong>Fondos:</strong> Blanco, negro, relleno difuminado de la propia foto (ideal para tomas horizontales "
                    "en un marco vertical 4:5) o cualquier color personalizado.</li>\n"
                    "<li><strong>Copias seguras:</strong> Mantén la resolución completa o limita el lado largo (p. ej., 2048 px o "
                    "1440 px). <strong>Los originales y archivos RAW nunca se sobrescriben.</strong></li>\n"
                    "</ul>\n"
                    "<h2>Marco EXIF individual y por lotes</h2>\n"
                    "<ol>\n"
                    "<li><strong>Una sola foto:</strong> Pulsa <kbd>⇧B</kbd> en el visor, elige proporción, color, ancho de margen "
                    "y marca Info de foto; luego pulsa <kbd>Retorno</kbd> para guardar una copia. Tus últimos ajustes se recuerdan la "
                    "próxima vez.</li>\n"
                    "<li><strong>Toda la sesión de una pasada:</strong> Filtra tus seleccionadas con <kbd>1–5</kbd> estrellas o "
                    "<kbd>P</kbd>, abre Exportar (<kbd>⌘S</kbd>) o Conversión por lotes (<kbd>⇧⌘C</kbd>), activa Borde + Info de foto "
                    "y exporta a una subcarpeta limpia.</li>\n"
                    "<li><strong>Preajuste de entrega en una tecla:</strong> Si siempre exportas con las mismas especificaciones para "
                    'Instagram (p. ej. marco EXIF blanco 4:5 + 2048 px + borrar GPS), guárdalo como un <a href="/es/pro/">Preajuste '
                    "de exportación Pro</a> y lánzalo en cualquier momento con <kbd>⌥⌘1</kbd>.</li>\n"
                    "</ol>\n"
                    '<p>Antes de enmarcar tus elegidas, consulta cómo comprobar la nitidez y la exposición en <a href="/es/guides/check-focus-histogram-zebra-mac/">comprobar focus peaking, punto AF, histograma y recorte en Mac</a>.</p>'
                ),
                "howto": [
                    "Abre cualquier foto (JPEG, HEIC, PNG o RAW de cámara) en Flipic Lens para Mac",
                    "Pulsa ⇧B para abrir la barra de Borde y marca Info de foto",
                    "Elige relación de aspecto (borde uniforme original, 4:5, 1:1, etc.), relleno de fondo (Blanco, Negro, Difuminado o Personalizado) y tamaño de salida",
                    "Pulsa Retorno para guardar una copia con marco, o aplica el mismo marco EXIF a toda una carpeta en Conversión por lotes (⇧⌘C)",
                ],
                "faq": [
                    (
                        "¿Añadir un marco EXIF modifica mi foto original o archivo RAW?",
                        "Nunca. Flipic Lens siempre guarda una copia nueva (con sufijo de borde) y deja intacto tu JPEG o RAW original.",
                    ),
                    (
                        "¿Qué ocurre si una foto no tiene metadatos EXIF?",
                        "Flipic Lens omite limpiamente los metadatos vacíos y genera un borde sólido o difuminado sin marcadores rotos.",
                    ),
                    (
                        "¿Puedo borrar la ubicación GPS y los números de serie al exportar fotos con marco?",
                        "Sí. En Exportar (⌘S) y Conversión por lotes (⇧⌘C) puedes borrar las coordenadas GPS y los números de serie de cámara/objetivo por separado manteniendo los datos de cámara y exposición.",
                    ),
                    (
                        "¿El marco con datos EXIF es gratuito?",
                        "Sí. El enmarcado individual (⇧B), en Exportar (⌘S) y en Conversión por lotes (⇧⌘C) son todos gratuitos. Solo los preajustes de exportación multipaso guardados (⌥⌘1–⌥⌘9) pertenecen a Pro.",
                    ),
                ],
            },
            {
                "path": "/es/guides/match-client-photo-list-mac/",
                "short": "Emparejar lista de fotos del cliente",
                "title": "Buscar fotos desde lista de cliente en Mac (de JPG a RAW)",
                "title_suffix": False,
                "desc": (
                    "Pega la lista de nombres o números de tu cliente desde correo o chat en Mac para emparejar y extraer "
                    "al instante los RAW (.ARW, .CR3, .NEF, .RAF)."
                ),
                "summary": "Pega los nombres del cliente desde chat o correo para extraer los RAW",
                "published": UPDATED,
                "updated": "2026-12-20",
                "body": (
                    "<p>Todo fotógrafo de bodas, retrato o comercial conoce este mensaje: entregas pruebas JPG con marca de agua "
                    "y el cliente responde por correo o chat con «Por favor retoca DSC04218, 4252, 4317.jpg e IMG_0899 (45 en total)». "
                    "Buscar docenas de archivos uno por uno en el Finder o en Lightroom es tedioso, lento y fácil de pasar por alto.</p>\n"
                    "<h2>Por qué falla la búsqueda manual por nombre de archivo</h2>\n"
                    "<ul>\n"
                    "<li><strong>Formato desordenado del cliente:</strong> Los clientes mezclan nombres completos "
                    "(<code>DSC04218.JPG</code>), últimos dígitos (<code>4252</code>), comas, viñetas y comentarios en el mismo párrafo.</li>\n"
                    "<li><strong>Distinta extensión:</strong> El cliente lee pruebas <code>.jpg</code>, pero tú necesitas los originales "
                    "<code>.ARW</code>, <code>.CR3</code>, <code>.NEF</code> o <code>.RAF</code> correspondientes para retocar.</li>\n"
                    "<li><strong>Riesgo de erratas:</strong> Si el cliente baila un dígito, las búsquedas manuales rara vez te dan al "
                    "final una lista clara de archivos no encontrados.</li>\n"
                    "</ul>\n"
                    "<h2>Empareja y extrae los RAW en segundos con Flipic Lens</h2>\n"
                    '<p>En <a href="/es/pro/">Flipic Lens Pro</a> (cada descarga incluye una prueba completa de 7 días), el flujo lleva segundos:</p>\n'
                    "<ol>\n"
                    "<li>Abre la carpeta RAW de tu sesión en Flipic Lens (o elige el proyecto de la sesión en la Mesa de trabajo).</li>\n"
                    "<li>Elige <strong>Foto › Emparejar desde lista de nombres…</strong>.</li>\n"
                    "<li>Pega el correo o mensaje de chat completo del cliente tal cual en el cuadro, sin limpiar comentarios, comas ni extensiones <code>.jpg</code>.</li>\n"
                    "<li>Flipic Lens empareja automáticamente entre extensiones (<code>DSC04218.jpg</code> → <code>DSC04218.ARW</code>), "
                    "reconoce números finales y pares RAW+JPG, y muestra claramente tanto las coincidencias como las posibles erratas sin coincidencia.</li>\n"
                    "<li>Haz clic para filtrar solo las elegidas emparejadas, márcalas todas (<kbd>P</kbd>), copia los RAW a una carpeta de "
                    "retoque (<kbd>⇧⌘E</kbd> → Resultados del filtro actual) o abre todo el lote directamente en Lightroom o Capture One (<kbd>⌘E</kbd>).</li>\n"
                    "</ol>\n"
                    "<h2>Dos consejos antes de enviar pruebas</h2>\n"
                    "<ul>\n"
                    "<li>Al exportar pruebas JPG con la marca de agua gratuita de Flipic Lens, conserva los nombres originales o añade el "
                    "token de secuencia <code>{index}</code> para que el cliente pueda citar cada toma sin ambigüedades.</li>\n"
                    '<li>En bodas multicámara, ejecuta antes el <a href="/es/guides/exif-batch-rename-photos-mac/">renombrado por lotes con plantilla EXIF</a> '
                    "para que dos cuerpos nunca generen números repetidos como <code>DSC01234</code>.</li>\n"
                    "</ul>\n"
                    '<p>Para la primera pasada de selección antes de enviar pruebas, consulta <a href="/es/guides/cull-photos-on-mac/">cómo seleccionar cientos de fotos de eventos en Mac</a>.</p>'
                ),
                "howto": [
                    "Abre en Flipic Lens la carpeta de la sesión que contiene los archivos RAW originales",
                    "Selecciona Foto › Emparejar desde lista de nombres… en la barra de menús",
                    "Pega la lista de texto sin limpiar desde correo, WhatsApp o Slack sin quitar signos ni extensiones .jpg",
                    "Revisa las coincidencias frente a los elementos sin emparejar, filtra las coincidencias y cópialas (⇧⌘E → Resultados del filtro actual) o abre el lote en Lightroom / Capture One (⌘E)",
                ],
                "faq": [
                    (
                        "¿Funciona si el cliente solo envía las últimas cuatro cifras como 4218 en lugar de DSC04218.ARW?",
                        "Sí. Flipic Lens empareja nombres completos, raíces sin extensión y dígitos finales de secuencia, señalando claramente cualquier entrada ambigua o sin coincidencia.",
                    ),
                    (
                        "¿Una lista con nombres .jpg encontrará mis archivos RAW .ARW, .CR3, .NEF o .RAF?",
                        "Sí: la coincidencia entre extensiones viene integrada y los pares RAW+JPG combinados se gestionan limpiamente sin duplicados.",
                    ),
                    (
                        "¿Emparejar desde lista de nombres es gratis o de Pro?",
                        "Forma parte de Flipic Lens Pro ($12.99 pago único), y cada descarga incluye una prueba completa de 7 días para probarlo en una entrega real.",
                    ),
                ],
            },
            {
                "path": "/es/guides/exif-batch-rename-photos-mac/",
                "short": "Renombrar por lotes con EXIF",
                "title": "Renombrar fotos por fecha EXIF, cámara y focal en Mac",
                "title_suffix": False,
                "desc": (
                    "El Finder no lee la fecha EXIF ni sincroniza .xmp o Live Photo .MOV. Renombra por lotes gratis con "
                    "{date}, {camera}, {focal} y {seq} en Flipic Lens."
                ),
                "summary": "Renombrado gratis con plantillas EXIF manteniendo .xmp y Live Photo .MOV",
                "published": UPDATED,
                "updated": UPDATED,
                "body": (
                    "<p>Unir dos cuerpos de cámara de una boda, archivar sesiones comerciales por fecha o convertir nombres genéricos "
                    "<code>DSC01234.ARW</code> en nombres ordenados deja ver enseguida dos carencias del renombrado integrado del Finder en macOS:</p>\n"
                    "<ul>\n"
                    "<li><strong>Sin acceso al EXIF:</strong> El Finder no lee la fecha de captura, el modelo de cámara ni la focal, y "
                    "las fechas de modificación del archivo cambian al copiar entre discos.</li>\n"
                    "<li><strong>Archivos asociados rotos:</strong> Renombrar archivos RAW en el Finder deja atrás los sidecar "
                    "<code>.xmp</code> de Lightroom y los clips <code>.MOV</code> de Live Photo del iPhone, rompiendo valoraciones y ediciones.</li>\n"
                    "</ul>\n"
                    "<h2>Renombrado por lotes gratuito con plantillas EXIF en Flipic Lens</h2>\n"
                    '<p>Abre cualquier carpeta en <a href="/es/">Flipic Lens</a> y pulsa <kbd>⇧⌘B</kbd> (Archivo › Renombrar por lotes…), totalmente gratis:</p>\n'
                    "<table><thead><tr><th>Variable</th><th>Significado</th><th>Ejemplo</th></tr></thead><tbody>\n"
                    "<tr><td><code>{date}</code></td><td>Fecha de captura EXIF (recurre a fecha de creación)</td><td><code>20261123</code></td></tr>\n"
                    "<tr><td><code>{time}</code></td><td>Hora de captura EXIF HHMMSS (ideal para sincronizar varias cámaras)</td><td><code>143508</code></td></tr>\n"
                    "<tr><td><code>{camera}</code></td><td>Modelo de cámara</td><td><code>ILCE-7M4</code></td></tr>\n"
                    "<tr><td><code>{focal}</code></td><td>Distancia focal</td><td><code>35mm</code></td></tr>\n"
                    "<tr><td><code>{name}</code></td><td>Nombre base original</td><td><code>DSC04218</code></td></tr>\n"
                    "<tr><td><code>{seq}</code></td><td>Número de secuencia con ceros a la izquierda</td><td><code>001</code>, <code>002</code></td></tr>\n"
                    "</tbody></table>\n"
                    "<h2>Cinco preajustes, vista previa en vivo y sincronización de sidecars</h2>\n"
                    "<ol>\n"
                    "<li>Pulsa <kbd>⇧⌘B</kbd> y elige uno de los cinco preajustes fotográficos integrados (como <code>{date}_{seq}</code>, "
                    "<code>{date}_{time}_{seq}</code>, <code>{date}_{camera}_{seq}</code>) o crea tu propia plantilla. Los prefijos simples siguen numerándose automáticamente.</li>\n"
                    "<li>Comprueba la vista previa en vivo de los 3 primeros archivos antes de tocar el disco.</li>\n"
                    "<li>Se evitan colisiones de nombre con seguridad, y los sidecars <code>.xmp</code> y archivos <code>.MOV</code> de Live Photo se "
                    'renombran al unísono (<a href="/es/pro/">Pro</a> también permite vincular sidecars personalizados como <code>.dop</code> y <code>.pp3</code>).</li>\n'
                    "</ol>\n"
                    '<p>Combínalo con <a href="/es/guides/match-client-photo-list-mac/">emparejar listas de nombres de clientes</a> para que dos cámaras del mismo evento nunca colisionen al entregar.</p>'
                ),
                "howto": [
                    "Abre tu carpeta de fotos en Flipic Lens y ordena por Fecha de captura en el menú de orden ⇅ arriba a la derecha",
                    "Pulsa ⇧⌘B para abrir Renombrar por lotes",
                    "Elige un preajuste o combina las variables {date}, {time}, {camera}, {focal}, {name} y {seq}",
                    "Verifica la vista previa de 3 archivos y confirma; los sidecars .xmp y .MOV asociados se renombran juntos",
                ],
                "faq": [
                    (
                        "¿El renombrado por lotes mantendrá vinculados mis sidecars .xmp de Lightroom con mis archivos RAW?",
                        "Sí. Los archivos .xmp asociados y los clips .MOV de Live Photo reciben automáticamente exactamente el mismo nombre base nuevo.",
                    ),
                    (
                        "¿Qué ocurre si una carpeta contiene capturas de pantalla o PNG sin EXIF?",
                        "Si falta la fecha de captura EXIF se usa la fecha de creación del archivo, y las variables de cámara o focal vacías se omiten limpiamente sin separadores dobles.",
                    ),
                    (
                        "¿El renombrado por lotes con plantillas EXIF es gratuito?",
                        "Sí, es completamente gratuito tanto en la versión web como en la del Mac App Store.",
                    ),
                ],
            },
            {
                "path": "/es/guides/cube-lut-preview-photos-mac/",
                "short": "Previsualizar LUT .cube en Mac",
                "title": "Previsualizar y exportar fotos con LUT 3D .cube en Mac",
                "title_suffix": False,
                "desc": (
                    "Previsualiza estilos de película o tus LUT 3D .cube (17/33/64/65) en vivo al pasar JPG y RAW en Mac, "
                    "con intensidad, grano y exportación por lotes."
                ),
                "summary": "Aplica estilos de película o LUT 3D .cube en vivo sin tocar los originales",
                "published": UPDATED,
                "updated": UPDATED,
                "body": (
                    "<p>Si coleccionas recetas de película Fujifilm, LUT Look de Sony o archivos <code>.cube</code> de DaVinci Resolve "
                    "y quieres previsualizar cómo quedan en una carpeta de fotos —o exportar por lotes una serie etalonada— normalmente "
                    "tienes que convertirlos en perfiles de Lightroom o abrirlos uno a uno en Photoshop. En <a href=\"/es/\">Flipic Lens</a>, "
                    "pulsa <kbd>⇧F</kbd> para previsualizar estilos de película y LUT 3D <code>.cube</code> en vivo mientras recorres la "
                    "sesión, sin tocar tus originales.</p>\n"
                    f'<figure><img class="shot" src="{SHOTS}film-en.webp" alt="Panel Estilos de película de Flipic Lens mostrando muestras en vivo de la foto con deslizadores de Intensidad, Grano y Halación" width="1440" height="900" loading="lazy" decoding="async">'
                    "<figcaption>Pulsa ⇧F para comparar muestras de la foto actual; el estilo sigue activo mientras pasas toda la sesión.</figcaption></figure>\n"
                    "<h2>Diez estilos de película integrados + importación de LUT 3D .cube</h2>\n"
                    "<ul>\n"
                    "<li><strong>Estilos gratuitos integrados:</strong> Retrato cálido y B/N clásico son completamente gratuitos, incluidos "
                    "los controles de Intensidad, Grano y Halación.</li>\n"
                    "<li><strong>Pro desbloquea los 10 estilos + importación de <code>.cube</code>:</strong> Añade Cálido diario, Diapositiva rica, "
                    "Menta fría, Color fino, Noche de cine, Gris suave, B/N suave y B/N de grano grueso, además de importar tus propias "
                    "LUT 3D <code>.cube</code> (compatibles con tablas de 17, 33, 64 y 65 puntos; las mallas superiores a 64 se remuestrean "
                    "limpiamente). Todo queda desbloqueado durante la prueba de 7 días.</li>\n"
                    "</ul>\n"
                    "<h2>Vista previa en vivo de la sesión y exportación por lotes</h2>\n"
                    "<ol>\n"
                    "<li>Pulsa <kbd>⇧F</kbd> en el visor, elige una muestra o importa tu archivo <code>.cube</code>, y ajusta Intensidad, Grano y Halación.</li>\n"
                    "<li>Avanza por la carpeta con <kbd>←</kbd> <kbd>→</kbd> manteniendo el estilo activo. Mantén pulsada <kbd>\\</kbd> en "
                    "cualquier momento para ver el original, pulsa <kbd>G</kbd> para activar o desactivar, y <kbd>,</kbd> / <kbd>.</kbd> para alternar estilos.</li>\n"
                    "<li>Haz clic en Guardar una copia… para una foto (EXIF, pies de foto y GPS se conservan intactos), o aplica cualquier "
                    "estilo integrado o LUT <code>.cube</code> importada a toda una carpeta desde Exportar (<kbd>⌘S</kbd>), Conversión por lotes "
                    '(<kbd>⇧⌘C</kbd>) o <a href="/es/pro/">Preajustes de exportación Pro (⌥⌘1–⌥⌘9)</a>.</li>\n'
                    "</ol>\n"
                    '<p>Incluso puedes combinar un estilo de película o LUT con un <a href="/es/guides/exif-photo-frame-mac/">marco de foto EXIF (⇧B)</a> y marca de agua en una sola exportación.</p>'
                ),
                "howto": [
                    "Abre la carpeta de tu sesión en Flipic Lens y pulsa ⇧F para abrir el panel Estilos de película",
                    "Elige un estilo integrado o importa un archivo LUT 3D .cube de 17/33/64/65 puntos",
                    "Ajusta Intensidad, Grano y Halación y recorre la sesión con ← → (mantén \\ para comparar con el original)",
                    "Haz clic en Guardar una copia… para una foto, o aplica el estilo/LUT a toda la carpeta en Conversión por lotes (⇧⌘C) o Preajustes de exportación",
                ],
                "faq": [
                    (
                        "¿Qué tamaños de LUT 3D .cube son compatibles y se modifican los originales?",
                        "Los archivos .cube 3D estándar (tablas de 17, 33, 64 y 65 puntos) funcionan directamente; las mallas mayores de 64 se remuestrean automáticamente. La vista previa es 100 % no destructiva y nunca altera tus JPEG o RAW originales.",
                    ),
                    (
                        "¿Se ven afectados los vídeos, GIF animados y fotos HDR?",
                        "No. Flipic Lens omite automáticamente vídeos, imágenes animadas y fotos HDR para evitar recortes del espacio de color.",
                    ),
                    (
                        "¿Qué estilos de película son gratuitos y cuáles requieren Pro?",
                        "Retrato cálido y B/N clásico son gratis para siempre. Los otros ocho estilos y la importación de LUT 3D .cube personalizadas pertenecen a Pro ($12.99 pago único, con prueba completa de 7 días en cada descarga).",
                    ),
                ],
            },
            {
                "path": "/es/guides/fix-wrong-image-extension-mac/",
                "short": "Reparar miniaturas JPG en Finder",
                "title": "¿El Finder no muestra miniaturas JPG? Corrige la extensión",
                "title_suffix": False,
                "desc": (
                    "Muchas webs guardan PNG o WebP como .jpg y fallan las miniaturas del Finder o Photoshop. Detecta y "
                    "corrige extensiones erróneas gratis en Flipic Lens."
                ),
                "summary": "Detecta y corrige PNG/WebP guardados como .jpg para recuperar miniaturas",
                "published": UPDATED,
                "updated": UPDATED,
                "body": (
                    "<p>Las imágenes guardadas desde generadores de IA o descargas web suelen terminar en <code>.jpg</code> aunque por "
                    "dentro el archivo sea en realidad <code>PNG</code> o <code>WebP</code>. En el Finder de macOS, esos archivos se niegan "
                    "a mostrar vista previa —mostrando solo un icono genérico de documento JPG— y Photoshop falla al abrirlos con "
                    "«se encontró un tipo de marcador JPEG desconocido o no válido».</p>\n"
                    "<h2>Por qué el Finder de macOS no genera miniaturas</h2>\n"
                    "<p>El servicio de miniaturas del Finder (<code>QLThumbnailGenerator</code>) elige primero el decodificador según la "
                    "extensión del archivo. Cuando un archivo llamado <code>.jpg</code> empieza con los bytes mágicos de PNG "
                    "(<code>89 50 4E 47</code>) o WebP (<code>RIFF…WEBP</code>), macOS falla con <code>QLThumbnailErrorDomain error 0</code> "
                    "y recurre al icono genérico JPG de la app predeterminada.</p>\n"
                    "<h2>Corrige una foto o toda una carpeta gratis en Flipic Lens</h2>\n"
                    '<p>Desde la versión 1.0.63, <a href="/es/">Flipic Lens</a> incluye detección gratuita de extensiones erróneas y '
                    "reparación por lotes. Solo inspecciona los primeros 32 bytes de cabecera (analiza cientos de archivos en milisegundos "
                    "omitiendo con seguridad todos los archivos RAW de cámara y vídeo):</p>\n"
                    "<ol>\n"
                    "<li><strong>Corrige al vuelo mientras miras:</strong> Haz doble clic en cualquier <code>.jpg</code> dañado. Flipic Lens "
                    "muestra la imagen con normalidad y enseña un aviso descartable arriba (además de una tarjeta en Info de foto <kbd>I</kbd> "
                    "y en el menú contextual). Haz clic en <strong>Renombrar a .png</strong> para una corrección instantánea sin pérdida.</li>\n"
                    "<li><strong>Corrige toda una carpeta por lotes:</strong> Haz clic en <strong>Corregir carpeta…</strong> en el aviso o "
                    "elige <strong>Herramientas › Corregir extensiones erróneas…</strong> (también disponible en Mesa de trabajo) para listar "
                    "cada archivo PNG, JPEG, WebP, GIF, HEIC, AVIF o TIFF con extensión equivocada.</li>\n"
                    "<li><strong>Elige renombrado sin pérdida o JPEG real:</strong>\n"
                    "<ul>\n"
                    "<li><strong>Renombrar a la extensión real (recomendado, sin pérdida):</strong> Cambia solo la extensión "
                    "(<code>.jpg → .png</code>) sin recompresión, evitando colisiones de nombre y sincronizando sidecars <code>.xmp</code> / <code>.MOV</code>. "
                    "Las miniaturas del Finder aparecen al instante.</li>\n"
                    "<li><strong>Convertir a JPEG real (mantener nombre <code>.jpg</code>):</strong> Recodifica a JPEG estándar (92 % de "
                    "calidad, rellenando automáticamente fondos transparentes PNG en blanco) conservando EXIF y etiquetas del Finder.</li>\n"
                    "</ul></li>\n"
                    "</ol>\n"
                    '<p>¿Necesitas también convertir carpetas HEIC reales a JPG? Consulta <a href="/es/guides/batch-convert-heic-to-jpg-mac/">cómo convertir fotos HEIC a JPG por lotes en Mac</a>.</p>'
                ),
                "howto": [
                    "Abre una carpeta sin miniaturas JPG en Flipic Lens para Mac",
                    "Haz clic en Renombrar a .png en el aviso superior para un archivo, o elige Herramientas › Corregir extensiones erróneas… para toda la carpeta",
                    "Elige Renombrar a la extensión real (sin pérdida) o Convertir a JPEG real (mantener nombre .jpg)",
                    "Haz clic en Corregir seleccionados: el Finder de macOS renderizará al instante las miniaturas de cada foto reparada",
                ],
                "faq": [
                    (
                        "¿Por qué los archivos JPG rotos muestran el icono de mi visor en lugar de una miniatura de la foto?",
                        "Cuando macOS QuickLook no logra decodificar una miniatura, el Finder recurre al icono genérico de documento de la app configurada como predeterminada para .jpg. Corregir la extensión o convertir a JPEG real restaura las vistas previas al instante.",
                    ),
                    (
                        "¿Renombrar .jpg a .png reduce la calidad de imagen?",
                        "En absoluto. Los píxeles ya son PNG; renombrar solo corrige la extensión del archivo sin recomprimir nada.",
                    ),
                    (
                        "¿El análisis por lotes tocará mis archivos RAW de cámara (ARW, CR3, NEF, DNG)?",
                        "No. Todos los formatos RAW de cámara y los vídeos quedan explícitamente excluidos de la detección de desajustes.",
                    ),
                    (
                        "¿Es gratis Corregir extensiones erróneas?",
                        "Sí, es completamente gratuito en el núcleo de código abierto de Flipic Lens.",
                    ),
                ],
            },
            {
                "path": "/es/guides/view-exif-data-photo-info-mac/",
                "short": "Ver datos EXIF en Mac",
                "title": "Ver y borrar datos EXIF y metadatos en Mac (gratis)",
                "title_suffix": False,
                "desc": (
                    "Visor EXIF gratis sin conexión en Mac: mira cámara, lente, ISO, mapa GPS e IPTC "
                    "con I, disparos con ⌘I y elimina el GPS o serie al exportar."
                ),
                "summary": "Consulta metadatos EXIF y GPS con I, disparos con ⌘I y borra datos de ubicación al exportar",
                "published": UPDATED,
                "updated": UPDATED,
                "body": (
                    "<p>Comprobar con qué cámara y objetivo se tomó una foto, consultar la fecha de captura y la ubicación GPS, "
                    "verificar el número de disparos o asegurarte de no filtrar metadatos sensibles antes de compartir en internet "
                    "no debería obligarte a subir originales de 40 MB a webs desconocidas.</p>\n"
                    '<p><strong><a href="/es/">Flipic Lens</a></strong> ofrece a los usuarios de Mac un visor EXIF rápido, '
                    "completamente sin conexión y en dos niveles: <strong>pulsa <kbd>I</kbd> (gratis)</strong> para abrir una barra "
                    "lateral acoplada y limpia que se actualiza al pasar fotos con las flechas, o <strong>pulsa <kbd>⌘I</kbd> (Pro)</strong> "
                    "para buscar cualquier etiqueta en bruto, número de serie y MakerNote —todo se ejecuta en local en tu Mac.</p>\n"
                    "<h2>1. Visor EXIF, IPTC y GPS gratuito (pulsa I)</h2>\n"
                    f'<figure><img class="shot" src="{SHOTS}exif.webp" alt="Barra lateral de información de foto de Flipic Lens mostrando modelo de cámara, objetivo, velocidad de obturación, apertura, ISO, fecha de captura, pie de foto IPTC y perfil de color" width="1440" height="900" loading="lazy" decoding="async">'
                    "<figcaption>Pulsa I para acoplar Información de foto junto a la imagen sin taparla; pulsa ⇧I para alternar entre Esenciales y Todos los campos.</figcaption></figure>\n"
                    "<ul>\n"
                    "<li><strong>Se actualiza en vivo mientras navegas:</strong> Mantén el panel abierto mientras pulsas <kbd>←</kbd> <kbd>→</kbd> "
                    "para comparar velocidad de obturación, apertura, ISO, distancia focal, resolución, espacio de color y tamaño de archivo en toda la carpeta.</li>\n"
                    "<li><strong>Lee y traduce pies de foto IPTC:</strong> Titular, descripción, autor, copyright y palabras clave aparecen arriba "
                    "listos para copiar, con traducción en el propio dispositivo en macOS 15+.</li>\n"
                    "<li><strong>Mapa GPS bajo demanda:</strong> Las fotos con etiquetas de ubicación muestran un mapa compacto que solo se carga "
                    "al pulsar <em>Mostrar mapa</em>, manteniendo la navegación privada e instantánea (con corrección automática de coordenadas en China continental).</li>\n"
                    "</ul>\n"
                    "<h2>Finder Obtener información vs Vista Previa vs Flipic Lens</h2>\n"
                    "<table><thead><tr><th>Tarea de metadatos</th><th>Finder / Vista Previa</th><th>Flipic Lens Gratis (I)</th><th>Flipic Lens Pro (⌘I)</th></tr></thead><tbody>\n"
                    "<tr><td>Dimensiones, formato, tamaño, fecha</td><td>Básico</td><td>Completo, en vivo al pasar</td><td>Completo y buscable</td></tr>\n"
                    "<tr><td>Cámara, objetivo, exposición, ISO, perfil de color</td><td>Inspector de Vista Previa</td><td>Barra lateral en una pantalla (⇧I para Todos)</td><td>6 categorías + búsqueda de etiquetas</td></tr>\n"
                    "<tr><td>Pie de foto IPTC, palabras clave y traducción</td><td>Sin traducción</td><td>Copiar + traducción local</td><td>Vista completa + copiar</td></tr>\n"
                    "<tr><td>Disparos y números de serie de cuerpo/lente</td><td>Normalmente ocultos</td><td>—</td><td>Búsqueda MakerNotes + fijar en barra lateral</td></tr>\n"
                    "<tr><td>Borrar GPS / series al exportar</td><td>Pasos adicionales</td><td>Casillas en un clic (⌘S)</td><td>Incluido</td></tr>\n"
                    "<tr><td>Prueba de autoría sin conexión (PDF / PNG)</td><td>No compatible</td><td>—</td><td>Tomas adyacentes + hash SHA-256</td></tr>\n"
                    "</tbody></table>\n"
                    "<h2>2. Busca disparos y números de serie sin conexión (⌘I, Pro)</h2>\n"
                    f'<figure><img class="shot" src="{SHOTS}pro-exif-en.webp" alt="Inspector EXIF Pro de Flipic Lens mostrando número de serie del cuerpo NIKON Z 8, 42.857 disparos y número de serie del objetivo fijados a la barra lateral" width="1680" height="1338" loading="lazy" decoding="async">'
                    "<figcaption>Pulsa ⌘I para buscar cualquier campo o etiqueta EXIF en bruto en inglés (shutter, serial, AF, ISO) y haz clic en la chincheta para mantener los datos clave visibles en tu barra lateral habitual.</figcaption></figure>\n"
                    "<p>¿Disparas con dos cuerpos de cámara idénticos o vas a comprar una cámara u objetivo de segunda mano? Abre el "
                    "<strong>Inspector EXIF Pro (<kbd>⌘I</kbd>)</strong> para buscar directamente en MakerNotes y fijar campos como "
                    "Número de serie del cuerpo, Número de serie del objetivo y Recuento de disparos en tu barra lateral diaria. "
                    'Más detalles en nuestra <a href="/es/guides/check-shutter-count-serial-copyright-proof-mac/">guía de disparos y prueba de autoría</a>.</p>\n'
                    f'<figure><img class="shot" src="{SHOTS}copyright-proof-en.webp" alt="Generador de Prueba original de autoría y metadatos de Flipic Lens con modos Completo frente a Enmascarado, evidencia de tomas adyacentes y hash SHA-256" width="1920" height="1458" loading="lazy" decoding="async">'
                    "<figcaption>Genera un PDF o PNG sin conexión de Prueba original de autoría y metadatos directamente desde ⌘I, con modos de privacidad Completo (Apelación) y Enmascarado (Público).</figcaption></figure>\n"
                    "<h2>3. Convierte el EXIF en marcos limpios —o bórralo antes de compartir</h2>\n"
                    f'<figure><img class="shot" src="{SHOTS}exif-frame-en.webp" alt="Marco con datos EXIF de Flipic Lens en una foto de Santorini con modelo de cámara, objetivo, focal, apertura, velocidad e ISO en el margen inferior" width="1440" height="900" loading="lazy" decoding="async">'
                    "<figcaption>Pulsa ⇧B para enmarcar cualquier foto con texto automático de cámara, objetivo y exposición para tu porfolio o redes sociales, totalmente gratis.</figcaption></figure>\n"
                    "<ul>\n"
                    "<li><strong>Marcos de fotos EXIF gratis (<kbd>⇧B</kbd>):</strong> Maqueta automáticamente el cuerpo, el objetivo, "
                    "la distancia focal, la apertura, la velocidad y el ISO sobre bordes blancos, negros o desenfocados. "
                    'Consulta <a href="/es/guides/exif-photo-frame-mac/">cómo añadir un marco de foto EXIF en Mac</a>.</li>\n'
                    "<li><strong>Elimina GPS y números de serie antes de publicar (gratis):</strong> Desde Exportar (<kbd>⌘S</kbd>) o "
                    "Conversión por lotes (<kbd>⇧⌘C</kbd>), borra de forma independiente la ubicación GPS o los números de serie de "
                    "cámara y objetivo manteniendo intacto el resto de los datos de disparo.</li>\n"
                    "</ul>"
                ),
                "howto": [
                    "Abre cualquier archivo JPEG, HEIC, PNG, WebP o RAW de cámara en Flipic Lens",
                    "Pulsa I para ver cámara, objetivo, exposición, pie de foto IPTC y mapa GPS; pulsa ⇧I para alternar entre Esenciales y Todos los campos",
                    "Pulsa ⌘I (Pro / prueba de 7 días) para buscar disparos, números de serie de cuerpo/lente y MakerNotes, fijar campos en la barra lateral o exportar un PDF de prueba de autoría",
                    "Pulsa ⌘S y marca Eliminar GPS o Eliminar números de serie cuando compartas copias públicamente",
                ],
                "faq": [
                    (
                        "¿Es gratis ver los datos EXIF en Flipic Lens?",
                        "Sí. El panel acoplado Información de foto (I / ⇧I), la lectura y traducción IPTC, el mapa GPS bajo demanda, los Marcos EXIF (⇧B) y la eliminación de GPS/series al exportar son totalmente gratuitos. El Inspector EXIF Pro con búsqueda (⌘I: disparos, números de serie y fijado) y el PDF de Prueba de autoría sin conexión se incluyen en la prueba de 7 días y en la mejora Pro opcional.",
                    ),
                    (
                        "¿Flipic Lens sube mis fotos para leer los metadatos EXIF?",
                        "Nunca. Todo el análisis EXIF, IPTC, MakerNotes y los cálculos SHA-256 se ejecutan al 100 % en local en tu Mac. El mapa opcional solo se carga cuando pulsas Mostrar mapa.",
                    ),
                    (
                        "¿Por qué algunas imágenes no muestran disparos ni número de serie del objetivo?",
                        "Solo los originales de cámara sin recortar (JPG o RAW) conservan los MakerNotes del fabricante con el recuento de disparos y los números de serie. Las redes sociales y apps de mensajería suelen eliminar esas etiquetas al subir la foto.",
                    ),
                ],
            },
            {
                "path": "/es/guides/combine-photos-side-by-side-vertical-mac/",
                "short": "Unir fotos y tiras largas en Mac",
                "title": "Unir fotos lado a lado, tira vertical y cuadrícula en Mac",
                "title_suffix": False,
                "desc": (
                    "Une dos o más fotos lado a lado, en tira vertical o en cuadrícula 2×2 o 3×3 gratis "
                    "y sin conexión en Mac con el Estudio de collage de Flipic Lens."
                ),
                "summary": "Lado a lado, tiras verticales, cuadrículas 2×2 y exportación nítida",
                "published": UPDATED,
                "updated": UPDATED,
                "body": (
                    "<p>Poner dos fotos lado a lado para un antes y después, unir varias capturas en una tira vertical "
                    "o montar una cuadrícula limpia de 4 fotos no debería obligarte a subir imágenes privadas a webs "
                    "llenas de anuncios ni a abrir Photoshop.</p>\n"
                    '<p><strong><a href="/es/">Flipic Lens</a></strong> incluye el <strong>Estudio de collage</strong> '
                    "(Herramientas › Estudio de collage): las cuadrículas estándar y las tiras largas horizontales o "
                    "verticales son totalmente gratuitas y se generan en local a máxima calidad de impresión.</p>\n"
                    '<div class="collage-samples">'
                    f'<figure><img class="shot" src="{SHOTS}collage-sample-editorial.webp" alt="Fondo de papel cálido con 1 foto principal y 3 detalles equilibrados" width="1600" height="1200" loading="lazy" decoding="async"><figcaption>Papel cálido · 1 principal + 3 detalles (Lienzo libre)</figcaption></figure>'
                    f'<figure><img class="shot" src="{SHOTS}collage-sample-grid.webp" alt="Fondo de lino con cuadrícula de fotos 2×2 uniforme y bordes oscuros finos" width="1600" height="1200" loading="lazy" decoding="async"><figcaption>Lino · Cuadrícula 2×2 con bordes finos</figcaption></figure>'
                    f'<figure><img class="shot" src="{SHOTS}collage-sample-strip.webp" alt="Tira horizontal tipo tríptico sobre fondo oscuro mate con finas líneas blancas" width="1600" height="920" loading="lazy" decoding="async"><figcaption>Cuarto oscuro · Tira horizontal de 3 fotos (Gratis)</figcaption></figure>'
                    "</div>\n"
                    "<h2>Tres formas de combinar fotos sin conexión en Mac</h2>\n"
                    "<table><thead><tr><th>Objetivo de diseño</th><th>Modo</th><th>Controles</th><th>Gratis / Pro</th></tr></thead><tbody>\n"
                    "<tr><td>Lado a lado / tríptico horizontal</td><td>Tira larga (Horizontal)</td><td>Márgenes, espaciado en píxeles, bordes finos y radio</td><td>Gratis</td></tr>\n"
                    "<tr><td>Tira vertical / historia continua</td><td>Tira larga (Vertical)</td><td>Alineación automática de ancho y exportación a resolución completa</td><td>Gratis</td></tr>\n"
                    "<tr><td>Cuadrícula 2×2 / 3×3 o página de álbum</td><td>Plantillas / Lienzo libre</td><td>Texturas de papel, 1 principal + 3 detalles, subcuadrículas 2×2</td><td>Plantillas gratis · Lienzo libre Pro</td></tr>\n"
                    "</tbody></table>\n"
                    f'<figure><img class="shot" src="{SHOTS}collage-studio-en.webp" alt="Interfaz del Estudio de collage de Flipic Lens con fondo de papel, grupo 2×2 editable y controles de espaciado, borde y radio" width="1600" height="1018" loading="lazy" decoding="async">'
                    "<figcaption>Todo se renderiza en tiempo real en Herramientas › Estudio de collage; los diseños abiertos se guardan en local en Collages recientes.</figcaption></figure>\n"
                    "<h2>Cómo unir fotos en 3 pasos</h2>\n"
                    "<ol>\n"
                    "<li>Selecciona las fotos que quieras unir en el visor o la Mesa de trabajo de Flipic Lens (mantén <kbd>⌘</kbd> o pulsa <kbd>⌘A</kbd>).</li>\n"
                    "<li>Abre <strong>Herramientas › Estudio de collage</strong>.</li>\n"
                    "<li>Elige <strong>Tira larga</strong> para unir en horizontal o vertical, <strong>Plantillas</strong> para cuadrículas de 4 o 9 fotos, o <strong>Lienzo libre</strong> (Pro / prueba de 7 días) para combinar subcuadrículas sobre papel o fondos personalizados, y exporta en JPG nítido o PNG transparente.</li>\n"
                    "</ol>\n"
                    '<p>Consulta todos los detalles en nuestra <a href="/es/guides/mac-photo-collage-maker-grid-freeform/">guía de collage de fotos en Mac</a>, '
                    'o imprime hojas de contacto con varias fotos por página con <a href="/es/guides/print-multiple-photos-one-page-contact-sheet-mac/">Impresión por lotes y hojas de contacto PDF (⌘P)</a>.</p>'
                ),
                "howto": [
                    "Selecciona dos o más fotos en Flipic Lens",
                    "Abre Herramientas › Estudio de collage y elige Tira larga, Plantillas o Lienzo libre",
                    "Ajusta espaciado, bordes y radio de esquina, y exporta en JPG o PNG a resolución completa",
                ],
                "faq": [
                    (
                        "¿Es gratis unir fotos en una tira larga o cuadrícula en Mac?",
                        "Sí. Las plantillas de cuadrícula y las tiras largas horizontales y verticales de Flipic Lens son totalmente gratuitas, sin marca de agua ni límite de resolución.",
                    ),
                    (
                        "¿El Estudio de collage sube mis fotos a algún servidor?",
                        "No. Toda la maquetación y la exportación se ejecutan al 100 % en local en tu Mac.",
                    ),
                ],
            },
            {
                "path": "/es/guides/batch-resize-compress-images-mac/",
                "short": "Redimensionar y comprimir por lotes",
                "title": "Redimensionar y comprimir fotos por lotes en Mac (gratis)",
                "title_suffix": False,
                "desc": (
                    "Redimensiona por lado largo, limita el peso (MB), convierte HEIC/PNG/JPG a sRGB, "
                    "añade marcas de agua y borra GPS sin conexión en Mac con ⇧⌘C."
                ),
                "summary": "Lado largo, peso máximo en MB, sRGB, marcas de agua y borrado GPS",
                "published": UPDATED,
                "updated": UPDATED,
                "body": (
                    "<p>Formularios web limitados a 1–2 MB, clientes que piden copias en sRGB a 1600 px o carpetas que "
                    "necesitan marca de agua y borrado de GPS antes de publicar: hacerlo de una en una en Vista Previa "
                    "lleva demasiado tiempo y los compresores online implican subir archivos privados.</p>\n"
                    '<p>Pulsa <kbd>⇧⌘C</kbd> en <strong><a href="/es/">Flipic Lens</a></strong> para abrir el cuadro '
                    "gratuito y sin conexión de <strong>Conversión por lotes</strong> y procesar toda la carpeta sin tocar "
                    "los originales.</p>\n"
                    f'<figure><img class="shot" src="{SHOTS}convert.webp" alt="Cuadro de Conversión por lotes de Flipic Lens mostrando selector de formato, control de calidad y carpeta de salida" width="1440" height="900" loading="lazy" decoding="async">'
                    "<figcaption>⇧⌘C guarda las copias redimensionadas y convertidas en otra carpeta con progreso en vivo y opción Cancelar/Esc.</figcaption></figure>\n"
                    "<h2>Todo lo que hace una pasada por lotes sin conexión (Gratis)</h2>\n"
                    "<ul>\n"
                    "<li><strong>Redimensionar por lado largo:</strong> Limita el ancho o el alto a 1080, 1600, 2048 px o cualquier tamaño personalizado.</li>\n"
                    "<li><strong>Limitar el peso máximo (MB):</strong> Mantén automáticamente cada foto exportada por debajo del tamaño en MB que necesites.</li>\n"
                    "<li><strong>Convertir formatos y sRGB:</strong> Convierte entre JPEG, PNG y HEIC con conversión opcional a sRGB para colores consistentes en web.</li>\n"
                    "<li><strong>Borrado de privacidad:</strong> Elimina de forma independiente las coordenadas GPS y los números de serie de cámara/lente conservando los datos de exposición.</li>\n"
                    "<li><strong>Marcas de agua y marcos EXIF:</strong> Aplica marcas de texto o logotipo guardadas (con numeración <code>{index}</code>) o marcos EXIF limpios a todo el lote.</li>\n"
                    "</ul>\n"
                    f'<figure><img class="shot" src="{SHOTS}wm-editor-en.webp" alt="Editor de marcas de agua de Flipic Lens con vista previa en mosaico y controles de ángulo y opacidad" width="1440" height="900" loading="lazy" decoding="async">'
                    "<figcaption>Aplica marcas de agua reutilizables de texto o logotipo en cualquier lote sin modificar los originales.</figcaption></figure>\n"
                    '<p>¿Solo necesitas convertir fotos del iPhone? Consulta <a href="/es/guides/batch-convert-heic-to-jpg-mac/">4 formas de convertir HEIC a JPG por lotes en Mac</a>, '
                    'o añade datos de disparo con <a href="/es/guides/exif-photo-frame-mac/">Marcos de fotos EXIF (⇧B)</a>.</p>'
                ),
                "howto": [
                    "Abre tu carpeta en Flipic Lens (o selecciona un subconjunto de imágenes)",
                    "Pulsa ⇧⌘C para abrir Conversión por lotes y elige JPEG/PNG/HEIC, píxeles del lado largo o peso máximo en MB",
                    "Opcionalmente activa sRGB, borrado de GPS/series o una marca de agua, elige una carpeta de destino e inicia",
                ],
                "faq": [
                    (
                        "¿La conversión por lotes sobrescribe mis fotos originales?",
                        "Nunca. Flipic Lens siempre guarda los resultados en una carpeta o subcarpeta aparte, no sobrescribe originales con el mismo nombre y permite cancelar con Esc.",
                    ),
                    (
                        "¿Puedo comprimir fotos para que pesen menos de 1,5 MB o 2 MB cada una?",
                        "Sí. Tanto Exportar (⌘S) como Conversión por lotes (⇧⌘C) permiten fijar un tamaño máximo objetivo en MB.",
                    ),
                ],
            },
            {
                "path": "/es/guides/copy-text-from-image-mac-offline/",
                "short": "Copiar texto de imágenes sin conexión",
                "title": "Copiar texto de cualquier imagen en Mac sin conexión (OCR)",
                "title_suffix": False,
                "desc": (
                    "Copia texto de capturas, documentos y fotos en Mac sin subir nada. OCR instantáneo "
                    "gratis en Flipic Lens y modelo opcional de 13 MB para tablas."
                ),
                "summary": "OCR instantáneo al abrir, tablas listas para Excel y cero subidas",
                "published": UPDATED,
                "updated": UPDATED,
                "body": (
                    "<p>Sacar el texto de una captura de pantalla, un recibo, un cartel o una tabla impresa no debería "
                    "obligarte a subir documentos confidenciales a una web de OCR. <strong><a href=\"/es/\">Flipic Lens</a></strong> "
                    "ejecuta reconocimiento de texto sin conexión en cuanto se abre cualquier imagen: totalmente gratis y sin esperas.</p>\n"
                    f'<figure><img class="shot" src="{SHOTS}browse-01.webp" alt="Visor de imágenes de Flipic Lens listo para seleccionar texto sin conexión al navegar una carpeta" width="1440" height="900" loading="lazy" decoding="async">'
                    "<figcaption>Abre cualquier foto o captura y selecciona el texto al instante con el ratón, o haz clic derecho › Copiar todo el texto de la imagen.</figcaption></figure>\n"
                    "<h2>Por qué el OCR de Flipic Lens resulta tan cómodo</h2>\n"
                    "<ul>\n"
                    "<li><strong>Instantáneo al abrir y preescaneo de vecinas:</strong> Al pasar fotos con las flechas, la anterior y la siguiente ya están reconocidas en segundo plano.</li>\n"
                    "<li><strong>Modelo local opcional de ~13 MB:</strong> Descárgalo una vez en <em>Ajustes › Visualización › Texto</em> (PP-OCRv6 Small, Apache-2.0) para una precisión mucho mayor en capturas, documentos y recibos, y para <strong>pegar tablas directamente en Excel o Numbers con las celdas intactas</strong>.</li>\n"
                    "<li><strong>100 % privado y sin conexión:</strong> Tus contratos, documentos de identidad y capturas de código nunca salen de tu Mac.</li>\n"
                    "<li><strong>Buscar texto en toda la carpeta (Pro):</strong> Pulsa <kbd>⌘F</kbd> y escribe palabras como «factura» o «WiFi» para filtrar todas las fotos que contengan ese texto.</li>\n"
                    "</ul>\n"
                    f'<figure><img class="shot" src="{SHOTS}pro-text-en.webp" alt="Búsqueda de texto en Flipic Lens filtrando una carpeta por la palabra invoice" width="1440" height="900" loading="lazy" decoding="async">'
                    "<figcaption>Copiar texto en cualquier foto abierta es gratis; Pro añade la búsqueda por texto en toda la carpeta con ⌘F.</figcaption></figure>\n"
                    '<p>¿Buscas leer pies de foto guardados en los metadatos? Consulta <a href="/es/guides/read-iptc-caption-mac/">Cómo leer pies de foto IPTC en Mac</a>.</p>'
                ),
                "howto": [
                    "Abre cualquier captura, foto de documento o imagen en Flipic Lens",
                    "Arrastra para seleccionar el texto directamente sobre la imagen o haz clic derecho › Copiar todo el texto de la imagen",
                    "Opcional: descarga el modelo local de ~13 MB en Ajustes › Visualización › Texto para mayor precisión y pegado de tablas en hojas de cálculo",
                ],
                "faq": [
                    (
                        "¿Copiar texto de imágenes en Flipic Lens es gratis y sin conexión?",
                        "Sí. Tanto el reconocimiento integrado como el modelo opcional de alta precisión de ~13 MB se ejecutan completamente sin conexión en tu Mac de forma gratuita: nada se sube a internet.",
                    ),
                    (
                        "¿Puedo pegar las tablas reconocidas directamente en Excel o Numbers?",
                        "Sí. Tras descargar el modelo opcional de ~13 MB en Ajustes › Visualización › Texto, las tablas copiadas conservan sus filas y columnas al pegarlas en Excel o Numbers.",
                    ),
                ],
            },
            {
                "path": "/es/guides/mac-photo-viewer-like-windows/",
                "short": "Visor de fotos como Windows",
                "title": "Visor de fotos para Mac como Windows (flechas y zoom)",
                "title_suffix": False,
                "desc": (
                    "¿Echas de menos Fotos de Windows en Mac? Abre una imagen y usa flechas para pasar la carpeta, "
                    "zoom con rueda del ratón, tecla 0 al 100 %, EXIF (I) y ⌘⌫."
                ),
                "summary": "Doble clic, flechas, zoom con rueda, EXIF y Papelera como en Windows",
                "published": UPDATED,
                "updated": UPDATED,
                "body": (
                    "<p>Si vienes de Windows, una de las cosas que más se echan de menos en macOS es algo tan sencillo como "
                    "abrir una foto con doble clic y recorrer toda la carpeta con las flechas, acercar con la rueda del ratón "
                    "y enviar las tomas fallidas a la Papelera sin importar nada a ninguna biblioteca. Si buscas un "
                    "<strong>visor de fotos para Mac como Windows</strong>, esta guía te explica por qué las herramientas "
                    "integradas del Mac se quedan cortas y cómo recuperar ese flujo exacto con "
                    '<strong><a href="/es/">Flipic Lens</a></strong>.</p>\n'
                    "<h2>Dónde se quedan cortos Vista Previa y Vista Rápida</h2>\n"
                    "<p><strong>Vista Previa</strong> está pensada como lector y editor de documentos, no como explorador de "
                    "carpetas. Cuando haces doble clic en una sola imagen, solo abre ese archivo, así que las "
                    "<strong>flechas siguiente foto Mac</strong> no avanzan por el resto de la carpeta a menos que selecciones "
                    "y abras varias fotos en una misma ventana (consulta nuestra guía completa sobre "
                    '<a href="/es/guides/mac-preview-next-image/">cómo pasar a la siguiente foto en Vista Previa de Mac</a>). '
                    "Además, los atajos de Apple dedican las flechas arriba/abajo a la barra lateral y obligan a pulsar "
                    "<kbd>⌘+</kbd> y <kbd>⌘−</kbd> para acercar o alejar.</p>\n"
                    "<p><strong>Vista Rápida</strong> (la tecla <kbd>Espacio</kbd> en el Finder) se acerca un poco más porque "
                    "sigue tu selección, pero sigue sin ser un visor de carpeta independiente: al cerrar la ventana se termina "
                    "la sesión, el zoom con rueda hacia el cursor no funciona igual y no dispones de una tira de miniaturas ni "
                    "de un panel de metadatos EXIF completo.</p>\n"
                    "<h2>Flipic Lens: la experiencia de Fotos de Windows en Mac</h2>\n"
                    "<p>Flipic Lens es un visor de fotos gratuito y de código abierto (MIT) para macOS que lee la carpeta "
                    "directamente desde el disco. Haces doble clic en una imagen y al instante tienes toda la carpeta cargada "
                    "en la tira inferior de miniaturas, lista para navegar sin importar ni crear catálogos.</p>\n"
                    "<ul>\n"
                    "<li><strong>Flechas izquierda y derecha (<kbd>←</kbd> / <kbd>→</kbd>):</strong> pasa de la foto anterior a la siguiente en toda la carpeta respetando el orden actual (nombre, fecha de disparo o fecha de modificación).</li>\n"
                    "<li><strong>Zoom rueda ratón y gesto de pellizco:</strong> gira la rueda del ratón o pellizca en el trackpad para ampliar exactamente alrededor del puntero, igual que en Fotos de Windows o Honeyview.</li>\n"
                    "<li><strong>Comprobación instantánea al 100 % (<kbd>0</kbd>):</strong> mantén pulsada la tecla <kbd>0</kbd> para ver la foto al 100 % justo bajo el cursor y revisar la nitidez; al soltarla vuelves a la vista ajustada a la ventana.</li>\n"
                    "<li><strong>Información EXIF al instante (<kbd>I</kbd>):</strong> pulsa <kbd>I</kbd> para mostrar u ocultar los datos de disparo (cámara, objetivo, distancia focal, apertura, velocidad, ISO, perfil de color y fecha).</li>\n"
                    "<li><strong>Mover a la Papelera (<kbd>⌘⌫</kbd>) y deshacer (<kbd>⌘Z</kbd>):</strong> pulsa <kbd>⌘⌫</kbd> para descartar la imagen actual enviándola a la Papelera de macOS. Si cambias de opinión, <kbd>⌘Z</kbd> recupera al instante la última foto eliminada.</li>\n"
                    "<li><strong>Valoraciones rápidas (<kbd>1</kbd>–<kbd>5</kbd> y <kbd>P</kbd>):</strong> si además quieres separar tus favoritas, puntúa con las teclas 1–5. Las estrellas se guardan en formato XMP estándar compatible con Lightroom.</li>\n"
                    "</ul>\n"
                    "<h2>Cómo configurarlo como visor de fotos predeterminado</h2>\n"
                    "<p>Para que cualquier doble clic en el Finder abra tus fotos directamente en Flipic Lens, sigue estos pasos:</p>\n"
                    "<ol>\n"
                    "<li>En el Finder, selecciona una foto (por ejemplo, un archivo <code>.jpg</code>).</li>\n"
                    "<li>Pulsa <kbd>⌘I</kbd> para abrir la ventana <strong>Obtener información</strong>.</li>\n"
                    "<li>Despliega el apartado <strong>Abrir con</strong> y elige <strong>Flipic Lens</strong> en la lista.</li>\n"
                    "<li>Haz clic en <strong>Cambiar todo</strong> y confirma para aplicarlo a todos los archivos de ese tipo.</li>\n"
                    "<li>Repite el proceso para los demás formatos que uses a menudo: <code>.png</code>, <code>.heic</code>, <code>.webp</code>, <code>.avif</code> o archivos RAW de cámara (<code>.cr3</code>, <code>.arw</code>, <code>.nef</code>, <code>.dng</code>).</li>\n"
                    "</ol>\n"
                    "<h2>Un flujo rápido incluso en discos externos</h2>\n"
                    "<p>Al no depender de una base de datos ni de una importación previa, Flipic Lens resulta especialmente cómodo "
                    "cuando abres carpetas en tarjetas SD o discos externos. Puedes recorrer cientos de capturas con las flechas, "
                    "verificar el foco en un segundo con <kbd>0</kbd>, consultar los parámetros de exposición con <kbd>I</kbd> y "
                    "limpiar duplicados con <kbd>⌘⌫</kbd> sabiendo que <kbd>⌘Z</kbd> deshace el último borrado.</p>\n"
                    "<p>Si en Windows también echabas de menos herramientas clásicas como la conversión por lotes o el redimensionado "
                    'rápido de IrfanView, visita nuestra comparativa de <a href="/es/guides/irfanview-for-mac/">alternativas a IrfanView para Mac</a>. '
                    "Allí encontrarás los mejores reemplazos nativos y cómo usar la conversión por lotes sin conexión con <kbd>⇧⌘C</kbd>.</p>"
                ),
                "howto": [
                    "Selecciona una imagen en el Finder, pulsa ⌘I, elige Flipic Lens en «Abrir con» y haz clic en «Cambiar todo»",
                    "Haz doble clic en cualquier foto de una carpeta para abrirla y pulsa ← o → para navegar por toda la carpeta",
                    "Usa la rueda del ratón o pellizca para hacer zoom hacia el cursor, y mantén pulsada la tecla 0 para ver al 100 %",
                    "Pulsa I para consultar los datos EXIF y ⌘⌫ para enviar descartes a la Papelera (⌘Z recupera la última foto)",
                ],
                "faq": [
                    (
                        "¿Existe un visor de fotos para Mac gratis parecido a Fotos de Windows?",
                        "Sí. Flipic Lens es gratuito y de código abierto (MIT), lee carpetas directamente sin importar y te permite pasar fotos con las flechas desde un solo doble clic.",
                    ),
                    (
                        "¿Cómo usar las flechas para ver la siguiente foto en Mac?",
                        "En Vista Previa necesitas abrir varias imágenes juntas en la misma ventana. Con Flipic Lens basta abrir una sola foto de la carpeta: las teclas ← y → recorren al instante todas las demás.",
                    ),
                    (
                        "¿Cómo hacer zoom con la rueda del ratón y borrar fotos como en Windows?",
                        "En Flipic Lens gira la rueda del ratón o pellizca en el trackpad para ampliar hacia el puntero, mantén pulsada la tecla 0 para ver al 100 % y pulsa ⌘⌫ para enviar la foto a la Papelera (⌘Z la devuelve).",
                    ),
                    (
                        "¿Cómo veo los datos EXIF y dejo Flipic Lens como visor predeterminado?",
                        "Pulsa la tecla I mientras ves una foto para abrir o cerrar el panel EXIF. Para dejarlo predeterminado, selecciona una imagen en el Finder, pulsa ⌘I, elige Flipic Lens en «Abrir con» y pulsa «Cambiar todo».",
                    ),
                ],
            },
        ],
    }
