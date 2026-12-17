# Como usar o painel

Esta página descreve as jornadas de quem usa o painel: em que momento da rotina, para tomar qual decisão e por quais guias passar.

O painel tem duas perspectivas de uso, o **supervisor** e o **vendedor** (ver [Escopo](escopo.md#perspectivas-de-uso)). As jornadas das guias atuais estão agrupadas por perspectiva. As [jornadas planejadas](#jornadas-planejadas), no fim da página, descrevem o caminho pelas guias da reconstrução de 2026, que ainda não existem no relatório.

!!! info "Jornadas deduzidas dos visuais"
    O Performance Comercial é um projeto de portfólio, sem usuários reais e sem área de negócio para validar. As jornadas abaixo foram **deduzidas dos visuais das guias e do [escopo](escopo.md)** e não foram testadas com usuários. O "Quando" de cada uma é um cenário possível, não uma rotina observada.

## Antes de começar

- **Abrir o relatório:** use o [painel publicado](readme.md#links) ou abra o arquivo `.pbip` no Power BI Desktop (ver [Como atualizar o valor dos parâmetros](fontes-de-dados.md#como-atualizar-o-valor-dos-parametros)).
- **Navegar:** comece pela [Capa](guias-do-relatorio/capa.md). A navegação está sendo refeita: hoje só parte dos botões leva a outra guia (ver [Navegação em transição](guias-do-relatorio/index.md#navegacao-em-transicao)).
- **Filtrar:** as guias de análise têm filtros por unidade, ano, mês, vendedor e forma de pagamento. Os filtros valem para os visuais da guia. O painel deles está oculto até a navegação ser refeita.
- **Período dos dados:** vendas de janeiro de 2018 a abril de 2021. Escolha o ano antes de ler os números; sem um ano escolhido, os cartões pedem a escolha em vez de comparar com o ano anterior.

## Perspectiva Supervisor

### Conferir o resultado do período

- **Quem:** supervisor (gerente de equipe).
- **Quando:** ao fechar um mês ou um ano.
- **Decisão:** se o período foi bom e se o resultado se sustenta contra o ano anterior.

1. Abra a guia [Comercial](guias-do-relatorio/comercial.md).
2. Filtre por **ano** e **mês** (e por unidade, se quiser).
3. Olhe os cartões de **faturamento, resultado e margem**. Cada um mostra a variação contra o ano anterior, com seta e cor.
4. Olhe o gráfico **Evolução Faturamento**. Passe o mouse sobre um ponto para ver o mês, o faturamento, a meta e a porcentagem da meta.
5. Para entender de onde veio o faturamento, olhe a rosca por gerente e as barras por categoria, produto e subcategoria.

### Acompanhar a meta de um vendedor

- **Quem:** supervisor.
- **Quando:** durante o mês, para ver quem está perto da meta.
- **Decisão:** com quem conversar e onde agir.

1. Abra a guia [Vendedores](guias-do-relatorio/vendedores.md).
2. Escolha o **vendedor** no filtro, e o ano e o mês.
3. Veja os cartões de **comissão, faturamento, margem e resultado**.
4. Veja a **meta** e a diferença para a meta, e o visual com a porcentagem da meta. A cor indica a situação: verde a partir de 60% da meta, vermelho abaixo de 10% e cinza no meio.
5. Olhe os gráficos por dia para ver em que dias o vendedor vendeu e comissionou mais.

!!! warning "Diferença para a meta"
    O valor da diferença para a meta é sempre positivo, porque usa valor absoluto. Ele **não diz** se o faturamento está acima ou abaixo da meta. Use a porcentagem da meta e a cor para saber a situação (ver [Metas](regras-de-negocio.md#metas)).

### Ver quais cidades e produtos vendem mais

- **Quem:** supervisor.
- **Quando:** ao planejar visitas ou campanhas.
- **Decisão:** onde concentrar esforço.

1. Abra a guia [Comercial](guias-do-relatorio/comercial.md).
2. Na área das cidades, leia a tabela personalizada. Ela alterna, ao passar o mouse, entre o faturamento e a variação da margem.
3. Passe o mouse sobre uma cidade ou um produto para ver, na dica de ferramenta, os vendedores com faturamento, margem e porcentagem da meta.
4. Nas barras por produto, compare categorias, produtos e subcategorias.

### Descobrir quando as vendas acontecem

- **Quem:** supervisor.
- **Quando:** ao dimensionar a equipe ou planejar promoções.
- **Decisão:** em que meses e dias da semana reforçar a equipe.

1. Abra a guia [Mapa Calor](guias-do-relatorio/mapa-calor.md).
2. Escolha o ano.
3. Leia a **matriz** de mês por dia da semana e compare o faturamento entre os meses e entre os dias da semana.
4. Compare o ano atual com o ano anterior nos gráficos de linha, mês a mês e acumulado no ano.

### Detalhar os números

- **Quem:** supervisor.
- **Quando:** quando um número chamou atenção em outra guia.
- **Decisão:** onde está a causa de uma variação.

1. Abra a guia [Analítico](guias-do-relatorio/analitico.md).
2. Aplique os filtros (ano, mês, unidade, vendedor, forma de pagamento).
3. Na **matriz**, abra os níveis (cidade, estado, subcategoria, unidade) e leia abatimento, faturamento, margem, positivação de clientes e de produtos, quantidade de vendas e resultado.

A guia [Equipe](guias-do-relatorio/equipe.md) já mostra a situação da equipe do gerente e os pontos de atenção: entre pela Capa, no cartão Supervisor. A guia [Vendedores da equipe](guias-do-relatorio/vendedores-da-equipe.md) compara os vendedores e mostra quem bateu a meta em cada mês. A guia [Explorar](guias-do-relatorio/explorar.md) mostra o que explica a variação do faturamento.

## Perspectiva Vendedor

### Conferir o próprio desempenho

- **Quem:** vendedor.
- **Quando:** durante o mês, para saber quanto falta para a meta.
- **Decisão:** onde concentrar as próximas vendas.

1. Abra a guia [Vendedores](guias-do-relatorio/vendedores.md).
2. Escolha o **seu nome** no filtro de vendedor, e o ano e o mês.
3. Veja os cartões de **comissão, faturamento, margem e resultado** e a **meta**, como na jornada [Acompanhar a meta de um vendedor](#acompanhar-a-meta-de-um-vendedor).
4. Nos gráficos por dia, veja em que dias vendeu e comissionou mais e quantos clientes atendeu (positivação).

A guia [Meu desempenho](guias-do-relatorio/meu-desempenho.md) já mostra a comparação com a equipe e o resumo da carteira: entre pela Capa, no cartão Vendedor. A guia [Minha carteira](guias-do-relatorio/minha-carteira.md) mostra os clientes novos, os que pararam de comprar e os maiores.

## Cuidados ao ler os números

- Os valores consideram só as **vendas válidas**. A **quantidade de vendas** conta vendas válidas e inválidas, então não se refere ao mesmo conjunto que o faturamento (ver [Vendas válidas](regras-de-negocio.md#vendas-validas)).
- As margens são **razões** em porcentagem. A variação da margem contra o ano anterior é relativa, e não a diferença em pontos percentuais.
- Os dados são fictícios. As vendas vão só até 30/04/2021, então 2021 é um ano parcial: as comparações com o ano anterior e com a meta usam só os mesmos meses (janeiro a abril).


## Jornadas planejadas

Caminho previsto nas guias da reconstrução de 2026 (ver [Organização das guias](escopo.md#organizacao-das-guias)). Ainda não implementado.

### Supervisor: da situação da equipe à hipótese

1. Na **Capa**, escolha **Supervisor** e o seu nome no seletor de gerente. As guias seguintes mostram só a sua equipe.
2. Em **Equipe**, veja se a equipe está acima ou abaixo do ano anterior e da meta, e em que unidade.
3. Em **Vendedores**, veja quem puxa o resultado para cima ou para baixo e quem tem a maior carteira.
4. Em **Explorar**, abra a variação por produto, cidade, unidade e época do ano até encontrar um padrão. O mapa mostra onde estão os clientes.
5. Em **Insights**, confira os pontos de atenção calculados e compare com as suas hipóteses.

### Vendedor: dos meus números à minha carteira

1. Na **Capa**, escolha **Vendedor** e o seu nome no seletor de vendedor.
2. Em **Meu desempenho**, veja faturamento, comissão, resultado, margem e meta, e a sua posição em relação à média da equipe.
3. Em **Minha carteira**, veja quantos clientes atendeu no período, quais são novos, quais pararam de comprar e quais são os maiores.
