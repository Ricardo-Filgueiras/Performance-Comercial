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
| 1. Fundo e grade | Imagem de fundo por guia, conforme a [especificação do fundo](design-system.md#fundo-das-guias-fase-1) | Claude, com `gerar_fundos.py` (o desenvolvedor pode refinar no Figma ou com IA) | Fundo da Comercial **aprovado** em 08/12/2026; fundos das guias novas a fazer, com a linguagem da Fase 2 |
| 2. Linguagem visual 2026 | Cor de destaque por perspectiva, cabeçalho com trilha e seletor, componentes HTML, CSS e SVG com micro-interações, recursos recentes do Power BI, maquete interativa | Claude propõe, desenvolvedor aprova a maquete | A fazer |
| 3. Navegação e tema | Capa com a escolha da perspectiva, menu lateral por perspectiva, seletores de gerente e de vendedor, tema do Power BI aplicado | Claude, com o Power BI Desktop fechado | A fazer |
| 4. Perspectiva Supervisor | Guias Equipe (a partir da Comercial), Vendedores, Explorar (com o mapa por cidade do cliente) e Insights | Claude (medidas e arquivos), desenvolvedor confere | A fazer |
| 5. Perspectiva Vendedor | Guias Meu desempenho (a partir da Vendedores) e Minha carteira | Claude (medidas e arquivos), desenvolvedor confere | A fazer |
| 6. Fechamento | Acessibilidade (texto alternativo e ordem de tabulação), documentação e nova versão | Claude | A fazer |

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
| 2026-12-08 | **Linguagem visual 2026:** cor de destaque por perspectiva (azul `#3987E5` para o supervisor, verde-água `#199E70` para o vendedor) só no menu e no cabeçalho; componentes HTML com tokens num lugar só; micro-interações só em CSS, curtas, sem repetição e desligadas quando o sistema pede menos movimento; parâmetros de campo no lugar de marcadores para trocar de métrica; minigráficos nos indicadores. |

## Decisões em aberto

- Se `41 Porcentagem Meta` passa a usar a meta comparável (pendência 13; muda números da guia Vendedores). Decidir na Fase 5, perspectiva Vendedor.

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
