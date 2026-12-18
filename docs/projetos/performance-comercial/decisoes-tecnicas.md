# Decisões técnicas

Registro de decisões de arquitetura do painel no formato ADR (*Architecture Decision Record*). Cada decisão tem:

- **Data e Commit:** quando a decisão entrou no repositório (`git log -1 --format="%h %ad" --date=short`). Preencha no momento em que escrever a decisão.
- **Contexto:** o problema ou a restrição que levou à decisão.
- **Decisão:** o que foi escolhido.
- **Consequências:** o que muda, para o bem e para o mal.

!!! pendente "Motivos não registrados"
    Estas decisões foram reconstruídas em 21/10/2026 a partir dos arquivos e do histórico do Git. A data e o commit são o **primeiro commit em que a decisão aparece** nos arquivos. O histórico não guarda o **motivo** das decisões mais antigas, então o "Contexto" delas só descreve o que se vê nos arquivos. O desenvolvedor deve completar os motivos que lembrar. As decisões tomadas durante a reescrita da documentação (21/10/2026) trazem o motivo dado pelo desenvolvedor.

---

## ADR-001: Projeto Power BI no formato PBIP, versionado com Git

- **Data:** 2025-10-24
- **Commit:** `8703e41`

**Contexto.** O repositório começou em 22/10/2025 com o painel em um arquivo `.pbix` (commit `cd6a9ab`). Dois dias depois, o commit `8703e41` trocou o `.pbix` pelo formato PBIP, em que o modelo e o relatório são arquivos de texto. Arquivos `.pbix` ainda apareceram e sumiram do repositório em outros commits, até o `0773ea2` (2026-04-23). Hoje não há nenhum `.pbix`.

**Decisão.** Manter o painel como projeto PBIP (pastas `.SemanticModel` e `.Report`) e versionar tudo com Git.

**Consequências.** Mudanças no modelo e no relatório aparecem como diferenças de texto no Git e podem ser conferidas por script. Não é possível abrir o projeto sem o Power BI Desktop em uma versão que leia PBIP (o README pede a 2.146 ou superior). Os arquivos `.pbi/cache.abf` e `.pbi/localSettings.json` ficam fora do histórico, pelo `.gitignore`.

## ADR-002: Esquema estrela com dois fatos e sete dimensões, em modo Import

- **Data:** 2025-10-24
- **Commit:** `8703e41` (as tabelas foram removidas no commit `63872c7` e recolocadas no `23c7839`, em 2026-02-02)

**Contexto.** O primeiro commit com o modelo semântico já traz as tabelas de vendas e de metas, as dimensões e as medidas, todas carregadas a partir de planilhas.

**Decisão.** Modelar em esquema estrela, com `fVendas` e `fMetas` como fatos e sete dimensões (`dCalendario`, `dClientes`, `dProdutos`, `dVendedores`, `dUnidades`, `dStatus` e `dPagamento`). Todos os relacionamentos são de muitos para um e filtram em uma só direção. Todas as tabelas usam o modo Import.

**Consequências.** O modelo é simples de ler e de documentar (ver [Modelo de dados](modelo-de-dados.md)). Os dados ficam dentro do arquivo do modelo e só mudam quando alguém atualiza no Power BI Desktop. `fVendas` e `fMetas` não se ligam diretamente: encontram-se por `dVendedores` e `dCalendario`.

## ADR-003: Dados em planilhas Excel na pasta `data/`, com caminhos em parâmetros

- **Data:** 2025-10-24 (parâmetros de caminho); 2026-10-21 (grupo "Parâmetros de dados" e pasta `data/` na raiz)
- **Commit:** `8703e41` (parâmetros), `c116cef` (grupo de parâmetros), `3578022` (pasta `data/` na raiz) e `2d2af2d` (valores dos parâmetros apontando para `data/`)

**Contexto.** Os dados do projeto são fictícios e ficam no próprio repositório. Quem clonar o projeto precisa apontar o modelo para a pasta de dados da sua cópia.

