# Mapa Calor

## Para que serve

Mostra quando as vendas acontecem: faturamento por mês e por dia da semana, com a comparação contra o ano anterior (*deduzido dos visuais*).

## Como ler

- **Mapa de calor:** faturamento por mês e dia da semana, numa medida HTML só ([`71 HTML Mapa Calor`](../medidas-dax/visuais-svg.md#71-html-mapa-calor)). Cada célula mostra o valor, e quanto mais escuro o azul, maior o faturamento. O maior valor tem contorno e é citado no topo. Traz ainda os totais de cada mês, de cada dia da semana e o geral. Célula cinza com traço: sem vendas. É só leitura: clicar numa célula não filtra os outros visuais.
- Dois **gráficos de linha**: faturamento do ano atual contra o do ano anterior, mês a mês, e o mesmo comparativo acumulado no ano.
- **Filtros:** mês, ano e unidade, em menus suspensos no cabeçalho.

## Navegação

O menu lateral tem cinco botões, para [Capa](capa.md), [Comercial](comercial.md), [Vendedores](vendedores.md), [Analítico](analitico.md) e [Mapa Calor](mapa-calor.md).

??? info "Detalhes técnicos"

    | Propriedade | Valor |
    |---|---|
    | Nome de exibição | Mapa Calor |
    | Ordem no relatório | 5 de 14 |
    | Oculta | sim (`HiddenInViewMode`) |
    | Tipo | página |
    | Tamanho | 1280 × 720 |
    | Identificador | `63e9cbba0eae4018dcf4` |
    | Visuais | 11 |

    **Tipos de visual:** `actionButton` (5), `slicer` (3), `lineChart` (2), `htmlContent443BE3AD55E043BF878BED274D3A6865` (1).

    **Medidas usadas:** [`71 HTML Mapa Calor`](../medidas-dax/visuais-svg.md#71-html-mapa-calor), [`01 Faturamento`](../medidas-dax/01-principais.md#01-faturamento), [`20 Faturamento Acumulado`](../medidas-dax/02-temporais.md#20-faturamento-acumulado), [`21 Faturamento Acumulado LY`](../medidas-dax/02-temporais.md#21-faturamento-acumulado-ly), [`22 Faturamento LY`](../medidas-dax/02-temporais.md#22-faturamento-ly).

    **Colunas usadas:**

    | Tabela | Colunas |
    |---|---|
    | `dCalendario` | `Ano`, `Mes Abreviado`, `Nome do Mês`, `Semana dia Nome`, `Semana dia Num`, `Mês` |
    | `dUnidades` | `Unidade` |

    **Regras específicas da guia:** segmentações de dados (filtros) por `Ano`, `Nome do Mês`, `Unidade`.
