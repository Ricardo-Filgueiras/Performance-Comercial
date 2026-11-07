# Rebrand do dashboard 2026

Redesenho visual e analítico do relatório Performance Comercial, iniciado em 06/11/2026. O objetivo não é só deixar o painel mais bonito. É fazer quem lê responder mais rápido a três perguntas:

1. Qual é a situação atual do desempenho comercial?
2. Onde estão os melhores e os piores resultados?
3. O que merece atenção, e que decisão tomar?

O padrão visual está no [design system](design-system.md), e a decisão de adotá-lo está na [ADR-014](decisoes-tecnicas.md#adr-014-design-system-e-a-regra-html-para-ler-nativo-para-interagir). Cada passo do rebrand é registrado nesta página e no [changelog](changelog.md).

## Fases

| Fase | Entrega | Quem faz | Situação |
|---|---|---|---|
| 0. Design system | Tokens, paleta validada, grade 1280 × 720, componentes, tema do Power BI, maquete da guia Comercial | Claude propõe, desenvolvedor aprova | **Concluída** em 06/11/2026 |
| 1. Fundo e grade | Imagem de fundo 1280 × 720 com menu, painéis, ícones e títulos, desenhada sobre a grade | Desenvolvedor, no Figma ou com IA | A fazer |
| 2. Navegação e tema | Menu lateral com ícone e nome, igual em todas as guias; seletor de período no topo; tema do Power BI aplicado | Claude, com o Power BI Desktop fechado | A fazer |
| 3. Guia Comercial | Indicadores com barra de meta (só no faturamento), evolução com linha de meta, ranking com barras e participação, composição, insights calculados | Claude (medidas e arquivos), desenvolvedor confere | A fazer |
| 4. Demais guias | Analítico, Mapa Calor e Vendedores no mesmo padrão | Claude, guia por guia | A fazer |
| 5. Fechamento | Acessibilidade (texto alternativo e ordem de tabulação), documentação e nova versão | Claude | A fazer |

## Antes do rebrand (P1 da guia Comercial)

Entregue em 06/11/2026, antes de o rebrand ganhar nome, a partir de uma avaliação da guia Comercial:

- A faixa de indicadores virou uma medida HTML (`67 HTML Cartoes KPI`), porque o cartão nativo encolhia o texto dos SVGs para cerca de 6 px.
- A margem passou a ser comparada em pontos percentuais (`36 Margem YoY p.p.`).
- A meta passou a ser a meta comparável (`43` e `44`): só os meses com vendas, e só com filtros em que a meta vale.
- O período analisado e o aviso de dados fictícios aparecem na faixa (`55 Periodo Analisado`).

## Decisões tomadas

| Data | Decisão |
|---|---|
| 2026-11-06 | **Menu lateral com seis itens**, nesta ordem: Capa, Comercial, Analítico, Mapa Calor, Vendedores e Insights. Ocupam os seis botões da grade (y = 96 a 456). A guia Insights ainda não existe: o botão entra na Fase 2 e a guia é criada depois da Comercial. |

## Decisões em aberto

- Ordem das guias redesenhadas depois da Comercial.
- Se `41 Porcentagem Meta` passa a usar a meta comparável (pendência 13; muda números da guia Vendedores).

## Registro

| Data | Passo |
|---|---|
| 2026-11-06 | Plano em fases definido a partir de uma imagem de inspiração. Estilo aproveitado; números e elementos que não batem com os dados descartados (meta de resultado, comparação sem ano, mapa por região, insights fixos). |
| 2026-11-06 | Fase 0 entregue e aprovada: design system, tema `tema-performance-comercial.json`, grade `grade-1280x720.svg` e maquete `maquete-comercial.html`. Paleta validada para daltonismo. ADR-014. |
| 2026-11-06 | Iniciativa nomeada **Rebrand do dashboard 2026**. |
| 2026-11-06 | Itens do menu decididos: as cinco guias atuais e Insights, seis botões. |
