# Sobre esta documentação

Esta documentação descreve o painel **Performance Comercial** a partir dos arquivos do projeto PBIP em `src/projeto/performance-comercial/`. Ela fica no mesmo repositório que o painel, então o histórico das duas coisas é um só.

O Performance Comercial é um projeto de **portfólio**, com dados fictícios. Acompanha faturamento, margem, resultado, comissão e metas por período, produto, cliente, cidade, unidade e vendedor.

O que não dá para saber pelos arquivos está marcado como pendência e reunido em [Pendências](pendencias.md).

![Capa do painel: escolha entre as perspectivas Supervisor e Vendedor, e a visão geral](../../imagens/painel-capa.png)

<div class="grid" markdown>

![Guia Equipe: indicadores, evolução do faturamento, ranking, unidades e pontos de atenção da equipe](../../imagens/painel-equipe.png)

![Guia Meu desempenho: indicadores, faturamento por mês, posição na equipe e carteira do vendedor](../../imagens/painel-meu-desempenho.png)

</div>

Imagens da versão 2026 (3.0.0) do painel publicado: a Capa, a guia Equipe do supervisor e a guia Meu desempenho do vendedor.

## O projeto em números

| Item | Quantidade |
|---|---|
| Tabelas | 11: 2 fatos (`fVendas`, `fMetas`), 7 dimensões e 2 auxiliares (`_Medidas`, `zMetricas`) |
| Relacionamentos | 10 (9 ativos e 1 inativo) |
| Medidas DAX | 90 |
| Guias do relatório | 14: a Capa, 4 do supervisor, 2 do vendedor, 4 da visão geral e 3 dicas de ferramenta |
| Período dos dados | Vendas de jan/2018 a abr/2021; metas de 2018 a 2021 |
| Formato dos dados | Planilhas Excel, na pasta `data/` do repositório |

Os números vêm do script de levantamento, rodado sobre o projeto em 17/12/2026.

## Links

- **Painel publicado** no Power BI Service:
    - [Versão 2026](https://app.powerbi.com/view?r=eyJrIjoiMjdlZWIyNjgtYTY3Ny00YzZiLTk3ZWMtOWM1ODJkZDcyNzY0IiwidCI6ImVhNmIyNzRlLTE4MmYtNDc0Yy04YWMwLTQzOWM5ZTE1Yjg3ZSJ9) (3.0.0, atual): Capa com as perspectivas supervisor e vendedor.
    - [Versão anterior](https://app.powerbi.com/view?r=eyJrIjoiNjRlNmRhYzktODY2Yy00MTI2LWIyYTYtMDczNTFjNTkyZDMzIiwidCI6ImVhNmIyNzRlLTE4MmYtNDc0Yy04YWMwLTQzOWM5ZTE1Yjg3ZSJ9) (2.1.0): as guias por tipo de análise, antes do rebrand.
- **Repositório:** [Performance-Comercial no GitHub](https://github.com/Ricardo-Filgueiras/Performance-Comercial)
- **Autor:** Ricardo Filgueiras, no [LinkedIn](https://www.linkedin.com/in/ricardo-c-filgueiras)

## Termos usados

- **Página:** uma página desta documentação.
- **Guia:** uma aba do relatório no Power BI.

## Se você procura…

| Procura | Veja |
|---|---|
| O que o painel resolve e para quem | [Escopo](escopo.md) |
| Como usar o painel no dia a dia | [Como usar](como-usar.md) |
| Como se calcula cada indicador | [Regras de negócio](regras-de-negocio.md) |
| O que tem em cada aba do relatório | [Guias do relatório](guias-do-relatorio/index.md) |
| Tabelas, colunas e relacionamentos | [Modelo de dados](modelo-de-dados.md) |
| O código de uma medida | [Medidas DAX](medidas-dax/index.md) |
| De onde vêm os dados e quando atualizam | [Fontes de dados](fontes-de-dados.md) |
| Como abrir o projeto depois de clonar | [Como atualizar o valor dos parâmetros](fontes-de-dados.md#como-atualizar-o-valor-dos-parametros) |
| Por que algo foi feito de certo jeito | [Decisões técnicas](decisoes-tecnicas.md) |
| Como trabalhar no projeto | [Guia do desenvolvedor](guia-do-desenvolvedor.md) |
| O que ainda está em aberto | [Pendências](pendencias.md) |
| O que mudou e quando | [Changelog](changelog.md) |
| Medidas sem uso e versões anteriores da documentação | [Arquivo](arquivo/index.md) |

## Por que DataOps neste projeto

O projeto é versionado com Git desde 22/10/2025, e o modelo e o relatório estão no formato PBIP, que guarda tudo em arquivos de texto. Isso permite tratar a documentação como código: ela fica no mesmo repositório, muda junto com o modelo e pode ser conferida contra ele.

Antes desta reescrita, o projeto tinha seis páginas de documentação (versão 2.0, de 30/01/2026). As contagens estavam certas, mas a conferência com os arquivos do modelo encontrou diferenças, como colunas citadas que não existem e exemplos de valores que não estão nos dados. A documentação atual foi escrita a partir dos arquivos do modelo e do relatório, com um script de levantamento para conferir contagens e dependências, e o `mkdocs build --strict` impede que uma página fique fora do menu ou com link quebrado.

O histórico da documentação anterior continua disponível no Git. A metodologia está em [DataOps](../../metodologia/dataops.md) e [Versionamento com Git](../../metodologia/versionamento-git.md).
