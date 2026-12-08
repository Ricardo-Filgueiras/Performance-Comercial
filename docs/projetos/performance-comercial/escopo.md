# Escopo

O conteúdo desta página vem dos requisitos levantados com o desenvolvedor, conferidos contra os nomes das guias e medidas, o código DAX e M e as planilhas de `data/`. O que não dá para confirmar está marcado como pendência.

!!! info "Projeto de portfólio"
    O Performance Comercial é um projeto de **portfólio**, com dados fictícios e sem usuários reais. O escopo abaixo descreve o cenário para o qual o painel foi desenhado e serve para demonstrar o trabalho de modelagem, DAX e visualização.

## O que o painel resolve

Permite acompanhar o desempenho comercial de uma empresa de vendas (faturamento, margem, resultado, comissão e metas) em um único relatório interativo, por período, produto, cliente, cidade, unidade e vendedor, no lugar de consultas manuais a planilhas.

## Objetivo

O painel foi criado em 2024 como um conjunto de guias por tipo de análise. A reconstrução de 2026 moderniza o projeto em duas frentes:

- **Produto:** o painel passa a ser organizado por **quem usa**, em duas perspectivas, o supervisor e o vendedor (ver [ADR-015](decisoes-tecnicas.md#adr-015-produto-organizado-em-duas-perspectivas-supervisor-e-vendedor)). Cada uma responde às suas próprias perguntas, com as suas guias.
- **Visual:** o [Rebrand do dashboard 2026](rebrand-2026.md) aplica o [design system](design-system.md), com componentes em HTML, CSS e SVG e recursos recentes do Power BI.

Não há objetivo mensurável definido. Os indicadores de sucesso do texto anterior (tempo de resposta, engajamento dos usuários e opinião dos gestores) não se aplicam a um projeto sem usuários reais.

!!! pendente "A confirmar"
    Definir uma meta de tempo de resposta do relatório. O texto anterior falava em menos de 5 segundos, mas isso nunca foi medido.

## Perspectivas de uso

O painel tem duas perspectivas. Como não há usuários reais nem segurança por linha (RLS, ver [ADR-011](decisoes-tecnicas.md#adr-011-projeto-de-portfolio-com-dados-fixos-sem-rls-e-sem-atualizacao-automatica)), **a perspectiva é escolhida, não autenticada**: na Capa, quem abre o painel escolhe ser supervisor ou vendedor e, em seguida, escolhe o gerente ou o vendedor num seletor. Sem essa escolha, as guias pedem que ela seja feita, em vez de mostrar os números da empresa inteira.

### Supervisor

O gerente de uma equipe. Vê **só a sua equipe**, por unidade, carteira e vendedor, procura padrões e levanta as primeiras hipóteses por conta própria.

| Pergunta | Onde responder |
|---|---|
| Como está a minha equipe: faturamento, resultado, margem e meta, contra o ano anterior? | Equipe |
| Como a equipe vai em cada unidade? | Equipe |
| Quais vendedores estão acima e abaixo da meta? Quem tem a maior carteira? | Vendedores |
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
| **Geografia** | A cidade e o estado **do cliente** (`dClientes`) | 23 cidades em 3 estados (MG, RJ e SP). É a base do mapa |

## Organização das guias

As guias abaixo são o alvo da reconstrução. A coluna "Hoje" diz de qual guia atual cada uma vem. A construção segue as fases do [Rebrand do dashboard 2026](rebrand-2026.md).

| Guia | Perspectiva | O que mostra | Hoje |
|---|---|---|---|
| Capa | — | Escolha da perspectiva | [Capa](guias-do-relatorio/capa.md), redesenhada |
| Equipe | Supervisor | Indicadores da equipe contra o ano anterior e a meta, evolução e desempenho por unidade | [Comercial](guias-do-relatorio/comercial.md), filtrada pelo gerente |
| Vendedores | Supervisor | Ranking dos vendedores da equipe por faturamento, margem, porcentagem da meta e tamanho da carteira | Nova |
| Explorar | Supervisor | Exploração livre (árvore de decomposição ou dispersão), sazonalidade, detalhamento e mapa por cidade do cliente | [Analítico](guias-do-relatorio/analitico.md) e [Mapa Calor](guias-do-relatorio/mapa-calor.md) |
| Insights | Supervisor | Pontos de atenção calculados por DAX, como o vendedor com a maior queda ou a unidade com a menor margem | Nova |
| Meu desempenho | Vendedor | Indicadores, meta, evolução e a posição na equipe | [Vendedores](guias-do-relatorio/vendedores.md) |
| Minha carteira | Vendedor | Tamanho da carteira, clientes novos, clientes que pararam de comprar e ranking dos clientes | Nova |

O menu lateral mostra a Capa e as guias da perspectiva escolhida: cinco itens para o supervisor e três para o vendedor. As guias "antes" e as dicas de ferramenta continuam no relatório, fora do menu (ver [ADR-009](decisoes-tecnicas.md#adr-009-manter-as-guias-antes-como-historico)).

Até a reconstrução terminar, o relatório publicado continua com as guias atuais, descritas em [Guias do relatório](guias-do-relatorio/index.md) e em [Como usar](como-usar.md).

## Dentro do escopo

- **Indicadores** (ver [regras de negócio](regras-de-negocio.md) e [medidas DAX](medidas-dax/index.md)): faturamento, custo, despesa, impostos, comissão, lucro bruto, margem bruta, resultado, margem, quantidade de vendas, positivação de clientes e de produtos, meta, porcentagem da meta e diferença para a meta.
- **Indicadores planejados para as perspectivas:** tamanho da carteira, clientes novos, clientes que pararam de comprar, posição no ranking da equipe e média da equipe.
- **Comparações no tempo:** ano anterior (YoY), mês anterior (MoM) e acumulado no ano, aplicadas a faturamento, margem, resultado e comissão. O acumulado existe só para o faturamento.
- **Dimensões de análise:** tempo (ano, semestre, trimestre, mês e dia), produto (categoria, subcategoria e produto), cliente (cliente, cidade e estado), vendedor (vendedor e gerente), unidade e forma de pagamento.
- **Relatório atual** (ver [guias do relatório](guias-do-relatorio/index.md)): Capa, Comercial, Analítico, Mapa Calor, Vendedores e três dicas de ferramenta.
- **Interatividade:** filtros por unidade, ano, mês, vendedor e forma de pagamento, botões de navegação em menu recolhível, dicas de ferramenta e visuais personalizados (cartões e tabelas em SVG e HTML).
- **Dados** (ver [fontes de dados](fontes-de-dados.md)): planilhas Excel guardadas junto com o projeto, em `data/`, com vendas de janeiro de 2018 a abril de 2021 e metas até dezembro de 2021, em modo Import, com os caminhos em três parâmetros do Power Query.
- **Modelo** (ver [modelo de dados](modelo-de-dados.md)): esquema estrela com duas tabelas fato (`fVendas` e `fMetas`) e sete dimensões. A reconstrução não muda as tabelas; as perspectivas usam medidas novas.

### Planejado, ainda não implementado

- As guias novas e redesenhadas da [organização das guias](#organizacao-das-guias).
- Mapa por cidade do cliente, na guia Explorar.
- Ticket médio (faturamento por venda).
- Mix de produtos (curva ABC), produtividade por vendedor e projeção de meta.

Não há data prevista para essas análises.

## Fora do escopo

- **Controle de acesso por usuário (RLS).** O modelo não tem papéis. A perspectiva é escolhida num seletor.
- **Carteira fixa de clientes.** A carteira é deduzida das vendas.
- **Mudança nas tabelas do modelo.** O modelo está concluído; a reconstrução acrescenta medidas.
- **Previsão de vendas, análise RFM e análise de perda de clientes (churn)** com modelo estatístico. A guia Minha carteira só conta os clientes que pararam de comprar.
- **Atualização automática dos dados.** Os dados são fixos e não haverá valores depois de 31/12/2021.
- **Validação por uma área de negócio.** Não existe área de negócio por trás do projeto.
- **Sistema de origem ou pipeline de dados.** O modelo lê as planilhas direto.
