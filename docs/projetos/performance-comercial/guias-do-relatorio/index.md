# Guias do relatório

O relatório `Performance Comercial.Report` tem **14 guias**, listadas na ordem em que aparecem no relatório. As duas guias do vendedor, [Meu desempenho](meu-desempenho.md) e [Minha carteira](minha-carteira.md), a [Equipe](equipe.md) e a [Vendedores da equipe](vendedores-da-equipe.md), do supervisor, estão prontas; as outras duas do supervisor ainda não têm indicadores e dividem [uma página](guias-em-construcao.md).

O nome do arquivo de cada página foi escolhido pelo assunto da guia, não pelo nome de exibição, para que o endereço não quebre se a guia for renomeada.

| # | Guia | Visuais | Como se chega |
|---:|---|---:|---|
| 1 | [Capa](capa.md) | 13 | Guia visível; é a primeira ao abrir o relatório |
| 2 | [Comercial](comercial.md) | 25 | Capa e menu lateral das guias atuais |
| 3 | [Vendedores](vendedores.md) | 23 | Botão provisório de Vendedores da equipe e menu lateral das guias atuais |
| 4 | [Analítico](analitico.md) | 16 | Botão provisório de Explorar e menu lateral das guias atuais |
| 5 | [Mapa Calor](mapa-calor.md) | 18 | Botão provisório de Explorar e menu lateral das guias atuais |
| 6 | [Equipe](equipe.md) | 14 | Capa e menu lateral da perspectiva |
| 7 | [Vendedores da equipe](vendedores-da-equipe.md) | 13 | Capa e menu lateral da perspectiva |
| 8 | [Explorar](guias-em-construcao.md) | 7 | Capa e menu lateral da perspectiva |
| 9 | [Insights](guias-em-construcao.md) | 5 | Capa e menu lateral da perspectiva |
| 10 | [Meu desempenho](meu-desempenho.md) | 11 | Capa e menu lateral da perspectiva |
| 11 | [Minha carteira](minha-carteira.md) | 10 | Capa e menu lateral da perspectiva |
| 12 | [Dica de ferramenta: evolução do faturamento](dica-evolucao-faturamento.md) | 1 | Dica de ferramenta: aparece ao passar o mouse sobre visuais da guia Comercial |
| 13 | [Dica de ferramenta: gerente e vendedores](dica-gerente-vendedores.md) | 2 | Dica de ferramenta: aparece ao passar o mouse sobre visuais da guia Comercial |
| 14 | [Dica de ferramenta: tabela de vendedores](dica-tabela-vendedores.md) | 2 | Dica de ferramenta: aparece ao passar o mouse sobre visuais da guia Comercial |

São 160 visuais no total, sem contar os grupos.

## Navegação em transição

O relatório está no meio do [rebrand de 2026](../rebrand-2026.md), e a navegação ainda não foi refeita. Conferido nos arquivos do relatório em 17/12/2026:

- O menu lateral das quatro guias atuais (Comercial, Vendedores, Analítico e Mapa Calor) tem cinco botões transparentes sobre o desenho do fundo: Capa, Comercial, Vendedores, Analítico e Mapa Calor.
- As quatro guias de análise têm menus suspensos de mês, ano e unidade no cabeçalho.
- Na Capa, os oito botões de página levam às seis guias novas. A Equipe, a Vendedores da equipe e as duas do vendedor estão prontas. Na Explorar, dois botões "Ver guia atual" no cabeçalho abrem a Analítico e a Mapa Calor. As quatro guias atuais também abrem pela faixa "Visão geral" da Capa, que leva à Comercial; o menu lateral dela leva às outras três.
- O relatório não tem mais marcadores. Os botões que dependiam deles (abrir e fechar o painel de filtros, alternar as visões de cidades) continuam nas guias, sem efeito.
- O painel com os filtros das quatro guias de análise está oculto, e nenhum botão o abre.

No Power BI Desktop, as guias continuam acessíveis pela barra de guias.

## Guias ocultas

13 das 14 guias estão marcadas como **ocultas** (`HiddenInViewMode`): só a Capa aparece na barra de guias de quem lê o relatório. As quatro guias de análise (Comercial, Analítico, Mapa Calor e Vendedores) ficam ocultas na barra, mas são o conteúdo principal, e se chega a elas pelos botões. As três páginas de dica de ferramenta são ocultas por natureza.

## Problemas encontrados nos botões

Corrigidos em 05/11/2026, antes do rebrand (a situação atual está em [Navegação em transição](#navegacao-em-transicao)). Cada botão passou a seguir o padrão dos botões que já funcionavam:

- Na guia [Comercial](comercial.md), o botão "Botão desempenho on" apontava para o marcador inexistente `b665145e7737d486954d` e passou a apontar para `RankCidVisivel`, a visão do grupo em que ele está (o par simétrico, no outro grupo, aponta para `GeralCidadesTab`).
- Na guia Comercial, o botão do menu lateral com o ícone "geral" não tinha destino e passou a levar à própria guia, como nas outras guias.
