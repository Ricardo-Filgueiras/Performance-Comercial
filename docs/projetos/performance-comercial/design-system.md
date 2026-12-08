# Design system

Padrão visual do relatório Performance Comercial: cores, tipografia, grade da página, componentes e o tema do Power BI. Serve para que cada guia nova ou redesenhada siga as mesmas regras, seja num visual nativo, seja numa medida que desenha HTML ou SVG.

!!! info "Situação"
    **Aprovado** pelo desenvolvedor em 06/11/2026, na Fase 0 do [Rebrand do dashboard 2026](rebrand-2026.md) (ver [ADR-014](decisoes-tecnicas.md#adr-014-design-system-e-a-regra-html-para-ler-nativo-para-interagir)). Ainda não foi aplicado ao relatório: o tema não está carregado e as guias continuam com o visual atual, exceto a faixa de indicadores da guia Comercial.

!!! warning "Menu revisto em 08/12/2026"
    A [ADR-015](decisoes-tecnicas.md#adr-015-produto-organizado-em-duas-perspectivas-supervisor-e-vendedor) organizou o painel em duas perspectivas. O menu passa a mostrar a Capa e as guias da perspectiva escolhida, e não mais os seis itens fixos citados abaixo (Capa, Comercial, Analítico, Mapa Calor, Vendedores e Insights). A grade de seis botões continua; os itens e a cor de destaque de cada perspectiva entram com a linguagem visual 2026 (Fase 2 do [rebrand](rebrand-2026.md)).

Os arquivos ficam em `src/projeto/performance-comercial/design-system/`:

| Arquivo | Para que serve |
|---|---|
| `tema-performance-comercial.json` | Tema do Power BI: cores dos gráficos, textos, fundo da página, eixos, dicas e segmentações |
| `grade-1280x720.svg` | Grade da página com o menu, o cabeçalho e os painéis. Importe no Figma como base do fundo |
| `maquete-comercial.html` | Maquete da guia Comercial montada com os componentes. Abra no navegador |
| `gerar_fundos.py` | Gera os fundos das guias em SVG e, com `--png`, em PNG 2560 × 1440 (pelo Microsoft Edge). Para uma guia nova, acrescente uma entrada em `GUIAS` |
| `fundos/fundo-<guia>.svg` e `.png` | Fundos prontos. O PNG é o que entra no Power BI |

## Princípios

1. **O relatório responde a três perguntas:** qual é a situação atual, onde estão os melhores e os piores resultados, e o que merece atenção. Cada painel responde a pelo menos uma delas.
2. **Leitura de cima para baixo:** resultado geral (indicadores), evolução, composição e, por fim, atenção (insights).
3. **Nenhum número sem contexto:** todo indicador mostra uma comparação (ano anterior, meta) ou explica por que não mostra ("Escolha um ano para comparar", "Meta: não se aplica a este filtro").
4. **Cor tem função:** azul identifica, verde e vermelho dizem se melhorou ou piorou, amarelo pede atenção. Decoração fica no fundo, não em visuais.
5. **HTML para ler, nativo para interagir** (ver [Componentes](#componentes)).

## Tokens

Os mesmos valores valem para o tema JSON e para o CSS das medidas HTML.

### Superfícies e texto

| Token | Valor | Uso | Contraste sobre o painel |
|---|---|---|---|
| `fundo` | `#0A1A4A` | Fundo da página | — |
| `menu` | `#0D1F55` | Menu lateral | — |
| `painel` | `#0F2557` | Fundo dos painéis | — |
| `painel-elevado` | `#15306A` | Seletores, dicas, cabeçalho de visual | — |
| `painel-hover` | `#1C3A7A` | Trilho de barras, linhas de grade, item ativo | — |
| `borda` | `rgba(255,255,255,.10)` | Contorno dos painéis | — |
| `texto` | `#FFFFFF` | Valores e títulos | 14,8 : 1 |
| `texto-2` | `#C9CCE0` | Rótulos e textos de apoio | 9,3 : 1 |
| `texto-3` | `#9AA3B5` | Legendas, período, avisos | 5,8 : 1 |

### Estado e destaque

| Token | Valor | Uso | Contraste sobre o painel |
|---|---|---|---|
| `acento` | `#3987E5` | Série principal, item ativo do menu, barras de ranking | 4,1 : 1 |
| `positivo` | `#3FB950` | Melhorou (sempre com ▲) | 5,8 : 1 |
| `negativo` | `#FF6B6B` | Piorou (sempre com ▼) | 5,3 : 1 |
| `atencao` | `#E3B341` | Atenção, meta entre 90% e 100% | 7,6 : 1 |
| `meta` | `#C9CCE0`, tracejado | Linha de meta nos gráficos | 9,3 : 1 |

As cores de estado são reservadas: não são usadas como cor de série. E nunca aparecem sozinhas: vêm com seta, ícone ou texto.

O vermelho de queda passou de `#F85149` para `#FF6B6B`, porque o anterior ficava em 4,4 : 1, abaixo do mínimo de 4,5 : 1 para texto pequeno.

### Paleta dos gráficos

Para séries e categorias, sempre nesta ordem e sem repetir cor:

| Ordem | Cor | Valor |
|---|---|---|
| 1 | azul | `#3987E5` |
| 2 | laranja | `#D95926` |
| 3 | verde-água | `#199E70` |
| 4 | violeta | `#9085E9` |
| 5 | magenta | `#D55181` |

Validada sobre o painel `#0F2557` com o validador de paletas da skill `dataviz` (06/11/2026): todas as cores ficam na faixa de luminosidade do modo escuro, têm contraste de pelo menos 3 : 1 com o painel e se distinguem entre vizinhas também para daltonismo (diferença mínima 9,4; meta 8). As três primeiras se distinguem entre si em qualquer combinação. Com mais de cinco categorias, agrupe o resto em "Outros".

Para intensidade (o mapa de calor, por exemplo), use uma só cor: de `#184F95` (valor baixo, perto do fundo) a `#CDE2FB` (valor alto).

### Tipografia

Fonte única: **Segoe UI**.

| Token | Tamanho | Peso | Uso |
|---|---|---|---|
| `fs-titulo-pag` | 26 px | seminegrito | Título da guia |
| `fs-valor` | 26 px | seminegrito | Valor do indicador |
| `fs-titulo` | 14 px | seminegrito | Título de painel |
| `fs-texto` | 13 px | normal ou seminegrito | Rótulos, comparação, ranking |
| `fs-detalhe` | 12 px | normal | Linha de detalhe, percentuais |
| `fs-legenda` | 11 px | normal | Legendas, menu, período |

Nada abaixo de 11 px. Os SVGs dentro do cartão nativo chegavam a 6 px na tela, e foi isso que motivou a faixa de indicadores em HTML.

### Espaços e cantos

Espaços de 4, 8, 12 e 16 px. Cantos arredondados de 12 px nos painéis e no menu, e de 8 px nos seletores.

## Grade da página

Página de 1280 × 720. Margem de 16 px, espaço de 16 px entre painéis e três colunas de 368 px na área de conteúdo, que vai de x = 128 a x = 1264.

| Área | x | y | largura × altura |
|---|---:|---:|---|
| Menu lateral | 0 | 0 | 112 × 720 |
| Logo | 28 | 16 | 56 × 56 |
| Botões do menu | 12 | 96, 168, 240, 312, 384, 456 | 88 × 64 cada: Capa, Comercial, Analítico, Mapa Calor, Vendedores, Insights |
| Cabeçalho (título e período) | 128 | 16 | 1136 × 56 |
| Seletor de período | 1064 | 24 | 200 × 40 |
| Linha de indicadores | 128, 512, 896 | 88 | 368 × 108 cada (ou 1136 × 108 numa medida só) |
| Painel largo do meio | 128 | 212 | 752 × 240 |
| Painel estreito do meio | 896 | 212 | 368 × 240 |
| Linha de baixo | 128, 512, 896 | 468 | 368 × 236 cada |

O fundo desenhado no Figma traz o menu, os painéis e os ícones dos cabeçalhos. Os visuais do Power BI ficam por cima, sem fundo e sem borda, que é o padrão do tema. Assim a guia deixa de ter formas e imagens decorativas como visuais separados.

## Componentes

| Componente | Como é feito | Por quê |
|---|---|---|
| Botão do menu | Ícone e nome desenhados no fundo; por cima, um botão nativo transparente com ação "Navegação de página". Seis itens: Capa, Comercial, Analítico, Mapa Calor, Vendedores e Insights | Só o botão nativo navega entre guias; o desenho no fundo dá ícones e rótulos melhores que os do botão nativo |
| Seletor de período | Segmentação nativa em lista suspensa | Precisa filtrar a guia |
| Indicador (KPI) | Medida HTML num visual HTML Content (lite), como a `67 HTML Cartoes KPI` | Tamanho de fonte e layout controlados; é só leitura |
| Barra de meta | Parte do indicador em HTML: trilho `painel-hover` e preenchimento na cor do estado | Só existe para o faturamento: não há meta de resultado nos dados |
| Ranking de cidades | Medida HTML com barra e participação no total, como a `64` | Só leitura; a troca entre Faturamento e Margem continua nos marcadores |
| Evolução no tempo | Gráfico nativo de linhas, com a meta comparável tracejada | Dicas, drill e filtro por clique |
| Composição (categoria, gerente) | Barras ou rosca nativas | Clicar numa fatia filtra a guia |
| Insight | Medida HTML com textos calculados por DAX | Texto fixo fica falso quando o filtro muda |
| Cabeçalho de painel | Desenhado no fundo (ícone e título) | Não precisa de dado |

O visual HTML Content não filtra outros visuais nem navega. Por isso nada que precise de clique é feito em HTML.

**Ícones:** desenhados no fundo (ver [Fundo das guias](#fundo-das-guias-fase-1)). Um conjunto só, de traço simples (no estilo Fluent ou Material, em SVG), com 22 a 24 px no menu e 20 px nos cabeçalhos, na cor `acento` ou `texto-2`.

## Fundo das guias (Fase 1)

Cada guia tem uma imagem de fundo própria, desenhada no Figma (ou com IA) sobre `grade-1280x720.svg`. A imagem leva tudo o que **não muda com o filtro**: superfícies, menu, logo, títulos e ícones. Tudo o que muda (números, gráficos, período, rótulos dinâmicos) fica nos visuais, por cima.

!!! success "Fundo da guia Comercial pronto"
    `fundos/fundo-comercial.png` (2560 × 1440, cerca de 175 KB) foi gerado em 07/11/2026 por `gerar_fundos.py`, direto das posições da grade e dos tokens, sem ajuste manual. O Figma e os prompts abaixo continuam valendo para quem quiser um acabamento diferente.

### O que vai na imagem

| Camada | Conteúdo | Valores |
|---|---|---|
| 1. Fundo | Cor `fundo` em toda a página. Opcional: um brilho radial discreto, fora dos painéis | `#0A1A4A`; brilho em `#15306A`, no canto superior direito, com no máximo 30% de opacidade |
| 2. Menu lateral | Faixa de x = 0 a 112, altura total | `menu` `#0D1F55`; linha de 1 px em `borda` na borda direita |
| 3. Logo | Monograma ou marca pessoal, centrado na área 28, 16, 56 × 56 | Sem logo de empresa real: o portfólio usa dados fictícios |
| 4. Itens do menu | Seis itens de 88 × 64 em x = 12 e y = 96, 168, 240, 312, 384, 456. Ícone de 24 px centrado, a partir de y + 10; nome em 11 px centrado, com linha de base em y + 52 | Inativo: ícone e nome em `texto-2` `#C9CCE0`, sem fundo. Ativo: fundo `painel-hover` `#1C3A7A` com cantos de 12 px, barra de 3 × 32 px em `acento` `#3987E5` encostada à esquerda e centrada na altura, ícone em `acento` e nome em `texto` `#FFFFFF` seminegrito |
| 5. Cabeçalho | Título da guia em x = 128, com linha de base em y = 46 | 26 px seminegrito, `texto`. Deixe livres a área 1064, 24, 200 × 40 (seletor de período) e a faixa de y = 52 a 72 sob o título (período, que é dinâmico) |
| 6. Painéis | Retângulos da grade com cantos de 12 px | `painel` `#0F2557` sólido, contorno de 1 px em `borda` (branco a 10%). Sombra opcional: deslocamento 0, 4, desfoque 16, preto a 25% |
| 7. Cabeçalho de painel | Ícone de 20 px em (x + 16, y + 12) e título a partir de x + 44, com linha de base em y + 28 | Ícone em `acento`; título em 14 px seminegrito, `texto` |

Os três painéis de indicadores (y = 88) ficam **sem ícone e sem título**: a medida HTML já escreve o nome, o valor e a comparação.

### O que não vai na imagem

- Números, valores, legendas de gráfico, eixos e o período analisado.
- O seletor de período e a troca Faturamento | Margem do painel de cidades: são segmentação e botões nativos.
- Texturas, fotos ou gradientes **dentro** dos painéis. O texto dos visuais precisa do painel sólido para manter o contraste medido nos tokens.
- A camada de guias vermelhas, os textos de coordenadas e os contornos tracejados da grade. Apague-os antes de exportar.

### Painéis da guia Comercial

| Painel | x | y | largura × altura | Ícone | Título |
|---|---:|---:|---|---|---|
| Indicadores 1, 2 e 3 | 128, 512, 896 | 88 | 368 × 108 cada | — | — |
| Evolução | 128 | 212 | 752 × 240 | linha em alta | Evolução do faturamento |
| Cidades | 896 | 212 | 368 × 240 | marcador de mapa | Desempenho por cidade |
| Categoria | 128 | 468 | 368 × 236 | caixa ou camadas | Faturamento por categoria |
| Gerentes | 512 | 468 | 368 × 236 | pessoas | Faturamento por gerente |
| Insights | 896 | 468 | 368 × 236 | lâmpada | Insights |

Os visuais entram com 16 px de folga das bordas do painel, e o conteúdo começa em y + 44, abaixo do cabeçalho do painel.

### Ícones do menu

| Item | Ícone sugerido (Fluent ou Material, contorno) |
|---|---|
| Capa | casa |
| Comercial | gráfico de linha em alta |
| Analítico | tabela |
| Mapa Calor | grade de células |
| Vendedores | pessoas |
| Insights | lâmpada |

### Exportação

- **Formato:** PNG em 2560 × 1440 (2×), para ficar nítido em telas de alta densidade. Se o arquivo passar de 500 KB, comprima (com TinyPNG, por exemplo) ou exporte em 1280 × 720.
- **Nome e pasta:** `fundo-<guia>.png` em `src/projeto/performance-comercial/design-system/fundos/`, por exemplo `fundo-comercial.png`.
- **Uma imagem por guia**, porque o item ativo do menu e os títulos dos painéis mudam. No Figma, faça o menu como componente com variantes por item ativo, para gerar as outras guias rápido.
- **Fonte:** Segoe UI. No Figma pelo navegador, instale o Figma Font Helper para usar a fonte do Windows.

### Gerar com IA

Geradores de imagem não acertam posições em pixel nem escrevem texto pequeno com nitidez. Por isso o caminho recomendado é **editar a grade**: exporte `grade-1280x720.svg` como PNG (no Figma ou abrindo no navegador) e anexe ao gerador junto com o prompt A. Se o resultado sair com textos tortos, use o prompt B, que gera só as superfícies, e escreva títulos, nomes do menu e ícones no Figma.

Em qualquer caso, confira o resultado sobre a grade no Figma (camada da grade a 50% por cima) antes de exportar.

**Prompt A: editar a grade anexada**

```text
Edit the attached image. It is a 1280x720 wireframe of a Power BI dashboard background. Keep the exact layout: every rectangle must stay in the same position and size. Do not move, resize, add or remove any panel.

Turn it into a polished, flat, modern dark dashboard background:
- Remove all red guide lines, all small coordinate labels (like "x 128 · y 88 · 368 × 108"), the dashed outlines, the header placeholder text "subtítulo / período analisado" and the "seletor de período (nativo)" box. Leave those areas empty.
- Page background: solid deep navy #0A1A4A, with one very subtle soft radial glow of #15306A in the top-right corner, outside the panels only.
- Left sidebar (the 112 px strip): solid #0D1F55 with a thin 1 px line of white at 10% opacity on its right edge.
- Logo area at the top of the sidebar: a simple geometric monogram "PC" in #3987E5, no company logo.
- Sidebar items, top to bottom: Capa, Comercial, Analítico, Mapa Calor, Vendedores, Insights. Each item is a centered 24 px outline icon (house, rising line chart, table, grid of cells, two people, light bulb) with its label below in 11 px Segoe UI. Inactive items: icon and label in #C9CCE0, no background. The "Comercial" item is active: rounded 12 px background #1C3A7A, a 3 px wide accent bar #3987E5 on its left edge, icon in #3987E5 and label in white semibold.
- Header: keep the title "Performance Comercial" in white, Segoe UI semibold, 26 px, left aligned.
- Panels: solid #0F2557, 12 px rounded corners, 1 px border of white at 10% opacity, very soft drop shadow. No gradient, texture or pattern inside the panels.
- Panel headers: replace each small square placeholder with a 20 px outline icon in #3987E5 (rising line for "Evolução do faturamento", map pin for "Desempenho por cidade", stacked layers for "Faturamento por categoria", people for "Faturamento por gerente", light bulb for "Insights"). Keep each title in white Segoe UI semibold 14 px.
- The three top panels (Indicador 1, 2 and 3) must have no icon and no text: remove their titles and leave them empty.
- Everything else inside the panels stays empty: no charts, numbers, axes, legends or fake data.

Style: clean corporate fintech dashboard, flat design, crisp vector edges, consistent thin-stroke icon set, high contrast text, no 3D, no glassmorphism, no neon. Output 16:9, 2560x1440.
```

**Prompt B: só as superfícies, sem texto**

```text
A clean, flat, dark dashboard background, 16:9, 2560x1440, vector style, no text, no letters, no icons, no charts, no numbers.

Layout (percentages of width and height):
- Left sidebar from 0% to 8.75% of the width, full height, solid #0D1F55, thin 1 px line of white at 10% opacity on its right edge. Inside it, one rounded rectangle highlight #1C3A7A at 1% to 7.8% of the width and 23.3% to 32.2% of the height, with a thin vertical accent bar #3987E5 on its left edge.
- Page background #0A1A4A everywhere else, with a very subtle soft radial glow of #15306A in the top-right corner.
- Panels, all solid #0F2557 with 12 px rounded corners, 1 px border of white at 10% opacity and a very soft shadow, with even 16 px gaps:
  - Top row: three equal panels from 10% to 98.75% of the width, from 12.2% to 27.2% of the height.
  - Middle row: one wide panel from 10% to 68.75% of the width and one narrow panel from 70% to 98.75%, both from 29.4% to 62.8% of the height.
  - Bottom row: three equal panels from 10% to 98.75% of the width, from 65% to 97.8% of the height.
- Empty band at the top (2.2% to 10% of the height) for the title.

Style: corporate fintech, minimal, crisp edges, no gradients or textures inside the panels, no 3D, no glassmorphism, no neon, no people, no photos.
```

**O que evitar no resultado** (se o gerador aceitar prompt negativo): `text artifacts, garbled letters, fake numbers, charts, 3D, glassmorphism, neon glow, textures inside panels, misaligned panels, extra panels, watermark, company logo`.

### Como entra no Power BI (Fase 2)

Em **Formatar página › Plano de fundo da tela**: imagem `fundo-<guia>.png`, ajuste "Ajustar" e transparência de 0%. Em **Papel de parede**: a cor `fundo`. Por cima de cada item do menu fica um botão nativo transparente, sem texto e sem ícone, com realce de passagem do mouse (branco a 6%) e dica de navegação com o nome da guia.

O texto da imagem não é lido por leitores de tela. Por isso cada visual leva, no texto alternativo, o mesmo título que aparece no fundo, e cada botão do menu leva o nome da guia.

## Tema do Power BI

O arquivo `tema-performance-comercial.json` leva os tokens para os visuais nativos: cores das séries, cores de estado (`good`, `neutral` e `bad`), a escala sequencial, os textos, o fundo da página, visuais sem fundo e sem borda, eixos, legendas, dicas e segmentações.

Para aplicar no Power BI Desktop: **Exibir › Temas › Procurar temas** e escolher o arquivo. O tema substitui o "Innovate" atual, cuja primeira cor de série (`#0F1359`) quase some sobre o fundo azul. Aplicar o tema muda a aparência de todas as guias, por isso fica para a Fase 2.

## Medidas HTML e os tokens

As medidas HTML repetem os valores dos tokens dentro do texto (`#3FB950`, `13px` e assim por diante). Ao mudar um token, procure o valor nas medidas da pasta `.Visuais SVG`. Numa etapa seguinte, uma medida com um bloco `<style>` comum pode concentrar esses valores em classes CSS, para que cada medida HTML só use os nomes das classes.

## Decisões em aberto

- A ordem das guias que serão redesenhadas depois da Comercial.
