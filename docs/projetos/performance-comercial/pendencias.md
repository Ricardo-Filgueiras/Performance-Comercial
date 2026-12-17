# Pendências

Todas as perguntas em aberto da documentação deste projeto, num lugar só. Cada pendência também aparece na página de origem, como aviso `!!! pendente` ou, nas revisões de texto deduzido, como marca no próprio texto (por exemplo, "descrição deduzida do código").

Ao responder uma pendência: atualize a página de origem, tire o aviso e mova a linha para *Resolvidas*, com a data e a resposta resumida.

## Em aberto

"Afeta números?" quer dizer que a resposta pode mudar um resultado do painel (regra, filtro, cálculo). Essas vêm primeiro. O dono de todas é o desenvolvedor do projeto, porque não há área de negócio por trás do painel.

| # | Pendência | Página | Afeta números? | Dono | Prioridade |
|---:|---|---|---|---|---|
| 13 | `41 Porcentagem Meta` compara 2021 (vendas só até abril) com a meta do ano inteiro e mostra 32% em vez de 83%. Ela é usada na guia Vendedores e nas dicas. Decidir se passa a usar a meta comparável (`43`), o que muda números dessas guias. A decisão fica para a perspectiva Vendedor (Fase 5 do [rebrand](rebrand-2026.md)) | [Medidas DAX](medidas-dax/01-principais.md#41-porcentagem-meta) | sim | Desenvolvedor | média |
| 5 | Revisar a descrição das 38 medidas escritas a partir do código (as 40 medidas com `///` usam o texto do modelo), em especial `50 Eixo Y max Grafico Comercial`, `53 Max Y Visual 01 pg Vendedores` e `65 SVG Percentual Meta Velocimetro` | [Medidas DAX](medidas-dax/index.md) | não | Desenvolvedor | média |
| 6 | Revisar os textos "Para que serve" e "Como ler" das páginas de guia, deduzidos dos visuais | [Guias do relatório](guias-do-relatorio/index.md) | não | Desenvolvedor | baixa |
| 7 | Revisar as jornadas de uso, deduzidas dos visuais e não testadas com usuários. Desde 08/12/2026 estão agrupadas pelas perspectivas supervisor e vendedor, com as jornadas planejadas da reconstrução | [Como usar](como-usar.md) | não | Desenvolvedor | baixa |
| 8 | Conferir os nomes dos botões do Power BI Desktop no guia de atualizar os parâmetros, que não foi executado na escrita | [Fontes de dados](fontes-de-dados.md#como-atualizar-o-valor-dos-parametros) | não | Desenvolvedor | baixa |
| 9 | Definir uma meta de tempo de resposta do relatório. O texto anterior falava em menos de 5 segundos, mas isso nunca foi medido | [Escopo](escopo.md) | não | Desenvolvedor | baixa |
| 10 | Completar os motivos das decisões mais antigas, que o histórico do Git não registra | [Decisões técnicas](decisoes-tecnicas.md) | não | Desenvolvedor | baixa |
| 12 | Conferir o titular (Ricardo Filgueiras) e o ano (2025) escolhidos para a licença MIT | `LICENSE`, na raiz do repositório | não | Desenvolvedor | baixa |

## Pendências observadas no modelo

Problemas notados no modelo ou no relatório que a documentação não corrige (princípio: a documentação se adapta ao modelo). Os itens resolvidos saem desta tabela e vão para *Resolvidas*.

| # | Observação | Onde |
|---:|---|---|
| 2 | 15 medidas não chegam a nenhum visual: `03 Lucro Bruto`, `04 Margem Bruta`, `25 Margem LM`, `28 Margem MoM %`, `29 Resultado LM`, `32 Resultado MoM %`, `35 Comissao MoM %`, `50 Eixo Y max Grafico Comercial`, `52 Rank Cidade`, `60 SVG Cartao Faturamento v1`, `61 SVG Cartao Margem v1`, `62 SVG Cartao Resultado v1`, `63 SVG Cartao Comissao v1`, `65 SVG Percentual Meta Velocimetro`, `66 Meta Cor`. Manter ou remover é decisão do desenvolvedor | [Arquivo](arquivo/index.md#medidas-sem-uso-em-visuais) |
| 3 | A medida `65 SVG Percentual Meta Velocimetro` tem como expressão apenas o valor `1` | [Visuais SVG](medidas-dax/visuais-svg.md#65-svg-percentual-meta-velocimetro) |
| 4 | A consulta `fMetas` depende do nome do arquivo `Meta 2018.xlsx` e só entende arquivos nomeados `Meta AAAA.xlsx` | [Fontes de dados](fontes-de-dados.md#transformacoes-no-power-query) |
| 5 | O calendário tem data final fixa (31/12/2021). Vendas posteriores ficariam sem data. Hoje não existem, e isso é intencional | [Modelo de dados](modelo-de-dados.md#dcalendario) |
| 6 | A pasta `01.Principais` não tem espaço depois do ponto, e `02. Temporais` e `03. Formatações` têm | [Guia do desenvolvedor](guia-do-desenvolvedor.md#nomes) |
| 7 | O arquivo `.github/workflows/docs.yml` está vazio. A documentação é publicada manualmente, com `mkdocs gh-deploy` | [Decisões técnicas](decisoes-tecnicas.md#adr-012-documentacao-com-mkdocs-material-em-um-portal-por-projeto) |
| 8 | A pasta local e os valores dos três parâmetros de caminho usam a grafia antiga "Performace-Comercial". Funciona, mas quem renomear a pasta precisa atualizar os parâmetros | [Fontes de dados](fontes-de-dados.md#parametros) |
| 9 | `Catalogo.pdf` e a pasta `data/imagens/` estão no repositório, mas nenhuma consulta os usa | [Fontes de dados](fontes-de-dados.md#consultas-sem-uso-aparente) |
| 10 | A documentação anterior, em `arquivo/`, usa os nomes antigos de medidas. É um histórico mantido de propósito. O relatório já usa os nomes atuais | [Arquivo](arquivo/index.md) |
| 12 | Uma das seis guias novas abertas pela Capa (Insights) ainda não tem indicadores nem filtros. O conteúdo fica para as próximas fases do [rebrand](rebrand-2026.md) | [Guias do relatório](guias-do-relatorio/index.md#navegacao-em-transicao) |
| 13 | O relatório não tem mais marcadores, mas oito botões ainda dependem deles. O painel de filtros das quatro guias de análise está oculto e nenhum botão o abre | [Guias do relatório](guias-do-relatorio/index.md#navegacao-em-transicao) |
| 14 | O visual personalizado PureViz Infographic continua registrado em `report.json`, mas nenhum visual o usa. **Decidido em 17/12/2026:** remover o registro. A remoção ainda não foi feita | [Rebrand do dashboard 2026](rebrand-2026.md#registro) |
| 15 | Um produto do cadastro está com a marca "Northwin", provável erro de digitação de "Northwind" (15 produtos). Ele aparece como marca separada na árvore da guia Explorar. A correção é na planilha de origem | [Explorar](guias-do-relatorio/explorar.md) |

## Resolvidas

Respostas do desenvolvedor durante a reescrita da documentação.

| # | Pendência | Resposta | Data |
|---:|---|---|---|
| 1 | O projeto é de uso real, estudo ou portfólio? | Portfólio, com dados fictícios | 2026-10-21 |
| 2 | Quem usa o painel? | O gerente de equipe é o usuário de referência. Não há como simular vários usuários | 2026-10-21 |
| 3 | De onde vêm os dados? Excel ou CSV? | Planilhas Excel na pasta `data/`, junto com o projeto. O projeto não usa CSV | 2026-10-21 |
| 4 | As guias "antes" podem sair do relatório? | Não, ficam para mostrar a evolução do projeto. **Mudou em 17/12/2026:** as quatro guias saíram do relatório | 2026-10-21 |
| 5 | É preciso RLS? | Não | 2026-10-21 |
| 6 | Ticket médio e as análises avançadas continuam no plano? | Sim, como planejado, sem data | 2026-10-21 |
| 7 | Os valores unitários são multiplicados por `Qtde`? | Sim. Conferido no código das medidas | 2026-10-21 |
| 8 | O relacionamento inativo por `Data Envio` pode sair? | Não, deve ficar | 2026-10-21 |
| 9 | O período das vendas coincide com o calendário? | Sim, de 2018 a 2021. Não haverá dados depois de 31/12/2021. **Correção em 06/11/2026:** as vendas vão só até 30/04/2021; o calendário e as metas vão até 31/12/2021 | 2026-10-21 |
| 10 | Quais são os valores de `Status`? | Válidas (`1`) e Inválidas (`2`), lidos da planilha | 2026-10-21 |
| 11 | O uso de `zMetricas` na dica `TooltipRosca` é intencional? | Sim | 2026-10-21 |
| 12 | A numeração 80 a 99 continua reservada? | Sim | 2026-10-21 |
| 13 | A composição de despesa, impostos e comissão precisa ser definida? | Não, porque é um projeto de portfólio | 2026-10-21 |
| 14 | `11 Qtde Vendas` deve contar vendas de qualquer status? | Sim, é intencional | 2026-10-21 |
| 15 | A cor da meta (60% e 10%) e o uso de `ABS` na diferença para a meta são intencionais? | Sim | 2026-10-21 |
| 16 | `35 Comissao MoM %` sem o filtro `Datas com Venda` é intencional? | Sim | 2026-10-21 |
| 17 | É preciso validação de negócio? | Não: o projeto é de portfólio | 2026-10-21 |
| 18 | O arquivo `LICENSE` deve ser criado? | Sim, criado com a licença MIT | 2026-10-21 |
| 19 | As páginas antigas podem ser apagadas depois de migradas? | Sim, inclusive `docs/requisitos.md` | 2026-10-21 |
| 20 | Slug e estrutura de pastas | Slug `performance-comercial`; projeto em `src/projeto/performance-comercial/`; dados em `data/` | 2026-10-21 |
| 21 | O nome do repositório no GitHub vai continuar com a grafia antiga "Performace-Comercial"? | Não: renomeado para `Performance-Comercial` em 04/11/2026. A documentação passou para `https://ricardo-filgueiras.github.io/Performance-Comercial/` | 2026-11-05 |
| 22 | Os visuais usam 25 nomes antigos de medidas (pendência 1)? | Corrigido: os 25 nomes foram trocados pelos atuais em 89 arquivos do relatório (694 referências em visuais, marcadores e filtros). Nenhum campo aponta para medida inexistente, e o relatório abriu sem erro no Power BI Desktop | 2026-11-05 |
| 23 | As planilhas de meta têm o mesmo formato (pendência 2)? | Sim: as 4 têm as mesmas 14 colunas com dados. A de 2018 tem uma coluna e linhas vazias a mais, que a consulta descarta. `fMetas` tem 528 linhas (11 vendedores × 12 meses × 4 anos) | 2026-11-05 |
| 24 | As dimensões têm chave única (pendência 11)? | Sim, as 7. Nenhuma linha de `fVendas` ou `fMetas` fica sem correspondente nas dimensões | 2026-11-05 |
| 25 | 9 medidas sem pasta de exibição (observação 1) | `52 Rank Cidade`, `53 Max Y Visual 01 pg Vendedores` e `54 Nome Vendedor` foram para `04. Auxiliares`; as 6 de `zMetricas`, para `Tooltip Rosca`. Ficaram fora de uma pasta "Arquivadas" porque estão em uso | 2026-11-05 |
| 26 | Botão de link da Capa com o endereço antigo do repositório (observação 8) | Atualizado pelo desenvolvedor no Power BI Desktop | 2026-11-05 |
| 27 | Botões com marcador inexistente ou sem destino (pendência 3) | Corrigidos os 5: "Botão desempenho on" da Comercial → `RankCidVisivel`; "Botão desempenho on" e "botão rank on" da Comercial antes → `Desempenho Por Cidade v1` e `Rank Todas cidades v1`; o botão de menu "geral" das duas guias → a própria guia | 2026-11-05 |
| 28 | Criar a tag de linha de base (pendência 4) | `performance-comercial/baseline-pre-documentacao` criada no commit `6cf9c4c` e enviada ao GitHub. A tag `performance-comercial/v2.0.0` continua pendente | 2026-11-05 |
| 29 | Criar a tag `performance-comercial/v2.0.0` (pendência 4) | Criada no commit `23c7839`, de 02/02/2026, que tem o modelo da versão 2.0.0. A versão atual foi fechada como 2.1.0, com a tag `performance-comercial/v2.1.0` | 2026-11-06 |
| 30 | Marcadores `Desempenho Por Cidade v1` e `Rank Todas cidades v1`, que valiam só para um visual cada (observação 11) | Sem efeito: a guia que os usava e os próprios marcadores saíram do relatório | 2026-12-17 |
