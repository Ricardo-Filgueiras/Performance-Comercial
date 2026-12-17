# Analítico

## Para que serve

Detalhamento dos números em uma matriz, para consulta linha a linha por cidade, estado, subcategoria e unidade (*deduzido dos visuais*).

## Como ler

- Uma **matriz** com as dimensões cidade, estado, subcategoria e unidade e sete indicadores: abatimento, faturamento, margem, positivação de clientes, positivação de produtos, quantidade de vendas e resultado.
- **Filtros:** mês, ano e unidade, em menus suspensos no cabeçalho. Os mesmos três, mais vendedor e forma de pagamento, também ficam num painel hoje oculto, sem botão que o abra (ver [Navegação em transição](index.md#navegacao-em-transicao)).

## Navegação

| Botão | Destino |
|---|---|
| Botão de fechar o painel de filtros | sem efeito: o marcador que ele usava não existe mais |

O menu lateral tem cinco botões, para [Capa](capa.md), [Comercial](comercial.md), [Vendedores](vendedores.md), [Analítico](analitico.md) e [Mapa Calor](mapa-calor.md).

??? info "Detalhes técnicos"

    | Propriedade | Valor |
    |---|---|
    | Nome de exibição | Analítico |
    | Ordem no relatório | 4 de 14 |
    | Oculta | sim (`HiddenInViewMode`) |
    | Tipo | página |
    | Tamanho | 1280 × 720 |
    | Identificador | `91dc89d8077e5d4c9ee1` |
    | Visuais | 16 (mais 1 grupos) |

    **Tipos de visual:** `slicer` (8), `actionButton` (6), `group` (1), `image` (1), `pivotTable` (1).

    **Medidas usadas:** [`01 Faturamento`](../medidas-dax/01-principais.md#01-faturamento), [`08 Abatimento`](../medidas-dax/01-principais.md#08-abatimento), [`09 Resultado`](../medidas-dax/01-principais.md#09-resultado), [`10 Margem`](../medidas-dax/01-principais.md#10-margem), [`11 Qtde Vendas`](../medidas-dax/01-principais.md#11-qtde-vendas), [`12 Positivação Clientes`](../medidas-dax/01-principais.md#12-positivacao-clientes), [`13 Positivação Produtos`](../medidas-dax/01-principais.md#13-positivacao-produtos).

    **Colunas usadas:**

    | Tabela | Colunas |
    |---|---|
    | `dCalendario` | `Ano`, `Nome do Mês` |
    | `dClientes` | `Cidade`, `Estado` |
    | `dPagamento` | `Forma de Pagamento` |
    | `dProdutos` | `Subcategoria` |
    | `dUnidades` | `Unidade` |
    | `dVendedores` | `Vendedor` |

    **Regras específicas da guia:** segmentações de dados (filtros) por `Ano`, `Forma de Pagamento`, `Nome do Mês`, `Unidade`, `Vendedor`.
