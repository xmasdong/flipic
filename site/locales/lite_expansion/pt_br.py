"""Brazilian Portuguese (pt-BR) expansion of 10 high-intent competitor & feature guides."""

GUIDES_ADD = {
    "pt-br": [
        {
            "path": "/pt-br/guides/irfanview-for-mac/",
            "title": "IrfanView para Mac (2026): 3 melhores alternativas nativas e grátis",
            "short": "IrfanView para Mac: alternativas",
            "desc": "Não existe DMG oficial do IrfanView para macOS. Compare Flipic Lens (setas, EXIF, conversão em lote), qView e XnView MP — apps nativos e gratuitos no Mac.",
            "summary": "Escolha um visualizador nativo conforme o seu jeito de navegar, redimensionar ou converter fotos",
            "published": "2026-12-25",
            "updated": "2026-12-25",
            "title_suffix": True,
            "body": """<p><strong>Não existe IrfanView nativo para Mac.</strong> O <a href="https://www.irfanview.com/faq.htm">FAQ do IrfanView</a> explica como rodar a versão de Windows por meio de uma camada de compatibilidade. Se você depende de um plug-in exclusivo do Windows, vale conferir essa opção primeiro.</p>
<h2>Qual app para Mac combina com o seu uso do IrfanView?</h2>
<ul><li><a href="/pt-br/">Flipic Lens</a> abre a pasta inteira a partir de uma única foto, amplia no ponto do cursor e converte imagens em lote. O visualizador e o conversor em lote são gratuitos no macOS 12 ou posterior, em Apple Silicon e Intel.</li>
<li><a href="https://interversehq.com/qview/">qView</a> é uma escolha minimalista para ver fotos uma a uma em uma janela limpa, sem distrações.</li>
<li><a href="https://www.xnview.com/en/xnviewmp/">XnView MP</a> reúne navegador de miniaturas, organização de arquivos e processamento em lote no Mac e no Windows.</li></ul>
<h2>Teste a navegação com as setas no Mac</h2>
<p>Use os botões ou as teclas de seta abaixo para testar a tira de miniaturas do Flipic Lens. No app, clique com o botão direito em uma foto no Finder, escolha Abrir com › Flipic Lens e use <kbd>←</kbd> <kbd>→</kbd> para passar as imagens. Role para dar zoom ou segure <kbd>0</kbd> para conferir um detalhe a 100%.</p>
<div class="paging-demo" role="group" tabindex="0" aria-label="Flipic Lens · Anterior / Próxima">
    <div class="frame" id="frame" data-total="8" data-base="{{SHOTS}}" data-alt="Flipic Lens exibindo a foto {n} em uma pasta"><img class="on" src="{{SHOTS}}browse-01.webp" alt="Flipic Lens exibindo a foto 1 em uma pasta" width="1440" height="900" loading="lazy"></div>
    <div class="deck">
      <span class="hint-keys">Esta é a janela real do Flipic Lens. Aperte <kbd>←</kbd><kbd>→</kbd> no teclado para avançar</span>
      <span class="keys">
        <button type="button" data-step="-1" aria-label="Anterior"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="m15 18-6-6 6-6"/></svg></button>
        <span class="count" id="count" aria-live="polite">1 / 8</span>
        <button type="button" data-step="1" aria-label="Próxima"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="m9 18 6-6-6-6"/></svg></button>
      </span>
    </div>
  </div>
<h2>Redimensionar e converter fotos em lote</h2>
<p>Selecione várias imagens, pressione <kbd>⇧⌘C</kbd> para abrir <strong>Converter formato em lote</strong> e escolha o formato e o tamanho de saída. Comece usando uma pasta de destino nova para comparar o resultado com os originais. Veja também como <a href="/pt-br/guides/batch-convert-heic-to-jpg-mac/">converter HEIC para JPG em lote no Mac</a>.</p>
<p>Para definir o visualizador padrão e ajustar o zoom, confira o guia de <a href="/pt-br/guides/mac-photo-viewer-like-windows/">visualizador de fotos no Mac igual ao Windows</a>. Para outras opções, veja os <a href="/pt-br/guides/open-source-image-viewers-mac/">visualizadores de imagens de código aberto para Mac</a>.</p>""",
            "howto": [],
            "faq": [
                (
                    "Posso baixar um arquivo DMG do IrfanView para macOS?",
                    "O IrfanView é distribuído apenas como programa para Windows. Flipic Lens, qView e XnView MP oferecem downloads nativos para Mac.",
                ),
            ],
        },
        {
            "path": "/pt-br/guides/fastrawviewer-alternative-mac/",
            "title": "Alternativa ao FastRawViewer no Mac: FastRawViewer vs Flipic Lens",
            "short": "FastRawViewer vs Flipic Lens",
            "desc": "O FastRawViewer lê os dados RAW do sensor para histograma, exposição e foco. O Flipic Lens é uma alternativa gratuita no Mac para navegar pastas, dar estrelas e selecionar fotos.",
            "summary": "Análise de dados RAW no FastRawViewer, seleção rápida de pastas no Flipic Lens",
            "published": "2026-12-25",
            "updated": "2026-12-25",
            "title_suffix": True,
            "body": """<p>Escolha o FastRawViewer se você precisa avaliar os dados RAW direto do sensor antes da demosaicagem: histograma RAW real, margem de recuperação nas altas luzes, Shadow Boost e checagem de compensação de exposição. Escolha o <a href="/pt-br/">Flipic Lens</a> se busca uma alternativa ao FastRawViewer no Mac mais leve e gratuita, com histograma RGB de exibição (<kbd>H</kbd>), recorte de luzes/sombras (<kbd>J</kbd>), focus peaking (<kbd>K</kbd>), ponto AF da câmera (<kbd>A</kbd>), comparação lado a lado sincronizada, estrelas e etiquetas de cor em XMP, Modo limpeza e cache em SSD para HDs externos. Os dois convivem bem no mesmo fluxo: FastRawViewer para checar margem de altas luzes no RAW e Flipic Lens para a seleção geral do ensaio.</p>
<table><thead><tr><th></th><th>FastRawViewer</th><th>Flipic Lens</th></tr></thead><tbody><tr><td>Modelo de preço</td><td>Licença paga</td><td>Grátis; Pro opcional em pagamento único</td></tr><tr><td>Importação ou biblioteca</td><td>Sem catálogo; lê pastas direto</td><td>Sem importação e sem catálogo; lê a pasta</td></tr><tr><td>RAW e inspeção</td><td>Decodifica dados RAW do sensor; histograma RAW real, Shadow Boost, canais separados, focus peaking</td><td>Abre RAW de câmera; <kbd>0</kbd> amplia para 100%; histograma RGB (<kbd>H</kbd>), zebras (<kbd>J</kbd>), focus peaking (<kbd>K</kbd>), ponto AF (<kbd>A</kbd>)</td></tr><tr><td>Estrelas e etiquetas</td><td>Estrelas e etiquetas em sidecars XMP</td><td>1–5 estrelas e etiquetas de cor em XMP padrão; RAW usa arquivo sidecar <code>.xmp</code> com o mesmo nome</td></tr><tr><td>Comparação lado a lado</td><td>Grade e visualização individual; comparação dupla sincronizada não listada no site</td><td><kbd>C</kbd> para duas fotos, <kbd>⇧C</kbd> para quatro, zoom sincronizado</td></tr><tr><td>Olhos fechados / tremidas / sequências</td><td>Não listado no site oficial</td><td>Sim: Modo limpeza agrupa sequências, duplicatas, olhos fechados e fotos tremidas localmente no Mac</td></tr><tr><td>Plataforma</td><td>macOS e Windows</td><td>macOS 12 ou posterior</td></tr><tr><td>Código aberto</td><td>Não</td><td>Sim, licença MIT</td></tr></tbody></table>
<h2>Onde o FastRawViewer é mais forte</h2>
<ul><li><strong>Dados RAW do sensor, não apenas a prévia embutida.</strong> Renderiza o RAW diretamente e calcula histograma e estatísticas reais antes do mapeamento de tons.</li><li><strong>Ferramentas de recuperação de exposição.</strong> Shadow Boost, visualização por canal e compensação de exposição ajudam a saber quantos pontos o revelador RAW ainda consegue recuperar.</li><li><strong>Fluxo RAW+JPEG multiplataforma.</strong> Roda tanto no macOS quanto no Windows sem precisar de catálogo.</li></ul>
<h2>Onde o Flipic Lens se encaixa melhor</h2>
<ul><li><strong>Navegação direta e inspeção no dia a dia.</strong> Dê um clique duplo em uma foto e use as setas; aperte <kbd>H</kbd> para histograma RGB, <kbd>J</kbd> para zebras de recorte, <kbd>K</kbd> para focus peaking, <kbd>A</kbd> para o ponto AF da câmera e <kbd>0</kbd> para zoom a 100% no ponto do cursor.</li><li><strong>Comparação sincronizada e cache para HD externo.</strong> <kbd>C</kbd> e <kbd>⇧C</kbd> comparam duas ou quatro fotos com zoom e arraste sincronizados; prévias de HDs externos ficam em cache no SSD interno do Mac.</li><li><strong>Estrelas e etiquetas de cor em XMP padrão.</strong> Notas de 1 a 5 estrelas e etiquetas de cor gravam em XMP padrão (sidecar para RAW proprietário); marcações <kbd>P</kbd> viram etiquetas do Finder.</li></ul>
<p><strong>Modo limpeza.</strong> Agrupamento gratuito e local de sequências parecidas, duplicatas, olhos fechados e fotos tremidas — você decide o que apagar.<br><strong>Pequeno, local e pronto para várias câmeras.</strong> Cerca de 17,2 MB, licença MIT no Mac; inclui exportação seletiva por formato RAW/JPG (CR3, ARW, JPG + <code>.xmp</code> opcional), barra de progresso ao vivo com Cancelar, etiquetas de cor 6–9 inclusive no teclado numérico, Desfazer (<kbd>⌘Z</kbd>) / Refazer (<kbd>⇧⌘Z</kbd>) cronológicos e abertura em menos de 1 s de pastas com 50.000 fotos em exFAT. O Pro é pagamento único com 7 dias de teste e adiciona a grade Mesa de trabalho (Workbench), filtros por tipo de arquivo, LUTs 3D <code>.cube</code> personalizadas e correspondência de lista de nomes enviada por clientes.</p>
<h2>Usando os dois juntos</h2>
<p>Abra um ensaio no FastRawViewer quando precisar de um histograma RAW pré-demosaicagem para confirmar se as altas luzes estouradas ainda têm recuperação. Use o Flipic Lens para a seleção mais ampla: avançar com as setas, conferir foco, dar estrelas, aplicar etiquetas de cor, filtrar por formato RAW e exportar as aprovadas com barra de progresso. Veja também como <a href="/pt-br/guides/view-raw-files-mac/">abrir arquivos RAW rapidamente no Mac</a>.</p>
<p>Veja todos os comparativos e guias em <a href="/pt-br/guides/">Guias do Flipic Lens para Mac</a>.</p>""",
            "howto": [],
            "faq": [
                (
                    "O FastRawViewer é gratuito?",
                    "Não. É uma licença paga com período de teste completo de 30 dias; consulte o site da LibRaw para os valores atuais.",
                ),
                (
                    "Qual a diferença entre o histograma do Flipic Lens e o do FastRawViewer?",
                    "O FastRawViewer calcula um histograma dos dados RAW do sensor antes do mapeamento de tons, mostrando a margem real de recuperação de altas luzes. O Flipic Lens gera um histograma RGB e de luminância rápido sobre a imagem renderizada (H), junto com zebras de recorte (J), focus peaking (K) e ponto AF da câmera (A).",
                ),
                (
                    "Posso usar FastRawViewer e Flipic Lens no mesmo fluxo?",
                    "Sim. Use o FastRawViewer para checagem de exposição no RAW do sensor e o Flipic Lens para navegação rápida, avaliações, marcações, exportação seletiva RAW/JPG e Modo limpeza.",
                ),
                (
                    "Ambos gravam avaliações e etiquetas em XMP?",
                    "Sim. Os dois gravam estrelas e etiquetas de cor no padrão XMP, usando arquivos sidecar .xmp com o mesmo nome para formatos RAW proprietários.",
                ),
            ],
        },
        {
            "path": "/pt-br/guides/xnview-mp-alternative-mac/",
            "title": "XnView MP no Mac vs Flipic Lens: qual visualizador escolher?",
            "short": "XnView MP vs Flipic Lens",
            "desc": "O XnView MP para Mac oferece centenas de formatos, ferramentas em lote e catálogo opcional. O Flipic Lens é um visualizador leve no Mac para pastas e seleção com estrelas XMP.",
            "summary": "XnView MP para variedade de formatos e lote; Flipic Lens para seleção rápida",
            "published": "2026-12-25",
            "updated": "2026-12-25",
            "title_suffix": True,
            "body": """<p>Escolha o XnView MP no Mac se você precisa de um visualizador e organizador multiplataforma com uma lista extensa de formatos, conversão em lote, renomeação em massa e catálogo opcional. Escolha o <a href="/pt-br/">Flipic Lens</a> se o seu objetivo principal é abrir uma pasta, passar as fotos com as setas, checar o foco e selecionar um ensaio sem gerenciar catálogo. Você pode manter o XnView MP para conversão e organização, e usar o Flipic Lens para a primeira triagem.</p>
<table><thead><tr><th></th><th>XnView MP</th><th>Flipic Lens</th></tr></thead><tbody><tr><td>Modelo de preço</td><td>Grátis para uso pessoal, educacional, público e sem fins lucrativos; licença paga para uso comercial</td><td>Grátis; Pro opcional em pagamento único</td></tr><tr><td>Importação ou biblioteca</td><td>Navegador de pastas; catálogo opcional</td><td>Sem importação e sem catálogo; lê a pasta</td></tr><tr><td>RAW</td><td>Visualiza RAW de câmera; não é um revelador RAW</td><td>Abre RAW de câmera; <kbd>0</kbd> amplia para 100% no cursor</td></tr><tr><td>Avaliação por estrelas</td><td>Sidecars XMP, compatível com Lightroom e Bridge</td><td>1 a 5 estrelas em XMP padrão; RAW usa sidecar <code>.xmp</code> com o mesmo nome</td></tr><tr><td>Comparação lado a lado</td><td>Comparar imagens (até 4 fotos)</td><td><kbd>C</kbd> para duas fotos, <kbd>⇧C</kbd> para quatro, zoom sincronizado</td></tr><tr><td>Olhos fechados / tremidas / sequências</td><td>Não listado no site oficial</td><td>Sim: Modo limpeza agrupa sequências, duplicatas, olhos fechados e fotos tremidas no Mac</td></tr><tr><td>Plataforma</td><td>macOS, Windows e Linux</td><td>macOS 12 ou posterior</td></tr><tr><td>Código aberto</td><td>Não</td><td>Sim, licença MIT</td></tr></tbody></table>
<h2>Onde o XnView MP é mais forte</h2>
<ul><li><strong>Amplitude de formatos.</strong> Abre uma lista enorme de imagens e arquivos RAW, além de PDF, DICOM e formatos menos comuns.</li><li><strong>Ferramentas em lote.</strong> Conversão em lote, renomeação em massa e módulo de processamento em lote compartilhado com o XnConvert.</li><li><strong>Multiplataforma e catálogo.</strong> Roda em macOS, Windows e Linux, com catálogo SQLite opcional para buscar avaliações, etiquetas, palavras-chave e metadados.</li></ul>
<p><strong>Comparação de imagens.</strong> Permite colocar até quatro imagens lado a lado na mesma tela.</p>
<h2>Onde o Flipic Lens se encaixa melhor</h2>
<ul><li><strong>Nenhum catálogo para manter.</strong> Abra a pasta e comece a passar com as setas; sem importação e sem banco de dados.</li><li><strong>Foco e comparação rápida.</strong> <kbd>0</kbd> amplia a 100% exatamente onde está o cursor; <kbd>C</kbd> e <kbd>⇧C</kbd> comparam duas ou quatro fotos com zoom e arraste sincronizados.</li><li><strong>Estrelas em XMP padrão.</strong> Notas de 1 a 5 estrelas gravam em sidecar <code>.xmp</code> para RAW proprietário; marcações <kbd>P</kbd> usam etiquetas do Finder.</li></ul>
<p><strong>Modo limpeza.</strong> Agrupamento local e gratuito de sequências parecidas, duplicatas, olhos fechados e fotos tremidas, sempre sob sua decisão.<br><strong>Leve, gratuito e local.</strong> Cerca de 17,2 MB, licença MIT no Mac. O Pro tem pagamento único com 7 dias de teste e adiciona a grade Mesa de trabalho (Workbench).</p>
<h2>Usando os dois juntos</h2>
<p>Use o XnView MP para converter formatos incomuns, renomear arquivos em lote, pesquisar no catálogo e trabalhar entre Mac, Windows e Linux. Use o Flipic Lens quando quiser entrar direto em uma pasta e fazer a triagem. Como os dois gravam estrelas em XMP, vale fazer a etapa de avaliação em apenas um deles para manter os arquivos sidecar organizados.</p>
<p>Confira outros comparativos na página de <a href="/pt-br/guides/">guias de visualizadores de fotos para Mac</a>.</p>""",
            "howto": [],
            "faq": [
                (
                    "O XnView MP é gratuito?",
                    "Sim para uso pessoal, educacional, público e sem fins lucrativos. Para uso comercial em empresas, exige licença paga.",
                ),
                (
                    "O XnView MP abre mais formatos que o Flipic Lens?",
                    "Sim. O XnView MP suporta uma lista muito ampla de formatos, incluindo PDF, DICOM e dezenas de formatos técnicos e RAW.",
                ),
                (
                    "Preciso usar o catálogo do XnView MP?",
                    "Não. Você pode navegar pelas pastas sem catálogo; ele é opcional e útil para pesquisas em acervos grandes.",
                ),
                (
                    "Posso usar XnView MP e Flipic Lens juntos no Mac?",
                    "Sim. Use o XnView MP para conversões e organização ampla, e o Flipic Lens para a seleção rápida por pasta.",
                ),
            ],
        },
        {
            "path": "/pt-br/guides/adobe-bridge-alternative-mac/",
            "title": "Alternativa ao Adobe Bridge no Mac: Bridge vs Flipic Lens para seleção",
            "short": "Bridge vs Flipic Lens",
            "desc": "O Adobe Bridge é um navegador gratuito com edição profunda de metadados e lote. O Flipic Lens é uma alternativa leve ao Adobe Bridge no Mac para abrir pastas e selecionar com as setas.",
            "summary": "Bridge para metadados e tarefas em lote; Flipic Lens para seleção rápida por pasta",
            "published": "2026-12-25",
            "updated": "2026-12-25",
            "title_suffix": True,
            "body": """<p>Escolha o Adobe Bridge se você precisa de um gerenciador gratuito de arquivos com edição completa de metadados, palavras-chave, coleções e ferramentas em lote dentro do ecossistema Adobe. Escolha o <a href="/pt-br/">Flipic Lens</a> se procura uma alternativa ao Adobe Bridge no Mac mais enxuta para abrir uma pasta, passar fotos com as setas, conferir foco e dar estrelas sem instalar a suíte Creative Cloud. Os dois funcionam bem juntos: Bridge para metadados e entregas em lote, Flipic Lens para a primeira triagem rápida.</p>
<table><thead><tr><th></th><th>Adobe Bridge</th><th>Flipic Lens</th></tr></thead><tbody><tr><td>Modelo de preço</td><td>Grátis</td><td>Grátis; Pro opcional em pagamento único</td></tr><tr><td>Importação ou biblioteca</td><td>Navegador de pastas; Photo Downloader opcional; sem catálogo obrigatório</td><td>Sem importação e sem catálogo; lê a pasta</td></tr><tr><td>RAW</td><td>Abre RAW no Adobe Camera Raw direto do Bridge</td><td>Abre RAW de câmera; <kbd>0</kbd> amplia para 100% no cursor</td></tr><tr><td>Avaliação por estrelas</td><td>Estrelas em metadados XMP</td><td>1 a 5 estrelas em XMP padrão; RAW usa sidecar <code>.xmp</code> com o mesmo nome</td></tr><tr><td>Comparação lado a lado</td><td>Grade e pré-visualização; comparação dupla sincronizada não listada no site</td><td><kbd>C</kbd> para duas fotos, <kbd>⇧C</kbd> para quatro, zoom sincronizado</td></tr><tr><td>Olhos fechados / tremidas / sequências</td><td>Não listado no site oficial</td><td>Sim: Modo limpeza agrupa sequências, duplicatas, olhos fechados e fotos tremidas no Mac</td></tr><tr><td>Plataforma</td><td>macOS e Windows</td><td>macOS 12 ou posterior</td></tr><tr><td>Código aberto</td><td>Não</td><td>Sim, licença MIT</td></tr></tbody></table>
<h2>Onde o Adobe Bridge é mais forte</h2>
<ul><li><strong>Metadados e gestão de acervo.</strong> Edita metadados IPTC/XMP, aplica palavras-chave, etiquetas e notas, e localiza arquivos com filtros, coleções e busca avançada.</li><li><strong>Adobe Camera Raw.</strong> Abre arquivos RAW direto no Camera Raw e conversa nativamente com Photoshop e o restante da Creative Cloud.</li><li><strong>Processamento em lote.</strong> Renomeação e exportação em lote, folhas de contato em PDF e envio para Adobe Stock ou Portfolio.</li></ul>
<h2>Onde o Flipic Lens se encaixa melhor</h2>
<ul><li><strong>Zero etapa de importação.</strong> Abra a pasta, dê um clique duplo na foto e passe com as setas. Não há catálogo para criar ou manter.</li><li><strong>Foco e comparação.</strong> Aperte <kbd>0</kbd> para ampliar a 100% sob o cursor; aperte <kbd>C</kbd> para duas fotos ou <kbd>⇧C</kbd> para quatro, com zoom e deslocamento sincronizados.</li><li><strong>Estrelas e marcações no próprio arquivo.</strong> Notas de 1 a 5 gravam em XMP padrão, com sidecar <code>.xmp</code> para RAW proprietário. Marcações <kbd>P</kbd> ficam como etiquetas do Finder.</li></ul>
<p><strong>Modo limpeza.</strong> Agrupa gratuitamente no seu Mac sequências parecidas, duplicatas, olhos fechados e fotos borradas. Nada é apagado até você clicar em Mover para o Lixo.<br><strong>Leve, local e ágil em HDs grandes.</strong> Cerca de 17,2 MB, licença MIT no Mac; abre pastas de 50.000 fotos em exFAT em menos de 1 segundo e pastas de 170.000 fotos na Mesa de trabalho em cerca de 2 s, com exportação seletiva RAW/JPG por formato, barra de progresso ao vivo com Cancelar e Desfazer (<kbd>⌘Z</kbd>) / Refazer (<kbd>⇧⌘Z</kbd>) cronológicos. O Pro é pagamento único com 7 dias de teste e inclui a grade de projetos Mesa de trabalho e filtros por tipo de arquivo.</p>
<h2>Usando os dois juntos</h2>
<p>Use o Bridge quando o trabalho envolver metadados, palavras-chave, Adobe Camera Raw ou entregas em lote. Use o Flipic Lens quando quiser abrir a mesma pasta — especialmente em um HD externo grande — e fazer a seleção sem importar nada. O Flipic Lens grava estrelas e etiquetas em XMP padrão e relê automaticamente notas alteradas no Bridge. Veja também como <a href="/pt-br/guides/cull-before-lightroom/">selecionar fotos antes do Lightroom</a> e <a href="/pt-br/guides/view-raw-files-mac/">abrir arquivos RAW rapidamente no Mac</a>.</p>
<p>Veja todos os comparativos em <a href="/pt-br/guides/">Guias do Flipic Lens</a>.</p>""",
            "howto": [],
            "faq": [
                (
                    "O Adobe Bridge é gratuito?",
                    "Sim. A Adobe oferece o Bridge gratuitamente, separado dos aplicativos pagos da Creative Cloud.",
                ),
                (
                    "Preciso ter o Photoshop para usar o Bridge?",
                    "Não. O Bridge funciona como navegador e gerenciador de arquivos independente, integrando-se aos outros apps da Adobe caso você os utilize.",
                ),
                (
                    "Tanto o Bridge quanto o Flipic Lens gravam estrelas?",
                    "Sim. Os dois aplicam avaliações por estrelas e etiquetas de cor; o Flipic Lens grava em XMP padrão e lê automaticamente alterações feitas no Bridge.",
                ),
                (
                    "Qual escolher para seleção de fotos?",
                    "Use o Bridge se metadados, palavras-chave e fluxos em lote da Adobe fizerem parte da mesma etapa. Use o Flipic Lens se quiser abertura instantânea de pastas, navegação por setas, velocidade em HDs externos exFAT e uma triagem inicial sem catálogo.",
                ),
            ],
        },
        {
            "path": "/pt-br/guides/photo-mechanic-alternative-mac/",
            "title": "Alternativa ao Photo Mechanic no Mac: visualizador gratuito para seleção",
            "short": "Alternativa ao Photo Mechanic",
            "desc": "O Photo Mechanic para Mac é uma ferramenta profissional paga e muito mais completa. O Flipic Lens é uma alternativa gratuita e aberta para navegar, conferir foco, dar estrelas e marcar fotos.",
            "summary": "Uma opção gratuita e mais leve para navegar pastas, checar foco, avaliar e marcar fotos",
            "published": "2026-12-25",
            "updated": "2026-12-25",
            "title_suffix": True,
            "body": """<p>O Photo Mechanic é um navegador profissional consolidado e pago da Camera Bits. Ele foi feito para ingestão em alto volume, navegação, triagem, metadados e envio de fotos em redações e grandes eventos — e faz muito mais do que o <a href="/pt-br/">Flipic Lens</a>. Se você busca uma alternativa ao Photo Mechanic no Mac apenas para abrir uma pasta, passar fotos com as setas, conferir nitidez, avaliar e marcar as escolhidas, o Flipic Lens é uma opção gratuita e de código aberto pensada exatamente para essa tarefa mais enxuta.</p>
<h2>Para que o Photo Mechanic foi feito</h2>
<p>O Photo Mechanic cobre o fluxo profissional inteiro: copiar cartões de memória enquanto você já faz a seleção durante a ingestão, folha de contato completa, palavras-chave e modelos IPTC, cópia/exclusão/renomeação em lote, comparação lado a lado e exportação ou envio direto para galerias e servidores. Existe ainda a versão Plus, com banco de dados para catalogar arquivos espalhados em vários discos.</p>
<p>Essa abrangência é justamente o seu valor. Se você fotografa para clientes ou imprensa e precisa de ingestão, legendas IPTC e entrega FTP no mesmo programa, o Photo Mechanic é a ferramenta mais completa. Trata-se de software pago com período de teste; consulte a Camera Bits para os planos atuais.</p>
<h2>O que o Flipic Lens cobre</h2>
<p>O Flipic Lens parte de uma pasta, não de um catálogo. Você copia o cartão como preferir, dá um clique duplo em qualquer foto e usa <kbd>←</kbd> <kbd>→</kbd> para percorrer a pasta inteira. Não há etapa de importação nem biblioteca para cuidar. É uma proposta menor que a do Photo Mechanic — e isso é intencional.</p>
<p>Para a seleção, os atalhos essenciais estão todos à mão. Aperte <kbd>0</kbd> para dar zoom a 100% sob o cursor e conferir o foco. Aperte <kbd>1</kbd> a <kbd>5</kbd> para avaliar com estrelas e <kbd>P</kbd> para marcar aprovadas. Aperte <kbd>C</kbd> para comparar duas fotos lado a lado ou <kbd>⇧C</kbd> para quatro, com zoom e arraste sincronizados. O Modo limpeza agrupa sequências parecidas, duplicatas exatas, olhos fechados e fotos tremidas direto no seu Mac antes de você decidir o que descartar. Visualização, estrelas, marcações, comparação lado a lado e Modo limpeza são gratuitos.</p>
<figure><img class="shot" src="{{SHOTS}}filmstrip.webp" alt="Tira de miniaturas e navegação por setas no Flipic Lens" width="1440" height="900" loading="lazy" decoding="async"><figcaption>Flipic Lens: abra uma foto e percorra a pasta inteira com as setas.</figcaption></figure>
<h2>Onde os dois se diferenciam</h2>
<p>O Photo Mechanic é superior quando o trabalho exige automação de ingestão, edição detalhada de metadados, palavras-chave e entrega remota. O Flipic Lens se destaca quando você quer abrir uma pasta rapidamente — mesmo com 50.000 a 170.000 fotos em um HD externo exFAT — e julgar quadro a quadro sem catálogo. O Flipic Lens também traz exportação seletiva de RAW/JPG por formato (escolha CR3, ARW ou JPG separadamente com sidecars <code>.xmp</code> opcionais), barra de progresso ao vivo com botão Cancelar, filtros por tipo de arquivo e intervalo de datas (<kbd>⇧D</kbd>) na Mesa de trabalho, etiquetas de cor 6–9 inclusive no teclado numérico, Desfazer (<kbd>⌘Z</kbd>) / Refazer (<kbd>⇧⌘Z</kbd>) cronológicos e uma opção para impedir que pressionar a mesma estrela novamente zere a nota. Ele exibe título e legenda IPTC gravados no arquivo (e traduz a legenda), mas não edita metadados. Roda apenas no macOS 12 ou posterior, tem licença MIT e ocupa cerca de 17,2 MB.</p>
<p>O Flipic Lens não tenta substituir o Photo Mechanic. Se você já usa o Photo Mechanic para ingestão de cartões, IPTC Stationery e envio por FTP, continue com ele. Use o Flipic Lens quando quiser uma triagem rápida, gratuita e sem catálogo no Mac — veja também <a href="/pt-br/guides/cull-before-lightroom/">como selecionar fotos antes do Lightroom</a> e <a href="/pt-br/guides/view-raw-files-mac/">como abrir arquivos RAW no Mac</a>.</p>
<h2>Dá para usar os dois?</h2>
<p>Sim. Você pode manter um aplicativo completo para ingestão e metadados e abrir a pasta em um visualizador mais leve para uma revisão rápida. O Flipic Lens não importa, não copia nem cataloga seus arquivos, e abrir uma pasta não move nada de lugar. A menos que você gire ou corte a imagem, os únicos dados gravados são as avaliações em XMP padrão; marcações ficam como etiquetas do Finder. Outros programas leem essas estrelas sem dificuldade e, se quiser voltar ao fluxo mais completo depois, não há migração nenhuma.</p>
<p>Para conhecer outras opções, veja os <a href="/pt-br/guides/open-source-image-viewers-mac/">visualizadores de imagens de código aberto para Mac</a>, o guia de <a href="/pt-br/guides/compare-photos-side-by-side-mac/">como comparar duas fotos lado a lado no Mac</a> e todos os comparativos em <a href="/pt-br/guides/">Guias do Flipic Lens</a>.</p>""",
            "howto": [],
            "faq": [
                (
                    "O Flipic Lens substitui completamente o Photo Mechanic?",
                    "Não. O Photo Mechanic cobre ingestão, edição de metadados, palavras-chave e entrega; o Flipic Lens é um visualizador menor focado em navegação por setas, conferência de foco, estrelas, marcações e triagem. Se você precisa do fluxo completo, mantenha o Photo Mechanic.",
                ),
                (
                    "O Flipic Lens é gratuito?",
                    "Sim, é gratuito e de código aberto (MIT). Um Pro opcional e pago adiciona ferramentas em lote e a Mesa de trabalho; visualização, estrelas, marcações, comparação lado a lado e Modo limpeza são gratuitos.",
                ),
                (
                    "O Flipic Lens importa ou cria catálogo das fotos?",
                    "Não. Ele lê a pasta que você abre diretamente no disco, sem montar biblioteca nem duplicar arquivos.",
                ),
            ],
        },
        {
            "path": "/pt-br/guides/flowvision-alternative/",
            "title": "FlowVision no macOS vs Flipic Lens para seleção RAW",
            "short": "FlowVision vs Flipic Lens",
            "desc": "Veja onde baixar o FlowVision oficial para macOS, compare o layout em cascata com a tira de miniaturas no teclado e saiba como avaliar e exportar pares RAW+JPG.",
            "summary": "Dois visualizadores de fotos gratuitos e de código aberto para macOS lado a lado",
            "published": "2026-12-25",
            "updated": "2026-12-25",
            "title_suffix": True,
            "body": """<p>Procurando o download para Mac? Baixe o <a href="https://flowvision.app/en/">FlowVision no site oficial</a> ou nas <a href="https://github.com/netdcy/FlowVision/releases">releases do GitHub</a>. O layout em cascata dele ajuda muito a varrer pastas mistas de imagens e vídeos. Se a ideia for percorrer um ensaio foto a foto, conferir o foco e filtrar arquivos RAW por estrelas, teste o visualizador gratuito Flipic Lens abaixo.</p>
<h2>FlowVision no macOS vs Flipic Lens em resumo</h2>
<table><thead><tr><th>Recurso</th><th>FlowVision (macOS)</th><th>Flipic Lens (macOS)</th></tr></thead><tbody>
<tr><td>Preço</td><td>Grátis</td><td>Núcleo grátis; Pro opcional em pagamento único</td></tr>
<tr><td>Licença</td><td>GPL-3.0</td><td>MIT (visualizador principal)</td></tr>
<tr><td>macOS mínimo</td><td>macOS 11.0+</td><td>macOS 12.0+ (Apple Silicon e Intel)</td></tr>
<tr><td>Visualização principal</td><td>Navegador em cascata e grade</td><td>Foto única + tira inferior (<a href="/pt-br/pro/">Mesa de trabalho Pro</a> para grades de projeto)</td></tr>
<tr><td>RAW de câmera</td><td>Sim</td><td>Sim (20+ formatos RAW + rotação sem perda de 90° em pares JPG/RAW)</td></tr>
<tr><td>Reprodução de vídeo</td><td>Integrada na própria grade</td><td>Reproduz MP4/MOV/M4V na sequência da pasta</td></tr>
<tr><td>Seleção e estrelas XMP</td><td>Gestão de arquivos, tags e notas</td><td>1–5 estrelas XMP e etiquetas de cor 6–9 (lidas por Lightroom / Capture One), Modo limpeza</td></tr>
<tr><td>Checagem de foco e exposição</td><td>Visualização e zoom básicos</td><td>Grátis: segurar <kbd>0</kbd> para 100%, <kbd>H</kbd> histograma, <kbd>J</kbd> zebras, <kbd>K</kbd> peaking, <kbd>A</kbd> ponto AF</td></tr>
<tr><td>Cache para HD externo / cartão SD</td><td>Leitura padrão da pasta</td><td>Cache local de 500 MB no SSD do Mac + leitura sequencial para HDs</td></tr>
<tr><td>Melhor para</td><td>Navegar bibliotecas de referência e pastas mistas de foto/vídeo</td><td>Seleção rápida com as setas depois de fotografar, sem importar</td></tr>
</tbody></table>
<h2>FlowVision no macOS: pontos fortes e limites</h2>
<p>O FlowVision se destaca quando você pensa visualmente em pastas inteiras. O layout em cascata mostra imagens de proporções diferentes lado a lado sem cortes estranhos, funcionando muito bem para pastas de downloads, referências de design e arquivos mistos de foto e vídeo. Você move, copia, renomeia, etiqueta e alterna entre pastas enquanto navega. É escrito em Swift nativo, sob licença GPL-3.0, e roda a partir do macOS 11.0.</p>
<h2>Teste a navegação no estilo de seleção de ensaio</h2>
<div class="paging-demo" role="group" tabindex="0" aria-label="Flipic Lens · Anterior / Próxima">
    <div class="frame" id="frame" data-total="8" data-base="{{SHOTS}}" data-alt="Flipic Lens exibindo a foto {n} em uma pasta"><img class="on" src="{{SHOTS}}browse-01.webp" alt="Flipic Lens exibindo a foto 1 em uma pasta" width="1440" height="900" loading="lazy"></div>
    <div class="deck">
      <span class="hint-keys">Esta é a janela real do Flipic Lens. Aperte <kbd>←</kbd><kbd>→</kbd> no teclado para avançar</span>
      <span class="keys">
        <button type="button" data-step="-1" aria-label="Anterior"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="m15 18-6-6 6-6"/></svg></button>
        <span class="count" id="count" aria-live="polite">1 / 8</span>
        <button type="button" data-step="1" aria-label="Próxima"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="m9 18 6-6-6-6"/></svg></button>
      </span>
    </div>
  </div>
<p>No Flipic Lens no Mac, aperte <kbd>1</kbd>–<kbd>5</kbd> para avaliar a foto e acompanhe as estrelas direto na tira inferior. No painel de exportação, escolha <strong>Apenas RAW</strong> mantendo os sidecars XMP para levar as notas com você. Veja também como <a href="/pt-br/guides/view-raw-files-mac/">visualizar arquivos RAW no Mac</a>.</p>
<h2>Flipic Lens no macOS: pontos fortes e limites</h2>
<p>O <a href="/pt-br/">Flipic Lens</a> parte do fluxo oposto: uma foto ocupa a janela inteira, acompanhada por uma tira de miniaturas rolável embaixo. Dê um clique duplo em qualquer imagem no Finder e aperte <kbd>←</kbd> <kbd>→</kbd> para percorrer a pasta toda. Segure <kbd>0</kbd> para conferir a nitidez em 100% sob o cursor, use <kbd>H</kbd>/<kbd>J</kbd>/<kbd>K</kbd>/<kbd>A</kbd> para histograma RGB ao vivo, zebras de recorte, focus peaking e ponto AF da câmera, e pressione <kbd>1</kbd>–<kbd>5</kbd> para gravar estrelas XMP padrão (sidecars <code>.xmp</code> não destrutivos para RAW). O Modo limpeza agrupa sequências, duplicatas, olhos fechados e fotos tremidas localmente no Mac, enquanto o cache interno de 500 MB no SSD acelera HDs externos e cartões SD em exFAT. O visualizador principal tem licença MIT (cerca de 17,2 MB, macOS 12+).</p>
<p>Onde o Flipic Lens faz menos na versão grátis: se a sua prioridade é uma grade em cascata para explorar pastas de referência ou gerenciar arquivos por árvore de diretórios, o FlowVision já entrega essa grade gratuitamente logo na abertura (no Flipic Lens, a grade de projetos multipastas fica na Mesa de trabalho do Pro).</p>
<h2>FlowVision vs Flipic Lens: qual escolher?</h2>
<ul><li><strong>Escolha o FlowVision no macOS</strong> se você quer uma grade ou cascata gratuita para escanear pastas cheias de fotos e vídeos de uma vez, ou se ainda usa o macOS 11.</li><li><strong>Escolha o Flipic Lens no macOS</strong> se prefere navegação por setas estilo Windows a partir de um clique duplo, seleção rápida de RAWs em HDs externos, estrelas XMP para Lightroom/Capture One e sobreposições gratuitas de focus peaking, histograma e ponto AF.</li><li><strong>Mantenha os dois instalados:</strong> ambos são gratuitos, leves, nativos e de código aberto, sem catálogo fechado — muita gente usa o FlowVision para grades visuais e o Flipic Lens como visualizador padrão no clique duplo.</li></ul>
<h2>Dados e links do FlowVision</h2>
<p>O FlowVision é mantido em <a href="https://github.com/netdcy/FlowVision">github.com/netdcy/FlowVision</a> e <a href="https://flowvision.app/">flowvision.app</a> (GPL-3.0, macOS 11.0+, RAW de câmera e vídeo). Para ver o panorama completo no macOS, acesse <a href="/pt-br/guides/">Guias do Flipic Lens</a> ou os <a href="/pt-br/guides/open-source-image-viewers-mac/">visualizadores de imagens de código aberto para Mac</a>.</p>""",
            "howto": [],
            "faq": [
                (
                    "FlowVision vs Flipic Lens: qual é melhor no macOS?",
                    "O FlowVision é melhor para navegar pastas em cascata ou grade junto com vídeos (ou no macOS 11). O Flipic Lens é melhor para abrir uma foto com clique duplo e passar com as setas, conferir foco a 100%, histograma e ponto AF, selecionar ensaios RAW em HDs externos e sincronizar estrelas XMP com Lightroom ou Capture One.",
                ),
                (
                    "O FlowVision é gratuito e de código aberto para macOS?",
                    "Sim. O FlowVision é gratuito e aberto sob licença GPL-3.0, e o visualizador principal e as ferramentas de seleção do Flipic Lens são gratuitos e abertos sob licença MIT.",
                ),
                (
                    "O FlowVision abre RAW de câmera e vídeos no macOS?",
                    "Sim. O FlowVision suporta formatos RAW e reproduz vídeos direto no navegador de pastas. O Flipic Lens também abre mais de 20 formatos RAW e vídeos MP4/MOV na sequência da pasta, somando rotação sem perda de 90° em pares JPG+RAW e cache em SSD para HDs externos.",
                ),
                (
                    "Existe uma alternativa ao FlowVision no macOS focada em seleção com as setas?",
                    "O Flipic Lens é a alternativa de código aberto mais próxima no macOS para quem prefere selecionar foto a foto com as setas em vez de grade em cascata: clique duplo em qualquer foto, ← → para avançar, 0 para zoom a 100% e 1–5 para estrelas XMP.",
                ),
                (
                    "Posso usar FlowVision e Flipic Lens nas mesmas pastas de fotos?",
                    "Sim. Nenhum dos dois importa fotos para um banco de dados fechado; ambos leem diretamente as pastas do Finder.",
                ),
            ],
        },
        {
            "path": "/pt-br/guides/cull-before-lightroom/",
            "title": "Selecionar fotos antes do Lightroom: por que usar outro app?",
            "short": "Selecionar antes do Lightroom",
            "desc": "Já usa o Lightroom Classic? Selecionar fotos antes do Lightroom no Flipic Lens evita importar descartes, mantém notas em XMP e leva só as aprovadas para o catálogo.",
            "summary": "Evite importar descartes: avalie primeiro e leve apenas as aprovadas para o catálogo",
            "published": "2026-12-25",
            "updated": "2026-12-25",
            "title_suffix": True,
            "body": """<p>Se você já usa o Lightroom Classic, pode importar tudo e selecionar lá dentro. O problema é que a importação cria registros e prévias no catálogo para cada foto, inclusive todas as que vão para o lixo minutos depois. Selecionar fotos antes do Lightroom no <a href="/pt-br/">Flipic Lens</a> permite abrir a pasta direto do disco, dar estrelas e marcar as melhores, e importar só as aprovadas. O Lightroom Classic também conta com a Seleção Assistida (Assisted Culling), que pontua nitidez do assunto e dos olhos, olhos abertos e exposição — uma boa opção se você prefere selecionar já dentro do catálogo. Use o Flipic Lens na primeira passada quando não quiser encher o catálogo de descartes, e o Lightroom Classic para edição e arquivo.</p>
<table><thead><tr><th></th><th>Lightroom Classic</th><th>Flipic Lens</th></tr></thead><tbody><tr><td>Modelo de preço</td><td>Assinatura</td><td>Grátis; Pro opcional em pagamento único</td></tr><tr><td>Importação ou biblioteca</td><td>Exige importação para um catálogo</td><td>Sem importação e sem catálogo; lê a pasta</td></tr><tr><td>RAW</td><td>Revelação RAW pelo Camera Raw</td><td>Abre RAW de câmera; <kbd>0</kbd> amplia para 100% no cursor</td></tr><tr><td>Avaliação por estrelas</td><td>Metadados no catálogo, gravados em XMP ou sidecars</td><td>1 a 5 estrelas em XMP padrão; RAW usa sidecar <code>.xmp</code> com o mesmo nome</td></tr><tr><td>Comparação lado a lado</td><td>Modo Comparação para duas; Modo Pesquisa para várias</td><td><kbd>C</kbd> para duas fotos, <kbd>⇧C</kbd> para quatro, zoom sincronizado</td></tr><tr><td>Olhos fechados / tremidas / sequências</td><td>Seleção Assistida avalia foco nos olhos e assunto, olhos abertos e exposição na Biblioteca e janela de Importação (<a href="https://www.adobe.com/learn/lightroom-cc/web/ai-assisted-culling-lightroom">Adobe</a>)</td><td>Sim: Modo limpeza agrupa sequências, duplicatas, olhos fechados e fotos tremidas no Mac</td></tr><tr><td>Plataforma</td><td>macOS e Windows</td><td>macOS 12 ou posterior</td></tr><tr><td>Código aberto</td><td>Não</td><td>Sim, licença MIT</td></tr></tbody></table>
<h2>Onde o Lightroom Classic é mais forte</h2>
<ul><li><strong>Edição e revelação RAW.</strong> Controles de Revelação, ajustes locais, predefinições, máscaras e todo o conjunto de tratamento do Lightroom.</li><li><strong>O catálogo.</strong> Coleções, palavras-chave, coleções inteligentes, histórico e busca em bibliotecas de longo prazo.</li><li><strong>Saída.</strong> Impressão, livros, apresentações, galerias web e predefinições de exportação.</li></ul>
<p><strong>Comparação e Pesquisa.</strong> Modo Comparação para duas fotos e Modo Pesquisa para avaliar conjuntos maiores.</p>
<h2>Onde o Flipic Lens ajuda antes do Lightroom</h2>
<ul><li><strong>Nada de importar descartes.</strong> Abra a pasta e avance com as setas; nenhum registro inútil fica sobrando no catálogo depois.</li><li><strong>Foco e comparação rápida.</strong> <kbd>0</kbd> amplia para 100% sob o cursor; <kbd>C</kbd> e <kbd>⇧C</kbd> comparam duas ou quatro fotos com zoom e arraste sincronizados.</li><li><strong>Avaliações lidas direto pelo Lightroom.</strong> Notas de 1 a 5 estrelas seguem o padrão XMP, com sidecar <code>.xmp</code> de mesmo nome para RAW proprietário. O Lightroom Classic lê os metadados e sidecars XMP automaticamente.</li></ul>
<p><strong>Modo limpeza e velocidade em HDs grandes.</strong> Agrupamento gratuito no próprio Mac de sequências, duplicatas, olhos fechados e fotos tremidas (em pastas muito grandes ele pergunta antes de escanear para você filtrar primeiro); abre pastas de 50.000 fotos em exFAT em menos de 1 segundo e pastas de 170.000 fotos na Mesa de trabalho em cerca de 2 s.<br><strong>Pro para quem quer grade de projeto.</strong> A Mesa de trabalho inclui grade por ensaio, filtros de tipo de arquivo + estrelas, contagem de estrelas salva (atualizando automaticamente mudanças feitas no Lightroom), exportação seletiva RAW/JPG por formato e etiquetas de cor 6–9, em pagamento único com 7 dias de teste.</p>
<h2>Um fluxo simples de selecionar antes de importar</h2>
<p>Copie o cartão para uma pasta (no SSD interno ou HD externo exFAT). Abra no Flipic Lens, filtre por intervalo de datas (<kbd>⇧D</kbd>) ou formato da câmera se precisar, confira o foco, dê estrelas (com <kbd>⌘Z</kbd> cronológico e proteção opcional contra clique repetido) e aplique etiquetas de cor. Exporte apenas as escolhidas — só RAW, só JPG ou ambos com <code>.xmp</code> — acompanhando a barra de progresso, e importe somente essa seleção final no Lightroom Classic. Veja também <a href="/pt-br/guides/view-raw-files-mac/">como abrir arquivos RAW no Mac</a> e todos os recursos em <a href="/pt-br/features/">Recursos do Flipic Lens</a>.</p>
<p>Explore outros comparativos em <a href="/pt-br/guides/">Guias de visualizadores de fotos para Mac</a>.</p>""",
            "howto": [],
            "faq": [
                (
                    "Preciso importar todas as fotos no Lightroom antes de fazer a seleção?",
                    "Não. Você pode selecionar primeiro no Flipic Lens — mesmo em um HD externo exFAT com 100.000 fotos — e exportar ou importar apenas as aprovadas para o Lightroom Classic.",
                ),
                (
                    "O Lightroom Classic lê as estrelas gravadas pelo Flipic Lens?",
                    "Sim. O Flipic Lens grava estrelas e etiquetas de cor em XMP padrão, e o Lightroom Classic lê tanto metadados embutidos quanto arquivos sidecar .xmp de mesmo nome. Alterações feitas depois no Lightroom também aparecem automaticamente no Flipic Lens.",
                ),
                (
                    "Isso funciona para JPEG e HEIC também?",
                    "Sim. O Flipic Lens grava as estrelas dentro dos metadados de JPEG, HEIC e TIFF, e usa sidecar .xmp para arquivos RAW proprietários.",
                ),
                (
                    "Ainda posso editar as escolhidas no Lightroom?",
                    "Sim. Importe as selecionadas no catálogo ou configure o Lightroom como editor externo no Flipic Lens e aperte ⌘E na foto atual.",
                ),
            ],
        },
        {
            "path": "/pt-br/guides/compare-photos-side-by-side-mac/",
            "title": "Como comparar duas fotos lado a lado no Mac (ou quatro de uma vez)",
            "short": "Comparar fotos lado a lado",
            "desc": "Aprenda a comparar duas fotos lado a lado no Mac — ou até quatro — com zoom e arraste sincronizados para checar foco e expressões antes de escolher a melhor.",
            "summary": "Duas ou quatro fotos na mesma tela, com zoom e arraste sincronizados",
            "published": "2026-12-25",
            "updated": "2026-12-25",
            "title_suffix": True,
            "body": """<img class="shot" src="{{SHOTS}}compare-focus-en.webp" alt="Duas fotos do mesmo cisne lado a lado no Flipic Lens ampliadas no mesmo ponto: a da esquerda está nítida e a da direita fora de foco" width="1600" height="1075" fetchpriority="high">
<p>Para comparar duas fotos lado a lado no Mac, aperte <kbd>C</kbd> no <a href="/pt-br/">Flipic Lens</a>: os dois quadros aparecem juntos com o mesmo zoom, deixando óbvio qual perdeu o foco — como na imagem da direita acima.</p>
<p>Abra a pasta no Flipic Lens, chegue até o primeiro quadro que quer avaliar e pressione <kbd>C</kbd>. Isso coloca duas fotos lado a lado. Pressione <kbd>⇧C</kbd> para comparar quatro ao mesmo tempo. Por padrão, o zoom e o arraste movem todos os painéis juntos, então você sempre olha o mesmo ponto em cada foto.</p>
<h2>Duas ou quatro fotos?</h2>
<p>Duas funciona melhor na decisão final entre os últimos quadros de uma sequência: uma pode ter o olho mais nítido, enquanto a outra tem uma expressão melhor. Quatro ajuda no início, quando há uma rajada curta de fotos parecidas e você quer enxergar o conjunto inteiro antes de afunilar.</p>
<p>Um bom hábito é comparar primeiro e avaliar depois. Quando você dá estrelas em uma foto antes de olhar a vizinha, acaba mantendo a primeira por costume em vez de escolher a melhor da sequência.</p>
<p>O modo de comparação serve para julgar, não para editar. Ele não mescla arquivos nem cria cópias extras. Você continua olhando os originais na pasta e pode dar estrelas ou descartar sem sair da janela.</p>
<h2>Como checar o foco entre os quadros</h2>
<p>Pressione <kbd>0</kbd> para ampliar para 100% no ponto do cursor. Como os painéis ficam sincronizados, a mesma região permanece em destaque ao alternar entre eles. Se um dos quadros precisar de um pequeno ajuste sem mexer nos outros, segure <kbd>⌥</kbd> enquanto arrasta. Aperte <kbd>⇧L</kbd> para desligar a sincronização e aperte de novo para religar.</p>
<p>Use <kbd>←</kbd> <kbd>→</kbd> para avançar pela pasta e carregar outro par ou quarteto. Quando encontrar a melhor foto, pressione <kbd>1</kbd> a <kbd>5</kbd> para dar estrelas ou <kbd>P</kbd> para marcar. Use <kbd>⌘⌫</kbd> para enviar um descarte ao Lixo.</p>
<h2>Uma rotina simples de comparação</h2>
<ol><li>Abra a pasta e vá até o primeiro quadro de uma sequência parecida.</li><li>Aperte <kbd>C</kbd> para duas fotos ou <kbd>⇧C</kbd> para quatro, depois aperte <kbd>0</kbd> para conferir os olhos.</li><li>Dê estrelas na aprovada, avance com <kbd>→</kbd> e repita na sequência seguinte.</li></ol>
<h2>Quando comparar lado a lado faz mais diferença</h2>
<p>Ajuda muito em rajadas em que a diferença está em uma piscada, um leve giro de cabeça ou o foco que caiu na orelha em vez do olho. Olhar uma foto por vez torna difícil guardar esses detalhes na memória; dois painéis no mesmo zoom deixam tudo claro na hora.</p>
<p>Também resolve rápido fotos de grupo, quando você procura o clique em que todo mundo está de olho aberto e olhando para a câmera. Quatro painéis dão conta da maioria das sequências curtas; para séries muito longas, vale passar rapidamente e filtrar primeiro.</p>
<p>A comparação lado a lado é gratuita, assim como a visualização, estrelas, marcações, filtros, exportação e Modo limpeza. Para montar um fluxo completo antes da edição, veja como <a href="/pt-br/guides/cull-before-lightroom/">selecionar fotos antes do Lightroom</a>. Para trabalhar com negativos digitais, confira <a href="/pt-br/guides/view-raw-files-mac/">como visualizar arquivos RAW no Mac</a>, e veja outras opções em <a href="/pt-br/guides/open-source-image-viewers-mac/">visualizadores de imagens de código aberto para Mac</a>.</p>""",
            "howto": [],
            "faq": [
                (
                    "A comparação lado a lado é gratuita?",
                    "Sim, junto com visualização, estrelas, marcações, filtros, exportação e Modo limpeza.",
                ),
                (
                    "Posso comparar mais de duas fotos?",
                    "Aperte C para comparar duas fotos ou Shift-C para comparar quatro ao mesmo tempo.",
                ),
                (
                    "Por que apenas um painel se moveu?",
                    "Segurar Option (⌥) permite ajustar um único painel isoladamente; Shift-L desliga e liga a sincronização entre os quadros.",
                ),
            ],
        },
        {
            "path": "/pt-br/guides/check-shutter-count-serial-copyright-proof-mac/",
            "title": "Ver contagem de cliques do obturador, seriais e prova de autoria no Mac (⌘I)",
            "short": "Cliques do obturador e prova de autoria",
            "desc": "Consulte contagem de cliques do obturador no Mac, número de série do corpo/lente e MakerNotes offline com ⌘I, e exporte PDF de prova de autoria original com SHA-256.",
            "summary": "⌘I para contagem de cliques, seriais e prova de direitos autorais offline",
            "published": "2026-12-25",
            "updated": "2026-12-25",
            "title_suffix": True,
            "body": """<p>Seja para conferir a contagem de cliques do obturador no Mac antes de comprar uma câmera usada, separar arquivos de dois corpos idênticos usados no mesmo casamento ou protocolar uma notificação de direitos autorais (DMCA) quando alguém reposta sua foto sem crédito, subir arquivos RAW em resolução total para sites desconhecidos é lento e arriscado.</p>
<p>Além do painel gratuito de informações básicas (<kbd>I</kbd>), o <strong><a href="/pt-br/pro/">Flipic Lens Pro</a></strong> adiciona o <strong>Inspetor EXIF e Equipamento Pro</strong> (<kbd>⌘I</kbd>) e a geração offline em um clique da <strong>Prova de Autoria Original e Metadados</strong> (ambos liberados nos 7 dias de teste gratuito).</p>
<figure><img class="shot" src="{{SHOTS}}pro-exif-en.webp" alt="Inspetor EXIF Pro do Flipic Lens mostrando número de série de uma NIKON Z 8, contagem de 42.857 cliques do obturador e serial da lente NIKKOR fixados na barra lateral" width="1680" height="1338" loading="lazy" decoding="async"><figcaption>Aperte ⌘I para buscar qualquer tag ou valor EXIF (shutter, serial, AF, ISO), filtrar em 6 categorias de hardware/MakerNotes e fixar campos importantes na barra lateral.</figcaption></figure>
<h2>Inspetor EXIF Pro (⌘I): contagem de cliques, seriais e barra lateral personalizada</h2>
<ul>
<li><strong>Busca instantânea em MakerNotes e tags brutas:</strong> filtre pelo nome do campo, tag EXIF em inglês ou valor (como <em>shutter</em>, <em>serial</em>, <em>AF</em> ou <em>ISO</em>) nas abas Principais, Equipamento e Obturador, Exposição e Foco, Imagem e Cor, Direitos Autorais e Localização, MakerNotes e Todas as Tags Brutas.</li>
<li><strong>Fixe tags Pro na sua barra lateral do dia a dia:</strong> clique no ícone de alfinete ao lado de Número de Série do Corpo, Número de Série da Lente, Contagem do Obturador ou Modo de Foco. Conforme você avança pelas fotos da pasta (<kbd>←</kbd> <kbd>→</kbd>), esses dados de hardware atualizam ao vivo para cada clique.</li>
</ul>
<h2>Exporte Prova de Autoria e Direitos Autorais 100% offline</h2>
<figure><img class="shot" src="{{SHOTS}}copyright-proof-en.webp" alt="Gerador de Prova de Autoria Original e Metadados do Flipic Lens com modos Completo vs Mascarado, impressão digital do equipamento, quadros adjacentes e exportação PDF/PNG" width="1920" height="1458" loading="lazy" decoding="async"><figcaption>Clique em Gerar prova de direitos autorais… no EXIF Pro para parear quadros vizinhos da mesma câmera e exportar a folha de evidências em PDF ou PNG sem enviar nenhum byte para fora.</figcaption></figure>
<p>Clique em <strong>Gerar prova de direitos autorais…</strong> no canto superior direito da janela do EXIF Pro para montar uma folha de evidências direto no seu Mac:</p>
<ol>
<li><strong>Modos Completo (Recurso) vs Mascarado (Público):</strong> use <em>Completo</em> para pedidos formais de DMCA, plataformas ou análise jurídica (inclui números de série completos de câmera/lente e GPS); mude para <em>Mascarado</em> ao publicar em redes sociais para ocultar automaticamente os dígitos centrais do serial (ex.: <code>608****34</code>) e omitir coordenadas GPS.</li>
<li><strong>Prova de sequência contínua da mesma câmera:</strong> o Flipic Lens encontra automaticamente quadros inéditos fotografados no mesmo corpo segundos antes e depois da foto contestada na pasta (por exemplo, disparo <code>#42.856</code>, alvo <code>#42.857</code> e <code>#42.858</code>).</li>
<li><strong>Hash SHA-256 do arquivo original + exportação imediata:</strong> inclui dimensões exatas em pixels, linha do tempo original de captura e assinatura SHA-256 do arquivo — pronto para Copiar imagem, Exportar PDF… ou Salvar prova (PNG)….</li>
</ol>
<p>Prefere remover números de série ou GPS <em>antes</em> de entregar arquivos a clientes? O Flipic Lens também traz caixas gratuitas e independentes para limpar GPS e número de série de câmera/lente em Exportar (<kbd>⌘S</kbd>) e Converter em lote. Para conferir dados EXIF e legendas IPTC no dia a dia, aperte <kbd>I</kbd> ou veja <a href="/pt-br/guides/view-exif-data-photo-info-mac/">como ver dados EXIF e informações da foto no Mac</a>.</p>""",
            "howto": [
                "Abra qualquer JPEG original ou RAW de câmera no Flipic Lens e pressione ⌘I para abrir o Inspetor EXIF Pro",
                "Pesquise por shutter ou serial (ou abra Equipamento e Obturador) e clique no alfinete dos campos que deseja fixar na barra lateral",
                "Clique em Gerar prova de direitos autorais…, escolha Completo ou Mascarado, confira os quadros vizinhos e o hash SHA-256 e exporte em PDF ou PNG",
            ],
            "faq": [
                (
                    "Toda foto contém a contagem de cliques do obturador e o serial da lente?",
                    "Apenas arquivos que mantêm os metadados MakerNotes da câmera — normalmente arquivos originais sem recompressão (JPG ou RAW de Nikon, Sony, Canon, Fujifilm etc.). Aplicativos de mensagem e redes sociais costumam apagar os MakerNotes ao recomprimir o envio.",
                ),
                (
                    "Meus arquivos RAW inéditos ou números de série são enviados para algum servidor ao gerar a prova?",
                    "Nunca. A leitura dos metadados, a correspondência de quadros vizinhos, o cálculo de SHA-256 e a geração do PDF/PNG acontecem 100% localmente no seu Mac.",
                ),
                (
                    "O modo Mascarado (Público) protege meu serial e o GPS de casa se eu postar a prova na internet?",
                    "Sim. O modo Mascarado oculta automaticamente os dígitos do meio dos números de série da câmera e da lente e remove as coordenadas GPS, preservando a linha do tempo e a sequência de quadros vizinhos.",
                ),
            ],
        },
        {
            "path": "/pt-br/guides/exif-photo-frame-mac/",
            "title": "Como colocar moldura EXIF em fotos no Mac (câmera, lente e ajustes)",
            "short": "Moldura EXIF em fotos no Mac",
            "desc": "Adicione moldura EXIF em fotos no Mac com borda branca, preta ou desfocada e dados automáticos de câmera, lente, abertura, obturador e ISO — grátis, individual ou em lote.",
            "summary": "Enquadre fotos com câmera, lente e exposição EXIF automáticos no Mac",
            "published": "2026-12-25",
            "updated": "2026-12-25",
            "title_suffix": True,
            "body": """<p>Na hora de publicar fotos no Instagram, montar portfólio ou enviar provas de impressão, colocar uma borda branca ou preta limpa com câmera, lente e dados de exposição na parte inferior dá um acabamento clássico. Fazer isso no celular obriga a ficar mandando arquivos por AirDrop e perder qualidade; montar modelos no Photoshop toma tempo demais. No <a href="/pt-br/">Flipic Lens</a> no Mac, basta apertar <kbd>⇧B</kbd> enquanto vê qualquer foto para criar a moldura EXIF ao vivo e exportar — totalmente de graça.</p>
<figure><img class="shot" src="{{SHOTS}}exif-frame-en.webp" alt="Moldura EXIF do Flipic Lens em uma foto de Santorini com borda branca exibindo SONY ILCE-7M4, FE 35mm F1.4 GM e 35mm f/8 1/2000s ISO 100" width="1440" height="900" loading="lazy" decoding="async"><figcaption>Aperte ⇧B para abrir a barra de moldura ao vivo, marque Informações da foto e confira as dimensões exatas em pixels antes de salvar.</figcaption></figure>
<h2>Quais dados EXIF são preenchidos automaticamente?</h2>
<p>Com a opção Informações da foto marcada, o Flipic Lens lê o cabeçalho do arquivo direto — sem digitar nada manualmente:</p>
<ul>
<li><strong>Canto inferior esquerdo:</strong> corpo da câmera (como <code>SONY ILCE-7M4</code>, <code>Canon EOS R5</code>, <code>NIKON Z 8</code>, <code>FUJIFILM X-T5</code>) e modelo da lente (como <code>FE 35mm F1.4 GM</code>).</li>
<li><strong>Canto inferior direito:</strong> distância focal, abertura, velocidade do obturador, ISO (<code>35mm · ƒ/8 · 1/2000s · ISO 100</code>) e data do clique.</li>
<li><strong>Contraste automático:</strong> tipografia escura sobre bordas brancas ou claras, tipografia clara sobre preto ou fundos escuros.</li>
</ul>
<h2>Proporções e fundos compatíveis</h2>
<ul>
<li><strong>Proporções:</strong> proporção original (margens iguais), <code>4:5</code> (retrato do Instagram), <code>1:1</code>, <code>3:4</code>, <code>16:9</code>, <code>9:16</code> ou qualquer proporção/tamanho personalizado em pixels.</li>
<li><strong>Fundos:</strong> branco, preto, preenchimento desfocado da própria foto (ótimo para fotos horizontais dentro de um quadro vertical 4:5) ou qualquer cor personalizada.</li>
<li><strong>Cópias seguras:</strong> mantenha a resolução total ou limite o lado maior (ex.: 2048px ou 1440px). <strong>Os arquivos originais e RAW nunca são sobrescritos.</strong></li>
</ul>
<h2>Moldura EXIF em uma foto ou em lote</h2>
<ol>
<li><strong>Foto individual:</strong> aperte <kbd>⇧B</kbd> no visualizador, escolha proporção, cor, largura da margem e marque Informações da foto; depois aperte <kbd>Return</kbd> para salvar a cópia. Os últimos ajustes ficam salvos para a próxima vez.</li>
<li><strong>Ensaio inteiro de uma vez:</strong> filtre suas aprovadas com <kbd>1–5</kbd> estrelas ou <kbd>P</kbd>, abra Exportar (<kbd>⌘S</kbd>) ou Converter em lote (<kbd>⇧⌘C</kbd>), ative Moldura + Informações da foto e exporte para uma subpasta limpa.</li>
<li><strong>Predefinição de entrega em um atalho:</strong> se você sempre exporta no mesmo padrão para Instagram (por exemplo, moldura EXIF branca 4:5 + 2048px + remover GPS), salve como <a href="/pt-br/pro/">Predefinição de Exportação Pro</a> e dispare a qualquer hora com <kbd>⌥⌘1</kbd>.</li>
</ol>
<p>Antes de emoldurar suas aprovadas, veja como conferir nitidez lado a lado em <a href="/pt-br/guides/compare-photos-side-by-side-mac/">comparar duas fotos lado a lado no Mac</a> ou conheça todas as ferramentas de inspeção (focus peaking, ponto AF, histograma e zebras) em <a href="/pt-br/features/">Recursos do Flipic Lens</a>.</p>""",
            "howto": [
                "Abra qualquer foto (JPEG, HEIC, PNG ou RAW de câmera) no Flipic Lens no Mac",
                "Aperte ⇧B para abrir a barra de Moldura e marque Informações da foto",
                "Escolha a proporção (Original uniforme, 4:5, 1:1 etc.), o fundo (Branco, Preto, Desfocado ou Personalizado) e o tamanho de saída",
                "Pressione Return para salvar a cópia emoldurada, ou aplique a mesma moldura EXIF em uma pasta inteira via Converter em lote (⇧⌘C)",
            ],
            "faq": [
                (
                    "Adicionar uma moldura EXIF altera minha foto original ou o arquivo RAW?",
                    "Nunca. O Flipic Lens sempre grava uma nova cópia (com sufixo de moldura) e mantém o JPEG ou RAW original intacto.",
                ),
                (
                    "E se a foto não tiver metadados EXIF?",
                    "O Flipic Lens ignora campos vazios sem quebrar o layout e gera uma borda limpa, sólida ou desfocada, sem marcadores quebrados.",
                ),
                (
                    "Posso remover a localização GPS e o serial da câmera ao exportar fotos com moldura?",
                    "Sim. Em Exportar (⌘S) e Converter em lote (⇧⌘C), você pode remover coordenadas GPS e números de série de câmera/lente de forma independente, mantendo a legenda de câmera e exposição na borda.",
                ),
                (
                    "A moldura EXIF para fotos é gratuita?",
                    "Sim. A moldura individual (⇧B), via Exportar (⌘S) e em Converter em lote (⇧⌘C) são todas gratuitas. Apenas as Predefinições de Exportação salvas em vários passos (⌥⌘1–⌥⌘9) fazem parte do Pro.",
                ),
            ],
        },
    ],
}
