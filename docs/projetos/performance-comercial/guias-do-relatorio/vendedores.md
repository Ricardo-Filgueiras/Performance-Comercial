# Vendedores

## Para que serve

Desempenho dos vendedores no período: valores, meta e evolução diária (*deduzido dos visuais*).

## Como ler

- **Foto do vendedor:** um cartão exibe a imagem do endereço guardado em `dVendedores[URL Foto]`.
- **Indicadores:** faturamento, margem, resultado e comissão, com a variação contra o ano anterior, numa medida HTML só (`70 HTML Cartoes Vendedor`). Com mais de um ano no filtro, aparece "Escolha um ano".
- **Meta:** um cartão com a meta comparável (só os meses com vendas) e a diferença para ela, e um anel com o percentual de atingimento, desenhado em HTML pela medida [`68 HTML Anel Meta`](../medidas-dax/visuais-svg.md#68-html-anel-meta). Abaixo do anel aparecem o faturamento e a meta do filtro. O anel fica verde, laranja-escuro ou vermelho, conforme [as regras de metas](../regras-de-negocio.md#metas). Com filtro de unidade, o anel avisa que a meta não se aplica. Até 08/12/2026 era um velocímetro feito com o visual personalizado PureViz.
- **Um vendedor só:** a guia não tem filtro de vendedor, e a foto mostra o primeiro da lista. Para ver uma pessoa, use [Meu desempenho](meu-desempenho.md).
- **Evolução diária:** três gráficos de linha (faturamento, comissão e positivação de clientes por dia) e um de colunas (resultado por dia).
- **Filtros:** mês, ano e unidade, em menus suspensos no cabeçalho.

## Navegação

O menu lateral tem cinco botões, para [Capa](capa.md), [Comercial](comercial.md), [Vendedores](vendedores.md), [Analítico](analitico.md) e [Mapa Calor](mapa-calor.md).

??? info "Detalhes técnicos"

    | Propriedade | Valor |
    |---|---|
    | Nome de exibição | Vendedores |
    | Ordem no relatório | 3 de 14 |
    | Oculta | sim (`HiddenInViewMode`) |
    | Tipo | página |
    | Tamanho | 1280 × 720 |
    | Identificador | `690519eebc3669f09dfa` |
    | Visuais | 16 |

    **Tipos de visual:** `actionButton` (5), `slicer` (3), `lineChart` (3), `cardVisual` (2), `htmlContent443BE3AD55E043BF878BED274D3A6865` (2), `clusteredColumnChart` (1).

    **Medidas usadas:** [`01 Faturamento`](../medidas-dax/01-principais.md#01-faturamento), [`07 Comissao`](../medidas-dax/01-principais.md#07-comissao), [`09 Resultado`](../medidas-dax/01-principais.md#09-resultado), [`10 Margem`](../medidas-dax/01-principais.md#10-margem), [`12 Positivação Clientes`](../medidas-dax/01-principais.md#12-positivacao-clientes), [`42 Diferença Meta`](../medidas-dax/01-principais.md#42-diferenca-meta), [`43 Meta Comparavel`](../medidas-dax/01-principais.md#43-meta-comparavel), [`53 Max Y Visual 01 pg Vendedores`](../medidas-dax/04-auxiliares.md#53-max-y-visual-01-pg-vendedores), [`68 HTML Anel Meta`](../medidas-dax/visuais-svg.md#68-html-anel-meta), [`70 HTML Cartoes Vendedor`](../medidas-dax/visuais-svg.md#70-html-cartoes-vendedor) e, dentro dela, as medidas de variação e de ano anterior.

    **Colunas usadas:**

    | Tabela | Colunas |
    |---|---|
    | `dCalendario` | `Ano`, `Dia`, `Nome do Mês` |
    | `dUnidades` | `Unidade` |
    | `dVendedores` | `URL Foto` |

    **Regras específicas da guia:** segmentações de dados (filtros) por `Ano`, `Nome do Mês`, `Unidade`.
