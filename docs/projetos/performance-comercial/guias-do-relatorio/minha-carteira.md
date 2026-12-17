# Minha carteira

## Para que serve

Segunda guia da perspectiva **Vendedor**. Mostra quem compra de um vendedor, quem chegou, quem parou de comprar e quem vale uma visita.

## Como ler

- **Filtros:** vendedor e ano, ligados aos de [Meu desempenho](meu-desempenho.md). Trocar numa guia troca na outra.
- **Indicadores:** clientes do período, divididos em mantidos, novos e os que voltaram; inativos, com o valor que compravam; e a média por cliente, com o peso dos dez maiores.
- **Meus clientes:** todos os clientes que compraram no período, do maior para o menor. Clique no título de uma coluna para ordenar. Clicar num cliente não filtra os outros painéis.
- **Para visitar:** os cinco inativos que mais compravam, com a cidade e a última compra. O rodapé diz quantos faltam.
- **Clientes novos:** os cinco novos que mais compraram, com a cidade e a primeira compra.

## Regras

| Situação | Regra |
|---|---|
| Mantido | Comprou no período e no mesmo período do ano anterior |
| Novo | Comprou no período e nunca tinha comprado deste vendedor antes |
| Voltou | Já tinha comprado antes, mas não no mesmo período do ano anterior, e comprou no período |
| Inativo | Comprou no mesmo período do ano anterior e não comprou no período |

Clientes = mantidos + novos + os que voltaram. Clientes do ano anterior = mantidos + inativos. A conta foi conferida para os 11 vendedores, de 2019 a 2021.

Em 2021, com vendas só até abril, a comparação é com janeiro a abril de 2020. Em 2018, o primeiro ano dos dados, não há comparação e a situação aparece com traço.

## Navegação

O menu lateral tem três botões, para [Capa](capa.md), [Meu desempenho](meu-desempenho.md) e Minha carteira.

??? info "Detalhes técnicos"

    | Propriedade | Valor |
    |---|---|
    | Nome de exibição | Minha carteira |
    | Ordem no relatório | 11 de 14 |
    | Oculta | sim (`HiddenInViewMode`) |
    | Tipo | página |
    | Tamanho | 1280 × 720 |
    | Identificador | `8daa815556274c0f06a1` |
    | Visuais | 10 |

    **Tipos de visual:** `htmlContent443BE3AD55E043BF878BED274D3A6865` (4), `actionButton` (3), `slicer` (2), `tableEx` (1).

    **Medidas usadas:** [`01 Faturamento`](../medidas-dax/01-principais.md#01-faturamento), [`18 Situacao Cliente`](../medidas-dax/01-principais.md#18-situacao-cliente), [`19 Ultima Compra`](../medidas-dax/01-principais.md#19-ultima-compra), [`23 Faturamento YoY %`](../medidas-dax/02-temporais.md#23-faturamento-yoy), [`72 HTML Contexto Vendedor`](../medidas-dax/visuais-svg.md#72-html-contexto-vendedor), [`76 HTML Indicadores Carteira`](../medidas-dax/visuais-svg.md#76-html-indicadores-carteira), [`77 HTML Clientes Para Visitar`](../medidas-dax/visuais-svg.md#77-html-clientes-para-visitar), [`78 HTML Clientes Novos`](../medidas-dax/visuais-svg.md#78-html-clientes-novos).

    **Colunas usadas:**

    | Tabela | Colunas |
    |---|---|
    | `dCalendario` | `Ano` |
    | `dClientes` | `Cliente`, `Cidade` |
    | `dVendedores` | `Vendedor` |

    **Regras específicas da guia:** a tabela só mostra clientes com faturamento no período (filtro no visual), e a interação dela com os painéis HTML está desligada.
