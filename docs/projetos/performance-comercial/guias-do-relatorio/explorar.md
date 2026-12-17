# Explorar

## Para que serve

Terceira guia da perspectiva **Supervisor**. Ajuda a descobrir por que o faturamento da equipe subiu ou caiu: em que produto, cidade, unidade ou época do ano a mudança se concentrou.

## Como ler

- **Filtros:** gerente e ano, ligados aos de [Equipe](equipe.md) e [Vendedores da equipe](vendedores-da-equipe.md). Trocar numa guia troca nas outras.
- **Onde a variação pesou:** a faixa do topo mostra quanto o faturamento mudou contra o ano anterior e o produto, a cidade, a unidade e o mês que mais pesaram, com a parte de cada um na mudança.
- **O que explica a variação:** a árvore abre em categoria, subcategoria e estado. Clique num item para ver o que há dentro dele, no **+** para abrir mais um nível (marca, cidade, unidade, vendedor ou forma de pagamento) e no **×** para fechar um nível. As setas mostram os demais itens. O que mais pesou vem primeiro, tanto em queda como em crescimento.
- **Onde estão os clientes:** mapa das cidades dos clientes. O tamanho do círculo é o faturamento; a cor diz se a cidade foi melhor (azul) ou pior (vermelho) que a equipe. A tabela abaixo mostra os valores.
- **Quando a equipe vende:** faturamento por mês e dia da semana, em milhões. Quanto mais escuro, maior.

## Regras

| Item | Regra |
|---|---|
| Variação | Faturamento do período menos o do mesmo período do ano anterior |
| Que mais pesou | Maior queda, se a equipe caiu; maior aumento, se a equipe cresceu |
| Cor no mapa | Variação da cidade comparada à variação da equipe. Uma cidade que caiu menos que a equipe fica azul |
| Cidade | É a cidade do cliente, não a da unidade que vendeu |
| Árvore | O caminho aberto fica guardado: ao trocar de gerente ou ano, ela continua no mesmo item, mesmo que outro tenha passado à frente |

Em 2021, com vendas só até abril, a comparação é com janeiro a abril de 2020. Em 2018, o primeiro ano dos dados, a árvore fica vazia, o mapa fica cinza e a faixa do topo mostra os maiores faturamentos.

## Navegação

O menu lateral tem cinco botões: [Capa](capa.md), [Equipe](equipe.md), [Vendedores da equipe](vendedores-da-equipe.md), Explorar e [Insights](guias-em-construcao.md). As guias [Analítico](analitico.md) e [Mapa Calor](mapa-calor.md), que abriam daqui por botões provisórios, abrem pelo menu da [Comercial](comercial.md).

??? info "Detalhes técnicos"

    | Propriedade | Valor |
    |---|---|
    | Nome de exibição | Explorar |
    | Ordem no relatório | 8 de 14 |
    | Oculta | sim (`HiddenInViewMode`) |
    | Tipo | página |
    | Tamanho | 1280 × 720 |
    | Identificador | `83eb9447ba15504796e6` |
    | Visuais | 13 |

    **Tipos de visual:** `actionButton` (5), `htmlContent443BE3AD55E043BF878BED274D3A6865` (4), `slicer` (2), `decompositionTreeVisual` (1), `tableEx` (1).

    **Medidas usadas:** [`01 Faturamento`](../medidas-dax/01-principais.md#01-faturamento), [`23 Faturamento YoY %`](../medidas-dax/02-temporais.md#23-faturamento-yoy), [`39 Variacao Absoluta`](../medidas-dax/01-principais.md#39-variacao-absoluta), [`59 Variacao Faturamento`](../medidas-dax/01-principais.md#59-variacao-faturamento), [`79 HTML Contexto Equipe`](../medidas-dax/visuais-svg.md#79-html-contexto-equipe), [`85 HTML Onde Variou`](../medidas-dax/visuais-svg.md#85-html-onde-variou), [`86 HTML Mapa Cidades`](../medidas-dax/visuais-svg.md#86-html-mapa-cidades), [`87 HTML Sazonalidade Equipe`](../medidas-dax/visuais-svg.md#87-html-sazonalidade-equipe).

    **Colunas usadas:**

    | Tabela | Colunas |
    |---|---|
    | `dCalendario` | `Ano` |
    | `dClientes` | `Cidade`, `Estado` |
    | `dPagamento` | `Forma de Pagamento` |
    | `dProdutos` | `Categoria`, `Marca`, `Subcategoria` |
    | `dUnidades` | `Unidade` |
    | `dVendedores` | `Gerente`, `Vendedor` |

    **Mapa:** é um desenho em SVG dentro da medida, sem serviço externo. Os contornos dos estados vêm das malhas territoriais do IBGE, simplificadas. A posição de cada cidade está escrita na medida: **uma cidade nova no cadastro de clientes só aparece no mapa depois de incluída ali**. Na tabela ela aparece sozinha.

    **Regras específicas da guia:** o clique na tabela de cidades filtra a faixa do topo, a árvore e o calendário, mas não o mapa. A árvore é ordenada por `39 Variacao Absoluta`, que está nas dicas do visual. Na configuração da árvore (`expansionStates`), todos os campos precisam estar listados, e os já abertos precisam de `active` na consulta; sem isso, o visual fica em branco.
