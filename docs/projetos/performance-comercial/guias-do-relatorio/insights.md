# Insights

## Para que serve

Quarta e última guia da perspectiva **Supervisor**. Responde "o que merece atenção agora?": resume a equipe em uma frase, aponta o que investigar e o que foi bem e lista os clientes para retomar o contato.

## Como ler

- **Filtros:** gerente e ano, ligados aos das outras guias do supervisor. Trocar numa guia troca em todas.
- **Resumo:** quanto a equipe vendeu, quanto mudou contra o ano anterior e quanto fez da meta. Ao lado, em quantos meses ela vendeu mais que no ano anterior, em quantos bateu a meta e quantos vendedores bateram a deles.
- **Para investigar** e **Pontos fortes:** até cinco frases cada, na mesma ordem: meta, clientes, produto, cidade e unidade. À direita fica o valor em jogo.
- **Clientes que deixaram de comprar:** quanto cada um comprou no ano anterior e a data da última compra. Clique num cliente para ver no gráfico os meses em que ele comprava.
- **Variação por mês:** verde quando a equipe vendeu mais que no mesmo mês do ano anterior, vermelho quando vendeu menos.

As frases são calculadas. Elas mudam com o gerente e o ano, e uma frase some quando não se aplica.

## Regras

| Item | Regra |
|---|---|
| Meta | Para investigar: o vendedor com a maior diferença em reais para a meta. Pontos fortes: o vendedor com a maior porcentagem da meta |
| Clientes que não voltaram | Compraram da equipe no mesmo período do ano anterior e não compraram no período |
| Clientes novos | Nunca tinham comprado de ninguém da equipe |
| Ritmo da equipe | Para cada produto e cidade: o que faturou menos o que teria faturado se variasse como a equipe. Aparece o que mais ficou abaixo e o que mais ficou acima |
| Margem da unidade | O valor é o resultado a menos, ou a mais, em relação à margem da equipe |

A escolha de produto e cidade é diferente da guia [Explorar](explorar.md). Lá aparece o que mais pesou na variação total; aqui, o que se afastou do ritmo da equipe. Por isso os nomes podem ser diferentes.

Em 2021, com vendas só até abril, "não voltaram" compara janeiro a abril com os mesmos meses de 2020. Em 2018, o primeiro ano dos dados, ficam só as frases de meta e margem, e a tabela e o gráfico ficam vazios.

## Navegação

O menu lateral tem cinco botões: [Capa](capa.md), [Equipe](equipe.md), [Vendedores da equipe](vendedores-da-equipe.md), [Explorar](explorar.md) e Insights.

??? info "Detalhes técnicos"

    | Propriedade | Valor |
    |---|---|
    | Nome de exibição | Insights |
    | Ordem no relatório | 9 de 14 |
    | Oculta | sim (`HiddenInViewMode`) |
    | Tipo | página |
    | Tamanho | 1280 × 720 |
    | Identificador | `5adc080ca42f35fe12a9` |
    | Visuais | 13 |

    **Tipos de visual:** `actionButton` (5), `htmlContent443BE3AD55E043BF878BED274D3A6865` (4), `slicer` (2), `clusteredColumnChart` (1), `tableEx` (1).

    **Medidas usadas:** [`19 Ultima Compra`](../medidas-dax/01-principais.md#19-ultima-compra), [`38 Faturamento Clientes Inativos`](../medidas-dax/01-principais.md#38-faturamento-clientes-inativos), [`59 Variacao Faturamento`](../medidas-dax/01-principais.md#59-variacao-faturamento), [`79 HTML Contexto Equipe`](../medidas-dax/visuais-svg.md#79-html-contexto-equipe), [`88 HTML Resumo Equipe`](../medidas-dax/visuais-svg.md#88-html-resumo-equipe), [`89 HTML Pontos a Investigar`](../medidas-dax/visuais-svg.md#89-html-pontos-a-investigar), [`90 HTML Pontos Fortes`](../medidas-dax/visuais-svg.md#90-html-pontos-fortes).

    **Colunas usadas:**

    | Tabela | Colunas |
    |---|---|
    | `dCalendario` | `Ano`, `Mes Abreviado` |
    | `dClientes` | `Cidade`, `Cliente` |
    | `dVendedores` | `Gerente` |

    **Regras específicas da guia:** a tabela só mostra clientes inativos (filtro no visual). O clique num cliente filtra só o gráfico, e o clique num mês não filtra nada.
