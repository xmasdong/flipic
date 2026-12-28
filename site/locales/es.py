"""Spanish (es) locale pack for Flipic Lens."""


def get_locale(SIZE: str, UPDATED: str, SHOTS: str, STORE_NAME: str = "") -> dict:
    store_former = f" (publicada inicialmente como {STORE_NAME})" if STORE_NAME else ""
    T = {
        "lang": "es",
        "home": "/es/",
        "features": "Funciones",
        "guides": "Guías",
        "faq": "FAQ",
        "other": "English",
        "download": "Descargar gratis para Mac",
        "github_alt": (
            'o descárgalo desde <a href="{gh}/releases/latest">GitHub</a> o el '
            '<a href="{store}">Mac App Store</a> (¿lo instalaste desde ahí? '
            '<a href="{review}">deja una valoración</a>)'
        ),
        "facts": [
            "Gratis y de código abierto",
            f"Descarga de unos {SIZE}",
            "macOS 12 o posterior",
            "Apple Silicon e Intel",
            "Notarizado por Apple",
            "Sin cuenta",
        ],
        "phone": (
            "Flipic Lens es una app para Mac y no se puede instalar en el móvil. "
            "Copia la dirección y ábrela en el navegador de tu Mac."
        ),
        "phone_btn": "Copiar flipic.app",
        "phone_done": "Copiado. Pégalo en tu Mac.",
        "crumbs_home": "Flipic Lens",
        "crumbs_guides": "Guías",
        "updated": f"Actualizado el {UPDATED}",
        "cta": (
            "Flipic Lens es un visor de imágenes gratuito y de código abierto para Mac: "
            "haz doble clic en una foto y recorre toda la carpeta con las teclas de flecha."
        ),
        "related": "Más guías",
        "footer_credit": (
            "Las fotos de las capturas proceden de Wikimedia Commons, todas bajo CC0: "
            "Santorini de Aidan Meyer y Anthony Delanoix, lago Bled de Aleš Krivec, "
            "Hallstatt de Fineas Anton y Martin Horák, Islandia de Alexandre Godreau, "
            "Yosemite de John Salzarulo y Yangshuo de Manon Boyer."
        ),
        "footer_line": "Flipic Lens {v} · Licencia MIT · antes PixDeck",
        "src": "Código fuente",
        "feedback": "Comentarios",
        "releases": "Notas de versión",
        "privacy": "Privacidad",
        "terms": "Términos",
        "og_locale": "es_ES",
        "skip": "Saltar al contenido",
        "gh_label": "Dar estrella a Flipic Lens en GitHub",
        "brew": "O con Homebrew: ",
        "stage_label": "Demostración del producto",
        "tab_reel": "▶ Vídeo de 42 s",
        "tab_deck": "← → Prueba las flechas (8 fotos)",
        "reel_meta": (
            "Demo real de 42 s: paso instantáneo de RAW, mantén 0 para comprobar el enfoque al 100 %, "
            "herramientas gratuitas H/J/K/A, Modo limpieza local para ojos cerrados, Mesa de trabajo Pro, "
            "estilos de película/LUT y marcos EXIF (activa el sonido abajo a la derecha para oír los toques de tecla)."
        ),
        "video_name": "Flipic Lens: vídeo de 42 s (visor de fotos Mac, culling RAW, 24 filtros y collage)",
        "video_desc": (
            "Demostración real de 42 segundos: haz doble clic y pasa más de 20 formatos RAW de cámara, "
            "mantén 0 para comprobar el enfoque al 100 %, puntúa de 1 a 5 estrellas en XMP para Lightroom, "
            "usa las ayudas gratuitas H/J/K/A, Modo limpieza local, Mesa de trabajo Pro con multicomparación, "
            "estilos de película/LUT y marcos con datos EXIF."
        ),
        "updated_prefix": "Actualizado el ",
        "wm_tail": " y marca de agua",
        "media_lang": "es",
        "pro_path": "/es/pro/",
        "legal_prefix": "/en",
        "app_features": [
            "Navegación directa por carpetas y RAW de cámara con las flechas, sin importar ni crear catálogo",
            "Mantén 0 para hacer zoom al 100 % en el puntero; C y ⇧C para comparar 2 o 4 fotos sincronizadas",
            "Valoraciones de 1 a 5 estrellas y etiquetas de color en XMP estándar (compatibles con Lightroom y Capture One)",
            "Inspección gratuita en el visor: H histograma, J aviso de recorte, K focus peaking, A punto AF de la cámara",
            "Modo limpieza local para agrupar ráfagas, duplicados, ojos cerrados y fotos borrosas",
            "Caché local de 500 MB en el SSD interno para discos externos y escaneo rápido de los primeros 4 MB del RAW",
            "Marcos con datos EXIF, renombrado por lotes con plantillas EXIF, conversión por lotes, marcas de agua y limpieza de metadatos",
            "Pro opcional: Mesa de trabajo en cuadrícula, zoom a los ojos, filtrado por lista de cliente y LUT 3D .cube personalizadas",
        ],
    }

    HOME = {
        "title": "Flipic Lens: visor de fotos gratis para Mac, rápido y ligero",
        "desc": (
            "Visor de fotos gratis y ligero para Mac: flechas, 46+ formatos, EXIF (I), copiar texto, collage e impresión, "
            "más culling RAW y XMP de Lightroom."
        ),
        "eyebrow": "Visor de fotos rápido, gratis y ligero para Mac",
        "h1": "El visor de fotos en Mac<br>como debería ser",
        "lede": (
            "Flipic Lens es un visor de fotos gratuito, rápido y ligero para Mac. "
            "Haz doble clic en cualquier imagen y recorre toda la carpeta con las teclas de flecha en más de 46 formatos "
            "(JPG, PNG, HEIC, WebP, AVIF, PSD y más de 20 RAW). Pulsa I para ver los datos EXIF, copia texto directamente "
            "desde la foto, crea collages o imprime varias fotos por página; y cuando vuelvas de una sesión, mantén 0 para "
            "comprobar el enfoque al 100 % y puntúa de 1 a 5 estrellas en XMP compatible con Lightroom y Capture One."
        ),
        "deck_hint": "Esta es la ventana real de Flipic Lens. Pulsa <kbd>←</kbd><kbd>→</kbd> en tu teclado para pasar fotos",
        "deck_alt": "Flipic Lens mostrando la foto {n} de una carpeta",
        "prev": "Anterior",
        "next": "Siguiente",
        "features": [
            [
                "filmstrip.webp",
                "Tira de miniaturas inferior y flechas de navegación en Flipic Lens",
                "Recorre la tarjeta sin importar nada",
                (
                    "<p>Haz doble clic en cualquier foto de la carpeta y pulsa <kbd>→</kbd> para pasar a la siguiente o "
                    "<kbd>←</kbd> para volver a la anterior. Haz clic en <kbd>⇅</kbd> arriba a la derecha (o clic derecho › Ordenar por) "
                    "para cambiar al vuelo entre Igual que en el Finder, Nombre, Fecha de captura, Fecha de incorporación, Tamaño "
                    "o Valoración; desplázate libremente por la tira inferior con la rueda o el trackpad y usa los botones "
                    "laterales del ratón para pasar fotos.</p>"
                    "<p>Las siguientes fotos se preparan en segundo plano, y las vistas previas de discos duros externos o "
                    "tarjetas SD en exFAT se almacenan en caché en el SSD interno de tu Mac, de modo que volver a abrir o "
                    "reconectar la unidad navega casi a velocidad local. Pulsa <kbd>Espacio</kbd> para ajustar la ventana a la "
                    "proporción exacta de la foto.</p>"
                ),
            ],
            [
                "zoom.webp",
                "Zoom al 100 % bajo el puntero en Flipic Lens para comprobar el enfoque",
                "Mantén 0 para comprobar el enfoque",
                (
                    "<p>Apunta a los ojos o a la zona que debe estar nítida y mantén pulsado <kbd>0</kbd> para ampliar al 100 % "
                    "en ese punto; verás al instante si está en foco. Suelta para volver a ver la foto entera. El pellizco y la "
                    "rueda del ratón también hacen zoom sobre el puntero.</p>"
                    "<p>¿Dudas entre varias fotos de una ráfaga? Pulsa <kbd>C</kbd> para poner dos lado a lado (<kbd>⇧C</kbd> "
                    "para cuatro); el zoom y el encuadre se mueven sincronizados para comparar exactamente el mismo punto.</p>"
                ),
            ],
            [
                "inspect-suite-en.webp",
                "Panel de inspección en visor único de Flipic Lens con histograma RGB en vivo abajo a la izquierda, aviso rojo de altas luces, focus peaking en cian, recuadro verde del punto AF y barra superior con Mesa de trabajo y orden rápido",
                "Histograma, recorte, focus peaking y punto AF",
                (
                    "<p>Haz una revisión técnica completa antes de importar en ningún sitio: pulsa <kbd>H</kbd> para ver el "
                    "histograma RGB y de luminancia en vivo (con porcentaje de sombras y luces recortadas), <kbd>J</kbd> para "
                    "las cebras en rojo de altas luces y azul de sombras, <kbd>K</kbd> para el focus peaking en cian y "
                    "<kbd>A</kbd> para superponer el recuadro del punto de enfoque AF de la cámara.</p>"
                    "<p>Lee metadatos AF de EXIF SubjectArea, XMP MWG-RS y MakerNotes de Sony y Fujifilm, y mantiene todas las "
                    "capas alineadas al girar 90°. Las cuatro herramientas de inspección son totalmente gratuitas.</p>"
                ),
            ],
            [
                "settings-en.webp",
                "Ventana de Ajustes de Flipic Lens con atajos de teclado personalizables",
                "Estrellas y marcas que Lightroom reconoce",
                (
                    "<p>Pulsa del <kbd>1</kbd> al <kbd>5</kbd> para puntuar (volver a pulsar el mismo número quita la puntuación), "
                    "del <kbd>6</kbd> al <kbd>9</kbd> para etiquetas de color rojo, amarillo, verde o azul, y <kbd>P</kbd> para "
                    "marcar las elegidas. Valoraciones y etiquetas se guardan como XMP estándar (incluido <code>xmp:Label</code>), "
                    "compatible con Lightroom, Bridge y Capture One; en JPEG y HEIC los metadatos se actualizan sin recomprimir, "
                    "y en RAW se escriben en un archivo sidecar .xmp con el mismo nombre.</p>"
                    "<p>Cuando termines, <kbd>⇧P</kbd> muestra solo las marcadas —o filtra por una puntuación mínima— y "
                    "con <kbd>⇧⌘E</kbd> puedes elegir «Resultados del filtro actual» para copiarlas todas a otra carpeta. Todos los atajos se pueden cambiar en Ajustes.</p>"
                ),
            ],
            [
                "cleanup-en.webp",
                "Modo limpieza de Flipic Lens agrupando ráfagas similares",
                "Ráfagas, ojos cerrados y fotos borrosas, agrupadas por ti",
                (
                    "<p>Después de un evento, pulsa <kbd>⇧⌘K</kbd> para abrir el Modo limpieza. Flipic Lens analiza la carpeta "
                    "en tu propio Mac y agrupa ráfagas similares, duplicados exactos, ojos cerrados y tomas borrosas, señalando "
                    "la foto más nítida de cada grupo.</p>"
                    "<p>Tú decides qué se queda y qué se va. No se borra nada hasta que pulsas Trasladar a la papelera, y "
                    "<kbd>⌘Z</kbd> lo deshace al momento. Las parejas RAW y JPG con el mismo nombre se tratan juntas.</p>"
                ),
            ],
            [
                "exif.webp",
                "Panel de información de foto de Flipic Lens con cámara, objetivo y exposición",
                "Datos de disparo solo cuando los necesitas",
                (
                    "<p>Por defecto la ventana muestra únicamente la foto. Pulsa <kbd>I</kbd> para ver la cámara, el objetivo, "
                    "la velocidad de obturación, la apertura, el ISO, la fecha de captura, los pies de foto IPTC y el perfil de "
                    "color a la derecha; la foto se desplaza para no quedar tapada. Pulsa <kbd>Esc</kbd> para cerrar.</p>"
                    "<p>Las fotos con GPS incluyen un pequeño mapa que solo se carga al pulsar Mostrar mapa, con corrección "
                    "automática de coordenadas para fotos tomadas en China continental. Las fotos HDR de iPhone también se "
                    "muestran en HDR real en pantallas compatibles.</p>"
                ),
            ],
            [
                "exif-frame-en.webp",
                "Marco con datos EXIF de Flipic Lens en una foto de Santorini con borde blanco de galería, mostrando SONY ILCE-7M4, FE 35mm F1.4 GM y 35mm f/8 1/2000s ISO 100 en el margen inferior",
                "Marcos con datos EXIF con un solo atajo",
                (
                    "<p>Pulsa <kbd>⇧B</kbd> para enmarcar una foto para Instagram, tu porfolio o pruebas de impresión, y marca "
                    "Datos EXIF para maquetar automáticamente el cuerpo de cámara, el objetivo, la focal, la apertura, la "
                    "velocidad, el ISO y la fecha en el borde inferior.</p>"
                    "<p>Elige márgenes uniformes con proporción original o formatos para redes como 4:5, 1:1 y 16:9 con fondo "
                    "blanco, negro, desenfocado o personalizado: el contraste del texto se adapta solo. Funciona al guardar "
                    "una foto, en Exportar como (⌘S), en Conversión por lotes y en preajustes Pro, completamente gratis.</p>"
                ),
            ],
        ],
        "film_feature": [
            "film-en.webp",
            "Panel Estilos de película de Flipic Lens: diez muestras de la foto actual con deslizadores de Intensidad, Grano y Halación",
            "Da a tus fotos el color de la película",
            (
                "<p>Pulsa <kbd>⇧F</kbd> para abrir el panel Estilos de película. Cada muestra enseña la foto actual con ese "
                "aspecto y se cambia con un clic. Incluye diez estilos: un retrato cálido, un cálido cotidiano, color intenso "
                "tipo diapositiva, menta fresca, color fino y vivo, un estilo nocturno cinematográfico, un gris documental "
                "contenido y tres en blanco y negro.</p>"
                "<p>Tres deslizadores ajustan Intensidad, Grano y Halación. El estilo permanece activo mientras pasas fotos "
                "para ver cómo encaja en toda la serie. Mantén <kbd>\\</kbd> para ver el original, pulsa <kbd>G</kbd> para "
                "activar o desactivar el estilo y <kbd>,</kbd> / <kbd>.</kbd> para alternar entre el anterior y el siguiente.</p>"
                "<p>Solo cambia lo que ves; tus archivos originales no se tocan. Para conservar el resultado, pulsa Guardar una "
                "copia…; la información de cámara, el pie de foto y la ubicación se mantienen. Exportar, Convertir formato por "
                "lotes y los preajustes de exportación también aplican el estilo en bloque. Vídeos, imágenes animadas y fotos "
                "HDR no se alteran.</p>"
                "<p>Retrato cálido y B/N clásico son gratuitos. Los otros ocho estilos y la importación de LUT 3D .cube "
                "personalizadas forman parte de Pro, y todo funciona durante la prueba de 7 días.</p>"
            ),
        ],
        "wm_feature": [
            "wm-editor-en.webp",
            "Ventana Marcas de agua de exportación de Flipic Lens: vista previa de una marca de agua de texto en mosaico sobre un documento de ejemplo",
            "Marca de agua en las copias que exportas",
            (
                "<p>¿Vas a enviar copia de un documento de identidad o pruebas a un cliente? Añade una marca de agua a la "
                "copia exportada: texto o tu propia imagen (como un logotipo), repetida en mosaico diagonal o colocada una "
                "sola vez en cualquiera de nueve posiciones, con tamaño, opacidad, color y ángulo ajustables.</p>"
                "<p>Trae tres estilos de partida: Solo para verificación, Prueba y Firma. El texto admite numeración "
                "automática <code>{index}</code> para pruebas numeradas de clientes, y puedes escribir una línea puntual para "
                "una sola exportación sin alterar tu marca de agua guardada.</p>"
                "<p>Elígela en Exportar como (⌘S), en Convertir formato por lotes y, con Pro, en preajustes de exportación, o "
                "ve directo a Archivo › Exportar con marca de agua…. Los originales nunca se modifican y los vídeos o imágenes "
                "animadas se omiten. Una marca de agua dificulta la reutilización, pero no la impide: no dependas solo de ella "
                "en documentos sensibles.</p>"
            ),
        ],
        "more_title": "Más funciones",
        "more": [
            [
                "Seleccionar y copiar texto en cualquier foto (gratis)",
                "El texto de la foto se reconoce nada más abrirla: arrastra para seleccionar, copiar o consultar, o clic derecho › Copiar todo el texto de la imagen para extraer toda la página. Para capturas, documentos y tablas, descarga el modelo opcional de ~13 MB en Ajustes › Visualización › Texto y logra mucha mayor precisión; las tablas se pegan en Numbers o Excel manteniendo celdas. Todo se procesa en tu Mac sin subir ninguna imagen.",
            ],
            [
                "Orden rápido (⇅) + tira inferior con desplazamiento libre",
                "Tanto la barra superior derecha del Visor (y clic derecho › Ordenar por) como las 5 vistas de la Mesa de trabajo ofrecen el menú rápido ⇅ para ordenar Igual que en el Finder, por Nombre, Fecha de captura, Fecha de incorporación, Tamaño o Valoración. Desplaza la tira de miniaturas con rueda o trackpad sin cambiar la foto en pantalla (haz clic en cualquier miniatura para saltar a ella o usa los botones laterales 3/4 del ratón para pasar fotos).",
            ],
            [
                "Detectar y corregir extensiones de imagen incorrectas (gratis)",
                "Imágenes PNG o WebP guardadas como .jpg rompen las miniaturas del Finder y dan error en Photoshop. Flipic Lens detecta el desajuste al abrirlas en un aviso superior y en Información de foto, y Herramientas › Corregir extensiones incorrectas… escanea toda la carpeta en milisegundos para renombrar sin pérdidas (sincronizando .xmp/.MOV) o convertir a JPEG real con fondo blanco para transparencias.",
            ],
            [
                "Aceleración profunda para exFAT y discos duros externos",
                "En discos duros externos, tarjetas SD exFAT y carpetas de red: lecturas secuenciales POSIX de bloques grandes, cola de E/S en serie por volumen, lectura rápida de los primeros 4 MB del RAW para la vista previa incrustada, cero búsquedas de etiquetas Finder o archivos AppleDouble, además de una caché local de 500 MB en el SSD del Mac (configurable o borrable en Ajustes › Visualización › Discos externos).",
            ],
            [
                "Mapa de ubicación alineado en China",
                "Pulsa I y las fotos con GPS muestran dónde se tomaron. Las fotos tomadas en China continental convierten automáticamente sus coordenadas al sistema local para que el marcador no aparezca desplazado cientos de metros; Hong Kong, Macao, Taiwán y el resto del mundo no requieren conversión. El mapa solo se carga cuando lo pides.",
            ],
            [
                "4 fotos en el Visor, 2 a 9 en Mesa de trabajo y exportación por lotes",
                "Pulsa ⇧C en el Visor para comparar 4 fotos de una ráfaga lado a lado con zoom y encuadre sincronizados; la Mesa de trabajo Pro permite elegir de 2 a 9 fotos en una cuadrícula adaptable sincronizada con la tarjeta derecha de Información de foto. Tanto el Visor como la Mesa de trabajo admiten ⌘A Seleccionar todo junto con Exportar como (⌘S), Cambiar tamaño, Marca de agua y Preajustes por lotes.",
            ],
            [
                "Abrir en tu editor",
                "⌘E abre la foto actual en Photoshop, Lightroom o Capture One —o su archivo RAW si existe uno con el mismo nombre.",
            ],
            [
                "RAW y JPG como una sola foto (Pro)",
                "Si disparas en RAW + JPG, ambos archivos con el mismo nombre se muestran como una sola foto; pulsa V para alternar entre ellos. Valoraciones, marcas y borrados se aplican una sola vez a la pareja.",
            ],
            [
                "Filtrar por la lista de nombres del cliente (Pro)",
                "Pega la lista desordenada de nombres o números finales que te envió el cliente por chat o correo (Foto › Filtrar por lista de nombres…) para emparejar archivos entre extensiones (.JPG → .ARW) y parejas RAW+JPG, y luego filtrar, marcar o exportar originales.",
            ],
            [
                "Importar LUT 3D .cube personalizadas (Pro)",
                "Importa archivos LUT 3D .cube de 17/33/64/65 puntos de Sony, Fujifilm, DaVinci Resolve o Adobe directamente en Estilos de película (⇧F), con vistas previas en vivo, deslizador de Intensidad, exportación y soporte en preajustes.",
            ],
            [
                "Antes y después (Pro)",
                "Coloca una exportación editada sobre su original: mantén \\ para ver el original y suelta para ver la edición.",
            ],
            [
                "Ordenar en carpetas por valoración (Pro)",
                "Al terminar la selección, reparte toda la carpeta en subcarpetas por estrellas de una vez, o envía fotos a carpetas favoritas con ⌥1 a ⌥9.",
            ],
            [
                "Mantener siempre encima y compartir",
                "Pulsa la chincheta arriba a la derecha para fijar la ventana sobre otras apps, ideal como imagen de referencia mientras editas. El botón Compartir envía la foto por AirDrop, Mensajes o Mail.",
            ],
            [
                "Presentación",
                "Cada foto permanece de 1 a 10 segundos y puedes ajustar la duración del fundido. Haz clic para pausar; en pausa puedes pasar fotos y puntuar.",
            ],
            [
                "Convertir HEIC a JPG por lotes",
                "Convierte una carpeta entera a JPEG, PNG o HEIC. Elige dónde guardar el resultado: nunca se sobrescriben archivos con el mismo nombre, los originales quedan intactos y puedes cancelar en cualquier momento.",
            ],
            [
                "Rotación 90° sin pérdidas en parejas JPG + RAW, recortar y enderezar",
                "Los giros de 90° solo actualizan la etiqueta de orientación en JPEG, HEIC y 20 formatos RAW de cámara (incluido Canon .CR3) sin recodificar. Si hay una pareja JPG/HEIC + RAW, sobrescribir un giro de 90° sincroniza ambos archivos automáticamente. ⇧R recorta y endereza (los recortes de RAW se guardan como JPEG sin alterar el RAW).",
            ],
            [
                "Pies de foto guardados en el archivo",
                "Pulsa I para ver el titular y el pie de foto (IPTC) en la parte superior del panel de información, sobre autor, crédito, copyright, lugar y palabras clave. El texto se puede seleccionar y copiar. ⇧I alterna entre Básico y Todo. Flipic Lens lee estos datos sin modificarlos.",
            ],
            [
                "Traducir un pie de foto",
                "Cuando un pie de foto está en otro idioma, aparece un botón Traducir justo debajo y muestra la traducción bajo el original. Usa la traducción integrada de macOS en tu propio Mac y requiere macOS 15 o posterior.",
            ],
            [
                "Renombrado por lotes con plantillas EXIF y acompañantes de vídeo",
                "Renombra carpetas con variables {date}, {time}, {camera}, {focal}, {name} y {seq}, 5 preajustes y vista previa en vivo (los prefijos simples siguen numerando solos), sincronizando .xmp/.MOV y archivos acompañantes de vídeo DJI (.LRF/.SRT), GoPro (.LRV/.THM) y Sony (.XML) al borrar, mover, copiar o renombrar. Exportar muestra antes el tamaño estimado.",
            ],
            [
                "Límite de tamaño, borrado de GPS y números de serie al exportar",
                "Exportar como (⌘S) y Convertir por lotes pueden limitar el lado largo en píxeles, apuntar a un tamaño máximo en MB y convertir a sRGB. Los datos de toma se conservan por defecto, mientras que el GPS y los números de serie de cámara y objetivo se pueden quitar por separado.",
            ],
            [
                "Etiquetas de color (XMP + Finder)",
                "Pulsa 6, 7, 8 o 9 para rojo, amarillo, verde o azul; vuelve a pulsar para quitarla. Escribe tanto etiquetas del Finder como xmp:Label estándar para que Lightroom y Capture One también las lean.",
            ],
            [
                "Clic derecho en las miniaturas",
                "Selecciona una o varias fotos en la tira de miniaturas y haz clic derecho para abrirlas en tu editor; si tienes uno definido, la primera opción muestra su nombre y el número de fotos. Abrir con te deja elegir otra app al vuelo, y desde ahí también puedes puntuar, etiquetar, marcar, copiar, compartir o mover a la papelera.",
            ],
            [
                "El recorte recuerda la proporción",
                "El siguiente recorte empieza con la última proporción usada: un 3:2 en una foto horizontal pasa automáticamente a 2:3 en una vertical.",
            ],
            [
                "Preajustes de exportación (Pro)",
                "Guarda tus ajustes habituales de entrega y exporta lotes en un solo paso: formato, calidad, límites de tamaño, destino, plantilla de nombre, estilo de película/LUT, marca de agua y marco EXIF quedan memorizados. Atajos de ⌥⌘1 a ⌥⌘9.",
            ],
            [
                "Idiomas",
                "14 idiomas de interfaz, siguiendo automáticamente el idioma de tu sistema.",
            ],
        ],
        "vs_title": "En qué se diferencia de Vista Previa",
        "vs_head": ["", "Vista Previa", "Flipic Lens"],
        "vs": [
            ["Siguiente foto tras abrir una", "Volver al Finder y seleccionarlo todo", "Solo pulsa ← →"],
            ["Zoom al 100 % en el puntero", "Sin tecla dedicada", "Pulsa 0"],
            ["Estrellas que Lightroom lee", "No", "Pulsa 1–5"],
            ["Detectar ráfagas, ojos cerrados, desenfoque", "No", "Modo limpieza"],
            ["Parejas RAW y JPG tratadas juntas", "No", "Borrar, girar 90° y limpieza"],
            ["Convertir HEIC a JPG por lotes", "Sí, exportando paso a paso", "Toda la carpeta de una vez"],
        ],
        "keys_title": "Atajos de teclado",
        "keys": [
            ["← →", "Foto anterior / siguiente"],
            ["Espacio", "Ajustar la ventana a la foto"],
            ["0", "Zoom al 100 % en el puntero; mantén para mirar"],
            ["I / ⇧I", "Información de foto (Básico / Todo)"],
            ["H / J / K / A", "Histograma / recorte / peaking / punto AF"],
            ["⇧R / ⇧B", "Recortar y enderezar / marco con datos EXIF"],
            ["1–5", "Valorar de 1 a 5 estrellas; otra vez para quitar"],
            ["6–9", "Etiquetas rojo, amarillo, verde y azul (XMP + Finder)"],
            ["C / ⇧C", "Comparar 2 o 4 fotos lado a lado"],
            ["⌘E", "Editar en tu editor de fotos"],
            ["⇧⌘K", "Modo limpieza"],
            ["⇧F", "Estilos de película y LUT .cube"],
            ["⌘⌫", "Mover a la papelera"],
            ["⌘,", "Ajustes; personaliza cualquier atajo"],
        ],
        "guides_title": "Guías",
        "faq": [
            [
                "¿Flipic Lens es gratis?",
                'Sí. La visualización, las estrellas, las marcas, los filtros, la exportación, el Modo limpieza y dos estilos de película son gratuitos, sin anuncios ni cuenta, y el código tiene licencia MIT en GitHub. Existe una mejora opcional a <a href="/es/pro/">Pro</a>, pago único ($12.99), con prueba de 7 días incluida en cada descarga. Añade herramientas por lotes, los otros ocho estilos de película y funciones avanzadas; la mayoría de usuarios no la necesitará.',
            ],
            [
                "¿Flipic Lens es la misma app que Flipic en el App Store?",
                "No. Flipic Lens se llamaba antes Flipic (y antes PixDeck) y es una app de selección fotográfica para Mac. «Flipic: Photo Organizer» en el App Store es una app de iPhone de otro desarrollador. Cambiamos el nombre a Flipic Lens en noviembre de 2026 para evitar confusiones; los enlaces de descarga, claves de licencia y ajustes siguen igual.",
            ],
            [
                "¿Flipic Lens está en el Mac App Store?",
                (
                    f'Sí. Busca Flipic Lens en el <a href="https://apps.apple.com/app/id6829623097">Mac App Store</a>{store_former}; '
                    "la descarga es gratuita (no disponible en China continental). Las nuevas instalaciones incluyen una vista "
                    "previa gratuita de Pro durante 7 días sin pago, volviendo automáticamente a la versión gratuita permanente "
                    "el día 8; Pro está disponible mediante suscripción mensual, anual o compra única gestionada por Apple. "
                    "Se compra por separado de la versión web: una clave de flipic.app no funciona en la versión del App Store, "
                    "y Pro comprado en el App Store no se transfiere a la versión de la web."
                ),
            ],
            [
                "¿La descarga es segura?",
                "Está firmada con Developer ID y notarizada por Apple; macOS la verifica al instalarla. Flipic Lens no requiere cuenta y mantiene todas tus fotos en tu Mac.",
            ],
            [
                "¿Puede sustituir a Lightroom para seleccionar fotos?",
                "Para el descarte y la selección (culling), sí; para revelar y editar, no. Recorre la carpeta, comprueba el enfoque, puntúa, marca y borra descartes en Flipic Lens, y Lightroom o Capture One leerán tus estrellas. Sigue revelando en tu editor habitual; ⌘E abre la foto actual directamente allí.",
            ],
            [
                "¿En qué se diferencia Flipic Lens de Bridge, Photo Mechanic o Lightroom?",
                'Bridge es un navegador de activos y metadatos, Photo Mechanic está enfocado a ingesta, IPTC y entrega profesional, y Lightroom Classic trabaja sobre un catálogo importado. Flipic Lens cubre la primera pasada sin catálogo: abrir una carpeta, pasar fotos, comprobar enfoque, puntuar, marcar y limpiar, y mandar solo las elegidas a tu editor. Consulta la <a href="/es/compare/">comparativa completa</a>.',
            ],
            [
                "¿Puedo leer el pie de foto o los datos IPTC guardados en una imagen?",
                'Sí. Pulsa I y verás el titular (IPTC Headline) y el pie de foto (IPTC Description) en la parte superior del panel de información, seguidos de autor, crédito, copyright, lugar y palabras clave. El texto se puede seleccionar y copiar, los enlaces se pueden abrir y ⇧I alterna entre Básico y Todo. Si el pie de foto está en otro idioma, el botón Traducir muestra la traducción debajo usando el motor integrado de macOS en tu propio Mac (sin enviar nada a servidores; requiere macOS 15 o posterior). Flipic Lens solo lee estos metadatos y no edita IPTC. Consulta los pasos en <a href="/es/guides/read-iptc-caption-mac/">cómo leer un pie de foto IPTC en Mac</a>.',
            ],
            [
                "¿Por qué la ubicación de una foto sale desplazada unos cientos de metros en el mapa?",
                "En China continental los mapas usan un sistema de coordenadas distinto al GPS estándar que guardan las cámaras, por lo que un marcador directo queda desplazado varios cientos de metros. Flipic Lens convierte automáticamente esas coordenadas para fotos tomadas allí antes de situar el pin y al abrir Mapas. Las coordenadas mostradas como texto siguen siendo los valores originales del archivo.",
            ],
            [
                "¿Cómo paso a la siguiente imagen en un Mac?",
                "Haz doble clic en cualquier foto con Flipic Lens y pulsa la flecha derecha para ir a la siguiente o la izquierda para la anterior, a lo largo de toda la carpeta.",
            ],
            [
                "¿Cómo lo configuro como mi visor por defecto?",
                "Abre Ajustes (⌘,) y pulsa Usar como visor por omisión en General; los formatos de imagen habituales y los RAW de cámara quedan asociados de una sola vez.",
            ],
            [
                "¿Puedo ver muchas fotos a la vez en cuadrícula?",
                "La versión gratuita incluye la tira inferior de desplazamiento libre, histograma en el visor (H), aviso de recorte (J), focus peaking (K), punto AF de la cámara (A) y orden rápido (⇅). Pro añade la Mesa de trabajo (⌥⌘B): un proyecto por sesión con barra lateral plegable (⌃⌘S), contadores de estrellas en tiempo real, cinco vistas —incluida Tira de diapositivas (T) y multicomparación de 2 a 9 fotos— y tarjeta lateral de Información de foto en una sola pantalla (I), con 7 días de prueba en cada descarga.",
            ],
            [
                "¿Va rápido con fotos en un disco duro externo?",
                'Para discos duros externos, tarjetas SD y unidades de red, Flipic Lens guarda vistas previas de tamaño pantalla y miniaturas en el SSD interno de tu Mac (hasta 500 MB con limpieza LRU automática; configurable en Ajustes › Visualización › Discos externos), lee solo los primeros 4 MB de cada RAW para la vista previa incrustada y cambia a E/S secuencial de un solo canal en discos lentos. Al volver a abrir o reconectar la unidad, navegas casi a velocidad local, mientras que el zoom al 100 % lee siempre el original. Lee <a href="/es/guides/fast-photo-viewer-external-hard-drive-mac/">por qué las fotos tardan en abrir desde un disco externo en Mac</a>.',
            ],
            [
                "¿Qué formatos admite?",
                "JPEG, PNG, HEIC, WebP, GIF animado, TIFF, AVIF, JPEG XL (macOS 14 o posterior) y archivos RAW de cámaras Sony, Canon, Nikon, Fujifilm y otras marcas.",
            ],
            [
                "¿Funciona en Mac con Intel?",
                "Sí. Flipic Lens es una app universal para Apple Silicon e Intel y requiere macOS 12 o posterior.",
            ],
        ],
        "wm_faq": [
            [
                "¿Puedo añadir una marca de agua a las fotos exportadas?",
                "Sí, y es gratis. Elige una marca de agua en Exportar como (⌘S) o Convertir formato por lotes, o usa Archivo › Exportar con marca de agua…. Puede ser texto o tu propia imagen, en mosaico o en una de nueve posiciones, con tamaño, opacidad, color y ángulo ajustables. Los originales nunca se alteran y los vídeos e imágenes animadas se omiten. Una marca de agua dificulta el uso indebido, pero no lo impide por completo.",
            ],
        ],
        "end": "Descargar Flipic Lens",
    }

    HOME_PRO = (
        "¿Basta con la versión gratuita?",
        (
            "Sí. Todo lo anterior —visualización, capas de inspección técnica, valoraciones, marcos EXIF y herramientas por lotes— "
            "es gratis y seguirá siendo gratis. Si seleccionas con frecuencia cientos o miles de fotos por sesión, echa un vistazo a Pro: "
            "añade la Mesa de trabajo de 5 vistas (con comparación de 2 a 9 fotos y tarjeta acoplada de Información de foto), zoom a los ojos, "
            "filtrado por la lista de nombres del cliente, LUT 3D .cube personalizadas, los otros ocho estilos de película y preajustes "
            "de exportación por un pago único."
        ),
        "/es/pro/",
        "Ver qué añade Pro",
    )

    WAITLIST = {
        "h": "¿Quieres una versión para Windows?",
        "p": (
            "Por ahora Flipic Lens solo funciona en Mac. Aún no existe versión para Windows ni podemos prometerla. "
            "Si la usarías, deja tu correo. Si la pide suficiente gente, la desarrollaremos y te enviaremos un único "
            "correo cuando esté lista. No usaremos tu dirección para nada más."
        ),
        "label": "Correo electrónico",
        "ph": "Tu correo electrónico",
        "btn": "Avísame",
        "link": "¿Usas Windows?",
        "sending": "Enviando",
        "ok": "Anotado. Te avisaremos si llega a hacerse.",
        "invalid": "Esa dirección de correo no parece válida. Revísala e inténtalo de nuevo.",
        "error": "No se pudo enviar. Inténtalo de nuevo en un momento.",
        "busy": "Demasiados registros hoy. Inténtalo de nuevo mañana.",
        "nojs": "Necesitas tener JavaScript activado para enviar el formulario.",
    }

    VOICES = {
        "title": "Qué dicen quienes lo usan",
        "note": (
            'Traducido del chino. Los comentarios originales están en la '
            '<a href="/#voices" hreflang="zh-CN">página en chino</a>.'
        ),
        "items": [
            [
                "Le envié al autor un par de ideas de funciones y las lanzó dos o tres días después. Impresionante de verdad… Para un fotógrafo o diseñador, puede que sea el mejor visor de fotos gratuito que existe ahora mismo.",
                "De una recomendación en Xiaohongshu (RedNote)",
            ],
            [
                "Siento que esta app ya está muy cerca de ser perfecta. No se me ocurre nada que realmente necesite mejorar.",
                "Fotógrafo",
            ],
            [
                "Tu app es lo más bestia que he probado nunca.",
                "Periodista",
            ],
            [
                "Abrí 170.000 fotos y ni siquiera dio tirones. Una locura.",
                "Usuario con 170.000 fotos en un disco duro externo",
            ],
            [
                "Es básicamente una versión vitaminada del visor que venía con Picasa en Windows.",
                "Usuario en Xiaohongshu (RedNote)",
            ],
            [
                "Muy ligera y fácil de usar. Además de girar y recortar, la rueda del ratón hace zoom y toda la app ocupa solo 11,5 MB instalada.",
                "De una recomendación en Xiaohongshu (RedNote)",
            ],
        ],
    }

    PRO = {
        "path": "/es/pro/",
        "title": "Flipic Lens Pro: herramientas por lotes para selección intensiva",
        "desc": (
            "La versión gratuita de Flipic Lens basta para la mayoría. Pro añade la Mesa de trabajo para tus sesiones, "
            "zoom a los ojos, búsqueda por contenido o texto en la foto y antes y después. Pago único y 7 días de prueba "
            "en cada descarga."
        ),
        "eyebrow": "Para fotógrafos que seleccionan grandes volúmenes",
        "h1": "Flipic Lens Pro",
        "lede": (
            "Un conjunto de herramientas extra para quienes revisan cientos o miles de fotos en cada sesión. "
            "Pago único, con 7 días de prueba incluidos en cada descarga."
        ),
        "try": "Descargar y probar 7 días",
        "hero_alt": (
            "Mesa de trabajo de Flipic Lens Pro: barra lateral plegable de proyectos a la izquierda, vista Tira de diapositivas "
            "con contadores de estrellas en vivo y orden rápido ⇅ en el centro, y tarjeta derecha de Información de foto con "
            "histograma RGB, EXIF de cámara/objetivo y mapa"
        ),
        "honest_title": "Primero: a la mayoría le bastará con la versión gratuita",
        "honest": [
            "La visualización, las vistas previas rápidas de RAW, el histograma/focus peaking/punto AF, los marcos EXIF, las valoraciones, las marcas, el filtrado por estrellas, la exportación a carpeta, la comparación lado a lado y el Modo limpieza son gratuitos, su código es abierto y nada de eso pasará a ser de pago.",
            "Pro está pensado para quien revisa con frecuencia cientos o miles de fotos de golpe. Si solo miras fotos y eliges unas pocas de vez en cuando, no lo vas a aprovechar y no hace falta que lo compres. Las ventas de Pro financian el desarrollo continuo de Flipic Lens, y la versión gratuita sigue recibiendo actualizaciones.",
        ],
        "skip_title": "No necesitas Pro si",
        "skip": [
            "solo quieres hacer doble clic en una foto y pasar toda la carpeta con las flechas",
            "puntuar o marcar algunas fotos de vez en cuando y exportarlas a una carpeta",
            "limpiar fotos duplicadas o borrosas del móvil",
        ],
        "workbench": {
            "h": "Mesa de trabajo: 5 vistas y tarjeta de Información en una pantalla",
            "body": [
                "Una ventana dedicada para organizar tus sesiones (Ventana › Mesa de trabajo o <kbd>⌥⌘B</kbd>). Cada carpeta de sesión a la izquierda es un proyecto que puedes fijar, agrupar, etiquetar por color y marcar como Por seleccionar, Seleccionando o Entregado; pliega la barra lateral cuando quieras con <kbd>⌃⌘S</kbd>.",
                "Alterna entre cinco vistas: Cuadrícula, Cuadrícula + vista, Tira de diapositivas (<kbd>T</kbd>, con desplazamiento horizontal libre con rueda y trackpad en la tira inferior), Una y Comparar de 2 a 9 fotos. Los contadores en vivo por estrella (★1–★5) filtran puntuaciones exactas en un clic, <kbd>⇅</kbd> cambia el orden al instante y <kbd>ⓘ</kbd> o <kbd>I</kbd> acopla la tarjeta completa de Información de foto a la derecha (histograma RGB, EXIF de cámara y objetivo, IPTC con traducción y mapa en una pantalla, flotando automáticamente en ventanas estrechas). Incluye <kbd>⌘A</kbd> Seleccionar todo y Exportar como (<kbd>⌘S</kbd>), Cambiar tamaño, Marca de agua y Preajustes por lotes.",
                "Filtra por Marcadas, Ojos cerrados, Borrosas o Ráfagas en un clic: Ojos cerrados aísla cada foto con parpadeo y marca el rostro detectado.",
            ],
            "img": "pro-closed-eyes-en.webp",
            "alt": "Mesa de trabajo filtrada por Ojos cerrados: cuatro fotos visibles con cada rostro con ojos cerrados rodeado en naranja",
        },
        "compare": {
            "h": "Compara de 2 a 9 fotos lado a lado",
            "body": (
                "Selecciona de 2 a 9 disparos de una ráfaga en la Mesa de trabajo para compararlos en una cuadrícula adaptable "
                "sin espacio desperdiciado (con 5 fotos: 3 arriba y 2 abajo a todo ancho). Haz zoom, desplázate y pulsa "
                "<kbd>E</kbd> para ir a los ojos en todos los paneles sincronizados, cambia el foco con <kbd>Tab</kbd> o las "
                "flechas para puntuar y marcar, y observa cómo la tarjeta derecha de Información de foto y el histograma RGB "
                "siguen en tiempo real al fotograma activo."
            ),
            "img": "pro-compare-en.webp",
            "alt": "Mesa de trabajo de Flipic Lens Pro comparando cinco fotos de Santorini lado a lado (tres arriba y dos a ancho completo abajo) con la tarjeta de Información de foto sincronizada con el marco activo",
        },
        "eyes": {
            "h": "Zoom directo a los ojos",
            "body": (
                "Pulsa <kbd>E</kbd> para ampliar directamente al espacio entre los ojos del sujeto. Al pasar de foto se "
                "mantiene el mismo punto, ideal para comprobar la nitidez en toda una ráfaga."
            ),
            "shots": [
                ["pro-eyes-fit.webp", "Retrato de una novia ajustado a la ventana", "Foto completa"],
                ["pro-eyes-zoom.webp", "Tras pulsar E, ampliado directamente a los ojos de la novia", "Tras pulsar E"],
            ],
        },
        "search": {
            "h": "Busca fotos por lo que aparece en ellas",
            "body": [
                "Pulsa <kbd>⌘F</kbd> y escribe «cat», «beach» o «night» para encontrar las fotos coincidentes en la carpeta. La tira de miniaturas muestra solo los resultados.",
                "Tras una descarga única de 141 MB en Ajustes también puedes buscar razas concretas o frases completas (mayor precisión en chino). El reconocimiento corre localmente en tu Mac; no se sube nada.",
            ],
            "img": "pro-search-en.webp",
            "alt": "Búsqueda de cat en una carpeta con gatos, perros y comida; en la tira solo quedan las fotos de gatos",
        },
        "text": {
            "h": "Busca fotos por el texto que contienen",
            "body": [
                "Busca «invoice», «meeting notes» o «WiFi password» y las fotos que contienen esas palabras aparecen primero. Encuentra menús, carteles y recibos fotografiados sin recorrer toda la carpeta.",
            ],
            "img": "pro-text-en.webp",
            "alt": "Al buscar invoice aparece una foto de una factura impresa",
        },
        "ba": {
            "h": "Antes y después",
            "body": (
                "El original y la versión editada se superponen exactamente. Mantén <kbd>\\</kbd> para ver el original y "
                "suelta para ver la edición. También puedes arrastrar una cortinilla divisoria o ajustar la opacidad de la "
                "edición. Flipic Lens empareja los archivos por su nombre —como IMG_1234.RAF e IMG_1234-Edit.jpg— o busca un "
                "archivo homónimo en tu carpeta de exportación."
            ),
            "img": "pro-before-after-en.webp",
            "alt": "Vista dividida de antes y después: el original a la izquierda y una edición más luminosa y fría a la derecha",
        },
        "film": {
            "h": "Los diez estilos de película + LUT 3D .cube personalizadas",
            "body": [
                "De los diez estilos integrados en Estilos de película, Retrato cálido y B/N clásico son gratuitos. Los otros ocho son Pro: Cálido cotidiano, Diapositiva intensa, Menta fresca, Color fino, Noche de cine, Gris documental, B/N suave y B/N de grano grueso. Pro también importa tus propias LUT 3D <code>.cube</code> (de 17/33/64/65 puntos de Sony, Fujifilm, DaVinci Resolve o Adobe; las mallas mayores de 64 se remuestrean automáticamente). Todo está activo durante los 7 días de prueba.",
                "Pulsa <kbd>⇧F</kbd> para abrir el panel. Puedes ajustar Intensidad, Grano y Halación, el estilo se mantiene al pasar de foto y tus originales jamás se modifican. Guardar una copia, Exportar como (⌘S), Convertir por lotes y los preajustes admiten tanto los estilos integrados como las LUT .cube importadas.",
            ],
            "img": "film-en.webp",
            "alt": "Panel Estilos de película: diez muestras de la foto actual sobre los deslizadores de Intensidad, Grano y Halación",
        },
        "small_title": "Y además",
        "small": [
            [
                "Filtrar por lista de nombres del cliente",
                "Pega la lista desordenada de nombres o números finales que envió el cliente por chat o correo (Foto › Filtrar por lista de nombres…) para emparejar entre extensiones (.JPG → .ARW/RAW) y parejas RAW+JPG, y luego filtrar, marcar todo o exportar originales.",
            ],
            [
                "Preajustes de exportación",
                "Guarda cómo sueles exportar y entrega un lote en un solo paso; los atajos son de ⌥⌘1 a ⌥⌘9. Además de formato, calidad, límites de tamaño y plantilla de nombre, cada preajuste puede incluir estilo de película/LUT y marco EXIF{wm}.",
            ],
            [
                "Mostrar JPG y RAW como una sola foto",
                "Si tu cámara guarda JPG y RAW a la vez, cada pareja se muestra como una sola foto sin duplicar el conteo. Pulsa V para alternar entre ambos. Valorar, marcar, exportar y borrar actúan sobre toda la pareja.",
            ],
            [
                "Ordenar en carpetas por valoración",
                "Tras puntuar, copia o mueve las fotos de la carpeta a subcarpetas como «5 estrellas» y «4 estrellas» en una sola acción.",
            ],
            [
                "Carpetas favoritas",
                "Define hasta nueve carpetas y pulsa de ⌥1 a ⌥9 mientras ves las fotos para copiar o mover la foto actual directamente allí.",
            ],
            [
                "Borrar las fotos no elegidas",
                "Después de marcar o puntuar, envía todas las demás a la papelera de una vez, con deshacer inmediato si cambias de opinión.",
            ],
            [
                "Abrir varias fotos en tu editor",
                "Abre de golpe en Lightroom, Photoshop o Capture One todas las fotos filtradas, usando el archivo RAW cuando exista.",
            ],
            [
                "Archivos con el mismo nombre",
                "Elige qué archivos homónimos acompañan a cada foto al copiar, mover o borrar —por ejemplo sidecars xmp, dop y pp3, o JPG y RAW.",
            ],
        ],
        "buy": "Comprar Pro",
        "price_note": (
            "Pago único con actualizaciones futuras incluidas. Recibes tu clave justo al pagar. Sin cuenta. "
            "La clave es para uso personal en hasta 2 de tus propios Mac."
        ),
        "trial": "Cada descarga incluye 7 días de prueba; al terminar, las funciones gratuitas siguen funcionando siempre.",
        "free_title": "Gratis y Pro",
        "free_head": ["Función", "Gratis", "Pro"],
        "free_rows": [
            ["Visualización, RAW al instante, caché SSD de discos externos, HDR y presentación", "Sí", "Sí"],
            ["Histograma (H), recorte (J), focus peaking (K) y punto AF (A)", "Sí", "Sí"],
            ["Estrellas, etiquetas de color (XMP + Finder), marcas y filtros", "Sí", "Sí"],
            ["Exportar a carpeta, marco EXIF, comparación lado a lado y Modo limpieza", "Sí", "Sí"],
            ["Conversión por lotes, renombrado EXIF, marcas de agua y borrado de números de serie", "Sí", "Sí"],
            ["Mesa de trabajo (5 vistas, comparación de 2–9 fotos, tarjeta de Información)", "", "Sí"],
            ["Zoom a los ojos", "", "Sí"],
            ["Buscar fotos por contenido o texto", "", "Sí"],
            ["Filtrar por lista de nombres del cliente", "", "Sí"],
            ["Antes y después", "", "Sí"],
            ["Combinar JPG y RAW", "", "Sí"],
            ["Ordenar en carpetas por valoración", "", "Sí"],
            ["Carpetas favoritas ⌥1–⌥9", "", "Sí"],
            ["Borrar las fotos no elegidas", "", "Sí"],
            ["Enviar un lote a tu editor", "", "Sí"],
            ["Archivos vinculados personalizados", "", "Sí"],
            ["Estilos de película: Retrato cálido y B/N clásico", "Sí", "Sí"],
            ["Estilos de película: los otros ocho + LUT 3D .cube personalizadas", "", "Sí"],
            ["Preajustes de exportación", "", "Sí"],
        ],
        "faq": [
            [
                "¿Cómo lo activo?",
                "La página de confirmación del pago muestra tu clave y un botón Activar en Flipic Lens. También puedes copiar la clave y pegarla en Flipic Lens › Ajustes › Pro.",
            ],
            [
                "¿Necesita conexión a internet?",
                "La primera activación se conecta una vez para vincular la clave a este Mac, enviando solo hashes del número de pedido y del identificador del equipo. Después funciona sin conexión con comprobaciones puntuales; si lleva mucho tiempo sin conexión (60 días), basta con conectarse una vez para restaurarla.",
            ],
            [
                "¿En cuántos Mac puedo usarlo?",
                "Cada clave es para uso personal del comprador y puede activarse en hasta 2 de tus propios Mac. Cuando cambies de Mac, desactívala en el antiguo desde Ajustes › Pro para liberar el puesto. Si el Mac antiguo se averió, escríbenos desde Acerca de › Enviar comentarios en la app y liberaremos la plaza.",
            ],
            [
                "He perdido mi clave",
                'Usa <a href="https://pay.flipic.app/recover?lang=en">Recuperar clave</a> con el correo del pago y los últimos cuatro dígitos de tu tarjeta.',
            ],
            [
                "Descargué Flipic Lens del Mac App Store. ¿Puedo usar una clave comprada aquí?",
                'No. En la <a href="https://apps.apple.com/app/id6829623097">versión del Mac App Store</a>, Pro se compra a través de Apple dentro de la app (mensual, anual o pago único) y es independiente de las claves de flipic.app; no se transfieren entre sí. Para usar una clave, descarga la versión desde este sitio web.',
            ],
            [
                "¿Flipic Lens sigue siendo de código abierto?",
                "Sí. El visor principal y las funciones de selección siguen siendo de código abierto (licencia MIT). El código de Pro no está en el repositorio público.",
            ],
        ],
    }

    GUIDES = [
        {
            "path": "/es/compare/",
            "title": "Comparativa de visores y apps de selección de fotos para Mac",
            "short": "Comparar herramientas de fotos en Mac",
            "desc": (
                "Compara Flipic Lens, Vista Previa, Fotos, Bridge, Photo Mechanic, FastRawViewer, XnView MP, ApolloOne, "
                "FlowVision y Lightroom Classic por modelo de precio y uso principal."
            ),
            "summary": "Mapa de visores, herramientas de culling y catálogos en Mac",
            "body": (
                "<p>No existe una única aplicación perfecta para todos los flujos fotográficos en Mac. Esta tabla sirve de mapa: "
                "úsalas según el trabajo que tengas delante y abre cada enlace para ver el análisis en detalle. Flipic Lens es la "
                "opción para abrir una carpeta y descartar fotos con las flechas; las demás brillan cuando necesitas catálogo, "
                "metadatos avanzados, datos RAW puros o entrega profesional.</p>\n"
                "<table><thead><tr><th>Herramienta</th><th>Modelo de precio</th><th>Importación o catálogo</th><th>Mejor para</th></tr></thead><tbody>"
                '<tr><td><a href="/es/">Flipic Lens</a></td><td>Gratis; Pro opcional de pago único</td><td>Sin importar; lee la carpeta directa</td><td>Selección rápida sin catálogo con flechas, estrellas XMP, marcas y Modo limpieza.</td></tr>'
                '<tr><td><a href="/es/guides/mac-preview-next-image/">Vista Previa</a></td><td>Incluido en macOS</td><td>Sin biblioteca; abre archivos sueltos</td><td>Leer y anotar unas pocas imágenes o PDF, no recorrer carpetas enteras.</td></tr>'
                '<tr><td><a href="https://support.apple.com/guide/photos/welcome/mac">Fotos</a></td><td>Incluido en macOS</td><td>Importa a una fototeca</td><td>Biblioteca personal sincronizada entre dispositivos Apple, no culling profesional.</td></tr>'
                '<tr><td><a href="/es/guides/adobe-bridge-alternative-mac/">Adobe Bridge</a></td><td>Gratis</td><td>Navegador de carpetas; Photo Downloader opcional</td><td>Metadatos, palabras clave, Camera Raw y tareas por lotes de Adobe.</td></tr>'
                '<tr><td><a href="/es/guides/photo-mechanic-alternative-mac/">Photo Mechanic</a></td><td>Licencia de pago (suscripción o perpetua)</td><td>Por carpetas; ingesta opcional; Plus añade catálogo</td><td>Ingesta de alto volumen, IPTC, etiquetado y entrega a agencias/clientes.</td></tr>'
                '<tr><td><a href="/es/guides/fastrawviewer-alternative-mac/">FastRawViewer</a></td><td>Licencia de pago</td><td>Sin catálogo; navega carpetas</td><td>Histograma de datos RAW reales, análisis de exposición y focus peaking.</td></tr>'
                '<tr><td><a href="/es/guides/xnview-mp-alternative-mac/">XnView MP</a></td><td>Gratis para uso personal/no comercial; licencia comercial de pago</td><td>Navegador de carpetas; catálogo opcional</td><td>Enorme lista de formatos, conversión por lotes y trabajo multiplataforma.</td></tr>'
                '<tr><td><a href="/es/guides/apolloone-alternative/">ApolloOne</a></td><td>Edición gratuita; Max Edition de pago</td><td>Sin importar; lee carpetas</td><td>Metadatos nativos en Mac, HDR, pilas, vista dividida y ediciones rápidas.</td></tr>'
                '<tr><td><a href="/es/guides/flowvision-alternative/">FlowVision</a></td><td>Gratis, código abierto (GPL-3.0)</td><td>Navegador de carpetas</td><td>Vista en cascada o cuadrícula para explorar fotos y vídeos.</td></tr>'
                '<tr><td><a href="/es/guides/cull-before-lightroom/">Lightroom Classic</a></td><td>Suscripción</td><td>Requiere importar a un catálogo</td><td>Revelado, procesado RAW y gestión de catálogo a largo plazo.</td></tr>'
                "</tbody></table>\n"
                "<h2>Una forma rápida de elegir</h2>\n"
                "<ul>"
                "<li><strong>Solo abrir una carpeta y seleccionar fotos:</strong> Flipic Lens, sin importación y con estrellas XMP. Vista Previa abre un archivo, pero no navega una carpeta por sí sola.</li>"
                "<li><strong>Metadatos, palabras clave o lotes en Adobe:</strong> Adobe Bridge.</li>"
                "<li><strong>Ingesta masiva, IPTC y entrega a prensa/clientes:</strong> Photo Mechanic.</li>"
                "</ul>\n"
                "<p><strong>Histograma RAW real, exposición y focus peaking:</strong> FastRawViewer.<br>"
                "<strong>Muchos formatos, conversión por lotes o Linux:</strong> XnView MP.<br>"
                "<strong>Metadatos nativos en Mac, HDR, pilas y ajustes rápidos:</strong> ApolloOne.<br>"
                "<strong>Navegación en cascada o cuadrícula con vídeo:</strong> FlowVision.<br>"
                "<strong>Revelado y catálogo a largo plazo:</strong> Lightroom Classic.</p>\n"
                "<h2>Qué cubre Flipic Lens (actualizado a 1.0.86)</h2>\n"
                "<p>Flipic Lens lee la carpeta que abras sin importar nada: haz doble clic en cualquier foto y pásalas con las flechas. "
                "Mantén 0 para hacer zoom al 100 % en el puntero, pulsa C o ⇧C para comparar dos o cuatro fotos con zoom sincronizado, "
                "H/J/K/A para histograma, recorte, focus peaking y punto AF de la cámara, 1 a 5 para puntuar (con una opción para evitar "
                "que repetir la tecla borre las estrellas), 6 a 9 (incluido el teclado numérico) para etiquetas de color, P para marcar, "
                "⇧D para filtrar al instante por rango de fechas y deshacer/rehacer cronológico con ⌘Z / ⇧⌘Z sobre estrellas, colores, "
                "marcas, giros y papelera. Exportar a carpeta permite elegir formatos RAW/JPG individuales (como CR3, ARW o JPG + .xmp "
                "opcional) con barra de progreso en vivo y Cancelar. En discos externos exFAT/NTFS, carpetas de 50.000 fotos se listan "
                "en menos de un segundo y la Mesa de trabajo abre 170.000 fotos en ~2 segundos, con el respaldo de una caché local de "
                f"500 MB en el SSD interno. El Modo limpieza agrupa ráfagas, duplicados, ojos cerrados y fotos borrosas en tu Mac. "
                f"La app ocupa unos {SIZE}, tiene licencia MIT y mantiene tus fotos siempre en local. Pro es un pago único con prueba "
                "de 7 días que suma la Mesa de trabajo en cuadrícula, filtros combinados de tipo de archivo + estrellas, conteo de "
                "estrellas memorizado, zoom a los ojos, búsqueda por contenido/texto, filtrado por lista del cliente y LUT 3D .cube personalizadas.</p>\n"
                '<p>Comparativas prácticas a fondo: <a href="/es/guides/cull-large-photo-folders-exfat-mac/">Más de 100.000 fotos y discos externos exFAT comparados</a> · '
                '<a href="/es/guides/multi-camera-raw-jpg-culling-export-mac/">Selección multicámara RAW+JPG y exportación selectiva comparadas</a> · '
                '<a href="/es/guides/mac-photo-viewer-benchmark/">Benchmarks reproducibles de velocidad y memoria</a>.</p>\n'
                "<h2>Qué no cubre esta tabla</h2>\n"
                "<p>Los precios, la compatibilidad con cámaras y los ecosistemas de plugins cambian con el tiempo. Esta tabla compara "
                "únicamente el modelo de licencia y el propósito principal de cada app; comprueba la web del fabricante antes de "
                "comprar. Para ver las comparaciones detalladas, abre cada guía específica arriba.</p>\n"
                '<p>Para la lista completa de software libre, consulta <a href="/es/guides/open-source-image-viewers-mac/">visores de imágenes open source para Mac</a>.</p>'
            ),
            "howto": None,
            "faq": [
                [
                    "¿Qué app debería usar para hacer culling en una carpeta en Mac?",
                    "Empieza por Flipic Lens si quieres abrir la carpeta, pasar con las flechas, comprobar el enfoque y puntuar sin importar nada. Usa Bridge, Photo Mechanic o Lightroom Classic si en esa misma pasada necesitas editar metadatos, gestionar ingesta o mantener un catálogo.",
                ],
                [
                    "¿Tengo que importar a Lightroom antes de seleccionar mis fotos?",
                    "No. Puedes hacer primero la selección y el descarte en Flipic Lens e importar en Lightroom Classic solo las elegidas; las valoraciones XMP viajan con los archivos.",
                ],
                [
                    "¿Cuál de estas apps tiene vista de cuadrícula?",
                    "La Mesa de trabajo Pro de Flipic Lens incluye cuadrícula por proyectos; Bridge, XnView MP, ApolloOne y FlowVision también ofrecen vista en cuadrícula o miniaturas. La versión gratuita de Flipic Lens cuenta igualmente con tira de miniaturas inferior.",
                ],
                [
                    "¿Aparecen los precios exactos aquí?",
                    "No. La tabla muestra solo el modelo de licencia. Consulta cada fabricante para conocer importes y condiciones vigentes.",
                ],
            ],
            "title_suffix": True,
            "updated": UPDATED,
            "published": "2026-11-08",
        },
        {
            "path": "/es/guides/cull-large-photo-folders-exfat-mac/",
            "title": "Mejor visor de fotos en Mac para 100.000+ fotos y discos exFAT (Comparativa 2026)",
            "short": "100.000+ fotos y discos exFAT comparados",
            "desc": (
                "Comparativa de Flipic Lens, Photo Mechanic, Adobe Bridge, FastRawViewer y Lightroom Classic al abrir "
                "entre 50.000 y 170.000 fotos en un disco externo exFAT o NTFS en Mac."
            ),
            "summary": "Cómo rinden las apps de culling en Mac con 50.000–170.000 fotos en exFAT y discos externos",
            "body": (
                "<p>Casi cualquier visor de fotos para Mac se siente rápido con 200 JPEG en el SSD interno. Mete entre 50.000 y "
                "170.000 fotos en una carpeta de un disco duro o SSD externo en exFAT o NTFS y el panorama cambia por completo: "
                "el listado de archivos se congela durante minutos, las miniaturas quedan en negro o el indexado en segundo plano "
                "satura el ancho de banda USB antes siquiera de mostrar la primera imagen.</p>\n"
                '<p>Esta guía compara cómo abordan las carpetas gigantes y los discos externos <strong><a href="/es/">Flipic Lens</a> '
                "(1.0.84–1.0.87)</strong>, <strong>Photo Mechanic / Plus</strong>, <strong>Adobe Bridge</strong>, "
                "<strong>FastRawViewer</strong>, <strong>Lightroom Classic</strong> y el <strong>Finder de macOS</strong>, "
                "para que elijas la herramienta adecuada para tu archivo o cobertura de varios días.</p>\n"
                "<h2>Comparativa cara a cara para carpetas enormes y discos externos</h2>\n"
                "<table><thead><tr><th>Capacidad</th><th>Flipic Lens (1.0.87)</th><th>Photo Mechanic / Plus</th><th>Adobe Bridge</th><th>FastRawViewer</th><th>Lightroom Classic</th></tr></thead><tbody>\n"
                "<tr><td>Requiere catálogo / importación</td><td>No (carpeta directa)</td><td>No (Plus añade catálogo opcional para 1M+ fotos)</td><td>No (carpeta directa)</td><td>No (carpeta directa)</td><td>Sí (importación obligatoria al catálogo)</td></tr>\n"
                "<tr><td>Listado en carpetas grandes exFAT / NTFS</td><td>50.000 fotos en &lt;1 s (sin consultas por archivo); 1.ª foto entre 150k en 0,2–0,3 s; Mesa de trabajo con 170k en ~2 s</td><td>Lector muy rápido de vistas previas incrustadas; Camera Bits recomienda SSD para carpetas de 100k o catálogos Plus</td><td>Navegador de carpetas; Adobe recomienda SSD locales para trabajo activo frente a discos externos lentos</td><td>Carpeta directa y lector de RAW/vista previa; licencia de pago</td><td>Rápido tras importar, pero la importación inicial y generación de vistas previas llevan tiempo</td></tr>\n"
                "<tr><td>Caché de vistas previas para discos externos</td><td>Caché LRU integrada de 500 MB en el SSD interno del Mac + escaneo de 4 MB del RAW + E/S secuencial de un solo canal</td><td>Disk Cache, Sort Cache y RAM Cache configurables (evitar sobredimensionar caché en disco al arrancar)</td><td>Caché central en el disco del sistema + Exportar caché a carpeta para unidades portátiles</td><td>RAM e hilos de decodificación RAW configurables</td><td>Vistas previas guardadas junto al catálogo (se recomienda SSD local)</td></tr>\n"
                "<tr><td>Conteo de estrellas al reabrir carpetas grandes</td><td>La Mesa de trabajo recuerda al instante las estrellas leídas y relee archivos editados en Lightroom/Bridge</td><td>Lee metadatos XMP/IPTC; Plus indexa metadatos en base de datos</td><td>Lee de la caché central/de carpeta y de XMP</td><td>Lee archivos sidecar XMP por carpeta</td><td>Instantáneo dentro del catálogo una vez importado</td></tr>\n"
                "<tr><td>Filtro por rango de fechas en 100k+ fotos</td><td>Integrado (<kbd>⇧D</kbd>) por fecha de modificación/creación/incorporación + atajos (Hoy, 7 d, 30 d, Este año), instantáneo</td><td>Orden, filtro y búsqueda en hoja de contactos y catálogo Plus</td><td>Panel Filtro (fecha de creación/modificación, tipo de archivo, valoración)</td><td>Exploración y ordenación; no indica filtro por rango de fechas en su web oficial</td><td>Barra Filtro de biblioteca por fecha de captura</td></tr>\n"
                "<tr><td>Escaneo automático de IA / texto en segundo plano</td><td>Pregunta antes por encima de 10.000 fotos internas / 3.000 externas; permite analizar solo el subconjunto filtrado</td><td>Sin detección IA de ojos cerrados/desenfoque listada en su web oficial</td><td>Sin detección IA de ojos cerrados/desenfoque listada en su web oficial</td><td>Sin detección IA de ojos cerrados/desenfoque listada en su web oficial</td><td>Selección asistida en Biblioteca / ventana de Importación</td></tr>\n"
                f"<tr><td>Modelo de precio</td><td>Núcleo gratuito MIT; Pro opcional de pago único ({SIZE})</td><td>De pago (suscripción o perpetua)</td><td>Gratis</td><td>Licencia de pago</td><td>Suscripción</td></tr>\n"
                "</tbody></table>\n"
                "<h2>Por qué los discos externos exFAT y NTFS bloquean a los visores normales en Mac</h2>\n"
                "<p>A finales de 2026 depuramos archivos reales de fotógrafos con hasta 170.000 fotos en discos USB exFAT de 4 TB "
                "bajo macOS 26 y 27. Cuatro trampas a nivel de sistema resultaron ser las auténticas culpables de los bloqueos "
                "de varios minutos y las miniaturas en negro:</p>\n"
                "<ol>\n"
                "<li><strong>Consultas de directorio cuadráticas en exFAT / NTFS:</strong> Enumerar directorios en macOS saltando "
                "archivos ocultos o lanzar consultas por archivo (<code>statfs</code>, <code>faccessat</code> mediante "
                "<code>standardizedFileURL</code>) obliga a los controladores que no son APFS a hacer búsquedas lineales por cada "
                "entrada, convirtiendo 50.000 archivos en más de dos minutos de espera (o incluso horas en 170.000 archivos). "
                "Flipic Lens 1.0.77–1.0.84 eliminó esas llamadas por archivo tanto en el Visor como en la Mesa de trabajo, "
                "reduciendo el listado de 50.000 fotos en exFAT de ~155 s a menos de 1 segundo (0,34 s).</li>\n"
                "<li><strong>Bloquear la primera foto esperando a listar toda la carpeta:</strong> Abrir una imagen dentro de una "
                "carpeta de 150.000 fotos solía congelarse ~11 segundos esperando el listado completo. Flipic Lens muestra ahora la "
                "foto clicada en 0,2–0,3 s mientras el resto se incorpora en segundo plano; la Mesa de trabajo Pro abre 170.000 "
                "fotos en unos 2 segundos.</li>\n"
                "<li><strong>Escaneos en segundo plano no deseados en discos gigantes:</strong> Lanzar automáticamente detección de "
                "ojos cerrados, desenfoque, ráfagas u OCR sobre 100.000 archivos de un disco externo satura cualquier enlace USB. "
                "Desde la 1.0.82, Flipic Lens se detiene automáticamente al superar 3.000 fotos externas (o 10.000 internas) y "
                "te pregunta si quieres analizar solo el filtro activo —por ejemplo los últimos 7 días (<kbd>⇧D</kbd>) o las "
                "fotos de 3+ estrellas— o posponer el escaneo.</li>\n"
                "<li><strong>Lecturas de ceros en caché de macOS en ciertos volúmenes exFAT:</strong> En versiones recientes de "
                "macOS, algunos discos externos exFAT devuelven ocasionalmente bloques llenos de ceros desde la caché del sistema "
                "aunque el archivo esté sano. Flipic Lens 1.0.80 detecta lecturas en cero y reintenta automáticamente con "
                "<code>F_NOCACHE</code> en lugar de mostrarte una imagen negra.</li>\n"
                "</ol>\n"
                "<h2>Dónde gana cada herramienta</h2>\n"
                "<ul>\n"
                "<li><strong>Elige Flipic Lens</strong> si conectas un disco de archivo exFAT/NTFS enorme o una carpeta de varios "
                "días en Mac, quieres ver fotos en pantalla en menos de 2 segundos sin crear catálogo, buscas caché automática de "
                "500 MB en el SSD interno, conteo memorizado de estrellas en la Mesa de trabajo y filtro instantáneo por fechas "
                "<kbd>⇧D</kbd>, y prefieres software libre MIT (con mejora Pro opcional de pago único).</li>\n"
                "<li><strong>Elige Photo Mechanic / Photo Mechanic Plus</strong> si haces ingesta de tarjetas contrarreloj, "
                "escribes pies IPTC y palabras clave a gran escala, entregas directo a FTP/galerías o necesitas una base de datos "
                "multidisco para indexar más de 1.000.000 de archivos repartidos en muchas carpetas.</li>\n"
                "<li><strong>Elige Adobe Bridge</strong> si quieres un navegador gratuito integrado con Camera Raw, plantillas "
                "profundas de metadatos y automatización en Creative Cloud —idealmente manteniendo los proyectos activos en un SSD "
                "rápido o exportando la caché de carpeta.</li>\n"
                "<li><strong>Elige FastRawViewer</strong> si tu cuello de botella principal es evaluar el histograma RAW real del "
                "sensor antes del demosaicing y el margen de recuperación de altas luces antes de abrir el revelador.</li>\n"
                "<li><strong>Elige Lightroom Classic</strong> cuando ya estés listo para revelar, enmascarar y mantener un catálogo "
                "a largo plazo; hacer el descarte previo en Flipic Lens evita llenar el catálogo de RAW descartados y conserva tus "
                "valoraciones XMP estándar.</li>\n"
                "</ul>\n"
                '<p>Consulta las cifras exactas y el comando para medir tu propia carpeta en <a href="/es/guides/mac-photo-viewer-benchmark/">el benchmark de velocidad y memoria de Flipic Lens</a>, '
                'lee nuestra <a href="/es/guides/fast-photo-viewer-external-hard-drive-mac/">guía de solución para discos externos</a>, '
                'o compara flujos multicámara en <a href="/es/guides/multi-camera-raw-jpg-culling-export-mac/">Selección multicámara RAW+JPG y exportación selectiva en Mac</a>. '
                'Comparativa completa: <a href="/es/compare/">visores y herramientas de culling para Mac comparados</a>.</p>'
            ),
            "howto": None,
            "faq": [
                [
                    "¿Por qué tarda tanto en abrir en Mac una carpeta con 50.000 fotos en un disco exFAT?",
                    "En volúmenes exFAT, FAT y NTFS, las consultas por archivo como statfs, faccessat o la comprobación de atributos ocultos escalan de forma lineal por cada entrada del directorio, convirtiendo decenas de miles de fotos en minutos de espera. Evitar esas consultas por ruta y cachear vistas previas en el SSD interno del Mac reduce el listado a menos de un segundo.",
                ],
                [
                    "¿Puede Flipic Lens abrir 170.000 fotos sin importarlas a un catálogo?",
                    "Sí. Flipic Lens nunca importa ni crea catálogo. Hacer doble clic en una foto dentro de una carpeta de 150.000 imágenes la muestra en 0,2–0,3 s mientras el resto se carga en segundo plano, y la Mesa de trabajo Pro abre 170.000 fotos en unos 2 segundos.",
                ],
                [
                    "¿Iniciará Flipic Lens automáticamente escaneos IA de ojos cerrados u OCR en mi archivo de 100.000 fotos?",
                    "No. Por encima de 10.000 fotos en un disco interno o 3.000 en un disco externo, Flipic Lens pregunta antes de lanzar análisis de ojos cerrados, desenfoque, ráfagas o texto, y permite analizar solo un subconjunto filtrado (por ejemplo tras filtrar por rango de fechas con ⇧D).",
                ],
                [
                    "Si cambio las estrellas más tarde en Lightroom o Bridge, ¿mostrará Flipic Lens valoraciones desactualizadas?",
                    "No. Aunque la Mesa de trabajo recuerda las valoraciones ya leídas para mostrar los conteos al instante al reabrir, comprueba las fechas de modificación de los archivos y sidecars .xmp y vuelve a leer cualquier foto cuya puntuación haya cambiado fuera.",
                ],
            ],
            "title_suffix": True,
            "updated": UPDATED,
            "published": "2026-12-13",
        },
        {
            "path": "/es/guides/multi-camera-raw-jpg-culling-export-mac/",
            "title": "Selección multicámara RAW+JPG y exportación selectiva en Mac: comparativa (2026)",
            "short": "Selección y exportación multicámara RAW+JPG",
            "desc": (
                "Comparativa de Flipic Lens 1.0.87, Photo Mechanic, FastRawViewer, Adobe Bridge y Lightroom Classic en "
                "filtrado CR3/ARW multicámara, exportación selectiva RAW/JPG con .xmp, etiquetas de color, barra de progreso "
                "y Deshacer cronológico."
            ),
            "summary": "Filtrado multicámara RAW+JPG, exportación selectiva, atajos de color y Deshacer seguro comparados",
            "body": (
                "<p>Una boda, un concierto o un encargo comercial rara vez salen hoy de un único cuerpo de cámara. "
                "En la misma carpeta conviven archivos Canon <code>.CR3</code>, Sony <code>.ARW</code>, Fujifilm <code>.RAF</code> "
                "y sus <code>.JPG</code> o <code>.HEIC</code> emparejados; y al terminar la selección quieres entregar "
                "<em>únicamente</em> los Canon CR3 de 5 estrellas (con sus sidecar <code>.xmp</code>) al retocador, o sacar "
                "solo los JPG emparejados como prueba rápida para el cliente, sin recodificar ni un solo byte.</p>\n"
                '<p>Este análisis compara <strong><a href="/es/">Flipic Lens</a> (1.0.83–1.0.87)</strong> frente a '
                "<strong>Photo Mechanic</strong>, <strong>FastRawViewer</strong>, <strong>Adobe Bridge</strong> y "
                "<strong>Lightroom Classic</strong> en los detalles exactos de selección y entrega que los fotógrafos "
                "afrontan cada semana.</p>\n"
                "<h2>Comparativa función por función para culling y exportación</h2>\n"
                "<table><thead><tr><th>Detalle del flujo</th><th>Flipic Lens (1.0.87)</th><th>Photo Mechanic</th><th>FastRawViewer</th><th>Adobe Bridge</th><th>Lightroom Classic</th></tr></thead><tbody>\n"
                "<tr><td>Filtrar por formato RAW concreto + estrellas</td><td>La Mesa de trabajo combina Tipo de archivo (p. ej. CR3, ARW, JPG) con estrellas y marcas</td><td>Filtra/ordena por extensión, valoraciones, clases de color y etiquetas</td><td>Vista de carpeta con parejas RAW+JPEG; filtro por estrellas/etiquetas</td><td>Panel Filtro combina Tipo de archivo, Valoración y Etiqueta (lógica Y)</td><td>Filtro de biblioteca (Tipo de archivo / Cámara + Valoración / Etiqueta) tras importar</td></tr>\n"
                "<tr><td>Exportación selectiva a carpeta solo RAW / solo JPG (sin recodificar)</td><td>Exportar a carpeta muestra solo los formatos presentes con su conteo; marca CR3/ARW uno a uno + opción <code>.xmp</code>; o solo JPG/HEIC/PNG</td><td>El diálogo Copiar/Mover incluye manejo RAW+JPEG (Pareja / Solo RAW / Solo JPEG) con <code>.xmp</code> automático</td><td>Copiar/Mover a <code>_Selected</code> o carpeta personalizada mantiene junta la pareja RAW+JPEG</td><td>Filtra por tipo en el panel y luego copia o mueve los archivos seleccionados</td><td>Módulo Exportar (Original + Ajustes copia RAW + <code>.xmp</code>)</td></tr>\n"
                "<tr><td>Progreso en vivo y Cancelar en envíos por lotes</td><td>Barra de progreso con conteo, %, nombre actual y Cancelar / <kbd>Esc</kbd> en Exportar a carpeta, Ordenar por estrellas y Convertir por lotes</td><td>Ventana de tareas/progreso con cancelación en Copiar/Mover e Ingesta</td><td>Progreso y detención en copias o traslados por lotes</td><td>Progreso en segundo plano en copia/exportación</td><td>Barra de progreso superior izquierda con botón X para cancelar</td></tr>\n"
                "<tr><td>Etiquetas de color y teclado numérico</td><td>6–9 (Rojo/Amarillo/Verde/Azul) en fila superior y teclado numérico, etiquetado por lotes en Visor y Mesa de trabajo; escribe XMP + Finder</td><td>Clases de color con atajos configurables (y teclado numérico) en XMP/IPTC</td><td>Etiquetas de color con atajos configurables escritas en XMP</td><td>Etiquetas de color 6–9 (XMP)</td><td>Etiquetas de color 6–9 (Catálogo / XMP)</td></tr>\n"
                "<tr><td>Deshacer <kbd>⌘Z</kbd> y Rehacer <kbd>⇧⌘Z</kbd> cronológicos</td><td>Línea temporal unificada en Visor y Mesa de trabajo sobre estrellas, colores, marcas, rotación y Papelera</td><td>Deshacer en etiquetas, valoraciones y acciones de hoja de contactos</td><td>Deshacer en metadatos y traslados de descartes</td><td>Deshacer en estrellas, etiquetas y operaciones de archivo</td><td>Historial Deshacer/Rehacer del catálogo</td></tr>\n"
                "<tr><td>Evitar que repetir la tecla de estrella borre a 0</td><td>Opción en Ajustes › Visualización › Valoración (desactívala para que pulsar <kbd>2</kbd> dos veces mantenga 2★; borra con tu atajo «0 estrellas» o <kbd>⌘Z</kbd>, ya que <kbd>0</kbd> hace zoom al 100 %)</td><td>Repetir el mismo número mantiene esa puntuación (0 borra)</td><td>Teclas de puntuación configurables; 0 borra</td><td>Pulsar 1–5 fija esa puntuación (0 borra)</td><td>Pulsar 1–5 fija esa puntuación (0 borra)</td></tr>\n"
                f"<tr><td>Modelo de precio</td><td>Núcleo gratuito MIT; Pro opcional de pago único ({SIZE})</td><td>De pago (suscripción o perpetua)</td><td>Licencia de pago</td><td>Gratis</td><td>Suscripción</td></tr>\n"
                "</tbody></table>\n"
                "<h2>Cuatro detalles prácticos añadidos en Flipic Lens 1.0.83–1.0.87</h2>\n"
                "<ol>\n"
                "<li><strong>Exportación selectiva por cámara sin tocar los originales (1.0.85):</strong> Tanto en el Visor gratuito "
                "como en la Mesa de trabajo Pro, <strong>Exportar a carpeta</strong> examina tu selección actual y muestra solo los "
                "formatos realmente presentes con su conteo exacto —por ejemplo <em>CR3 (142)</em> y <em>ARW (88)</em> en «Solo RAW», "
                "o <em>JPG / HEIC / PNG</em> en «Solo JPG». Los sidecar <code>.xmp</code> con tus estrellas y etiquetas vienen "
                "marcados por defecto y se desactivan en un clic. Combínalo con el nuevo filtro Tipo de archivo en la Mesa de "
                "trabajo para aislar «5★ + CR3» antes de exportar.</li>\n"
                "<li><strong>Panel de progreso en tiempo real con Cancelar (1.0.83):</strong> Copiar cientos de RAW de 60 MB a un "
                "SSD de cliente ya no se hace a ciegas. Exportar a carpeta, Ordenar en carpetas por valoración y Convertir por lotes "
                "muestran ahora una hoja de progreso en vivo con el conteo completado, el porcentaje y el nombre de archivo en curso, "
                "junto a un botón Cancelar (o <kbd>Esc</kbd>) que termina limpiamente el archivo actual y se detiene. Las copias "
                "rápidas de 1 a 3 fotos finalizan sin mostrar diálogos innecesarios.</li>\n"
                "<li><strong>Atajos de color 6–9 + teclado numérico + <kbd>⌘Z</kbd> / <kbd>⇧⌘Z</kbd> unificados (1.0.83 y 1.0.86):</strong> "
                "Tanto el Visor como la Mesa de trabajo admiten 6 (rojo), 7 (amarillo), 8 (verde) y 9 (azul) en la fila superior y "
                "en el teclado numérico, incluyendo etiquetado por lotes con puntos de color visibles en miniaturas y vista grande. "
                "Cada puntuación, etiqueta de color, marca, giro y borrado entra en una única pila cronológica de Deshacer/Rehacer, "
                "de modo que pulsar <kbd>⌘Z</kbd> tras quitar una estrella siempre restaura esa estrella en vez de sacar de la "
                "Papelera una foto borrada minutos antes.</li>\n"
                "<li><strong>Protección opcional frente a la pulsación repetida de estrellas (1.0.83):</strong> A muchos fotógrafos "
                "les resulta comodísimo pulsar <kbd>2</kbd> dos veces con una sola mano para quitar la puntuación; otros borran sin "
                "querer fotos buenas de 2 estrellas al unificar un lote mixto de 1★/2★. En <strong>Ajustes › Visualización › "
                "Valoración</strong>, Flipic Lens permite ahora desactivar «Pulsar otra vez la misma tecla de estrella quita la "
                "puntuación», dando soporte a ambos hábitos sin imponer uno solo.</li>\n"
                "</ol>\n"
                "<h2>Cómo elegir la herramienta adecuada</h2>\n"
                "<ul>\n"
                "<li><strong>Elige Flipic Lens</strong> si trabajas con RAW+JPG multicámara en Mac y buscas selección gratuita sin "
                "catálogo, exportación selectiva por formato CR3/ARW/JPG con <code>.xmp</code> y progreso cancelable, etiquetas de "
                "color 6–9 con teclado numérico, Deshacer cronológico seguro y la Mesa de trabajo Pro opcional con cuadrícula y "
                "filtro por tipo de archivo en un pago único.</li>\n"
                "<li><strong>Elige Photo Mechanic</strong> si también necesitas ingesta simultánea desde varias tarjetas, "
                "Code Replacements en IPTC, palabras clave estructuradas y subida directa por FTP o a galerías.</li>\n"
                "<li><strong>Elige Adobe Bridge</strong> si quieres un navegador gratuito del ecosistema Adobe con plantillas "
                "completas de metadatos, colecciones y paso directo a Camera Raw.</li>\n"
                "<li><strong>Elige FastRawViewer</strong> si juzgar el histograma RAW del sensor previo al demosaicing y la "
                "recuperación de sombras con Shadow Boost va antes que la clasificación de entrega multicámara.</li>\n"
                "<li><strong>Elige Lightroom Classic</strong> para el revelado RAW completo y el archivo a largo plazo: llevar "
                "únicamente tus elegidas exportadas o puntuadas desde Flipic Lens mantiene el catálogo ligero y ordenado.</li>\n"
                "</ul>\n"
                '<p>¿Trabajas además con 50.000–170.000 fotos en un disco externo? Lee <a href="/es/guides/cull-large-photo-folders-exfat-mac/">Mejor visor de fotos en Mac para 100.000+ fotos y discos exFAT</a>, '
                'o revisa las diez herramientas en <a href="/es/compare/">comparativa de visores y apps de culling para Mac</a>.</p>'
            ),
            "howto": None,
            "faq": [
                [
                    "¿Puede Flipic Lens exportar solo los Canon CR3 o solo los Sony ARW de una carpeta mezclada?",
                    "Sí. A partir de la 1.0.85, Exportar a carpeta detecta los formatos presentes en tu selección y te permite marcar formatos RAW individuales (como CR3 o ARW) con su conteo exacto, llevando opcionalmente sus archivos sidecar .xmp.",
                ],
                [
                    "¿Exportar a carpeta recodifica mis archivos RAW o JPG?",
                    "No. Exportar a carpeta copia o mueve los archivos originales bit a bit junto con los sidecars .xmp opcionales, con barra de progreso en vivo y Cancelar. Usa Convertir formato por lotes o Exportar como solo cuando quieras redimensionar o recodificar.",
                ],
                [
                    "¿Funcionan las etiquetas de color 6–9 con el teclado numérico y con Lightroom?",
                    "Sí. Desde la 1.0.86, tanto el Visor como la Mesa de trabajo admiten las teclas 6–9 en la fila principal y en el teclado numérico (una foto o por lotes), escribiendo etiquetas de color XMP estándar y etiquetas del Finder.",
                ],
                [
                    "¿Cómo evito que pulsar dos veces la misma tecla de estrella ponga la valoración a 0?",
                    "Abre Ajustes › Visualización › Valoración y desmarca «Pulsar otra vez la misma tecla de estrella quita la puntuación». Al desactivarlo, pulsar 2 dos veces mantiene la foto en 2 estrellas; para quitar la valoración usa el atajo personalizado «0 estrellas» (configurable en Ajustes › Atajos) o ⌘Z, ya que la tecla 0 queda reservada para el zoom al 100 %.",
                ],
            ],
            "title_suffix": True,
            "updated": UPDATED,
            "published": "2026-12-13",
        },
        {
            "path": "/es/guides/photo-mechanic-alternative-mac/",
            "title": "Alternativa a Photo Mechanic para Mac: visor gratuito para culling",
            "short": "Alternativa a Photo Mechanic",
            "desc": (
                "Photo Mechanic es una herramienta profesional de pago mucho más completa. Flipic Lens es un visor gratuito "
                "y open source para Mac enfocado a pasar fotos rápido, comprobar el enfoque, puntuar y marcar."
            ),
            "summary": "Una opción más ligera y gratuita para pasar fotos, revisar enfoque, puntuar y marcar",
            "body": (
                "<p>Photo Mechanic es un navegador fotográfico profesional, maduro y de pago desarrollado por Camera Bits. "
                "Está concebido para flujos de alto volumen de ingesta, exploración, culling, metadatos y envío, y hace muchas "
                'más cosas que <a href="/es/">Flipic Lens</a>. Si lo que buscas principalmente es abrir una carpeta, recorrer '
                "las fotos, comprobar el enfoque, puntuar y marcar elegidas, Flipic Lens es una alternativa gratuita y de código "
                "abierto para ese trabajo más acotado.</p>\n"
                "<h2>Para qué está construido Photo Mechanic</h2>\n"
                "<p>Photo Mechanic es una suite completa de producción. Sus puntos fuertes incluyen copiar tarjetas mientras ya "
                "estás seleccionando durante la ingesta, hoja de contactos, palabras clave y plantillas IPTC, copia/borrado/"
                "renombrado masivo, comparación lado a lado y envío directo a galerías o servidores. Además cuenta con la versión "
                "Plus, que añade base de datos para catalogar archivos entre distintos discos.</p>\n"
                "<p>Esa amplitud es precisamente su valor. Si entregas para agencias o clientes y necesitas ingesta, metadatos, "
                "pies de foto y subida en un solo programa, Photo Mechanic es la herramienta más completa. También es software de "
                "pago con periodo de prueba; consulta Camera Bits para ver sus licencias actuales.</p>\n"
                "<h2>Qué cubre Flipic Lens</h2>\n"
                "<p>Flipic Lens parte siempre de una carpeta, no de un catálogo. Copia la tarjeta como de costumbre, haz doble clic "
                "en cualquier foto y pulsa <kbd>←</kbd> <kbd>→</kbd> para recorrer la carpeta. No hay importación ni biblioteca "
                "que mantener. Es una promesa más concreta que la de Photo Mechanic, y lo es de forma deliberada.</p>\n"
                "<p>Para hacer culling, están todas las teclas esenciales. Mantén <kbd>0</kbd> para ampliar al 100 % en el puntero "
                "y comprobar el enfoque. Pulsa del <kbd>1</kbd> al <kbd>5</kbd> para puntuar y <kbd>P</kbd> para marcar elegidas. "
                "Pulsa <kbd>C</kbd> para comparar dos fotos lado a lado o <kbd>⇧C</kbd> para cuatro, con zoom y desplazamiento "
                "sincronizados. El Modo limpieza agrupa ráfagas similares, duplicados exactos, ojos cerrados y fotos borrosas "
                "en tu Mac antes de que decidas qué borrar. Visualización, estrellas, marcas, comparación lado a lado y Modo "
                "limpieza son gratuitos.</p>\n"
                f'<figure><img class="shot" src="{SHOTS}filmstrip.webp" alt="Tira de miniaturas y navegación con flechas en Flipic Lens" width="1440" height="900" loading="lazy" decoding="async"><figcaption>Flipic Lens: abre una foto y recorre toda la carpeta.</figcaption></figure>\n'
                "<h2>En qué se diferencian</h2>\n"
                "<p>Photo Mechanic destaca cuando el trabajo exige automatización de ingesta, edición detallada de metadatos, "
                "palabras clave y entrega directa. Flipic Lens brilla cuando quieres abrir una carpeta rápido —incluso con "
                "50.000–170.000 fotos en un disco externo exFAT— y juzgar fotograma a fotograma sin catálogo. Desde las versiones "
                "1.0.83–1.0.87, Flipic Lens añade además exportación selectiva RAW/JPG por formato (elige CR3, ARW o JPG por "
                "separado con sidecars <code>.xmp</code> opcionales), barra de progreso en vivo con Cancelar en envíos por lotes, "
                "filtros de tipo de archivo y rango de fechas (<kbd>⇧D</kbd>) en la Mesa de trabajo, etiquetas de color 6–9 con "
                "soporte para teclado numérico, <kbd>⌘Z</kbd> Deshacer / <kbd>⇧⌘Z</kbd> Rehacer cronológicos y la opción de "
                "impedir que repetir una tecla de estrella borre la valoración. Muestra el titular y pie de foto IPTC guardados "
                "en el archivo y puede traducir el pie de foto, pero no edita metadatos. Flipic Lens es solo para Mac, tiene "
                f"licencia MIT, pesa unos {SIZE} y requiere macOS 12 o posterior.</p>\n"
                "<p>Photo Mechanic no es la única herramienta pesada, ni Flipic Lens pretende sustituirlo en todo. Si ya usas "
                "Photo Mechanic para ingesta de tarjetas, plantillas IPTC y entrega FTP, quédate con él. Usa Flipic Lens cuando "
                "quieras una selección rápida, gratuita y sin catálogo en Mac; consulta nuestras comparativas a fondo sobre "
                '<a href="/es/guides/cull-large-photo-folders-exfat-mac/">100.000+ fotos en discos exFAT</a> y '
                '<a href="/es/guides/multi-camera-raw-jpg-culling-export-mac/">exportación selectiva multicámara RAW+JPG</a>.</p>\n'
                "<h2>¿Se pueden usar ambos?</h2>\n"
                "<p>Sí. Puedes mantener una aplicación completa para ingesta y metadatos y abrir la carpeta en un visor más "
                "ligero para una primera pasada rápida. Flipic Lens no importa, copia ni cataloga tus archivos, y abrir una carpeta "
                "no mueve nada de sitio. Salvo que gires o recortes una imagen, lo único que escribe son las valoraciones en "
                "XMP estándar; las marcas se guardan como etiquetas del Finder. Otros programas leen esas estrellas sin problema. "
                "Si más adelante necesitas el flujo completo, vuelves sin migración alguna.</p>\n"
                '<p>Para explorar más opciones, lee <a href="/es/guides/open-source-image-viewers-mac/">visores de imágenes de código abierto para Mac</a>. '
                'Para una rutina de descarte rápido, consulta <a href="/es/guides/cull-photos-on-mac/">cómo seleccionar cientos de fotos de un evento en Mac</a>. '
                'La tabla general está en <a href="/es/compare/">comparativa de visores y apps de culling para Mac</a>.</p>'
            ),
            "howto": None,
            "faq": [
                [
                    "¿Es Flipic Lens un sustituto directo de Photo Mechanic?",
                    "No. Photo Mechanic cubre ingesta, edición de metadatos, palabras clave y entrega; Flipic Lens es un visor más ligero para pasar fotos, comprobar el enfoque, puntuar, marcar y descartar. Si necesitas el flujo completo, sigue con Photo Mechanic.",
                ],
                [
                    "¿Flipic Lens es gratis?",
                    "Sí, gratuito y de código abierto (MIT). Un paquete Pro opcional de pago añade herramientas por lotes; visualizar, puntuar, marcar, comparar lado a lado y el Modo limpieza son gratuitos.",
                ],
                [
                    "¿Flipic Lens importa o cataloga las fotos?",
                    "No. Lee directamente la carpeta que abres y no crea ninguna biblioteca ni duplica tus archivos.",
                ],
            ],
            "title_suffix": True,
            "updated": UPDATED,
            "published": "2026-11-07",
        },
        {
            "path": "/es/guides/fastrawviewer-alternative-mac/",
            "title": "FastRawViewer vs Flipic Lens: ¿qué herramienta RAW encaja mejor?",
            "short": "FastRawViewer vs Flipic Lens",
            "desc": (
                "FastRawViewer lee los datos RAW del sensor para histogramas, exposición y focus peaking. Flipic Lens es un "
                "visor gratuito por carpetas para pasar fotos, puntuar y descartar."
            ),
            "summary": "Análisis de datos RAW en FastRawViewer, selección rápida en Flipic Lens",
            "body": (
                "<p>Elige FastRawViewer si necesitas evaluar los datos RAW del sensor antes del demosaicing: histograma RAW real, "
                'margen efectivo en altas luces, Shadow Boost y comprobación de compensación de exposición. Elige <a href="/es/">Flipic Lens</a> '
                "si prefieres un programa gratuito y más ligero para seleccionar carpetas en Mac con histograma de imagen (<kbd>H</kbd>), "
                "aviso de recorte (<kbd>J</kbd>), focus peaking (<kbd>K</kbd>), punto AF de la cámara (<kbd>A</kbd>), comparación "
                "sincronizada lado a lado, estrellas y etiquetas de color XMP, Modo limpieza y caché SSD para discos externos. "
                "Pueden convivir en el mismo flujo: FastRawViewer para comprobar margen RAW real y Flipic Lens para la selección general.</p>\n"
                "<table><thead><tr><th></th><th>FastRawViewer</th><th>Flipic Lens</th></tr></thead><tbody>"
                "<tr><td>Modelo de precio</td><td>Licencia de pago</td><td>Gratis; Pro opcional de pago único</td></tr>"
                "<tr><td>Importación o catálogo</td><td>Sin catálogo; navega carpetas directamente</td><td>Sin importar, sin catálogo; lee la carpeta</td></tr>"
                "<tr><td>RAW e inspección</td><td>Decodifica datos RAW del sensor; histograma RAW real, Shadow Boost, vista por canal, focus peaking</td><td>Abre RAW de cámara; 0 amplía al 100 %; histograma RGB de pantalla (H), recorte (J), focus peaking (K), punto AF (A)</td></tr>"
                "<tr><td>Estrellas y etiquetas</td><td>Valoraciones y etiquetas en sidecars XMP</td><td>1–5 estrellas y etiquetas de color en XMP estándar; los RAW usan sidecar .xmp con el mismo nombre</td></tr>"
                "<tr><td>Comparación lado a lado</td><td>Cuadrícula y vista individual; comparación sincronizada de dos no listada en su web</td><td>C para dos fotos, ⇧C para cuatro, con zoom sincronizado</td></tr>"
                "<tr><td>Ojos cerrados / borrosas / ráfagas</td><td>No listado en su web oficial</td><td>Sí: el Modo limpieza agrupa ráfagas, duplicados, ojos cerrados y fotos borrosas en tu Mac</td></tr>"
                "<tr><td>Plataforma</td><td>macOS y Windows</td><td>macOS 12 o posterior</td></tr>"
                "<tr><td>Código abierto</td><td>No</td><td>Sí, MIT</td></tr>"
                "</tbody></table>\n"
                "<h2>Dónde destaca FastRawViewer</h2>\n"
                "<ul>"
                "<li><strong>Datos RAW del sensor, no una vista previa incrustada.</strong> Renderiza el RAW directamente y calcula un histograma y estadísticas reales del archivo RAW antes del mapeo tonal.</li>"
                "<li><strong>Herramientas de recuperación de exposición.</strong> Shadow Boost, vista por canal y ajuste de exposición te muestran cuántos pasos puede rescatar aún un revelador RAW.</li>"
                "<li><strong>Flujo RAW+JPEG multiplataforma.</strong> Funciona tanto en macOS como en Windows sin catálogo.</li>"
                "</ul>\n"
                "<h2>Dónde encaja Flipic Lens</h2>\n"
                "<ul>"
                "<li><strong>Paso sencillo e inspección diaria.</strong> Haz doble clic en una foto y usa las flechas; pulsa <kbd>H</kbd> para el histograma RGB, <kbd>J</kbd> para recorte, <kbd>K</kbd> para focus peaking, <kbd>A</kbd> para el punto AF de la cámara y <kbd>0</kbd> para ampliar al 100 % en el puntero.</li>"
                "<li><strong>Comparación sincronizada y caché para discos externos.</strong> C y ⇧C comparan dos o cuatro fotos con zoom y desplazamiento sincronizados; las vistas previas de discos externos se cachean en el SSD interno del Mac.</li>"
                "<li><strong>Valoraciones y etiquetas en XMP estándar.</strong> Las 1 a 5 estrellas y etiquetas de color escriben XMP estándar (sidecar en RAW propietarios); las marcas P son etiquetas del Finder.</li>"
                "</ul>\n"
                "<p><strong>Modo limpieza.</strong> Agrupación gratuita en local de ráfagas, duplicados, ojos cerrados y fotos borrosas, decidiendo siempre tú qué se borra.<br>"
                f"<strong>Ligero, local y listo para multicámara.</strong> Unos {SIZE}, licencia MIT en Mac; incluye exportación selectiva "
                "RAW/JPG por formato (CR3, ARW, JPG + <code>.xmp</code> opcional), barra de progreso en vivo con Cancelar, etiquetas "
                "de color 6–9 en teclado numérico, <kbd>⌘Z</kbd> Deshacer / <kbd>⇧⌘Z</kbd> Rehacer cronológicos y lectura de 50.000 "
                "fotos en exFAT en menos de 1 s. Pro es un pago único con prueba de 7 días que añade la Mesa de trabajo en cuadrícula, "
                "filtros por tipo de archivo, LUT 3D .cube personalizadas y filtrado por lista de cliente.</p>\n"
                "<h2>Usar ambos juntos</h2>\n"
                "<p>Abre una sesión en FastRawViewer cuando necesites un histograma RAW previo al demosaicing para saber si unas "
                "luces quemadas siguen siendo recuperables. Usa Flipic Lens para la pasada general de descarte: recorrer, comprobar "
                "enfoque, puntuar, etiquetar por color, filtrar por formato RAW de cámara y exportar elegidas con barra de progreso. "
                'Consulta <a href="/es/guides/multi-camera-raw-jpg-culling-export-mac/">selección multicámara RAW+JPG y exportación selectiva comparadas</a>.</p>\n'
                '<p>Consulta la comparativa completa en <a href="/es/compare/">visores de fotos y herramientas de culling para Mac</a>.</p>'
            ),
            "howto": None,
            "faq": [
                [
                    "¿FastRawViewer es gratis?",
                    "No. Es una licencia de pago con 30 días de prueba totalmente funcional; consulta LibRaw para conocer el precio actual.",
                ],
                [
                    "¿En qué se diferencia el histograma de Flipic Lens del de FastRawViewer?",
                    "FastRawViewer calcula un histograma directamente sobre los datos RAW del sensor antes del mapeo tonal para evaluar el margen real de recuperación de altas luces. Flipic Lens calcula un histograma rápido RGB y de luminancia sobre la imagen renderizada (H), junto con cebras de recorte (J), focus peaking (K) y el punto AF de la cámara (A).",
                ],
                [
                    "¿Puedo usar FastRawViewer y Flipic Lens juntos?",
                    "Sí. Usa FastRawViewer para análisis técnico de exposición RAW y Flipic Lens para pasar fotos, puntuar, marcar, hacer exportación selectiva RAW/JPG y usar el Modo limpieza.",
                ],
                [
                    "¿Ambos escriben valoraciones y etiquetas XMP?",
                    "Sí. Los dos escriben valoraciones y etiquetas de color en XMP estándar, usando archivos sidecar .xmp con el mismo nombre para RAW propietarios.",
                ],
            ],
            "title_suffix": True,
            "updated": UPDATED,
            "published": "2026-11-08",
        },
        {
            "path": "/es/guides/adobe-bridge-alternative-mac/",
            "title": "Adobe Bridge vs Flipic Lens: ¿cuál conviene para seleccionar fotos?",
            "short": "Bridge vs Flipic Lens",
            "desc": (
                "Adobe Bridge es un navegador gratuito de activos con potentes metadatos y herramientas por lotes. Flipic Lens "
                "es un ligero visor para Mac que abre la carpeta y navega con las flechas."
            ),
            "summary": "Bridge para metadatos y lotes, Flipic Lens para una selección rápida por carpetas",
            "body": (
                "<p>Elige Adobe Bridge si quieres un navegador gratuito de activos con edición avanzada de metadatos, palabras "
                'clave, colecciones y procesos por lotes dentro del ecosistema Adobe. Elige <a href="/es/">Flipic Lens</a> si '
                "quieres abrir una carpeta, pasar las fotos con las teclas de flecha, comprobar el enfoque y puntuarlas sin "
                "catálogo. Puedes usar ambos: Bridge para metadatos y lotes, y Flipic Lens para una pasada rápida de culling.</p>\n"
                "<table><thead><tr><th></th><th>Adobe Bridge</th><th>Flipic Lens</th></tr></thead><tbody>"
                "<tr><td>Modelo de precio</td><td>Gratis</td><td>Gratis; Pro opcional de pago único</td></tr>"
                "<tr><td>Importación o catálogo</td><td>Navegador de carpetas; Photo Downloader opcional; sin catálogo obligatorio</td><td>Sin importar, sin catálogo; lee la carpeta</td></tr>"
                "<tr><td>RAW</td><td>Abre archivos RAW en Adobe Camera Raw desde Bridge</td><td>Abre RAW de cámara; 0 amplía al 100 % en el puntero</td></tr>"
                "<tr><td>Estrellas</td><td>Valoraciones por estrellas en metadatos XMP</td><td>1 a 5 estrellas en XMP estándar; los RAW usan sidecar .xmp homónimo</td></tr>"
                "<tr><td>Comparación lado a lado</td><td>Cuadrícula y vista previa; comparación sincronizada de dos no listada en su web</td><td>C para dos fotos, ⇧C para cuatro, con zoom sincronizado</td></tr>"
                "<tr><td>Ojos cerrados / borrosas / ráfagas</td><td>No listado en su web oficial</td><td>Sí: el Modo limpieza agrupa ráfagas, duplicados, ojos cerrados y fotos borrosas en tu Mac</td></tr>"
                "<tr><td>Plataforma</td><td>macOS y Windows</td><td>macOS 12 o posterior</td></tr>"
                "<tr><td>Código abierto</td><td>No</td><td>Sí, MIT</td></tr>"
                "</tbody></table>\n"
                "<h2>Dónde destaca Adobe Bridge</h2>\n"
                "<ul>"
                "<li><strong>Metadatos y gestión de activos.</strong> Bridge edita metadatos, añade palabras clave, etiquetas y estrellas, y localiza archivos mediante filtros, colecciones y búsquedas por metadatos.</li>"
                "<li><strong>Adobe Camera Raw.</strong> Bridge abre los RAW directamente en Camera Raw y trabaja codo con codo con Photoshop y el resto de Creative Cloud.</li>"
                "<li><strong>Procesos por lotes.</strong> Renombrado y exportación masiva, además de hojas de contacto en PDF y publicación en Adobe Stock o Portfolio.</li>"
                "</ul>\n"
                "<h2>Dónde encaja Flipic Lens</h2>\n"
                "<ul>"
                "<li><strong>Sin paso de importación.</strong> Abre la carpeta, haz doble clic en una foto y pulsa las flechas. No hay ningún catálogo que crear ni mantener.</li>"
                "<li><strong>Enfoque y comparación.</strong> Mantén 0 para ampliar al 100 % bajo el puntero; pulsa C para ver dos fotos o ⇧C para cuatro con zoom y desplazamiento sincronizados.</li>"
                "<li><strong>Estrellas y marcas en el archivo.</strong> Las valoraciones de 1 a 5 estrellas se guardan en XMP estándar, con sidecar .xmp homónimo para RAW propietarios. Las marcas P son etiquetas del Finder.</li>"
                "</ul>\n"
                "<p><strong>Modo limpieza.</strong> Agrupación gratuita en tu Mac de ráfagas similares, duplicados, ojos cerrados y tomas borrosas. No se borra nada hasta que eliges Trasladar a la papelera.<br>"
                f"<strong>Ligero, local y preparado para discos grandes.</strong> Ocupa unos {SIZE}, tiene licencia MIT en Mac y "
                "abre carpetas exFAT de 50.000 fotos en menos de un segundo y de 170.000 fotos en la Mesa de trabajo en ~2 s, con "
                "exportación selectiva RAW/JPG por formato, barra de progreso en vivo con Cancelar y <kbd>⌘Z</kbd> Deshacer / "
                "<kbd>⇧⌘Z</kbd> Rehacer cronológicos. Pro es un pago único con prueba de 7 días que añade la cuadrícula por "
                "proyectos de la Mesa de trabajo y filtros por tipo de archivo.</p>\n"
                "<h2>Usar ambos juntos</h2>\n"
                "<p>Usa Bridge cuando la tarea requiera metadatos, palabras clave, Adobe Camera Raw o entregas por lotes. Usa Flipic "
                "Lens cuando quieras abrir esa misma carpeta —sobre todo en un disco duro externo grande— y seleccionar sin importar. "
                "Flipic Lens escribe valoraciones y etiquetas de color en XMP estándar y vuelve a leer automáticamente las estrellas "
                'modificadas en Bridge. Consulta también <a href="/es/guides/cull-large-photo-folders-exfat-mac/">100.000+ fotos en discos exFAT comparadas</a> '
                'y <a href="/es/guides/multi-camera-raw-jpg-culling-export-mac/">exportación selectiva multicámara RAW+JPG</a>.</p>\n'
                '<p>Consulta la comparativa completa en <a href="/es/compare/">visores de fotos y herramientas de culling para Mac</a>.</p>'
            ),
            "howto": None,
            "faq": [
                [
                    "¿Adobe Bridge es gratis?",
                    "Sí. Adobe ofrece Bridge como descarga gratuita, independiente de las aplicaciones de pago de Creative Cloud.",
                ],
                [
                    "¿Necesito Photoshop para usar Bridge?",
                    "No. Bridge es un explorador de archivos y gestor de activos independiente que se integra con las apps de Adobe si las tienes.",
                ],
                [
                    "¿Pueden puntuar fotos tanto Bridge como Flipic Lens?",
                    "Sí. Ambos aplican valoraciones por estrellas y etiquetas de color; Flipic Lens escribe XMP estándar y detecta automáticamente los cambios de estrellas hechos en Bridge.",
                ],
                [
                    "¿Cuál debería usar para hacer culling?",
                    "Usa Bridge si editar metadatos, añadir palabras clave y procesar lotes en Adobe forman parte de la misma pasada. Usa Flipic Lens si quieres abrir carpetas al instante, navegar con flechas, volar en discos externos exFAT y hacer una primera selección sin catálogo.",
                ],
            ],
            "title_suffix": True,
            "updated": UPDATED,
            "published": "2026-11-08",
        },
    ]

    return {
        "code": "es",
        "T": T,
        "HOME": HOME,
        "HOME_PRO": HOME_PRO,
        "WAITLIST": WAITLIST,
        "VOICES": VOICES,
        "PRO": PRO,
        "GUIDES": GUIDES,
    }
