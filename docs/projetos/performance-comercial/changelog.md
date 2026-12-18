# Changelog

Mudanças relevantes do painel e da documentação deste projeto. Mudanças do portal inteiro estão no [changelog do portal](../../changelog.md).

O formato segue o [Keep a Changelog](https://keepachangelog.com/pt-BR/1.1.0/). O changelog registra **o que mudou**; toda entrada cita pelo nome as medidas afetadas. Cada versão recebe uma tag `performance-comercial/vX.Y.Z`.

## [Não publicado]

### Adicionado

- [Sobre esta documentação](readme.md#links) (18/12/2026): link do painel publicado na versão 2026 (3.0.0). O link da versão anterior (2.1.0) continua na página.
- Imagens do painel (18/12/2026): a Capa, a guia Equipe e a guia Meu desempenho, em `docs/imagens/`, no [Sobre esta documentação](readme.md) e no `README.md` do repositório.

### Corrigido

- [Visuais SVG](medidas-dax/visuais-svg.md) (18/12/2026): saíram as seções das medidas `60` a `63`, `65` e `66`, removidas do modelo em 17/12/2026, e a descrição da `68 HTML Anel Meta` passou a citar as cores e o aviso atuais.
- [Decisões técnicas](decisoes-tecnicas.md) e [Pendências](pendencias.md) (18/12/2026): notas de atualização sobre a numeração 80 a 90, já em uso, e sobre os visuais personalizados.
- Changelog da versão 3.0.0: o título *Alterado* tinha sumido numa edição e a primeira entrada estava emendada.
- `README.md` (18/12/2026): a pasta `design-system/` entrou na estrutura de pastas.

## [3.0.0] - 2026-12-18

Tag `performance-comercial/v3.0.0`. **O painel foi reorganizado por quem usa**, com o [Rebrand do dashboard 2026](rebrand-2026.md): uma Capa para escolher a perspectiva, quatro guias do supervisor (Equipe, Vendedores da equipe, Explorar e Insights), duas do vendedor (Meu desempenho e Minha carteira) e as quatro guias anteriores como visão geral, todas no tema claro. **Muda números:** a porcentagem da meta passou a contar só os meses com vendas (2021 foi de 32% para 83%).

**Reconstrução de 2026: duas perspectivas.** O painel passou a ser organizado por quem usa: o supervisor, que vê só a sua equipe, e o vendedor, que vê os próprios números e a sua carteira ([ADR-015](decisoes-tecnicas.md#adr-015-produto-organizado-em-duas-perspectivas-supervisor-e-vendedor)). Definida em 08/12/2026 e construída até 17/12/2026.

**Guia Comercial: indicadores com contexto** (06/11/2026). A faixa de indicadores passou a mostrar a comparação com o ano anterior, a meta comparável e o período analisado, em letra legível.

### Adicionado

- Acessibilidade (17/12/2026): texto alternativo em todos os visuais, dica nos botões de link da Capa e ordem de tabulação em todas as guias.
- Guia [Insights](guias-do-relatorio/insights.md) (17/12/2026), que completa a perspectiva Supervisor: resumo da equipe em uma frase, pontos para investigar e pontos fortes calculados, clientes que deixaram de comprar e variação por mês. Os filtros são os mesmos da Equipe.
- `38 Faturamento Clientes Inativos`, `88 HTML Resumo Equipe`, `89 HTML Pontos a Investigar` e `90 HTML Pontos Fortes`: indicador e painéis da guia.
- Fundo `fundo-insights` com os cinco painéis da guia (`gerar_fundos.py --claro`).
- Guia [Explorar](guias-do-relatorio/explorar.md) (17/12/2026): o que mais pesou na variação do faturamento, árvore de decomposição, mapa e tabela das cidades dos clientes e faturamento por mês e dia da semana. Os filtros são os mesmos da Equipe. Saíram os dois botões provisórios "Ver guia atual", os últimos que restavam.
- `59 Variacao Faturamento`, `39 Variacao Absoluta`, `85 HTML Onde Variou`, `86 HTML Mapa Cidades` e `87 HTML Sazonalidade Equipe`: medidas e painéis da guia.
- Fundo `fundo-explorar` com os quatro painéis da guia (`gerar_fundos.py --claro`).
- Faixa "Visão geral" na [Capa](guias-do-relatorio/capa.md) (17/12/2026), com o botão "Abrir Comercial". As guias atuais voltam a ter acesso direto pela Capa.
- Guia [Vendedores da equipe](guias-do-relatorio/vendedores-da-equipe.md) (17/12/2026): destaques, tabela comparativa ordenável, porcentagem da meta por mês e faturamento por mês do vendedor clicado. Os filtros são os mesmos da Equipe. O botão provisório "Ver guia atual" saiu dela.
- `37 Faturamento por Cliente`, `49 Diferenca Meta Comparavel`, `83 HTML Destaques Vendedores` e `84 HTML Meta por Mes`: indicadores e painéis da guia.
- Fundo `fundo-vendedores` com os quatro painéis da guia. O `gerar_fundos.py` agora espera o Edge gravar a imagem e acusa erro se ela não sair.
- Guia [Equipe](guias-do-relatorio/equipe.md) (17/12/2026), a primeira da perspectiva Supervisor: indicadores da equipe, evolução contra o ano anterior e a meta, ranking dos vendedores, faturamento por unidade, clientes por mês e pontos de atenção calculados. Filtros próprios de gerente e ano. O botão provisório "Ver guia atual" saiu dela.
- `79 HTML Contexto Equipe`, `80 HTML Indicadores Equipe`, `81 HTML Ranking Equipe`, `82 HTML Pontos de Atencao` e `58 Cor Maior Unidade`: painéis e cor das barras da guia Equipe.
- Fundo `fundo-equipe` com a linha de baixo 20 px mais alta (`gerar_fundos.py --claro`).
- Guia [Minha carteira](guias-do-relatorio/minha-carteira.md) (17/12/2026), que completa a perspectiva Vendedor: clientes mantidos, novos, que voltaram e inativos, tabela de clientes e as listas "Para visitar" e "Clientes novos". Os filtros são os mesmos de Meu desempenho.
- `16 Clientes Mantidos`, `17 Clientes Retomados`, `18 Situacao Cliente` e `19 Ultima Compra`: situação e histórico de cada cliente. `76 HTML Indicadores Carteira`, `77 HTML Clientes Para Visitar` e `78 HTML Clientes Novos`: painéis da guia.
- Fundo `fundo-minha-carteira` com os quatro painéis da guia (`gerar_fundos.py --claro`).
- Guia [Meu desempenho](guias-do-relatorio/meu-desempenho.md) (17/12/2026), a primeira da perspectiva Vendedor: indicadores, evolução contra o ano anterior e a meta, posição na equipe e resumo da carteira, com filtros próprios de vendedor e ano.
- `14 Clientes Novos`, `15 Clientes Inativos`, `46 Posicao na Equipe`, `47 Media Faturamento Equipe` e `48 Margem da Equipe`: indicadores da perspectiva Vendedor. Novo é quem compra do vendedor pela primeira vez, não quem só deixou de comprar no ano anterior.
- `72 HTML Contexto Vendedor`, `73 HTML Indicadores Vendedor`, `74 HTML Posicao na Equipe`, `75 HTML Resumo Carteira` e `57 Cor Maior Mes Clientes`: painéis e cor das colunas da guia Meu desempenho.
- [Seis guias novas](guias-do-relatorio/index.md) (17/12/2026): Equipe, Vendedores da equipe, Explorar, Insights, Meu desempenho e Minha carteira. Todas já têm indicadores.
- `71 HTML Mapa Calor`: faturamento por mês e dia da semana, com o valor em cada célula, os totais e o pico destacado.
- `70 HTML Cartoes Vendedor`: faturamento, margem, resultado e comissão da guia Vendedores, com a variação contra o ano anterior.
- Rebrand, [fundos de transição](design-system.md#fundos-de-transicao) (17/12/2026): `fundo-transicao-comercial`, `fundo-transicao-vendedores`, `fundo-transicao-analitico` e `fundo-transicao-mapa-calor` (PNG 2560 × 1440, `gerar_fundos.py --transicao`), com o menu das páginas atuais e painéis vazios do tamanho dos visuais que já existem. Substituem nessas páginas os fundos da Equipe, do Meu desempenho e do Explorar, cujos títulos de painel não batiam com os visuais atuais.
- Rebrand, [fundos do tema claro](design-system.md#fundos-da-linguagem-2026) (08/12/2026): os sete fundos das guias novas (`fundo-capa`, `fundo-equipe`, `fundo-vendedores`, `fundo-explorar`, `fundo-insights`, `fundo-meu-desempenho` e `fundo-minha-carteira`, PNG 2560 × 1440), gerados por `gerar_fundos.py --claro` a partir da `maquete-v2.html`, sobre três bases desenhadas por código (`--bases`). Vendedores, Explorar, Insights e Minha carteira ainda sem painéis. Os prompts para IA ficam como referência, sem uso.
- `68 HTML Anel Meta`: anel de atingimento da meta da guia Vendedores, em HTML, com as cores do design system.
- Rebrand, Fase 2: [teste do visual HTML no Power BI Desktop](design-system.md#medidas-html-e-os-tokens) aprovado em 08/12/2026, numa cópia do relatório. Variáveis CSS, animações, realce ao passar o mouse, SVG, dicas, "menos movimento", vidro e sombra suave funcionam. A medida de teste não ficou no modelo.
- [ADR-016](decisoes-tecnicas.md#adr-016-tema-claro-neutro-como-padrao-com-a-cor-reservada-para-o-que-pede-atencao): tema claro neutro como padrão, com a cor reservada para o que pede atenção.
- Rebrand, Fase 2: **tema claro neutro** aprovado como padrão, com o escuro mantido para comparar (`tokens.json` com os dois temas, `tema-performance-comercial-escuro.json`). Elevação em três níveis, barras neutras com um destaque e pontos de atenção com fundo na cor do estado na `maquete-v2.html`.
- Rebrand, Fase 2 ([linguagem visual 2026](design-system.md#linguagem-visual-2026-fase-2), maquete aprovada em 08/12/2026): `design-system/tokens.json` como fonte única dos tokens; `gerar_tokens.py`, que gera `tokens.css` e o tema do Power BI e confere o contraste; `componentes.css` com os componentes HTML e as micro-interações; `maquete-v2.html` com a Capa nova e as guias Equipe e Meu desempenho; `checar_componentes.py`.
- [ADR-015](decisoes-tecnicas.md#adr-015-produto-organizado-em-duas-perspectivas-supervisor-e-vendedor): produto organizado em duas perspectivas, supervisor e vendedor.
- [Escopo](escopo.md): seções [Perspectivas de uso](escopo.md#perspectivas-de-uso), [Conceitos](escopo.md#conceitos) (equipe, carteira, região e geografia, conferidos nas planilhas) e [Organização das guias](escopo.md#organizacao-das-guias).
- [Como usar](como-usar.md): jornadas reescritas (17/12/2026) para as guias das duas perspectivas e da visão geral.
- `36 Margem YoY p.p.`: diferença da margem contra o ano anterior em pontos percentuais. Fica em branco quando não há ano anterior.
- `43 Meta Comparavel` e `44 Porcentagem Meta Comparavel`: meta só dos meses com vendas (2021 tem vendas só até abril) e só quando a comparação faz sentido. Ficam em branco com filtro de unidade, forma de pagamento, cliente ou cidade, produto ou status, porque a meta existe só por vendedor e mês.
- `45 Meta Grafico Evolucao` e `56 Rotulo Variacao Mensal` (17/12/2026): apoio ao gráfico de evolução da guia Comercial. A primeira mostra a meta comparável por ano ou mês e fica em branco por dia, porque a meta do mês está lançada no dia 1. A segunda mostra a variação contra o mês anterior só com um ano no filtro.
- `55 Periodo Analisado`: primeiro e último mês com vendas no filtro, com o aviso de dados fictícios.
- `67 HTML Cartoes KPI`: HTML da faixa de indicadores da guia Comercial, exibido num visual HTML Content (lite).
- [Rebrand do dashboard 2026](rebrand-2026.md): página com as fases, as decisões tomadas e em aberto e o registro de cada passo.
- Rebrand, Fase 1: [especificação do fundo das guias](design-system.md#fundo-das-guias-fase-1) no design system. Ícones e nomes do menu passam a ser desenhados no fundo, com botões nativos transparentes por cima. Inclui prompts para gerar o fundo com IA.
- Rebrand, Fase 1: `design-system/gerar_fundos.py` e o fundo da guia Comercial (`fundos/fundo-comercial.svg` e `.png`, 2560 × 1440), gerados das posições da grade e dos tokens.
- Rebrand: decidido o menu lateral com seis itens (Capa, Comercial, Analítico, Mapa Calor, Vendedores e Insights). Substituído pelo menu por perspectiva ([ADR-015](decisoes-tecnicas.md#adr-015-produto-organizado-em-duas-perspectivas-supervisor-e-vendedor)).
- [Design system](design-system.md) (Fase 0 do rebrand, aprovado em 06/11/2026, [ADR-014](decisoes-tecnicas.md#adr-014-design-system-e-a-regra-html-para-ler-nativo-para-interagir)): tokens de cor, tipografia e espaço, paleta dos gráficos validada para daltonismo, grade 1280 × 720, componentes e tema do Power BI, em `src/projeto/performance-comercial/design-system/`.

### Alterado

- Planilha `Dimensões.xlsx` (18/12/2026): o produto com a marca "Northwin" passou para "Northwind", que agora tem 16 produtos.
- `68 HTML Anel Meta` (17/12/2026): mesma cor do cartão ao lado (verde com 100%, laranja-escuro a partir de 90%, vermelho abaixo) e porcentagem com uma casa decimal.
- Descrição (`///`) no modelo para as 35 medidas que não tinham (17/12/2026), com o texto da documentação.
- Capa (17/12/2026): textos dos dois cartões mais legíveis. O brilho do vidro passava por cima deles.
- **Muda números:** `41 Porcentagem Meta`, `42 Diferença Meta` e `68 HTML Anel Meta` (17/12/2026) usam a meta comparável (`43 Meta Comparavel`). Em 2021, a porcentagem passa de 32% para 83%; 2018 a 2020 não mudam. Com filtro de unidade, produto ou cliente, ficam vazias, porque a meta não existe nesse detalhe. O cartão da guia Vendedores e a dica de evolução acompanham.
- Dica por vendedor (17/12/2026): sem a coluna de porcentagem da meta, que não vale por cidade ou produto.
- Guia Comercial (17/12/2026): a tabela de cidades ocupa o espaço dos botões removidos.
- Tema do relatório (17/12/2026): o `tema-performance-comercial.json`, claro, substituiu o "Innovate", que pintava de escuro os itens das segmentações e deixava os títulos brancos. Vale para todas as guias.
- Vendedores, Analítico e Mapa Calor (17/12/2026): mesmas cores e títulos da Comercial, com nomes de medida sem o número. Em Vendedores, os quatro cartões viraram a medida `70 HTML Cartoes Vendedor`. No Analítico, todas as linhas da matriz ficaram legíveis. No Mapa Calor, a matriz, as barras de mês e de dia e a legenda viraram a medida `71 HTML Mapa Calor`, e os títulos dos gráficos de linha foram corrigidos. Cores do tema claro em `60 SVG Cartao Faturamento v1`, `61 SVG Cartao Margem v1`, `62 SVG Cartao Resultado v1`, `63 SVG Cartao Comissao v1` e `68 HTML Anel Meta`.
- Dicas de ferramenta (17/12/2026): fundos claros (`gerar_fundos.py --dicas`) e cores do tema claro. A dica da evolução mostra os quatro valores sem rolagem.
- Capa (17/12/2026): os oito botões de página têm destino.
- Guias de análise, menu lateral (17/12/2026): Comercial, Vendedores, Analítico e Mapa Calor têm cinco botões sem borda sobre o menu do fundo. O botão que levava à Comercial estava sobre o item Capa.
- Guias de análise, filtros do topo (17/12/2026): Mês, Ano e Unidade em menus suspensos no cabeçalho, sincronizados com os filtros de mesmo nome do painel oculto.
- Guia Comercial, barras por produto (17/12/2026): título "Faturamento por produto" em texto escuro, porque o anterior ficava branco sobre branco, valores em milhões sem casa decimal e margem à direita. Dados, drill e filtro por clique não mudaram.
- Guia Comercial, gráfico de evolução (17/12/2026): faturamento por mês, em ordem de ano e mês, com a meta comparável em linha tracejada, título, legenda e as cores do tema claro. O limite do eixo passou a ser automático, e a `50 Eixo Y max Grafico Comercial` ficou sem uso. Com mais de um ano no filtro, o gráfico tem barra de rolagem.
- Guia Comercial, faixa de indicadores (17/12/2026): `67 HTML Cartoes KPI` com as cores do tema claro do design system, legíveis sobre fundo claro: valores em `#111827`, textos de apoio em `#4B5563` e `#5F6B7A`, e estados em `#1A7F37`, `#8A5C00` e `#CF222E`. A faixa ganhou o título "Indicadores principais", no estilo dos outros visuais da guia, e perdeu a folga interna no topo para caber sem barra de rolagem. Os cálculos, os textos e os limites da meta não mudaram.
- Guia Comercial, tabela de cidades (17/12/2026): `64 SVG Tabela HTML Content Lite v1` com as cores do tema claro, legíveis sobre o painel branco: textos em `#111827`, variação da margem em `#1A7F37` ou `#CF222E` e divisória escura suave. A tabela passou a ficar centralizada no painel. O painel ganhou o título "Faturamento e margem por cidade". O conteúdo e a troca de lado dos textos ao passar o mouse não mudaram.
- Guia Comercial, rosca por gerente (17/12/2026): a rosca nativa foi trocada por uma em HTML, com a medida `69 HTML - Visual 03 - Comerical - Medida`. Mostra o total no centro e, na legenda, o percentual e o valor de cada gerente. É só leitura: clicar numa fatia não filtra mais a guia. O título passou a "Faturamento por gerente", em texto escuro.
- Guia Comercial, gráfico de faturamento por categoria (17/12/2026): cores do tema claro gravadas no visual. Barras numa cor só, azul `#3987E5`, no lugar das cores fixas por categoria, e rótulos e nomes do eixo em `#4B5563`, legíveis sobre o painel branco. O título do eixo saiu. Os valores passaram a aparecer em milhões com uma casa decimal (`R$ 21,3 mi`), e os rótulos e o eixo em Segoe UI 11.
- Guia Vendedores: o velocímetro da meta, feito com o visual personalizado PureViz Infographic, foi trocado por um anel em HTML com a medida `68 HTML Anel Meta`, na mesma posição.
- `tema-performance-comercial.json` passou a ser gerado de `tokens.json` e ganhou estilos de botões (transparentes, com realce ao passar o mouse), painel de filtros, tabelas, matrizes, linhas, área e rosca. `gerar_fundos.py` passou a ler as cores de `tokens.json`; o fundo da guia Comercial gerado continua idêntico.
- [Escopo](escopo.md): o objetivo passa a citar a reconstrução de 2026; a tabela de quatro perfis não validados (diretoria, gerência, equipe comercial e controladoria) foi trocada pelas duas perspectivas; o mapa por cidade do cliente saiu do *Fora do escopo* e entrou no planejado.
- [Escopo](escopo.md), [Sobre esta documentação](readme.md) e [design system](design-system.md) (17/12/2026): revisados contra o relatório. O que estava como planejado e já existe deixou de ser descrito assim.
- [Rebrand do dashboard 2026](rebrand-2026.md): fases revistas (nova Fase 2, linguagem visual 2026; guias construídas por perspectiva nas Fases 4 e 5). O menu de seis itens decidido em 06/11/2026 foi substituído pelo menu por perspectiva. Fundo da guia Comercial aprovado.
- Guia Comercial: o cartão nativo de faturamento, resultado e margem foi trocado por um visual HTML Content (lite) com a medida `67 HTML Cartoes KPI`, em 660 × 122 px. O cartão reservava uma área pequena e fixa para a imagem SVG, e o texto ficava com cerca de 6 px. As referências ao cartão antigo saíram de 4 marcadores, que guardavam só o estado de filtro dele.
- `60 SVG Cartao Faturamento v1`, `61 SVG Cartao Margem v1` e `62 SVG Cartao Resultado v1` foram redesenhadas (duas linhas, cores em `rgb()`, margem em p.p., meta comparável, pedido de escolha de ano) e saíram da guia Comercial com a troca do cartão. Continuam em uso na guia Vendedores.

### Corrigido

- Documentação (17/12/2026): as páginas das guias, as contagens (14 guias, 142 visuais e 90 medidas) e a lista de [medidas sem uso](arquivo/index.md#medidas-sem-uso-em-visuais) foram conferidas com os arquivos do relatório. As medidas `60`, `61` e `62` constavam como sem uso, mas a guia Vendedores as usa.
- Documentação: as vendas vão de 01/01/2018 a **30/04/2021**, e não até 31/12/2021. Corrigido no aviso de dados fictícios do portal, em [Como usar](como-usar.md) e em [Sobre esta documentação](readme.md).
- Documentação: o aviso de "documentação em migração" da página inicial do portal estava desatualizado e foi trocado pelo aviso de dados fictícios.

### Removido

- `60 SVG Cartao Faturamento v1`, `61 SVG Cartao Margem v1`, `62 SVG Cartao Resultado v1`, `63 SVG Cartao Comissao v1`, `65 SVG Percentual Meta Velocimetro` e `66 Meta Cor` (17/12/2026): nenhum visual as usava.
- Painel oculto de filtros das quatro guias de análise e os oito botões que dependiam de marcadores (17/12/2026). Com ele saíram os filtros de vendedor e de forma de pagamento, que já não podiam ser abertos.
- Registro do visual personalizado PureViz Infographic (17/12/2026).
- Guias "Comercial antes", "Analítico antes", "Mapa Calor antes" e "Vendedores antes" (17/12/2026), que guardavam a versão anterior das guias de análise. O relatório passou de 12 para 8 guias. A página *Guias anteriores* saiu da documentação, e a [ADR-009](decisoes-tecnicas.md#adr-009-manter-as-guias-antes-como-historico) foi encerrada. Nenhuma medida foi removida; a `52 Rank Cidade` e a `66 Meta Cor` não aparecem mais em nenhum visual.
- Todos os marcadores do relatório, o navegador de páginas da Capa e os botões de menu de Vendedores, Analítico e Mapa Calor (17/12/2026). A navegação foi refeita no mesmo dia (ver [Navegação](guias-do-relatorio/index.md#navegacao)).
- Visual personalizado Image by CloudScope: estava empacotado no relatório, mas nenhum visual o usava.

## [2.1.0] - 2026-11-06

Tag `performance-comercial/v2.1.0`. Reúne a migração para o portal (21/10/2026) e as correções do relatório de 05/11/2026. **Nenhuma medida mudou de cálculo.**

**Migração do projeto para o portal de documentação**, com a reescrita da documentação e a reorganização das pastas, em 21/10/2026. **Nenhuma medida DAX foi alterada.** Comparado com o commit `6cf9c4c`, o projeto Power BI só tem 14 arquivos de texto com mudança de conteúdo (22 linhas acrescentadas e 15 removidas), todas listadas em "Alterado".

!!! info "Linha de base e tags"
    Ponto de partida: a tag `performance-comercial/baseline-pre-documentacao`, criada em 05/11/2026 no commit `6cf9c4c`. A versão anterior tem a tag `performance-comercial/v2.0.0`, criada em 06/11/2026 no commit `23c7839`. As datas e os commits abaixo vêm do histórico do Git.

### Adicionado

- Documentação do projeto no padrão da skill `documentacao-bi` 0.1.0, em `docs/projetos/performance-comercial/`: [escopo](escopo.md), [regras de negócio](regras-de-negocio.md), [guias do relatório](guias-do-relatorio/index.md) (8 páginas), [modelo de dados](modelo-de-dados.md), [medidas DAX](medidas-dax/index.md) (50 medidas, com "depende de" e "é usada por"), [fontes de dados](fontes-de-dados.md), [decisões técnicas](decisoes-tecnicas.md) (13 decisões), [guia do desenvolvedor](guia-do-desenvolvedor.md) e guias anteriores.
- Portal de documentação com menu por pasta, metodologia ([DataOps](../../metodologia/dataops.md) e [versionamento com Git](../../metodologia/versionamento-git.md)) e aviso de pendência. Kit e skill em `.agents/` (`6cf9c4c`).
- Guia de como atualizar o valor dos três parâmetros de caminho depois de clonar o repositório (em [Fontes de dados](fontes-de-dados.md#como-atualizar-o-valor-dos-parametros)).
- Arquivo `LICENSE` (MIT), citado pelo `README.md` mas que não existia (`148ba4d`).
- Grupo de consultas **Parâmetros de dados**, que reúne `Caminho_Extracao`, `Caminho_Dimensoes` e `Caminho_Meta` (`c116cef`).

### Alterado

- [Modelo de dados](modelo-de-dados.md) e [Medidas DAX](medidas-dax/index.md) passaram a ser geradas por `gerar_paginas.py` (skill `documentacao-bi` 0.3.0). As páginas escritas à mão foram para o [Arquivo](arquivo/modelo-de-dados-anterior.md); as descrições, as regras de negócio e as observações das 50 medidas foram levadas para acima de cada bloco `gerado`, e a seção de nomes antigos de medidas ficou no índice. As páginas por pasta de exibição mudaram de endereço: `principais`, `temporais` e `formatacoes` viraram `01-principais`, `02-temporais` e `03-formatacoes`. Nenhuma medida foi alterada.
- Projeto Power BI movido para `src/projeto/performance-comercial/` e renomeado de "Performace Comercial" para "Performance Comercial" (arquivo `.pbip` e pastas `.Report` e `.SemanticModel`) em `c116cef` e `2d2af2d`.
- Dados movidos de `src/data/` para `data/`, na raiz (`3578022`). Os valores dos três parâmetros passaram a apontar para a nova pasta (`2d2af2d`). As consultas das tabelas `fVendas`, `fMetas`, `dClientes`, `dProdutos`, `dVendedores`, `dUnidades`, `dStatus` e `dPagamento` e a consulta `dCidades` não mudaram.
- `README.md`: árvore de pastas, passo de abertura do projeto e endereço de clone corrigido.
- Repositório no GitHub renomeado de `Performace-Comercial` para `Performance-Comercial` em 04/11/2026. Links do `README.md`, de [Sobre esta documentação](readme.md) e o exemplo de caminho em [Fontes de dados](fontes-de-dados.md#como-atualizar-o-valor-dos-parametros) atualizados. O link do botão da guia Capa foi atualizado no Power BI Desktop em 05/11/2026. Os parâmetros de caminho continuam com a grafia antiga (veja as [pendências](pendencias.md#pendencias-observadas-no-modelo)).
- A pasta `site/`, com a saída do MkDocs, deixou de ser versionada e entrou no `.gitignore` (`1b1008e`). A documentação é publicada na branch `gh-pages` por `mkdocs gh-deploy`.
- Dependências de `mkdocs.yml` e `pyproject.toml`: plugins `awesome-nav`, `git-revision-date-localized` e `panzoom`, com o MkDocs fixado abaixo da versão 2.
- Anotação `PBI_ResultType` das tabelas voltou de `Exception` para `Table` (`56b7cb6`), desfazendo a mudança de `2f2c698`, de 23/04/2026. Página ativa do relatório trocada de "Analítico antes" para a Capa.
- Medidas `52 Rank Cidade`, `53 Max Y Visual 01 pg Vendedores` e `54 Nome Vendedor` movidas para a pasta de exibição `04. Auxiliares`, e as medidas `Context Medida z`, `Linha Anterior`, `Linha Atual`, `Seta para Cima`, `Seta para baixo  ( limit sup )` e `Seta para baixo  ( limit Inferior )`, da tabela `zMetricas`, para a pasta `Tooltip Rosca`. Nenhuma expressão mudou. Na documentação, a página *Sem pasta de exibição* deu lugar a [04. Auxiliares](medidas-dax/04-auxiliares.md) e [Tooltip Rosca](medidas-dax/tooltip-rosca.md).
- Ao salvar, o Power BI Desktop atualizou as versões de schema do relatório e o `compatibilityLevel` do modelo (de 1601 para 1606), redimensionou um cartão da guia Comercial e ligou a largura automática de colunas de uma tabela da mesma guia.

### Corrigido

No **relatório**:

- Os visuais, marcadores e filtros que apontavam para 25 nomes antigos de medidas foram reapontados para os nomes atuais, em 89 arquivos (694 referências), entre eles `01 Faturamento`, `07 Comissao`, `09 Resultado`, `10 Margem`, `40 Meta`, `41 Porcentagem Meta` e `52 Rank Cidade`. A correspondência completa está em [Nomes antigos de medidas](medidas-dax/index.md#nomes-antigos-de-medidas-no-relatorio). Nenhuma medida mudou.
- Botões sem destino ou com marcador inexistente: na guia Comercial, "Botão desempenho on" passou a apontar para `RankCidVisivel` e o botão de menu "geral" para a própria guia; na Comercial antes, "Botão desempenho on" e "botão rank on" passaram a apontar para `Desempenho Por Cidade v1` e `Rank Todas cidades v1`, e o botão de menu "geral" para a própria guia (ver [Guias do relatório](guias-do-relatorio/index.md#problemas-encontrados-nos-botoes)).

Correções na **documentação** (o modelo não foi alterado):

- Colunas de `dClientes` (`Cliente`, `Cidade`, `UF`, `Estado`), `dVendedores` (`Vendedor`, `URL Foto`, `Gerente`), `dProdutos` (`Produto`) e `fMetas` (`Valor Meta`), que a documentação de 30/01/2026 descrevia de outra forma.
- `dCalendario`: valores `Sem1` e `Tri1`, hierarquia `Data` (Ano, Mes Abreviado, Dia), período de 01/01/2018 a 31/12/2021 e a definição de `Datas com Venda`.
- `dStatus`: os valores são Válidas e Inválidas, e não "Efetivado" e "Cancelado".
- `42 Diferença Meta`: usa valor absoluto (`ABS`), e não "Faturamento − Meta".
- Despesa e impostos: a descrição de frete, ICMS, PIS e COFINS foi retirada, porque não está no modelo.

### Removido

- As páginas antigas `docs/01 visao geral.md`, `02 dicionario dados.md`, `03 guia medidas dax.md`, `04 relacionamentos.md`, `05 changelog.md` e `06 boas praticas.md`, mais `docs/estrutura_definition_legivel.md` e `docs/requisitos.md`, depois de migradas para as páginas do projeto. O histórico delas continua no Git.

### Problemas conhecidos (não corrigidos)

- O arquivo `.github/workflows/docs.yml` está vazio, e a documentação é publicada manualmente.

## [2.0.0] - 2026-01-30

Versão registrada na documentação anterior. No Git, o modelo dessa versão está no commit `23c7839`, de 02/02/2026, marcado com a tag `performance-comercial/v2.0.0` (criada em 06/11/2026). Os itens abaixo vêm do changelog anterior e foram conferidos contra o modelo atual; o Git não permite separar essas mudanças das outras do mesmo commit.

### Adicionado

- `03 Lucro Bruto` (faturamento menos custo) e `04 Margem Bruta` (essa diferença dividida pelo faturamento), na pasta `01.Principais`.
- Documentação em seis páginas numeradas (visão geral, dicionário de dados, guia de medidas DAX, relacionamentos, changelog e boas práticas).
- Prefixo numérico nos nomes das medidas, nas faixas descritas no [Guia do desenvolvedor](guia-do-desenvolvedor.md#nomes).

### Alterado

- Medidas renomeadas com prefixo numérico, por exemplo `Faturamento` para `01 Faturamento`, `Meta` para `40 Meta` e `rank cidade` para `52 Rank Cidade`. Hoje a tabela `_Medidas` tem 44 medidas, todas numeradas. A documentação anterior falava em 48 medidas renomeadas, número que não bate com o modelo.
- Medidas de variação no tempo reescritas com variáveis (`VAR`): `23 Faturamento YoY %`, `24 Faturamento MoM %`, `27 Margem YoY %`, `28 Margem MoM %`, `31 Resultado YoY %`, `32 Resultado MoM %`, `34 Comissao YoY %` e `35 Comissao MoM %`.
- Descrição (`///`) acrescentada às medidas `03 Lucro Bruto`, `04 Margem Bruta`, `10 Margem`, `12 Positivação Clientes` e `13 Positivação Produtos`.
- Pastas de exibição: `01.Principais`, `02. Temporais`, `03. Formatações` e `.Visuais SVG`.

### Corrigido

- `12 Positivação Clientes` e `13 Positivação Produtos` passaram a contar só as vendas válidas (`Id Status = 1`). Segundo a documentação anterior, antes contavam todas.
- Divisões com `DIVIDE(..., ..., BLANK())`, para não dar erro quando o denominador é zero: `10 Margem`, `23 Faturamento YoY %`, `24 Faturamento MoM %`, `27 Margem YoY %`, `28 Margem MoM %`, `31 Resultado YoY %`, `32 Resultado MoM %`, `34 Comissao YoY %`, `35 Comissao MoM %` e `41 Porcentagem Meta`.

## Histórico anterior a 2.0.0

Reconstruído a partir do Git. O projeto não tinha versões nem tags antes da 2.0.0. A documentação anterior citava versões "1.0.0" e "1.5.0" com datas estimadas, que **não** foram mantidas aqui, porque o histórico não as confirma.

| Data | Commit | O que mudou |
|---|---|---|
| 2025-10-22 | `1812783`, `cd6a9ab`, `06b3f4c` | Início do repositório, com o painel em arquivo `.pbix` e os dados em `src/data/` |
| 2025-10-24 | `8703e41` | Painel passa ao formato PBIP; modelo e primeira guia Comercial, com o gráfico de evolução do faturamento |
| 2025-10-24 | `f133257` | Cartões SVG de variação contra o ano anterior |
| 2025-10-27 | `e605e67`, `c68eea1`, `ee3781d`, `0e2804a` | Ajuste das consultas das dimensões, visual de conteúdo HTML, botões que alternam tabela e ranking por cidade e primeira dica de ferramenta |
| 2025-11-03 | `4ed3100`, `f033698` | Dica de ferramenta dos vendedores por gerente (com a tabela `zMetricas`) e dica da tabela de vendedores por cidade, com uma nova página |
| 2025-11-04 | `16f76c2`, `47aca61`, `1df255a` | Guia Mapa Calor e início da guia Vendedores |
| 2025-11-05 | `fb30781`, `34c0567` | Guia Vendedores e Capa finalizadas; menu lateral e navegação |
| 2025-11-11 | `e0dd518`, `fb3fb1b` | Versão "completa" do painel, com as imagens e as guias "antes"; ajuste do README e da seção de portfólio |
| 2026-02-02 | `63872c7`, `23c7839` | Modelo removido e recolocado no mesmo dia; renomeação das medidas e documentação em seis páginas (ver 2.0.0) |
| 2026-04-23 | `0773ea2` | MkDocs Material, `.gitattributes` e documentação movida para `docs/`; `.pbix` original removido |
| 2026-04-23 | `2f2c698` | Página ativa do relatório e anotação `PBI_ResultType` das tabelas |

## Planejado

Sem data prevista, ver [Escopo](escopo.md#planejado-ainda-nao-implementado): ticket médio, curva ABC de produtos, produtividade por vendedor e projeção de meta.
