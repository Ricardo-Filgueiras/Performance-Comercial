# Design system

Padrão visual do relatório Performance Comercial: cores, tipografia, grade da página, componentes e o tema do Power BI. Serve para que cada guia nova ou redesenhada siga as mesmas regras, seja num visual nativo, seja numa medida que desenha HTML ou SVG.

!!! info "Situação"
    **Aprovado** pelo desenvolvedor em 06/11/2026, na Fase 0 do [Rebrand do dashboard 2026](rebrand-2026.md) (ver [ADR-014](decisoes-tecnicas.md#adr-014-design-system-e-a-regra-html-para-ler-nativo-para-interagir)). Aplicado ao relatório em 17/12/2026, com o **tema claro** ([ADR-016](decisoes-tecnicas.md#adr-016-tema-claro-neutro-como-padrao-com-a-cor-reservada-para-o-que-pede-atencao)). As tabelas de cores, a grade e o menu de seis itens desta página são os da Fase 0, no tema escuro, e ficam como registro. Os valores em vigor estão em `tokens.json` e em [Linguagem visual 2026](#linguagem-visual-2026-fase-2).

!!! warning "Menu revisto em 08/12/2026"
    A [ADR-015](decisoes-tecnicas.md#adr-015-produto-organizado-em-duas-perspectivas-supervisor-e-vendedor) organizou o painel em duas perspectivas. O menu passou a mostrar a Capa e as guias da perspectiva escolhida, e não mais os seis itens fixos citados abaixo (Capa, Comercial, Analítico, Mapa Calor, Vendedores e Insights). Hoje são cinco itens para o supervisor, três para o vendedor e cinco na visão geral.

Os arquivos ficam em `src/projeto/performance-comercial/design-system/`, que fica fora do Git por decisão do desenvolvedor (18/12/2026). Só alguns arquivos antigos estão no repositório. O relatório já leva os fundos e o tema que usa, em `StaticResources`:

| Arquivo | Para que serve |
|---|---|
| `tokens.json` | **Fonte única** das cores, fontes, tamanhos, espaços, cantos e durações. Mude um valor aqui e rode `gerar_tokens.py` |
| `gerar_tokens.py` | Gera `tokens.css` e o tema do Power BI a partir de `tokens.json`, confere o contraste dos pares de texto e, com `--esquema`, valida o tema contra o esquema oficial da Microsoft |
| `tokens.css` | Variáveis CSS geradas (não editar à mão), usadas pela maquete e, depois, pelas medidas HTML |
| `tema-performance-comercial-escuro.json` | Tema do Power BI no tema escuro da Fase 0, gerado, para comparar |
| `tema-performance-comercial.json` | Tema do Power BI (tema claro, o padrão), gerado (não editar à mão): cores, textos, fundo da página, painel de filtros, botões, segmentações, tabelas, matrizes e gráficos |
| `componentes.css` | CSS dos componentes HTML da linguagem 2026 (indicador, barra de meta, ranking, minigráfico, insight, chip, estado vazio) com as micro-interações. Só usa variáveis de `tokens.css` |
| `maquete-v2.html` | Maquete da linguagem 2026: Capa, guia Equipe (supervisor), guia Meu desempenho (vendedor) e catálogo de componentes e estados. Abra no navegador |
| `checar_componentes.py` | Confere as regras dos componentes: nenhuma cor escrita à mão, nenhuma animação longa ou infinita e respeito à opção "menos movimento" |
| `grade-1280x720.svg` | Grade da página com o menu, o cabeçalho e os painéis. Importe no Figma como base do fundo |
| `maquete-comercial.html` | Maquete da Fase 0 (guia Comercial), substituída pela `maquete-v2.html` |
| `gerar_fundos.py` | Lê as cores de `tokens.json` e gera os fundos das guias em SVG e, com `--png`, em PNG 2560 × 1440 (pelo Microsoft Edge). Para uma guia nova, acrescente uma entrada em `GUIAS` |
| `fundos/fundo-<guia>.png` | Fundos prontos, um por guia (o da Comercial, do tema escuro, também em `.svg`). O PNG é o que entra no Power BI |
| `fundos/fundo-transicao-<pagina>.png` | Fundos das quatro guias da visão geral, gerados por `gerar_fundos.py --transicao`. Ver [Fundos de transição](#fundos-de-transicao) |
| `fundos/fundo-*-base.svg` e `.png` | Bases do tema claro (cinza e brilhos), geradas por `gerar_fundos.py --bases --png`. Ver [Fundos da linguagem 2026](#fundos-da-linguagem-2026) |
| `prompt-fundo-capa.md` e `prompt-fundo-guias.md` | Prompts para gerar as bases com IA. Não usados: ficam como referência |
| `fundos/*-guia-ia.png` e `.svg` | Imagens-guia de composição para anexar ao gerador de imagem junto com o prompt |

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
| Composição (categoria, gerente) | Barras nativas para categoria; rosca em HTML para gerente na guia Comercial (medida `69`, desde 17/12/2026) | A barra nativa filtra a guia ao clicar; a rosca em HTML é só leitura, com total e legenda no mesmo visual |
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

!!! note "Tema escuro da Fase 1"
    Os prompts desta seção são do fundo escuro da guia Comercial. Os fundos do tema claro seguem [Fundos da linguagem 2026](#fundos-da-linguagem-2026).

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

## Linguagem visual 2026 (Fase 2)

!!! info "Situação"
    **Aprovada** pelo desenvolvedor em 08/12/2026 na `maquete-v2.html`, com o tema claro ([ADR-016](decisoes-tecnicas.md#adr-016-tema-claro-neutro-como-padrao-com-a-cor-reservada-para-o-que-pede-atencao)). Aplicada ao relatório em 17/12/2026, depois de os componentes passarem no teste do Power BI Desktop (veja [Medidas HTML e os tokens](#medidas-html-e-os-tokens)).

A Fase 2 do [rebrand](rebrand-2026.md) moderniza os componentes do projeto de 2024:

- **Tema claro neutro como padrão** (aprovado em 08/12/2026, [ADR-016](decisoes-tecnicas.md#adr-016-tema-claro-neutro-como-padrao-com-a-cor-reservada-para-o-que-pede-atencao)). Fundo cinza-claro `#F3F4F6`, painéis brancos e texto quase preto `#111827`. Com o fundo neutro, a cor chama a atenção sozinha: ela fica reservada para os dados em destaque, os estados (melhorou, piorou, atenção) e a perspectiva. Nos gráficos de uma série só, as barras ficam cinza (`dado-neutro`) e só o maior valor ou o item escolhido recebe cor. As cores de estado ficaram mais escuras para manter o contraste sobre o branco (verde `#1A7F37`, vermelho `#CF222E`, âmbar `#8A5C00`), e as cores 7 e 8 da paleta foram trocadas. O tema escuro das tabelas acima continua em `tokens.json` como alternativa, e a maquete tem um botão para comparar.
- **Elevação em três níveis** (`sombra-1` nos painéis, `sombra-2`, `sombra-3` nas dicas), no lugar do realce de 1 px do tema escuro.
- **Pontos de atenção com fundo na cor do estado** (verde, âmbar ou vermelho bem claros), para a frase importante não se perder.

- **Fonte única de tokens.** `tokens.json` gera o CSS, o tema do Power BI e as cores dos fundos. Uma cor muda num lugar só.
- **Cor de destaque por perspectiva**, só no menu, no chip do cabeçalho e na linha sob o cabeçalho: azul `#3987E5` para o supervisor, verde-água `#199E70` para o vendedor. Os gráficos seguem a paleta.
- **Cabeçalho** com trilha ("Supervisor › Equipe"), título e um chip com o gerente ou vendedor escolhido e o período. Os seletores continuam nativos.
- **Fundo com profundidade discreta:** dois brilhos radiais suaves na cor da perspectiva fora dos painéis e um realce de 1 px no topo de cada painel.
- **Capa como porta de entrada:** dois cartões de perspectiva (botões nativos transparentes por cima do desenho), uma faixa com os números do painel calculados por DAX e um rodapé com os links e o aviso de que a perspectiva é escolhida, não autenticada.

### Fundos da linguagem 2026

!!! info "Situação"
    Lista de fundos aprovada pelo desenvolvedor em 08/12/2026, e os sete fundos **gerados** no mesmo dia. As bases foram desenhadas por código, e não pela IA: as imagens geradas com os prompts ficaram abaixo das imagens-guia, então as imagens-guia, sem as marcações, viraram as bases. Aplicados ao relatório em 17/12/2026.

São **sete fundos finais**, um por guia, todos em 2560 × 1440 na pasta `fundos/`:

| Fundo | Perspectiva | O que tem |
|---|---|---|
| `fundo-capa.png` | — | Marca, título, subtítulo, selos, os dois cartões de vidro com o texto de cada perspectiva, a base branca da faixa de números e o rodapé com os assentos dos três links |
| `fundo-equipe.png` | Supervisor | Menu, cabeçalho e os seis painéis da guia, com título e ícone. Desde 17/12/2026 a linha de baixo é 20 px mais alta que a da maquete, para caberem as dez unidades |
| `fundo-meu-desempenho.png` | Vendedor | Menu, cabeçalho e os cinco painéis da maquete, com título e ícone |
| `fundo-vendedores.png` | Supervisor | Menu, cabeçalho e os quatro painéis da guia Vendedores da equipe, com título e ícone |
| `fundo-explorar.png` | Supervisor | Menu, cabeçalho e os quatro painéis da guia, com título e ícone |
| `fundo-insights.png` | Supervisor | Menu, cabeçalho e os cinco painéis da guia, com título e ícone |
| `fundo-minha-carteira.png` | Vendedor | Menu, cabeçalho e os quatro painéis da guia (indicadores, Meus clientes, Para visitar e Clientes novos) |

**Como são feitos:** `python gerar_fundos.py --claro` abre a `maquete-v2.html` aprovada no Microsoft Edge, monta cada guia, esconde o que muda com o filtro (números, gráficos, legendas, o chip do cabeçalho, os valores dos seletores e o ano nos títulos de painel) e fotografa a página com a base por trás. Assim o fundo fica igual à maquete, e uma mudança na maquete ou em `tokens.json` chega aos fundos rodando o comando de novo. O vidro da Capa e do menu desfoca a base de verdade.

| Base | Brilhos | Usada em |
|---|---|---|
| `fundo-capa-base.png` | Azul atrás do cartão do supervisor, verde-água atrás do cartão do vendedor, e dois fracos nos cantos | Capa |
| `fundo-supervisor-base.png` | Azul `#3987E5` atrás do menu e nos cantos | Quatro guias do supervisor |
| `fundo-vendedor-base.png` | Verde-água `#199E70` atrás do menu e nos cantos | Duas guias do vendedor |

As bases saem de `python gerar_fundos.py --bases --png`; as cores vêm de `tokens.json`. Rode as bases antes dos fundos finais. Os prompts para tentar a IA (`prompt-fundo-capa.md` e `prompt-fundo-guias.md`) e as imagens-guia `*-guia-ia.png` ficam como referência.

**Fica no fundo** o que não muda com o filtro: menu com ícones, nomes e item ativo na cor da perspectiva, trilha, título da guia, linha do cabeçalho, painéis brancos com título e ícone, assentos com sombra suave dos seletores e dos links, e, na Capa, todos os textos dos cartões. **Fica nos visuais**, por cima: números, gráficos, legendas, o chip com gerente ou vendedor e período, os seletores e os botões nativos transparentes (menu, cartões da Capa e links).

**Como entra no relatório:** o PNG da guia entra em **Formatar página › Plano de fundo da tela**, como em [Como entra no Power BI](#como-entra-no-power-bi-fase-2). As bases não entram direto no Power BI. O tema escuro antigo da guia Comercial (`fundo-comercial.png`) não é mais usado no relatório. Ele ainda pode ser gerado por `python gerar_fundos.py --png`.

#### Fundos de transição

Os fundos da Equipe e do Meu desempenho trazem desenhados o menu e os títulos de painel das guias novas. Esses títulos não batem com os visuais das quatro guias da visão geral. Por isso, desde 17/12/2026, elas usam fundos próprios, criados como **fundos de transição** e mantidos em definitivo, gerados por `python gerar_fundos.py --transicao`:

- O menu tem as páginas da visão geral: Capa, Comercial, Vendedores, Analítico e Mapa calor.
- O cabeçalho traz a trilha, o título da página e três assentos vazios: Ano (x 792, largura 160), Mês (x 960, largura 160) e Filtros (x 1128, largura 136), todos em y 24 com altura 40.
- Os painéis ficam vazios, sem título nem ícone, cada um do tamanho de um visual que já existe. O título fica no próprio visual.

| Página | Fundo | Base | Painéis (x, y, largura × altura) |
|---|---|---|---|
| Comercial | `fundo-transicao-comercial.png` | supervisor | Indicadores 128, 88, 752 × 148 · Evolução 128, 252, 752 × 212 · Gerente 128, 480, 368 × 224 · Produtos 512, 480, 368 × 224 · Ranking por cidade 896, 88, 368 × 616 |
| Vendedores | `fundo-transicao-vendedores.png` | vendedor | Foto 128, 88, 176 × 196 · Indicadores 320, 88, 400 × 196 · Meta 736, 88, 248 × 196 · Anel 1000, 88, 264 × 196 · quatro gráficos 560 × 194 em x 128 e 704, y 300 e 510 |
| Analítico | `fundo-transicao-analitico.png` | supervisor | Matriz 128, 88, 1136 × 616 |
| Mapa Calor | `fundo-transicao-mapa-calor.png` | supervisor | Mapa de calor 128, 88, 560 × 616 · comparações 704, 88 e 704, 404, 560 × 300 |

Os botões do menu ficam em x 12, largura 88, altura 64, nos y 96 (Capa), 168, 240, 312 e 384. As guias das perspectivas usam os fundos finais da tabela acima.

### Componentes HTML

| Componente | O que mostra |
|---|---|
| Indicador | Rótulo, valor, comparação com seta e cor, detalhe e minigráfico opcional dos últimos 12 meses |
| Barra de meta | Trilho, preenchimento na cor do estado (≥ 100% verde, ≥ 90% amarelo, abaixo vermelho) e marca da meta |
| Ranking | Até 10 linhas com posição, nome cortado com reticências, valor, barra e linha de detalhe; o resto vira "+N outros". Destaca a linha do próprio vendedor |
| Minigráfico | SVG dentro do HTML, últimos 12 meses, último ponto destacado |
| Insight | Ícone na cor do estado e frase calculada por DAX |
| Chip | Pílula com o contexto (gerente ou vendedor e período) e dica opcional |
| Estado vazio | "Escolha um gerente", "Sem vendas no período", nunca um número vazio |

### Micro-interações

Todas em CSS, porque o visual HTML Content não executa JavaScript. Só animam posição, escala e opacidade, duram no máximo 400 ms (a entrada em cascata do ranking, até 700 ms no total), não se repetem e são desligadas quando o Windows pede menos movimento.

| Onde | O que acontece |
|---|---|
| Barras de meta e ranking | Crescem da esquerda até o valor ao aparecer |
| Valores dos indicadores | Surgem com uma leve subida |
| Linha do ranking | Ao passar o mouse, ganha fundo e mostra um detalhe (a margem), que também está na dica |
| Minigráfico | Ao passar o mouse, o último ponto cresce e mostra o valor |
| Chips e rótulos com ⓘ | Dica explicando a regra |
| Ranking | Linhas entram em cascata, 30 ms uma depois da outra |
| Botões nativos | Ao passar o mouse, preenchimento branco a 6% (vem do tema) |

Nenhuma informação existe só no passar do mouse: o mesmo texto vai na dica nativa ou fica visível.

## Tema do Power BI

O arquivo `tema-performance-comercial.json` é gerado por `gerar_tokens.py` e leva os tokens para os visuais nativos: cores das séries, cores de estado (`good`, `neutral` e `bad`), a escala sequencial, os textos, o fundo da página, o painel de filtros, visuais sem fundo e sem borda, eixos, legendas, dicas, segmentações, tabelas, matrizes, linhas e rosca. Os botões vêm transparentes, sem texto e sem ícone, com o realce de passar o mouse, porque o menu e os cartões da Capa ficam desenhados no fundo. Em 08/12/2026 o tema passou na validação contra o esquema oficial de temas da Microsoft (versão 2.160). O tema é um só para o relatório; por isso a cor de destaque de cada perspectiva fica nos fundos e nas medidas HTML.

Para aplicar no Power BI Desktop: **Exibir › Temas › Procurar temas** e escolher o arquivo. O tema foi aplicado ao relatório em 17/12/2026, no lugar do "Innovate", e vale para todas as guias.

## Medidas HTML e os tokens

As medidas HTML atuais repetem os valores dos tokens dentro do texto (`#3FB950`, `13px` e assim por diante): o `checar_componentes.py` encontra 20 cores escritas à mão no arquivo de medidas (13 nas medidas antigas e 7 na `68 HTML Anel Meta`, que copia os tokens do tema escuro até existir um bloco de CSS comum). Na Fase 2, `tokens.css` e `componentes.css` passam a ser a fonte de um bloco `<style>` comum, e cada medida HTML só usa os nomes das classes. A forma de levar esse CSS para o modelo (função DAX do usuário ou uma medida comum) depende de um segundo teste, com as funções DAX do usuário.

Em 08/12/2026 o visual HTML Content (lite) passou no teste do Power BI Desktop, feito numa cópia do relatório: aceitou as variáveis CSS, as animações de entrada, o realce ao passar o mouse, o SVG, as dicas, a opção "menos movimento", o vidro e a sombra suave. O vidro só desfoca o que está dentro do mesmo visual; para desfocar o fundo da página, o vidro continua desenhado na imagem de fundo.

## Decisões em aberto

- A ordem das guias que serão redesenhadas depois da Comercial.
