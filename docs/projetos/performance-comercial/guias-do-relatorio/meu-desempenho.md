# Meu desempenho

## Para que serve

Primeira guia da perspectiva **Vendedor**. Mostra os números de um vendedor num ano e responde às perguntas do cartão da [Capa](capa.md): como estou contra a meta e o ano anterior, qual a minha posição na equipe e quais clientes ganhei, perdi e preciso visitar.

## Como ler

- **Filtros:** vendedor e ano, sempre com um escolhido de cada. São os mesmos de [Minha carteira](minha-carteira.md) e não mudam os filtros das outras guias. A etiqueta ao lado mostra o vendedor, a equipe e o ano.
- **Indicadores:** faturamento, meta, resultado, margem e comissão, contra o mesmo período do ano anterior. A meta conta só os meses com vendas, por isso 2021 vai de janeiro a abril.
- **Meu faturamento por mês:** o ano escolhido, o ano anterior e a meta, em milhões de reais.
- **Minha posição na equipe:** os vendedores do mesmo gerente, do maior para o menor faturamento, com a porcentagem da meta de cada um e a distância da média da equipe (que inclui o próprio vendedor).
- **Minha carteira:** quantos clientes compraram, quantos são novos e quantos ficaram inativos, o peso dos dez maiores e o maior cliente que não voltou a comprar.
- **Clientes positivados por mês:** clientes que compraram em cada mês, com o maior mês em azul.

Clicar num mês de um dos gráficos filtra os outros painéis por esse mês. Os painéis de indicadores, posição e carteira são só leitura.

## Regras

| Termo | Regra |
|---|---|
| Cliente novo | Comprou no período e nunca tinha comprado deste vendedor antes |
| Cliente inativo | Comprou deste vendedor no mesmo período do ano anterior e não comprou no período |
| Sem histórico | Em 2018, o primeiro ano dos dados, novos e inativos aparecem com traço |

As carteiras se sobrepõem: o mesmo cliente compra de vários vendedores. Por isso novos e inativos não somam entre vendedores.

## Navegação

O menu lateral tem três botões, para [Capa](capa.md), Meu desempenho e [Minha carteira](minha-carteira.md).

??? info "Detalhes técnicos"

    | Propriedade | Valor |
    |---|---|
    | Nome de exibição | Meu desempenho |
    | Ordem no relatório | 10 de 14 |
    | Oculta | sim (`HiddenInViewMode`) |
    | Tipo | página |
    | Tamanho | 1280 × 720 |
    | Identificador | `e1f584f0f96e39ad7d3c` |
    | Visuais | 11 |

    **Tipos de visual:** `htmlContent443BE3AD55E043BF878BED274D3A6865` (4), `actionButton` (3), `slicer` (2), `clusteredColumnChart` (1), `lineChart` (1).

    **Medidas usadas:** [`01 Faturamento`](../medidas-dax/01-principais.md#01-faturamento), [`12 Positivação Clientes`](../medidas-dax/01-principais.md#12-positivacao-clientes), [`22 Faturamento LY`](../medidas-dax/02-temporais.md#22-faturamento-ly), [`43 Meta Comparavel`](../medidas-dax/01-principais.md#43-meta-comparavel), [`57 Cor Maior Mes Clientes`](../medidas-dax/04-auxiliares.md#57-cor-maior-mes-clientes), [`72 HTML Contexto Vendedor`](../medidas-dax/visuais-svg.md#72-html-contexto-vendedor), [`73 HTML Indicadores Vendedor`](../medidas-dax/visuais-svg.md#73-html-indicadores-vendedor), [`74 HTML Posicao na Equipe`](../medidas-dax/visuais-svg.md#74-html-posicao-na-equipe), [`75 HTML Resumo Carteira`](../medidas-dax/visuais-svg.md#75-html-resumo-carteira).

    **Colunas usadas:**

    | Tabela | Colunas |
    |---|---|
    | `dCalendario` | `Ano`, `Mes Abreviado` |
    | `dVendedores` | `Vendedor` |
