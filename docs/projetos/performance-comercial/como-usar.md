# Como usar o painel

Esta página descreve as jornadas de quem usa o painel: em que momento da rotina, para tomar qual decisão e por quais guias passar.

O painel tem duas perspectivas de uso, o **supervisor** e o **vendedor** (ver [Escopo](escopo.md#perspectivas-de-uso)), e uma **visão geral**, com todas as equipes e unidades juntas.

!!! info "Jornadas deduzidas dos visuais"
    O Performance Comercial é um projeto de portfólio, sem usuários reais e sem área de negócio para validar. As jornadas abaixo foram **deduzidas dos visuais das guias e do [escopo](escopo.md)** e não foram testadas com usuários. O "Quando" de cada uma é um cenário possível, não uma rotina observada.

## Antes de começar

- **Abrir o relatório:** use o [painel publicado, versão 2026](readme.md#links) ou abra o arquivo `.pbip` no Power BI Desktop (ver [Como atualizar o valor dos parâmetros](fontes-de-dados.md#como-atualizar-o-valor-dos-parametros)).
- **Navegar:** comece pela [Capa](guias-do-relatorio/capa.md). O cartão **Supervisor** e o cartão **Vendedor** abrem as guias de cada perspectiva, e "Abrir Comercial" abre a visão geral. Dentro das guias, use o menu lateral. Para trocar de perspectiva, volte à Capa.
- **Filtrar:** os filtros ficam no cabeçalho. A escolha vale para todas as guias da mesma perspectiva e não muda as outras.

    | Onde | Filtros |
    |---|---|
    | Supervisor | Gerente e ano |
    | Vendedor | Vendedor e ano |
    | Visão geral | Mês, ano e unidade |

- **Período dos dados:** vendas de janeiro de 2018 a abril de 2021. Na visão geral, escolha um ano antes de ler os números; sem ele, os cartões pedem a escolha em vez de comparar com o ano anterior.

## Perspectiva Supervisor

### Conferir a situação da equipe

- **Quem:** supervisor (gerente de equipe).
- **Quando:** ao fechar um mês ou um ano.
- **Decisão:** se a equipe está bem e em que unidade agir.

1. Na Capa, clique em **Equipe** e escolha o **gerente** e o **ano** na guia [Equipe](guias-do-relatorio/equipe.md).
2. Olhe os indicadores: faturamento, meta, resultado, margem e clientes atendidos, contra o ano anterior.
3. Veja na evolução em que meses a equipe ficou acima ou abaixo da meta.
4. Clique numa **unidade** para ver a página só com ela.
5. Leia os **pontos de atenção**.

### Acompanhar a meta dos vendedores

- **Quem:** supervisor.
- **Quando:** durante o mês, para ver quem está perto da meta.
- **Decisão:** com quem conversar e onde agir.

1. Abra a guia [Vendedores da equipe](guias-do-relatorio/vendedores-da-equipe.md).
2. Na tabela, clique no título de uma coluna para ordenar por ela: meta, margem ou carteira, por exemplo.
3. Em **Meta por mês**, veja quem bateu a meta em cada mês. A cor segue [as regras de metas](regras-de-negocio.md#metas).
4. Clique num **vendedor** para ver os meses dele no gráfico.

### Descobrir o que explica uma variação

- **Quem:** supervisor.
- **Quando:** quando o faturamento subiu ou caiu e não está claro por quê.
- **Decisão:** onde investigar: produto, cidade, unidade ou época do ano.

1. Abra a guia [Explorar](guias-do-relatorio/explorar.md).
2. Na faixa do topo, veja o produto, a cidade, a unidade e o mês que mais pesaram.
3. Na árvore, clique nos itens para descer de categoria a subcategoria e cidade. O **+** abre outros níveis.
4. No mapa, veja quais cidades foram melhor ou pior que a equipe.
5. No calendário, veja em que meses e dias da semana a equipe vende mais.

### Escolher o que merece atenção agora

- **Quem:** supervisor.
- **Quando:** antes de uma reunião com a equipe.
- **Decisão:** que assuntos levar e que clientes retomar.

1. Abra a guia [Insights](guias-do-relatorio/insights.md).
2. Leia o resumo e compare **Para investigar** com **Pontos fortes**.
3. Na lista de clientes que deixaram de comprar, clique num cliente para ver em que meses ele comprava.

## Perspectiva Vendedor

### Conferir o próprio desempenho

- **Quem:** vendedor.
- **Quando:** durante o mês, para saber quanto falta para a meta.
- **Decisão:** onde concentrar as próximas vendas.

1. Na Capa, clique em **Meu desempenho** e escolha o **seu nome** e o **ano** na guia [Meu desempenho](guias-do-relatorio/meu-desempenho.md).
2. Olhe faturamento, meta, resultado, margem e comissão, contra o ano anterior.
3. Veja a sua **posição na equipe** e a distância da média.
4. Clique num **mês** de um dos gráficos para ver os outros painéis só com ele.

### Decidir quem visitar

- **Quem:** vendedor.
- **Quando:** ao planejar as visitas da semana.
- **Decisão:** que clientes retomar e quais acompanhar de perto.

1. Abra a guia [Minha carteira](guias-do-relatorio/minha-carteira.md).
2. Em **Para visitar**, veja os inativos que mais compravam, com a cidade e a última compra.
3. Em **Clientes novos**, veja quem começou a comprar há pouco.
4. Em **Meus clientes**, ordene a tabela para achar os maiores.

## Visão geral

### Conferir o resultado da empresa

- **Quem:** quem precisa dos números de todas as equipes juntas.
- **Quando:** ao fechar um mês ou um ano.
- **Decisão:** se o período foi bom e se o resultado se sustenta contra o ano anterior.

1. Na Capa, clique em **Abrir Comercial**. A guia é a [Comercial](guias-do-relatorio/comercial.md).
2. Escolha o **ano** e, se quiser, o mês e a unidade.
3. Olhe os cartões de **faturamento, resultado e margem**.
4. No gráfico **Evolução Faturamento**, passe o mouse sobre um ponto para ver o mês, o faturamento, a meta e a porcentagem da meta.
5. Para entender de onde veio o faturamento, olhe a rosca por gerente, as barras por produto e a tabela de cidades.

### Detalhar os números

O menu lateral da Comercial leva às outras três guias da visão geral:

- [Vendedores](guias-do-relatorio/vendedores.md): todos os vendedores somados, com a meta e os valores por dia. Para ver uma pessoa, use [Meu desempenho](guias-do-relatorio/meu-desempenho.md).
- [Analítico](guias-do-relatorio/analitico.md): matriz por cidade, estado, subcategoria e unidade, para achar a causa de uma variação.
- [Mapa Calor](guias-do-relatorio/mapa-calor.md): em que meses e dias da semana as vendas acontecem, e o ano atual contra o anterior.

## Cuidados ao ler os números

- Os valores consideram só as **vendas válidas**. A **quantidade de vendas**, na guia Analítico, conta vendas válidas e inválidas, então não se refere ao mesmo conjunto que o faturamento (ver [Vendas válidas](regras-de-negocio.md#vendas-validas)).
- A **diferença para a meta**, na guia Vendedores, é sempre positiva. Ela **não diz** se o faturamento ficou acima ou abaixo. Use a porcentagem da meta e a cor do anel.
- A **meta** existe só por vendedor e mês. Com filtro de unidade, ela não aparece.
- As **carteiras se sobrepõem**: o mesmo cliente compra de vários vendedores. Por isso a soma dos clientes de cada vendedor é maior que o total de clientes da equipe.
- Os dados são fictícios. As vendas vão só até 30/04/2021, então 2021 é um ano parcial: as comparações com o ano anterior e com a meta usam só os mesmos meses (janeiro a abril).
- A perspectiva é **escolhida, não autenticada**: não há login nem segurança por linha.
