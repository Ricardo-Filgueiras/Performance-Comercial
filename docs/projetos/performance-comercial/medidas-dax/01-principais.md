<!-- pasta: 01.Principais -->
# 01.Principais

<!-- gerado:inicio resumo -->
Medidas da pasta de exibição `01.Principais`: **32**. Veja o [catálogo](index.md) para as outras pastas.
<!-- gerado:fim resumo -->

## 01 Faturamento

Soma de `Qtde × Valor Unit` das vendas válidas (`Id Status = 1`). *(descrição deduzida do código)*

- **Regra de negócio:** [Faturamento, custo, despesa, impostos e comissão](../regras-de-negocio.md#faturamento-custo-despesa-impostos-e-comissao)
- **Observação:** Confirma que os valores unitários são multiplicados por `Qtde`: o cálculo é feito linha a linha (`SUMX`) e só considera vendas com `Id Status = 1` (válidas). O mesmo vale para `02 Custo`, `05 Despesa`, `06 Impostos` e `07 Comissao`.

<!-- gerado:inicio medida:01 Faturamento -->
- **Tabela:** `_Medidas`
- **Formato:** `"R$"\ #,0.00;-"R$"\ #,0.00;"R$"\ #,0.00`
- **Usada nas guias:** [Comercial ](../guias-do-relatorio/comercial.md), [Vendedores](../guias-do-relatorio/vendedores.md), [Analítico](../guias-do-relatorio/analitico.md), [Mapa Calor](../guias-do-relatorio/mapa-calor.md), [Equipe](../guias-do-relatorio/equipe.md), [Vendedores da equipe](../guias-do-relatorio/vendedores-da-equipe.md), [Explorar](../guias-do-relatorio/explorar.md), [Meu desempenho](../guias-do-relatorio/meu-desempenho.md), [Minha carteira](../guias-do-relatorio/minha-carteira.md), *TooltiposGrafico01*, *TooltiposTabela*
- **Depende de:** nenhuma medida
- **É usada por:** [`03 Lucro Bruto`](#03-lucro-bruto), [`04 Margem Bruta`](#04-margem-bruta), [`09 Resultado`](#09-resultado), [`10 Margem`](#10-margem), [`18 Situacao Cliente`](#18-situacao-cliente), [`20 Faturamento Acumulado`](02-temporais.md#20-faturamento-acumulado), [`21 Faturamento Acumulado LY`](02-temporais.md#21-faturamento-acumulado-ly), [`22 Faturamento LY`](02-temporais.md#22-faturamento-ly), [`23 Faturamento YoY %`](02-temporais.md#23-faturamento-yoy), [`24 Faturamento MoM %`](02-temporais.md#24-faturamento-mom), [`37 Faturamento por Cliente`](#37-faturamento-por-cliente), [`41 Porcentagem Meta`](#41-porcentagem-meta), [`42 Diferença Meta`](#42-diferenca-meta), [`44 Porcentagem Meta Comparavel`](#44-porcentagem-meta-comparavel), [`46 Posicao na Equipe`](#46-posicao-na-equipe), [`47 Media Faturamento Equipe`](#47-media-faturamento-equipe), [`49 Diferenca Meta Comparavel`](#49-diferenca-meta-comparavel), [`50 Eixo Y max Grafico Comercial`](03-formatacoes.md#50-eixo-y-max-grafico-comercial), [`51 Faturamento formatação de texto`](03-formatacoes.md#51-faturamento-formatacao-de-texto), [`52 Rank Cidade`](04-auxiliares.md#52-rank-cidade), [`53 Max Y Visual 01 pg Vendedores`](04-auxiliares.md#53-max-y-visual-01-pg-vendedores), [`58 Cor Maior Unidade`](04-auxiliares.md#58-cor-maior-unidade), [`59 Variacao Faturamento`](#59-variacao-faturamento), [`67 HTML Cartoes KPI`](visuais-svg.md#67-html-cartoes-kpi), [`68 HTML Anel Meta`](visuais-svg.md#68-html-anel-meta), [`69 HTML - Visual 03 - Comerical - Medida`](visuais-svg.md#69-html-visual-03-comerical-medida), [`70 HTML Cartoes Vendedor`](visuais-svg.md#70-html-cartoes-vendedor), [`71 HTML Mapa Calor`](visuais-svg.md#71-html-mapa-calor), [`73 HTML Indicadores Vendedor`](visuais-svg.md#73-html-indicadores-vendedor), [`74 HTML Posicao na Equipe`](visuais-svg.md#74-html-posicao-na-equipe), [`75 HTML Resumo Carteira`](visuais-svg.md#75-html-resumo-carteira), [`76 HTML Indicadores Carteira`](visuais-svg.md#76-html-indicadores-carteira), [`77 HTML Clientes Para Visitar`](visuais-svg.md#77-html-clientes-para-visitar), [`78 HTML Clientes Novos`](visuais-svg.md#78-html-clientes-novos), [`80 HTML Indicadores Equipe`](visuais-svg.md#80-html-indicadores-equipe), [`81 HTML Ranking Equipe`](visuais-svg.md#81-html-ranking-equipe), [`82 HTML Pontos de Atencao`](visuais-svg.md#82-html-pontos-de-atencao), [`83 HTML Destaques Vendedores`](visuais-svg.md#83-html-destaques-vendedores), [`84 HTML Meta por Mes`](visuais-svg.md#84-html-meta-por-mes), [`85 HTML Onde Variou`](visuais-svg.md#85-html-onde-variou), [`86 HTML Mapa Cidades`](visuais-svg.md#86-html-mapa-cidades), [`87 HTML Sazonalidade Equipe`](visuais-svg.md#87-html-sazonalidade-equipe), [`88 HTML Resumo Equipe`](visuais-svg.md#88-html-resumo-equipe), [`89 HTML Pontos a Investigar`](visuais-svg.md#89-html-pontos-a-investigar), [`90 HTML Pontos Fortes`](visuais-svg.md#90-html-pontos-fortes), [`Context Medida z`](tooltip-rosca.md#context-medida-z), [`Linha Atual`](tooltip-rosca.md#linha-atual), [`Seta para Cima`](tooltip-rosca.md#seta-para-cima), [`Seta para baixo  ( limit Inferior )`](tooltip-rosca.md#seta-para-baixo-limit-inferior), [`Seta para baixo  ( limit sup )`](tooltip-rosca.md#seta-para-baixo-limit-sup)

```dax
    CALCULATE(
        SUMX(
            fVendas,
            fVendas[Qtde] * fVendas[Valor Unit]
        ),
        dStatus[Id Status] = 1
    )
```
<!-- gerado:fim medida:01 Faturamento -->

## 02 Custo

Soma de `Qtde × Custo Unit` das vendas válidas. *(descrição deduzida do código)*

- **Regra de negócio:** [Faturamento, custo, despesa, impostos e comissão](../regras-de-negocio.md#faturamento-custo-despesa-impostos-e-comissao)

<!-- gerado:inicio medida:02 Custo -->
- **Tabela:** `_Medidas`
- **Formato:** `"R$"\ #,0.00;-"R$"\ #,0.00;"R$"\ #,0.00`
- **Usada nas guias:** nenhum visual
- **Depende de:** nenhuma medida
- **É usada por:** [`03 Lucro Bruto`](#03-lucro-bruto), [`04 Margem Bruta`](#04-margem-bruta), [`08 Abatimento`](#08-abatimento)

```dax
    CALCULATE(
        SUMX(
            fVendas,
            fVendas[Qtde] * fVendas[Custo Unit]
        ),
        dStatus[Id Status] = 1 
    )
```
<!-- gerado:fim medida:02 Custo -->

## 03 Lucro Bruto

Lucro Bruto em R$ = Faturamento - Custo

- **Regra de negócio:** [Resultado e margens](../regras-de-negocio.md#resultado-e-margens)

<!-- gerado:inicio medida:03 Lucro Bruto -->
- **Tabela:** `_Medidas`
- **Formato:** `"R$"\ #,0.00;-"R$"\ #,0.00;"R$"\ #,0.00`
- **Usada nas guias:** nenhum visual
- **Depende de:** [`01 Faturamento`](#01-faturamento), [`02 Custo`](#02-custo)
- **É usada por:** nenhuma medida

```dax
// Lucro Bruto = Faturamento - Custo
[01 Faturamento] - [02 Custo]
```
<!-- gerado:fim medida:03 Lucro Bruto -->

## 04 Margem Bruta

Margem Bruta (%) = (Faturamento - Custo) / Faturamento

- **Regra de negócio:** [Resultado e margens](../regras-de-negocio.md#resultado-e-margens)

<!-- gerado:inicio medida:04 Margem Bruta -->
- **Tabela:** `_Medidas`
- **Formato:** `0.00%;-0.00%;0.00%`
- **Usada nas guias:** nenhum visual
- **Depende de:** [`01 Faturamento`](#01-faturamento), [`02 Custo`](#02-custo)
- **É usada por:** nenhuma medida

```dax
// Margem Bruta = (Faturamento - Custo) / Faturamento
VAR _Faturamento = [01 Faturamento]
VAR _Custo = [02 Custo]
VAR _MargemBruta = _Faturamento - _Custo

RETURN
    DIVIDE(
        _MargemBruta,
        _Faturamento,
        BLANK()
    )
```
<!-- gerado:fim medida:04 Margem Bruta -->

## 05 Despesa

Soma de `Qtde × Despesa Unit` das vendas válidas. *(descrição deduzida do código)*

- **Regra de negócio:** [Faturamento, custo, despesa, impostos e comissão](../regras-de-negocio.md#faturamento-custo-despesa-impostos-e-comissao)

<!-- gerado:inicio medida:05 Despesa -->
- **Tabela:** `_Medidas`
- **Formato:** `"R$"\ #,0;-"R$"\ #,0;"R$"\ #,0`
- **Usada nas guias:** nenhum visual
- **Depende de:** nenhuma medida
- **É usada por:** [`08 Abatimento`](#08-abatimento)

```dax
    CALCULATE(
        SUMX(
            fVendas,
            fVendas[Qtde] * fVendas[Despesa Unit]
        ),
        dStatus[Id Status] = 1 
    )
```
<!-- gerado:fim medida:05 Despesa -->

## 06 Impostos

Soma de `Qtde × Impostos Unit` das vendas válidas. *(descrição deduzida do código)*

- **Regra de negócio:** [Faturamento, custo, despesa, impostos e comissão](../regras-de-negocio.md#faturamento-custo-despesa-impostos-e-comissao)

<!-- gerado:inicio medida:06 Impostos -->
- **Tabela:** `_Medidas`
- **Formato:** `"R$"\ #,0.00;-"R$"\ #,0.00;"R$"\ #,0.00`
- **Usada nas guias:** nenhum visual
- **Depende de:** nenhuma medida
- **É usada por:** [`08 Abatimento`](#08-abatimento)

```dax
    CALCULATE(
        SUMX(
            fVendas,
            fVendas[Qtde] * fVendas[Impostos Unit]
        ),
        dStatus[Id Status] = 1 
    )
```
<!-- gerado:fim medida:06 Impostos -->

## 07 Comissao

Soma de `Qtde × Comissão Unit` das vendas válidas. *(descrição deduzida do código)*

- **Regra de negócio:** [Faturamento, custo, despesa, impostos e comissão](../regras-de-negocio.md#faturamento-custo-despesa-impostos-e-comissao)

<!-- gerado:inicio medida:07 Comissao -->
- **Tabela:** `_Medidas`
- **Formato:** `"R$"\ #,0.00;-"R$"\ #,0.00;"R$"\ #,0.00`
- **Usada nas guias:** [Vendedores](../guias-do-relatorio/vendedores.md)
- **Depende de:** nenhuma medida
- **É usada por:** [`08 Abatimento`](#08-abatimento), [`33 Comissao LY`](02-temporais.md#33-comissao-ly), [`34 Comissao YoY %`](02-temporais.md#34-comissao-yoy), [`35 Comissao MoM %`](02-temporais.md#35-comissao-mom), [`70 HTML Cartoes Vendedor`](visuais-svg.md#70-html-cartoes-vendedor), [`73 HTML Indicadores Vendedor`](visuais-svg.md#73-html-indicadores-vendedor)

```dax
    CALCULATE(
           SUMX(
            fVendas,
            fVendas[Qtde] * fVendas[Comissão Unit]
        ),
        dStatus[Id Status] = 1 
    )
```
<!-- gerado:fim medida:07 Comissao -->

## 08 Abatimento

Soma de custo, despesa, impostos e comissão. *(descrição deduzida do código)*

- **Regra de negócio:** [Resultado e margens](../regras-de-negocio.md#resultado-e-margens)

<!-- gerado:inicio medida:08 Abatimento -->
- **Tabela:** `_Medidas`
- **Formato:** `"R$"\ #,0;-"R$"\ #,0;"R$"\ #,0`
- **Usada nas guias:** [Analítico](../guias-do-relatorio/analitico.md)
- **Depende de:** [`02 Custo`](#02-custo), [`05 Despesa`](#05-despesa), [`06 Impostos`](#06-impostos), [`07 Comissao`](#07-comissao)
- **É usada por:** [`09 Resultado`](#09-resultado)

```dax
    [02 Custo] + [05 Despesa] + [06 Impostos] + [07 Comissao]
```
<!-- gerado:fim medida:08 Abatimento -->

## 09 Resultado

Faturamento menos o abatimento (custo, despesa, impostos e comissão). *(descrição deduzida do código)*

- **Regra de negócio:** [Resultado e margens](../regras-de-negocio.md#resultado-e-margens)

<!-- gerado:inicio medida:09 Resultado -->
- **Tabela:** `_Medidas`
- **Formato:** `"R$"\ #,0;-"R$"\ #,0;"R$"\ #,0`
- **Usada nas guias:** [Vendedores](../guias-do-relatorio/vendedores.md), [Analítico](../guias-do-relatorio/analitico.md)
- **Depende de:** [`01 Faturamento`](#01-faturamento), [`08 Abatimento`](#08-abatimento)
- **É usada por:** [`10 Margem`](#10-margem), [`29 Resultado LM`](02-temporais.md#29-resultado-lm), [`30 Resultado LY`](02-temporais.md#30-resultado-ly), [`31 Resultado YoY %`](02-temporais.md#31-resultado-yoy), [`32 Resultado MoM %`](02-temporais.md#32-resultado-mom), [`67 HTML Cartoes KPI`](visuais-svg.md#67-html-cartoes-kpi), [`70 HTML Cartoes Vendedor`](visuais-svg.md#70-html-cartoes-vendedor), [`73 HTML Indicadores Vendedor`](visuais-svg.md#73-html-indicadores-vendedor), [`80 HTML Indicadores Equipe`](visuais-svg.md#80-html-indicadores-equipe)

```dax
    [01 Faturamento] - [08 Abatimento]
```
<!-- gerado:fim medida:09 Resultado -->

## 10 Margem

Margem Líquida (%) = (Resultado / Faturamento) com tratamento de divisão por zero

- **Regra de negócio:** [Resultado e margens](../regras-de-negocio.md#resultado-e-margens)

<!-- gerado:inicio medida:10 Margem -->
- **Tabela:** `_Medidas`
- **Formato:** `0.00%;-0.00%;0.00%`
- **Usada nas guias:** [Comercial ](../guias-do-relatorio/comercial.md), [Analítico](../guias-do-relatorio/analitico.md), [Vendedores da equipe](../guias-do-relatorio/vendedores-da-equipe.md), *TooltiposTabela*
- **Depende de:** [`01 Faturamento`](#01-faturamento), [`09 Resultado`](#09-resultado)
- **É usada por:** [`25 Margem LM`](02-temporais.md#25-margem-lm), [`26 Margem LY`](02-temporais.md#26-margem-ly), [`27 Margem YoY %`](02-temporais.md#27-margem-yoy), [`28 Margem MoM %`](02-temporais.md#28-margem-mom), [`36 Margem YoY p.p.`](02-temporais.md#36-margem-yoy-pp), [`48 Margem da Equipe`](#48-margem-da-equipe), [`67 HTML Cartoes KPI`](visuais-svg.md#67-html-cartoes-kpi), [`70 HTML Cartoes Vendedor`](visuais-svg.md#70-html-cartoes-vendedor), [`73 HTML Indicadores Vendedor`](visuais-svg.md#73-html-indicadores-vendedor), [`80 HTML Indicadores Equipe`](visuais-svg.md#80-html-indicadores-equipe), [`82 HTML Pontos de Atencao`](visuais-svg.md#82-html-pontos-de-atencao), [`83 HTML Destaques Vendedores`](visuais-svg.md#83-html-destaques-vendedores), [`84 HTML Meta por Mes`](visuais-svg.md#84-html-meta-por-mes), [`89 HTML Pontos a Investigar`](visuais-svg.md#89-html-pontos-a-investigar), [`90 HTML Pontos Fortes`](visuais-svg.md#90-html-pontos-fortes)

```dax
// Margem Líquida = Resultado / Faturamento
DIVIDE(
    [09 Resultado],
    [01 Faturamento],
    BLANK()
)
```
<!-- gerado:fim medida:10 Margem -->

## 11 Qtde Vendas

Contagem de números de venda distintos (`Num Venda`). *(descrição deduzida do código)*

- **Regra de negócio:** [Quantidade de vendas e positivação](../regras-de-negocio.md#quantidade-de-vendas-e-positivacao)
- **Observação:** **Não filtra o status:** conta as vendas válidas e as inválidas. As medidas de valor consideram só as válidas. Intencional, confirmado pelo desenvolvedor.

<!-- gerado:inicio medida:11 Qtde Vendas -->
- **Tabela:** `_Medidas`
- **Formato:** `#,0`
- **Usada nas guias:** [Analítico](../guias-do-relatorio/analitico.md)
- **Depende de:** nenhuma medida
- **É usada por:** nenhuma medida

```dax
DISTINCTCOUNT(fVendas[Num Venda])
```
<!-- gerado:fim medida:11 Qtde Vendas -->

## 12 Positivação Clientes

Quantidade de clientes únicos com vendas efetivadas (Status = 1)

- **Regra de negócio:** [Quantidade de vendas e positivação](../regras-de-negocio.md#quantidade-de-vendas-e-positivacao)
- **Observação:** Considera só vendas válidas (`Id Status = 1`).

<!-- gerado:inicio medida:12 Positivação Clientes -->
- **Tabela:** `_Medidas`
- **Formato:** `0`
- **Usada nas guias:** [Vendedores](../guias-do-relatorio/vendedores.md), [Analítico](../guias-do-relatorio/analitico.md), [Equipe](../guias-do-relatorio/equipe.md), [Vendedores da equipe](../guias-do-relatorio/vendedores-da-equipe.md), [Meu desempenho](../guias-do-relatorio/meu-desempenho.md)
- **Depende de:** nenhuma medida
- **É usada por:** [`37 Faturamento por Cliente`](#37-faturamento-por-cliente), [`57 Cor Maior Mes Clientes`](04-auxiliares.md#57-cor-maior-mes-clientes), [`75 HTML Resumo Carteira`](visuais-svg.md#75-html-resumo-carteira), [`76 HTML Indicadores Carteira`](visuais-svg.md#76-html-indicadores-carteira), [`80 HTML Indicadores Equipe`](visuais-svg.md#80-html-indicadores-equipe), [`83 HTML Destaques Vendedores`](visuais-svg.md#83-html-destaques-vendedores), [`84 HTML Meta por Mes`](visuais-svg.md#84-html-meta-por-mes)

```dax
// Refere-se a Qtde de clientes que efetuaram compras efetivadas
CALCULATE(
    DISTINCTCOUNT(fVendas[Id Cliente]),
    dStatus[Id Status] = 1
)
```
<!-- gerado:fim medida:12 Positivação Clientes -->

## 13 Positivação Produtos

Quantidade de produtos únicos vendidos (Status = 1)

- **Regra de negócio:** [Quantidade de vendas e positivação](../regras-de-negocio.md#quantidade-de-vendas-e-positivacao)
- **Observação:** Considera só vendas válidas (`Id Status = 1`).

<!-- gerado:inicio medida:13 Positivação Produtos -->
- **Tabela:** `_Medidas`
- **Formato:** `0`
- **Usada nas guias:** [Analítico](../guias-do-relatorio/analitico.md)
- **Depende de:** nenhuma medida
- **É usada por:** nenhuma medida

```dax
// Refere-se a Qtde de produtos vendidos efetivamente
CALCULATE(
    DISTINCTCOUNT(fVendas[Id Produto]),
    dStatus[Id Status] = 1
)
```
<!-- gerado:fim medida:13 Positivação Produtos -->

## 14 Clientes Novos

Clientes com compra válida no período que nunca tinham comprado antes, no contexto do filtro (na guia Meu desempenho, do vendedor escolhido). Vazio quando não há histórico anterior.

<!-- gerado:inicio medida:14 Clientes Novos -->
- **Tabela:** `_Medidas`
- **Formato:** `0`
- **Usada nas guias:** [Vendedores da equipe](../guias-do-relatorio/vendedores-da-equipe.md)
- **Depende de:** nenhuma medida
- **É usada por:** [`75 HTML Resumo Carteira`](visuais-svg.md#75-html-resumo-carteira), [`76 HTML Indicadores Carteira`](visuais-svg.md#76-html-indicadores-carteira), [`90 HTML Pontos Fortes`](visuais-svg.md#90-html-pontos-fortes)

```dax
-- Clientes com compra válida no período que nunca tinham comprado do vendedor antes
VAR _ini = MIN( dCalendario[Id Data] )
VAR _agora = CALCULATETABLE( VALUES( fVendas[Id Cliente] ), dStatus[Id Status] = 1 )
VAR _antes = CALCULATETABLE( VALUES( fVendas[Id Cliente] ), dStatus[Id Status] = 1, REMOVEFILTERS( dCalendario ), dCalendario[Id Data] < _ini )
RETURN
    IF( NOT ISEMPTY( _antes ), COUNTROWS( EXCEPT( _agora, _antes ) ) + 0 )
```
<!-- gerado:fim medida:14 Clientes Novos -->

## 15 Clientes Inativos

Clientes que compraram no mesmo período do ano anterior e não compraram no período. Vazio quando não há ano anterior.

<!-- gerado:inicio medida:15 Clientes Inativos -->
- **Tabela:** `_Medidas`
- **Formato:** `0`
- **Usada nas guias:** [Vendedores da equipe](../guias-do-relatorio/vendedores-da-equipe.md)
- **Depende de:** nenhuma medida
- **É usada por:** [`75 HTML Resumo Carteira`](visuais-svg.md#75-html-resumo-carteira), [`76 HTML Indicadores Carteira`](visuais-svg.md#76-html-indicadores-carteira), [`77 HTML Clientes Para Visitar`](visuais-svg.md#77-html-clientes-para-visitar), [`78 HTML Clientes Novos`](visuais-svg.md#78-html-clientes-novos), [`89 HTML Pontos a Investigar`](visuais-svg.md#89-html-pontos-a-investigar)

```dax
-- Clientes que compraram no mesmo período do ano anterior e não compraram no período
VAR _agora = CALCULATETABLE( VALUES( fVendas[Id Cliente] ), dStatus[Id Status] = 1 )
VAR _ly = CALCULATETABLE( VALUES( fVendas[Id Cliente] ), dStatus[Id Status] = 1, CALCULATETABLE( SAMEPERIODLASTYEAR( dCalendario[Id Data] ), dCalendario[Datas com Venda] = TRUE() ) )
RETURN
    IF( NOT ISEMPTY( _ly ), COUNTROWS( EXCEPT( _ly, _agora ) ) + 0 )
```
<!-- gerado:fim medida:15 Clientes Inativos -->

## 16 Clientes Mantidos

Clientes que compraram no período e também no mesmo período do ano anterior. Vazio quando não há ano anterior.

<!-- gerado:inicio medida:16 Clientes Mantidos -->
- **Tabela:** `_Medidas`
- **Formato:** `0`
- **Usada nas guias:** nenhum visual
- **Depende de:** nenhuma medida
- **É usada por:** [`76 HTML Indicadores Carteira`](visuais-svg.md#76-html-indicadores-carteira)

```dax
-- Clientes que compraram no período e também no mesmo período do ano anterior
VAR _agora = CALCULATETABLE( VALUES( fVendas[Id Cliente] ), dStatus[Id Status] = 1 )
VAR _ly = CALCULATETABLE( VALUES( fVendas[Id Cliente] ), dStatus[Id Status] = 1, CALCULATETABLE( SAMEPERIODLASTYEAR( dCalendario[Id Data] ), dCalendario[Datas com Venda] = TRUE() ) )
RETURN
    IF( NOT ISEMPTY( _ly ), COUNTROWS( INTERSECT( _agora, _ly ) ) + 0 )
```
<!-- gerado:fim medida:16 Clientes Mantidos -->

## 17 Clientes Retomados

Clientes que já tinham comprado antes, não no mesmo período do ano anterior, e voltaram a comprar no período. Vazio quando não há ano anterior.

<!-- gerado:inicio medida:17 Clientes Retomados -->
- **Tabela:** `_Medidas`
- **Formato:** `0`
- **Usada nas guias:** nenhum visual
- **Depende de:** nenhuma medida
- **É usada por:** [`76 HTML Indicadores Carteira`](visuais-svg.md#76-html-indicadores-carteira)

```dax
-- Clientes que já tinham comprado antes, não no mesmo período do ano anterior, e voltaram
VAR _ini = MIN( dCalendario[Id Data] )
VAR _agora = CALCULATETABLE( VALUES( fVendas[Id Cliente] ), dStatus[Id Status] = 1 )
VAR _ly = CALCULATETABLE( VALUES( fVendas[Id Cliente] ), dStatus[Id Status] = 1, CALCULATETABLE( SAMEPERIODLASTYEAR( dCalendario[Id Data] ), dCalendario[Datas com Venda] = TRUE() ) )
VAR _antes = CALCULATETABLE( VALUES( fVendas[Id Cliente] ), dStatus[Id Status] = 1, REMOVEFILTERS( dCalendario ), dCalendario[Id Data] < _ini )
RETURN
    IF( NOT ISEMPTY( _ly ), COUNTROWS( EXCEPT( INTERSECT( _agora, _antes ), _ly ) ) + 0 )
```
<!-- gerado:fim medida:17 Clientes Retomados -->

## 18 Situacao Cliente

Situação de cada cliente no período: Novo, Mantido ou Voltou. Traço quando não há histórico anterior.

<!-- gerado:inicio medida:18 Situacao Cliente -->
- **Tabela:** `_Medidas`
- **Formato:** padrão
- **Usada nas guias:** [Minha carteira](../guias-do-relatorio/minha-carteira.md)
- **Depende de:** [`01 Faturamento`](#01-faturamento), [`22 Faturamento LY`](02-temporais.md#22-faturamento-ly)
- **É usada por:** [`76 HTML Indicadores Carteira`](visuais-svg.md#76-html-indicadores-carteira), [`77 HTML Clientes Para Visitar`](visuais-svg.md#77-html-clientes-para-visitar), [`78 HTML Clientes Novos`](visuais-svg.md#78-html-clientes-novos)

```dax
-- Por cliente: novo, mantido ou voltou; traço quando não há histórico anterior para comparar
VAR _ini = MIN( dCalendario[Id Data] )
VAR _temHistorico = CALCULATE( NOT ISEMPTY( fVendas ), REMOVEFILTERS(), dCalendario[Id Data] < _ini )
RETURN
    IF( HASONEVALUE( dClientes[Cliente] ) && NOT ISBLANK( [01 Faturamento] ),
        SWITCH( TRUE(),
            NOT _temHistorico, "–",
            ISBLANK( CALCULATE( [01 Faturamento], REMOVEFILTERS( dCalendario ), dCalendario[Id Data] < _ini ) ), "Novo",
            NOT ISBLANK( [22 Faturamento LY] ), "Mantido",
            "Voltou" ) )
```
<!-- gerado:fim medida:18 Situacao Cliente -->

## 19 Ultima Compra

Data da última compra válida até o fim do período filtrado.

<!-- gerado:inicio medida:19 Ultima Compra -->
- **Tabela:** `_Medidas`
- **Formato:** `dd/mm/yyyy`
- **Usada nas guias:** [Insights](../guias-do-relatorio/insights.md), [Minha carteira](../guias-do-relatorio/minha-carteira.md)
- **Depende de:** nenhuma medida
- **É usada por:** [`77 HTML Clientes Para Visitar`](visuais-svg.md#77-html-clientes-para-visitar)

```dax
-- Última compra válida até o fim do período filtrado
VAR _fim = MAX( dCalendario[Id Data] )
RETURN
    CALCULATE( MAX( fVendas[Data Pedido] ), dStatus[Id Status] = 1, REMOVEFILTERS( dCalendario ), dCalendario[Id Data] <= _fim )
```
<!-- gerado:fim medida:19 Ultima Compra -->

## 37 Faturamento por Cliente

Faturamento médio por cliente atendido no período. No total da equipe, cada cliente conta uma vez.

<!-- gerado:inicio medida:37 Faturamento por Cliente -->
- **Tabela:** `_Medidas`
- **Formato:** `"R$ "#,0.00;-"R$ "#,0.00`
- **Usada nas guias:** [Vendedores da equipe](../guias-do-relatorio/vendedores-da-equipe.md)
- **Depende de:** [`01 Faturamento`](#01-faturamento), [`12 Positivação Clientes`](#12-positivacao-clientes)
- **É usada por:** nenhuma medida

```dax
-- Faturamento médio por cliente atendido no período
DIVIDE( [01 Faturamento], [12 Positivação Clientes] )
```
<!-- gerado:fim medida:37 Faturamento por Cliente -->

## 38 Faturamento Clientes Inativos

O que os clientes inativos (compraram no mesmo período do ano anterior e não compraram no período) tinham comprado. Vazio quando não há inativos ou ano anterior.

<!-- gerado:inicio medida:38 Faturamento Clientes Inativos -->
- **Tabela:** `_Medidas`
- **Formato:** `"R$ "#,0.00;-"R$ "#,0.00`
- **Usada nas guias:** [Insights](../guias-do-relatorio/insights.md)
- **Depende de:** [`22 Faturamento LY`](02-temporais.md#22-faturamento-ly)
- **É usada por:** [`89 HTML Pontos a Investigar`](visuais-svg.md#89-html-pontos-a-investigar)

```dax
-- O que os clientes inativos compraram no mesmo período do ano anterior
VAR _agora = CALCULATETABLE( VALUES( fVendas[Id Cliente] ), dStatus[Id Status] = 1 )
VAR _ly = CALCULATETABLE( VALUES( fVendas[Id Cliente] ), dStatus[Id Status] = 1, CALCULATETABLE( SAMEPERIODLASTYEAR( dCalendario[Id Data] ), dCalendario[Datas com Venda] = TRUE() ) )
VAR _inativos = EXCEPT( _ly, _agora )
RETURN
    IF( NOT ISEMPTY( _inativos ), CALCULATE( [22 Faturamento LY], TREATAS( _inativos, dClientes[Id Cliente] ) ) )
```
<!-- gerado:fim medida:38 Faturamento Clientes Inativos -->

## 39 Variacao Absoluta

Tamanho da variação do faturamento, sem o sinal. Serve para ordenar a árvore da guia Explorar pelo que mais pesou, em queda ou em crescimento.

<!-- gerado:inicio medida:39 Variacao Absoluta -->
- **Tabela:** `_Medidas`
- **Formato:** `"R$ "#,0.00;-"R$ "#,0.00`
- **Usada nas guias:** [Explorar](../guias-do-relatorio/explorar.md)
- **Depende de:** [`59 Variacao Faturamento`](#59-variacao-faturamento)
- **É usada por:** nenhuma medida

```dax
ABS( [59 Variacao Faturamento] )
```
<!-- gerado:fim medida:39 Variacao Absoluta -->

## 40 Meta

Soma de `Valor Meta`, a meta de vendas dos vendedores. *(descrição deduzida do código)*

- **Regra de negócio:** [Metas](../regras-de-negocio.md#metas)

<!-- gerado:inicio medida:40 Meta -->
- **Tabela:** `_Medidas`
- **Formato:** `"R$"\ #,0;-"R$"\ #,0;"R$"\ #,0`
- **Usada nas guias:** nenhum visual
- **Depende de:** nenhuma medida
- **É usada por:** [`43 Meta Comparavel`](#43-meta-comparavel)

```dax
SUM(fMetas[Valor Meta])
```
<!-- gerado:fim medida:40 Meta -->

## 41 Porcentagem Meta

Percentual de atingimento: Faturamento / Meta

- **Regra de negócio:** [Metas](../regras-de-negocio.md#metas)

<!-- gerado:inicio medida:41 Porcentagem Meta -->
- **Tabela:** `_Medidas`
- **Formato:** `0.00%;-0.00%;0.00%`
- **Usada nas guias:** *TooltiposGrafico01*
- **Depende de:** [`01 Faturamento`](#01-faturamento), [`43 Meta Comparavel`](#43-meta-comparavel)
- **É usada por:** [`68 HTML Anel Meta`](visuais-svg.md#68-html-anel-meta)

```dax
// Percentual de atingimento da meta comparável: só os meses com vendas
VAR _Faturamento = [01 Faturamento]
VAR _Meta = [43 Meta Comparavel]

RETURN
    DIVIDE(
        _Faturamento,
        _Meta,
        BLANK()
    )
```
<!-- gerado:fim medida:41 Porcentagem Meta -->

## 42 Diferença Meta

Diferença, em valor absoluto, entre a meta e o faturamento. *(descrição deduzida do código)*

- **Regra de negócio:** [Metas](../regras-de-negocio.md#metas)
- **Observação:** Usa `ABS`: o resultado é sempre positivo e não diz se o faturamento ficou acima ou abaixo da meta. A documentação anterior descrevia a medida como "Faturamento − Meta".

<!-- gerado:inicio medida:42 Diferença Meta -->
- **Tabela:** `_Medidas`
- **Formato:** `"R$"\ #,0;-"R$"\ #,0;"R$"\ #,0`
- **Usada nas guias:** [Vendedores](../guias-do-relatorio/vendedores.md)
- **Depende de:** [`01 Faturamento`](#01-faturamento), [`43 Meta Comparavel`](#43-meta-comparavel)
- **É usada por:** nenhuma medida

```dax
IF( NOT ISBLANK( [43 Meta Comparavel] ), ABS( [43 Meta Comparavel] - [01 Faturamento] ) )
```
<!-- gerado:fim medida:42 Diferença Meta -->

## 43 Meta Comparavel

Meta só dos meses com vendas, e só quando a comparação faz sentido. Fica em branco com filtro de unidade, forma de pagamento, cliente ou cidade, produto ou status, porque a meta existe só por vendedor e mês.

<!-- gerado:inicio medida:43 Meta Comparavel -->
- **Tabela:** `_Medidas`
- **Formato:** `"R$"\ #,0;-"R$"\ #,0;"R$"\ #,0`
- **Usada nas guias:** [Vendedores](../guias-do-relatorio/vendedores.md), [Equipe](../guias-do-relatorio/equipe.md), [Vendedores da equipe](../guias-do-relatorio/vendedores-da-equipe.md), [Meu desempenho](../guias-do-relatorio/meu-desempenho.md), *TooltiposGrafico01*
- **Depende de:** [`40 Meta`](#40-meta)
- **É usada por:** [`41 Porcentagem Meta`](#41-porcentagem-meta), [`42 Diferença Meta`](#42-diferenca-meta), [`44 Porcentagem Meta Comparavel`](#44-porcentagem-meta-comparavel), [`45 Meta Grafico Evolucao`](03-formatacoes.md#45-meta-grafico-evolucao), [`49 Diferenca Meta Comparavel`](#49-diferenca-meta-comparavel), [`68 HTML Anel Meta`](visuais-svg.md#68-html-anel-meta), [`73 HTML Indicadores Vendedor`](visuais-svg.md#73-html-indicadores-vendedor), [`80 HTML Indicadores Equipe`](visuais-svg.md#80-html-indicadores-equipe), [`81 HTML Ranking Equipe`](visuais-svg.md#81-html-ranking-equipe), [`82 HTML Pontos de Atencao`](visuais-svg.md#82-html-pontos-de-atencao), [`88 HTML Resumo Equipe`](visuais-svg.md#88-html-resumo-equipe), [`89 HTML Pontos a Investigar`](visuais-svg.md#89-html-pontos-a-investigar), [`90 HTML Pontos Fortes`](visuais-svg.md#90-html-pontos-fortes)

```dax
VAR _filtroSemMeta =
    ISFILTERED( dUnidades ) || ISFILTERED( dPagamento ) || ISFILTERED( dClientes ) || ISFILTERED( dProdutos ) || ISFILTERED( dStatus )
RETURN
    IF(
        NOT _filtroSemMeta,
        CALCULATE( [40 Meta], dCalendario[Datas com Venda] = TRUE() )
    )
```
<!-- gerado:fim medida:43 Meta Comparavel -->

## 44 Porcentagem Meta Comparavel

Faturamento dividido pela meta comparável. Em branco quando a meta não se aplica ao filtro.

<!-- gerado:inicio medida:44 Porcentagem Meta Comparavel -->
- **Tabela:** `_Medidas`
- **Formato:** `0.0%;-0.0%;0.0%`
- **Usada nas guias:** [Vendedores da equipe](../guias-do-relatorio/vendedores-da-equipe.md)
- **Depende de:** [`01 Faturamento`](#01-faturamento), [`43 Meta Comparavel`](#43-meta-comparavel)
- **É usada por:** [`67 HTML Cartoes KPI`](visuais-svg.md#67-html-cartoes-kpi), [`70 HTML Cartoes Vendedor`](visuais-svg.md#70-html-cartoes-vendedor), [`73 HTML Indicadores Vendedor`](visuais-svg.md#73-html-indicadores-vendedor), [`74 HTML Posicao na Equipe`](visuais-svg.md#74-html-posicao-na-equipe), [`80 HTML Indicadores Equipe`](visuais-svg.md#80-html-indicadores-equipe), [`81 HTML Ranking Equipe`](visuais-svg.md#81-html-ranking-equipe), [`82 HTML Pontos de Atencao`](visuais-svg.md#82-html-pontos-de-atencao), [`83 HTML Destaques Vendedores`](visuais-svg.md#83-html-destaques-vendedores), [`84 HTML Meta por Mes`](visuais-svg.md#84-html-meta-por-mes), [`88 HTML Resumo Equipe`](visuais-svg.md#88-html-resumo-equipe), [`89 HTML Pontos a Investigar`](visuais-svg.md#89-html-pontos-a-investigar), [`90 HTML Pontos Fortes`](visuais-svg.md#90-html-pontos-fortes)

```dax
DIVIDE( [01 Faturamento], [43 Meta Comparavel], BLANK() )
```
<!-- gerado:fim medida:44 Porcentagem Meta Comparavel -->

## 46 Posicao na Equipe

Posição do vendedor escolhido no ranking de faturamento da equipe do seu gerente.

<!-- gerado:inicio medida:46 Posicao na Equipe -->
- **Tabela:** `_Medidas`
- **Formato:** `0`
- **Usada nas guias:** nenhum visual
- **Depende de:** [`01 Faturamento`](#01-faturamento)
- **É usada por:** [`74 HTML Posicao na Equipe`](visuais-svg.md#74-html-posicao-na-equipe)

```dax
VAR _gerente = SELECTEDVALUE( dVendedores[Gerente] )
VAR _equipe = CALCULATETABLE( VALUES( dVendedores[Vendedor] ), REMOVEFILTERS( dVendedores ), dVendedores[Gerente] = _gerente )
VAR _fat = [01 Faturamento]
RETURN
    IF( HASONEVALUE( dVendedores[Vendedor] ) && NOT ISBLANK( _fat ), RANKX( _equipe, [01 Faturamento], _fat, DESC, SKIP ) )
```
<!-- gerado:fim medida:46 Posicao na Equipe -->

## 47 Media Faturamento Equipe

Média do faturamento dos vendedores da equipe, incluindo o escolhido.

<!-- gerado:inicio medida:47 Media Faturamento Equipe -->
- **Tabela:** `_Medidas`
- **Formato:** `"R$"\ #,0;-"R$"\ #,0;"R$"\ #,0`
- **Usada nas guias:** nenhum visual
- **Depende de:** [`01 Faturamento`](#01-faturamento)
- **É usada por:** [`74 HTML Posicao na Equipe`](visuais-svg.md#74-html-posicao-na-equipe)

```dax
VAR _gerente = SELECTEDVALUE( dVendedores[Gerente] )
VAR _equipe = CALCULATETABLE( VALUES( dVendedores[Vendedor] ), REMOVEFILTERS( dVendedores ), dVendedores[Gerente] = _gerente )
RETURN
    IF( NOT ISBLANK( _gerente ), AVERAGEX( _equipe, [01 Faturamento] ) )
```
<!-- gerado:fim medida:47 Media Faturamento Equipe -->

## 48 Margem da Equipe

Margem de toda a equipe do gerente do vendedor escolhido.

<!-- gerado:inicio medida:48 Margem da Equipe -->
- **Tabela:** `_Medidas`
- **Formato:** `0.00%;-0.00%;0.00%`
- **Usada nas guias:** nenhum visual
- **Depende de:** [`10 Margem`](#10-margem)
- **É usada por:** [`73 HTML Indicadores Vendedor`](visuais-svg.md#73-html-indicadores-vendedor)

```dax
VAR _gerente = SELECTEDVALUE( dVendedores[Gerente] )
RETURN
    IF( NOT ISBLANK( _gerente ), CALCULATE( [10 Margem], REMOVEFILTERS( dVendedores ), dVendedores[Gerente] = _gerente ) )
```
<!-- gerado:fim medida:48 Margem da Equipe -->

## 49 Diferenca Meta Comparavel

Quanto o faturamento passou (+) ou faltou (-) para a meta comparável. Vazio quando a meta não se aplica ao filtro.

<!-- gerado:inicio medida:49 Diferenca Meta Comparavel -->
- **Tabela:** `_Medidas`
- **Formato:** `"R$ "#,0.00;-"R$ "#,0.00`
- **Usada nas guias:** [Vendedores da equipe](../guias-do-relatorio/vendedores-da-equipe.md)
- **Depende de:** [`01 Faturamento`](#01-faturamento), [`43 Meta Comparavel`](#43-meta-comparavel)
- **É usada por:** nenhuma medida

```dax
-- Quanto passou (+) ou faltou (-) para a meta comparável
VAR _meta = [43 Meta Comparavel]
RETURN
    IF( NOT ISBLANK( _meta ), [01 Faturamento] - _meta )
```
<!-- gerado:fim medida:49 Diferenca Meta Comparavel -->

## 59 Variacao Faturamento

Faturamento do período menos o do mesmo período do ano anterior. Vazio quando não há ano anterior. É a medida da árvore da guia Explorar.

<!-- gerado:inicio medida:59 Variacao Faturamento -->
- **Tabela:** `_Medidas`
- **Formato:** `"R$ "#,0.00;-"R$ "#,0.00`
- **Usada nas guias:** [Explorar](../guias-do-relatorio/explorar.md), [Insights](../guias-do-relatorio/insights.md)
- **Depende de:** [`01 Faturamento`](#01-faturamento), [`22 Faturamento LY`](02-temporais.md#22-faturamento-ly)
- **É usada por:** [`39 Variacao Absoluta`](#39-variacao-absoluta), [`85 HTML Onde Variou`](visuais-svg.md#85-html-onde-variou)

```dax
-- Faturamento do período menos o do mesmo período do ano anterior; vazio sem ano anterior
VAR _ly = [22 Faturamento LY]
VAR _fat = [01 Faturamento]
RETURN
    IF( NOT ISBLANK( _ly ) || NOT ISBLANK( CALCULATE( [22 Faturamento LY], REMOVEFILTERS( dProdutos ), REMOVEFILTERS( dClientes ), REMOVEFILTERS( dUnidades ), REMOVEFILTERS( dPagamento ), REMOVEFILTERS( dVendedores ) ) ) && NOT ISBLANK( _fat ), _fat - _ly )
```
<!-- gerado:fim medida:59 Variacao Faturamento -->
