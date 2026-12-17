# Rebrand do dashboard 2026

Redesenho visual e analítico do relatório Performance Comercial, iniciado em 06/11/2026. O objetivo não é só deixar o painel mais bonito. É fazer quem lê responder mais rápido a três perguntas:

1. Qual é a situação atual do desempenho comercial?
2. Onde estão os melhores e os piores resultados?
3. O que merece atenção, e que decisão tomar?

O padrão visual está no [design system](design-system.md), e a decisão de adotá-lo está na [ADR-014](decisoes-tecnicas.md#adr-014-design-system-e-a-regra-html-para-ler-nativo-para-interagir). Cada passo do rebrand é registrado nesta página e no [changelog](changelog.md).

## Fases

Em 08/12/2026 as fases foram revistas para a organização do painel em duas perspectivas, supervisor e vendedor ([ADR-015](decisoes-tecnicas.md#adr-015-produto-organizado-em-duas-perspectivas-supervisor-e-vendedor) e [organização das guias](escopo.md#organizacao-das-guias)), e ganharam uma fase de linguagem visual, para modernizar os componentes do projeto de 2024.

| Fase | Entrega | Quem faz | Situação |
|---|---|---|---|
| 0. Design system | Tokens, paleta validada, grade 1280 × 720, componentes, tema do Power BI, maquete da guia Comercial | Claude propõe, desenvolvedor aprova | **Concluída** em 06/11/2026 |
| 1. Fundo e grade | Imagem de fundo por guia, conforme a [especificação do fundo](design-system.md#fundo-das-guias-fase-1) | Claude, com `gerar_fundos.py` (o desenvolvedor pode refinar no Figma ou com IA) | **Concluída** em 17/12/2026 |
| 2. Linguagem visual 2026 | Cor de destaque por perspectiva, cabeçalho com trilha e seletor, componentes HTML, CSS e SVG com micro-interações, recursos recentes do Power BI, maquete interativa, Capa nova e tema gerado de uma fonte única de tokens | Claude propõe, desenvolvedor aprova a maquete | **Concluída** em 17/12/2026 |
| 3. Navegação e tema | Capa com a escolha da perspectiva, menu lateral por perspectiva, seletores de gerente e de vendedor, tema do Power BI aplicado | Claude, com o Power BI Desktop fechado | **Concluída** em 17/12/2026 |
| 4. Perspectiva Supervisor | Guias Equipe (a partir da Comercial), Vendedores, Explorar (com o mapa por cidade do cliente) e Insights | Claude (medidas e arquivos), desenvolvedor confere | **Concluída** em 17/12/2026 |
| 5. Perspectiva Vendedor | Guias Meu desempenho (a partir da Vendedores) e Minha carteira | Claude (medidas e arquivos), desenvolvedor confere | **Concluída** em 17/12/2026 |
| 6. Fechamento | Acessibilidade (texto alternativo e ordem de tabulação), documentação e nova versão | Claude | **Em andamento** desde 17/12/2026 |

## Antes do rebrand (P1 da guia Comercial)

Entregue em 06/11/2026, antes de o rebrand ganhar nome, a partir de uma avaliação da guia Comercial:

- A faixa de indicadores virou uma medida HTML (`67 HTML Cartoes KPI`), porque o cartão nativo encolhia o texto dos SVGs para cerca de 6 px.
- A margem passou a ser comparada em pontos percentuais (`36 Margem YoY p.p.`).
- A meta passou a ser a meta comparável (`43` e `44`): só os meses com vendas, e só com filtros em que a meta vale.
- O período analisado e o aviso de dados fictícios aparecem na faixa (`55 Periodo Analisado`).

## Decisões tomadas

| Data | Decisão |
|---|---|
| 2026-11-06 | ~~**Menu lateral com seis itens**~~ (substituída em 08/12/2026 pelo menu por perspectiva, ADR-015), nesta ordem: Capa, Comercial, Analítico, Mapa Calor, Vendedores e Insights. Ocupam os seis botões da grade (y = 96 a 456). A guia Insights ainda não existe: o botão entra na Fase 2 e a guia é criada depois da Comercial. |
| 2026-11-07 | **Ícones e nomes do menu ficam desenhados no fundo**, com botões nativos transparentes por cima. Uma imagem por guia, com o item ativo destacado. Títulos e ícones dos painéis também ficam no fundo; os painéis de indicadores não têm título, porque a medida HTML já escreve. |
| 2026-12-08 | **Duas perspectivas, supervisor e vendedor** ([ADR-015](decisoes-tecnicas.md#adr-015-produto-organizado-em-duas-perspectivas-supervisor-e-vendedor)). O menu mostra a Capa e as guias da perspectiva escolhida: Equipe, Vendedores, Explorar e Insights para o supervisor; Meu desempenho e Minha carteira para o vendedor. A perspectiva, o gerente e o vendedor são escolhidos em seletores. |
| 2026-12-08 | **Fundo da guia Comercial aprovado** como está. Ele vira a base da guia Equipe. |
| 2026-12-08 | **Tema claro neutro como padrão** ([ADR-016](decisoes-tecnicas.md#adr-016-tema-claro-neutro-como-padrao-com-a-cor-reservada-para-o-que-pede-atencao)): fundo cinza-claro, painéis brancos e cor só no que pede atenção. O tema escuro fica como alternativa. Os fundos das guias, inclusive o da Comercial, serão refeitos no tema claro. |
| 2026-12-08 | **Acabamento misto** ([ADR-016](decisoes-tecnicas.md#adr-016-tema-claro-neutro-como-padrao-com-a-cor-reservada-para-o-que-pede-atencao)): plano nos painéis com dados, vidro líquido na Capa e no menu, suave (neumorfismo leve) nos botões e seletores. Escolhido entre quatro acabamentos comparados na maquete. |
| 2026-12-08 | **Linguagem visual 2026:** cor de destaque por perspectiva (azul `#3987E5` para o supervisor, verde-água `#199E70` para o vendedor) só no menu e no cabeçalho; componentes HTML com tokens num lugar só; micro-interações só em CSS, curtas, sem repetição e desligadas quando o sistema pede menos movimento; parâmetros de campo no lugar de marcadores para trocar de métrica; minigráficos nos indicadores. |
| 2026-12-08 | **Fundos do tema claro: três bases desenhadas por código** (Capa, supervisor e vendedor), só com o cinza e os brilhos, sem texto. As imagens geradas com IA ficaram abaixo das imagens-guia, que, sem as marcações, viraram as bases. O `gerar_fundos.py` monta os sete fundos finais por cima: vidro da Capa e do menu (desfocando a base), textos, ícones, cabeçalho e painéis. Ver [Fundos da linguagem 2026](design-system.md#fundos-da-linguagem-2026). |

## Decisões em aberto

Nenhuma. A da `41 Porcentagem Meta` foi decidida em 17/12/2026: ela usa a meta comparável.

## Registro

| Data | Passo |
|---|---|
| 2026-11-06 | Plano em fases definido a partir de uma imagem de inspiração. Estilo aproveitado; números e elementos que não batem com os dados descartados (meta de resultado, comparação sem ano, mapa por região, insights fixos). |
| 2026-11-06 | Fase 0 entregue e aprovada: design system, tema `tema-performance-comercial.json`, grade `grade-1280x720.svg` e maquete `maquete-comercial.html`. Paleta validada para daltonismo. ADR-014. |
| 2026-11-06 | Iniciativa nomeada **Rebrand do dashboard 2026**. |
| 2026-11-06 | Itens do menu decididos: as cinco guias atuais e Insights, seis botões. |
| 2026-11-07 | Fase 1 iniciada: especificação do fundo escrita no design system (camadas, cores, posições, painéis da guia Comercial, ícones, exportação e aplicação). Grade atualizada com o item Insights e o título "Faturamento por categoria". |
| 2026-11-07 | Prompts para gerar o fundo com IA no design system: A edita a grade anexada (recomendado, mantém as posições); B gera só as superfícies, para textos e ícones entrarem no Figma. |
| 2026-11-07 | Fundo da guia Comercial desenhado em código: `gerar_fundos.py` gera `fundos/fundo-comercial.svg` e `fundo-comercial.png` (2560 × 1440, 175 KB) a partir da grade e dos tokens. |
| 2026-12-08 | Reconstrução de 2026 definida: o painel passa a ter duas perspectivas, supervisor e vendedor (ADR-015). [Escopo](escopo.md) e [Como usar](como-usar.md) reescritos. Fases revistas: nova Fase 2 (linguagem visual) e as guias passam a ser construídas por perspectiva. Fundo da Comercial aprovado. |
| 2026-12-08 | Fase 2 iniciada: fonte única de tokens (`tokens.json` gera `tokens.css`, o tema do Power BI e as cores dos fundos), tema refeito e validado contra o esquema oficial, componentes HTML com micro-interações (`componentes.css`) e `maquete-v2.html` com a Capa nova, as guias Equipe e Meu desempenho e o catálogo de componentes. Ver [linguagem visual 2026](design-system.md#linguagem-visual-2026-fase-2). |
| 2026-12-08 | Tema claro neutro proposto como padrão, a pedido do desenvolvedor: fundo cinza-claro, painéis brancos e cor só onde pede atenção (barras neutras com um destaque, pontos de atenção com fundo na cor do estado). O tema escuro continua em `tokens.json`, e a maquete compara os dois. Contraste e esquema conferidos nos dois temas. |
| 2026-12-08 | Maquete v2 e tema claro aprovados pelo desenvolvedor ([ADR-016](decisoes-tecnicas.md#adr-016-tema-claro-neutro-como-padrao-com-a-cor-reservada-para-o-que-pede-atencao)). |
| 2026-12-08 | Maquete v2 ganhou o guia de estilo (botões nos quatro estados, seletores, chips, dicas, anel de meta, elevação, ícones) e o estudo de superfícies. Acabamento misto aprovado e aplicado na maquete. |
| 2026-12-08 | Visual HTML testado no Power BI Desktop, numa cópia do relatório, e aprovado: variáveis CSS, animações, realce ao passar o mouse, SVG, dicas, "menos movimento", vidro e sombra suave funcionam. |
| 2026-12-08 | Visuais personalizados revistos: o HTML Content (lite) fica; o Image by CloudScope, sem uso, saiu do relatório; o velocímetro PureViz da guia Vendedores virou um anel em HTML (`68 HTML Anel Meta`). O PureViz sai de vez quando a guia oculta *Vendedores antes* for apagada. |
| 2026-12-08 | Lista de fundos e prompts aprovada: `prompt-fundo-capa.md` (Capa) e `prompt-fundo-guias.md` (bases do supervisor e do vendedor), com as imagens-guia `capa-guia-ia.png`, `guias-supervisor-guia-ia.png` e `guias-vendedor-guia-ia.png`. As imagens da IA ainda serão geradas pelo desenvolvedor. |
| 2026-12-08 | Bases dos fundos geradas por código (`gerar_fundos.py --bases --png`): `fundo-capa-base.png`, `fundo-supervisor-base.png` e `fundo-vendedor-base.png`, 2560 × 1440. Os prompts de IA ficam como referência, sem uso. |
| 2026-12-08 | Os sete fundos do tema claro gerados (`gerar_fundos.py --claro`), fotografados da `maquete-v2.html` com a base por trás: Capa, Equipe e Meu desempenho completos; Vendedores, Explorar, Insights e Minha carteira só com menu e cabeçalho, até as specs definirem os painéis. O ano saiu dos títulos de painel, porque muda com o filtro. Ainda não aplicados ao relatório. |
| 2026-12-17 | Fundos de transição gerados (`gerar_fundos.py --transicao`) para as páginas atuais: Comercial, Vendedores, Analítico e Mapa Calor, com o menu dessas páginas e painéis vazios do tamanho dos visuais atuais. Os fundos da Equipe e do Meu desempenho traziam títulos de painel das guias novas, que não batiam com os visuais. A Capa já usa o `fundo-capa.png`. Ver [Fundos de transição](design-system.md#fundos-de-transicao). |
| 2026-12-17 | Guia Comercial, visual a visual: o gráfico de faturamento por categoria (nativo) recebeu as cores do tema claro direto no visual (barras `#3987E5`, textos `#4B5563`), porque o relatório ainda usa o tema antigo. Regra adotada para a troca: HTML para números e listas, nativo para gráficos com eixo e tabelas de explorar. |
| 2026-12-17 | Quatro guias com a versão anterior das guias de análise removidas do relatório, que passou de 12 para 8 guias ([ADR-009](decisoes-tecnicas.md#adr-009-manter-as-guias-antes-como-historico) encerrada). Nenhum visual usa mais o PureViz. A navegação fica incompleta até a Fase 3 (ver [Navegação em transição](guias-do-relatorio/index.md#navegacao-em-transicao)). |
| 2026-12-17 | Guia [Meu desempenho](guias-do-relatorio/meu-desempenho.md) construída e aprovada em mockup antes de aplicar |
| 2026-12-17 | Guia [Minha carteira](guias-do-relatorio/minha-carteira.md) construída, com o mockup aprovado antes. A perspectiva Vendedor está completa |
| 2026-12-17 | Guia [Equipe](guias-do-relatorio/equipe.md) construída, com o mockup aprovado antes. É a primeira da perspectiva Supervisor |
| 2026-12-17 | Guia [Vendedores da equipe](guias-do-relatorio/vendedores-da-equipe.md) construída, com o mockup aprovado antes |
| 2026-12-17 | Guia [Explorar](guias-do-relatorio/explorar.md) construída, com o mockup aprovado antes. O mapa é desenhado na medida, sem serviço externo |
| 2026-12-17 | Guia [Insights](guias-do-relatorio/insights.md) construída, com o mockup aprovado antes. A perspectiva Supervisor está completa, e as seis guias novas estão prontas |
| 2026-12-17 | Construção concluída (Fases 1 a 5) e Fase 6, fechamento, iniciada. `41 Porcentagem Meta` passou a usar a meta comparável; saíram seis medidas sem uso, o painel oculto de filtros, oito botões sem efeito e o registro do PureViz; todos os visuais ganharam texto alternativo e ordem de tabulação |
