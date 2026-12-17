<!-- pasta: 02. Temporais -->
# 02. Temporais

<!-- gerado:inicio resumo -->
Medidas da pasta de exibição `02. Temporais`: **17**. Veja o [catálogo](index.md) para as outras pastas.
<!-- gerado:fim resumo -->

## 20 Faturamento Acumulado

Faturamento acumulado desde o início do ano até a data (YTD), limitado às datas até a última venda. *(descrição deduzida do código)*

- **Regra de negócio:** [Comparações no tempo](../regras-de-negocio.md#comparacoes-no-tempo)
- **Observação:** Usa `dCalendario[Datas com Venda]`, que marca as datas até a última venda (ver [Modelo de dados](../modelo-de-dados.md)).

<!-- gerado:inicio medida:20 Faturamento Acumulado -->
- **Tabela:** `_Medidas`
- **Formato:** padrão
- **Usada nas guias:** [Mapa Calor](../guias-do-relatorio/mapa-calor.md)
- **Depende de:** [`01 Faturamento`](01-principais.md#01-faturamento)
- **É usada por:** nenhuma medida

```dax
    CALCULATE(
        [01 Faturamento],
        CALCULATETABLE(
            DATESYTD(dCalendario[Id Data]),
            dCalendario[Datas com Venda] = TRUE()
        )
    )
```
<!-- gerado:fim medida:20 Faturamento Acumulado -->

## 21 Faturamento Acumulado LY

Faturamento acumulado no ano, no mesmo período do ano anterior. *(descrição deduzida do código)*

- **Regra de negócio:** [Comparações no tempo](../regras-de-negocio.md#comparacoes-no-tempo)

<!-- gerado:inicio medida:21 Faturamento Acumulado LY -->
- **Tabela:** `_Medidas`
- **Formato:** padrão
- **Usada nas guias:** [Mapa Calor](../guias-do-relatorio/mapa-calor.md)
- **Depende de:** [`01 Faturamento`](01-principais.md#01-faturamento)
- **É usada por:** nenhuma medida

```dax
    CALCULATE(
        [01 Faturamento],
        CALCULATETABLE(
            DATESYTD( SAMEPERIODLASTYEAR( dCalendario[Id Data]) ),
            dCalendario[Datas com Venda] = TRUE()
        )
    )
```
<!-- gerado:fim medida:21 Faturamento Acumulado LY -->

## 22 Faturamento LY

Faturamento do mesmo período do ano anterior. *(descrição deduzida do código)*

- **Regra de negócio:** [Comparações no tempo](../regras-de-negocio.md#comparacoes-no-tempo)

<!-- gerado:inicio medida:22 Faturamento LY -->
- **Tabela:** `_Medidas`
- **Formato:** `"R$"\ #,0;-"R$"\ #,0;"R$"\ #,0`
- **Usada nas guias:** [Mapa Calor](../guias-do-relatorio/mapa-calor.md), [Equipe](../guias-do-relatorio/equipe.md), [Vendedores da equipe](../guias-do-relatorio/vendedores-da-equipe.md), [Meu desempenho](../guias-do-relatorio/meu-desempenho.md)
- **Depende de:** [`01 Faturamento`](01-principais.md#01-faturamento)
- **É usada por:** [`18 Situacao Cliente`](01-principais.md#18-situacao-cliente), [`23 Faturamento YoY %`](#23-faturamento-yoy), [`38 Faturamento Clientes Inativos`](01-principais.md#38-faturamento-clientes-inativos), [`59 Variacao Faturamento`](01-principais.md#59-variacao-faturamento), [`73 HTML Indicadores Vendedor`](visuais-svg.md#73-html-indicadores-vendedor), [`75 HTML Resumo Carteira`](visuais-svg.md#75-html-resumo-carteira), [`76 HTML Indicadores Carteira`](visuais-svg.md#76-html-indicadores-carteira), [`77 HTML Clientes Para Visitar`](visuais-svg.md#77-html-clientes-para-visitar), [`78 HTML Clientes Novos`](visuais-svg.md#78-html-clientes-novos), [`80 HTML Indicadores Equipe`](visuais-svg.md#80-html-indicadores-equipe), [`85 HTML Onde Variou`](visuais-svg.md#85-html-onde-variou), [`89 HTML Pontos a Investigar`](visuais-svg.md#89-html-pontos-a-investigar), [`90 HTML Pontos Fortes`](visuais-svg.md#90-html-pontos-fortes), [`Context Medida z`](tooltip-rosca.md#context-medida-z), [`Linha Anterior`](tooltip-rosca.md#linha-anterior), [`Seta para Cima`](tooltip-rosca.md#seta-para-cima), [`Seta para baixo  ( limit Inferior )`](tooltip-rosca.md#seta-para-baixo-limit-inferior), [`Seta para baixo  ( limit sup )`](tooltip-rosca.md#seta-para-baixo-limit-sup)

```dax
CALCULATE(
    [01 Faturamento],
    CALCULATETABLE(
        SAMEPERIODLASTYEAR( dCalendario[Id Data] ),
        dCalendario[Datas com Venda] = TRUE()
    )
)
```
<!-- gerado:fim medida:22 Faturamento LY -->

## 23 Faturamento YoY %

Variação percentual Year-over-Year do Faturamento

- **Regra de negócio:** [Comparações no tempo](../regras-de-negocio.md#comparacoes-no-tempo)

<!-- gerado:inicio medida:23 Faturamento YoY % -->
- **Tabela:** `_Medidas`
- **Formato:** `0.00%;-0.00%;0.00%`
- **Usada nas guias:** [Vendedores da equipe](../guias-do-relatorio/vendedores-da-equipe.md), [Explorar](../guias-do-relatorio/explorar.md), [Minha carteira](../guias-do-relatorio/minha-carteira.md)
- **Depende de:** [`01 Faturamento`](01-principais.md#01-faturamento), [`22 Faturamento LY`](#22-faturamento-ly)
- **É usada por:** [`60 SVG Cartao Faturamento v1`](visuais-svg.md#60-svg-cartao-faturamento-v1), [`67 HTML Cartoes KPI`](visuais-svg.md#67-html-cartoes-kpi), [`70 HTML Cartoes Vendedor`](visuais-svg.md#70-html-cartoes-vendedor), [`73 HTML Indicadores Vendedor`](visuais-svg.md#73-html-indicadores-vendedor), [`80 HTML Indicadores Equipe`](visuais-svg.md#80-html-indicadores-equipe), [`81 HTML Ranking Equipe`](visuais-svg.md#81-html-ranking-equipe), [`82 HTML Pontos de Atencao`](visuais-svg.md#82-html-pontos-de-atencao), [`83 HTML Destaques Vendedores`](visuais-svg.md#83-html-destaques-vendedores), [`84 HTML Meta por Mes`](visuais-svg.md#84-html-meta-por-mes), [`86 HTML Mapa Cidades`](visuais-svg.md#86-html-mapa-cidades), [`88 HTML Resumo Equipe`](visuais-svg.md#88-html-resumo-equipe), [`89 HTML Pontos a Investigar`](visuais-svg.md#89-html-pontos-a-investigar), [`90 HTML Pontos Fortes`](visuais-svg.md#90-html-pontos-fortes)

```dax
// Variação Year over Year do Faturamento
VAR FaturamentoAtual = [01 Faturamento]
VAR FaturamentoLY = [22 Faturamento LY]

RETURN 
    DIVIDE(
        FaturamentoAtual - FaturamentoLY,
        FaturamentoLY,
        BLANK()
    )
```
<!-- gerado:fim medida:23 Faturamento YoY % -->

## 24 Faturamento MoM %

Variação percentual Month-over-Month do Faturamento

- **Regra de negócio:** [Comparações no tempo](../regras-de-negocio.md#comparacoes-no-tempo)
- **Observação:** O mês anterior é calculado dentro da própria medida, sem uma medida `LM` separada.

<!-- gerado:inicio medida:24 Faturamento MoM % -->
- **Tabela:** `_Medidas`
- **Formato:** `0.00%;-0.00%;0.00%`
- **Usada nas guias:** nenhum visual
- **Depende de:** [`01 Faturamento`](01-principais.md#01-faturamento)
- **É usada por:** [`56 Rotulo Variacao Mensal`](03-formatacoes.md#56-rotulo-variacao-mensal)

```dax
// Variação Month over Month do Faturamento
VAR FaturamentoAtual = [01 Faturamento]
VAR FaturamentoLM = 
    CALCULATE(
        [01 Faturamento],
        CALCULATETABLE(
            DATEADD(dCalendario[Id Data], -1, MONTH),
            dCalendario[Datas com Venda] = TRUE()
        )
    )

RETURN 
    DIVIDE(
        FaturamentoAtual - FaturamentoLM,
        FaturamentoLM,
        BLANK()
    )
```
<!-- gerado:fim medida:24 Faturamento MoM % -->

## 25 Margem LM

Margem líquida do mês anterior. *(descrição deduzida do código)*

- **Regra de negócio:** [Comparações no tempo](../regras-de-negocio.md#comparacoes-no-tempo)

<!-- gerado:inicio medida:25 Margem LM -->
- **Tabela:** `_Medidas`
- **Formato:** `0.00%;-0.00%;0.00%`
- **Usada nas guias:** nenhum visual
- **Depende de:** [`10 Margem`](01-principais.md#10-margem)
- **É usada por:** [`28 Margem MoM %`](#28-margem-mom)

```dax
CALCULATE(
    [10 Margem],
    CALCULATETABLE(
        DATEADD( dCalendario[Id Data], -1, MONTH ),
        dCalendario[Datas com Venda] = TRUE()
    )
)
```
<!-- gerado:fim medida:25 Margem LM -->

## 26 Margem LY

Margem líquida do mesmo período do ano anterior. *(descrição deduzida do código)*

- **Regra de negócio:** [Comparações no tempo](../regras-de-negocio.md#comparacoes-no-tempo)

<!-- gerado:inicio medida:26 Margem LY -->
- **Tabela:** `_Medidas`
- **Formato:** `0.00%;-0.00%;0.00%`
- **Usada nas guias:** nenhum visual
- **Depende de:** [`10 Margem`](01-principais.md#10-margem)
- **É usada por:** [`27 Margem YoY %`](#27-margem-yoy), [`36 Margem YoY p.p.`](#36-margem-yoy-pp), [`61 SVG Cartao Margem v1`](visuais-svg.md#61-svg-cartao-margem-v1), [`67 HTML Cartoes KPI`](visuais-svg.md#67-html-cartoes-kpi), [`70 HTML Cartoes Vendedor`](visuais-svg.md#70-html-cartoes-vendedor), [`73 HTML Indicadores Vendedor`](visuais-svg.md#73-html-indicadores-vendedor), [`80 HTML Indicadores Equipe`](visuais-svg.md#80-html-indicadores-equipe)

```dax
CALCULATE(
    [10 Margem],
    CALCULATETABLE(
        SAMEPERIODLASTYEAR( dCalendario[Id Data] ),
        dCalendario[Datas com Venda] = TRUE()
    )
)
```
<!-- gerado:fim medida:26 Margem LY -->

## 27 Margem YoY %

Variação percentual da margem líquida em relação ao mesmo período do ano anterior. *(descrição deduzida do código)*

- **Regra de negócio:** [Comparações no tempo](../regras-de-negocio.md#comparacoes-no-tempo)
- **Observação:** É a variação **relativa** entre duas margens (a diferença dividida pela margem do ano anterior), e não a diferença em pontos percentuais.

<!-- gerado:inicio medida:27 Margem YoY % -->
- **Tabela:** `_Medidas`
- **Formato:** `0.00%;-0.00%;0.00%`
- **Usada nas guias:** nenhum visual
- **Depende de:** [`10 Margem`](01-principais.md#10-margem), [`26 Margem LY`](#26-margem-ly)
- **É usada por:** [`64 SVG Tabela HTML Content Lite v1`](visuais-svg.md#64-svg-tabela-html-content-lite-v1)

```dax
VAR MargemAtual = [10 Margem]
VAR MargemLY = [26 Margem LY]

RETURN 
    DIVIDE(
        MargemAtual - MargemLY,
        MargemLY,
        BLANK()
    )
```
<!-- gerado:fim medida:27 Margem YoY % -->

## 28 Margem MoM %

Variação percentual da margem líquida em relação ao mês anterior. *(descrição deduzida do código)*

- **Regra de negócio:** [Comparações no tempo](../regras-de-negocio.md#comparacoes-no-tempo)

<!-- gerado:inicio medida:28 Margem MoM % -->
- **Tabela:** `_Medidas`
- **Formato:** `0.00%;-0.00%;0.00%`
- **Usada nas guias:** nenhum visual
- **Depende de:** [`10 Margem`](01-principais.md#10-margem), [`25 Margem LM`](#25-margem-lm)
- **É usada por:** nenhuma medida

```dax
VAR MargemAtual = [10 Margem]
VAR MargemLM = [25 Margem LM]

RETURN 
    DIVIDE(
        MargemAtual - MargemLM,
        MargemLM,
        BLANK()
    )
```
<!-- gerado:fim medida:28 Margem MoM % -->

## 29 Resultado LM

Resultado do mês anterior. *(descrição deduzida do código)*

- **Regra de negócio:** [Comparações no tempo](../regras-de-negocio.md#comparacoes-no-tempo)

<!-- gerado:inicio medida:29 Resultado LM -->
- **Tabela:** `_Medidas`
- **Formato:** `"R$"\ #,0;-"R$"\ #,0;"R$"\ #,0`
- **Usada nas guias:** nenhum visual
- **Depende de:** [`09 Resultado`](01-principais.md#09-resultado)
- **É usada por:** [`32 Resultado MoM %`](#32-resultado-mom)

```dax
CALCULATE(
    [09 Resultado],
    CALCULATETABLE(
        DATEADD( dCalendario[Id Data], -1, MONTH ),
        dCalendario[Datas com Venda] = TRUE()
    )
)
```
<!-- gerado:fim medida:29 Resultado LM -->

## 30 Resultado LY

Resultado do mesmo período do ano anterior. *(descrição deduzida do código)*

- **Regra de negócio:** [Comparações no tempo](../regras-de-negocio.md#comparacoes-no-tempo)

<!-- gerado:inicio medida:30 Resultado LY -->
- **Tabela:** `_Medidas`
- **Formato:** `"R$"\ #,0;-"R$"\ #,0;"R$"\ #,0`
- **Usada nas guias:** nenhum visual
- **Depende de:** [`09 Resultado`](01-principais.md#09-resultado)
- **É usada por:** [`31 Resultado YoY %`](#31-resultado-yoy), [`62 SVG Cartao Resultado v1`](visuais-svg.md#62-svg-cartao-resultado-v1), [`67 HTML Cartoes KPI`](visuais-svg.md#67-html-cartoes-kpi), [`70 HTML Cartoes Vendedor`](visuais-svg.md#70-html-cartoes-vendedor), [`73 HTML Indicadores Vendedor`](visuais-svg.md#73-html-indicadores-vendedor), [`80 HTML Indicadores Equipe`](visuais-svg.md#80-html-indicadores-equipe)

```dax
CALCULATE(
    [09 Resultado],
    CALCULATETABLE(
        SAMEPERIODLASTYEAR( dCalendario[Id Data] ),
        dCalendario[Datas com Venda] = TRUE()
    )
)
```
<!-- gerado:fim medida:30 Resultado LY -->

## 31 Resultado YoY %

Variação percentual do resultado em relação ao mesmo período do ano anterior. *(descrição deduzida do código)*

- **Regra de negócio:** [Comparações no tempo](../regras-de-negocio.md#comparacoes-no-tempo)

<!-- gerado:inicio medida:31 Resultado YoY % -->
- **Tabela:** `_Medidas`
- **Formato:** `0.00%;-0.00%;0.00%`
- **Usada nas guias:** nenhum visual
- **Depende de:** [`09 Resultado`](01-principais.md#09-resultado), [`30 Resultado LY`](#30-resultado-ly)
- **É usada por:** [`62 SVG Cartao Resultado v1`](visuais-svg.md#62-svg-cartao-resultado-v1), [`67 HTML Cartoes KPI`](visuais-svg.md#67-html-cartoes-kpi), [`70 HTML Cartoes Vendedor`](visuais-svg.md#70-html-cartoes-vendedor), [`73 HTML Indicadores Vendedor`](visuais-svg.md#73-html-indicadores-vendedor), [`80 HTML Indicadores Equipe`](visuais-svg.md#80-html-indicadores-equipe)

```dax
VAR ResultadoAtual = [09 Resultado]
VAR ResultadoLY = [30 Resultado LY]

RETURN 
    DIVIDE(
        ResultadoAtual - ResultadoLY,
        ResultadoLY,
        BLANK()
    )
```
<!-- gerado:fim medida:31 Resultado YoY % -->

## 32 Resultado MoM %

Variação percentual do resultado em relação ao mês anterior. *(descrição deduzida do código)*

- **Regra de negócio:** [Comparações no tempo](../regras-de-negocio.md#comparacoes-no-tempo)

<!-- gerado:inicio medida:32 Resultado MoM % -->
- **Tabela:** `_Medidas`
- **Formato:** `0.00%;-0.00%;0.00%`
- **Usada nas guias:** nenhum visual
- **Depende de:** [`09 Resultado`](01-principais.md#09-resultado), [`29 Resultado LM`](#29-resultado-lm)
- **É usada por:** nenhuma medida

```dax
VAR ResultadoAtual = [09 Resultado]
VAR ResultadoLM = [29 Resultado LM]

RETURN 
    DIVIDE(
        ResultadoAtual - ResultadoLM,
        ResultadoLM,
        BLANK()
    )
```
<!-- gerado:fim medida:32 Resultado MoM % -->

## 33 Comissao LY

Comissão do mesmo período do ano anterior. *(descrição deduzida do código)*

- **Regra de negócio:** [Comparações no tempo](../regras-de-negocio.md#comparacoes-no-tempo)

<!-- gerado:inicio medida:33 Comissao LY -->
- **Tabela:** `_Medidas`
- **Formato:** `"R$"\ #,0;-"R$"\ #,0;"R$"\ #,0`
- **Usada nas guias:** nenhum visual
- **Depende de:** [`07 Comissao`](01-principais.md#07-comissao)
- **É usada por:** [`34 Comissao YoY %`](#34-comissao-yoy), [`70 HTML Cartoes Vendedor`](visuais-svg.md#70-html-cartoes-vendedor), [`73 HTML Indicadores Vendedor`](visuais-svg.md#73-html-indicadores-vendedor)

```dax
CALCULATE(
    [07 Comissao],
    CALCULATETABLE(
        SAMEPERIODLASTYEAR( dCalendario[Id Data] ),
        dCalendario[Datas com Venda] = TRUE()
    )
)
```
<!-- gerado:fim medida:33 Comissao LY -->

## 34 Comissao YoY %

Variação percentual da comissão em relação ao mesmo período do ano anterior. *(descrição deduzida do código)*

- **Regra de negócio:** [Comparações no tempo](../regras-de-negocio.md#comparacoes-no-tempo)

<!-- gerado:inicio medida:34 Comissao YoY % -->
- **Tabela:** `_Medidas`
- **Formato:** `0.00%;-0.00%;0.00%`
- **Usada nas guias:** nenhum visual
- **Depende de:** [`07 Comissao`](01-principais.md#07-comissao), [`33 Comissao LY`](#33-comissao-ly)
- **É usada por:** [`63 SVG Cartao Comissao v1`](visuais-svg.md#63-svg-cartao-comissao-v1), [`70 HTML Cartoes Vendedor`](visuais-svg.md#70-html-cartoes-vendedor), [`73 HTML Indicadores Vendedor`](visuais-svg.md#73-html-indicadores-vendedor)

```dax
VAR ComissaoAtual = [07 Comissao]
VAR ComissaoLY = [33 Comissao LY]

RETURN 
    DIVIDE(
        ComissaoAtual - ComissaoLY,
        ComissaoLY,
        BLANK()
    )
```
<!-- gerado:fim medida:34 Comissao YoY % -->

## 35 Comissao MoM %

Variação percentual da comissão em relação ao mês anterior. *(descrição deduzida do código)*

- **Regra de negócio:** [Comparações no tempo](../regras-de-negocio.md#comparacoes-no-tempo)
- **Observação:** Diferente das outras medidas do mês anterior, o cálculo do mês anterior **não** usa o filtro `dCalendario[Datas com Venda] = TRUE()`. Intencional, confirmado pelo desenvolvedor.

<!-- gerado:inicio medida:35 Comissao MoM % -->
- **Tabela:** `_Medidas`
- **Formato:** `0.00%;-0.00%;0.00%`
- **Usada nas guias:** nenhum visual
- **Depende de:** [`07 Comissao`](01-principais.md#07-comissao)
- **É usada por:** nenhuma medida

```dax
VAR ComissaoAtual = [07 Comissao]
VAR ComissaoLM = 
    CALCULATE(
        [07 Comissao],
        DATEADD(dCalendario[Id Data], -1, MONTH)
    )

RETURN 
    DIVIDE(
        ComissaoAtual - ComissaoLM,
        ComissaoLM,
        BLANK()
    )
```
<!-- gerado:fim medida:35 Comissao MoM % -->

## 36 Margem YoY p.p.

Diferença da margem contra o mesmo período do ano anterior, em pontos percentuais. Ex.: margem de 29,24% contra 27,80% dá +1,44 p.p.

<!-- gerado:inicio medida:36 Margem YoY p.p. -->
- **Tabela:** `_Medidas`
- **Formato:** `+0.00" p.p.";-0.00" p.p.";0.00" p.p."`
- **Usada nas guias:** nenhum visual
- **Depende de:** [`10 Margem`](01-principais.md#10-margem), [`26 Margem LY`](#26-margem-ly)
- **É usada por:** [`61 SVG Cartao Margem v1`](visuais-svg.md#61-svg-cartao-margem-v1), [`67 HTML Cartoes KPI`](visuais-svg.md#67-html-cartoes-kpi), [`70 HTML Cartoes Vendedor`](visuais-svg.md#70-html-cartoes-vendedor), [`73 HTML Indicadores Vendedor`](visuais-svg.md#73-html-indicadores-vendedor), [`80 HTML Indicadores Equipe`](visuais-svg.md#80-html-indicadores-equipe)

```dax
VAR _atual = [10 Margem]
VAR _ly = [26 Margem LY]
RETURN
    IF(
        NOT ISBLANK( _atual ) && NOT ISBLANK( _ly ),
        ( _atual - _ly ) * 100
    )
```
<!-- gerado:fim medida:36 Margem YoY p.p. -->
