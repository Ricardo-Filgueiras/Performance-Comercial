# Escopo

O conteúdo desta página vem dos requisitos levantados com o desenvolvedor, conferidos contra os nomes das guias e medidas, o código DAX e M e as planilhas de `data/`. O que não dá para confirmar está marcado como pendência.

!!! info "Projeto de portfólio"
    O Performance Comercial é um projeto de **portfólio**, com dados fictícios e sem usuários reais. O escopo abaixo descreve o cenário para o qual o painel foi desenhado e serve para demonstrar o trabalho de modelagem, DAX e visualização.

## O que o painel resolve

Permite acompanhar o desempenho comercial de uma empresa de vendas (faturamento, margem, resultado, comissão e metas) em um único relatório interativo, por período, produto, cliente, cidade, unidade e vendedor, no lugar de consultas manuais a planilhas.

## Objetivo

O painel foi criado em 2024 como um conjunto de guias por tipo de análise. A reconstrução de 2026 modernizou o projeto em duas frentes:

- **Produto:** o painel passou a ser organizado por **quem usa**, em duas perspectivas, o supervisor e o vendedor (ver [ADR-015](decisoes-tecnicas.md#adr-015-produto-organizado-em-duas-perspectivas-supervisor-e-vendedor)). Cada uma responde às suas próprias perguntas, com as suas guias.
- **Visual:** o [Rebrand do dashboard 2026](rebrand-2026.md) aplica o [design system](design-system.md), com componentes em HTML, CSS e SVG e recursos recentes do Power BI.

Não há objetivo mensurável definido. Os indicadores de sucesso do texto anterior (tempo de resposta, engajamento dos usuários e opinião dos gestores) não se aplicam a um projeto sem usuários reais.

!!! pendente "A confirmar"
    Definir uma meta de tempo de resposta do relatório. O texto anterior falava em menos de 5 segundos, mas isso nunca foi medido.

## Perspectivas de uso

O painel tem duas perspectivas. Como não há usuários reais nem segurança por linha (RLS, ver [ADR-011](decisoes-tecnicas.md#adr-011-projeto-de-portfolio-com-dados-fixos-sem-rls-e-sem-atualizacao-automatica)), **a perspectiva é escolhida, não autenticada**: na Capa, quem abre o painel escolhe ser supervisor ou vendedor e, em seguida, escolhe o gerente ou o vendedor num seletor. O seletor tem sempre um nome escolhido, então as guias das perspectivas nunca mostram os números da empresa inteira. Para isso existe a visão geral.

### Supervisor

O gerente de uma equipe. Vê **só a sua equipe**, por unidade, carteira e vendedor, procura padrões e levanta as primeiras hipóteses por conta própria.

| Pergunta | Onde responder |
|---|---|
| Como está a minha equipe: faturamento, resultado, margem e meta, contra o ano anterior? | Equipe |
| Como a equipe vai em cada unidade? | Equipe |
| Quais vendedores estão acima e abaixo da meta? Quem tem a maior carteira? | Vendedores da equipe |
| Onde e quando a equipe vende? Que padrão explica uma variação? | Explorar |
| O que merece atenção agora? | Insights |

### Vendedor

Um vendedor. Vê **os próprios números**, o desempenho e a sua carteira de clientes.

| Pergunta | Onde responder |
|---|---|
| Como estou: faturamento, comissão, resultado, margem e meta? | Meu desempenho |
| Como estou em relação à média da equipe e em que posição? | Meu desempenho |
| Quantos clientes atendi, quais são novos e quais pararam de comprar? | Minha carteira |
| Quais são os meus maiores clientes? | Minha carteira |

## Conceitos

Definidos sobre o modelo atual, sem tabelas novas. Os números foram conferidos nas planilhas de `data/` em 08/12/2026.

| Conceito | Definição | O que os dados mostram |
|---|---|---|
| **Equipe** | Os vendedores com `dVendedores[Gerente]` igual ao nome do gerente | 3 gerentes: Marta e Zagallo com 4 vendedores cada, Guardiola com 3 |
| **Carteira** | Os clientes com pelo menos uma venda válida do vendedor no período filtrado. Não existe carteira fixa | Cada um dos 872 clientes comprou, em média, de 5 a 6 vendedores; só 34 compraram de um único vendedor. As carteiras se sobrepõem, por isso o total da equipe conta cada cliente uma vez só, em vez de somar as carteiras |
| **Região** | A unidade (`dUnidades[Unidade]`): Matriz e Filiais 1 a 9 | É um recorte da organização, não da geografia: os 11 vendedores vendem nas 10 unidades, e todas as unidades vendem para clientes de MG, RJ e SP |
| **Geografia** | A cidade e o estado **do cliente** (`dClientes`) | 22 cidades em 3 estados (MG, RJ e SP). É a base do mapa |

## Organização das guias

Todas as guias abaixo estão prontas desde 17/12/2026. A construção seguiu as fases do [Rebrand do dashboard 2026](rebrand-2026.md).

| Guia | Perspectiva | O que mostra | Página |
|---|---|---|---|
| Capa | — | Escolha da perspectiva | [Capa](guias-do-relatorio/capa.md) |
| Equipe | Supervisor | Indicadores da equipe contra o ano anterior e a meta, evolução e desempenho por unidade | [Equipe](guias-do-relatorio/equipe.md) |
| Vendedores da equipe | Supervisor | Ranking dos vendedores da equipe por faturamento, margem, porcentagem da meta e tamanho da carteira | [Vendedores da equipe](guias-do-relatorio/vendedores-da-equipe.md) |
| Explorar | Supervisor | Exploração livre por árvore de decomposição, sazonalidade, e mapa e tabela por cidade do cliente | [Explorar](guias-do-relatorio/explorar.md) |
| Insights | Supervisor | Pontos de atenção calculados por DAX, e os clientes que deixaram de comprar | [Insights](guias-do-relatorio/insights.md) |
| Meu desempenho | Vendedor | Indicadores, meta, evolução e a posição na equipe | [Meu desempenho](guias-do-relatorio/meu-desempenho.md) |
| Minha carteira | Vendedor | Tamanho da carteira, clientes novos, clientes que pararam de comprar e ranking dos clientes | [Minha carteira](guias-do-relatorio/minha-carteira.md) |
| Comercial, Vendedores, Analítico e Mapa Calor | Visão geral | Todas as equipes e unidades juntas: indicadores, metas, matriz detalhada e sazonalidade | [Guias do relatório](guias-do-relatorio/index.md) |

O menu lateral mostra a Capa e as guias da mesma perspectiva: cinco itens para o supervisor, três para o vendedor e cinco na visão geral. As dicas de ferramenta ficam fora do menu. Os caminhos de uso estão em [Como usar](como-usar.md).

## Dentro do escopo

- **Indicadores** (ver [regras de negócio](regras-de-negocio.md) e [medidas DAX](medidas-dax/index.md)): faturamento, custo, despesa, impostos, comissão, lucro bruto, margem bruta, resultado, margem, quantidade de vendas, positivação de clientes e de produtos, meta, porcentagem da meta e diferença para a meta.
- **Indicadores das perspectivas:** tamanho da carteira, clientes novos, clientes que pararam de comprar, posição no ranking da equipe e média da equipe.
- **Comparações no tempo:** ano anterior (YoY), mês anterior (MoM) e acumulado no ano, aplicadas a faturamento, margem, resultado e comissão. O acumulado existe só para o faturamento.
- **Dimensões de análise:** tempo (ano, semestre, trimestre, mês e dia), produto (categoria, subcategoria e produto), cliente (cliente, cidade e estado), vendedor (vendedor e gerente), unidade e forma de pagamento.
- **Relatório** (ver [guias do relatório](guias-do-relatorio/index.md)): 14 guias. São a Capa, quatro do supervisor, duas do vendedor, quatro da visão geral e três dicas de ferramenta.
- **Interatividade:** filtros no cabeçalho (gerente e ano, vendedor e ano, ou mês, ano e unidade, conforme a guia), botões de navegação na Capa e no menu lateral, clique nos gráficos e tabelas nativos para filtrar, dicas de ferramenta e painéis em HTML e SVG.
- **Dados** (ver [fontes de dados](fontes-de-dados.md)): planilhas Excel guardadas junto com o projeto, em `data/`, com vendas de janeiro de 2018 a abril de 2021 e metas até dezembro de 2021, em modo Import, com os caminhos em três parâmetros do Power Query.
- **Modelo** (ver [modelo de dados](modelo-de-dados.md)): esquema estrela com duas tabelas fato (`fVendas` e `fMetas`) e sete dimensões. A reconstrução não mudou as tabelas; as perspectivas usam medidas novas.

### Planejado, ainda não implementado

- Ticket médio (faturamento por venda).
- Mix de produtos (curva ABC), produtividade por vendedor e projeção de meta.

Não há data prevista para essas análises.

## Fora do escopo

- **Controle de acesso por usuário (RLS).** O modelo não tem papéis. A perspectiva é escolhida num seletor.
- **Carteira fixa de clientes.** A carteira é deduzida das vendas.
- **Mudança nas tabelas do modelo.** O modelo está concluído; a reconstrução só acrescentou medidas.
- **Previsão de vendas, análise RFM e análise de perda de clientes (churn)** com modelo estatístico. A guia Minha carteira só conta os clientes que pararam de comprar.
- **Atualização automática dos dados.** Os dados são fixos e não haverá valores depois de 31/12/2021.
- **Validação por uma área de negócio.** Não existe área de negócio por trás do projeto.
- **Sistema de origem ou pipeline de dados.** O modelo lê as planilhas direto.
