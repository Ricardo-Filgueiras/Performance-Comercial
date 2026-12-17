# Equipe

## Para que serve

Primeira guia da perspectiva **Supervisor**. Mostra como a equipe de um gerente está contra o ano anterior e a meta, quem puxa o resultado e onde estão os maiores desvios.

## Como ler

- **Filtros:** gerente e ano, sempre com um escolhido de cada. São os mesmos de [Vendedores da equipe](vendedores-da-equipe.md) e não mudam os filtros das outras guias. A etiqueta ao lado mostra o gerente, o número de vendedores e o ano.
- **Indicadores:** faturamento, meta, resultado, margem e clientes atendidos, com a variação contra o mesmo período do ano anterior.
- **Evolução do faturamento:** linhas do ano escolhido, do ano anterior e da meta, mês a mês.
- **Ranking:** vendedores do maior para o menor faturamento, com a variação e a porcentagem da meta de cada um.
- **Faturamento por unidade:** a maior aparece em azul. Clique numa unidade para ver a página só com ela.
- **Clientes positivados por mês:** quantos clientes compraram em cada mês, com o maior mês em azul.
- **Pontos de atenção:** até quatro frases calculadas para o filtro escolhido.

## Regras

| Item | Regra |
|---|---|
| Meta | Só conta os meses com venda. Com filtro de unidade, a meta não se aplica, porque ela existe só por vendedor e mês |
| Clientes atendidos | Cada cliente conta uma vez na equipe, mesmo que compre de mais de um vendedor. Por isso a soma dos vendedores é maior |
| Maior queda | Vendedor com a pior variação contra o ano anterior. Se todos cresceram, mostra o menor avanço |
| Menor margem | Unidade com a menor margem, comparada à margem da equipe |
| O que faltou para as metas | Soma só das metas não atingidas, sem descontar quem passou da meta |
| Meses com a meta batida | Vendedor com mais meses na meta. Em caso de empate, cita todos |

Em 2021, com vendas só até abril, a comparação é com janeiro a abril de 2020. Em 2018, o primeiro ano dos dados, não há comparação.

## Navegação

O menu lateral tem cinco botões, para [Capa](capa.md), Equipe, [Vendedores da equipe](vendedores-da-equipe.md) e as duas [guias em construção](guias-em-construcao.md), Explorar e Insights. As guias atuais continuam acessíveis pelos botões "Ver guia atual" da Explorar; a [Comercial](comercial.md) abre pelo menu lateral delas.

??? info "Detalhes técnicos"

    | Propriedade | Valor |
    |---|---|
    | Nome de exibição | Equipe |
    | Ordem no relatório | 6 de 14 |
    | Oculta | sim (`HiddenInViewMode`) |
    | Tipo | página |
    | Tamanho | 1280 × 720 |
    | Identificador | `a141aa1475ae8a385ea4` |
    | Visuais | 14 |

    **Tipos de visual:** `actionButton` (5), `htmlContent443BE3AD55E043BF878BED274D3A6865` (4), `slicer` (2), `lineChart` (1), `clusteredColumnChart` (1), `clusteredBarChart` (1).

    **Medidas usadas:** [`01 Faturamento`](../medidas-dax/01-principais.md#01-faturamento), [`12 Positivação Clientes`](../medidas-dax/01-principais.md#12-positivacao-clientes), [`22 Faturamento LY`](../medidas-dax/02-temporais.md#22-faturamento-ly), [`43 Meta Comparavel`](../medidas-dax/01-principais.md#43-meta-comparavel), [`57 Cor Maior Mes Clientes`](../medidas-dax/04-auxiliares.md#57-cor-maior-mes-clientes), [`58 Cor Maior Unidade`](../medidas-dax/04-auxiliares.md#58-cor-maior-unidade), [`79 HTML Contexto Equipe`](../medidas-dax/visuais-svg.md#79-html-contexto-equipe), [`80 HTML Indicadores Equipe`](../medidas-dax/visuais-svg.md#80-html-indicadores-equipe), [`81 HTML Ranking Equipe`](../medidas-dax/visuais-svg.md#81-html-ranking-equipe), [`82 HTML Pontos de Atencao`](../medidas-dax/visuais-svg.md#82-html-pontos-de-atencao).

    **Colunas usadas:**

    | Tabela | Colunas |
    |---|---|
    | `dCalendario` | `Ano`, `Mes Abreviado` |
    | `dUnidades` | `Unidade` |
    | `dVendedores` | `Gerente` |
