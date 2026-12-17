# Comercial

## Para que serve

Visão geral do desempenho comercial: quanto se faturou, com que resultado e margem, como isso evoluiu no tempo e como se distribui por gerente, produto e cidade (*deduzido dos visuais*).

## Como ler

- **Faixa de indicadores:** faturamento, resultado e margem, desenhados em HTML pela medida [`67 HTML Cartoes KPI`](../medidas-dax/visuais-svg.md#67-html-cartoes-kpi) num visual HTML Content (lite). Cada indicador mostra:
    - a variação contra o ano anterior, com seta e cor. Na margem, a variação é em pontos percentuais (`36 Margem YoY p.p.`). Com mais de um ano no filtro, aparece "Escolha um ano para comparar";
    - no faturamento, o atingimento da meta comparável (`44 Porcentagem Meta Comparavel`), que considera só os meses com vendas e mostra "não se aplica a este filtro" com filtro de unidade, forma de pagamento, cidade, produto ou status, porque a meta existe só por vendedor e mês;
    - no resultado e na margem, o valor do ano anterior.

    No canto superior direito, o período analisado e o aviso de dados fictícios (`55 Periodo Analisado`).
- **Evolução Faturamento:** gráfico nativo do faturamento por mês, com a meta comparável em linha tracejada (`45 Meta Grafico Evolucao`). Com um ano no filtro, o rótulo mostra também a variação contra o mês anterior (`56 Rotulo Variacao Mensal`). A meta some no nível de dia e com filtro de unidade, forma de pagamento, cidade, produto ou status. Com mais de um ano no filtro, é preciso rolar o gráfico para ver o período inteiro. Ao passar o mouse, a dica de ferramenta [evolução do faturamento](dica-evolucao-faturamento.md) mostra mês, faturamento, meta e porcentagem da meta.
- **Rosca por gerente:** faturamento por gerente, desenhado em HTML pela medida `69 HTML - Visual 03 - Comerical - Medida`, com o total no centro e o percentual e o valor na legenda. É só leitura: clicar numa fatia não filtra a guia. A dica de ferramenta [gerente e vendedores](dica-gerente-vendedores.md) compara o faturamento atual com o do ano anterior.
- **Barras por produto:** faturamento por categoria, produto e subcategoria. A dica de ferramenta [tabela de vendedores](dica-tabela-vendedores.md) detalha por vendedor.
- **Cidades:** uma tabela personalizada em HTML/SVG, que mostra faturamento abreviado e variação da margem por cidade (e alterna os dois ao passar o mouse). Há também uma tabela nativa com cidade, faturamento e margem, hoje oculta. Os botões que alternavam as duas visões continuam na guia, mas sem efeito, porque os marcadores saíram do relatório.
- **Filtros:** mês, ano e unidade, em menus suspensos no cabeçalho. Com unidade filtrada, a meta não aparece. Os mesmos três, mais vendedor e forma de pagamento, também ficam num painel hoje oculto, sem botão que o abra (ver [Navegação em transição](index.md#navegacao-em-transicao)).

## Navegação

| Botão | Destino |
|---|---|
| Menu lateral (cinco botões) | [Capa](capa.md), Comercial, [Vendedores](vendedores.md), [Analítico](analitico.md) e [Mapa Calor](mapa-calor.md) |
| "Botão desempenho on" e "Botão Rank off" | sem efeito: os marcadores que eles usavam não existem mais |

Outros três botões, também ligados a marcadores que não existem mais, estão ocultos. Ver [Navegação em transição](index.md#navegacao-em-transicao).

??? info "Detalhes técnicos"

    | Propriedade | Valor |
    |---|---|
    | Nome de exibição | Comercial |
    | Ordem no relatório | 2 de 14 |
    | Oculta | sim (`HiddenInViewMode`) |
    | Tipo | página |
    | Tamanho | 1280 × 720 |
    | Identificador | `98d137a6b23a0f270828` |
    | Visuais | 25 (mais 2 grupos) |

    **Tipos de visual:** `actionButton` (10), `slicer` (8), `htmlContent443BE3AD55E043BF878BED274D3A6865` (3), `group` (2), `areaChart` (1), `clusteredBarChart` (1), `image` (1), `tableEx` (1).

    **Medidas usadas:** [`01 Faturamento`](../medidas-dax/01-principais.md#01-faturamento), [`10 Margem`](../medidas-dax/01-principais.md#10-margem), [`45 Meta Grafico Evolucao`](../medidas-dax/03-formatacoes.md#45-meta-grafico-evolucao), [`56 Rotulo Variacao Mensal`](../medidas-dax/03-formatacoes.md#56-rotulo-variacao-mensal), [`64 SVG Tabela HTML Content Lite v1`](../medidas-dax/visuais-svg.md#64-svg-tabela-html-content-lite-v1), [`67 HTML Cartoes KPI`](../medidas-dax/visuais-svg.md#67-html-cartoes-kpi), [`69 HTML - Visual 03 - Comerical - Medida`](../medidas-dax/visuais-svg.md#69-html-visual-03-comerical-medida).

    **Colunas usadas:**

    | Tabela | Colunas |
    |---|---|
    | `dCalendario` | `Ano`, `Dia`, `Mes Abreviado`, `Nome do Mês` |
    | `dClientes` | `Cidade` |
    | `dPagamento` | `Forma de Pagamento` |
    | `dProdutos` | `Categoria`, `Produto`, `Subcategoria` |
    | `dUnidades` | `Unidade` |
    | `dVendedores` | `Vendedor` |

    **Regras específicas da guia:** segmentações de dados (filtros) por `Ano`, `Forma de Pagamento`, `Nome do Mês`, `Unidade`, `Vendedor`; dicas de ferramenta usadas: [TooltipRosca](dica-gerente-vendedores.md), [TooltiposGrafico01](dica-evolucao-faturamento.md), [TooltiposTabela](dica-tabela-vendedores.md).
