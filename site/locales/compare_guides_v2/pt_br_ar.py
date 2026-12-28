"""Brazilian Portuguese (pt-BR) and Arabic (ar) Wave 2 comparison & feature guides:
- FastStone Image Viewer & ACDSee alternative for Mac
- Faster RAW culling before Lightroom Classic (XMP sync, zero catalog bloat)
- ApolloOne vs Flipic Lens head-to-head
- 24 built-in Film & Style Looks (8 free) + GPU Black Mist/Vignette + custom .cube 3D LUTs
- Free 100% focus check (0-key) + H/J/K/A live histogram, zebras, focus peaking & camera AF point
"""

GUIDES_ADD = {
    "pt-br": [
        {
            "path": "/pt-br/guides/faststone-acdsee-alternative-mac/",
            "title": "Alternativa ao FastStone e ACDSee no Mac (2026): comparativo",
            "short": "FastStone e ACDSee no Mac",
            "desc": "Sente falta do FastStone Image Viewer ou ACDSee no Mac? Compare ACDSee Mac, XnView MP e o Flipic Lens grátis: setas, 26 RAWs, zoom 100% e lote.",
            "summary": "Comparativo prático entre FastStone, ACDSee Photo Studio for Mac, XnView MP e Flipic Lens para recuperar o ritmo ágil de navegação e seleção no macOS.",
            "updated": "2026-12-28",
            "published": "2026-12-28",
            "title_suffix": False,
            "body": """<p>Quem migra do Windows para o Mac quase sempre sente falta de dois clássicos da fotografia: o <strong>FastStone Image Viewer</strong> e o <strong>ACDSee</strong>. Ambos conquistaram fotógrafos pela mesma promessa direta: dar um clique duplo em uma imagem, passar a pasta inteira nas setas do teclado, conferir nitidez a 100%, ver histograma e EXIF e converter em lote sem precisar importar nada para um catálogo.</p>
<p>O FastStone nunca ganhou versão nativa para macOS, enquanto o ACDSee Photo Studio for Mac ficou mais pesado e caro. Veja abaixo como eles se comparam ao <strong>XnView MP</strong> e ao <strong>Flipic Lens</strong>, nativo e de código aberto no Mac.</p>

<h2>FastStone vs ACDSee Mac vs XnView MP vs Flipic Lens</h2>
<table>
<thead><tr><th>Critério</th><th>FastStone Image Viewer</th><th>ACDSee Photo Studio for Mac</th><th>XnView MP</th><th>Flipic Lens (Mac nativo)</th></tr></thead>
<tbody>
<tr><td>App nativo para macOS</td><td>Não (apenas Windows)</td><td>Sim</td><td>Multiplataforma (interface Qt)</td><td><strong>Swift / AppKit nativo (~17 MB, abertura imediata)</strong></td></tr>
<tr><td>Clique duplo + setas na pasta</td><td>Ponto mais forte</td><td>Fluxo centrado no navegador</td><td>Sim, com partida mais lenta</td><td><strong>Um clique duplo abre e <kbd>←</kbd> <kbd>→</kbd> percorrem a pasta toda</strong></td></tr>
<tr><td>RAW de câmera e HD externo</td><td>Bons RAWs comuns</td><td>RAW completo, indexação mais lenta</td><td>Ampla lista de formatos</td><td><strong>26 formatos RAW sem importar</strong>; 170 mil fotos em exFAT abrem em ~2 s</td></tr>
<tr><td>Lupa 100% e inspeção técnica</td><td>Segurar clique esquerdo para lupa</td><td>Zoom 1:1 e histograma</td><td>Zoom padrão e dados básicos</td><td><strong>Segure <kbd>0</kbd> para foco 100% sob o cursor</strong> + <kbd>H/J/K/A</kbd> grátis (histograma, zebras, peaking e ponto AF)</td></tr>
<tr><td>Filtros, colagem e moldura EXIF</td><td>Ajustes simples e folha de contato</td><td>Editor completo + DAM</td><td>Filtros básicos e faixas</td><td><strong>24 filtros de filme (8 grátis + Black Mist/Vinheta)</strong>, Estúdio de Colagem e molduras EXIF grátis</td></tr>
<tr><td>Preço e licença</td><td>Grátis para uso pessoal</td><td>Assinatura ou licença ($99+)</td><td>Grátis para uso pessoal</td><td><strong>Núcleo MIT de código aberto grátis</strong>; Pro opcional em pagamento único ($12,99, 7 dias grátis)</td></tr>
</tbody>
</table>

<h2>Qual substituto faz mais sentido no seu fluxo?</h2>
<ul>
<li><strong>Escolha o ACDSee Photo Studio for Mac</strong> se você busca um gerenciador completo de ativos (DAM) com revelação RAW não destrutiva para substituir parte do Lightroom Classic e não se importa com banco de dados nem com a licença mais alta.</li>
<li><strong>Escolha o XnView MP</strong> se precisa de paridade entre Windows, Linux e macOS ou precisa abrir formatos gráficos antigos e raros, aceitando uma interface Qt menos fluida no Mac.</li>
<li><strong>Escolha o Flipic Lens</strong> se o que você realmente quer é a velocidade do FastStone no macOS — abrir na hora, navegar 26 formatos RAW pelas setas, segurar <kbd>0</kbd> para conferir o foco nos olhos, gravar estrelas XMP padrão para Lightroom/Capture One, copiar texto offline (OCR), converter HEIC/JPG em lote e montar molduras EXIF sem criar catálogo.</li>
</ul>

<figure><img class="shot" src="{{SHOTS}}inspect-suite-en.webp" alt="Suíte gratuita de inspeção do Flipic Lens: histograma RGB, zebras de altas luzes, focus peaking e ponto AF da câmera" width="1600" height="992" loading="lazy"><figcaption>Agilidade no estilo FastStone no macOS, agora com camadas gratuitas H/J/K/A e leitura direta de 26 formatos RAW</figcaption></figure>

<p>Também veio do IrfanView ou quer explorar outras opções de Windows no Mac? Confira nossos guias <a href="/pt-br/guides/irfanview-for-mac/">IrfanView para Mac: alternativas</a> e <a href="/pt-br/guides/mac-photo-viewer-like-windows/">visualizador de fotos no Mac igual ao Windows</a>.</p>""",
            "faq": [
                (
                    "Existe versão oficial do FastStone Image Viewer para Mac?",
                    "Não. O FastStone Image Viewer continua exclusivo para Windows. No macOS, o Flipic Lens entrega a mesma experiência leve de navegação por pasta com setas, lupa 100%, leitura de 26 formatos RAW e ferramentas em lote de forma nativa.",
                ),
                (
                    "O Flipic Lens tem a lupa 100% estilo FastStone ao segurar um botão?",
                    "Sim. Basta apontar o cursor para o olho ou detalhe desejado e segurar a tecla 0 para ampliar instantaneamente a 100% exatamente naquele ponto; ao soltar, a foto volta a se ajustar à janela. Você também pode usar Option + arrastar para zoom suave a partir do centro.",
                ),
                (
                    "Quais recursos parecidos com o FastStone são gratuitos no Flipic Lens?",
                    "Navegação com setas, 26 formatos RAW, rotação/corte sem perda, conversão em lote (HEIC/JPG/PNG), impressão em folha de contato e PDF, camadas H/J/K/A, molduras com EXIF, OCR offline, 8 filtros de filme e colagens em grade/faixa são todos permanentes e gratuitos sob licença MIT.",
                ),
            ],
        },
        {
            "path": "/pt-br/guides/lightroom-culling-alternative-mac/",
            "title": "Lightroom lento para selecionar RAWs? Use o Flipic Lens antes",
            "short": "Seleção RAW antes do Lightroom",
            "desc": "Cansado de prévias 1:1 e catálogo pesado no Lightroom Classic? Pré-selecione RAWs no Flipic Lens com estrelas XMP, 24 filtros de filme e zero catálogo.",
            "summary": "Continue tratando cores no Lightroom Classic, mas tire o peso da primeira triagem: compare seleção, estrelas XMP, 24 filtros e colagens locais no Flipic Lens.",
            "updated": "2026-12-28",
            "published": "2026-12-28",
            "title_suffix": False,
            "body": """<p>Pergunte a qualquer fotógrafo de casamento, eventos ou viagens no Mac o que mais trava a entrega após um trabalho e a resposta é quase unânime: jogar 3.000 arquivos RAW direto no <strong>Lightroom Classic</strong>, esperar a renderização das prévias 1:1, assistir o arquivo <code>.lrcat</code> e o cache engolirem dezenas de gigabytes e sofrer com meio segundo de atraso a cada toque na seta.</p>
<p>Você não precisa abandonar o Lightroom para a edição fina de cor e máscaras. Basta tirar dele o trabalho mais pesado do pós-ensaio — <strong>primeira triagem, prévias rápidas com filtro e colagens para cliente</strong> — usando um visualizador nativo sem catálogo.</p>

<h2>Fluxo pós-ensaio: Lightroom Classic vs Flipic Lens</h2>
<table>
<thead><tr><th>Etapa do trabalho</th><th>Importar tudo direto no Lightroom Classic</th><th>Pré-selecionar no Flipic Lens → editar aprovadas no Lightroom</th></tr></thead>
<tbody>
<tr><td>Abrir cartão SD ou SSD externo</td><td>Obrigatório importar no catálogo e gerar prévias padrão/1:1</td><td><strong>Zero importação e zero catálogo</strong>; HD exFAT com 170 mil fotos abre em ~2 s</td></tr>
<tr><td>Passar RAWs nas setas e ver foco</td><td>Engasgos de “Carregando…” até terminar prévias 1:1</td><td>Avanço instantâneo em 26 formatos RAW; <strong>segure <kbd>0</kbd> para foco 100% imediato</strong></td></tr>
<tr><td>Olhos fechados, tremidas e rajadas</td><td>Checagem manual quadro a quadro</td><td><strong>Apple Vision offline no Mac</strong> agrupa rajadas e sinaliza olhos fechados e fotos tremidas</td></tr>
<tr><td>Estrelas e etiquetas de cor</td><td>Ficam no catálogo até gravar metadados manualmente</td><td><strong>Gravadas em tempo real em sidecar <code>.xmp</code> padrão</strong> e tags do Finder; ao importar só as 3★+, tudo chega intacto</td></tr>
<tr><td>Filtros combinados de estrelas</td><td>Barra de filtro completa (<code>≥</code> / <code>≤</code> / <code>=</code>)</td><td>Mesa de Trabalho traz <strong>chips multisseleção <code>★1–★5</code></strong> (ex.: exportar <code>1★ + 2★</code> juntas), <code>≤ N★</code> avaliadas e múltiplas etiquetas de cor</td></tr>
<tr><td>Prévias para cliente e colagens</td><td>Módulos Revelação e Impressão pesados para prévias rápidas</td><td><strong>24 filtros de filme (8 grátis) + Black Mist/Vinheta</strong> e <strong>Estúdio de Colagem</strong> local (pixels customizados, máscaras vetoriais, templates)</td></tr>
<tr><td>Custo</td><td>Assinatura mensal Adobe</td><td>Visor + estrelas XMP + 8 filtros grátis (MIT); Pro pagamento único $12,99</td></tr>
</tbody>
</table>

<h2>Rotina enxuta em 3 passos para casamentos e ensaios</h2>
<ol>
<li><strong>Faça a triagem direto do SSD externo:</strong> abra a pasta no Flipic Lens (ou na Mesa de Trabalho <kbd>⌥⌘B</kbd>), segure <kbd>0</kbd> para checar foco nos olhos, avalie com <kbd>1</kbd>–<kbd>5</kbd> (com <kbd>⌘Z</kbd> cronológico), marque cores com <kbd>6</kbd>–<kbd>9</kbd> e passe o Modo Limpeza offline nas rajadas.</li>
<li><strong>Entregue prévias no mesmo dia:</strong> aperte <kbd>⇧F</kbd> para testar 24 filtros de filme (com Black Mist e Vinheta acelerados por GPU) ou envie as favoritas ao Estúdio de Colagem para montar pranchas e molduras EXIF sem abrir outro app.</li>
<li><strong>Importe só as aprovadas no Lightroom Classic:</strong> filtre por 3★+ e aperte <kbd>⌘E</kbd> ou exporte apenas os RAWs selecionados com seus <code>.xmp</code>. Seu catálogo fica 70% a 85% menor e muito mais responsivo.</li>
</ol>

<figure><img class="shot" src="{{SHOTS}}pro-workbench-en.webp" alt="Mesa de Trabalho do Flipic Lens Pro: múltiplos projetos, filtros de estrelas e etiquetas de cor, tira de miniaturas e painel EXIF acoplado" width="1600" height="992" loading="lazy"><figcaption>Organize e selecione ensaios direto do SSD externo com estrelas e cores XMP antes mesmo de abrir o Lightroom</figcaption></figure>

<p>Quer comparar também com ferramentas dedicadas de triagem? Veja <a href="/pt-br/guides/photo-mechanic-alternative-mac/">Photo Mechanic vs Flipic Lens</a>, <a href="/pt-br/guides/fastrawviewer-alternative-mac/">FastRawViewer vs Flipic Lens</a> e nosso guia prático <a href="/pt-br/guides/cull-before-lightroom/">como selecionar antes do Lightroom</a>.</p>""",
            "faq": [
                (
                    "O Lightroom Classic reconhece as estrelas e etiquetas de cor feitas no Flipic Lens?",
                    "Sim. O Flipic Lens grava no padrão Adobe XMP: arquivos sidecar .xmp com o mesmo nome para RAWs proprietários (sem tocar no RAW) e XMP embutido para JPEG e HEIC. Lightroom Classic, Bridge e Capture One leem notas e cores automaticamente.",
                ),
                (
                    "Pré-selecionar no Flipic Lens evita mesmo que o catálogo do Lightroom fique gigante?",
                    "Sim. Em vez de importar 3.000 arquivos e gerar gigabytes de prévias 1:1 para rajadas descartadas, você importa apenas as 200 ou 400 fotos realmente escolhidas para tratamento.",
                ),
                (
                    "Preciso pagar pelo Pro para usar o Flipic Lens como pré-selecionador do Lightroom?",
                    "Não. Navegação de RAW em pastas, zoom 100% na tecla 0, estrelas XMP 1–5, etiquetas de cor 6–9, camadas H/J/K/A, Modo Limpeza e exportação filtrada estão no núcleo gratuito e de código aberto. O Pro ($12,99 único) adiciona a Mesa de Trabalho multipastas, comparação de até 9 fotos e colagem livre.",
                ),
            ],
        },
        {
            "path": "/pt-br/guides/apolloone-alternative/",
            "title": "ApolloOne vs Flipic Lens no Mac: qual visualizador escolher?",
            "short": "ApolloOne vs Flipic Lens",
            "desc": "Compare ApolloOne e Flipic Lens no macOS: recursos grátis, 26 RAWs, ponto AF, H/J/K/A, 24 filtros de filme com .cube LUT, colagem e preço único.",
            "summary": "Comparativo direto entre dois visualizadores nativos para Mac: onde o ApolloOne se destaca e onde o Flipic Lens entrega mais sem travas.",
            "updated": "2026-12-28",
            "published": "2026-12-28",
            "title_suffix": False,
            "body": """<p>Ao procurar um visualizador de fotos nativo e rápido para RAW no macOS, <strong>ApolloOne</strong> e <strong>Flipic Lens</strong> quase sempre aparecem lado a lado. Os dois dispensam importação em biblioteca, leem pastas diretamente, exibem o ponto de foco AF da câmera e gravam estrelas em XMP compatível com o Lightroom.</p>
<p>No uso real do dia a dia, porém, eles diferem bastante no <strong>quanto entregam de graça, na leveza da interface e nas ferramentas extras de produtividade</strong> (filtros de filme com LUT, estúdio de colagem e triagem offline de olhos fechados).</p>

<h2>ApolloOne vs Flipic Lens em detalhes</h2>
<table>
<thead><tr><th>Recurso</th><th>ApolloOne</th><th>Flipic Lens</th></tr></thead>
<tbody>
<tr><td>Escopo da versão gratuita</td><td>Visualização básica grátis; recursos de EXIF/IPTC, RAW avançado, edição rápida e stacks exigem upgrade Max</td><td><strong>Visor, 26 RAWs, H/J/K/A, 8 filtros, colagem padrão, moldura EXIF, lote, OCR e Modo Limpeza grátis (MIT)</strong></td></tr>
<tr><td>Foco 100% e inspeção técnica</td><td>Exibe ponto AF da câmera e zoom rápido</td><td><strong>Segure <kbd>0</kbd> para 100% sob o cursor</strong> + <kbd>H/J/K/A</kbd> grátis (histograma RGB, zebras, focus peaking e ponto AF)</td></tr>
<tr><td>HDs externos e pastas enormes</td><td>Rápido, apoiado em cache de miniaturas</td><td>Otimizado para SSD/HD exFAT: <strong>170 mil fotos abrem em ~2 s</strong> com contagem de estrelas memorizada</td></tr>
<tr><td>Filtros de filme e <code>.cube</code> LUT</td><td>Sem sistema integrado de filtros de filme ou 3D LUT</td><td><strong>24 filtros de filme (8 grátis) + Black Mist/Vinheta via GPU + importação de LUTs 3D <code>.cube</code></strong></td></tr>
<tr><td>Colagem e pranchas multipágina</td><td>Apenas folha de contato básica</td><td><strong>Estúdio de Colagem</strong> local: grade/faixa grátis; Pro com tela livre, pixels customizados, máscaras vetoriais e templates <code>.flipiclayout</code></td></tr>
<tr><td>Olhos fechados e rajadas</td><td>Auto-Stack e Focus Score (sem detecção de olhos fechados listada)</td><td><strong>Modo Limpeza offline (Apple Vision)</strong> agrupa rajadas, duplicatas, olhos fechados e fotos tremidas grátis</td></tr>
<tr><td>Metadados IPTC e edição rápida</td><td><strong>Ponto forte:</strong> edição completa de IPTC/palavras-chave, HDR e Quick Edit</td><td>Exibe EXIF/IPTC/nº de obturador; foco em triagem, corte sem perda, filtros e entrega</td></tr>
<tr><td>Preço e distribuição</td><td>Assinatura ou compra no App Store (Max a partir de ~$29+)</td><td>Site oficial (notarizado pela Apple) e App Store; Pro <strong>pagamento único $12,99</strong> (7 dias grátis)</td></tr>
</tbody>
</table>

<h2>Qual escolher para o seu Mac?</h2>
<ul>
<li><strong>Vá de ApolloOne</strong> se você precisa editar palavras-chave hierárquicas e campos IPTC diretamente no visualizador, depende de exibição/exportação HDR no visor ou já utiliza a licença Max no seu fluxo.</li>
<li><strong>Vá de Flipic Lens</strong> se você quer um app <strong>gratuito e de código aberto sem limitar as ferramentas essenciais de triagem (H/J/K/A, 26 RAWs, XMP e Modo Limpeza)</strong>, prefere uma interface macOS mais limpa e ainda quer <strong>24 filtros de filme, LUTs <code>.cube</code>, Estúdio de Colagem e molduras EXIF</strong> no mesmo app leve de ~17 MB.</li>
</ul>

<figure><img class="shot" src="{{SHOTS}}pro-compare-en.webp" alt="Comparação sincronizada de múltiplas fotos na Mesa de Trabalho do Flipic Lens Pro com painel EXIF lateral" width="1600" height="992" loading="lazy"><figcaption>Triagem, comparação sincronizada de até 9 fotos, filtros de filme e colagem reunidos em um único app nativo para Mac</figcaption></figure>

<p>Quer comparar mais opções? Veja <a href="/pt-br/guides/fastrawviewer-alternative-mac/">FastRawViewer vs Flipic Lens</a> e <a href="/pt-br/guides/compare-photos-side-by-side-mac/">como comparar fotos lado a lado no Mac</a>.</p>""",
            "faq": [
                (
                    "Tanto o ApolloOne quanto o Flipic Lens mostram o ponto AF da câmera?",
                    "Sim. No Flipic Lens, basta apertar A para sobrepor o retículo de foco AF gravado pela câmera — totalmente grátis — junto com histograma (H), zebras de recorte (J) e focus peaking (K).",
                ),
                (
                    "As estrelas e etiquetas do Flipic Lens funcionam junto com ApolloOne e Lightroom?",
                    "Perfeitamente. Os três seguem o padrão Adobe XMP para notas de 1 a 5 estrelas e etiquetas de cor, usando sidecars .xmp para arquivos RAW.",
                ),
                (
                    "O Flipic Lens Pro tem assinatura como alguns planos do ApolloOne?",
                    "Não. Todo o núcleo do Flipic Lens é gratuito e MIT, e o upgrade Pro custa $12,99 em pagamento único vitalício (com 7 dias de teste completo sem cartão).",
                ),
            ],
        },
        {
            "path": "/pt-br/guides/cube-lut-preview-photos-mac/",
            "title": "24 filtros de filme e LUTs .cube ao vivo no Mac (Flipic Lens)",
            "short": "Filtros de filme e LUTs .cube",
            "desc": "Teste 24 filtros de filme (8 grátis), Black Mist via GPU e LUTs 3D .cube ao vivo no Visor, Mesa de Trabalho e Colagem no Mac sem alterar originais.",
            "summary": "Aplique 24 estilos de filme, Black Mist, Vinheta e suas próprias LUTs 3D .cube em tempo real em todo o Flipic Lens 1.3.0 e exporte em lote.",
            "updated": "2026-12-28",
            "published": "2026-12-28",
            "title_suffix": False,
            "body": """<p>Quem coleciona receitas de filme da Fujifilm, LUTs de cor da Sony ou arquivos <code>.cube</code> do DaVinci Resolve sempre esbarra no mesmo problema no Mac: para testar um estilo em uma pasta inteira de fotos (ou exportar um lote com cor padronizada), normalmente é preciso empacotar perfis no Lightroom ou abrir foto por foto no Photoshop.</p>
<p>No <a href="/pt-br/">Flipic Lens</a> 1.3.0, basta apertar <kbd>⇧F</kbd> para abrir o painel de <strong>24 filtros de filme e estilo</strong> — mais importação de <strong>LUTs 3D <code>.cube</code></strong> — com prévia em tempo real enquanto você folheia o ensaio, sem tocar nos arquivos originais.</p>

<figure><img class="shot" src="{{SHOTS}}film-en.webp" alt="Painel de 24 filtros de filme e estilo do Flipic Lens com controles de Intensidade, Black Mist, Vinheta, Grão e Halo" width="1600" height="992" loading="lazy"><figcaption>Aperte ⇧F para comparar amostras ao vivo da foto atual; o estilo continua ativo ao avançar pelas setas em todo o ensaio</figcaption></figure>

<h2>24 filtros em 5 categorias + ótica GPU + LUTs 3D .cube</h2>
<table>
<thead><tr><th>Recurso (Flipic Lens 1.3.0)</th><th>Versão Gratuita (MIT)</th><th>Flipic Lens Pro ($12,99 único)</th></tr></thead>
<tbody>
<tr><td>Filtros integrados (5 categorias)</td><td><strong>8 filtros grátis</strong> cobrindo todas as categorias (Retrato, Filme, Retrô, Cinema e P&amp;B)</td><td><strong>Todos os 24 filtros</strong> integrados desbloqueados</td></tr>
<tr><td>Controles óticos em tempo real</td><td>Intensidade, <strong>Black Mist (GPU)</strong>, <strong>Vinheta (GPU)</strong>, Grão e Halo</td><td>Todos os controles completos em tempo real</td></tr>
<tr><td>LUTs 3D <code>.cube</code> personalizadas</td><td>Teste completo por 7 dias incluído</td><td><strong>Importação ilimitada de <code>.cube</code></strong> (tabelas de 17, 33, 64 e 65 pontos; grades &gt; 64 reamostradas)</td></tr>
<tr><td>Integração entre espaços de trabalho</td><td>Visor principal e Colagem padrão</td><td><strong>Visor, Mesa de Trabalho</strong> (Grade, Individual, Tira e Comparação) e <strong>Estúdio de Colagem</strong></td></tr>
<tr><td>Controle por página e por foto na colagem</td><td>Filtro aplicado na página</td><td><strong>Estilo na página toda, “Aplicar a todas as páginas” ou sobrescrita individual / “Manter original”</strong></td></tr>
</tbody>
</table>

<h2>Como pré-visualizar e exportar em lote sem destrutividade</h2>
<ol>
<li>Abra qualquer pasta de JPGs ou RAWs no Flipic Lens e aperte <kbd>⇧F</kbd> para abrir o painel de filtros.</li>
<li>Escolha um dos 24 estilos por categoria (<strong>Retrato, Filme, Retrô, Cinema, P&amp;B</strong>) ou importe seu arquivo <code>.cube</code>, ajustando Intensidade, <strong>Black Mist</strong>, <strong>Vinheta</strong>, Grão e Halo.</li>
<li>Avance pelo ensaio com <kbd>←</kbd> <kbd>→</kbd> mantendo o visual ativo. Segure <kbd>\\</kbd> para conferir o original na hora, aperte <kbd>G</kbd> para ligar/desligar e <kbd>,</kbd> / <kbd>.</kbd> para alternar rapidamente entre filtros.</li>
<li>Para salvar uma foto, clique em <strong>Salvar cópia…</strong> (EXIF, legendas e GPS são mantidos). Para uma pasta inteira, aplique o filtro ou a LUT via Exportar (<kbd>⌘S</kbd>), Conversão em Lote (<kbd>⇧⌘C</kbd>) ou Predefinições de Exportação Pro (<kbd>⌥⌘1–⌥⌘9</kbd>).</li>
</ol>

<p>Você ainda pode combinar qualquer filtro de filme ou LUT <code>.cube</code> com uma <a href="/pt-br/guides/exif-photo-frame-mac/">moldura com dados EXIF (<kbd>⇧B</kbd>)</a>, marca d’água ou pranchas do <a href="/pt-br/guides/mac-photo-collage-maker-grid-freeform/">Estúdio de Colagem no Mac</a> na mesma exportação.</p>""",
            "faq": [
                (
                    "Quais tamanhos de LUT 3D .cube funcionam e os originais são alterados?",
                    "Arquivos .cube 3D padrão de 17, 33, 64 e 65 pontos funcionam diretamente (grades maiores que 64 são reamostradas automaticamente). A pré-visualização é 100% não destrutiva e nunca modifica seus RAWs ou JPEGs originais.",
                ),
                (
                    "Quantos filtros de filme são gratuitos no Flipic Lens 1.3.0?",
                    "São 8 filtros gratuitos distribuídos nas 5 categorias (Retrato, Filme, Retrô, Cinema e P&B), já com os controles de Intensidade, Black Mist via GPU, Vinheta, Grão e Halo. O Pro ($12,99 pagamento único, com 7 dias de teste) libera todos os 24 filtros e a importação de LUTs .cube personalizadas.",
                ),
                (
                    "Os filtros afetam vídeos, GIFs animados ou fotos HDR?",
                    "Não. O Flipic Lens ignora automaticamente vídeos, imagens animadas e fotos HDR para evitar distorção ou recorte de espaço de cor.",
                ),
            ],
        },
        {
            "path": "/pt-br/guides/check-focus-histogram-zebra-mac/",
            "title": "Foco 100%, histograma, zebras e ponto AF grátis no Mac",
            "short": "Histograma, zebras e ponto AF",
            "desc": "Confira foco 100% com a tecla 0, histograma RGB (H), zebras de recorte (J), focus peaking (K) e ponto AF da câmera (A) grátis em RAWs e JPGs no Mac.",
            "summary": "Faça uma inspeção técnica completa de exposição e nitidez diretamente na pasta do Mac com 0 e H/J/K/A antes de levar fotos para o Lightroom.",
            "updated": "2026-12-28",
            "published": "2026-12-28",
            "title_suffix": False,
            "body": """<p>Escolher fotos apenas por miniaturas deixa passar erros sutis de foco frontal e altas luzes estouradas que só aparecem depois de importar tudo para o Lightroom. No <a href="/pt-br/">Flipic Lens</a>, você faz uma checagem técnica completa diretamente na pasta do cartão ou SSD usando a tecla <kbd>0</kbd> e quatro camadas gratuitas acionadas por uma única tecla: <kbd>H</kbd>, <kbd>J</kbd>, <kbd>K</kbd> e <kbd>A</kbd>.</p>

<figure><img class="shot" src="{{SHOTS}}inspect-suite-en.webp" alt="Suíte gratuita de inspeção técnica no Flipic Lens: histograma RGB, zebras vermelhas de altas luzes, focus peaking ciano e ponto AF verde da câmera" width="1600" height="992" loading="lazy"><figcaption>Histograma RGB ao vivo (H), zebras de recorte (J), focus peaking ciano (K) e ponto AF da câmera (A) rodando direto sobre a pasta de fotos</figcaption></figure>

<h2>Atalhos gratuitos de inspeção técnica no visor</h2>
<table>
<thead><tr><th>Tecla</th><th>Ferramenta</th><th>Como ajuda na seleção de fotos</th></tr></thead>
<tbody>
<tr><td>Segurar <kbd>0</kbd></td><td>Lupa 100% sob o cursor</td><td>Amplia instantaneamente a 100% exatamente onde o mouse aponta (olhos, anéis, detalhes finos); ao soltar, volta para ajustar à tela.</td></tr>
<tr><td><kbd>H</kbd></td><td>Histograma RGB e luminância ao vivo</td><td>Mostra curvas RGB + brilho junto com porcentagens exatas de recorte em sombras (<code>S %</code>) e altas luzes (<code>H %</code>), sem depender do brilho do monitor.</td></tr>
<tr><td><kbd>J</kbd></td><td>Zebras de altas luzes e sombras</td><td>Marca áreas estouradas em listras vermelhas e sombras fechadas em azul — ideal para checar vestido de noiva, céu e neve na hora.</td></tr>
<tr><td><kbd>K</kbd></td><td>Focus peaking</td><td>Destaca em ciano as bordas mais nítidas de alto contraste, revelando em uma rajada se o foco cravou no olho, na orelha ou no fundo.</td></tr>
<tr><td><kbd>A</kbd></td><td>Retículo de ponto AF da câmera</td><td>Sobrepõe o quadro de foco automático gravado pela câmera no disparo, ajudando a separar erro de AF de tremido por velocidade baixa.</td></tr>
</tbody>
</table>

<h2>Metadados de ponto AF compatíveis (com alinhamento em rotações)</h2>
<p>O Flipic Lens lê metadados AF padrão e específicos de fabricante direto do cabeçalho do arquivo sem alterá-lo, mantendo todas as camadas alinhadas mesmo ao girar a foto em 90°:</p>
<ul>
<li>EXIF padrão <code>SubjectArea</code></li>
<li>XMP <code>mwg-rs:Regions</code></li>
<li>MakerNotes da Sony (posição de foco <code>0x2027</code>)</li>
<li>MakerNotes da Fujifilm (coordenadas de pixel de foco <code>0x1023</code>)</li>
</ul>

<h2>Combine com comparação sincronizada e seleção XMP</h2>
<ul>
<li><strong><kbd>A</kbd> + segurar <kbd>0</kbd>:</strong> veja o quadro verde do AF da câmera, leve o cursor até ele e segure <kbd>0</kbd> para confirmar a nitidez real a 100%.</li>
<li><strong><kbd>C</kbd> e <kbd>⇧C</kbd> grátis lado a lado:</strong> compare 2 ou 4 quadros de uma rajada com zoom e arraste sincronizados. Na <a href="/pt-br/pro/">Mesa de Trabalho Pro</a>, compare até 9 fotos ao mesmo tempo com cartão EXIF e histograma RGB acompanhando o quadro ativo.</li>
<li><strong>Zero travamento ao folhear:</strong> os cálculos de histograma, zebras e peaking rodam de forma assíncrona fora da thread principal e cancelam quadros antigos instantaneamente quando você segura a seta.</li>
</ul>

<p>Veja também <a href="/pt-br/guides/view-raw-files-mac/">como abrir arquivos RAW rapidamente no Mac</a> e <a href="/pt-br/guides/compare-photos-side-by-side-mac/">como comparar fotos parecidas lado a lado</a>.</p>""",
            "faq": [
                (
                    "As camadas de histograma (H), zebras (J), focus peaking (K) e ponto AF (A) são grátis?",
                    "Sim. Todas as quatro camadas de inspeção no visor, além da lupa 100% na tecla 0, são 100% gratuitas e fazem parte do núcleo open-source (MIT) do Flipic Lens.",
                ),
                (
                    "Elas funcionam em arquivos RAW de câmera sem modificar os arquivos?",
                    "Sim. Histograma, zebras e focus peaking são calculados em tempo real sobre a imagem exibida, e o ponto AF lê EXIF e MakerNotes da Sony/Fujifilm direto do cabeçalho RAW sem alterar nada no arquivo.",
                ),
                (
                    "Por que apertar A às vezes não mostra o quadro AF em algumas fotos?",
                    "Fotos feitas em foco manual, certos modelos de câmera ou arquivos exportados que tiveram os MakerNotes removidos não guardam coordenadas de AF. Em vez de chutar uma posição, o Flipic Lens omite o quadro — use o focus peaking (K) e segure 0 a 100% nesses casos.",
                ),
            ],
        },
    ],
    "ar": [
        {
            "path": "/ar/guides/faststone-acdsee-alternative-mac/",
            "title": "أفضل بديل لـ FastStone وACDSee على ماك (مقارنة 2026)",
            "short": "بديل FastStone وACDSee للماك",
            "desc": "تفتقد FastStone Image Viewer أو ACDSee بعد الانتقال إلى ماك؟ قارن ACDSee Mac وXnView MP وFlipic Lens المجاني: تصفّح بالأسهم و26 RAW وفحص تركيز 100%.",
            "summary": "مقارنة عملية بين FastStone وACDSee Photo Studio للماك وXnView MP وFlipic Lens لاستعادة سرعة تصفّح وفرز الصور المعتادة من ويندوز.",
            "updated": "2026-12-28",
            "published": "2026-12-28",
            "title_suffix": False,
            "body": """<p>عندما ينتقل المصوّرون من ويندوز إلى ماك، فإنّ أكثر أداتين يفتقدونهما سريعًا هما <strong>FastStone Image Viewer</strong> و<strong>ACDSee</strong>. فقد بنى كلاهما شعبية واسعة على بساطة الإيقاع: نقرة مزدوجة على صورة واحدة، تصفّح المجلد كاملًا بمفاتيح الأسهم، عدسة تكبير فورية 100% لفحص التركيز، قراءة الرسم البياني وبيانات EXIF، والتحويل الجماعي دون استيراد الصور في كتالوج.</p>
<p>لم يصدر FastStone قطّ بنسخة أصلية لنظام macOS، بينما يميل ACDSee Photo Studio للماك إلى الثقل وارتفاع التكلفة. إليك مقارنة مباشرة بينهما وبين <strong>XnView MP</strong> وتطبيق <strong>Flipic Lens</strong> الأصلي ومفتوح المصدر على ماك.</p>

<h2>مقارنة FastStone وACDSee Mac وXnView MP وFlipic Lens</h2>
<table>
<thead><tr><th>معيار المقارنة</th><th>FastStone Image Viewer</th><th>ACDSee Photo Studio للماك</th><th>XnView MP</th><th>Flipic Lens (أصلي للماك)</th></tr></thead>
<tbody>
<tr><td>دعم macOS الأصلي</td><td>لا (ويندوز فقط)</td><td>نعم</td><td>متعدّد المنصّات (واجهة Qt)</td><td><strong>Swift / AppKit أصلي (~17 ميغابايت، تشغيل فوري)</strong></td></tr>
<tr><td>نقرة مزدوجة والتصفّح بالأسهم</td><td>أبرز نقاط قوّته</td><td>يعتمد على متصفّح/مدير ملفات</td><td>مدعوم لكن الإقلاع أبطأ</td><td><strong>نقرة مزدوجة تفتح المجلد فورًا و<kbd>←</kbd> <kbd>→</kbd> للتنقّل السلس</strong></td></tr>
<tr><td>ملفات RAW والأقراص الخارجية</td><td>يدعم صيغ RAW الشائعة</td><td>RAW كامل مع فهرسة أثقل</td><td>قائمة صيغ واسعة جدًا</td><td><strong>26 صيغة RAW بلا استيراد</strong>؛ مجلد exFAT بـ 170 ألف صورة يفتح في ~2 ثانية</td></tr>
<tr><td>فحص التركيز 100% وجودة الصورة</td><td>الضغط المستمر بزر الفأرة للعدسة</td><td>تكبير 1:1 ورسم بياني</td><td>تكبير ومعلومات أساسية</td><td><strong>اضغط باستمرار على <kbd>0</kbd> لتكبير 100% تحت المؤشر</strong> + <kbd>H/J/K/A</kbd> مجانًا (هيستوغرام، زيبرا، تحديد تركيز، نقطة AF)</td></tr>
<tr><td>الفلاتر والكولاج وإطار EXIF</td><td>تعديلات بسيطة وورقة مصغّرات</td><td>محرّر كامل وإدارة أصول</td><td>فلاتر بسيطة ودمج شريطي</td><td><strong>24 فلتر فيلم (8 مجانية + Black Mist وVignette)</strong> + استوديو كولاج وإطار EXIF مجاني</td></tr>
<tr><td>الترخيص والتكلفة</td><td>مجاني للاستخدام الشخصي</td><td>اشتراك أو شراء ($99+)</td><td>مجاني للاستخدام الشخصي</td><td><strong>النواة الأساسية مفتوحة المصدر MIT مجانًا</strong>؛ Pro بدفعة واحدة $12.99 (تجربة 7 أيام)</td></tr>
</tbody>
</table>

<h2>أي بديل يناسب أسلوب عملك على ماك؟</h2>
<ul>
<li><strong>اختر ACDSee Photo Studio للماك</strong> إذا كنت تبحث عن نظام إدارة أصول شامل وتعديل RAW غير متلف يعوّض جزءًا كبيرًا من Lightroom Classic ولا تمانع قاعدة البيانات أو تكلفة الترخيص الأعلى.</li>
<li><strong>اختر XnView MP</strong> إذا كنت تعمل بين ويندوز ولينكس وماك وتحتاج إلى فتح صيغ رسومية قديمة ونادرة جدًا، مع القبول بواجهة Qt أقل سلاسة على macOS.</li>
<li><strong>اختر Flipic Lens</strong> إذا كنت تفتقد تحديدًا خفّة FastStone وسرعته: نقرة مزدوجة، تنقّل بالأسهم عبر 26 صيغة RAW، الضغط المطوّل على <kbd>0</kbd> لفحص حدة العين، كتابة نجوم XMP القياسية لـ Lightroom وCapture One، نسخ النصوص محليًا (OCR)، والتحويل الجماعي لـ HEIC/JPG دون أي كتالوج.</li>
</ul>

<figure><img class="shot" src="{{SHOTS}}inspect-suite-en.webp" alt="أدوات الفحص المجانية في Flipic Lens: هيستوغرام RGB، خطوط زيبرا للإضاءة الساطعة، تحديد التركيز ونقطة AF من الكاميرا" width="1600" height="992" loading="lazy"><figcaption>خفّة وسرعة بأسلوب FastStone على ماك، مع طبقات فحص H/J/K/A مجانية ودعم مباشر لـ 26 صيغة RAW</figcaption></figure>

<p>هل كنت تستخدم IrfanView سابقًا؟ راجع أيضًا دليل <a href="/ar/guides/irfanview-for-mac/">أفضل بديل لـ IrfanView على ماك</a> ودليل <a href="/ar/guides/mac-photo-viewer-like-windows/">تصفّح الصور على ماك بأسلوب ويندوز</a>.</p>""",
            "faq": [
                (
                    "هل توجد نسخة رسمية من FastStone Image Viewer لنظام ماك؟",
                    "لا، يقتصر FastStone Image Viewer على نظام ويندوز فقط. يوفّر Flipic Lens التجربة نفسها بشكل أصلي على macOS: تصفّح مباشر للمجلد بالأسهم، عدسة 100% فورية، قراءة 26 صيغة RAW وأدوات تحويل جماعي.",
                ),
                (
                    "هل يدعم Flipic Lens عدسة التكبير الفورية 100% بالضغط المستمر مثل FastStone؟",
                    "نعم. وجّه المؤشر إلى العين أو التفاصيل الدقيقة واضغط باستمرار على المفتاح 0 للتكبير فورًا إلى 100% في نفس الموضع؛ وعند رفع إصبعك تعود الصورة لملاءمة النافذة. كما يدعم Option مع السحب للتكبير السلس من المركز.",
                ),
                (
                    "ما مزايا FastStone المتوفّرة مجانًا في Flipic Lens؟",
                    "التصفّح بالأسهم، 26 صيغة RAW، التدوير والقص بلا فقدان جودة، التحويل الجماعي (HEIC/JPG/PNG)، طباعة عدّة صور في صفحة وPDF، طبقات الفحص H/J/K/A، إطارات EXIF، نسخ النص OCR محليًا، 8 فلاتر فيلم والكولاج الشبكي كلها مجانية للأبد برخصة MIT.",
                ),
            ],
        },
        {
            "path": "/ar/guides/lightroom-culling-alternative-mac/",
            "title": "فرز صور RAW أسرع قبل Lightroom Classic بدون تضخّم الكتالوج",
            "short": "فرز أسرع قبل Lightroom Classic",
            "desc": "هل يبطئ Lightroom Classic عند استيراد آلاف صور RAW؟ قارن الفرز المسبق في Flipic Lens: بلا كتالوج، مزامنة نجوم XMP، 24 فلتر فيلم واستوديو كولاج.",
            "summary": "احتفظ بـ Lightroom للتلوين الدقيق، وانقل الفرز الأوّلي والمعاينات السريعة والكولاج إلى Flipic Lens لتوفير الوقت ومنع تضخّم ملف الكتالوج.",
            "updated": "2026-12-28",
            "published": "2026-12-28",
            "title_suffix": False,
            "body": """<p>يعرف كل مصوّر أفراح وفعاليات وسفر على ماك سبب البطء الأكبر بعد انتهاء التصوير: استيراد 3,000 ملف RAW مباشرة داخل <strong>Lightroom Classic</strong>، والانتظار طويلًا لبناء معاينات 1:1، ثم مشاهدة ملف الكتالوج <code>.lrcat</code> والملفات المؤقتة تلتهم عشرات الغيغابايت مع توقّف مزعج في كل انتقال بين صورة وأخرى.</p>
<p>لست بحاجة إلى التخلي عن Lightroom للتعديل الاحترافي والأقنعة اللونية. يكفي إخراج <strong>الفرز الأوّلي، ومعاينات الفلاتر السريعة، وكولاج التسليم</strong> من Lightroom إلى عارض أصلي خفيف بلا كتالوج.</p>

<h2>سير العمل بعد التصوير: Lightroom Classic مقابل Flipic Lens</h2>
<table>
<thead><tr><th>مرحلة العمل</th><th>استيراد كل الصور مباشرة إلى Lightroom Classic</th><th>الفرز المسبق في Flipic Lens ثم تعديل المختارات في Lightroom</th></tr></thead>
<tbody>
<tr><td>فتح بطاقة الذاكرة أو SSD خارجي</td><td>يتطلّب الاستيراد للكتالوج وبناء معاينات قياسية و1:1</td><td><strong>لا استيراد ولا كتالوج</strong>؛ قرص exFAT يضم 170 ألف صورة يفتح خلال ~2 ثانية</td></tr>
<tr><td>تقليب RAW بالأسهم وفحص التركيز</td><td>تأخّر “جارٍ التحميل” ما لم تكتمل معاينات 1:1</td><td>تقليب فوري لـ 26 صيغة RAW؛ <strong>اضغط باستمرار على <kbd>0</kbd> لفحص العين عند 100%</strong></td></tr>
<tr><td>كشف اللقطات المتتالية والعيون المغلقة</td><td>مراجعة وتكبير يدوي لقطة بلقطة</td><td><strong>Apple Vision محليًا دون إنترنت</strong> يجمع اللقطات المتتالية ويميّز العيون المغلقة والصور المهتزّة</td></tr>
<tr><td>تقييم النجوم والتصنيفات اللونية</td><td>تُحفظ داخل الكتالوج ما لم تكتب XMP يدويًا</td><td><strong>تُكتب فوريًا في ملفات <code>.xmp</code> الجانبية القياسية</strong> ووسوم Finder؛ عند استيراد 3★+ فقط تصل التقييمات والألوان كاملة</td></tr>
<tr><td>تصفية النجوم والألوان المتعدّدة</td><td>شريط تصفية كامل (<code>≥</code> / <code>≤</code> / <code>=</code>)</td><td>يضيف Workbench <strong>أزرار اختيار متعدّد <code>★1–★5</code></strong> (مثل تصدير <code>1★ + 2★</code> معًا)، و<code>≤ N★</code> المقيّمة مع الألوان</td></tr>
<tr><td>معاينات سريعة وكولاج للعميل</td><td>التبديل الثقيل بين وحدتي Develop وPrint</td><td><strong>24 فلتر فيلم (8 مجانية) + Black Mist وVignette</strong> و<strong>استوديو كولاج</strong> محلي (مقاسات بكسل مخصّصة، أقنعة متّجهة، قوالب)</td></tr>
<tr><td>التكلفة</td><td>اشتراك Adobe شهري مستمر</td><td>العارض + نجوم XMP + 8 فلاتر مجانًا (MIT)؛ Pro بدفعة واحدة $12.99</td></tr>
</tbody>
</table>

<h2>سير عمل رشيق من 3 خطوات لمصوّري الأفراح والجلسات</h2>
<ol>
<li><strong>افرز الصور مباشرة من القرص الخارجي SSD:</strong> افتح مجلد الجلسة في Flipic Lens (أو في مساحة العمل <kbd>⌥⌘B</kbd>)، اضغط باستمرار على <kbd>0</kbd> للتأكّد من حدة العين، قيّم بالمفاتيح <kbd>1</kbd>–<kbd>5</kbd> (مع تراجع زمني <kbd>⌘Z</kbd>)، صنّف بالألوان <kbd>6</kbd>–<kbd>9</kbd>، وشغّل وضع التنظيف المحلي للقطات المتتالية.</li>
<li><strong>سلّم عينات أولية في اليوم نفسه:</strong> اضغط <kbd>⇧F</kbd> لمعاينة 24 فلتر فيلم (مع Black Mist وVignette بالمعالج الرسومي) أو أرسل اللقطات المختارة إلى استوديو الكولاج لتجهيز صفحات مجمّعة وإطارات EXIF فورًا.</li>
<li><strong>استورد اللقطات الناجحة فقط إلى Lightroom Classic:</strong> رشّح صور 3★ فأكثر ثم اضغط <kbd>⌘E</kbd> أو صدّر المختارات مع ملفات <code>.xmp</code> الخاصة بها. سينخفض حجم كتالوج Lightroom بنسبة 70–85% ويصبح أسرع بوضوح.</li>
</ol>

<figure><img class="shot" src="{{SHOTS}}pro-workbench-en.webp" alt="مساحة العمل Flipic Lens Pro Workbench: إدارة عدّة مجلدات وتصفية النجوم والألوان وشريط المصغّرات وبطاقة EXIF الجانبية" width="1600" height="992" loading="lazy"><figcaption>افرز الجلسات مباشرة من الأقراص الخارجية مع نجوم وألوان XMP متزامنة قبل فتح Lightroom أصلًا</figcaption></figure>

<p>لمقارنات إضافية مع أدوات الفرز المتخصّصة، طالع <a href="/ar/guides/photo-mechanic-alternative-mac/">Photo Mechanic مقابل Flipic Lens</a> و<a href="/ar/guides/fastrawviewer-alternative-mac/">FastRawViewer مقابل Flipic Lens</a> ودليل <a href="/ar/guides/cull-before-lightroom/">الفرز قبل Lightroom</a>.</p>""",
            "faq": [
                (
                    "هل يقرأ Lightroom Classic النجوم والتصنيفات اللونية المكتوبة في Flipic Lens؟",
                    "نعم. يكتب Flipic Lens بيانات XMP وفق معيار Adobe القياسي (ملف .xmp جانبي بنفس الاسم لملفات RAW دون المساس بالأصل، وXMP مدمج لصور JPEG وHEIC)، فيتعرّف عليها Lightroom Classic وBridge وCapture One تلقائيًا.",
                ),
                (
                    "هل يمنع الفرز المسبق في Flipic Lens تضخّم كتالوج Lightroom فعليًا؟",
                    "نعم. بدل استيراد 3,000 ملف RAW وتوليد غيغابايت من معاينات 1:1 للقطات ستُحذف لاحقًا، تستورد فقط 200 إلى 400 صورة ناجحة ستعالجها فعلًا.",
                ),
                (
                    "هل أحتاج إلى شراء Pro لاستخدام Flipic Lens في الفرز قبل Lightroom؟",
                    "لا. تصفّح RAW في المجلدات، والتكبير 100% بمفتاح 0، ونجوم XMP (1–5)، والألوان (6–9)، وطبقات H/J/K/A، ووضع التنظيف، والتصدير المصفّى كلها مجانية ومفتوحة المصدر. وتضيف نسخة Pro ($12.99 دفعة واحدة) شبكة المشاريع Workbench والمقارنة حتى 9 صور والكولاج الحر.",
                ),
            ],
        },
        {
            "path": "/ar/guides/apolloone-alternative/",
            "title": "مقارنة ApolloOne مقابل Flipic Lens: أيهما أفضل لصور ماك؟",
            "short": "ApolloOne مقابل Flipic Lens",
            "desc": "مقارنة شاملة بين ApolloOne وFlipic Lens على macOS: المزايا المجانية، 26 صيغة RAW، نقطة AF، H/J/K/A، 24 فلتر فيلم مع LUT، الكولاج وسعر الدفعة الواحدة.",
            "summary": "مقارنة مباشرة بين عارضَين أصليَين وسريعَين للماك: أين يتفوّق ApolloOne وأين يقدّم Flipic Lens قيمة أكبر بلا قيود.",
            "updated": "2026-12-28",
            "published": "2026-12-28",
            "title_suffix": False,
            "body": """<p>عند البحث عن عارض صور أصلي وسريع لملفات RAW على macOS، غالبًا ما يوضع <strong>ApolloOne</strong> و<strong>Flipic Lens</strong> في مقارنة مباشرة. فكلاهما تطبيق ماك أصلي يقرأ المجلدات دون استيراد أو كتالوج، ويعرض نقطة التركيز التلقائي AF المسجّلة من الكاميرا، ويكتب تقييمات XMP المتوافقة مع Lightroom.</p>
<p>لكن بعد تجربة عملية ليومين، تظهر فروق واضحة جدًا في <strong>حدود النسخة المجانية، وبساطة الواجهة، والأدوات الإنتاجية الإضافية</strong> مثل فلاتر الفيلم وملفات 3D LUT واستوديو الكولاج وكشف العيون المغلقة محليًا.</p>

<h2>مقارنة ApolloOne مقابل Flipic Lens</h2>
<table>
<thead><tr><th>معيار المقارنة</th><th>ApolloOne</th><th>Flipic Lens</th></tr></thead>
<tbody>
<tr><td>حدود النسخة المجانية</td><td>عرض أساسي مجاني، بينما تتطلّب أدوات RAW وEXIF/IPTC والمقارنة والتحرير السريع ترقية Max المدفوعة</td><td><strong>العارض و26 RAW وطبقات H/J/K/A و8 فلاتر والكولاج القياسي وإطار EXIF والتحويل الجماعي وOCR ووضع التنظيف مجانية (MIT)</strong></td></tr>
<tr><td>فحص التركيز ونقطة AF</td><td>يعرض نقطة AF من الكاميرا وتكبير سريع</td><td><strong>اضغط باستمرار على <kbd>0</kbd> لتكبير 100% تحت المؤشر</strong> + <kbd>H/J/K/A</kbd> مجانًا (هيستوغرام، زيبرا، تحديد تركيز، نقطة AF)</td></tr>
<tr><td>الأقراص الخارجية والمجلدات الضخمة</td><td>سريع بالاعتماد على تخزين المصغّرات المؤقت</td><td>محسّن لأقراص exFAT الخارجية: <strong>170 ألف صورة تفتح في ~2 ثانية</strong> مع حفظ عدّادات النجوم</td></tr>
<tr><td>فلاتر الفيلم وملفات <code>.cube</code> LUT</td><td>لا يضم نظام فلاتر فيلم مدمجًا أو معاينة 3D LUT</td><td><strong>24 فلتر فيلم (8 مجانية) + Black Mist وVignette بالمعالج الرسومي + استيراد LUTs 3D <code>.cube</code></strong></td></tr>
<tr><td>الكولاج والألبومات متعدّدة الصفحات</td><td>طباعة ورقة مصغّرات أساسية فقط</td><td><strong>استوديو كولاج</strong> محلي: الشبكة والشريط مجانًا؛ وPro يضيف اللوحة الحرة والمقاسات بالبكسل والأقنعة المتّجهة وقوالب <code>.flipiclayout</code></td></tr>
<tr><td>العيون المغلقة واللقطات المتتالية</td><td>Auto-Stack وFocus Score (لا يذكر كشف العيون المغلقة)</td><td><strong>وضع التنظيف المحلي (Apple Vision)</strong> يجمع اللقطات المتتالية والمكرّرة والعيون المغلقة والصور المهتزّة مجانًا</td></tr>
<tr><td>تحرير IPTC والـ HDR</td><td><strong>نقطة قوّة:</strong> تحرير كامل لبيانات IPTC والكلمات المفتاحية وعرض HDR وQuick Edit</td><td>يعرض EXIF/IPTC وعداد الغالق؛ يركّز على الفرز والقص بلا فقدان والفلاتر والتسليم السريع</td></tr>
<tr><td>السعر والتوزيع</td><td>اشتراك أو ترخيص Max داخل متجر ماك (بدءًا من ~$29+)</td><td>الموقع الرسمي (موثّق من Apple) ومتجر ماك؛ Pro <strong>دفعة واحدة $12.99</strong> (تجربة 7 أيام)</td></tr>
</tbody>
</table>

<h2>أيهما تختار لجهازك؟</h2>
<ul>
<li><strong>اختر ApolloOne</strong> إذا كنت تعتمد على تحرير الكلمات المفتاحية الهرمية وحقول IPTC داخل العارض نفسه، أو تحتاج إلى عرض وتصدير HDR مدمج وتعديل سريع داخل الأداة.</li>
<li><strong>اختر Flipic Lens</strong> إذا كنت تريد <strong>نسخة مجانية مفتوحة المصدر بلا قيود على أدوات الفرز الأساسية (H/J/K/A و26 صيغة RAW وXMP ووضع التنظيف)</strong>، وتفضّل واجهة macOS نظيفة مع <strong>24 فلتر فيلم وملفات <code>.cube</code> LUT واستوديو كولاج وإطارات EXIF</strong> داخل تطبيق واحد خفيف بحجم ~17 ميغابايت.</li>
</ul>

<figure><img class="shot" src="{{SHOTS}}pro-compare-en.webp" alt="مقارنة متزامنة لعدّة صور في Flipic Lens Pro Workbench مع لوحة EXIF الجانبية" width="1600" height="992" loading="lazy"><figcaption>تصفّح ومقارنة متزامنة حتى 9 صور وفلاتر فيلم وكولاج داخل تطبيق ماك أصلي واحد</figcaption></figure>

<p>انظر أيضًا: <a href="/ar/guides/fastrawviewer-alternative-mac/">بديل FastRawViewer على ماك</a> و<a href="/ar/guides/compare-photos-side-by-side-mac/">مقارنة الصور جنبًا إلى جنب على ماك</a>.</p>""",
            "faq": [
                (
                    "هل يعرض كلّ من ApolloOne وFlipic Lens نقطة التركيز التلقائي AF من الكاميرا؟",
                    "نعم. في Flipic Lens يكفي الضغط على A لإظهار مربّع التركيز التلقائي المسجّل من الكاميرا مجانًا تمامًا، إلى جانب الهيستوغرام (H) والزيبرا (J) وتحديد التركيز (K).",
                ),
                (
                    "هل تتوافق تقييمات النجوم بين Flipic Lens وApolloOne وLightroom؟",
                    "تتوافق بالكامل. تعتمد البرامج الثلاثة معيار Adobe XMP لتقييمات 1–5 نجوم والتصنيفات اللونية، مع ملفات .xmp جانبية لملفات RAW.",
                ),
                (
                    "هل يتطلّب Flipic Lens Pro اشتراكًا شهريًا مثل بعض خطط ApolloOne؟",
                    "لا. النواة الأساسية مجانية ومفتوحة المصدر (MIT)، أمّا ترقية Pro فبسعر $12.99 دفعة واحدة مدى الحياة مع تجربة كاملة مجانية لـ 7 أيام دون بطاقة.",
                ),
            ],
        },
        {
            "path": "/ar/guides/cube-lut-preview-photos-mac/",
            "title": "معاينة 24 فلتر فيلم وملفات 3D LUT .cube على ماك فورًا",
            "short": "24 فلتر فيلم وملفات .cube LUT",
            "desc": "عاين 24 فلتر فيلم (8 مجانية) مع Black Mist والـ Vignette بالمعالج الرسومي وملفات 3D LUT .cube فورًا في العارض والورك بنش والكولاج دون تعديل الأصل.",
            "summary": "طبّق 24 مظهرًا سينمائيًا وفيلميًا مع تأثيرات Black Mist وVignette وملفات .cube 3D LUT مباشرة في جميع مساحات Flipic Lens 1.3.0 وصدّر دفعة واحدة.",
            "updated": "2026-12-28",
            "published": "2026-12-28",
            "title_suffix": False,
            "body": """<p>إذا كنت تحتفظ بوصفات أفلام Fujifilm أو مظاهر Sony أو ملفات <code>.cube</code> من DaVinci Resolve وتريد اختبارها على مجلد صور كامل على ماك — أو تصدير مجموعة صور بنفس الطابع اللوني — فغالبًا ما تضطر لتحويلها إلى ملفات تعريف في Lightroom أو فتح الصور واحدة تلو الأخرى في Photoshop.</p>
<p>في <a href="/ar/">Flipic Lens</a> 1.3.0، اضغط <kbd>⇧F</kbd> لفتح لوحة <strong>24 فلتر فيلم وأسلوب</strong> بالإضافة إلى استيراد <strong>ملفات 3D LUT بصيغة <code>.cube</code></strong> مع معاينة حيّة أثناء تقليب الجلسة كاملةً، دون المساس بالملفات الأصلية.</p>

<figure><img class="shot" src="{{SHOTS}}film-en.webp" alt="لوحة 24 فلتر فيلم وأسلوب في Flipic Lens مع منزلقات القوة وBlack Mist وVignette والحبيبات والهالة" width="1600" height="992" loading="lazy"><figcaption>اضغط ⇧F لمقارنة عينات حيّة للصورة الحالية؛ ويبقى المظهر نشطًا بسلاسة أثناء التنقّل بين كل صور الجلسة</figcaption></figure>

<h2>24 فلترًا في 5 فئات + مؤثّرات بصرية بالمعالج الرسومي + 3D LUT .cube</h2>
<table>
<thead><tr><th>الميزة (Flipic Lens 1.3.0)</th><th>النسخة المجانية (MIT)</th><th>Flipic Lens Pro ($12.99 دفعة واحدة)</th></tr></thead>
<tbody>
<tr><td>الفلاتر المدمجة (5 فئات)</td><td><strong>8 فلاتر مجانية</strong> تغطّي الفئات الخمس جميعها (بورتريه، فيلم، ريترو، سينما، أبيض وأسود)</td><td><strong>جميع الـ 24 فلترًا</strong> المدمجة مفتوحة بالكامل</td></tr>
<tr><td>المؤثّرات البصرية بالمعالج الرسومي</td><td>القوة (Strength)، <strong>Black Mist</strong>، <strong>Vignette</strong>، الحبيبات (Grain) والهالة (Halation)</td><td>التحكّم الكامل بجميع المنزلقات في الزمن الحقيقي</td></tr>
<tr><td>استيراد <code>.cube</code> 3D LUT مخصّصة</td><td>متاحة ضمن التجربة الكاملة لـ 7 أيام</td><td><strong>استيراد غير محدود لملفات <code>.cube</code></strong> (جداول 17 و33 و64 و65 نقطة؛ الجداول الأكبر من 64 تُعاد معايرتها تلقائيًا)</td></tr>
<tr><td>العمل عبر كل مساحات التطبيق</td><td>العارض الرئيسي والكولاج القياسي</td><td><strong>العارض، ومساحة العمل Workbench</strong> (الشبكة والفردي والشريط والمقارنة) و<strong>استوديو الكولاج</strong></td></tr>
<tr><td>التحكّم داخل الكولاج</td><td>تطبيق الفلتر على الصفحة</td><td><strong>فلتر للصفحة كاملة، “تطبيق على كل الصفحات”، أو تخصيص/إبقاء الأصل لكل صورة على حدة</strong></td></tr>
</tbody>
</table>

<h2>خطوات المعاينة الحيّة والتصدير الجماعي دون تعديل الأصل</h2>
<ol>
<li>افتح مجلد صور JPG أو RAW في Flipic Lens ثم اضغط <kbd>⇧F</kbd> لفتح لوحة فلاتر الفيلم والأسلوب.</li>
<li>اختر واحدًا من الـ 24 فلترًا المصنّفة (<strong>بورتريه، فيلم، ريترو، سينما، أبيض وأسود</strong>) أو استورد ملف <code>.cube</code> الخاص بك، واضبط القوة و<strong>Black Mist</strong> و<strong>Vignette</strong> والحبيبات والهالة.</li>
<li>تنقّل بين صور الجلسة بمفاتيح <kbd>←</kbd> <kbd>→</kbd> مع بقاء الفلتر مفعّلًا. اضغط باستمرار على <kbd>\\</kbd> لرؤية الأصل فورًا، و<kbd>G</kbd> لتفعيل/تعطيل التأثير، و<kbd>,</kbd> / <kbd>.</kbd> للتبديل السريع بين الفلاتر.</li>
<li>لحفظ صورة واحدة اختر <strong>حفظ نسخة…</strong> (مع الحفاظ على EXIF وGPS والتعليقات)، أو طبّق الفلتر أو ملف <code>.cube</code> على مجلد كامل عبر التصدير (<kbd>⌘S</kbd>) أو التحويل الجماعي (<kbd>⇧⌘C</kbd>) أو إعدادات التصدير المسبقة في Pro (<kbd>⌥⌘1–⌥⌘9</kbd>).</li>
</ol>

<p>كما يمكنك دمج أي فلتر فيلم أو ملف <code>.cube</code> مع <a href="/ar/guides/exif-photo-frame-mac/">إطار بيانات EXIF (<kbd>⇧B</kbd>)</a> والعلامة المائية أو صفحات <a href="/ar/guides/mac-photo-collage-maker-grid-freeform/">استوديو الكولاج على ماك</a> في عملية تصدير واحدة.</p>""",
            "faq": [
                (
                    "ما أحجام ملفات 3D LUT .cube المدعومة، وهل يتم تعديل الصور الأصلية؟",
                    "تعمل ملفات .cube ثلاثية الأبعاد القياسية بمقاسات 17 و33 و64 و65 نقطة مباشرةً، وتُعاد معايرة الجداول الأكبر من 64 بسلاسة. المعاينة غير متلفة بنسبة 100% ولا تعدّل أبدًا ملفات RAW أو JPEG الأصلية.",
                ),
                (
                    "كم عدد فلاتر الفيلم المجانية في Flipic Lens 1.3.0؟",
                    "توفّر النسخة المجانية 8 فلاتر فيلم تغطّي الفئات الخمس (بورتريه، فيلم، ريترو، سينما، أبيض وأسود) مع منزلقات القوة وBlack Mist وVignette والحبيبات والهالة. وتفتح نسخة Pro ($12.99 دفعة واحدة مع تجربة 7 أيام) جميع الـ 24 فلترًا واستيراد ملفات .cube المخصّصة.",
                ),
                (
                    "هل تُطبّق الفلاتر على الفيديوهات أو صور GIF المتحرّكة أو صور HDR؟",
                    "لا. يتخطّى Flipic Lens تلقائيًا مقاطع الفيديو والصور المتحرّكة وصور HDR لتفادي أي تشوّه أو اقتصاص في الفضاء اللوني.",
                ),
            ],
        },
        {
            "path": "/ar/guides/check-focus-histogram-zebra-mac/",
            "title": "فحص التركيز 100% والهيستوغرام والزيبرا ونقطة AF على ماك",
            "short": "التركيز والهيستوغرام ونقطة AF",
            "desc": "تحقّق من حدة التركيز 100% بمفتاح 0 مع هيستوغرام RGB (H) وخطوط الزيبرا (J) وتحديد التركيز (K) ونقطة AF من الكاميرا (A) مجانًا قبل Lightroom على ماك.",
            "summary": "أجرِ فحصًا تقنيًا كاملًا للتعريض والحدة مباشرة داخل مجلد الصور على ماك بمفاتيح 0 وH/J/K/A مجانًا قبل استيراد الصور إلى Lightroom.",
            "updated": "2026-12-28",
            "published": "2026-12-28",
            "title_suffix": False,
            "body": """<p>الاعتماد على المصغّرات وحدها أثناء فرز جلسة تصوير يسمح بمرور لقطات ضبابية قليلًا أو إضاءات ساطعة محترقة غير قابلة للاسترجاع إلى كتالوج التعديل. وفي <a href="/ar/">Flipic Lens</a> يمكنك إجراء فحص تقني شامل مباشرة داخل مجلد البطاقة أو القرص الخارجي باستخدام مفتاح <kbd>0</kbd> وأربع طبقات فحص مجانية بضغطة مفتاح واحدة: <kbd>H</kbd> و<kbd>J</kbd> و<kbd>K</kbd> و<kbd>A</kbd>.</p>

<figure><img class="shot" src="{{SHOTS}}inspect-suite-en.webp" alt="أدوات الفحص المجانية في Flipic Lens: هيستوغرام RGB، خطوط زيبرا حمراء للإضاءات الساطعة، تحديد تركيز سماوي ومربّع نقطة AF الأخضر" width="1600" height="992" loading="lazy"><figcaption>هيستوغرام RGB حي (H)، وخطوط زيبرا للاقتصاص (J)، وتحديد التركيز السماوي (K)، ونقطة التركيز التلقائي من الكاميرا (A) مباشرة على مجلد الصور</figcaption></figure>

<h2>اختصارات الفحص التقني المجانية داخل العارض</h2>
<table>
<thead><tr><th>المفتاح</th><th>الأداة / الطبقة</th><th>كيف تساعدك أثناء الفرز</th></tr></thead>
<tbody>
<tr><td>الضغط المطوّل <kbd>0</kbd></td><td>عدسة تركيز 100% تحت المؤشر</td><td>تكبّر الصورة فورًا إلى 100% في موضع المؤشر تمامًا (العين أو التفاصيل الدقيقة)، وعند الإفلات تعود الصورة لملء النافذة.</td></tr>
<tr><td><kbd>H</kbd></td><td>هيستوغرام RGB والإضاءة الحي</td><td>يعرض منحنيات RGB والإضاءة مع نسب مئوية دقيقة لاقتصاص الظلال (<code>S %</code>) والإضاءات الساطعة (<code>H %</code>) كي لا يخدعك سطوع الشاشة.</td></tr>
<tr><td><kbd>J</kbd></td><td>خطوط زيبرا للإضاءات والظلال</td><td>تلوّن الإضاءات المحترقة بخطوط حمراء مائلة والظلال المقطوعة بالأزرق لاكتشاف تفاصيل فستان الزفاف أو السماء أو الثلج فورًا.</td></tr>
<tr><td><kbd>K</kbd></td><td>تحديد التركيز (Focus Peaking)</td><td>يبرز أكثر الحواف حدةً وتباينًا باللون السماوي لتعرف بسرعة عبر اللقطات المتتالية إن كان التركيز على العين أم الأذن أم الخلفية.</td></tr>
<tr><td><kbd>A</kbd></td><td>مربّع نقطة التركيز التلقائي AF</td><td>يعرض مربّع التركيز التلقائي الذي سجّلته الكاميرا لحظة التصوير للتفريق بين خطأ التركيز واهتزاز الحركة.</td></tr>
</tbody>
</table>

<h2>بيانات نقطة AF المدعومة (مع بقاء المحاذاة عند التدوير)</h2>
<p>يقرأ Flipic Lens بيانات AF القياسية والخاصة بالشركات المصنّعة مباشرة من ترويسة الملف دون تعديله، مع الحفاظ على دقة تطابق جميع الطبقات حتى عند تدوير الصورة 90°:</p>
<ul>
<li>معيار EXIF القياسي <code>SubjectArea</code></li>
<li>بيانات XMP <code>mwg-rs:Regions</code></li>
<li>بيانات MakerNotes لكاميرات Sony (موضع التركيز <code>0x2027</code>)</li>
<li>بيانات MakerNotes لكاميرات Fujifilm (إحداثيات بكسل التركيز <code>0x1023</code>)</li>
</ul>

<h2>ادمج الفحص مع المقارنة المتزامنة وتقييمات XMP</h2>
<ul>
<li><strong><kbd>A</kbd> مع الضغط المطوّل على <kbd>0</kbd>:</strong> حدّد موقع مربّع AF الأخضر، وجّه المؤشر فوقه واضغط باستمرار على <kbd>0</kbd> للتأكّد من الحدة الحقيقية عند 100%.</li>
<li><strong>المقارنة المجانية <kbd>C</kbd> و<kbd>⇧C</kbd>:</strong> ضع صورتين أو 4 صور جنبًا إلى جنب بتكبير وتحريك متزامنين. وفي <a href="/ar/pro/">مساحة عمل Pro Workbench</a> يمكنك مقارنة حتى 9 صور معًا مع بطاقة EXIF وهيستوغرام RGB يتبعان الصورة النشطة.</li>
<li><strong>بلا أي بطء عند التقليب السريع:</strong> تعمل حسابات الهيستوغرام والزيبرا وتحديد التركيز بشكل غير متزامن خارج الخيط الرئيسي، وتُلغى الإطارات القديمة فورًا مع استمرار التقليب بالأسهم.</li>
</ul>

<p>راجع أيضًا: <a href="/ar/guides/view-raw-files-mac/">طريقة عرض ملفات RAW بسرعة على ماك</a> و<a href="/ar/guides/compare-photos-side-by-side-mac/">مقارنة الصور المتشابهة جنبًا إلى جنب</a>.</p>""",
            "faq": [
                (
                    "هل الهيستوغرام (H) والزيبرا (J) وتحديد التركيز (K) ونقطة AF (A) مجانية؟",
                    "نعم. جميع طبقات الفحص الأربع داخل العارض إضافةً إلى عدسة التكبير 100% بمفتاح 0 مجانية بالكامل ضمن النواة مفتوحة المصدر (MIT) لـ Flipic Lens.",
                ),
                (
                    "هل تعمل هذه الأدوات مع ملفات RAW دون تعديل الملف؟",
                    "نعم. تُحسب طبقات الهيستوغرام والزيبرا وتحديد التركيز حيًا من الصورة المعروضة، بينما تقرأ نقطة AF بيانات EXIF وMakerNotes لـ Sony وFujifilm مباشرة من ترويسة RAW دون المساس بالملف.",
                ),
                (
                    "لماذا لا يظهر مربّع AF عند الضغط على A في بعض الصور؟",
                    "اللقطات المصوّرة بالتركيز اليدوي أو بعض طرازات الكاميرات أو الصور المصدّرة التي أُزيلت منها بيانات MakerNotes لا تتضمّن إحداثيات AF. في هذه الحالة لا يخمن Flipic Lens موقعًا عشوائيًا؛ استخدم تحديد التركيز (K) والضغط المطوّل على 0 عند 100% بدلًا من ذلك.",
                ),
            ],
        },
    ],
}
