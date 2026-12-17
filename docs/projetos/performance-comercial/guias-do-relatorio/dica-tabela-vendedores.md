# Dica de ferramenta: tabela de vendedores

## Para que serve

Dica de ferramenta das cidades e dos produtos da guia [Comercial](comercial.md): lista os vendedores com faturamento e margem (*deduzido dos visuais*).

## Como ler

- Uma tabela com vendedor, faturamento e margem. A porcentagem da meta saiu em 17/12/2026: a meta é por vendedor e mês, e não existe por cidade ou produto.
- A página tem um filtro fixo por `dCalendario[Mes-Ano]`.

## Navegação

Dica de ferramenta: não tem navegação. Aparece quando o mouse passa sobre um visual da guia [Comercial](comercial.md).

??? info "Detalhes técnicos"

    | Propriedade | Valor |
    |---|---|
    | Nome de exibição | TooltiposTabela |
    | Ordem no relatório | 14 de 14 |
    | Oculta | sim (`HiddenInViewMode`) |
    | Tipo | dica de ferramenta |
    | Tamanho | 430 × 450 |
    | Identificador | `268e7edaf0b9edd4e1db` |
    | Visuais | 2 (mais 0 grupos) |

    **Tipos de visual:** `actionButton` (1), `tableEx` (1).

    **Medidas usadas:** [`01 Faturamento`](../medidas-dax/01-principais.md#01-faturamento), [`10 Margem`](../medidas-dax/01-principais.md#10-margem).

    **Colunas usadas:**

    | Tabela | Colunas |
    |---|---|
    | `dVendedores` | `Vendedor` |

    **Regras específicas da guia:** filtro de página fixo por `dCalendario[Mes-Ano]`.
