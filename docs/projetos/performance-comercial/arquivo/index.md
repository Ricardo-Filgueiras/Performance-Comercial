# Arquivo

O que existe no projeto, mas não está em uso ou não é oficial. Continua documentado para consulta, sem disputar atenção com o que está em uso.

## Medidas de teste

Não há medidas de teste no modelo. A faixa de numeração 90 a 99 está reservada para testes e desenvolvimento, mas nenhuma medida a usa (ver [Guia do desenvolvedor](../guia-do-desenvolvedor.md#nomes)).

## Medidas sem uso em visuais

Medidas que nenhum visual do relatório usa diretamente: **28** das 84 da tabela `_Medidas`, contadas em 17/12/2026. Uma medida sem visual pode ser a base de outra que aparece no relatório, por isso a tabela diz se ela chega a algum visual por meio de outras medidas.

| Medida | Tabela | Usada por outra medida? | Chega a algum visual? |
|---|---|---|---|
| [`02 Custo`](../medidas-dax/01-principais.md#02-custo) | `_Medidas` | `03 Lucro Bruto`, `04 Margem Bruta`, `08 Abatimento` | sim, por outras medidas |
| [`03 Lucro Bruto`](../medidas-dax/01-principais.md#03-lucro-bruto) | `_Medidas` | não | **não** |
| [`04 Margem Bruta`](../medidas-dax/01-principais.md#04-margem-bruta) | `_Medidas` | não | **não** |
| [`05 Despesa`](../medidas-dax/01-principais.md#05-despesa) | `_Medidas` | `08 Abatimento` | sim, por outras medidas |
| [`06 Impostos`](../medidas-dax/01-principais.md#06-impostos) | `_Medidas` | `08 Abatimento` | sim, por outras medidas |
| [`16 Clientes Mantidos`](../medidas-dax/01-principais.md#16-clientes-mantidos) | `_Medidas` | `76 HTML Indicadores Carteira` | sim, por outras medidas |
| [`17 Clientes Retomados`](../medidas-dax/01-principais.md#17-clientes-retomados) | `_Medidas` | `76 HTML Indicadores Carteira` | sim, por outras medidas |
| [`24 Faturamento MoM %`](../medidas-dax/02-temporais.md#24-faturamento-mom) | `_Medidas` | `56 Rotulo Variacao Mensal` | sim, por outras medidas |
| [`25 Margem LM`](../medidas-dax/02-temporais.md#25-margem-lm) | `_Medidas` | `28 Margem MoM %` | **não** |
| [`26 Margem LY`](../medidas-dax/02-temporais.md#26-margem-ly) | `_Medidas` | `27 Margem YoY %`, `36 Margem YoY p.p.`, `67 HTML Cartoes KPI`, `70 HTML Cartoes Vendedor`, `73 HTML Indicadores Vendedor`, `80 HTML Indicadores Equipe` | sim, por outras medidas |
| [`27 Margem YoY %`](../medidas-dax/02-temporais.md#27-margem-yoy) | `_Medidas` | `64 SVG Tabela HTML Content Lite v1` | sim, por outras medidas |
| [`28 Margem MoM %`](../medidas-dax/02-temporais.md#28-margem-mom) | `_Medidas` | não | **não** |
| [`29 Resultado LM`](../medidas-dax/02-temporais.md#29-resultado-lm) | `_Medidas` | `32 Resultado MoM %` | **não** |
| [`30 Resultado LY`](../medidas-dax/02-temporais.md#30-resultado-ly) | `_Medidas` | `31 Resultado YoY %`, `67 HTML Cartoes KPI`, `70 HTML Cartoes Vendedor`, `73 HTML Indicadores Vendedor`, `80 HTML Indicadores Equipe` | sim, por outras medidas |
| [`31 Resultado YoY %`](../medidas-dax/02-temporais.md#31-resultado-yoy) | `_Medidas` | `67 HTML Cartoes KPI`, `70 HTML Cartoes Vendedor`, `73 HTML Indicadores Vendedor`, `80 HTML Indicadores Equipe` | sim, por outras medidas |
| [`32 Resultado MoM %`](../medidas-dax/02-temporais.md#32-resultado-mom) | `_Medidas` | não | **não** |
| [`33 Comissao LY`](../medidas-dax/02-temporais.md#33-comissao-ly) | `_Medidas` | `34 Comissao YoY %`, `70 HTML Cartoes Vendedor`, `73 HTML Indicadores Vendedor` | sim, por outras medidas |
| [`34 Comissao YoY %`](../medidas-dax/02-temporais.md#34-comissao-yoy) | `_Medidas` | `70 HTML Cartoes Vendedor`, `73 HTML Indicadores Vendedor` | sim, por outras medidas |
| [`35 Comissao MoM %`](../medidas-dax/02-temporais.md#35-comissao-mom) | `_Medidas` | não | **não** |
| [`36 Margem YoY p.p.`](../medidas-dax/02-temporais.md#36-margem-yoy-pp) | `_Medidas` | `67 HTML Cartoes KPI`, `70 HTML Cartoes Vendedor`, `73 HTML Indicadores Vendedor`, `80 HTML Indicadores Equipe` | sim, por outras medidas |
| [`40 Meta`](../medidas-dax/01-principais.md#40-meta) | `_Medidas` | `43 Meta Comparavel` | sim, por outras medidas |
| [`46 Posicao na Equipe`](../medidas-dax/01-principais.md#46-posicao-na-equipe) | `_Medidas` | `74 HTML Posicao na Equipe` | sim, por outras medidas |
| [`47 Media Faturamento Equipe`](../medidas-dax/01-principais.md#47-media-faturamento-equipe) | `_Medidas` | `74 HTML Posicao na Equipe` | sim, por outras medidas |
| [`48 Margem da Equipe`](../medidas-dax/01-principais.md#48-margem-da-equipe) | `_Medidas` | `73 HTML Indicadores Vendedor` | sim, por outras medidas |
| [`50 Eixo Y max Grafico Comercial`](../medidas-dax/03-formatacoes.md#50-eixo-y-max-grafico-comercial) | `_Medidas` | não | **não** |
| [`51 Faturamento formatação de texto`](../medidas-dax/03-formatacoes.md#51-faturamento-formatacao-de-texto) | `_Medidas` | `64 SVG Tabela HTML Content Lite v1` | sim, por outras medidas |
| [`52 Rank Cidade`](../medidas-dax/04-auxiliares.md#52-rank-cidade) | `_Medidas` | não | **não** |
| [`55 Periodo Analisado`](../medidas-dax/04-auxiliares.md#55-periodo-analisado) | `_Medidas` | `67 HTML Cartoes KPI` | sim, por outras medidas |

### Sem nenhum uso

Estas 9 medidas não chegam a nenhum visual, nem direta nem indiretamente: `03 Lucro Bruto`, `04 Margem Bruta`, `25 Margem LM`, `28 Margem MoM %`, `29 Resultado LM`, `32 Resultado MoM %`, `35 Comissao MoM %`, `50 Eixo Y max Grafico Comercial`, `52 Rank Cidade`.

A `50 Eixo Y max Grafico Comercial` e a `52 Rank Cidade` entraram na lista com as mudanças do relatório de dezembro de 2026.

Elas ficam no modelo, por decisão do desenvolvedor em 17/12/2026. Na mesma data, saíram seis medidas de desenho que também não apareciam em nenhum visual: `60 SVG Cartao Faturamento v1`, `61 SVG Cartao Margem v1`, `62 SVG Cartao Resultado v1`, `63 SVG Cartao Comissao v1`, `65 SVG Percentual Meta Velocimetro` e `66 Meta Cor`.

## Outros itens sem uso

| Item | Situação |
|---|---|
| Relacionamento inativo `fVendas[Data Envio]` para `dCalendario[Id Data]` | Nenhuma medida usa `USERELATIONSHIP`. O desenvolvedor decidiu mantê-lo ([ADR-010](../decisoes-tecnicas.md#adr-010-manter-o-relacionamento-inativo-por-data-envio)) |
| `data/Metas/Catalogo.pdf` e a pasta `data/imagens/` | Estão no repositório, mas nenhuma consulta do modelo os lê ([Fontes de dados](../fontes-de-dados.md#consultas-sem-uso-aparente)) |
| Colunas `Nome Vendedor`, `Nome Cliente`, `Nome Unidade`, `Faturamento Total` e `Custo Total` da planilha de vendas | A consulta de `fVendas` as descarta |
