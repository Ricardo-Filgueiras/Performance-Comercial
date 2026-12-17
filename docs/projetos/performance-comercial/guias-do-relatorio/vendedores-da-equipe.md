# Vendedores da equipe

## Para que serve

Segunda guia da perspectiva **Supervisor**. Compara os vendedores de uma equipe: quem bateu a meta, quem vende mais, quem tem a melhor margem e quem tem a maior carteira. No menu ela aparece como "Vendedores"; o nome completo a distingue da guia [Vendedores](vendedores.md) atual, que mostra um vendedor por vez.

## Como ler

- **Filtros:** gerente e ano, ligados aos de [Equipe](equipe.md). Trocar numa guia troca na outra.
- **Destaques:** quantos bateram a meta e quem tem o maior faturamento, o maior crescimento (ou a menor queda), a maior margem e a maior carteira.
- **Comparação dos vendedores:** clique no título de uma coluna para ordenar por ela. Clique num vendedor para ver os meses dele em "Faturamento por mês".
- **Meta por mês:** porcentagem da meta de cada vendedor em cada mês e em quantos meses ele bateu.
- **Faturamento por mês:** linhas do ano escolhido, do ano anterior e da meta. Mostra a equipe, ou só o vendedor clicado na tabela.

## Regras

| Item | Regra |
|---|---|
| Cores da meta | Verde: 100% ou mais. Amarelo: de 90% a 99%. Vermelho: abaixo de 90%. O que ficou abaixo da meta nunca aparece como 100 |
| Diferença | Faturamento menos a meta dos meses com venda |
| Novos | Clientes que compraram do vendedor pela primeira vez |
| Inativos | Clientes que compraram no mesmo período do ano anterior e não compraram no período |
| Linha Equipe | Conta cada cliente uma vez, por isso não é a soma das linhas. Novo, nessa linha, é quem nunca tinha comprado de ninguém da equipe |

Em 2021, com vendas só até abril, a comparação é com janeiro a abril de 2020. Em 2018, o primeiro ano dos dados, a variação, os novos e os inativos ficam vazios.

## Navegação

O menu lateral tem cinco botões: [Capa](capa.md), [Equipe](equipe.md), Vendedores da equipe, [Explorar](explorar.md) e [Insights](guias-em-construcao.md).

??? info "Detalhes técnicos"

    | Propriedade | Valor |
    |---|---|
    | Nome de exibição | Vendedores da equipe |
    | Ordem no relatório | 7 de 14 |
    | Oculta | sim (`HiddenInViewMode`) |
    | Tipo | página |
    | Tamanho | 1280 × 720 |
    | Identificador | `51eb69c974e1f9b9c949` |
    | Visuais | 13 |

    **Tipos de visual:** `actionButton` (5), `htmlContent443BE3AD55E043BF878BED274D3A6865` (3), `slicer` (2), `lineChart` (1), `tableEx` (1), `textbox` (1).

    **Medidas usadas:** [`01 Faturamento`](../medidas-dax/01-principais.md#01-faturamento), [`10 Margem`](../medidas-dax/01-principais.md#10-margem), [`12 Positivação Clientes`](../medidas-dax/01-principais.md#12-positivacao-clientes), [`14 Clientes Novos`](../medidas-dax/01-principais.md#14-clientes-novos), [`15 Clientes Inativos`](../medidas-dax/01-principais.md#15-clientes-inativos), [`22 Faturamento LY`](../medidas-dax/02-temporais.md#22-faturamento-ly), [`23 Faturamento YoY %`](../medidas-dax/02-temporais.md#23-faturamento-yoy), [`37 Faturamento por Cliente`](../medidas-dax/01-principais.md#37-faturamento-por-cliente), [`43 Meta Comparavel`](../medidas-dax/01-principais.md#43-meta-comparavel), [`44 Porcentagem Meta Comparavel`](../medidas-dax/01-principais.md#44-porcentagem-meta-comparavel), [`49 Diferenca Meta Comparavel`](../medidas-dax/01-principais.md#49-diferenca-meta-comparavel), [`79 HTML Contexto Equipe`](../medidas-dax/visuais-svg.md#79-html-contexto-equipe), [`83 HTML Destaques Vendedores`](../medidas-dax/visuais-svg.md#83-html-destaques-vendedores), [`84 HTML Meta por Mes`](../medidas-dax/visuais-svg.md#84-html-meta-por-mes).

    **Colunas usadas:**

    | Tabela | Colunas |
    |---|---|
    | `dCalendario` | `Ano`, `Mes Abreviado` |
    | `dVendedores` | `Gerente`, `Vendedor` |

    **Regras específicas da guia:** a tabela só mostra vendedores com faturamento no período (filtro no visual), e a interação dela com os painéis HTML está desligada. O clique num mês da linha também não muda "Meta por mês".
