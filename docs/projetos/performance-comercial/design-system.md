# Design system

Padrão visual do relatório Performance Comercial: cores, tipografia, grade da página, componentes e o tema do Power BI. Serve para que cada guia nova ou redesenhada siga as mesmas regras, seja num visual nativo, seja numa medida que desenha HTML ou SVG.

!!! info "Situação"
    **Aprovado** pelo desenvolvedor em 06/11/2026, na Fase 0 do [Rebrand do dashboard 2026](rebrand-2026.md) (ver [ADR-014](decisoes-tecnicas.md#adr-014-design-system-e-a-regra-html-para-ler-nativo-para-interagir)). Ainda não foi aplicado ao relatório: o tema não está carregado e as guias continuam com o visual atual, exceto a faixa de indicadores da guia Comercial.

Os arquivos ficam em `src/projeto/performance-comercial/design-system/`:

| Arquivo | Para que serve |
|---|---|
| `tema-performance-comercial.json` | Tema do Power BI: cores dos gráficos, textos, fundo da página, eixos, dicas e segmentações |
| `grade-1280x720.svg` | Grade da página com o menu, o cabeçalho e os painéis. Importe no Figma como base do fundo |
| `maquete-comercial.html` | Maquete da guia Comercial montada com os componentes. Abra no navegador |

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
| Botão do menu | Botão nativo com ícone e nome, ação "Navegação de página". Seis itens: Capa, Comercial, Analítico, Mapa Calor, Vendedores e Insights | Só o botão nativo navega entre guias |
| Seletor de período | Segmentação nativa em lista suspensa | Precisa filtrar a guia |
| Indicador (KPI) | Medida HTML num visual HTML Content (lite), como a `67 HTML Cartoes KPI` | Tamanho de fonte e layout controlados; é só leitura |
| Barra de meta | Parte do indicador em HTML: trilho `painel-hover` e preenchimento na cor do estado | Só existe para o faturamento: não há meta de resultado nos dados |
| Ranking de cidades | Medida HTML com barra e participação no total, como a `64` | Só leitura; a troca entre Faturamento e Margem continua nos marcadores |
| Evolução no tempo | Gráfico nativo de linhas, com a meta comparável tracejada | Dicas, drill e filtro por clique |
| Composição (categoria, gerente) | Barras ou rosca nativas | Clicar numa fatia filtra a guia |
| Insight | Medida HTML com textos calculados por DAX | Texto fixo fica falso quando o filtro muda |
| Cabeçalho de painel | Desenhado no fundo (ícone e título) | Não precisa de dado |

O visual HTML Content não filtra outros visuais nem navega. Por isso nada que precise de clique é feito em HTML.

**Ícones:** um conjunto só, de traço simples (no estilo Fluent ou Material, em SVG), com 22 a 24 px no menu e 20 px nos cabeçalhos, na cor `acento` ou `texto-2`.

## Tema do Power BI

O arquivo `tema-performance-comercial.json` leva os tokens para os visuais nativos: cores das séries, cores de estado (`good`, `neutral` e `bad`), a escala sequencial, os textos, o fundo da página, visuais sem fundo e sem borda, eixos, legendas, dicas e segmentações.

Para aplicar no Power BI Desktop: **Exibir › Temas › Procurar temas** e escolher o arquivo. O tema substitui o "Innovate" atual, cuja primeira cor de série (`#0F1359`) quase some sobre o fundo azul. Aplicar o tema muda a aparência de todas as guias, por isso fica para a Fase 2.

## Medidas HTML e os tokens

As medidas HTML repetem os valores dos tokens dentro do texto (`#3FB950`, `13px` e assim por diante). Ao mudar um token, procure o valor nas medidas da pasta `.Visuais SVG`. Numa etapa seguinte, uma medida com um bloco `<style>` comum pode concentrar esses valores em classes CSS, para que cada medida HTML só use os nomes das classes.

## Decisões em aberto

- O fundo de cada guia, feito no Figma ou com IA sobre a grade.
- A ordem das guias que serão redesenhadas depois da Comercial.
