# Performance Comercial

Projeto de análise de performance comercial desenvolvido em Power BI (formato `.pbip`), versionado com Git e documentado com MkDocs. **[Veja a documentação publicada](https://ricardo-filgueiras.github.io/Performance-Comercial/)** e como ela foi construída.

---

## Descrição

Dashboard de Business Intelligence para acompanhamento de KPIs comerciais: faturamento, resultado, margem, metas, positivação de clientes e produtos, análises temporais (YoY, MoM, YTD) e performance por vendedor, produto, cidade e unidade.

O modelo semântico segue arquitetura **Star Schema** com medidas DAX organizadas por categoria e documentação técnica completa publicada via MkDocs Material.

![Capa do painel: escolha entre as perspectivas Supervisor e Vendedor, e a visão geral](docs/imagens/painel-capa.png)

| Supervisor: guia Equipe | Vendedor: guia Meu desempenho |
|---|---|
| ![Guia Equipe: indicadores, evolução do faturamento, ranking, unidades e pontos de atenção da equipe](docs/imagens/painel-equipe.png) | ![Guia Meu desempenho: indicadores, faturamento por mês, posição na equipe e carteira do vendedor](docs/imagens/painel-meu-desempenho.png) |

Imagens do [painel publicado](https://app.powerbi.com/view?r=eyJrIjoiMjdlZWIyNjgtYTY3Ny00YzZiLTk3ZWMtOWM1ODJkZDcyNzY0IiwidCI6ImVhNmIyNzRlLTE4MmYtNDc0Yy04YWMwLTQzOWM5ZTE1Yjg3ZSJ9) na versão 2026, com dados fictícios.

---

## Stack

| Camada | Tecnologia |
|---|---|
| Relatório e modelo semântico | Power BI em formato PBIP: relatório em PBIR (um `visual.json` por visual) e modelo em TMDL (um `.tmdl` por tabela) |
| Documentação | MkDocs Material |
| Gerenciador de pacotes Python | uv |
| Versionamento | Git / GitHub |
| Publicação da documentação | `mkdocs gh-deploy`, manual (a automação com GitHub Actions ainda não existe) |

---

## Estrutura de pastas

```
Performance-Comercial/
├── data/                          # Dados do painel (planilhas Excel)
│   ├── Dimensões/
│   ├── Extrações/
│   ├── Metas/
│   └── imagens/
├── docs/                          # Fonte da documentação MkDocs
│   ├── index.md                   # Entrada do portal
│   ├── changelog.md               # Changelog do portal
│   ├── metodologia/               # DataOps e versionamento com Git
│   ├── stylesheets/
│   └── projetos/
│       └── performance-comercial/ # Documentação do projeto
├── src/
│   └── projeto/
│       └── performance-comercial/ # Arquivos Power BI (PBIP)
│           ├── design-system/     # Tokens, tema, fundos e componentes HTML do rebrand
│           ├── Performance Comercial.pbip
│           ├── Performance Comercial.Report/
│           └── Performance Comercial.SemanticModel/
├── notas/                         # Diário da reescrita da documentação (fora do Git)
├── .agents/                       # Kit e skill de documentação de BI
├── mkdocs.yml                     # Configuração do MkDocs
├── pyproject.toml                 # Dependências Python (uv)
├── uv.lock
└── README.md
```

---

## Documentação

### Ver a documentação publicada

A documentação do projeto está no ar, publicada com GitHub Pages: **https://ricardo-filgueiras.github.io/Performance-Comercial/**

Ela foi escrita a partir dos arquivos do modelo e do relatório, conferida com um script de levantamento e validada com `mkdocs build --strict`. Para ver como ela é construída e mantida:

| Quero ver | Página |
|---|---|
| O que o painel resolve e para quem | [Escopo](https://ricardo-filgueiras.github.io/Performance-Comercial/projetos/performance-comercial/escopo/) |
| Cada guia do relatório | [Guias do relatório](https://ricardo-filgueiras.github.io/Performance-Comercial/projetos/performance-comercial/guias-do-relatorio/) |
| O código e as dependências das 90 medidas | [Medidas DAX](https://ricardo-filgueiras.github.io/Performance-Comercial/projetos/performance-comercial/medidas-dax/) |
| Por que o projeto é como é | [Decisões técnicas](https://ricardo-filgueiras.github.io/Performance-Comercial/projetos/performance-comercial/decisoes-tecnicas/) |
| Como trabalhar no projeto e na documentação | [Guia do desenvolvedor](https://ricardo-filgueiras.github.io/Performance-Comercial/projetos/performance-comercial/guia-do-desenvolvedor/) |
| A visão geral da documentação | [Sobre esta documentação](https://ricardo-filgueiras.github.io/Performance-Comercial/projetos/performance-comercial/readme/) |

### Rodar localmente

Requer [uv](https://docs.astral.sh/uv/) instalado.

```bash
uv run mkdocs serve
```

Acesse em `http://127.0.0.1:8000`.

### Publicar no GitHub Pages

```bash
uv run mkdocs gh-deploy
```

O comando faz o build e faz push do conteúdo estático para a branch `gh-pages` automaticamente.

---

## Como usar o projeto Power BI

1. Clone o repositório:
   ```bash
   git clone https://github.com/Ricardo-Filgueiras/Performance-Comercial.git
   ```
2. Abra o arquivo `src/projeto/performance-comercial/Performance Comercial.pbip` no **Power BI Desktop** (versão 2.146+).
3. Atualize o valor dos três parâmetros de caminho (`Caminho_Extracao`, `Caminho_Dimensoes` e `Caminho_Meta`) para a pasta `data/` da sua cópia. O passo a passo está em [Como atualizar o valor dos parâmetros](docs/projetos/performance-comercial/fontes-de-dados.md#como-atualizar-o-valor-dos-parametros).

---

## Autor

**Ricardo Filgueiras**
- LinkedIn: [ricardo-c-filgueiras](https://www.linkedin.com/in/ricardo-c-filgueiras)
- Dashboard publicado (Power BI Service): [versão 2026](https://app.powerbi.com/view?r=eyJrIjoiMjdlZWIyNjgtYTY3Ny00YzZiLTk3ZWMtOWM1ODJkZDcyNzY0IiwidCI6ImVhNmIyNzRlLTE4MmYtNDc0Yy04YWMwLTQzOWM5ZTE1Yjg3ZSJ9) (3.0.0, atual) e [versão anterior](https://app.powerbi.com/view?r=eyJrIjoiNjRlNmRhYzktODY2Yy00MTI2LWIyYTYtMDczNTFjNTkyZDMzIiwidCI6ImVhNmIyNzRlLTE4MmYtNDc0Yy04YWMwLTQzOWM5ZTE1Yjg3ZSJ9) (2.1.0)

---

## Licença

MIT — veja o arquivo [LICENSE](LICENSE) para detalhes.