**Decisão.** Guardar os dados em planilhas Excel na pasta `data/`, na raiz do repositório, e ler cada pasta por um parâmetro do Power Query (`Caminho_Extracao`, `Caminho_Dimensoes` e `Caminho_Meta`), reunidos no grupo de consultas "Parâmetros de dados". A documentação traz o guia de como atualizar o valor dos parâmetros (ver [Fontes de dados](fontes-de-dados.md#como-atualizar-o-valor-dos-parametros)).

**Alternativa descartada.** Ler os dados em CSV pelo endereço "raw" do GitHub, porque o link "raw" de um `.xlsx` baixa o arquivo em vez de mostrá-lo. O desenvolvedor esclareceu em 21/10/2026 que o projeto **não usa CSV**: os dados continuam em Excel, junto com o projeto.

**Consequências.** Os valores dos parâmetros são caminhos absolutos, então cada pessoa que clonar o projeto precisa atualizá-los antes da primeira atualização dos dados. A consulta `fMetas` depende do nome `Meta 2018.xlsx` (ver [Fontes de dados](fontes-de-dados.md#transformacoes-no-power-query)).

## ADR-004: Valores só das vendas válidas (`Id Status = 1`)

- **Data:** 2025-10-24
- **Commit:** `8703e41`

**Contexto.** A planilha de vendas tem vendas com dois status, "Válidas" (`Id Status = 1`) e "Inválidas" (`Id Status = 2`).

**Decisão.** As medidas de valor (faturamento, custo, despesa, impostos e comissão) e de positivação filtram `dStatus[Id Status] = 1` dentro de `CALCULATE`. A quantidade de vendas (`11 Qtde Vendas`) é a exceção e conta vendas de qualquer status, o que o desenvolvedor confirmou ser intencional em 21/10/2026.

**Consequências.** O faturamento não inclui vendas inválidas. A quantidade de vendas e o faturamento não se referem ao mesmo conjunto de vendas (ver [Regras de negócio](regras-de-negocio.md#vendas-validas)).

## ADR-005: Calendário gerado no Power Query, marcado como tabela de datas, com `Datas com Venda`

- **Data:** 2025-10-24
- **Commit:** `8703e41`

**Contexto.** As comparações no tempo (ano anterior, mês anterior e acumulado no ano) precisam de uma dimensão de datas contínua.

**Decisão.** Gerar `dCalendario` dentro do Power Query (1.461 dias a partir de 01/01/2018, ou seja, até 31/12/2021), marcá-la como tabela de datas e criar a coluna calculada `Datas com Venda`, usada como filtro nas comparações no tempo. A data final fixa é intencional: o projeto não receberá dados depois de 31/12/2021.

**Consequências.** Não há arquivo de calendário para manter. Se algum dia entrarem vendas depois de 2021, o calendário precisa ser estendido na consulta. As medidas de tempo dependem da coluna `Datas com Venda` (ver [Regras de negócio](regras-de-negocio.md#comparacoes-no-tempo)).

## ADR-006: Nomes com prefixo, medidas numeradas e pastas de exibição

- **Data:** 2026-02-02
- **Commit:** `23c7839`

**Contexto.** As medidas tinham nomes sem numeração (por exemplo, `Faturamento`). A documentação da época, de 30/01/2026, descreve o sistema de numeração como parte da versão 2.0.

**Decisão.** Nomear tabelas pelo prefixo do papel (`f`, `d`, `_` e `z`) e as medidas com número e descrição (`01 Faturamento`), organizadas nas pastas de exibição `01.Principais`, `02. Temporais`, `03. Formatações` e `.Visuais SVG`. As faixas 80 a 89 (rankings) e 90 a 99 (testes) ficam reservadas, por decisão do desenvolvedor em 21/10/2026, embora nenhuma medida as use. **Atualização em 17/12/2026:** os painéis HTML das guias novas passaram a ocupar de 80 a 90; livres hoje, 91 a 99. Os detalhes estão no [Guia do desenvolvedor](guia-do-desenvolvedor.md#nomes).

**Consequências.** As medidas ficam fáceis de achar e de ordenar. Mas a renomeação não chegou aos visuais do relatório, que ficaram com 25 nomes antigos até 05/11/2026 (ver [Nomes antigos de medidas](medidas-dax/index.md#nomes-antigos-de-medidas-no-relatorio)), e 9 medidas ficaram sem pasta de exibição até a mesma data, quando foram para `04. Auxiliares` e `Tooltip Rosca`.

## ADR-007: Cartões e tabelas desenhados com medidas SVG e visual HTML

- **Data:** 2025-10-24 (cartões SVG) e 2025-10-27 (visual de conteúdo HTML)
- **Commit:** `f133257` (cartões SVG) e `e605e67` (visual HTML)

**Contexto.** Os cartões de resumo mostram a variação contra o ano anterior com seta e cor, e a guia Comercial tem uma tabela por cidade que alterna dois valores ao passar o mouse. Esses efeitos não existem nos visuais padrão.

**Decisão.** Desenhar esses elementos com medidas DAX que devolvem imagens SVG (`60` a `64`) e usar um visual personalizado de conteúdo HTML. O relatório também usa um visual personalizado de infográfico na guia Vendedores.

**Consequências.** O visual fica mais rico, mas depende de visuais personalizados (o relatório guarda ao menos um na pasta `CustomVisuals`) e de medidas longas, difíceis de ler (ver [Visuais SVG](medidas-dax/visuais-svg.md)). **Atualização em 17/12/2026:** as medidas SVG sem uso (`60` a `63`, `65` e `66`) saíram do modelo, e o único visual personalizado é o HTML Content (lite), registrado em `report.json` e baixado do AppSource; a pasta `CustomVisuals` não existe mais.

## ADR-008: Dicas de ferramenta com tabela auxiliar `zMetricas`

- **Data:** 2025-11-03
- **Commit:** `4ed3100`

**Contexto.** A rosca de faturamento por gerente da guia Comercial precisa mostrar, ao passar o mouse, a comparação entre o faturamento atual e o do ano anterior por vendedor.

**Decisão.** Criar a tabela auxiliar `zMetricas` (digitada no Power Query) e seis medidas que alternam o valor mostrado conforme a métrica selecionada, usadas na dica de ferramenta `TooltipRosca`. O desenvolvedor confirmou em 21/10/2026 que esse uso é intencional. O relatório tem ainda as dicas `TooltiposGrafico01` e `TooltiposTabela`.

**Consequências.** A tabela `zMetricas` não se liga a nenhuma outra e só serve a essa dica de ferramenta (ver [Dicas de ferramenta](guias-do-relatorio/dica-gerente-vendedores.md)).

## ADR-009: Manter as guias "antes" como histórico

- **Data:** 2025-11-11 (as guias "antes" aparecem no repositório); 2026-10-21 (decisão de mantê-las)
- **Commit:** `e0dd518` (guias) e `56b7cb6` (decisão registrada)
- **Situação:** encerrada em 17/12/2026. As quatro guias foram removidas do relatório durante o [rebrand de 2026](rebrand-2026.md), e a página delas saiu desta documentação. O histórico continua no Git. O texto abaixo é o registro da decisão original.

**Contexto.** O relatório guarda quatro guias com a versão anterior das guias de análise: "Comercial antes", "Analítico antes", "Mapa Calor antes" e "Vendedores antes". Elas ficam fora do navegador de páginas da Capa.

**Decisão.** Manter essas guias no relatório, de propósito, para que o desenvolvedor acompanhe a evolução do projeto. A documentação as trata como histórico.

**Consequências.** O relatório fica maior (72 dos 171 visuais estão nas guias "antes") e as guias anteriores usavam os nomes antigos de medidas (corrigidos em 05/11/2026) e dois marcadores inexistentes, também corrigidos em 05/11/2026 (ver [Guias do relatório](guias-do-relatorio/index.md#problemas-encontrados-nos-botoes)).

## ADR-010: Manter o relacionamento inativo por `Data Envio`

- **Data:** 2025-10-24 (relacionamento criado); 2026-10-21 (decisão de mantê-lo)
- **Commit:** `8703e41`

**Contexto.** `fVendas` tem duas colunas de data ligadas a `dCalendario`. Só `Data Pedido` pode ser o relacionamento ativo. Nenhuma medida usa `USERELATIONSHIP`.

**Decisão.** Manter o relacionamento por `Data Envio` como inativo, mesmo sem uso hoje. O desenvolvedor confirmou em 21/10/2026 que ele não deve ser removido.

**Consequências.** O modelo fica pronto para uma análise por data de envio, que exige uma medida com `USERELATIONSHIP` (ver o exemplo no [Guia do desenvolvedor](guia-do-desenvolvedor.md#relacionamento-inativo-e-userelationship)).

## ADR-011: Projeto de portfólio com dados fixos, sem RLS e sem atualização automática

- **Data:** 2026-10-21
- **Commit:** `56b7cb6`

**Contexto.** O Performance Comercial é um projeto de portfólio, com dados fictícios e sem usuários reais.

**Decisão.** Os dados cobrem 2018 a 2021 e não serão atualizados. Não haverá segurança por linha (RLS), nem atualização agendada, nem validação por uma área de negócio. O texto original dos requisitos pedia RLS, atualização automática e metas de desempenho; esses itens foram retirados do escopo (ver [Escopo](escopo.md)).

**Consequências.** O modelo não tem papéis (roles) e a atualização é manual. As regras de negócio descrevem o que o código faz, sem confirmação de uma área de negócio.

## ADR-012: Documentação com MkDocs Material, em um portal por projeto

- **Data:** 2026-04-23 (MkDocs); 2026-10-21 (estrutura de portal)
- **Commit:** `0773ea2` (MkDocs Material) e `08ea67e` (menu por pasta e estrutura de portal)

**Contexto.** A documentação em seis páginas numeradas, de 30/01/2026, tinha um menu central no `mkdocs.yml` e tinha divergências em relação ao modelo.

**Decisão.** Reescrever a documentação em 21/10/2026 no padrão do kit `documentacao-bi` (em `.agents/modelos/`, commit `6cf9c4c`): `docs/projetos/performance-comercial/`, menu por pasta (`.nav.yml`) com os blocos "Para quem usa", "Para quem mantém" e "Arquivo", pendências marcadas, e `mkdocs build --strict` como validação. A reescrita foi feita passo a passo e registrada no diário da migração.

**Consequências.** Toda página nova precisa entrar no menu, senão o build falha. O plugin de datas só funciona com os arquivos commitados. A publicação continua manual, por `mkdocs gh-deploy`, porque o arquivo `.github/workflows/docs.yml` está vazio.

## ADR-013: Organização das pastas do repositório

- **Data:** 2026-10-21
- **Commit:** `c116cef` (nome corrigido e projeto em `src/projeto-performance-comercial/`), `3578022` (dados em `data/`) e `2d2af2d` (projeto em `src/projeto/performance-comercial/`)

**Contexto.** O padrão do kit de documentação pede `src/<slug>/` para os arquivos do Power BI e `docs/projetos/<slug>/` para a documentação, com o mesmo nome. Os dados estavam em `src/data/` e o projeto em `src/projeto/` com o nome "Performace".

**Decisão.** Mover o projeto Power BI para `src/projeto/performance-comercial/`, corrigir o nome do projeto para "Performance Comercial" e mover os dados para `data/`, na raiz. O slug da documentação é `performance-comercial`.

**Consequências.** O caminho tem um nível a mais que o padrão do kit (`src/projeto/<slug>/` em vez de `src/<slug>/`). O repositório no GitHub foi renomeado para "Performance-Comercial" em 04/11/2026, e o endereço da documentação publicada passou a ser `https://ricardo-filgueiras.github.io/Performance-Comercial/` (o endereço antigo dá 404). A pasta local do desenvolvedor e os valores dos parâmetros de caminho ainda usam a grafia antiga, "Performace-Comercial".

## ADR-014: Design system e a regra "HTML para ler, nativo para interagir"

- **Data:** 2026-11-06
- **Commit:** `daca2da` (Fase 0 do [Rebrand do dashboard 2026](rebrand-2026.md))

**Contexto.** O [Rebrand do dashboard 2026](rebrand-2026.md), que redesenha a guia Comercial e depois as demais, tomou como inspiração um painel escuro com menu de ícone e nome, indicadores com barra de meta, ranking com barras e insights. As medidas HTML e SVG do projeto tinham cores e tamanhos escritos à mão, cada uma de um jeito, e o tema "Innovate" usava como primeira cor de série um azul quase igual ao fundo. A troca do cartão nativo pela faixa de indicadores em HTML mostrou também o limite de cada tipo de visual: o HTML controla o texto, mas não filtra nem navega.

**Decisão.** Adotar um [design system](design-system.md) com tokens de cor, tipografia e espaço, uma paleta de gráficos validada para daltonismo, uma grade 1280 × 720 e um tema do Power BI, em `src/projeto/performance-comercial/design-system/`. Componentes só de leitura (indicadores, ranking e insights) são feitos em medidas HTML. Tudo que exige clique (menu, filtros, gráficos com drill e dicas) usa visuais nativos. Os elementos decorativos ficam na imagem de fundo, desenhada sobre a grade.

**Consequências.** Cada guia redesenhada segue a mesma grade e os mesmos tokens. Os tokens ainda são repetidos dentro de cada medida HTML; mudar uma cor exige procurar o valor nas medidas da pasta `.Visuais SVG`. Aplicar o tema muda a aparência de todas as guias de uma vez, por isso fica para a fase de navegação. Insights precisam ser calculados por DAX, nunca escritos como texto fixo.

## ADR-015: Produto organizado em duas perspectivas, supervisor e vendedor

- **Data:** 2026-12-08
- **Commit:** `b991a3f` (reconstrução de 2026)

**Contexto.** O painel foi criado em 2024 como um conjunto de guias por tipo de análise (Comercial, Analítico, Mapa Calor e Vendedores), sem dizer para quem cada uma serve. O [escopo](escopo.md) listava quatro perfis de público que nunca foram validados. Como projeto de portfólio, o painel precisa mostrar usos reconhecíveis e completos. Os dados limitam as definições: cada vendedor vende nas 10 unidades, cada cliente comprou de 5 a 6 vendedores em média e todas as unidades vendem para MG, RJ e SP.

**Decisão.** Organizar o painel em duas perspectivas: o **supervisor** (um gerente, que vê só a sua equipe e procura padrões e hipóteses) e o **vendedor** (que vê os próprios números e a sua carteira). Cada guia pertence a uma perspectiva, conforme a [organização das guias](escopo.md#organizacao-das-guias), e o menu lateral mostra a Capa e as guias da perspectiva escolhida. A equipe vem de `dVendedores[Gerente]`; a carteira é o conjunto de clientes com venda válida do vendedor no período; a região de análise é a unidade; o mapa usa a cidade do cliente. A perspectiva, o gerente e o vendedor são escolhidos em seletores obrigatórios, sincronizados entre as guias da mesma perspectiva. As tabelas do modelo não mudam.

**Alternativas consideradas.** Menu único com todas as guias, descartado porque exigiria mudar a grade de seis botões e misturaria as perspectivas. Papéis de segurança por linha (RLS) demonstráveis com "Exibir como", descartados para manter a [ADR-011](#adr-011-projeto-de-portfolio-com-dados-fixos-sem-rls-e-sem-atualizacao-automatica). Carteira fixa de clientes, descartada porque exigiria remodelar os dados. Unidade no mapa, descartada porque a unidade não é um recorte geográfico.

**Consequências.** As guias atuais viram a base das novas: a Comercial vira Equipe, Analítico e Mapa Calor viram Explorar, a Vendedores vira Meu desempenho; Vendedores (ranking da equipe), Insights e Minha carteira são novas. O menu de seis itens decidido em 06/11/2026 no [Rebrand do dashboard 2026](rebrand-2026.md) é substituído pelo menu por perspectiva. "Análise geográfica em mapa" sai do *Fora do escopo*. A carteira se sobrepõe entre vendedores, então o total da equipe conta clientes distintos em vez de somar as carteiras. Sem RLS, a perspectiva é escolhida e não autenticada, e isso precisa estar dito na Capa.
## ADR-016: Tema claro neutro como padrão, com a cor reservada para o que pede atenção

- **Data:** 2026-12-08
- **Commit:** `c324014` (reconstrução de 2026)

**Contexto.** O design system da Fase 0 ([ADR-014](#adr-014-design-system-e-a-regra-html-para-ler-nativo-para-interagir)) usava um fundo azul-marinho. Num fundo saturado, toda cor compete com ele, e os gráficos de uma série só pintavam todas as barras de azul. O desenvolvedor trouxe referências de interfaces claras e "macias" e propôs um fundo neutro, para que a cor puxe o olhar só para o que importa.

**Decisão.** O tema padrão passa a ser claro: página cinza-clara (`#F3F4F6`), painéis brancos com sombra suave em três níveis de elevação e texto quase preto (`#111827`). A cor fica reservada para os dados em destaque, os estados e a perspectiva: nos gráficos de uma série só, as barras ficam cinza (`dado-neutro`) e só o maior valor ou o item escolhido recebe cor; os pontos de atenção ganham fundo na cor do estado. O acabamento é misto: **plano** nos painéis com dados (a melhor leitura), **vidro líquido** só na Capa e no menu lateral, e **suave** (neumorfismo leve, sempre com borda clara) nos botões e seletores. Como o visual HTML não desfoca o que está atrás dele, o vidro é desenhado na imagem de fundo, sobre brilhos coloridos. As cores de estado foram escurecidas para manter o contraste sobre o branco, e as cores 7 e 8 da paleta foram trocadas. Os dois temas ficam num só arquivo de tokens (`tokens.json`), que gera o CSS das medidas HTML e o tema do Power BI; o gerador confere o contraste de cada par de texto e valida o tema contra o esquema oficial da Microsoft.

**Alternativas consideradas.** Manter o tema escuro e só suavizá-lo, descartado porque o problema era o fundo competir com os dados. Neumorfismo e vidro como estilo geral, descartados porque baixam o contraste nos painéis com números; ficaram restritos às peças sem dados densos (Capa, menu, botões e seletores), depois de comparados lado a lado na maquete. Brilho neon, gradiente colorido e textura, descartados porque chamam atenção para o enfeite. Apagar o tema escuro, descartado: ele continua em `tokens.json` como alternativa e serve para comparar na maquete.

**Consequências.** Os fundos das guias são refeitos no tema claro, inclusive o da Comercial, aprovado no escuro. A paleta dos gráficos precisa de nova validação para daltonismo sobre o branco. As tabelas de tokens do [design system](design-system.md) descrevem o tema escuro da Fase 0; os valores em vigor estão em `tokens.json`.
