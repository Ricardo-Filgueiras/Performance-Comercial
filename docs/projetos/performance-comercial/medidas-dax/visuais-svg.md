<!-- pasta: .Visuais SVG -->
# .Visuais SVG

<!-- gerado:inicio resumo -->
Medidas da pasta de exibição `.Visuais SVG`: **31**. Veja o [catálogo](index.md) para as outras pastas.
<!-- gerado:fim resumo -->

## 60 SVG Cartao Faturamento v1

**Fora da guia Comercial desde 06/11/2026; em uso na guia Vendedores.** O cartão da Comercial que mostrava esta imagem foi trocado pela faixa de KPIs em HTML, desenhada pela [`67 HTML Cartoes KPI`](#67-html-cartoes-kpi). A medida continua no modelo; a versão atual desenha duas linhas em 219 × 38, conforme a descrição do modelo abaixo.

<!-- gerado:inicio medida:60 SVG Cartao Faturamento v1 -->
- **Tabela:** `_Medidas`
- **Formato:** padrão
- **Usada nas guias:** nenhum visual
- **Depende de:** [`23 Faturamento YoY %`](02-temporais.md#23-faturamento-yoy), [`44 Porcentagem Meta Comparavel`](01-principais.md#44-porcentagem-meta-comparavel)
- **É usada por:** nenhuma medida

```dax
-- A comparação com o ano anterior só é mostrada com um ano no filtro
VAR _umAno = HASONEVALUE( dCalendario[Ano] )
VAR _percent = IF( _umAno, [23 Faturamento YoY %] )
VAR _pctMeta = [44 Porcentagem Meta Comparavel]
-- Cores em rgb(): o caractere # quebraria a imagem data:image/svg+xml
VAR _cor =
    SWITCH( TRUE(), _percent > 0, "rgb(26,127,55)", _percent < 0, "rgb(207,34,46)", "rgb(75,85,99)" )
VAR _seta = SWITCH( TRUE(), _percent > 0, "▲ ", _percent < 0, "▼ ", "" )
VAR _linha1 =
    SWITCH(
        TRUE(),
        NOT _umAno, "Escolha um ano para comparar",
        ISBLANK( _percent ), "Sem ano anterior",
        _seta & FORMAT( _percent, "+0.0 %;-0.0 %;0.0 %" ) & " vs. ano anterior"
    )
VAR _corMeta =
    SWITCH(
        TRUE(),
        ISBLANK( _pctMeta ), "rgb(95,107,122)",
        _pctMeta >= 1, "rgb(26,127,55)",
        _pctMeta >= 0.9, "rgb(138,92,0)",
        "rgb(207,34,46)"
    )
VAR _linha2 =
    IF( ISBLANK( _pctMeta ), "Meta: não se aplica a este filtro", "Meta: " & FORMAT( _pctMeta, "0.0 %" ) & " atingida" )
RETURN
    "data:image/svg+xml,<svg viewBox='0 0 219 38' fill='none' xmlns='http://www.w3.org/2000/svg'>"
        & "<g font-family='Segoe UI' text-anchor='start'>"
        & "<text x='1' y='14' fill='" & _cor & "' font-size='13' font-weight='600'>" & _linha1 & "</text>"
        & "<text x='1' y='32' fill='" & _corMeta & "' font-size='11'>" & _linha2 & "</text>"
        & "</g></svg>"
```
<!-- gerado:fim medida:60 SVG Cartao Faturamento v1 -->

## 61 SVG Cartao Margem v1

**Fora da guia Comercial desde 06/11/2026; em uso na guia Vendedores.** O cartão da Comercial que mostrava esta imagem foi trocado pela faixa de KPIs em HTML, desenhada pela [`67 HTML Cartoes KPI`](#67-html-cartoes-kpi). A medida continua no modelo; a versão atual desenha duas linhas em 219 × 38, conforme a descrição do modelo abaixo.

<!-- gerado:inicio medida:61 SVG Cartao Margem v1 -->
- **Tabela:** `_Medidas`
- **Formato:** padrão
- **Usada nas guias:** nenhum visual
- **Depende de:** [`26 Margem LY`](02-temporais.md#26-margem-ly), [`36 Margem YoY p.p.`](02-temporais.md#36-margem-yoy-pp)
- **É usada por:** nenhuma medida

```dax
-- A comparação com o ano anterior só é mostrada com um ano no filtro
VAR _umAno = HASONEVALUE( dCalendario[Ano] )
VAR _pp = IF( _umAno, [36 Margem YoY p.p.] )
VAR _ly = IF( _umAno, [26 Margem LY] )
-- Cores em rgb(): o caractere # quebraria a imagem data:image/svg+xml
VAR _cor =
    SWITCH( TRUE(), _pp > 0, "rgb(26,127,55)", _pp < 0, "rgb(207,34,46)", "rgb(75,85,99)" )
VAR _seta = SWITCH( TRUE(), _pp > 0, "▲ ", _pp < 0, "▼ ", "" )
VAR _linha1 =
    SWITCH(
        TRUE(),
        NOT _umAno, "Escolha um ano para comparar",
        ISBLANK( _pp ), "Sem ano anterior",
        _seta & FORMAT( _pp, "+0.00;-0.00;0.00" ) & " p.p. vs. ano anterior"
    )
VAR _linha2 = IF( ISBLANK( _ly ), "", "Ano anterior: " & FORMAT( _ly, "0.00 %" ) )
RETURN
    "data:image/svg+xml,<svg viewBox='0 0 219 38' fill='none' xmlns='http://www.w3.org/2000/svg'>"
        & "<g font-family='Segoe UI' text-anchor='start'>"
        & "<text x='1' y='14' fill='" & _cor & "' font-size='13' font-weight='600'>" & _linha1 & "</text>"
        & "<text x='1' y='32' fill='rgb(75,85,99)' font-size='11'>" & _linha2 & "</text>"
        & "</g></svg>"
```
<!-- gerado:fim medida:61 SVG Cartao Margem v1 -->

## 62 SVG Cartao Resultado v1

**Fora da guia Comercial desde 06/11/2026; em uso na guia Vendedores.** O cartão da Comercial que mostrava esta imagem foi trocado pela faixa de KPIs em HTML, desenhada pela [`67 HTML Cartoes KPI`](#67-html-cartoes-kpi). A medida continua no modelo; a versão atual desenha duas linhas em 219 × 38, conforme a descrição do modelo abaixo.

<!-- gerado:inicio medida:62 SVG Cartao Resultado v1 -->
- **Tabela:** `_Medidas`
- **Formato:** padrão
- **Usada nas guias:** nenhum visual
- **Depende de:** [`30 Resultado LY`](02-temporais.md#30-resultado-ly), [`31 Resultado YoY %`](02-temporais.md#31-resultado-yoy)
- **É usada por:** nenhuma medida

```dax
-- A comparação com o ano anterior só é mostrada com um ano no filtro
VAR _umAno = HASONEVALUE( dCalendario[Ano] )
VAR _percent = IF( _umAno, [31 Resultado YoY %] )
VAR _ly = IF( _umAno, [30 Resultado LY] )
-- Cores em rgb(): o caractere # quebraria a imagem data:image/svg+xml
VAR _cor =
    SWITCH( TRUE(), _percent > 0, "rgb(26,127,55)", _percent < 0, "rgb(207,34,46)", "rgb(75,85,99)" )
VAR _seta = SWITCH( TRUE(), _percent > 0, "▲ ", _percent < 0, "▼ ", "" )
VAR _linha1 =
    SWITCH(
        TRUE(),
        NOT _umAno, "Escolha um ano para comparar",
        ISBLANK( _percent ), "Sem ano anterior",
        _seta & FORMAT( _percent, "+0.0 %;-0.0 %;0.0 %" ) & " vs. ano anterior"
    )
VAR _lyTexto =
    SWITCH(
        TRUE(),
        ABS( _ly ) >= 1E9, FORMAT( _ly / 1E9, "0.00" ) & " bi",
        ABS( _ly ) >= 1E6, FORMAT( _ly / 1E6, "0.0" ) & " mi",
        FORMAT( _ly / 1E3, "0" ) & " mil"
    )
VAR _linha2 = IF( ISBLANK( _ly ), "", "Ano anterior: R$ " & _lyTexto )
RETURN
    "data:image/svg+xml,<svg viewBox='0 0 219 38' fill='none' xmlns='http://www.w3.org/2000/svg'>"
        & "<g font-family='Segoe UI' text-anchor='start'>"
        & "<text x='1' y='14' fill='" & _cor & "' font-size='13' font-weight='600'>" & _linha1 & "</text>"
        & "<text x='1' y='32' fill='rgb(75,85,99)' font-size='11'>" & _linha2 & "</text>"
        & "</g></svg>"
```
<!-- gerado:fim medida:62 SVG Cartao Resultado v1 -->

## 63 SVG Cartao Comissao v1

Desenha, em SVG, a variação da comissão contra o ano anterior (`34 Comissao YoY %`), com seta e cor. *(descrição deduzida do código)*

<!-- gerado:inicio medida:63 SVG Cartao Comissao v1 -->
- **Tabela:** `_Medidas`
- **Formato:** padrão
- **Usada nas guias:** nenhum visual
- **Depende de:** [`34 Comissao YoY %`](02-temporais.md#34-comissao-yoy)
- **É usada por:** nenhuma medida

```dax
VAR _percent = [34 Comissao YoY %]
VAR _format = FORMAT( _percent + 0 , " +0.00 %; -0.00 %; -")
VAR _seta = 
SWITCH(
    TRUE(),
    _percent > 0 , "▲",
    _percent < 0 , "▼",
    " - "
)
VAR _cor_seta = 
SWITCH(
    TRUE(),
    _percent > 0 , "rgb(26,127,55)",
    _percent < 0 , "rgb(207,34,46)",
    "rgb(75,85,99)"
)

VAR _text =
    "data:image/svg+xml,
    <svg  viewBox='0 0 190 50' fill='none' xmlns='http://www.w3.org/2000/svg'>
        <g id='varia&#195;&#167;&#195;&#163;o'>
            <text id='rot_cat' fill='rgb(75,85,99)' xml:space='preserve' style='white-space: pre' font-family='Segoe UI' font-size='12' font-weight='400' letter-spacing='0em'>
                <tspan x='88' y='40.9688'>Vs. Ano Anterior</tspan>
            </text>
            <text id='rot_dados' fill='"& _cor_seta &"' xml:space='preserve' style='white-space: pre' font-family='Segoe UI' font-size='14' font-weight='600' letter-spacing='0em'>
                <tspan x='88' y='21.2969'>"& _format &"</tspan>
            </text>
            <text id='seta' fill='"& _cor_seta &"' xml:space='preserve' style='white-space: pre' font-family='Segoe UI' font-size='14' font-weight='600' letter-spacing='0em'>
                <tspan x='68' y='31.2969'>"& _seta &"</tspan>
            </text>
        </g>
    </svg>
    "

RETURN 
    _text
```
<!-- gerado:fim medida:63 SVG Cartao Comissao v1 -->

## 64 SVG Tabela HTML Content Lite v1

Desenha, em SVG, uma linha de tabela por cidade, com o faturamento abreviado e a variação da margem contra o ano anterior, nas cores do tema claro. Os textos trocam de lado ao passar o mouse.

<!-- gerado:inicio medida:64 SVG Tabela HTML Content Lite v1 -->
- **Tabela:** `_Medidas`
- **Formato:** padrão
- **Usada nas guias:** [Comercial ](../guias-do-relatorio/comercial.md)
- **Depende de:** [`27 Margem YoY %`](02-temporais.md#27-margem-yoy), [`51 Faturamento formatação de texto`](03-formatacoes.md#51-faturamento-formatacao-de-texto)
- **É usada por:** nenhuma medida

```dax
VAR _cidade = SELECTEDVALUE( dClientes[Cidade] )

VAR _valor = [51 Faturamento formatação de texto]

VAR _margem = FORMAT(  [27 Margem YoY %], "#.0 %")
-----------------------------------
--- Formatação                 ----
-----------------------------------
var __cor_fonte =  "#111827"

VAR _cores = 
SWITCH(
    TRUE(),
    [27 Margem YoY %] > 0 , "#1A7F37",
    [27 Margem YoY %] < 0 , "#CF222E",
    "#4B5563"
)

RETURN
    "
    <svg style='display:block;margin:0 auto' width='255' height='79' viewBox='0 0 255 65' fill='none' xmlns='http://www.w3.org/2000/svg'>

        <defs>
            <style>
                #txt_margem, #txt_cidade, #txt_faturamento  {
                    transition: .7s
                }
                

                svg:hover #txt_faturamento  {
                    transform: translateX( -126px)
                }
                svg:hover #txt_cidade {
                    transform: translateX(126px)
                }
                svg:hover  #txt_margem {
                    transform: translateX( -126px)
                }

            </style>
        </defs>

        <g id='tabela_cidades'>
            <line id='divisor' x1='127.5' y1='14' x2='127.5' y2='50' stroke='#101828' stroke-opacity='0.15'/>
            <text id='txt_cidade' fill='"& __cor_fonte &"' font-family='Segoe UI' font-size='11' font-weight='600'>
                <tspan x='28' y='34.0547'> " & _cidade & " </tspan>
            </text>
            <text id='txt_faturamento' fill='"& __cor_fonte &"' font-family='Segoe UI' font-size='15' font-weight='600'>
                <tspan x='155' y='26.2109'> R$ "& _valor &" </tspan>
            </text>
            <text id='txt_margem' fill='"& _cores &"' font-family='Segoe UI' font-size='15' font-weight='600'>
                <tspan x='155' y='53.2109'> "& _margem &" </tspan>
            </text>
        </g>
    </svg>
    "
```
<!-- gerado:fim medida:64 SVG Tabela HTML Content Lite v1 -->

## 65 SVG Percentual Meta Velocimetro

Medida de nome "velocímetro", cuja expressão é apenas o valor `1`. *(descrição deduzida do código)*

- **Observação:** O formato de exibição é `0` e a expressão é o valor fixo `1`.

<!-- gerado:inicio medida:65 SVG Percentual Meta Velocimetro -->
- **Tabela:** `_Medidas`
- **Formato:** `0`
- **Usada nas guias:** nenhum visual
- **Depende de:** nenhuma medida
- **É usada por:** nenhuma medida

```dax
1
```
<!-- gerado:fim medida:65 SVG Percentual Meta Velocimetro -->

## 66 Meta Cor

Cor da meta conforme o percentual atingido: verde a partir de 60%, vermelho abaixo de 10% e cinza entre os dois. Sem uso desde a troca do velocímetro da guia Vendedores pelo anel em HTML, que aplica os mesmos limites no próprio código. *(descrição deduzida do código)*

- **Regra de negócio:** [Metas](../regras-de-negocio.md#metas)

<!-- gerado:inicio medida:66 Meta Cor -->
- **Tabela:** `_Medidas`
- **Formato:** padrão
- **Usada nas guias:** nenhum visual
- **Depende de:** [`41 Porcentagem Meta`](01-principais.md#41-porcentagem-meta)
- **É usada por:** nenhuma medida

```dax
SWITCH(
    TRUE(),
    [41 Porcentagem Meta] >= 0.6, "green",
    [41 Porcentagem Meta] < 0.10 , "red",
    "grey"
)
```
<!-- gerado:fim medida:66 Meta Cor -->

## 67 HTML Cartoes KPI

HTML da faixa de KPIs da guia Comercial, para o visual HTML Content (lite): faturamento, resultado e margem, cada um com a comparação contra o ano anterior (só com um ano no filtro), a meta comparável no faturamento e o período analisado. Os tamanhos de fonte são em px reais.

<!-- gerado:inicio medida:67 HTML Cartoes KPI -->
- **Tabela:** `_Medidas`
- **Formato:** padrão
- **Usada nas guias:** [Comercial ](../guias-do-relatorio/comercial.md)
- **Depende de:** [`01 Faturamento`](01-principais.md#01-faturamento), [`09 Resultado`](01-principais.md#09-resultado), [`10 Margem`](01-principais.md#10-margem), [`23 Faturamento YoY %`](02-temporais.md#23-faturamento-yoy), [`26 Margem LY`](02-temporais.md#26-margem-ly), [`30 Resultado LY`](02-temporais.md#30-resultado-ly), [`31 Resultado YoY %`](02-temporais.md#31-resultado-yoy), [`36 Margem YoY p.p.`](02-temporais.md#36-margem-yoy-pp), [`44 Porcentagem Meta Comparavel`](01-principais.md#44-porcentagem-meta-comparavel), [`55 Periodo Analisado`](04-auxiliares.md#55-periodo-analisado)
- **É usada por:** nenhuma medida

```dax
VAR _umAno = HASONEVALUE( dCalendario[Ano] )
-- Valores
VAR _fat = [01 Faturamento]
VAR _res = [09 Resultado]
VAR _mg = [10 Margem]
VAR _fatP = IF( _umAno, [23 Faturamento YoY %] )
VAR _resP = IF( _umAno, [31 Resultado YoY %] )
VAR _resLY = IF( _umAno, [30 Resultado LY] )
VAR _mgPP = IF( _umAno, [36 Margem YoY p.p.] )
VAR _mgLY = IF( _umAno, [26 Margem LY] )
VAR _meta = [44 Porcentagem Meta Comparavel]
VAR _periodo = [55 Periodo Analisado]
-- Cores
VAR _verde = "#1A7F37"
VAR _vermelho = "#CF222E"
VAR _amarelo = "#8A5C00"
VAR _neutro = "#4B5563"
VAR _apagado = "#5F6B7A"
-- Textos de valor
VAR _fatTxt =
    SWITCH( TRUE(), ABS( _fat ) >= 1E9, FORMAT( _fat / 1E9, "0.00" ) & " bi", ABS( _fat ) >= 1E6, FORMAT( _fat / 1E6, "0.0" ) & " mi", FORMAT( _fat / 1E3, "0" ) & " mil" )
VAR _resTxt =
    SWITCH( TRUE(), ABS( _res ) >= 1E9, FORMAT( _res / 1E9, "0.00" ) & " bi", ABS( _res ) >= 1E6, FORMAT( _res / 1E6, "0.0" ) & " mi", FORMAT( _res / 1E3, "0" ) & " mil" )
VAR _resLYTxt =
    SWITCH( TRUE(), ABS( _resLY ) >= 1E9, FORMAT( _resLY / 1E9, "0.00" ) & " bi", ABS( _resLY ) >= 1E6, FORMAT( _resLY / 1E6, "0.0" ) & " mi", FORMAT( _resLY / 1E3, "0" ) & " mil" )
-- Linha de comparação: seta, valor e cor
VAR _cmpFat =
    SWITCH(
        TRUE(),
        NOT _umAno, "<span style='color:" & _neutro & "'>Escolha um ano para comparar</span>",
        ISBLANK( _fatP ), "<span style='color:" & _neutro & "'>Sem ano anterior</span>",
        "<span style='color:" & IF( _fatP >= 0, _verde, _vermelho ) & "'>" & IF( _fatP >= 0, "▲ ", "▼ " ) & FORMAT( _fatP, "+0.0 %;-0.0 %" ) & " vs. ano anterior</span>"
    )
VAR _cmpRes =
    SWITCH(
        TRUE(),
        NOT _umAno, "<span style='color:" & _neutro & "'>Escolha um ano para comparar</span>",
        ISBLANK( _resP ), "<span style='color:" & _neutro & "'>Sem ano anterior</span>",
        "<span style='color:" & IF( _resP >= 0, _verde, _vermelho ) & "'>" & IF( _resP >= 0, "▲ ", "▼ " ) & FORMAT( _resP, "+0.0 %;-0.0 %" ) & " vs. ano anterior</span>"
    )
VAR _cmpMg =
    SWITCH(
        TRUE(),
        NOT _umAno, "<span style='color:" & _neutro & "'>Escolha um ano para comparar</span>",
        ISBLANK( _mgPP ), "<span style='color:" & _neutro & "'>Sem ano anterior</span>",
        "<span style='color:" & IF( _mgPP >= 0, _verde, _vermelho ) & "'>" & IF( _mgPP >= 0, "▲ ", "▼ " ) & FORMAT( _mgPP, "+0.00;-0.00" ) & " p.p. vs. ano anterior</span>"
    )
-- Linha de detalhe
VAR _detFat =
    IF(
        ISBLANK( _meta ),
        "<span style='color:" & _apagado & "'>Meta: não se aplica a este filtro</span>",
        "<span style='color:" & SWITCH( TRUE(), _meta >= 1, _verde, _meta >= 0.9, _amarelo, _vermelho ) & "'>Meta: " & FORMAT( _meta, "0.0 %" ) & " atingida</span>"
    )
VAR _detRes = IF( ISBLANK( _resLY ), "&nbsp;", "Ano anterior: R$ " & _resLYTxt )
VAR _detMg = IF( ISBLANK( _mgLY ), "&nbsp;", "Ano anterior: " & FORMAT( _mgLY, "0.00 %" ) )
-- Blocos
VAR _bloco = "<div style='flex:1;padding:0 14px;border-left:1px solid rgba(16,24,40,.08)'>"
VAR _rot = "<div style='font-size:13px;font-weight:300;color:#4B5563'>"
VAR _val = "<div style='font-size:26px;font-weight:600;line-height:32px;color:#111827'>"
VAR _cmp = "<div style='font-size:13px;font-weight:600;margin-top:2px'>"
VAR _det = "<div style='font-size:12px;color:#4B5563;margin-top:2px'>"
RETURN
    "<div style='font-family:Segoe UI,sans-serif;color:#111827;height:100%;box-sizing:border-box;padding:0 4px'>"
        & "<div style='font-size:11px;color:" & _apagado & ";text-align:right;padding:0 14px'>" & _periodo & "</div>"
        & "<div style='display:flex'>"
        & "<div style='flex:1;padding:0 14px'>" & _rot & "Faturamento</div>" & _val & "R$ " & _fatTxt & "</div>" & _cmp & _cmpFat & "</div>" & _det & _detFat & "</div></div>"
        & _bloco & _rot & "Resultado</div>" & _val & "R$ " & _resTxt & "</div>" & _cmp & _cmpRes & "</div>" & _det & _detRes & "</div></div>"
        & _bloco & _rot & "Margem</div>" & _val & FORMAT( _mg, "0.00 %" ) & "</div>" & _cmp & _cmpMg & "</div>" & _det & _detMg & "</div></div>"
        & "</div></div>"
```
<!-- gerado:fim medida:67 HTML Cartoes KPI -->

## 68 HTML Anel Meta

HTML do anel de atingimento da meta da guia Vendedores, para o visual HTML Content (lite). Mostra o percentual no centro e, embaixo, o faturamento e a meta em milhões. A cor segue os limites da [`66 Meta Cor`](#66-meta-cor): verde a partir de 60%, vermelho abaixo de 10% e cinza entre os dois. O anel enche até 100%, e o número mostra o valor real, mesmo acima de 100%. Sem meta no filtro, mostra "Sem meta no filtro". As cores vêm do [design system](../design-system.md#medidas-html-e-os-tokens), no tema escuro, enquanto a guia não é redesenhada. Substituiu em 08/12/2026 o velocímetro feito com o visual personalizado PureViz.

<!-- gerado:inicio medida:68 HTML Anel Meta -->
- **Tabela:** `_Medidas`
- **Formato:** padrão
- **Usada nas guias:** [Vendedores](../guias-do-relatorio/vendedores.md)
- **Depende de:** [`01 Faturamento`](01-principais.md#01-faturamento), [`40 Meta`](01-principais.md#40-meta), [`41 Porcentagem Meta`](01-principais.md#41-porcentagem-meta)
- **É usada por:** nenhuma medida

```dax
VAR _p = [41 Porcentagem Meta]
VAR _fat = [01 Faturamento]
VAR _meta = [40 Meta]
-- Mesmos limites da medida 66 Meta Cor
VAR _estado = SWITCH( TRUE(), ISBLANK( _p ), "", _p >= 0.6, "pos", _p < 0.1, "neg", "" )
VAR _circ = 364.42
VAR _arco = FORMAT( MIN( MAX( _p, 0 ), 1 ) * _circ, "0.00", "en-US" )
-- CSS gerado de tokens.json (tema claro)
VAR _css = "<style>.am{--trilho:#EBEEF2;--texto:#111827;--texto-2:#4B5563;--texto-3:#5F6B7A;--positivo:#1A7F37;--negativo:#CF222E;--neutro:#3987E5;font-family:'Segoe UI', wf_segoe-ui_normal, helvetica, arial, sans-serif;color:var(--texto);height:100%;display:flex;flex-direction:column;align-items:center;justify-content:center;gap:6px;box-sizing:border-box;text-align:center}.am-rot{font-size:13px;color:var(--texto-2)}.am-centro{position:relative;display:grid;place-items:center;animation:am-sobe 400ms cubic-bezier(.2,.8,.2,1) both}.am svg{display:block;transform:rotate(-90deg)}.am-trilho{fill:none;stroke:var(--trilho)}.am-valor{fill:none;stroke:var(--neutro);stroke-linecap:round}.am.pos .am-valor{stroke:var(--positivo)}.am.neg .am-valor{stroke:var(--negativo)}.am-centro b{position:absolute;font-size:26px;font-weight:600;line-height:1}.am-det{font-size:12px;color:var(--texto-3)}@keyframes am-sobe{from{opacity:0;transform:translateY(4px)}to{opacity:1;transform:none}}@media (prefers-reduced-motion:reduce){.am-centro{animation:none}}</style>"
RETURN
    IF(
        ISBLANK( _meta ),
        _css & "<div class='am'><span class='am-rot'>Sem meta no filtro</span></div>",
        _css
            & "<div class='am " & _estado & "'><span class='am-rot'>Atingimento da meta</span>"
            & "<div class='am-centro'><svg width='132' height='132'>"
            & "<circle class='am-trilho' cx='66' cy='66' r='58' stroke-width='12'/>"
            & "<circle class='am-valor' cx='66' cy='66' r='58' stroke-width='12' stroke-dasharray='" & _arco & " 364.42'/>"
            & "</svg><b>" & FORMAT( _p, "0%" ) & "</b></div>"
            & "<span class='am-det'>R$ " & FORMAT( _fat / 1E6, "#,0.0" ) & " mi de R$ " & FORMAT( _meta / 1E6, "#,0.0" ) & " mi</span></div>"
    )
```
<!-- gerado:fim medida:68 HTML Anel Meta -->

## 69 HTML - Visual 03 - Comerical - Medida

Rosca do faturamento por gerente da guia Comercial, em HTML (design system 2026, tema claro): total no centro e legenda com percentual e valor. Respeita os filtros da página e se ajusta ao tamanho do visual. Só leitura: clicar numa fatia não filtra a guia.

<!-- gerado:inicio medida:69 HTML - Visual 03 - Comerical - Medida -->
- **Tabela:** `_Medidas`
- **Formato:** padrão
- **Usada nas guias:** [Comercial ](../guias-do-relatorio/comercial.md)
- **Depende de:** [`01 Faturamento`](01-principais.md#01-faturamento)
- **É usada por:** nenhuma medida

```dax
-- Rosca de faturamento por gerente (só leitura: não filtra a guia ao clicar)
-- Cores de design-system/tokens.json, tema claro (cat-1 a cat-8)
VAR _cores = "--texto:#111827;--texto-2:#4B5563;--borda:rgba(16,24,40,.08);--trilho:#EBEEF2;--cat-1:#3987E5;--cat-2:#D95926;--cat-3:#199E70;--cat-4:#9085E9;--cat-5:#D55181;--cat-6:#C98500;--cat-7:#64748B;--cat-8:#0E7490;"

-- Dados: só gerentes com faturamento no filtro atual
VAR _dados =
    FILTER(
        ADDCOLUMNS(
            VALUES( dVendedores[Gerente] ),
            "@nome", SUBSTITUTE( SUBSTITUTE( SUBSTITUTE( COALESCE( dVendedores[Gerente], "Sem gerente" ), "&", "&amp;" ), "<", "&lt;" ), "'", "&#39;" ),
            "@fat", [01 Faturamento]
        ),
        [@fat] > 0
    )
VAR _total = SUMX( _dados, [@fat] )
VAR _qtd = COUNTROWS( _dados )
-- Espaço entre as fatias, em % da volta; com uma fatia só, o anel fecha
VAR _vao = IF( _qtd > 1, 0.8, 0 )

VAR _fatias =
    ADDCOLUMNS(
        _dados,
        "@pct", DIVIDE( [@fat], _total ),
        -- Soma das fatias anteriores: define onde esta começa
        "@inicio",
            VAR _f = [@fat]
            VAR _g = dVendedores[Gerente]
            RETURN DIVIDE( SUMX( FILTER( _dados, [@fat] > _f || ( [@fat] = _f && dVendedores[Gerente] < _g ) ), [@fat] ), _total ),
        -- Cor pela ordem alfabética de todos os gerentes: não muda quando o filtro muda
        "@cor",
            VAR _g = dVendedores[Gerente]
            VAR _n = COUNTROWS( FILTER( ALL( dVendedores[Gerente] ), dVendedores[Gerente] < _g ) ) + 0
            RETURN "var(--cat-" & MOD( _n, 8 ) + 1 & ")",
        "@valTxt",
            "R$ " &
                SWITCH(
                    TRUE(),
                    [@fat] >= 1E9, FORMAT( [@fat] / 1E9, "0.00", "pt-BR" ) & " bi",
                    [@fat] >= 1E6, FORMAT( [@fat] / 1E6, "0.0", "pt-BR" ) & " mi",
                    [@fat] >= 1E3, FORMAT( [@fat] / 1E3, "0", "pt-BR" ) & " mil",
                    FORMAT( [@fat], "0", "pt-BR" )
                )
    )

-- O raio 15,9155 dá uma volta de 100: o tamanho do arco é o próprio percentual
VAR _arcos =
    CONCATENATEX(
        _fatias,
        "<circle class='f' cx='21' cy='21' r='15.9155' style='stroke:" & [@cor] & "'" &
            " stroke-dasharray='" & FORMAT( MAX( [@pct] * 100 - _vao, 0.3 ), "0.000", "en-US" ) & " 100'" &
            " stroke-dashoffset='" & FORMAT( - [@inicio] * 100, "0.000", "en-US" ) & "'>" &
            "<title>" & [@nome] & ": " & [@valTxt] & " (" & FORMAT( [@pct], "0.0%", "pt-BR" ) & ")</title></circle>",
        "",
        [@fat], DESC
    )
VAR _legenda =
    CONCATENATEX(
        _fatias,
        "<div class='i'><span class='m' style='background:" & [@cor] & "'></span>" &
            "<span class='n' title='" & [@nome] & "'>" & [@nome] & "</span>" &
            "<b>" & FORMAT( [@pct], "0.0%", "pt-BR" ) & "</b>" &
            "<span class='v'>" & [@valTxt] & "</span></div>",
        "",
        [@fat], DESC,
        dVendedores[Gerente], ASC
    )
VAR _totalTxt =
    SWITCH(
        TRUE(),
        _total >= 1E9, FORMAT( _total / 1E9, "0.00", "pt-BR" ) & " bi",
        _total >= 1E6, FORMAT( _total / 1E6, "0.0", "pt-BR" ) & " mi",
        _total >= 1E3, FORMAT( _total / 1E3, "0", "pt-BR" ) & " mil",
        FORMAT( _total, "0", "pt-BR" )
    )

VAR _estilo =
    "<style>" &
        "html,body{margin:0;padding:0;}" &
        ".rg{" & _cores & "font-family:'Segoe UI',wf_segoe-ui_normal,helvetica,arial,sans-serif;color:var(--texto);width:100%;height:calc(100vh - 6px);box-sizing:border-box;padding:4px 10px;display:flex;align-items:center;justify-content:center;gap:18px;overflow:hidden;font-variant-numeric:tabular-nums;}" &
        ".rg .a{position:relative;flex:0 0 auto;width:min(calc(100vh - 16px),44vw);max-width:260px;aspect-ratio:1;}" &
        ".rg svg{display:block;width:100%;height:100%;transform:rotate(-90deg);}" &
        ".rg circle{fill:none;stroke-width:6;}" &
        ".rg .t{stroke:var(--trilho);stroke-width:5;}" &
        ".rg .f{transition:opacity 150ms;}" &
        ".rg svg:hover .f{opacity:.45;}" &
        ".rg svg .f:hover{opacity:1;}" &
        ".rg .c{position:absolute;inset:0;display:flex;flex-direction:column;align-items:center;justify-content:center;pointer-events:none;}" &
        ".rg .c small{font-size:11px;line-height:14px;color:var(--texto-2);}" &
        ".rg .c b{font-size:16px;font-weight:600;line-height:22px;white-space:nowrap;}" &
        ".rg .l{flex:1 1 0;min-width:0;max-width:260px;max-height:100%;overflow-y:auto;}" &
        ".rg .i{display:grid;grid-template-columns:10px minmax(0,1fr) auto;column-gap:8px;align-items:center;padding:6px 0;border-bottom:1px solid var(--borda);font-size:13px;line-height:17px;}" &
        ".rg .i:last-child{border-bottom:0;}" &
        ".rg .m{width:10px;height:10px;border-radius:3px;}" &
        ".rg .n{overflow:hidden;text-overflow:ellipsis;white-space:nowrap;}" &
        ".rg .i b{font-weight:600;}" &
        ".rg .v{grid-column:2 / 4;font-size:12px;line-height:15px;color:var(--texto-2);}" &
        ".rg .z{font-size:13px;line-height:18px;color:var(--texto-2);text-align:center;}" &
        ".rg .a,.rg .l{animation:rg-entra 300ms ease-out both;}" &
        "@keyframes rg-entra{from{opacity:0;}to{opacity:1;}}" &
        "@media (prefers-reduced-motion:reduce){.rg .a,.rg .l{animation:none;}.rg .f{transition:none;}}" &
    "</style>"

RETURN
    "<div class='rg'>" &
        IF(
            ISEMPTY( _dados ),
            "<div class='z'>Sem vendas no filtro escolhido.</div>",
            "<div class='a'><svg viewBox='0 0 42 42' role='img' aria-label='Faturamento por gerente'><circle class='t' cx='21' cy='21' r='15.9155'/>" & _arcos & "</svg>" &
                "<div class='c'><small>Total</small><b>R$ " & _totalTxt & "</b></div></div>" &
            "<div class='l'>" & _legenda & "</div>"
        ) &
    "</div>" & _estilo
```
<!-- gerado:fim medida:69 HTML - Visual 03 - Comerical - Medida -->

## 70 HTML Cartoes Vendedor

Quatro indicadores da guia Vendedores em HTML (design system 2026, tema claro): faturamento, margem, resultado e comissão, com a variação contra o ano anterior. Ajusta-se ao tamanho do visual. Só leitura.

<!-- gerado:inicio medida:70 HTML Cartoes Vendedor -->
- **Tabela:** `_Medidas`
- **Formato:** padrão
- **Usada nas guias:** [Vendedores](../guias-do-relatorio/vendedores.md)
- **Depende de:** [`01 Faturamento`](01-principais.md#01-faturamento), [`07 Comissao`](01-principais.md#07-comissao), [`09 Resultado`](01-principais.md#09-resultado), [`10 Margem`](01-principais.md#10-margem), [`23 Faturamento YoY %`](02-temporais.md#23-faturamento-yoy), [`26 Margem LY`](02-temporais.md#26-margem-ly), [`30 Resultado LY`](02-temporais.md#30-resultado-ly), [`31 Resultado YoY %`](02-temporais.md#31-resultado-yoy), [`33 Comissao LY`](02-temporais.md#33-comissao-ly), [`34 Comissao YoY %`](02-temporais.md#34-comissao-yoy), [`36 Margem YoY p.p.`](02-temporais.md#36-margem-yoy-pp), [`44 Porcentagem Meta Comparavel`](01-principais.md#44-porcentagem-meta-comparavel)
- **É usada por:** nenhuma medida

```dax
VAR _umAno = HASONEVALUE( dCalendario[Ano] )
VAR _meta = [44 Porcentagem Meta Comparavel]
-- Cores de design-system/tokens.json, tema claro
VAR _css = "<style>.cv{--texto:#111827;--texto-2:#4B5563;--texto-3:#5F6B7A;--ok:#1A7F37;--ruim:#CF222E;--atencao:#8A5C00;font-family:'Segoe UI',sans-serif;color:var(--texto);height:calc(100vh - 6px);display:grid;grid-template-columns:minmax(0,1fr) minmax(0,1fr);grid-template-rows:1fr 1fr;gap:4px 12px;align-items:center;padding:0 4px 0 10px;box-sizing:border-box;font-variant-numeric:tabular-nums}.cv .b{min-width:0}.cv .r{font-size:12px;color:var(--texto-2)}.cv .v{font-size:20px;font-weight:600;line-height:24px}.cv .c{font-size:12px;font-weight:600;color:var(--texto-2);white-space:nowrap}.cv .d{font-size:11px;color:var(--texto-3);white-space:nowrap}.cv .ok{color:var(--ok)}.cv .ruim{color:var(--ruim)}.cv .atencao{color:var(--atencao)}</style>"
-- Um indicador por linha: valor, variação contra o ano anterior e valor do ano anterior
VAR _dados =
    UNION(
        ROW( "@o", 1, "@nome", "Faturamento", "@v", [01 Faturamento], "@var", IF( _umAno, [23 Faturamento YoY %] ), "@ly", BLANK() ),
        ROW( "@o", 2, "@nome", "Margem", "@v", [10 Margem], "@var", IF( _umAno, [36 Margem YoY p.p.] ), "@ly", IF( _umAno, [26 Margem LY] ) ),
        ROW( "@o", 3, "@nome", "Resultado", "@v", [09 Resultado], "@var", IF( _umAno, [31 Resultado YoY %] ), "@ly", IF( _umAno, [30 Resultado LY] ) ),
        ROW( "@o", 4, "@nome", "Comissão", "@v", [07 Comissao], "@var", IF( _umAno, [34 Comissao YoY %] ), "@ly", IF( _umAno, [33 Comissao LY] ) )
    )
VAR _blocos =
    CONCATENATEX(
        _dados,
        VAR _pct = [@o] = 2
        VAR _v = [@v]
        VAR _ly = [@ly]
        VAR _d = [@var]
        VAR _vTxt =
            SWITCH(
                TRUE(),
                ISBLANK( _v ), "&ndash;",
                _pct, FORMAT( _v, "0.00 %", "pt-BR" ),
                IF( _v < 0, "-", "" ) & "R$ " &
                    SWITCH( TRUE(), ABS( _v ) >= 1E9, FORMAT( ABS( _v ) / 1E9, "0.00", "pt-BR" ) & " bi", ABS( _v ) >= 1E6, FORMAT( ABS( _v ) / 1E6, "0.0", "pt-BR" ) & " mi", FORMAT( ABS( _v ) / 1E3, "0", "pt-BR" ) & " mil" )
            )
        VAR _lyTxt =
            IF(
                _pct,
                FORMAT( _ly, "0.00 %", "pt-BR" ),
                IF( _ly < 0, "-", "" ) & "R$ " &
                    SWITCH( TRUE(), ABS( _ly ) >= 1E9, FORMAT( ABS( _ly ) / 1E9, "0.00", "pt-BR" ) & " bi", ABS( _ly ) >= 1E6, FORMAT( ABS( _ly ) / 1E6, "0.0", "pt-BR" ) & " mi", FORMAT( ABS( _ly ) / 1E3, "0", "pt-BR" ) & " mil" )
            )
        VAR _cmp =
            SWITCH(
                TRUE(),
                NOT _umAno, "<div class='c'>Escolha um ano</div>",
                ISBLANK( _d ), "<div class='c'>Sem ano anterior</div>",
                "<div class='c " & SWITCH( TRUE(), _d > 0, "ok'>▲ ", _d < 0, "ruim'>▼ ", "'>" )
                    & IF( _pct, FORMAT( _d, "+0.00;-0.00;0.00", "pt-BR" ) & " p.p.", FORMAT( _d, "+0.0 %;-0.0 %;0.0 %", "pt-BR" ) ) & " vs. ano anterior</div>"
            )
        VAR _det =
            SWITCH(
                TRUE(),
                [@o] = 1 && ISBLANK( _meta ), "<div class='d'>Meta: não se aplica</div>",
                [@o] = 1, "<div class='d " & SWITCH( TRUE(), _meta >= 1, "ok", _meta >= 0.9, "atencao", "ruim" ) & "'>Meta: " & FORMAT( _meta, "0.0 %", "pt-BR" ) & " atingida</div>",
                ISBLANK( _ly ), "<div class='d'>&nbsp;</div>",
                "<div class='d'>Ano anterior: " & _lyTxt & "</div>"
            )
        RETURN "<div class='b'><div class='r'>" & [@nome] & "</div><div class='v'>" & _vTxt & "</div>" & _cmp & _det & "</div>",
        "",
        [@o], ASC
    )
RETURN
    _css & "<div class='cv'>" & _blocos & "</div>"
```
<!-- gerado:fim medida:70 HTML Cartoes Vendedor -->

## 71 HTML Mapa Calor

Mapa de calor da guia Mapa Calor em HTML (design system 2026, tema claro): faturamento por mês e dia da semana, com o valor em cada célula, os totais de mês e de dia e o pico destacado. Respeita os filtros da página e se ajusta ao tamanho do visual. Só leitura.

<!-- gerado:inicio medida:71 HTML Mapa Calor -->
- **Tabela:** `_Medidas`
- **Formato:** padrão
- **Usada nas guias:** [Mapa Calor](../guias-do-relatorio/mapa-calor.md)
- **Depende de:** [`01 Faturamento`](01-principais.md#01-faturamento)
- **É usada por:** nenhuma medida

```dax
-- Cores de design-system/tokens.json, tema claro; escala sequencial #DCE8F9 > #7EAEEB > #1D4F91
VAR _css = "<style>.mc{--texto:#111827;--texto-2:#4B5563;--texto-3:#5F6B7A;--trilho:#EBEEF2;--barra:#3987E5;font-family:'Segoe UI',sans-serif;color:var(--texto);height:calc(100vh - 6px);display:flex;flex-direction:column;gap:8px;padding:2px 8px 0;box-sizing:border-box;font-size:12px;font-variant-numeric:tabular-nums}.mc .cab{display:flex;justify-content:space-between;align-items:flex-end;gap:12px;flex:none}.mc h3{margin:0;font-size:15px;font-weight:600;line-height:20px}.mc .sub{color:var(--texto-2);margin-top:2px}.mc .leg{display:flex;align-items:center;gap:6px;font-size:11px;color:var(--texto-3);white-space:nowrap}.mc .leg i{width:72px;height:8px;border-radius:4px;background:linear-gradient(90deg,#DCE8F9,#7EAEEB,#1D4F91)}.mc .g{flex:1 1 auto;min-height:0;display:grid;grid-template-columns:30px repeat(7,minmax(0,1fr)) minmax(104px,1.9fr);grid-template-rows:20px repeat(12,minmax(20px,1fr)) 46px;gap:3px}.mc .d{display:grid;place-items:center;color:var(--texto-2);font-weight:600}.mc .m{display:flex;align-items:center;color:var(--texto-2);font-weight:600}.mc .x{display:grid;place-items:center;border-radius:5px;transition:box-shadow 150ms}.mc .x:hover{box-shadow:0 0 0 2px var(--texto)}.mc .x.p{box-shadow:0 0 0 2px #8A5C00;font-weight:700}.mc .x.v{background:var(--trilho);color:var(--texto-3)}.mc .t{display:flex;align-items:center;gap:6px;padding-left:8px}.mc .t i{display:block;height:12px;border-radius:3px;background:var(--barra)}.mc .t .tr{flex:1 1 auto;min-width:0}.mc .t b{flex:none;width:44px;text-align:right}.mc .t b,.mc .s b{font-weight:600;white-space:nowrap}.mc .s{display:flex;flex-direction:column;justify-content:flex-start;align-items:center;gap:4px;padding-top:4px}.mc .s .tr{height:18px;width:100%;display:flex;align-items:flex-start;justify-content:center}.mc .s i{display:block;width:60%;border-radius:3px;background:var(--barra)}.mc .tot{display:flex;flex-direction:column;justify-content:center;padding-left:8px;line-height:16px}.mc .tot span{font-size:11px;color:var(--texto-3)}.mc .tot b{font-size:15px}@media (prefers-reduced-motion:reduce){.mc .x{transition:none}}</style>"

-- Dados: um faturamento por mês e dia da semana, calculado uma vez só
VAR _meses = ALL( dCalendario[Mês], dCalendario[Mes Abreviado] )
VAR _dias = ALL( dCalendario[Semana dia Num], dCalendario[Semana dia Nome] )
VAR _celulas = ADDCOLUMNS( CROSSJOIN( _meses, _dias ), "@v", CALCULATE( [01 Faturamento], KEEPFILTERS( TREATAS( { dCalendario[Mês] }, dCalendario[Mês] ) ), KEEPFILTERS( TREATAS( { dCalendario[Semana dia Num] }, dCalendario[Semana dia Num] ) ) ) )
VAR _total = SUMX( _celulas, [@v] )
VAR _max = MAXX( _celulas, [@v] )
VAR _min = MINX( FILTER( _celulas, NOT ISBLANK( [@v] ) ), [@v] )
VAR _pico = TOPN( 1, FILTER( _celulas, NOT ISBLANK( [@v] ) ), [@v], DESC, dCalendario[Mês], ASC, dCalendario[Semana dia Num], ASC )
VAR _picoMes = MAXX( _pico, dCalendario[Mês] )
VAR _picoDia = MAXX( _pico, dCalendario[Semana dia Num] )
VAR _totMes = ADDCOLUMNS( _meses, "@t", VAR _m = dCalendario[Mês] RETURN SUMX( FILTER( _celulas, dCalendario[Mês] = _m ), [@v] ) )
VAR _totDia = ADDCOLUMNS( _dias, "@t", VAR _d = dCalendario[Semana dia Num] RETURN SUMX( FILTER( _celulas, dCalendario[Semana dia Num] = _d ), [@v] ) )
VAR _maxMes = MAXX( _totMes, [@t] )
VAR _maxDia = MAXX( _totDia, [@t] )

-- Uma unidade só para o visual inteiro, escrita no subtítulo
VAR _mi = _max >= 1E6
VAR _div = IF( _mi, 1E6, 1E3 )
VAR _uni = IF( _mi, " mi", " mil" )
VAR _fmt = IF( _mi, "#,0.0", "#,0" )

VAR _cab = CONCATENATEX( _dias, "<div class='d'>" & dCalendario[Semana dia Nome] & "</div>", "", dCalendario[Semana dia Num], ASC )
VAR _linhas =
    CONCATENATEX(
        _totMes,
        VAR _m = dCalendario[Mês]
        VAR _mNome = dCalendario[Mes Abreviado]
        VAR _tm = [@t]
        RETURN
            "<div class='m'>" & _mNome & "</div>"
                & CONCATENATEX(
                    FILTER( _celulas, dCalendario[Mês] = _m ),
                    VAR _v = [@v]
                    -- Posição na escala, de 0 a 1, e a cor entre os três tons
                    VAR _p = DIVIDE( _v - _min, _max - _min, 1 )
                    VAR _q = IF( _p <= 0.5, _p * 2, _p * 2 - 1 )
                    VAR _cor =
                        IF(
                            _p <= 0.5,
                            "rgb(" & ROUND( 220 - 94 * _q, 0 ) & "," & ROUND( 232 - 58 * _q, 0 ) & "," & ROUND( 249 - 14 * _q, 0 ) & ")",
                            "rgb(" & ROUND( 126 - 97 * _q, 0 ) & "," & ROUND( 174 - 95 * _q, 0 ) & "," & ROUND( 235 - 90 * _q, 0 ) & ")"
                        )
                    RETURN
                        IF(
                            ISBLANK( _v ),
                            "<div class='x v' title='" & _mNome & ", " & dCalendario[Semana dia Nome] & ": sem vendas'>&ndash;</div>",
                            "<div class='x" & IF( _m = _picoMes && dCalendario[Semana dia Num] = _picoDia, " p" ) & "' style='background:" & _cor & IF( _p > 0.75, ";color:#FFFFFF" )
                                & "' title='" & _mNome & ", " & dCalendario[Semana dia Nome] & ": R$ " & FORMAT( _v / _div, _fmt, "pt-BR" ) & _uni & " (" & FORMAT( DIVIDE( _v, _total ), "0.0 %", "pt-BR" ) & " do total)'>"
                                & FORMAT( _v / _div, _fmt, "pt-BR" ) & "</div>"
                        ),
                    "",
                    dCalendario[Semana dia Num], ASC
                )
                & "<div class='t'><div class='tr'><i style='width:" & FORMAT( MAX( DIVIDE( _tm, _maxMes, 0 ), 0 ) * 100, "0.0", "en-US" ) & "%'></i></div><b>" & IF( ISBLANK( _tm ), "&ndash;", FORMAT( _tm / _div, _fmt, "pt-BR" ) ) & "</b></div>",
        "",
        dCalendario[Mês], ASC
    )
VAR _rodape =
    CONCATENATEX(
        _totDia,
        "<div class='s'><div class='tr'><i style='height:" & FORMAT( MAX( DIVIDE( [@t], _maxDia, 0 ), 0 ) * 100, "0.0", "en-US" ) & "%'></i></div><b>" & IF( ISBLANK( [@t] ), "&ndash;", FORMAT( [@t] / _div, _fmt, "pt-BR" ) ) & "</b></div>",
        "",
        dCalendario[Semana dia Num], ASC
    )
VAR _titulo = "<h3>Faturamento por mês e dia da semana</h3>"
RETURN
    _css
        & IF(
            ISBLANK( _total ),
            "<div class='mc'>" & _titulo & "<div class='sub'>Sem vendas neste filtro</div></div>",
            "<div class='mc'><div class='cab'><div>" & _titulo & "<div class='sub'>Em R$" & _uni & ". Pico: " & MAXX( _pico, dCalendario[Semana dia Nome] ) & " de " & MAXX( _pico, dCalendario[Mes Abreviado] ) & ", " & FORMAT( _max / _div, _fmt, "pt-BR" ) & "</div></div>"
                & "<div class='leg'>menor<i></i>maior</div></div>"
                & "<div class='g'><div></div>" & _cab & "<div class='m' style='padding-left:8px'>Total do mês</div>" & _linhas
                & "<div class='m'></div>" & _rodape & "<div class='tot'><span>Total</span><b>R$ " & FORMAT( _total / _div, _fmt, "pt-BR" ) & _uni & "</b></div></div></div>"
        )
```
<!-- gerado:fim medida:71 HTML Mapa Calor -->

## 72 HTML Contexto Vendedor

Etiqueta do cabeçalho da guia Meu desempenho: vendedor, equipe e ano escolhidos.

<!-- gerado:inicio medida:72 HTML Contexto Vendedor -->
- **Tabela:** `_Medidas`
- **Formato:** padrão
- **Usada nas guias:** [Meu desempenho](../guias-do-relatorio/meu-desempenho.md), [Minha carteira](../guias-do-relatorio/minha-carteira.md)
- **Depende de:** nenhuma medida
- **É usada por:** nenhuma medida

```dax
VAR _ano = SELECTEDVALUE( dCalendario[Ano] )
VAR _vend = SELECTEDVALUE( dVendedores[Vendedor] )
VAR _gerente = SELECTEDVALUE( dVendedores[Gerente] )
RETURN
    "<style>.cx{--texto:#111827;--texto-2:#4B5563;--texto-3:#5F6B7A;--ok:#1A7F37;--ruim:#CF222E;--atencao:#8A5C00;--azul:#3987E5;--neutro:#C9D0DA;--trilho:#EBEEF2;font-family:'Segoe UI',sans-serif;color:var(--texto);height:calc(100vh - 6px);box-sizing:border-box;font-variant-numeric:tabular-nums;display:flex;align-items:center;justify-content:flex-end;font-size:12px;color:var(--texto-2);white-space:nowrap;overflow:hidden}.cx span{border:1px solid #E1E5EA;background:#fff;border-radius:999px;padding:4px 12px;overflow:hidden;text-overflow:ellipsis}.cx b{color:var(--texto);font-weight:600}</style><div class='cx'><span>"
        & IF( ISBLANK( _vend ), "Escolha um vendedor", "<b>" & _vend & "</b> · equipe " & _gerente ) & IF( ISBLANK( _ano ), "", " · " & _ano ) & "</span></div>"
```
<!-- gerado:fim medida:72 HTML Contexto Vendedor -->

## 73 HTML Indicadores Vendedor

Cinco indicadores da guia Meu desempenho: faturamento, meta comparável, resultado, margem e comissão, contra o mesmo período do ano anterior. Pede um vendedor e um ano. Só leitura.

<!-- gerado:inicio medida:73 HTML Indicadores Vendedor -->
- **Tabela:** `_Medidas`
- **Formato:** padrão
- **Usada nas guias:** [Meu desempenho](../guias-do-relatorio/meu-desempenho.md)
- **Depende de:** [`01 Faturamento`](01-principais.md#01-faturamento), [`07 Comissao`](01-principais.md#07-comissao), [`09 Resultado`](01-principais.md#09-resultado), [`10 Margem`](01-principais.md#10-margem), [`22 Faturamento LY`](02-temporais.md#22-faturamento-ly), [`23 Faturamento YoY %`](02-temporais.md#23-faturamento-yoy), [`26 Margem LY`](02-temporais.md#26-margem-ly), [`30 Resultado LY`](02-temporais.md#30-resultado-ly), [`31 Resultado YoY %`](02-temporais.md#31-resultado-yoy), [`33 Comissao LY`](02-temporais.md#33-comissao-ly), [`34 Comissao YoY %`](02-temporais.md#34-comissao-yoy), [`36 Margem YoY p.p.`](02-temporais.md#36-margem-yoy-pp), [`43 Meta Comparavel`](01-principais.md#43-meta-comparavel), [`44 Porcentagem Meta Comparavel`](01-principais.md#44-porcentagem-meta-comparavel), [`48 Margem da Equipe`](01-principais.md#48-margem-da-equipe)
- **É usada por:** nenhuma medida

```dax
VAR _ano = SELECTEDVALUE( dCalendario[Ano] )
VAR _vend = SELECTEDVALUE( dVendedores[Vendedor] )
VAR _mesIni = CALCULATE( MIN( dCalendario[Mês] ), dCalendario[Datas com Venda] = TRUE() )
VAR _mesFim = CALCULATE( MAX( dCalendario[Mês] ), dCalendario[Datas com Venda] = TRUE() )
VAR _nomeFim = LOWER( CALCULATE( MAX( dCalendario[Mes Abreviado] ), dCalendario[Mês] = _mesFim ) )
VAR _meses = SWITCH( TRUE(), _mesIni = 1 && _mesFim = 12, "", _mesIni = _mesFim, _nomeFim & "/", LOWER( CALCULATE( MAX( dCalendario[Mes Abreviado] ), dCalendario[Mês] = _mesIni ) ) & "–" & _nomeFim & "/" )
VAR _ref = _meses & ( _ano - 1 )
VAR _per = IF( _mesIni = _mesFim, _meses, "" ) & _ano
VAR _fat = [01 Faturamento]
VAR _meta = [43 Meta Comparavel]
VAR _pm = [44 Porcentagem Meta Comparavel]
VAR _corM = SWITCH( TRUE(), _pm >= 1, "ok", _pm >= 0.9, "atencao", "ruim" )
VAR _dif = _fat - _meta
VAR _equipeM = [48 Margem da Equipe]
VAR _dados =
    UNION(
        ROW( "@o", 1, "@nome", "Faturamento", "@v", _fat, "@var", [23 Faturamento YoY %], "@ly", [22 Faturamento LY] ),
        ROW( "@o", 3, "@nome", "Resultado", "@v", [09 Resultado], "@var", [31 Resultado YoY %], "@ly", [30 Resultado LY] ),
        ROW( "@o", 4, "@nome", "Margem", "@v", [10 Margem], "@var", [36 Margem YoY p.p.], "@ly", [26 Margem LY] ),
        ROW( "@o", 5, "@nome", "Comissão", "@v", [07 Comissao], "@var", [34 Comissao YoY %], "@ly", [33 Comissao LY] )
    )
VAR _css = "<style>.iv{--texto:#111827;--texto-2:#4B5563;--texto-3:#5F6B7A;--ok:#1A7F37;--ruim:#CF222E;--atencao:#8A5C00;--azul:#3987E5;--neutro:#C9D0DA;--trilho:#EBEEF2;font-family:'Segoe UI',sans-serif;color:var(--texto);height:calc(100vh - 6px);box-sizing:border-box;font-variant-numeric:tabular-nums;display:grid;grid-template-columns:1fr 1.25fr 1fr 1fr 1fr;align-items:center}.iv .b{min-width:0;padding:0 16px;border-left:1px solid var(--trilho)}.iv .b:first-child{border-left:0}.iv .r{font-size:12px;color:var(--texto-2)}.iv .v{font-size:24px;font-weight:600;line-height:30px;white-space:nowrap}.iv .v small{font-size:12px;font-weight:400;color:var(--texto-2)}.iv .c{font-size:12px;font-weight:600;color:var(--texto-2);white-space:nowrap;line-height:17px}.iv .d{font-size:11px;color:var(--texto-3);white-space:nowrap;line-height:16px}.iv .ok{color:var(--ok)}.iv .ruim{color:var(--ruim)}.iv .atencao{color:var(--atencao)}.iv .t{height:8px;border-radius:4px;background:var(--trilho);overflow:hidden;margin:4px 0 5px}.iv .t i{display:block;height:8px;border-radius:4px;background:currentColor}</style>"
VAR _blocoMeta =
    "<div class='b'><div class='r'>Meta</div>"
        & IF( ISBLANK( _pm ), "<div class='v'>&ndash;</div><div class='c'>Sem meta no período</div><div class='d'>&nbsp;</div>",
            "<div class='v'>" & FORMAT( _pm, "0.0 %", "pt-BR" ) & " <small>de " & ( IF( _meta < 0, "-", "" ) & "R$ " & SWITCH( TRUE(), ABS( _meta ) >= 1E9, FORMAT( ABS( _meta ) / 1E9, "0.00", "pt-BR" ) & " bi", ABS( _meta ) >= 1E6, FORMAT( ABS( _meta ) / 1E6, "0.0", "pt-BR" ) & " mi", FORMAT( ABS( _meta ) / 1E3, "0", "pt-BR" ) & " mil" ) ) & "</small></div><div class='t " & _corM & "'><i style='width:" & FORMAT( MIN( _pm, 1 ) * 100, "0.0", "en-US" ) & "%'></i></div><div class='c " & _corM & "'>" & IF( _dif >= 0, "Passou " & ( IF( _dif < 0, "-", "" ) & "R$ " & SWITCH( TRUE(), ABS( _dif ) >= 1E9, FORMAT( ABS( _dif ) / 1E9, "0.00", "pt-BR" ) & " bi", ABS( _dif ) >= 1E6, FORMAT( ABS( _dif ) / 1E6, "0.0", "pt-BR" ) & " mi", FORMAT( ABS( _dif ) / 1E3, "0", "pt-BR" ) & " mil" ) ), "Faltaram " & ( IF( ( - _dif ) < 0, "-", "" ) & "R$ " & SWITCH( TRUE(), ABS( ( - _dif ) ) >= 1E9, FORMAT( ABS( ( - _dif ) ) / 1E9, "0.00", "pt-BR" ) & " bi", ABS( ( - _dif ) ) >= 1E6, FORMAT( ABS( ( - _dif ) ) / 1E6, "0.0", "pt-BR" ) & " mi", FORMAT( ABS( ( - _dif ) ) / 1E3, "0", "pt-BR" ) & " mil" ) ) ) & "</div>" ) & "</div>"
VAR _blocos =
    CONCATENATEX( _dados,
        VAR _o = [@o]
        VAR _v = [@v]
        VAR _ly = [@ly]
        VAR _d = [@var]
        VAR _txt = SWITCH( TRUE(), ISBLANK( _v ), "&ndash;", _o = 4, FORMAT( _v, "0.0 %", "pt-BR" ), ( IF( _v < 0, "-", "" ) & "R$ " & SWITCH( TRUE(), ABS( _v ) >= 1E9, FORMAT( ABS( _v ) / 1E9, "0.00", "pt-BR" ) & " bi", ABS( _v ) >= 1E6, FORMAT( ABS( _v ) / 1E6, "0.0", "pt-BR" ) & " mi", FORMAT( ABS( _v ) / 1E3, "0", "pt-BR" ) & " mil" ) ) )
        VAR _cmp =
            IF( ISBLANK( _d ), "<div class='c'>Sem ano anterior</div>",
                "<div class='c " & SWITCH( TRUE(), _d > 0, "ok'>▲ ", _d < 0, "ruim'>▼ ", "'>" ) & IF( _o = 4, FORMAT( _d, "+0.0;-0.0;0.0", "pt-BR" ) & " p.p.", FORMAT( _d, "+0.0 %;-0.0 %;0.0 %", "pt-BR" ) ) & " vs. " & _ref & "</div>" )
        VAR _det =
            SWITCH( TRUE(),
                _o = 4, "Equipe: " & FORMAT( _equipeM, "0.0 %", "pt-BR" ),
                _o = 5, FORMAT( DIVIDE( _v, _fat ), "0.0 %", "pt-BR" ) & " do faturamento",
                ISBLANK( _ly ), "&nbsp;",
                "Antes: " & ( IF( _ly < 0, "-", "" ) & "R$ " & SWITCH( TRUE(), ABS( _ly ) >= 1E9, FORMAT( ABS( _ly ) / 1E9, "0.00", "pt-BR" ) & " bi", ABS( _ly ) >= 1E6, FORMAT( ABS( _ly ) / 1E6, "0.0", "pt-BR" ) & " mi", FORMAT( ABS( _ly ) / 1E3, "0", "pt-BR" ) & " mil" ) ) )
        RETURN "<div class='b'><div class='r'>" & [@nome] & "</div><div class='v'>" & _txt & "</div>" & _cmp & "<div class='d'>" & _det & "</div></div>" & IF( _o = 1, _blocoMeta, "" ),
        "", [@o], ASC )
RETURN
    SWITCH( TRUE(), ISBLANK( _vend ) || ISBLANK( _ano ), "<style>.vz{font-family:'Segoe UI',sans-serif;color:#4B5563;font-size:13px;height:calc(100vh - 6px);display:flex;align-items:center;justify-content:center;text-align:center}</style><div class='vz'>" & IF( ISBLANK( _vend ), "Escolha um vendedor", "Escolha um ano" ) & "</div>", ISBLANK( _fat ), "<style>.vz{font-family:'Segoe UI',sans-serif;color:#4B5563;font-size:13px;height:calc(100vh - 6px);display:flex;align-items:center;justify-content:center;text-align:center}</style><div class='vz'>Sem vendas de " & _vend & " em " & _ano & "</div>", _css & "<div class='iv'>" & _blocos & "</div>" )
```
<!-- gerado:fim medida:73 HTML Indicadores Vendedor -->

## 74 HTML Posicao na Equipe

Ranking da equipe por faturamento na guia Meu desempenho, com % da meta, posição do vendedor escolhido e distância da média. Só leitura.

<!-- gerado:inicio medida:74 HTML Posicao na Equipe -->
- **Tabela:** `_Medidas`
- **Formato:** padrão
- **Usada nas guias:** [Meu desempenho](../guias-do-relatorio/meu-desempenho.md)
- **Depende de:** [`01 Faturamento`](01-principais.md#01-faturamento), [`44 Porcentagem Meta Comparavel`](01-principais.md#44-porcentagem-meta-comparavel), [`46 Posicao na Equipe`](01-principais.md#46-posicao-na-equipe), [`47 Media Faturamento Equipe`](01-principais.md#47-media-faturamento-equipe)
- **É usada por:** nenhuma medida

```dax
VAR _ano = SELECTEDVALUE( dCalendario[Ano] )
VAR _vend = SELECTEDVALUE( dVendedores[Vendedor] )
VAR _gerente = SELECTEDVALUE( dVendedores[Gerente] )
VAR _equipe = CALCULATETABLE( VALUES( dVendedores[Vendedor] ), REMOVEFILTERS( dVendedores ), dVendedores[Gerente] = _gerente )
VAR _fat = [01 Faturamento]
VAR _pos = [46 Posicao na Equipe]
VAR _media = [47 Media Faturamento Equipe]
VAR _dif = DIVIDE( _fat - _media, _media )
VAR _tab = FILTER( ADDCOLUMNS( _equipe, "@f", [01 Faturamento], "@m", [44 Porcentagem Meta Comparavel] ), NOT ISBLANK( [@f] ) )
VAR _max = MAXX( _tab, [@f] )
VAR _css = "<style>.pe{--texto:#111827;--texto-2:#4B5563;--texto-3:#5F6B7A;--ok:#1A7F37;--ruim:#CF222E;--atencao:#8A5C00;--azul:#3987E5;--neutro:#C9D0DA;--trilho:#EBEEF2;font-family:'Segoe UI',sans-serif;color:var(--texto);height:calc(100vh - 6px);box-sizing:border-box;font-variant-numeric:tabular-nums;display:flex;flex-direction:column;gap:6px}.pe .h{font-size:12px;color:var(--texto-2);flex:none;padding:0 8px}.pe .h b{font-size:20px;color:var(--texto);font-weight:600;margin-right:4px}.pe .l{flex:1 1 0;min-height:0;max-height:38px;display:grid;grid-template-columns:66px minmax(0,1fr) 66px 62px;gap:8px;align-items:center;font-size:12px;border-radius:8px;padding:0 8px}.pe .eu{background:#EAF3FD;font-weight:600}.pe .n{overflow:hidden;text-overflow:ellipsis;white-space:nowrap}.pe .t{height:10px}.pe .t i{display:block;height:10px;border-radius:0 4px 4px 0;background:var(--neutro)}.pe .eu .t i{background:var(--azul)}.pe .x{text-align:right;white-space:nowrap}.pe .m{text-align:right;font-size:11px;color:var(--texto-3);white-space:nowrap}.pe .eu .m{color:var(--texto-2)}.pe .ok{color:var(--ok)}.pe .ruim{color:var(--ruim)}</style>"
VAR _linhas =
    CONCATENATEX( _tab,
        VAR _f = [@f]
        RETURN "<div class='l" & IF( dVendedores[Vendedor] = _vend, " eu" ) & "'><span class='n'>" & dVendedores[Vendedor] & "</span><span class='t'><i style='width:" & FORMAT( DIVIDE( _f, _max ) * 100, "0.0", "en-US" ) & "%'></i></span><span class='x'>" & ( IF( _f < 0, "-", "" ) & "R$ " & SWITCH( TRUE(), ABS( _f ) >= 1E9, FORMAT( ABS( _f ) / 1E9, "0.00", "pt-BR" ) & " bi", ABS( _f ) >= 1E6, FORMAT( ABS( _f ) / 1E6, "0.0", "pt-BR" ) & " mi", FORMAT( ABS( _f ) / 1E3, "0", "pt-BR" ) & " mil" ) ) & "</span><span class='m'>" & IF( ISBLANK( [@m] ), "sem meta", "meta " & FORMAT( [@m], "0 %", "pt-BR" ) ) & "</span></div>",
        "", [@f], DESC, dVendedores[Vendedor], ASC )
RETURN
    SWITCH( TRUE(), ISBLANK( _vend ) || ISBLANK( _ano ), "<style>.vz{font-family:'Segoe UI',sans-serif;color:#4B5563;font-size:13px;height:calc(100vh - 6px);display:flex;align-items:center;justify-content:center;text-align:center}</style><div class='vz'>" & IF( ISBLANK( _vend ), "Escolha um vendedor", "Escolha um ano" ) & "</div>", ISBLANK( _fat ), "<style>.vz{font-family:'Segoe UI',sans-serif;color:#4B5563;font-size:13px;height:calc(100vh - 6px);display:flex;align-items:center;justify-content:center;text-align:center}</style><div class='vz'>Sem vendas de " & _vend & " em " & _ano & "</div>",
        _css & "<div class='pe'><div class='h'><b>" & _pos & "º de " & COUNTROWS( _equipe ) & "</b> equipe " & _gerente & ", por faturamento</div>" & _linhas & "<div class='h'>Média: " & ( IF( _media < 0, "-", "" ) & "R$ " & SWITCH( TRUE(), ABS( _media ) >= 1E9, FORMAT( ABS( _media ) / 1E9, "0.00", "pt-BR" ) & " bi", ABS( _media ) >= 1E6, FORMAT( ABS( _media ) / 1E6, "0.0", "pt-BR" ) & " mi", FORMAT( ABS( _media ) / 1E3, "0", "pt-BR" ) & " mil" ) ) & " · você está <span class='" & IF( _dif >= 0, "ok'>", "ruim'>" ) & FORMAT( ABS( _dif ), "0.0 %", "pt-BR" ) & IF( _dif >= 0, " acima", " abaixo" ) & "</span></div></div>" )
```
<!-- gerado:fim medida:74 HTML Posicao na Equipe -->

## 75 HTML Resumo Carteira

Resumo da carteira na guia Meu desempenho: clientes, novos, inativos, peso dos 10 maiores e o maior cliente inativo. Só leitura.

<!-- gerado:inicio medida:75 HTML Resumo Carteira -->
- **Tabela:** `_Medidas`
- **Formato:** padrão
- **Usada nas guias:** [Meu desempenho](../guias-do-relatorio/meu-desempenho.md)
- **Depende de:** [`01 Faturamento`](01-principais.md#01-faturamento), [`12 Positivação Clientes`](01-principais.md#12-positivacao-clientes), [`14 Clientes Novos`](01-principais.md#14-clientes-novos), [`15 Clientes Inativos`](01-principais.md#15-clientes-inativos), [`22 Faturamento LY`](02-temporais.md#22-faturamento-ly)
- **É usada por:** nenhuma medida

```dax
VAR _ano = SELECTEDVALUE( dCalendario[Ano] )
VAR _vend = SELECTEDVALUE( dVendedores[Vendedor] )
VAR _mesIni = CALCULATE( MIN( dCalendario[Mês] ), dCalendario[Datas com Venda] = TRUE() )
VAR _mesFim = CALCULATE( MAX( dCalendario[Mês] ), dCalendario[Datas com Venda] = TRUE() )
VAR _nomeFim = LOWER( CALCULATE( MAX( dCalendario[Mes Abreviado] ), dCalendario[Mês] = _mesFim ) )
VAR _meses = SWITCH( TRUE(), _mesIni = 1 && _mesFim = 12, "", _mesIni = _mesFim, _nomeFim & "/", LOWER( CALCULATE( MAX( dCalendario[Mes Abreviado] ), dCalendario[Mês] = _mesIni ) ) & "–" & _nomeFim & "/" )
VAR _ref = _meses & ( _ano - 1 )
VAR _per = IF( _mesIni = _mesFim, _meses, "" ) & _ano
VAR _fat = [01 Faturamento]
VAR _cli = [12 Positivação Clientes]
VAR _novos = [14 Clientes Novos]
VAR _inat = [15 Clientes Inativos]
VAR _porCliente = ADDCOLUMNS( VALUES( dClientes[Cliente] ), "@f", [01 Faturamento], "@ly", [22 Faturamento LY] )
VAR _top = DIVIDE( SUMX( TOPN( 10, FILTER( _porCliente, [@f] > 0 ), [@f], DESC, dClientes[Cliente], ASC ), [@f] ), _fat )
VAR _perdido = TOPN( 1, FILTER( _porCliente, ISBLANK( [@f] ) && [@ly] > 0 ), [@ly], DESC, dClientes[Cliente], ASC )
VAR _pNome = SUBSTITUTE( SUBSTITUTE( MAXX( _perdido, dClientes[Cliente] ), "&", "&amp;" ), "<", "&lt;" )
VAR _pVal = MAXX( _perdido, [@ly] )
VAR _css = "<style>.rc{--texto:#111827;--texto-2:#4B5563;--texto-3:#5F6B7A;--ok:#1A7F37;--ruim:#CF222E;--atencao:#8A5C00;--azul:#3987E5;--neutro:#C9D0DA;--trilho:#EBEEF2;font-family:'Segoe UI',sans-serif;color:var(--texto);height:calc(100vh - 6px);box-sizing:border-box;font-variant-numeric:tabular-nums;display:flex;flex-direction:column;gap:10px}.rc .g{flex:1 1 auto;display:grid;grid-template-columns:1fr 1fr 1.5fr;align-items:center}.rc .b{min-width:0;padding:0 16px;border-left:1px solid var(--trilho)}.rc .b:first-child{border-left:0;padding-left:2px}.rc .r{font-size:12px;color:var(--texto-2)}.rc .v{font-size:26px;font-weight:600;line-height:32px}.rc .d{font-size:12px;color:var(--texto-2)}.rc .i{flex:none;font-size:13px;color:var(--texto-2);border-left:3px solid var(--neutro);background:#F7F8FA;border-radius:0 8px 8px 0;padding:7px 12px;white-space:nowrap;overflow:hidden;text-overflow:ellipsis}.rc .i b{color:var(--texto);font-weight:600}.rc .at{border-color:var(--atencao)}</style>"
RETURN
    SWITCH( TRUE(), ISBLANK( _vend ) || ISBLANK( _ano ), "<style>.vz{font-family:'Segoe UI',sans-serif;color:#4B5563;font-size:13px;height:calc(100vh - 6px);display:flex;align-items:center;justify-content:center;text-align:center}</style><div class='vz'>" & IF( ISBLANK( _vend ), "Escolha um vendedor", "Escolha um ano" ) & "</div>", ISBLANK( _fat ), "<style>.vz{font-family:'Segoe UI',sans-serif;color:#4B5563;font-size:13px;height:calc(100vh - 6px);display:flex;align-items:center;justify-content:center;text-align:center}</style><div class='vz'>Sem vendas de " & _vend & " em " & _ano & "</div>",
        _css & "<div class='rc'><div class='g'><div class='b'><div class='r'>Clientes</div><div class='v'>" & FORMAT( _cli, "#,0", "pt-BR" ) & "</div><div class='d'>compraram de você</div></div><div class='b'><div class='r'>Novos</div><div class='v'>" & IF( ISBLANK( _novos ), "&ndash;", FORMAT( _novos, "#,0", "pt-BR" ) ) & "</div><div class='d'>" & IF( ISBLANK( _novos ), "sem histórico anterior", "primeira compra com você" ) & "</div></div><div class='b'><div class='r'>Inativos</div><div class='v'>" & IF( ISBLANK( _inat ), "&ndash;", FORMAT( _inat, "#,0", "pt-BR" ) ) & "</div><div class='d'>" & IF( ISBLANK( _inat ), "sem ano anterior", "compraram em " & _ref & ", não em " & _per ) & "</div></div></div>"
            & "<div class='i'>Seus <b>10 maiores clientes</b> são <b>" & FORMAT( _top, "0 %", "pt-BR" ) & "</b> do seu faturamento.</div>"
            & IF( ISBLANK( _pVal ), "", "<div class='i at'>Para visitar: <b>" & _pNome & "</b> comprou <b>" & ( IF( _pVal < 0, "-", "" ) & "R$ " & SWITCH( TRUE(), ABS( _pVal ) >= 1E9, FORMAT( ABS( _pVal ) / 1E9, "0.00", "pt-BR" ) & " bi", ABS( _pVal ) >= 1E6, FORMAT( ABS( _pVal ) / 1E6, "0.0", "pt-BR" ) & " mi", FORMAT( ABS( _pVal ) / 1E3, "0", "pt-BR" ) & " mil" ) ) & "</b> em " & _ref & ", nada em " & _per & ".</div>" ) & "</div>" )
```
<!-- gerado:fim medida:75 HTML Resumo Carteira -->

## 76 HTML Indicadores Carteira

Seis indicadores da guia Minha carteira: clientes, mantidos, novos, voltaram, inativos e média por cliente. Pede um vendedor e um ano. Só leitura.

<!-- gerado:inicio medida:76 HTML Indicadores Carteira -->
- **Tabela:** `_Medidas`
- **Formato:** padrão
- **Usada nas guias:** [Minha carteira](../guias-do-relatorio/minha-carteira.md)
- **Depende de:** [`01 Faturamento`](01-principais.md#01-faturamento), [`12 Positivação Clientes`](01-principais.md#12-positivacao-clientes), [`14 Clientes Novos`](01-principais.md#14-clientes-novos), [`15 Clientes Inativos`](01-principais.md#15-clientes-inativos), [`16 Clientes Mantidos`](01-principais.md#16-clientes-mantidos), [`17 Clientes Retomados`](01-principais.md#17-clientes-retomados), [`18 Situacao Cliente`](01-principais.md#18-situacao-cliente), [`22 Faturamento LY`](02-temporais.md#22-faturamento-ly)
- **É usada por:** nenhuma medida

```dax
VAR _ano = SELECTEDVALUE( dCalendario[Ano] )
VAR _vend = SELECTEDVALUE( dVendedores[Vendedor] )
VAR _mesIni = CALCULATE( MIN( dCalendario[Mês] ), dCalendario[Datas com Venda] = TRUE() )
VAR _mesFim = CALCULATE( MAX( dCalendario[Mês] ), dCalendario[Datas com Venda] = TRUE() )
VAR _nomeFim = LOWER( CALCULATE( MAX( dCalendario[Mes Abreviado] ), dCalendario[Mês] = _mesFim ) )
VAR _meses = SWITCH( TRUE(), _mesIni = 1 && _mesFim = 12, "", _mesIni = _mesFim, _nomeFim & "/", LOWER( CALCULATE( MAX( dCalendario[Mes Abreviado] ), dCalendario[Mês] = _mesIni ) ) & "–" & _nomeFim & "/" )
VAR _ref = _meses & ( _ano - 1 )
VAR _per = IF( _mesIni = _mesFim, _meses, "" ) & _ano
VAR _fat = [01 Faturamento]
VAR _cli = [12 Positivação Clientes]
VAR _cliLY = CALCULATE( [12 Positivação Clientes], CALCULATETABLE( SAMEPERIODLASTYEAR( dCalendario[Id Data] ), dCalendario[Datas com Venda] = TRUE() ) )
VAR _var = DIVIDE( _cli - _cliLY, _cliLY )
VAR _temLY = NOT ISBLANK( _cliLY )
VAR _por = ADDCOLUMNS( VALUES( dClientes[Cliente] ), "@f", [01 Faturamento], "@ly", [22 Faturamento LY], "@s", [18 Situacao Cliente] )
VAR _fNovos = SUMX( FILTER( _por, [@s] = "Novo" ), [@f] )
VAR _fPerd = SUMX( FILTER( _por, ISBLANK( [@f] ) ), [@ly] )
VAR _med = DIVIDE( _fat, _cli )
VAR _top = DIVIDE( SUMX( TOPN( 10, FILTER( _por, [@f] > 0 ), [@f], DESC, dClientes[Cliente], ASC ), [@f] ), _fat )
VAR _dados =
    UNION(
        ROW( "@o", 1, "@n", "Clientes", "@v", FORMAT( _cli, "#,0", "pt-BR" ), "@c", IF( _temLY, IF( _var >= 0, "<span class='ok'>▲ ", "<span class='ruim'>▼ " ) & FORMAT( _var, "+0.0 %;-0.0 %;0.0 %", "pt-BR" ) & " vs. " & _ref & "</span>", "Sem ano anterior" ), "@d", IF( _temLY, "Antes: " & FORMAT( _cliLY, "#,0", "pt-BR" ), "&nbsp;" ) ),
        ROW( "@o", 2, "@n", "Mantidos", "@v", IF( _temLY, FORMAT( [16 Clientes Mantidos], "#,0", "pt-BR" ), "&ndash;" ), "@c", IF( _temLY, FORMAT( DIVIDE( [16 Clientes Mantidos], _cliLY ), "0 %", "pt-BR" ) & " dos que compravam", "&nbsp;" ), "@d", IF( _temLY, "em " & _ref, "&nbsp;" ) ),
        ROW( "@o", 3, "@n", "Novos", "@v", IF( _temLY, FORMAT( [14 Clientes Novos], "#,0", "pt-BR" ), "&ndash;" ), "@c", IF( _temLY, "primeira compra", "&nbsp;" ), "@d", IF( _temLY, "trouxeram " & ( IF( ( _fNovos + 0 ) < 0, "-", "" ) & "R$ " & SWITCH( TRUE(), ABS( ( _fNovos + 0 ) ) >= 1E9, FORMAT( ABS( ( _fNovos + 0 ) ) / 1E9, "0.00", "pt-BR" ) & " bi", ABS( ( _fNovos + 0 ) ) >= 1E6, FORMAT( ABS( ( _fNovos + 0 ) ) / 1E6, "0.0", "pt-BR" ) & " mi", FORMAT( ABS( ( _fNovos + 0 ) ) / 1E3, "0", "pt-BR" ) & " mil" ) ), "&nbsp;" ) ),
        ROW( "@o", 4, "@n", "Voltaram", "@v", IF( _temLY, FORMAT( [17 Clientes Retomados], "#,0", "pt-BR" ), "&ndash;" ), "@c", IF( _temLY, "já tinham comprado", "&nbsp;" ), "@d", IF( _temLY, "mas não em " & _ref, "&nbsp;" ) ),
        ROW( "@o", 5, "@n", "Inativos", "@v", IF( _temLY, FORMAT( [15 Clientes Inativos], "#,0", "pt-BR" ), "&ndash;" ), "@c", IF( _temLY, "não compraram em " & _per, "&nbsp;" ), "@d", IF( _temLY, "valiam " & ( IF( ( _fPerd + 0 ) < 0, "-", "" ) & "R$ " & SWITCH( TRUE(), ABS( ( _fPerd + 0 ) ) >= 1E9, FORMAT( ABS( ( _fPerd + 0 ) ) / 1E9, "0.00", "pt-BR" ) & " bi", ABS( ( _fPerd + 0 ) ) >= 1E6, FORMAT( ABS( ( _fPerd + 0 ) ) / 1E6, "0.0", "pt-BR" ) & " mi", FORMAT( ABS( ( _fPerd + 0 ) ) / 1E3, "0", "pt-BR" ) & " mil" ) ), "&nbsp;" ) ),
        ROW( "@o", 6, "@n", "Média por cliente", "@v", ( IF( _med < 0, "-", "" ) & "R$ " & SWITCH( TRUE(), ABS( _med ) >= 1E9, FORMAT( ABS( _med ) / 1E9, "0.00", "pt-BR" ) & " bi", ABS( _med ) >= 1E6, FORMAT( ABS( _med ) / 1E6, "0.0", "pt-BR" ) & " mi", FORMAT( ABS( _med ) / 1E3, "0", "pt-BR" ) & " mil" ) ), "@c", "10 maiores: " & FORMAT( _top, "0 %", "pt-BR" ), "@d", "do faturamento" )
    )
VAR _css = "<style>.ic{--texto:#111827;--texto-2:#4B5563;--texto-3:#5F6B7A;--ok:#1A7F37;--ruim:#CF222E;--atencao:#8A5C00;--azul:#3987E5;--neutro:#C9D0DA;--trilho:#EBEEF2;font-family:'Segoe UI',sans-serif;color:var(--texto);height:calc(100vh - 6px);box-sizing:border-box;font-variant-numeric:tabular-nums;display:grid;grid-template-columns:repeat(6,minmax(0,1fr));align-items:center}.ic .b{min-width:0;padding:0 10px 0 16px;border-left:1px solid var(--trilho)}.ic .b:first-child{border-left:0}.ic .r{font-size:12px;color:var(--texto-2)}.ic .v{font-size:24px;font-weight:600;line-height:30px;white-space:nowrap}.ic .c{font-size:12px;color:var(--texto-2);white-space:nowrap;line-height:17px}.ic .c span{font-weight:600}.ic .d{font-size:11px;color:var(--texto-3);white-space:nowrap;line-height:16px}.ic .ok{color:var(--ok)}.ic .ruim{color:var(--ruim)}</style>"
RETURN
    SWITCH( TRUE(), ISBLANK( _vend ) || ISBLANK( _ano ), "<style>.vz{font-family:'Segoe UI',sans-serif;color:#4B5563;font-size:13px;height:calc(100vh - 6px);display:flex;align-items:center;justify-content:center;text-align:center}</style><div class='vz'>" & IF( ISBLANK( _vend ), "Escolha um vendedor", "Escolha um ano" ) & "</div>", ISBLANK( _fat ), "<style>.vz{font-family:'Segoe UI',sans-serif;color:#4B5563;font-size:13px;height:calc(100vh - 6px);display:flex;align-items:center;justify-content:center;text-align:center}</style><div class='vz'>Sem vendas de " & _vend & " em " & _ano & "</div>",
        _css & "<div class='ic'>" & CONCATENATEX( _dados, "<div class='b'><div class='r'>" & [@n] & "</div><div class='v'>" & [@v] & "</div><div class='c'>" & [@c] & "</div><div class='d'>" & [@d] & "</div></div>", "", [@o], ASC ) & "</div>" )
```
<!-- gerado:fim medida:76 HTML Indicadores Carteira -->

## 77 HTML Clientes Para Visitar

Os cinco clientes inativos que mais compraram no mesmo período do ano anterior, com cidade e última compra. Guia Minha carteira. Só leitura.

<!-- gerado:inicio medida:77 HTML Clientes Para Visitar -->
- **Tabela:** `_Medidas`
- **Formato:** padrão
- **Usada nas guias:** [Minha carteira](../guias-do-relatorio/minha-carteira.md)
- **Depende de:** [`01 Faturamento`](01-principais.md#01-faturamento), [`15 Clientes Inativos`](01-principais.md#15-clientes-inativos), [`18 Situacao Cliente`](01-principais.md#18-situacao-cliente), [`19 Ultima Compra`](01-principais.md#19-ultima-compra), [`22 Faturamento LY`](02-temporais.md#22-faturamento-ly)
- **É usada por:** nenhuma medida

```dax
VAR _ano = SELECTEDVALUE( dCalendario[Ano] )
VAR _vend = SELECTEDVALUE( dVendedores[Vendedor] )
VAR _mesIni = CALCULATE( MIN( dCalendario[Mês] ), dCalendario[Datas com Venda] = TRUE() )
VAR _mesFim = CALCULATE( MAX( dCalendario[Mês] ), dCalendario[Datas com Venda] = TRUE() )
VAR _nomeFim = LOWER( CALCULATE( MAX( dCalendario[Mes Abreviado] ), dCalendario[Mês] = _mesFim ) )
VAR _meses = SWITCH( TRUE(), _mesIni = 1 && _mesFim = 12, "", _mesIni = _mesFim, _nomeFim & "/", LOWER( CALCULATE( MAX( dCalendario[Mes Abreviado] ), dCalendario[Mês] = _mesIni ) ) & "–" & _nomeFim & "/" )
VAR _ref = _meses & ( _ano - 1 )
VAR _per = IF( _mesIni = _mesFim, _meses, "" ) & _ano
VAR _fat = [01 Faturamento]
VAR _top = 5
VAR _c = FILTER( ADDCOLUMNS( SUMMARIZE( dClientes, dClientes[Cliente], dClientes[Cidade] ), "@f", [01 Faturamento], "@ly", [22 Faturamento LY], "@s", [18 Situacao Cliente] ), ISBLANK( [@f] ) && [@ly] > 0 )
VAR _n = COUNTROWS( _c )
VAR _t = ADDCOLUMNS( TOPN( _top, _c, [@ly], DESC, dClientes[Cliente], ASC ), "@u", [19 Ultima Compra] )
VAR _css = "<style>.pv{--texto:#111827;--texto-2:#4B5563;--texto-3:#5F6B7A;--ok:#1A7F37;--ruim:#CF222E;--atencao:#8A5C00;--azul:#3987E5;--neutro:#C9D0DA;--trilho:#EBEEF2;font-family:'Segoe UI',sans-serif;color:var(--texto);height:calc(100vh - 6px);box-sizing:border-box;font-variant-numeric:tabular-nums;display:flex;flex-direction:column}.pv .l{flex:1 1 0;min-height:0;max-height:40px;display:grid;grid-template-columns:minmax(0,1fr) auto;gap:10px;align-items:center;border-bottom:1px solid var(--trilho);padding:0 8px;font-size:13px}.pv .n{min-width:0;overflow:hidden;text-overflow:ellipsis;white-space:nowrap;font-weight:600;line-height:17px}.pv .n small{display:block;font-size:11px;font-weight:400;color:var(--texto-3);line-height:15px}.pv .x{text-align:right;white-space:nowrap;font-weight:600}.pv .p{flex:none;font-size:12px;color:var(--texto-2);padding:6px 8px 0}.pv .z{margin:auto;font-size:13px;color:var(--texto-2)}</style>"
RETURN
    SWITCH( TRUE(), ISBLANK( _vend ) || ISBLANK( _ano ), "<style>.vz{font-family:'Segoe UI',sans-serif;color:#4B5563;font-size:13px;height:calc(100vh - 6px);display:flex;align-items:center;justify-content:center;text-align:center}</style><div class='vz'>" & IF( ISBLANK( _vend ), "Escolha um vendedor", "Escolha um ano" ) & "</div>", ISBLANK( _fat ), "<style>.vz{font-family:'Segoe UI',sans-serif;color:#4B5563;font-size:13px;height:calc(100vh - 6px);display:flex;align-items:center;justify-content:center;text-align:center}</style><div class='vz'>Sem vendas de " & _vend & " em " & _ano & "</div>",
        _css & "<div class='pv'>" & IF( ISEMPTY( _c ), "<div class='z'>" & IF( ISBLANK( [15 Clientes Inativos] ), "Sem ano anterior para comparar", "Nenhum cliente inativo no período" ) & "</div>",
            CONCATENATEX( _t, "<div class='l'><div class='n'>" & SUBSTITUTE( SUBSTITUTE( dClientes[Cliente], "&", "&amp;" ), "<", "&lt;" ) & "<small>" & dClientes[Cidade] & " · última compra " & FORMAT( [@u], "dd/mm/yyyy" ) & "</small></div><div class='x'>" & ( IF( [@ly] < 0, "-", "" ) & "R$ " & SWITCH( TRUE(), ABS( [@ly] ) >= 1E9, FORMAT( ABS( [@ly] ) / 1E9, "0.00", "pt-BR" ) & " bi", ABS( [@ly] ) >= 1E6, FORMAT( ABS( [@ly] ) / 1E6, "0.0", "pt-BR" ) & " mi", FORMAT( ABS( [@ly] ) / 1E3, "0", "pt-BR" ) & " mil" ) ) & "</div></div>", "", [@ly], DESC, dClientes[Cliente], ASC )
            & "<div class='p'>" & "Valor comprado em " & _ref & IF( _n > _top, " · mais " & FORMAT( _n - _top, "#,0", "pt-BR" ) & " clientes" ) & "</div>" ) & "</div>" )
```
<!-- gerado:fim medida:77 HTML Clientes Para Visitar -->

## 78 HTML Clientes Novos

Os cinco clientes novos de maior faturamento no período, com cidade e primeira compra. Guia Minha carteira. Só leitura.

<!-- gerado:inicio medida:78 HTML Clientes Novos -->
- **Tabela:** `_Medidas`
- **Formato:** padrão
- **Usada nas guias:** [Minha carteira](../guias-do-relatorio/minha-carteira.md)
- **Depende de:** [`01 Faturamento`](01-principais.md#01-faturamento), [`15 Clientes Inativos`](01-principais.md#15-clientes-inativos), [`18 Situacao Cliente`](01-principais.md#18-situacao-cliente), [`22 Faturamento LY`](02-temporais.md#22-faturamento-ly)
- **É usada por:** nenhuma medida

```dax
VAR _ano = SELECTEDVALUE( dCalendario[Ano] )
VAR _vend = SELECTEDVALUE( dVendedores[Vendedor] )
VAR _mesIni = CALCULATE( MIN( dCalendario[Mês] ), dCalendario[Datas com Venda] = TRUE() )
VAR _mesFim = CALCULATE( MAX( dCalendario[Mês] ), dCalendario[Datas com Venda] = TRUE() )
VAR _nomeFim = LOWER( CALCULATE( MAX( dCalendario[Mes Abreviado] ), dCalendario[Mês] = _mesFim ) )
VAR _meses = SWITCH( TRUE(), _mesIni = 1 && _mesFim = 12, "", _mesIni = _mesFim, _nomeFim & "/", LOWER( CALCULATE( MAX( dCalendario[Mes Abreviado] ), dCalendario[Mês] = _mesIni ) ) & "–" & _nomeFim & "/" )
VAR _ref = _meses & ( _ano - 1 )
VAR _per = IF( _mesIni = _mesFim, _meses, "" ) & _ano
VAR _fat = [01 Faturamento]
VAR _top = 5
VAR _c = FILTER( ADDCOLUMNS( SUMMARIZE( dClientes, dClientes[Cliente], dClientes[Cidade] ), "@f", [01 Faturamento], "@ly", [22 Faturamento LY], "@s", [18 Situacao Cliente] ), [@s] = "Novo" && [@f] > 0 )
VAR _n = COUNTROWS( _c )
VAR _t = ADDCOLUMNS( TOPN( _top, _c, [@f], DESC, dClientes[Cliente], ASC ), "@u", CALCULATE( MIN( fVendas[Data Pedido] ), dStatus[Id Status] = 1 ) )
VAR _css = "<style>.nv{--texto:#111827;--texto-2:#4B5563;--texto-3:#5F6B7A;--ok:#1A7F37;--ruim:#CF222E;--atencao:#8A5C00;--azul:#3987E5;--neutro:#C9D0DA;--trilho:#EBEEF2;font-family:'Segoe UI',sans-serif;color:var(--texto);height:calc(100vh - 6px);box-sizing:border-box;font-variant-numeric:tabular-nums;display:flex;flex-direction:column}.nv .l{flex:1 1 0;min-height:0;max-height:40px;display:grid;grid-template-columns:minmax(0,1fr) auto;gap:10px;align-items:center;border-bottom:1px solid var(--trilho);padding:0 8px;font-size:13px}.nv .n{min-width:0;overflow:hidden;text-overflow:ellipsis;white-space:nowrap;font-weight:600;line-height:17px}.nv .n small{display:block;font-size:11px;font-weight:400;color:var(--texto-3);line-height:15px}.nv .x{text-align:right;white-space:nowrap;font-weight:600}.nv .p{flex:none;font-size:12px;color:var(--texto-2);padding:6px 8px 0}.nv .z{margin:auto;font-size:13px;color:var(--texto-2)}</style>"
RETURN
    SWITCH( TRUE(), ISBLANK( _vend ) || ISBLANK( _ano ), "<style>.vz{font-family:'Segoe UI',sans-serif;color:#4B5563;font-size:13px;height:calc(100vh - 6px);display:flex;align-items:center;justify-content:center;text-align:center}</style><div class='vz'>" & IF( ISBLANK( _vend ), "Escolha um vendedor", "Escolha um ano" ) & "</div>", ISBLANK( _fat ), "<style>.vz{font-family:'Segoe UI',sans-serif;color:#4B5563;font-size:13px;height:calc(100vh - 6px);display:flex;align-items:center;justify-content:center;text-align:center}</style><div class='vz'>Sem vendas de " & _vend & " em " & _ano & "</div>",
        _css & "<div class='nv'>" & IF( ISEMPTY( _c ), "<div class='z'>" & IF( ISBLANK( [15 Clientes Inativos] ), "Sem ano anterior para comparar", "Nenhum cliente novo no período" ) & "</div>",
            CONCATENATEX( _t, "<div class='l'><div class='n'>" & SUBSTITUTE( SUBSTITUTE( dClientes[Cliente], "&", "&amp;" ), "<", "&lt;" ) & "<small>" & dClientes[Cidade] & " · primeira compra " & FORMAT( [@u], "dd/mm/yyyy" ) & "</small></div><div class='x'>" & ( IF( [@f] < 0, "-", "" ) & "R$ " & SWITCH( TRUE(), ABS( [@f] ) >= 1E9, FORMAT( ABS( [@f] ) / 1E9, "0.00", "pt-BR" ) & " bi", ABS( [@f] ) >= 1E6, FORMAT( ABS( [@f] ) / 1E6, "0.0", "pt-BR" ) & " mi", FORMAT( ABS( [@f] ) / 1E3, "0", "pt-BR" ) & " mil" ) ) & "</div></div>", "", [@f], DESC, dClientes[Cliente], ASC )
            & "<div class='p'>" & "Valor comprado em " & _per & IF( _n > _top, " · mais " & FORMAT( _n - _top, "#,0", "pt-BR" ) & " clientes" ) & "</div>" ) & "</div>" )
```
<!-- gerado:fim medida:78 HTML Clientes Novos -->

## 79 HTML Contexto Equipe

Etiqueta do cabeçalho da guia Equipe: gerente, quantidade de vendedores e ano escolhidos.

<!-- gerado:inicio medida:79 HTML Contexto Equipe -->
- **Tabela:** `_Medidas`
- **Formato:** padrão
- **Usada nas guias:** [Equipe](../guias-do-relatorio/equipe.md), [Vendedores da equipe](../guias-do-relatorio/vendedores-da-equipe.md), [Explorar](../guias-do-relatorio/explorar.md), [Insights](../guias-do-relatorio/insights.md)
- **Depende de:** nenhuma medida
- **É usada por:** nenhuma medida

```dax
VAR _ano = SELECTEDVALUE( dCalendario[Ano] )
VAR _ger = SELECTEDVALUE( dVendedores[Gerente] )
VAR _n = COUNTROWS( VALUES( dVendedores[Vendedor] ) )
RETURN
    "<style>.cx{--texto:#111827;--texto-2:#4B5563;--texto-3:#5F6B7A;--ok:#1A7F37;--ruim:#CF222E;--atencao:#8A5C00;--azul:#3987E5;--neutro:#C9D0DA;--trilho:#EBEEF2;font-family:'Segoe UI',sans-serif;color:var(--texto);height:calc(100vh - 6px);box-sizing:border-box;font-variant-numeric:tabular-nums;display:flex;align-items:center;justify-content:flex-end;font-size:12px;color:var(--texto-2);white-space:nowrap;overflow:hidden}.cx span{border:1px solid #E1E5EA;background:#fff;border-radius:999px;padding:4px 12px;overflow:hidden;text-overflow:ellipsis}.cx b{color:var(--texto);font-weight:600}</style><div class='cx'><span>"
        & IF( ISBLANK( _ger ), "Escolha um gerente", "<b>" & _ger & "</b> · " & _n & " vendedores" ) & IF( ISBLANK( _ano ), "", " · " & _ano ) & "</span></div>"
```
<!-- gerado:fim medida:79 HTML Contexto Equipe -->

## 80 HTML Indicadores Equipe

Cinco indicadores da guia Equipe: faturamento, meta comparável, resultado, margem e clientes atendidos, contra o mesmo período do ano anterior. Pede um gerente e um ano. Só leitura.

<!-- gerado:inicio medida:80 HTML Indicadores Equipe -->
- **Tabela:** `_Medidas`
- **Formato:** padrão
- **Usada nas guias:** [Equipe](../guias-do-relatorio/equipe.md)
- **Depende de:** [`01 Faturamento`](01-principais.md#01-faturamento), [`09 Resultado`](01-principais.md#09-resultado), [`10 Margem`](01-principais.md#10-margem), [`12 Positivação Clientes`](01-principais.md#12-positivacao-clientes), [`22 Faturamento LY`](02-temporais.md#22-faturamento-ly), [`23 Faturamento YoY %`](02-temporais.md#23-faturamento-yoy), [`26 Margem LY`](02-temporais.md#26-margem-ly), [`30 Resultado LY`](02-temporais.md#30-resultado-ly), [`31 Resultado YoY %`](02-temporais.md#31-resultado-yoy), [`36 Margem YoY p.p.`](02-temporais.md#36-margem-yoy-pp), [`43 Meta Comparavel`](01-principais.md#43-meta-comparavel), [`44 Porcentagem Meta Comparavel`](01-principais.md#44-porcentagem-meta-comparavel)
- **É usada por:** nenhuma medida

```dax
VAR _ano = SELECTEDVALUE( dCalendario[Ano] )
VAR _ger = SELECTEDVALUE( dVendedores[Gerente] )
VAR _mesIni = CALCULATE( MIN( dCalendario[Mês] ), dCalendario[Datas com Venda] = TRUE() )
VAR _mesFim = CALCULATE( MAX( dCalendario[Mês] ), dCalendario[Datas com Venda] = TRUE() )
VAR _nomeFim = LOWER( CALCULATE( MAX( dCalendario[Mes Abreviado] ), dCalendario[Mês] = _mesFim ) )
VAR _meses = SWITCH( TRUE(), _mesIni = 1 && _mesFim = 12, "", _mesIni = _mesFim, _nomeFim & "/", LOWER( CALCULATE( MAX( dCalendario[Mes Abreviado] ), dCalendario[Mês] = _mesIni ) ) & "–" & _nomeFim & "/" )
VAR _ref = _meses & ( _ano - 1 )
VAR _per = IF( _mesIni = _mesFim, _meses, "" ) & _ano
VAR _fat = [01 Faturamento]
VAR _meta = [43 Meta Comparavel]
VAR _pm = [44 Porcentagem Meta Comparavel]
VAR _corM = SWITCH( TRUE(), _pm >= 1, "ok", _pm >= 0.9, "atencao", "ruim" )
VAR _dif = _fat - _meta
VAR _cli = [12 Positivação Clientes]
VAR _cliLY = CALCULATE( [12 Positivação Clientes], CALCULATETABLE( SAMEPERIODLASTYEAR( dCalendario[Id Data] ), dCalendario[Datas com Venda] = TRUE() ) )
VAR _base = COUNTROWS( ALL( dClientes ) )
VAR _dados =
    UNION(
        ROW( "@o", 1, "@nome", "Faturamento", "@v", _fat, "@var", [23 Faturamento YoY %], "@ly", [22 Faturamento LY] ),
        ROW( "@o", 3, "@nome", "Resultado", "@v", [09 Resultado], "@var", [31 Resultado YoY %], "@ly", [30 Resultado LY] ),
        ROW( "@o", 4, "@nome", "Margem", "@v", [10 Margem], "@var", [36 Margem YoY p.p.], "@ly", [26 Margem LY] ),
        ROW( "@o", 5, "@nome", "Clientes atendidos", "@v", _cli, "@var", DIVIDE( _cli - _cliLY, _cliLY ), "@ly", _cliLY )
    )
VAR _css = "<style>.ie{--texto:#111827;--texto-2:#4B5563;--texto-3:#5F6B7A;--ok:#1A7F37;--ruim:#CF222E;--atencao:#8A5C00;--azul:#3987E5;--neutro:#C9D0DA;--trilho:#EBEEF2;font-family:'Segoe UI',sans-serif;color:var(--texto);height:calc(100vh - 6px);box-sizing:border-box;font-variant-numeric:tabular-nums;display:grid;grid-template-columns:1fr 1.25fr 1fr 1fr 1fr;align-items:center}.ie .b{min-width:0;padding:0 16px;border-left:1px solid var(--trilho)}.ie .b:first-child{border-left:0}.ie .r{font-size:12px;color:var(--texto-2)}.ie .v{font-size:24px;font-weight:600;line-height:30px;white-space:nowrap}.ie .v small{font-size:12px;font-weight:400;color:var(--texto-2)}.ie .c{font-size:12px;font-weight:600;color:var(--texto-2);white-space:nowrap;line-height:17px}.ie .d{font-size:11px;color:var(--texto-3);white-space:nowrap;line-height:16px}.ie .ok{color:var(--ok)}.ie .ruim{color:var(--ruim)}.ie .atencao{color:var(--atencao)}.ie .t{height:8px;border-radius:4px;background:var(--trilho);overflow:hidden;margin:4px 0 5px}.ie .t i{display:block;height:8px;border-radius:4px;background:currentColor}</style>"
VAR _blocoMeta =
    "<div class='b'><div class='r'>Meta da equipe</div>"
        & IF( ISBLANK( _pm ), "<div class='v'>&ndash;</div><div class='c'>Não se aplica a este filtro</div><div class='d'>A meta existe só por vendedor e mês</div>",
            "<div class='v'>" & FORMAT( _pm, "0.0 %", "pt-BR" ) & " <small>de " & ( IF( _meta < 0, "-", "" ) & "R$ " & SWITCH( TRUE(), ABS( _meta ) >= 1E9, FORMAT( ABS( _meta ) / 1E9, "0.00", "pt-BR" ) & " bi", ABS( _meta ) >= 1E6, FORMAT( ABS( _meta ) / 1E6, "0.0", "pt-BR" ) & " mi", FORMAT( ABS( _meta ) / 1E3, "0", "pt-BR" ) & " mil" ) ) & "</small></div><div class='t " & _corM & "'><i style='width:" & FORMAT( MIN( _pm, 1 ) * 100, "0.0", "en-US" ) & "%'></i></div><div class='c " & _corM & "'>" & IF( _dif >= 0, "Passou " & ( IF( _dif < 0, "-", "" ) & "R$ " & SWITCH( TRUE(), ABS( _dif ) >= 1E9, FORMAT( ABS( _dif ) / 1E9, "0.00", "pt-BR" ) & " bi", ABS( _dif ) >= 1E6, FORMAT( ABS( _dif ) / 1E6, "0.0", "pt-BR" ) & " mi", FORMAT( ABS( _dif ) / 1E3, "0", "pt-BR" ) & " mil" ) ), "Faltaram " & ( IF( ( - _dif ) < 0, "-", "" ) & "R$ " & SWITCH( TRUE(), ABS( ( - _dif ) ) >= 1E9, FORMAT( ABS( ( - _dif ) ) / 1E9, "0.00", "pt-BR" ) & " bi", ABS( ( - _dif ) ) >= 1E6, FORMAT( ABS( ( - _dif ) ) / 1E6, "0.0", "pt-BR" ) & " mi", FORMAT( ABS( ( - _dif ) ) / 1E3, "0", "pt-BR" ) & " mil" ) ) ) & "</div>" ) & "</div>"
VAR _blocos =
    CONCATENATEX( _dados,
        VAR _o = [@o]
        VAR _v = [@v]
        VAR _ly = [@ly]
        VAR _d = [@var]
        VAR _txt = SWITCH( TRUE(), ISBLANK( _v ), "&ndash;", _o = 4, FORMAT( _v, "0.0 %", "pt-BR" ), _o = 5, FORMAT( _v, "#,0", "pt-BR" ), ( IF( _v < 0, "-", "" ) & "R$ " & SWITCH( TRUE(), ABS( _v ) >= 1E9, FORMAT( ABS( _v ) / 1E9, "0.00", "pt-BR" ) & " bi", ABS( _v ) >= 1E6, FORMAT( ABS( _v ) / 1E6, "0.0", "pt-BR" ) & " mi", FORMAT( ABS( _v ) / 1E3, "0", "pt-BR" ) & " mil" ) ) )
        VAR _cmp =
            IF( ISBLANK( _ly ), "<div class='c'>Sem ano anterior</div>",
                "<div class='c " & SWITCH( TRUE(), _d > 0, "ok'>▲ ", _d < 0, "ruim'>▼ ", "'>" ) & IF( _o = 4, FORMAT( _d, "+0.0;-0.0;0.0", "pt-BR" ) & " p.p.", FORMAT( _d, "+0.0 %;-0.0 %;0.0 %", "pt-BR" ) ) & " vs. " & _ref & "</div>" )
        VAR _det =
            SWITCH( TRUE(),
                _o = 5, "de " & FORMAT( _base, "#,0", "pt-BR" ) & " no cadastro" & IF( ISBLANK( _ly ), "", "; antes: " & FORMAT( _ly, "#,0", "pt-BR" ) ),
                ISBLANK( _ly ), "&nbsp;",
                _o = 4, "Antes: " & FORMAT( _ly, "0.0 %", "pt-BR" ),
                "Antes: " & ( IF( _ly < 0, "-", "" ) & "R$ " & SWITCH( TRUE(), ABS( _ly ) >= 1E9, FORMAT( ABS( _ly ) / 1E9, "0.00", "pt-BR" ) & " bi", ABS( _ly ) >= 1E6, FORMAT( ABS( _ly ) / 1E6, "0.0", "pt-BR" ) & " mi", FORMAT( ABS( _ly ) / 1E3, "0", "pt-BR" ) & " mil" ) ) )
        RETURN "<div class='b'><div class='r'>" & [@nome] & "</div><div class='v'>" & _txt & "</div>" & _cmp & "<div class='d'>" & _det & "</div></div>" & IF( _o = 1, _blocoMeta, "" ),
        "", [@o], ASC )
RETURN
    SWITCH( TRUE(), ISBLANK( _ger ) || ISBLANK( _ano ), "<style>.vz{font-family:'Segoe UI',sans-serif;color:#4B5563;font-size:13px;height:calc(100vh - 6px);display:flex;align-items:center;justify-content:center;text-align:center}</style><div class='vz'>" & IF( ISBLANK( _ger ), "Escolha um gerente", "Escolha um ano" ) & "</div>", ISBLANK( [01 Faturamento] ), "<style>.vz{font-family:'Segoe UI',sans-serif;color:#4B5563;font-size:13px;height:calc(100vh - 6px);display:flex;align-items:center;justify-content:center;text-align:center}</style><div class='vz'>Sem vendas da equipe " & _ger & " em " & _ano & "</div>", _css & "<div class='ie'>" & _blocos & "</div>" )
```
<!-- gerado:fim medida:80 HTML Indicadores Equipe -->

## 81 HTML Ranking Equipe

Ranking dos vendedores da equipe por faturamento, com a variação contra o ano anterior e a % da meta. Guia Equipe. Só leitura.

<!-- gerado:inicio medida:81 HTML Ranking Equipe -->
- **Tabela:** `_Medidas`
- **Formato:** padrão
- **Usada nas guias:** [Equipe](../guias-do-relatorio/equipe.md)
- **Depende de:** [`01 Faturamento`](01-principais.md#01-faturamento), [`23 Faturamento YoY %`](02-temporais.md#23-faturamento-yoy), [`43 Meta Comparavel`](01-principais.md#43-meta-comparavel), [`44 Porcentagem Meta Comparavel`](01-principais.md#44-porcentagem-meta-comparavel)
- **É usada por:** nenhuma medida

```dax
VAR _ano = SELECTEDVALUE( dCalendario[Ano] )
VAR _ger = SELECTEDVALUE( dVendedores[Gerente] )
VAR _time = ADDCOLUMNS( CALCULATETABLE( VALUES( dVendedores[Vendedor] ), dVendedores[Gerente] = _ger ), "@f", [01 Faturamento], "@y", [23 Faturamento YoY %], "@p", [44 Porcentagem Meta Comparavel], "@m", [43 Meta Comparavel] )
VAR _tab = FILTER( _time, NOT ISBLANK( [@f] ) )
VAR _max = MAXX( _tab, [@f] )
VAR _css = "<style>.re{--texto:#111827;--texto-2:#4B5563;--texto-3:#5F6B7A;--ok:#1A7F37;--ruim:#CF222E;--atencao:#8A5C00;--azul:#3987E5;--neutro:#C9D0DA;--trilho:#EBEEF2;font-family:'Segoe UI',sans-serif;color:var(--texto);height:calc(100vh - 6px);box-sizing:border-box;font-variant-numeric:tabular-nums;display:flex;flex-direction:column}.re .l{flex:1 1 0;min-height:0;max-height:44px;display:grid;grid-template-columns:62px minmax(0,1fr) 64px 58px 42px;gap:8px;align-items:center;font-size:12px;padding:0 8px;border-bottom:1px solid var(--trilho)}.re .l:last-child{border-bottom:0}.re .h{flex:none;height:22px;font-size:11px;color:var(--texto-3)}.re .n{font-weight:600;overflow:hidden;text-overflow:ellipsis;white-space:nowrap}.re .h .n{font-weight:400}.re .t i{display:block;height:10px;border-radius:0 4px 4px 0;background:var(--neutro)}.re .um .t i{background:var(--azul)}.re .x{text-align:right;white-space:nowrap}.re .ok{color:var(--ok)}.re .ruim{color:var(--ruim)}.re .atencao{color:var(--atencao)}</style>"
RETURN
    SWITCH( TRUE(), ISBLANK( _ger ) || ISBLANK( _ano ), "<style>.vz{font-family:'Segoe UI',sans-serif;color:#4B5563;font-size:13px;height:calc(100vh - 6px);display:flex;align-items:center;justify-content:center;text-align:center}</style><div class='vz'>" & IF( ISBLANK( _ger ), "Escolha um gerente", "Escolha um ano" ) & "</div>", ISBLANK( [01 Faturamento] ), "<style>.vz{font-family:'Segoe UI',sans-serif;color:#4B5563;font-size:13px;height:calc(100vh - 6px);display:flex;align-items:center;justify-content:center;text-align:center}</style><div class='vz'>Sem vendas da equipe " & _ger & " em " & _ano & "</div>",
        _css & "<div class='re'><div class='l h'><span class='n'>Vendedor</span><span></span><span class='x'>Faturam.</span><span class='x'>vs. ano ant.</span><span class='x'>Meta</span></div>"
            & CONCATENATEX( _tab,
                VAR _f = [@f]
                VAR _y = [@y]
                VAR _p = [@p]
                RETURN "<div class='l" & IF( _f = _max, " um" ) & "'><span class='n'>" & dVendedores[Vendedor] & "</span><span class='t'><i style='width:" & FORMAT( DIVIDE( _f, _max ) * 100, "0.0", "en-US" ) & "%'></i></span><span class='x'>" & ( IF( _f < 0, "-", "" ) & "R$ " & SWITCH( TRUE(), ABS( _f ) >= 1E9, FORMAT( ABS( _f ) / 1E9, "0.00", "pt-BR" ) & " bi", ABS( _f ) >= 1E6, FORMAT( ABS( _f ) / 1E6, "0.0", "pt-BR" ) & " mi", FORMAT( ABS( _f ) / 1E3, "0", "pt-BR" ) & " mil" ) ) & "</span><span class='x " & IF( ISBLANK( _y ), "'>&ndash;", IF( _y >= 0, "ok'>▲ ", "ruim'>▼ " ) & FORMAT( _y, "+0 %;-0 %;0 %", "pt-BR" ) ) & "</span><span class='x " & IF( ISBLANK( _p ), "'>&ndash;", SWITCH( TRUE(), _p >= 1, "ok", _p >= 0.9, "atencao", "ruim" ) & "'>" & FORMAT( _p, "0 %", "pt-BR" ) ) & "</span></div>",
                "", [@f], DESC, dVendedores[Vendedor], ASC ) & "</div>" )
```
<!-- gerado:fim medida:81 HTML Ranking Equipe -->

## 82 HTML Pontos de Atencao

Até quatro frases calculadas para a equipe: maior queda ou menor avanço, unidade com a menor margem, quem mais pesa no que faltou para as metas e quem bateu a meta em mais meses. Guia Equipe. Só leitura.

<!-- gerado:inicio medida:82 HTML Pontos de Atencao -->
- **Tabela:** `_Medidas`
- **Formato:** padrão
- **Usada nas guias:** [Equipe](../guias-do-relatorio/equipe.md)
- **Depende de:** [`01 Faturamento`](01-principais.md#01-faturamento), [`10 Margem`](01-principais.md#10-margem), [`23 Faturamento YoY %`](02-temporais.md#23-faturamento-yoy), [`43 Meta Comparavel`](01-principais.md#43-meta-comparavel), [`44 Porcentagem Meta Comparavel`](01-principais.md#44-porcentagem-meta-comparavel)
- **É usada por:** nenhuma medida

```dax
VAR _ano = SELECTEDVALUE( dCalendario[Ano] )
VAR _ger = SELECTEDVALUE( dVendedores[Gerente] )
VAR _mesIni = CALCULATE( MIN( dCalendario[Mês] ), dCalendario[Datas com Venda] = TRUE() )
VAR _mesFim = CALCULATE( MAX( dCalendario[Mês] ), dCalendario[Datas com Venda] = TRUE() )
VAR _nomeFim = LOWER( CALCULATE( MAX( dCalendario[Mes Abreviado] ), dCalendario[Mês] = _mesFim ) )
VAR _meses = SWITCH( TRUE(), _mesIni = 1 && _mesFim = 12, "", _mesIni = _mesFim, _nomeFim & "/", LOWER( CALCULATE( MAX( dCalendario[Mes Abreviado] ), dCalendario[Mês] = _mesIni ) ) & "–" & _nomeFim & "/" )
VAR _ref = _meses & ( _ano - 1 )
VAR _per = IF( _mesIni = _mesFim, _meses, "" ) & _ano
VAR _time = ADDCOLUMNS( CALCULATETABLE( VALUES( dVendedores[Vendedor] ), dVendedores[Gerente] = _ger ), "@f", [01 Faturamento], "@y", [23 Faturamento YoY %], "@p", [44 Porcentagem Meta Comparavel], "@m", [43 Meta Comparavel] )
VAR _mg = [10 Margem]
VAR _q = TOPN( 1, FILTER( _time, NOT ISBLANK( [@y] ) ), [@y], ASC, dVendedores[Vendedor], ASC )
VAR _qn = MAXX( _q, dVendedores[Vendedor] )
VAR _qv = MAXX( _q, [@y] )
VAR _uni = FILTER( ADDCOLUMNS( VALUES( dUnidades[Unidade] ), "@mg", [10 Margem] ), NOT ISBLANK( [@mg] ) )
VAR _u = TOPN( 1, _uni, [@mg], ASC, dUnidades[Unidade], ASC )
VAR _un = MAXX( _u, dUnidades[Unidade] )
VAR _uv = MAXX( _u, [@mg] )
VAR _fa = TOPN( 1, FILTER( _time, [@m] > 0 && [@f] < [@m] ), [@m] - [@f], DESC, dVendedores[Vendedor], ASC )
VAR _fn = MAXX( _fa, dVendedores[Vendedor] )
VAR _fv = MAXX( _fa, [@m] - [@f] )
VAR _falta = SUMX( FILTER( _time, [@m] > 0 && [@f] < [@m] ), [@m] - [@f] )
VAR _mesesV = FILTER( VALUES( dCalendario[Mês] ), NOT ISBLANK( [01 Faturamento] ) )
VAR _nm = COUNTROWS( _mesesV )
VAR _bat = ADDCOLUMNS( SELECTCOLUMNS( _time, "@v", dVendedores[Vendedor] ), "@q", VAR _v = [@v] RETURN COUNTROWS( FILTER( _mesesV, CALCULATE( [44 Porcentagem Meta Comparavel], dVendedores[Vendedor] = _v ) >= 1 ) ) + 0 )
VAR _bq = MAXX( _bat, [@q] )
VAR _b = FILTER( _bat, [@q] = _bq )
VAR _bk = COUNTROWS( _b )
VAR _bn = CONCATENATEX( _b, "<b>" & [@v] & "</b>", IF( _bk = 2, " e ", ", " ), [@v], ASC )
VAR _css = "<style>.pa{--texto:#111827;--texto-2:#4B5563;--texto-3:#5F6B7A;--ok:#1A7F37;--ruim:#CF222E;--atencao:#8A5C00;--azul:#3987E5;--neutro:#C9D0DA;--trilho:#EBEEF2;font-family:'Segoe UI',sans-serif;color:var(--texto);height:calc(100vh - 6px);box-sizing:border-box;font-variant-numeric:tabular-nums;display:flex;flex-direction:column;gap:6px}.pa .i{flex:1 1 0;min-height:0;max-height:48px;display:flex;align-items:center;font-size:12px;line-height:16px;color:var(--texto-2);border-left:3px solid var(--neutro);background:#F7F8FA;border-radius:0 8px 8px 0;padding:0 10px}.pa b{color:var(--texto);font-weight:600;white-space:nowrap}.pa .ruim{border-color:var(--ruim)}.pa .atencao{border-color:var(--atencao)}.pa .ok{border-color:var(--ok)}</style>"
RETURN
    SWITCH( TRUE(), ISBLANK( _ger ) || ISBLANK( _ano ), "<style>.vz{font-family:'Segoe UI',sans-serif;color:#4B5563;font-size:13px;height:calc(100vh - 6px);display:flex;align-items:center;justify-content:center;text-align:center}</style><div class='vz'>" & IF( ISBLANK( _ger ), "Escolha um gerente", "Escolha um ano" ) & "</div>", ISBLANK( [01 Faturamento] ), "<style>.vz{font-family:'Segoe UI',sans-serif;color:#4B5563;font-size:13px;height:calc(100vh - 6px);display:flex;align-items:center;justify-content:center;text-align:center}</style><div class='vz'>Sem vendas da equipe " & _ger & " em " & _ano & "</div>",
        _css & "<div class='pa'>"
            & IF( ISBLANK( _qv ), "", IF( _qv < 0,
                "<div class='i ruim'><span><b>" & _qn & "</b> caiu <b>" & FORMAT( ( - _qv ), "0.0 %", "pt-BR" ) & "</b> contra " & _ref & ", a maior queda da equipe.</span></div>",
                "<div class='i'><span><b>" & _qn & "</b> cresceu <b>" & FORMAT( _qv, "0.0 %", "pt-BR" ) & "</b> contra " & _ref & ", o menor avanço da equipe.</span></div>" ) )
            & IF( COUNTROWS( _uni ) < 2, "", "<div class='i atencao'><span><b>" & _un & "</b> tem a menor margem: <b>" & FORMAT( _uv, "0.0 %", "pt-BR" ) & "</b>, " & FORMAT( ( _mg - _uv ) * 100, "0.0", "pt-BR" ) & " p.p. abaixo da equipe.</span></div>" )
            & IF( ISBLANK( _fv ), "", "<div class='i atencao'><span><b>" & _fn & "</b> responde por <b>" & FORMAT( DIVIDE( _fv, _falta ), "0 %", "pt-BR" ) & "</b> do que faltou para as metas <span style='white-space:nowrap'>(" & ( IF( _fv < 0, "-", "" ) & "R$ " & SWITCH( TRUE(), ABS( _fv ) >= 1E9, FORMAT( ABS( _fv ) / 1E9, "0.00", "pt-BR" ) & " bi", ABS( _fv ) >= 1E6, FORMAT( ABS( _fv ) / 1E6, "0.0", "pt-BR" ) & " mi", FORMAT( ABS( _fv ) / 1E3, "0", "pt-BR" ) & " mil" ) ) & ").</span></span></div>" )
            & IF( _bq > 0 && _nm > 1, "<div class='i ok'><span>" & IF( _bk = COUNTROWS( _bat ) && _bk > 1, "<b>Cada vendedor</b> bateu a meta em <b>" & _bq & " de " & _nm & "</b> meses.", _bn & IF( _bk > 1, " bateram", " bateu" ) & " a meta em <b>" & _bq & " de " & _nm & "</b> meses, o maior número da equipe." ) & "</span></div>" )
            & "</div>" )
```
<!-- gerado:fim medida:82 HTML Pontos de Atencao -->

## 83 HTML Destaques Vendedores

Cinco destaques da guia Vendedores da equipe: quantos bateram a meta, maior faturamento, maior crescimento ou menor queda, maior margem e maior carteira. Pede um gerente e um ano. Só leitura.

<!-- gerado:inicio medida:83 HTML Destaques Vendedores -->
- **Tabela:** `_Medidas`
- **Formato:** padrão
- **Usada nas guias:** [Vendedores da equipe](../guias-do-relatorio/vendedores-da-equipe.md)
- **Depende de:** [`01 Faturamento`](01-principais.md#01-faturamento), [`10 Margem`](01-principais.md#10-margem), [`12 Positivação Clientes`](01-principais.md#12-positivacao-clientes), [`23 Faturamento YoY %`](02-temporais.md#23-faturamento-yoy), [`44 Porcentagem Meta Comparavel`](01-principais.md#44-porcentagem-meta-comparavel)
- **É usada por:** nenhuma medida

```dax
VAR _ano = SELECTEDVALUE( dCalendario[Ano] )
VAR _ger = SELECTEDVALUE( dVendedores[Gerente] )
VAR _mesIni = CALCULATE( MIN( dCalendario[Mês] ), dCalendario[Datas com Venda] = TRUE() )
VAR _mesFim = CALCULATE( MAX( dCalendario[Mês] ), dCalendario[Datas com Venda] = TRUE() )
VAR _nomeFim = LOWER( CALCULATE( MAX( dCalendario[Mes Abreviado] ), dCalendario[Mês] = _mesFim ) )
VAR _meses = SWITCH( TRUE(), _mesIni = 1 && _mesFim = 12, "", _mesIni = _mesFim, _nomeFim & "/", LOWER( CALCULATE( MAX( dCalendario[Mes Abreviado] ), dCalendario[Mês] = _mesIni ) ) & "–" & _nomeFim & "/" )
VAR _ref = _meses & ( _ano - 1 )
VAR _per = IF( _mesIni = _mesFim, _meses, "" ) & _ano
VAR _time = FILTER( ADDCOLUMNS( CALCULATETABLE( VALUES( dVendedores[Vendedor] ), dVendedores[Gerente] = _ger ), "@f", [01 Faturamento], "@y", [23 Faturamento YoY %], "@p", [44 Porcentagem Meta Comparavel], "@m", [10 Margem], "@c", [12 Positivação Clientes] ), NOT ISBLANK( [@f] ) )
VAR _n = COUNTROWS( _time )
VAR _comMeta = COUNTROWS( FILTER( _time, NOT ISBLANK( [@p] ) ) )
VAR _ac = COUNTROWS( FILTER( _time, [@p] >= 1 ) ) + 0
VAR _nomes = CONCATENATEX( FILTER( _time, [@p] >= 1 ), dVendedores[Vendedor], ", ", [@p], DESC )
VAR _pt = TOPN( 1, _time, [@p], DESC, dVendedores[Vendedor], ASC )
VAR _ft = TOPN( 1, _time, [@f], DESC, dVendedores[Vendedor], ASC )
VAR _mt = TOPN( 1, _time, [@m], DESC, dVendedores[Vendedor], ASC )
VAR _ct = TOPN( 1, _time, [@c], DESC, dVendedores[Vendedor], ASC )
VAR _yt = TOPN( 1, FILTER( _time, NOT ISBLANK( [@y] ) ), [@y], DESC, dVendedores[Vendedor], ASC )
VAR _yv = MAXX( _yt, [@y] )
VAR _corA = SWITCH( TRUE(), ISBLANK( _comMeta ), "", _ac = _n, "ok", _ac = 0, "ruim", "atencao" )
VAR _css = "<style>.dv{--texto:#111827;--texto-2:#4B5563;--texto-3:#5F6B7A;--ok:#1A7F37;--ruim:#CF222E;--atencao:#8A5C00;--azul:#3987E5;--neutro:#C9D0DA;--trilho:#EBEEF2;font-family:'Segoe UI',sans-serif;color:var(--texto);height:calc(100vh - 6px);box-sizing:border-box;font-variant-numeric:tabular-nums;display:grid;grid-template-columns:repeat(5,1fr);align-items:center}.dv .b{min-width:0;padding:0 16px;border-left:1px solid var(--trilho)}.dv .b:first-child{border-left:0}.dv .r{font-size:12px;color:var(--texto-2)}.dv .v{font-size:24px;font-weight:600;height:30px;line-height:30px;white-space:nowrap;overflow:hidden;text-overflow:ellipsis}.dv .v small{line-height:1;font-size:12px;font-weight:400;color:var(--texto-2)}.dv .c{font-size:12px;font-weight:600;white-space:nowrap;line-height:17px}.dv .d{font-size:11px;color:var(--texto-3);white-space:nowrap;line-height:16px;overflow:hidden;text-overflow:ellipsis}.dv .ok{color:var(--ok)}.dv .ruim{color:var(--ruim)}.dv .atencao{color:var(--atencao)}</style>"
RETURN
    SWITCH( TRUE(), ISBLANK( _ger ) || ISBLANK( _ano ), "<style>.vz{font-family:'Segoe UI',sans-serif;color:#4B5563;font-size:13px;height:calc(100vh - 6px);display:flex;align-items:center;justify-content:center;text-align:center}</style><div class='vz'>" & IF( ISBLANK( _ger ), "Escolha um gerente", "Escolha um ano" ) & "</div>", ISBLANK( [01 Faturamento] ), "<style>.vz{font-family:'Segoe UI',sans-serif;color:#4B5563;font-size:13px;height:calc(100vh - 6px);display:flex;align-items:center;justify-content:center;text-align:center}</style><div class='vz'>Sem vendas da equipe " & _ger & " em " & _ano & "</div>",
        _css & "<div class='dv'>"
            & "<div class='b'><div class='r'>Bateram a meta</div>" & IF( ISBLANK( _comMeta ), "<div class='v'>&ndash;</div><div class='c'>Não se aplica a este filtro</div><div class='d'>&nbsp;</div>", "<div class='v " & _corA & "'>" & _ac & " <small>de " & _n & " vendedores</small></div><div class='c'>" & IF( _ac = 0, "Mais perto: " & MAXX( _pt, dVendedores[Vendedor] ), _nomes ) & "</div><div class='d'>" & IF( _ac = 0, FORMAT( MAXX( _pt, [@p] ), "0.0 %", "pt-BR" ) & " da meta", "Meta da equipe: " & FORMAT( [44 Porcentagem Meta Comparavel], "0.0 %", "pt-BR" ) ) & "</div>" ) & "</div>"
            & "<div class='b'><div class='r'>Maior faturamento</div><div class='v'>" & MAXX( _ft, dVendedores[Vendedor] ) & "</div><div class='c'>" & ( IF( MAXX( _ft, [@f] ) < 0, "-", "" ) & "R$ " & SWITCH( TRUE(), ABS( MAXX( _ft, [@f] ) ) >= 1E9, FORMAT( ABS( MAXX( _ft, [@f] ) ) / 1E9, "0.00", "pt-BR" ) & " bi", ABS( MAXX( _ft, [@f] ) ) >= 1E6, FORMAT( ABS( MAXX( _ft, [@f] ) ) / 1E6, "0.0", "pt-BR" ) & " mi", FORMAT( ABS( MAXX( _ft, [@f] ) ) / 1E3, "0", "pt-BR" ) & " mil" ) ) & "</div><div class='d'>" & FORMAT( DIVIDE( MAXX( _ft, [@f] ), SUMX( _time, [@f] ) ), "0 %", "pt-BR" ) & " do faturamento da equipe</div></div>"
            & "<div class='b'><div class='r'>" & IF( _yv < 0, "Menor queda", "Maior crescimento" ) & "</div>" & IF( ISBLANK( _yv ), "<div class='v'>&ndash;</div><div class='c'>Sem ano anterior</div><div class='d'>&nbsp;</div>", "<div class='v'>" & MAXX( _yt, dVendedores[Vendedor] ) & "</div><div class='c " & IF( _yv >= 0, "ok'>▲ ", "ruim'>▼ " ) & FORMAT( _yv, "+0.0 %;-0.0 %;0.0 %", "pt-BR" ) & " vs. " & _ref & "</div><div class='d'>Equipe: " & FORMAT( [23 Faturamento YoY %], "+0.0 %;-0.0 %;0.0 %", "pt-BR" ) & "</div>" ) & "</div>"
            & "<div class='b'><div class='r'>Maior margem</div><div class='v'>" & MAXX( _mt, dVendedores[Vendedor] ) & "</div><div class='c'>" & FORMAT( MAXX( _mt, [@m] ), "0.0 %", "pt-BR" ) & "</div><div class='d'>Equipe: " & FORMAT( [10 Margem], "0.0 %", "pt-BR" ) & "</div></div>"
            & "<div class='b'><div class='r'>Maior carteira</div><div class='v'>" & MAXX( _ct, dVendedores[Vendedor] ) & "</div><div class='c'>" & MAXX( _ct, [@c] ) & " clientes</div><div class='d'>Equipe: " & [12 Positivação Clientes] & ", sem repetir</div></div></div>" )
```
<!-- gerado:fim medida:83 HTML Destaques Vendedores -->

## 84 HTML Meta por Mes

Porcentagem da meta de cada vendedor da equipe em cada mês, com o número de meses na meta. Guia Vendedores da equipe. Só leitura.

<!-- gerado:inicio medida:84 HTML Meta por Mes -->
- **Tabela:** `_Medidas`
- **Formato:** padrão
- **Usada nas guias:** [Vendedores da equipe](../guias-do-relatorio/vendedores-da-equipe.md)
- **Depende de:** [`01 Faturamento`](01-principais.md#01-faturamento), [`10 Margem`](01-principais.md#10-margem), [`12 Positivação Clientes`](01-principais.md#12-positivacao-clientes), [`23 Faturamento YoY %`](02-temporais.md#23-faturamento-yoy), [`44 Porcentagem Meta Comparavel`](01-principais.md#44-porcentagem-meta-comparavel)
- **É usada por:** nenhuma medida

```dax
VAR _ano = SELECTEDVALUE( dCalendario[Ano] )
VAR _ger = SELECTEDVALUE( dVendedores[Gerente] )
VAR _time = FILTER( ADDCOLUMNS( CALCULATETABLE( VALUES( dVendedores[Vendedor] ), dVendedores[Gerente] = _ger ), "@f", [01 Faturamento], "@y", [23 Faturamento YoY %], "@p", [44 Porcentagem Meta Comparavel], "@m", [10 Margem], "@c", [12 Positivação Clientes] ), NOT ISBLANK( [@f] ) )
VAR _meses = CALCULATETABLE( SUMMARIZE( dCalendario, dCalendario[Mês], dCalendario[Mes Abreviado] ) )
VAR _nm = COUNTROWS( FILTER( _meses, NOT ISBLANK( [44 Porcentagem Meta Comparavel] ) ) )
VAR _linhas = UNION( SELECTCOLUMNS( _time, "@o", 1, "@v", dVendedores[Vendedor], "@f", [@f] ), ROW( "@o", 2, "@v", "Equipe", "@f", 0 ) )
VAR _css = "<style>.mm{--texto:#111827;--texto-2:#4B5563;--texto-3:#5F6B7A;--ok:#1A7F37;--ruim:#CF222E;--atencao:#8A5C00;--azul:#3987E5;--neutro:#C9D0DA;--trilho:#EBEEF2;font-family:'Segoe UI',sans-serif;color:var(--texto);height:calc(100vh - 6px);box-sizing:border-box;font-variant-numeric:tabular-nums;display:flex;flex-direction:column;font-size:12px}.mm .l{flex:1 1 0;min-height:0;max-height:38px;display:grid;grid-template-columns:62px repeat(12,minmax(0,1fr)) 44px;gap:3px;align-items:stretch;margin-bottom:3px}.mm .h{flex:none;height:20px;color:var(--texto-3);font-size:11px;text-align:center;align-items:center}.mm .h span:first-child{text-align:left}.mm .n{font-weight:600;align-self:center;overflow:hidden;text-overflow:ellipsis;white-space:nowrap}.mm .k{display:flex;align-items:center;justify-content:center;border-radius:4px;background:#F7F8FA;color:var(--texto-3)}.mm .ok{background:#DDF1E3;color:#14602A;font-weight:600}.mm .atencao{background:#FBEFD2;color:#6E4700}.mm .ruim{background:#FBE3E5;color:#A11823}.mm .x{align-self:center;text-align:right;font-weight:600;white-space:nowrap}.mm .eq{border-top:1px solid #D5DAE1;padding-top:4px}.mm .g{flex:none;display:flex;gap:14px;font-size:11px;color:var(--texto-2);margin-top:auto;padding-top:4px}.mm .g i{display:inline-block;width:12px;height:10px;border-radius:3px;margin-right:5px}</style>"
RETURN
    SWITCH( TRUE(), ISBLANK( _ger ) || ISBLANK( _ano ), "<style>.vz{font-family:'Segoe UI',sans-serif;color:#4B5563;font-size:13px;height:calc(100vh - 6px);display:flex;align-items:center;justify-content:center;text-align:center}</style><div class='vz'>" & IF( ISBLANK( _ger ), "Escolha um gerente", "Escolha um ano" ) & "</div>", ISBLANK( [01 Faturamento] ), "<style>.vz{font-family:'Segoe UI',sans-serif;color:#4B5563;font-size:13px;height:calc(100vh - 6px);display:flex;align-items:center;justify-content:center;text-align:center}</style><div class='vz'>Sem vendas da equipe " & _ger & " em " & _ano & "</div>",
        _css & "<div class='mm'><div class='l h'><span>% da meta</span>" & CONCATENATEX( _meses, "<span>" & dCalendario[Mes Abreviado] & "</span>", "", dCalendario[Mês], ASC ) & "<span style='text-align:right'>Na meta</span></div>"
            & CONCATENATEX( _linhas,
                VAR _o = [@o]
                VAR _v = [@v]
                VAR _cel = ADDCOLUMNS( _meses, "@q", IF( _o = 1, CALCULATE( [44 Porcentagem Meta Comparavel], dVendedores[Vendedor] = _v ), [44 Porcentagem Meta Comparavel] ) )
                RETURN "<div class='l" & IF( _o = 2, " eq" ) & "'><span class='n'>" & _v & "</span>"
                    & CONCATENATEX( _cel, VAR _q = [@q] RETURN IF( ISBLANK( _q ), "<span class='k'>&ndash;</span>", "<span class='k " & SWITCH( TRUE(), _q >= 1, "ok", _q >= 0.9, "atencao", "ruim" ) & "'>" & FORMAT( IF( _q < 1, MIN( ROUND( _q * 100, 0 ), 99 ), _q * 100 ), "0" ) & "</span>" ), "", dCalendario[Mês], ASC )
                    & "<span class='x'>" & ( COUNTROWS( FILTER( _cel, [@q] >= 1 ) ) + 0 ) & " de " & ( _nm + 0 ) & "</span></div>",
                "", [@o], ASC, [@f], DESC )
            & "<div class='g'><span><i style='background:#BFE5CA'></i>Bateu (100 ou mais)</span><span><i style='background:#F5DDA0'></i>Perto (90 a 99)</span><span><i style='background:#F3BFC4'></i>Abaixo de 90</span></div></div>" )
```
<!-- gerado:fim medida:84 HTML Meta por Mes -->

## 85 HTML Onde Variou

Variação do faturamento da equipe e o produto, a cidade, a unidade e o mês que mais pesaram nela. Sem ano anterior, mostra os maiores faturamentos. Guia Explorar. Só leitura.

<!-- gerado:inicio medida:85 HTML Onde Variou -->
- **Tabela:** `_Medidas`
- **Formato:** padrão
- **Usada nas guias:** [Explorar](../guias-do-relatorio/explorar.md)
- **Depende de:** [`01 Faturamento`](01-principais.md#01-faturamento), [`22 Faturamento LY`](02-temporais.md#22-faturamento-ly), [`59 Variacao Faturamento`](01-principais.md#59-variacao-faturamento)
- **É usada por:** nenhuma medida

```dax
VAR _ano = SELECTEDVALUE( dCalendario[Ano] )
VAR _ger = SELECTEDVALUE( dVendedores[Gerente] )
VAR _mesIni = CALCULATE( MIN( dCalendario[Mês] ), dCalendario[Datas com Venda] = TRUE() )
VAR _mesFim = CALCULATE( MAX( dCalendario[Mês] ), dCalendario[Datas com Venda] = TRUE() )
VAR _nomeFim = LOWER( CALCULATE( MAX( dCalendario[Mes Abreviado] ), dCalendario[Mês] = _mesFim ) )
VAR _meses = SWITCH( TRUE(), _mesIni = 1 && _mesFim = 12, "", _mesIni = _mesFim, _nomeFim & "/", LOWER( CALCULATE( MAX( dCalendario[Mes Abreviado] ), dCalendario[Mês] = _mesIni ) ) & "–" & _nomeFim & "/" )
VAR _ref = _meses & ( _ano - 1 )
VAR _per = IF( _mesIni = _mesFim, _meses, "" ) & _ano
VAR _fat = [01 Faturamento]
VAR _ly = [22 Faturamento LY]
VAR _semLY = ISBLANK( _ly )
VAR _tot = IF( _semLY, _fat, _fat - _ly )
VAR _s = IF( _tot < 0, -1, 1 )
VAR _tp = ADDCOLUMNS( TOPN( 1, SELECTCOLUMNS( VALUES( dProdutos[Subcategoria] ), "@n", dProdutos[Subcategoria] & "", "@d", IF( _semLY, [01 Faturamento], [59 Variacao Faturamento] ) ), [@d] * _s, DESC, [@n], ASC ), "@o", 1, "@r", "Produto" )
VAR _tc = ADDCOLUMNS( TOPN( 1, SELECTCOLUMNS( VALUES( dClientes[Cidade] ), "@n", dClientes[Cidade] & "", "@d", IF( _semLY, [01 Faturamento], [59 Variacao Faturamento] ) ), [@d] * _s, DESC, [@n], ASC ), "@o", 2, "@r", "Cidade do cliente" )
VAR _tu = ADDCOLUMNS( TOPN( 1, SELECTCOLUMNS( VALUES( dUnidades[Unidade] ), "@n", dUnidades[Unidade] & "", "@d", IF( _semLY, [01 Faturamento], [59 Variacao Faturamento] ) ), [@d] * _s, DESC, [@n], ASC ), "@o", 3, "@r", "Unidade" )
VAR _tm = ADDCOLUMNS( TOPN( 1, SELECTCOLUMNS( SUMMARIZE( dCalendario, dCalendario[Mês], dCalendario[Nome do Mês] ), "@n", dCalendario[Nome do Mês] & "", "@d", IF( _semLY, [01 Faturamento], [59 Variacao Faturamento] ) ), [@d] * _s, DESC, [@n], ASC ), "@o", 4, "@r", "Mês" )
VAR _css = "<style>.ov{--texto:#111827;--texto-2:#4B5563;--texto-3:#5F6B7A;--ok:#1A7F37;--ruim:#CF222E;--atencao:#8A5C00;--azul:#3987E5;--neutro:#C9D0DA;--trilho:#EBEEF2;font-family:'Segoe UI',sans-serif;color:var(--texto);height:calc(100vh - 6px);box-sizing:border-box;font-variant-numeric:tabular-nums;display:grid;grid-template-columns:1.15fr 1fr 1fr 1fr 1fr;align-items:center}.ov .b{min-width:0;padding:0 16px;border-left:1px solid var(--trilho)}.ov .b:first-child{border-left:0}.ov .r{font-size:12px;color:var(--texto-2);white-space:nowrap}.ov .v{font-size:22px;font-weight:600;line-height:30px;height:30px;white-space:nowrap;overflow:hidden;text-overflow:ellipsis}.ov .c{font-size:12px;font-weight:600;white-space:nowrap;line-height:17px}.ov .d{font-size:11px;color:var(--texto-3);white-space:nowrap;line-height:16px}.ov .ok{color:var(--ok)}.ov .ruim{color:var(--ruim)}</style>"
VAR _cor = SWITCH( TRUE(), _semLY, "", _tot < 0, "ruim", "ok" )
VAR _nome = SWITCH( TRUE(), _semLY, "faturamento", _tot < 0, "queda", "crescimento" )
RETURN
    SWITCH( TRUE(), ISBLANK( _ger ) || ISBLANK( _ano ), "<style>.vz{font-family:'Segoe UI',sans-serif;color:#4B5563;font-size:13px;height:calc(100vh - 6px);display:flex;align-items:center;justify-content:center;text-align:center}</style><div class='vz'>" & IF( ISBLANK( _ger ), "Escolha um gerente", "Escolha um ano" ) & "</div>", ISBLANK( [01 Faturamento] ), "<style>.vz{font-family:'Segoe UI',sans-serif;color:#4B5563;font-size:13px;height:calc(100vh - 6px);display:flex;align-items:center;justify-content:center;text-align:center}</style><div class='vz'>Sem vendas da equipe " & _ger & " em " & _ano & "</div>",
        _css & "<div class='ov'><div class='b'><div class='r'>" & IF( _semLY, "Faturamento em ", "Variação do faturamento em " ) & _per & "</div><div class='v " & _cor & "'>" & IF( _semLY || _tot < 0, "", "+" ) & ( IF( _tot < 0, "-", "" ) & "R$ " & SWITCH( TRUE(), ABS( _tot ) >= 1E9, FORMAT( ABS( _tot ) / 1E9, "0.00", "pt-BR" ) & " bi", ABS( _tot ) >= 1E6, FORMAT( ABS( _tot ) / 1E6, "0.0", "pt-BR" ) & " mi", FORMAT( ABS( _tot ) / 1E3, "0", "pt-BR" ) & " mil" ) ) & "</div>" & IF( _semLY, "<div class='c'>Sem ano anterior</div><div class='d'>Os destaques mostram o maior faturamento</div>", "<div class='c " & _cor & "'>" & IF( _tot < 0, "▼ ", "▲ " ) & FORMAT( DIVIDE( _tot, _ly ), "+0.0 %;-0.0 %;0.0 %", "pt-BR" ) & " vs. " & _ref & "</div><div class='d'>De " & ( IF( _ly < 0, "-", "" ) & "R$ " & SWITCH( TRUE(), ABS( _ly ) >= 1E9, FORMAT( ABS( _ly ) / 1E9, "0.00", "pt-BR" ) & " bi", ABS( _ly ) >= 1E6, FORMAT( ABS( _ly ) / 1E6, "0.0", "pt-BR" ) & " mi", FORMAT( ABS( _ly ) / 1E3, "0", "pt-BR" ) & " mil" ) ) & " para " & ( IF( _fat < 0, "-", "" ) & "R$ " & SWITCH( TRUE(), ABS( _fat ) >= 1E9, FORMAT( ABS( _fat ) / 1E9, "0.00", "pt-BR" ) & " bi", ABS( _fat ) >= 1E6, FORMAT( ABS( _fat ) / 1E6, "0.0", "pt-BR" ) & " mi", FORMAT( ABS( _fat ) / 1E3, "0", "pt-BR" ) & " mil" ) ) & "</div>" ) & "</div>"
            & CONCATENATEX( UNION( _tp, _tc, _tu, _tm ), VAR _d = [@d] RETURN "<div class='b'><div class='r'>" & [@r] & " que mais pesou</div><div class='v'>" & UPPER( LEFT( [@n], 1 ) ) & MID( [@n], 2, 99 ) & "</div><div class='c " & _cor & "'>" & IF( _semLY || _d < 0, "", "+" ) & ( IF( _d < 0, "-", "" ) & "R$ " & SWITCH( TRUE(), ABS( _d ) >= 1E9, FORMAT( ABS( _d ) / 1E9, "0.00", "pt-BR" ) & " bi", ABS( _d ) >= 1E6, FORMAT( ABS( _d ) / 1E6, "0.0", "pt-BR" ) & " mi", FORMAT( ABS( _d ) / 1E3, "0", "pt-BR" ) & " mil" ) ) & "</div><div class='d'>" & FORMAT( DIVIDE( _d, _tot ), "0 %", "pt-BR" ) & IF( _semLY || _tot >= 0, " do ", " da " ) & _nome & "</div></div>", "", [@o], ASC ) & "</div>" )
```
<!-- gerado:fim medida:85 HTML Onde Variou -->

## 86 HTML Mapa Cidades

Mapa de MG, RJ e SP com as cidades dos clientes: tamanho pelo faturamento, cor pela variação comparada à da equipe. Contornos do IBGE, simplificados. Guia Explorar. Só leitura.

<!-- gerado:inicio medida:86 HTML Mapa Cidades -->
- **Tabela:** `_Medidas`
- **Formato:** padrão
- **Usada nas guias:** [Explorar](../guias-do-relatorio/explorar.md)
- **Depende de:** [`01 Faturamento`](01-principais.md#01-faturamento), [`23 Faturamento YoY %`](02-temporais.md#23-faturamento-yoy)
- **É usada por:** nenhuma medida

```dax
VAR _ano = SELECTEDVALUE( dCalendario[Ano] )
VAR _ger = SELECTEDVALUE( dVendedores[Gerente] )
VAR _mesIni = CALCULATE( MIN( dCalendario[Mês] ), dCalendario[Datas com Venda] = TRUE() )
VAR _mesFim = CALCULATE( MAX( dCalendario[Mês] ), dCalendario[Datas com Venda] = TRUE() )
VAR _nomeFim = LOWER( CALCULATE( MAX( dCalendario[Mes Abreviado] ), dCalendario[Mês] = _mesFim ) )
VAR _meses = SWITCH( TRUE(), _mesIni = 1 && _mesFim = 12, "", _mesIni = _mesFim, _nomeFim & "/", LOWER( CALCULATE( MAX( dCalendario[Mes Abreviado] ), dCalendario[Mês] = _mesIni ) ) & "–" & _nomeFim & "/" )
VAR _ref = _meses & ( _ano - 1 )
VAR _per = IF( _mesIni = _mesFim, _meses, "" ) & _ano
-- Contornos de MG, RJ e SP: IBGE, malhas territoriais, simplificadas. Posição das cidades em pixels do mesmo desenho
VAR _pos = DATATABLE( "@c", STRING, "@u", STRING, "@x", DOUBLE, "@y", DOUBLE, { { "Macaé", "RJ", 278.8, 213.7 }, { "Varginha", "MG", 189.8, 192.4 }, { "Petrópolis", "RJ", 244.8, 217.4 }, { "Araruama", "RJ", 265.3, 226.7 }, { "Itapevi", "SP", 153.2, 244.4 }, { "Mariana", "MG", 238.9, 162.0 }, { "Contagem", "MG", 223.6, 150.3 }, { "Belo Horizonte", "MG", 226.2, 150.0 }, { "São Paulo", "SP", 160.5, 244.4 }, { "Cotia", "SP", 153.4, 245.7 }, { "Niterói", "RJ", 246.8, 227.0 }, { "Osasco", "SP", 156.6, 243.9 }, { "Rio De Janeiro", "RJ", 244.3, 227.8 }, { "Limeira", "SP", 141.7, 218.7 }, { "Poços de Caldas", "MG", 162.2, 198.6 }, { "Guarulhos", "SP", 163.0, 241.8 }, { "Marília", "SP", 79.4, 209.6 }, { "Montes Claro", "MG", 228.2, 67.1 }, { "Volta Redonda", "RJ", 222.3, 217.6 }, { "Tatuí", "SP", 130.7, 239.2 }, { "Uberaba", "MG", 128.8, 145.6 }, { "Teresópolis", "RJ", 249.9, 214.8 } } )
VAR _varT = [23 Faturamento YoY %]
VAR _dados = FILTER( ADDCOLUMNS( _pos, "@f", VAR _n = [@c] RETURN CALCULATE( [01 Faturamento], dClientes[Cidade] = _n ), "@v", VAR _n = [@c] RETURN CALCULATE( [23 Faturamento YoY %], dClientes[Cidade] = _n ) ), NOT ISBLANK( [@f] ) )
VAR _max = MAXX( _dados, [@f] )
VAR _rot = FILTER( _dados, VAR _u = [@u] VAR _f = [@f] RETURN _f = MAXX( FILTER( _dados, [@u] = _u ), [@f] ) )
VAR _css = "<style>.mp{--texto:#111827;--texto-2:#4B5563;--texto-3:#5F6B7A;--ok:#1A7F37;--ruim:#CF222E;--atencao:#8A5C00;--azul:#3987E5;--neutro:#C9D0DA;--trilho:#EBEEF2;font-family:'Segoe UI',sans-serif;color:var(--texto);height:calc(100vh - 6px);box-sizing:border-box;font-variant-numeric:tabular-nums;display:flex;flex-direction:column}.mp svg{flex:1 1 0;min-height:0;width:100%}.mp path{fill:#EEF2F7;stroke:#C9D0DA;stroke-width:1}.mp circle{fill-opacity:.62;stroke:#fff;stroke-width:.8}.mp .m{fill:#3987E5}.mp .p{fill:#CF222E}.mp .s{fill:#5F6B7A}.mp text{font-size:10.5px;fill:#111827;font-weight:600;paint-order:stroke;stroke:#fff;stroke-width:2.5px}.mp .u{fill:#8A94A3;font-size:12px;font-weight:600}.mp .g{flex:none;display:flex;gap:12px;justify-content:center;font-size:11px;color:var(--texto-2)}.mp .g i{display:inline-block;width:9px;height:9px;border-radius:5px;margin-right:5px}</style>"
RETURN
    SWITCH( TRUE(), ISBLANK( _ger ) || ISBLANK( _ano ), "<style>.vz{font-family:'Segoe UI',sans-serif;color:#4B5563;font-size:13px;height:calc(100vh - 6px);display:flex;align-items:center;justify-content:center;text-align:center}</style><div class='vz'>" & IF( ISBLANK( _ger ), "Escolha um gerente", "Escolha um ano" ) & "</div>", ISBLANK( [01 Faturamento] ), "<style>.vz{font-family:'Segoe UI',sans-serif;color:#4B5563;font-size:13px;height:calc(100vh - 6px);display:flex;align-items:center;justify-content:center;text-align:center}</style><div class='vz'>Sem vendas da equipe " & _ger & " em " & _ano & "</div>",
        _css & "<div class='mp'><svg viewBox='0 0 336 291' role='img'><path d='M134.9,109.4 128.2,113.1 120.4,108.7 104.6,108.1 97.6,110.9 93.5,116.6 90.7,113.9 71.6,117.9 65.1,128.7 58,134.2 58,138.4 55.3,138.3 52.8,144.1 53.7,154.3 67.1,146.5 96.5,151.3 96.3,158.8 98.1,160.3 103,156.5 105.4,163.5 107,156.3 121.7,155.4 122.1,153.3 125.2,156 127.5,153 129.5,155.4 130.7,151.8 139.5,151.3 145.8,157.8 144.3,163 149,169.8 145.9,174.4 151.2,189.1 157.2,187.5 163.5,190.8 159,199.9 160.8,204 158.3,206.3 161.3,207.6 158.2,212.1 164.8,217.7 167.5,227.6 179.1,226.8 182.9,224.1 180.7,223.3 183.8,219 184.1,221 190.6,221.1 230.5,205.7 240.7,204.2 246,204.9 245.7,206.8 267.1,196.7 265,193.5 267.4,190.8 271.7,178.9 270,177.4 274.2,176.4 276.7,172 279.6,157.5 288,157.5 293.5,149.3 294,143.6 298.7,139.2 298.9,129.3 292.1,122.3 300.1,121.3 296.8,116.6 297.5,112 293.6,111.5 294.2,108.1 296.8,104.4 303.6,102.9 300.5,99.7 306.3,100.4 309.6,97.3 317.1,99.6 317,93.2 307.7,83.4 310.5,71.2 315.6,71.5 315.8,63 318.6,63.2 326,51.1 316.7,43 302.5,38.9 290,41.4 289.2,35 278.5,24.7 267.1,25.3 244.9,13 236.2,17.3 227.6,13.1 230.1,4.9 225.5,3.2 211.2,4.9 198,15.7 174,29 176.7,21.2 175,18.8 168.1,19.5 163.6,14.4 163.6,23.4 153.3,23.6 155.2,31.8 152.8,36.7 156.2,44.7 143.9,49 140.4,60.2 148.4,73.5 138.4,86 145,90 142.4,95.7 144.6,101.2 134.9,109.4Z'/><path d='M209.2,227.9 205.4,229.6 203.2,235.4 207.1,239.7 211.7,237.7 207.2,235.3 208.4,231.5 216.3,228.1 216.3,230.9 227.7,227.9 235.5,231.5 242.2,230.5 245.3,227.6 242.5,225.2 244,223 248.3,222.1 246.5,228.9 248.9,229.5 272.7,228.4 274.1,218.7 281.2,211.9 298,204.6 298.5,201.8 296.4,191 299,185.9 282.3,181.8 279.1,172.9 275.4,174 270,177.4 271.7,178.9 265,193.5 267.1,196.7 245.7,206.8 246,204.9 240.7,204.2 230.5,205.7 205.1,214.3 209,219.8 220.7,221.6 217,226.1 209.2,227.9Z'/><path d='M159,199.9 163.5,190.8 157.2,187.5 151.2,189.1 145.9,174.4 149,169.8 144.3,163 145.8,157.8 139.5,151.3 130.7,151.8 129.5,155.4 127.5,153 125.2,156 122.1,153.3 121.7,155.4 107,156.3 105.4,163.5 103,156.5 98.1,160.3 96.3,158.8 96.5,151.3 64.5,147.3 53.7,154.3 51.1,159.4 45.4,161.3 19.7,207.1 2.3,220.3 14.9,218.8 24.9,221.1 26,217.8 28.6,218.1 36.2,221.5 46.5,221.6 55.5,224.8 58.7,228.8 76.9,227.6 85.1,234 87.8,251.9 96.4,264.4 95,273.4 112.4,273.5 113.5,284.3 121.2,281.9 124.7,290.1 133.6,279 158.6,259.8 171.4,255.9 172.7,252.4 179.8,249.8 190.7,251.1 190.4,246.3 202.6,238.8 207.1,239.7 203.2,235.4 205.4,229.6 217,226.1 220.7,221.6 209,219.8 205,214.6 190.6,221.1 184.1,221 183.8,219 180.7,223.3 182.9,224.1 179.1,226.8 167.5,227.6 164.8,217.7 158.2,212.1 161.3,207.6 158.3,206.3 160.8,204 159,199.9Z'/><text class='u' x='180' y='105'>MG</text><text class='u' x='88' y='180'>SP</text><text class='u' x='302' y='205'>RJ</text>"
            & CONCATENATEX( _dados, "<circle class='" & SWITCH( TRUE(), ISBLANK( _varT ) || ISBLANK( [@v] ), "s", [@v] >= _varT, "m", "p" ) & "' cx='" & FORMAT( [@x], "0.0", "en-US" ) & "' cy='" & FORMAT( [@y], "0.0", "en-US" ) & "' r='" & FORMAT( 3 + 8 * SQRT( DIVIDE( [@f], _max ) ), "0.0", "en-US" ) & "'><title>" & [@c] & ": " & ( IF( [@f] < 0, "-", "" ) & "R$ " & SWITCH( TRUE(), ABS( [@f] ) >= 1E9, FORMAT( ABS( [@f] ) / 1E9, "0.00", "pt-BR" ) & " bi", ABS( [@f] ) >= 1E6, FORMAT( ABS( [@f] ) / 1E6, "0.0", "pt-BR" ) & " mi", FORMAT( ABS( [@f] ) / 1E3, "0", "pt-BR" ) & " mil" ) ) & IF( ISBLANK( [@v] ), "", ", " & FORMAT( [@v], "+0.0 %;-0.0 %;0.0 %", "pt-BR" ) ) & "</title></circle>", "", [@f], DESC )
            & CONCATENATEX( _rot, "<text x='" & FORMAT( [@x] - IF( [@x] > 240, -6, 8 ), "0.0", "en-US" ) & "' y='" & FORMAT( [@y] - 11, "0.0", "en-US" ) & "' text-anchor='" & IF( [@x] > 270, "start", "middle" ) & "'>" & [@c] & "</text>", "" )
            & "</svg><div class='g'>" & IF( ISBLANK( _varT ), "<span><i style='background:#8A94A3'></i>Sem ano anterior para comparar</span>", "<span><i style='background:#83B4EF'></i>Melhor que a equipe</span><span><i style='background:#E17A81'></i>Pior que a equipe</span><span>Tamanho: faturamento</span>" ) & "</div></div>" )
```
<!-- gerado:fim medida:86 HTML Mapa Cidades -->

## 87 HTML Sazonalidade Equipe

Faturamento da equipe por mês e dia da semana, em milhões, com os totais. Guia Explorar. Só leitura.

<!-- gerado:inicio medida:87 HTML Sazonalidade Equipe -->
- **Tabela:** `_Medidas`
- **Formato:** padrão
- **Usada nas guias:** [Explorar](../guias-do-relatorio/explorar.md)
- **Depende de:** [`01 Faturamento`](01-principais.md#01-faturamento)
- **É usada por:** nenhuma medida

```dax
VAR _ano = SELECTEDVALUE( dCalendario[Ano] )
VAR _ger = SELECTEDVALUE( dVendedores[Gerente] )
VAR _meses = ALL( dCalendario[Mês], dCalendario[Mes Abreviado] )
VAR _dias = ALL( dCalendario[Semana dia Num], dCalendario[Semana dia Nome] )
VAR _cel = ADDCOLUMNS( CROSSJOIN( _meses, _dias ), "@v", CALCULATE( [01 Faturamento], KEEPFILTERS( TREATAS( { dCalendario[Mês] }, dCalendario[Mês] ) ), KEEPFILTERS( TREATAS( { dCalendario[Semana dia Num] }, dCalendario[Semana dia Num] ) ) ) )
VAR _max = MAXX( _cel, [@v] )
VAR _min = MINX( FILTER( _cel, NOT ISBLANK( [@v] ) ), [@v] )
VAR _tot = SUMX( _cel, [@v] )
VAR _css = "<style>.sz{--texto:#111827;--texto-2:#4B5563;--texto-3:#5F6B7A;--ok:#1A7F37;--ruim:#CF222E;--atencao:#8A5C00;--azul:#3987E5;--neutro:#C9D0DA;--trilho:#EBEEF2;font-family:'Segoe UI',sans-serif;color:var(--texto);height:calc(100vh - 6px);box-sizing:border-box;font-variant-numeric:tabular-nums;display:flex;flex-direction:column;font-size:11px}.sz .l{flex:1 1 0;min-height:0;display:grid;grid-template-columns:34px repeat(12,minmax(0,1fr)) 46px;gap:2px;margin-bottom:2px}.sz .l>*{line-height:12px;min-height:0;display:flex;align-items:center;justify-content:center;border-radius:3px;white-space:nowrap}.sz .h>*{color:var(--texto-3)}.sz .n{justify-content:flex-start;font-weight:600;font-size:12px}.sz .t{justify-content:flex-end;font-weight:600}.sz .x{background:#F7F8FA;color:var(--texto-3)}</style>"
RETURN
    SWITCH( TRUE(), ISBLANK( _ger ) || ISBLANK( _ano ), "<style>.vz{font-family:'Segoe UI',sans-serif;color:#4B5563;font-size:13px;height:calc(100vh - 6px);display:flex;align-items:center;justify-content:center;text-align:center}</style><div class='vz'>" & IF( ISBLANK( _ger ), "Escolha um gerente", "Escolha um ano" ) & "</div>", ISBLANK( [01 Faturamento] ), "<style>.vz{font-family:'Segoe UI',sans-serif;color:#4B5563;font-size:13px;height:calc(100vh - 6px);display:flex;align-items:center;justify-content:center;text-align:center}</style><div class='vz'>Sem vendas da equipe " & _ger & " em " & _ano & "</div>",
        _css & "<div class='sz'><div class='l h'><span></span>" & CONCATENATEX( _meses, "<span>" & dCalendario[Mes Abreviado] & "</span>", "", dCalendario[Mês], ASC ) & "<span class='t'>Total</span></div>"
            & CONCATENATEX( _dias,
                VAR _d = dCalendario[Semana dia Num]
                VAR _lin = FILTER( _cel, dCalendario[Semana dia Num] = _d )
                RETURN "<div class='l'><span class='n'>" & dCalendario[Semana dia Nome] & "</span>"
                    & CONCATENATEX( _lin, VAR _v = [@v] VAR _k = DIVIDE( _v - _min, _max - _min, 1 )
                        RETURN IF( ISBLANK( _v ), "<span class='x'>&ndash;</span>", "<span style='background:" & SWITCH( TRUE(), _k >= 0.8, "#1D4F91;color:#fff;font-weight:600", _k >= 0.6, "#2F6DBB;color:#fff", _k >= 0.4, "#7EAEEB;color:#111827", _k >= 0.2, "#B4D0F3;color:#111827", "#DCE8F9;color:#111827" ) & "'>" & FORMAT( _v / 1E6, "0.0", "pt-BR" ) & "</span>" ), "", dCalendario[Mês], ASC )
                    & "<span class='t'>" & FORMAT( SUMX( _lin, [@v] ) / 1E6, "0.0", "pt-BR" ) & "</span></div>",
                "", dCalendario[Semana dia Num], ASC )
            & "<div class='l h'><span class='n'>Total</span>" & CONCATENATEX( _meses, VAR _m = dCalendario[Mês] VAR _t = SUMX( FILTER( _cel, dCalendario[Mês] = _m ), [@v] ) RETURN "<span style='color:#111827;font-weight:600'>" & IF( ISBLANK( _t ), "&ndash;", FORMAT( _t / 1E6, "0.0", "pt-BR" ) ) & "</span>", "", dCalendario[Mês], ASC ) & "<span class='t' style='color:#111827'>" & FORMAT( _tot / 1E6, "0.0", "pt-BR" ) & "</span></div></div>" )
```
<!-- gerado:fim medida:87 HTML Sazonalidade Equipe -->

## 88 HTML Resumo Equipe

Resumo da equipe em uma frase (faturamento, variação e porcentagem da meta) e contagem de meses acima do ano anterior, meses na meta e vendedores na meta. Guia Insights. Só leitura.

<!-- gerado:inicio medida:88 HTML Resumo Equipe -->
- **Tabela:** `_Medidas`
- **Formato:** padrão
- **Usada nas guias:** [Insights](../guias-do-relatorio/insights.md)
- **Depende de:** [`01 Faturamento`](01-principais.md#01-faturamento), [`23 Faturamento YoY %`](02-temporais.md#23-faturamento-yoy), [`43 Meta Comparavel`](01-principais.md#43-meta-comparavel), [`44 Porcentagem Meta Comparavel`](01-principais.md#44-porcentagem-meta-comparavel)
- **É usada por:** nenhuma medida

```dax
VAR _ano = SELECTEDVALUE( dCalendario[Ano] )
VAR _ger = SELECTEDVALUE( dVendedores[Gerente] )
VAR _mesIni = CALCULATE( MIN( dCalendario[Mês] ), dCalendario[Datas com Venda] = TRUE() )
VAR _mesFim = CALCULATE( MAX( dCalendario[Mês] ), dCalendario[Datas com Venda] = TRUE() )
VAR _nomeFim = LOWER( CALCULATE( MAX( dCalendario[Mes Abreviado] ), dCalendario[Mês] = _mesFim ) )
VAR _meses = SWITCH( TRUE(), _mesIni = 1 && _mesFim = 12, "", _mesIni = _mesFim, _nomeFim & "/", LOWER( CALCULATE( MAX( dCalendario[Mes Abreviado] ), dCalendario[Mês] = _mesIni ) ) & "–" & _nomeFim & "/" )
VAR _ref = _meses & ( _ano - 1 )
VAR _per = IF( _mesIni = _mesFim, _meses, "" ) & _ano
VAR _time = ADDCOLUMNS( CALCULATETABLE( VALUES( dVendedores[Vendedor] ), dVendedores[Gerente] = _ger ), "@f", [01 Faturamento], "@y", [23 Faturamento YoY %], "@p", [44 Porcentagem Meta Comparavel], "@m", [43 Meta Comparavel] )
VAR _fat = [01 Faturamento]
VAR _y = [23 Faturamento YoY %]
VAR _pm = [44 Porcentagem Meta Comparavel]
VAR _mes = FILTER( ADDCOLUMNS( VALUES( dCalendario[Mês] ), "@f", [01 Faturamento], "@y", [23 Faturamento YoY %], "@p", [44 Porcentagem Meta Comparavel] ), NOT ISBLANK( [@f] ) )
VAR _nm = COUNTROWS( _mes )
VAR _nv = COUNTROWS( FILTER( _time, NOT ISBLANK( [@p] ) ) )
VAR _css = "<style>.ri{--texto:#111827;--texto-2:#4B5563;--texto-3:#5F6B7A;--ok:#1A7F37;--ruim:#CF222E;--atencao:#8A5C00;--azul:#3987E5;--neutro:#C9D0DA;--trilho:#EBEEF2;font-family:'Segoe UI',sans-serif;color:var(--texto);height:calc(100vh - 6px);box-sizing:border-box;font-variant-numeric:tabular-nums;display:grid;grid-template-columns:minmax(0,1fr) 150px 150px 150px;align-items:center}.ri .f{font-size:18px;line-height:26px;color:var(--texto-2);padding:0 24px 0 16px}.ri .f b{color:var(--texto);font-weight:600;white-space:nowrap}.ri .f .ok{color:var(--ok)}.ri .f .ruim{color:var(--ruim)}.ri .f .atencao{color:var(--atencao)}.ri .b{padding:0 16px;border-left:1px solid var(--trilho);white-space:nowrap}.ri .v{font-size:24px;font-weight:600;line-height:30px}.ri .v small{font-size:13px;font-weight:400;color:var(--texto-2)}.ri .r{font-size:12px;line-height:16px;color:var(--texto-2);white-space:normal}</style>"
RETURN
    SWITCH( TRUE(), ISBLANK( _ger ) || ISBLANK( _ano ), "<style>.vz{font-family:'Segoe UI',sans-serif;color:#4B5563;font-size:13px;height:calc(100vh - 6px);display:flex;align-items:center;justify-content:center;text-align:center}</style><div class='vz'>" & IF( ISBLANK( _ger ), "Escolha um gerente", "Escolha um ano" ) & "</div>", ISBLANK( [01 Faturamento] ), "<style>.vz{font-family:'Segoe UI',sans-serif;color:#4B5563;font-size:13px;height:calc(100vh - 6px);display:flex;align-items:center;justify-content:center;text-align:center}</style><div class='vz'>Sem vendas da equipe " & _ger & " em " & _ano & "</div>",
        _css & "<div class='ri'><div class='f'>A equipe de <b>" & _ger & "</b> vendeu <b>" & ( IF( _fat < 0, "-", "" ) & "R$ " & SWITCH( TRUE(), ABS( _fat ) >= 1E9, FORMAT( ABS( _fat ) / 1E9, "0.00", "pt-BR" ) & " bi", ABS( _fat ) >= 1E6, FORMAT( ABS( _fat ) / 1E6, "0.0", "pt-BR" ) & " mi", FORMAT( ABS( _fat ) / 1E3, "0", "pt-BR" ) & " mil" ) ) & "</b> em " & _per
            & IF( ISBLANK( _y ), "", ", <b class='" & IF( _y < 0, "ruim'>", "ok'>" ) & FORMAT( ABS( _y ), "0.0 %", "pt-BR" ) & IF( _y < 0, " menos", " mais" ) & "</b> que em <span style='white-space:nowrap'>" & _ref & "</span>" )
            & IF( ISBLANK( _pm ), ".", IF( _pm >= 1, ", e passou da meta: <b class='ok'>", ", e ficou em <b class='" & IF( _pm >= 0.9, "atencao'>", "ruim'>" ) ) & FORMAT( IF( _pm < 1, MIN( _pm, 0.999 ), _pm ), "0.0 %", "pt-BR" ) & "</b>" & IF( _pm >= 1, ".", " da meta." ) )
            & "</div><div class='b'><div class='v'>" & IF( ISBLANK( _y ), "&ndash;", COUNTROWS( FILTER( _mes, [@y] > 0 ) ) + 0 & " <small>de " & _nm & "</small>" ) & "</div><div class='r'>" & IF( ISBLANK( _y ), "Sem ano anterior para comparar", "meses acima do ano anterior" )
            & "</div></div><div class='b'><div class='v'>" & IF( ISBLANK( _pm ), "&ndash;", COUNTROWS( FILTER( _mes, [@p] >= 1 ) ) + 0 & " <small>de " & _nm & "</small>" ) & "</div><div class='r'>meses em que a equipe bateu a meta"
            & "</div></div><div class='b'><div class='v'>" & IF( ISBLANK( _pm ), "&ndash;", COUNTROWS( FILTER( _time, [@p] >= 1 ) ) + 0 & " <small>de " & _nv & "</small>" ) & "</div><div class='r'>vendedores que bateram a meta</div></div></div>" )
```
<!-- gerado:fim medida:88 HTML Resumo Equipe -->

## 89 HTML Pontos a Investigar

Até cinco frases calculadas com o que pede atenção: vendedor mais longe da meta, clientes inativos, produto e cidade abaixo do ritmo da equipe e unidade com a menor margem. Guia Insights. Só leitura.

<!-- gerado:inicio medida:89 HTML Pontos a Investigar -->
- **Tabela:** `_Medidas`
- **Formato:** padrão
- **Usada nas guias:** [Insights](../guias-do-relatorio/insights.md)
- **Depende de:** [`01 Faturamento`](01-principais.md#01-faturamento), [`10 Margem`](01-principais.md#10-margem), [`15 Clientes Inativos`](01-principais.md#15-clientes-inativos), [`22 Faturamento LY`](02-temporais.md#22-faturamento-ly), [`23 Faturamento YoY %`](02-temporais.md#23-faturamento-yoy), [`38 Faturamento Clientes Inativos`](01-principais.md#38-faturamento-clientes-inativos), [`43 Meta Comparavel`](01-principais.md#43-meta-comparavel), [`44 Porcentagem Meta Comparavel`](01-principais.md#44-porcentagem-meta-comparavel)
- **É usada por:** nenhuma medida

```dax
VAR _ano = SELECTEDVALUE( dCalendario[Ano] )
VAR _ger = SELECTEDVALUE( dVendedores[Gerente] )
VAR _mesIni = CALCULATE( MIN( dCalendario[Mês] ), dCalendario[Datas com Venda] = TRUE() )
VAR _mesFim = CALCULATE( MAX( dCalendario[Mês] ), dCalendario[Datas com Venda] = TRUE() )
VAR _nomeFim = LOWER( CALCULATE( MAX( dCalendario[Mes Abreviado] ), dCalendario[Mês] = _mesFim ) )
VAR _meses = SWITCH( TRUE(), _mesIni = 1 && _mesFim = 12, "", _mesIni = _mesFim, _nomeFim & "/", LOWER( CALCULATE( MAX( dCalendario[Mes Abreviado] ), dCalendario[Mês] = _mesIni ) ) & "–" & _nomeFim & "/" )
VAR _ref = _meses & ( _ano - 1 )
VAR _per = IF( _mesIni = _mesFim, _meses, "" ) & _ano
VAR _time = ADDCOLUMNS( CALCULATETABLE( VALUES( dVendedores[Vendedor] ), dVendedores[Gerente] = _ger ), "@f", [01 Faturamento], "@y", [23 Faturamento YoY %], "@p", [44 Porcentagem Meta Comparavel], "@m", [43 Meta Comparavel] )
VAR _yt = [23 Faturamento YoY %]
VAR _mg = [10 Margem]
-- Produto e cidade que mais se afastaram do ritmo da equipe: o faturado menos o que teria faturado se variasse como a equipe
VAR _p = TOPN( 1, FILTER( ADDCOLUMNS( SELECTCOLUMNS( VALUES( dProdutos[Subcategoria] ), "@n", dProdutos[Subcategoria] & "" ), "@l", VAR _n = [@n] RETURN CALCULATE( [22 Faturamento LY], KEEPFILTERS( dProdutos[Subcategoria] = _n ) ), "@f", VAR _n = [@n] RETURN CALCULATE( [01 Faturamento], KEEPFILTERS( dProdutos[Subcategoria] = _n ) ) ), [@l] > 0 && [@f] - [@l] * ( 1 + _yt ) < 0 ), [@f] - [@l] * ( 1 + _yt ), ASC, [@n], ASC )
VAR _pn = MAXX( _p, [@n] )
VAR _py = MAXX( _p, DIVIDE( [@f] - [@l], [@l] ) )
VAR _pv = MAXX( _p, [@f] - [@l] * ( 1 + _yt ) )
VAR _c = TOPN( 1, FILTER( ADDCOLUMNS( SELECTCOLUMNS( VALUES( dClientes[Cidade] ), "@n", dClientes[Cidade] & "" ), "@l", VAR _n = [@n] RETURN CALCULATE( [22 Faturamento LY], KEEPFILTERS( dClientes[Cidade] = _n ) ), "@f", VAR _n = [@n] RETURN CALCULATE( [01 Faturamento], KEEPFILTERS( dClientes[Cidade] = _n ) ) ), [@l] > 0 && [@f] - [@l] * ( 1 + _yt ) < 0 ), [@f] - [@l] * ( 1 + _yt ), ASC, [@n], ASC )
VAR _cn = MAXX( _c, [@n] )
VAR _cy = MAXX( _c, DIVIDE( [@f] - [@l], [@l] ) )
VAR _cv = MAXX( _c, [@f] - [@l] * ( 1 + _yt ) )
VAR _uni = FILTER( ADDCOLUMNS( VALUES( dUnidades[Unidade] ), "@mg", [10 Margem], "@f", [01 Faturamento] ), NOT ISBLANK( [@mg] ) )
VAR _u = TOPN( 1, _uni, [@mg], ASC, dUnidades[Unidade], ASC )
VAR _un = MAXX( _u, dUnidades[Unidade] )
VAR _uv = MAXX( _u, [@mg] )
VAR _ur = MAXX( _u, [@f] * ( [@mg] - _mg ) )
VAR _v = TOPN( 1, FILTER( _time, [@m] > 0 && [@f] < [@m] ), [@m] - [@f], DESC, dVendedores[Vendedor], ASC )
VAR _vn = MAXX( _v, dVendedores[Vendedor] )
VAR _vp = MAXX( _v, [@p] )
VAR _vd = MAXX( _v, [@f] - [@m] )
VAR _cq = [15 Clientes Inativos]
VAR _cr = [38 Faturamento Clientes Inativos]
VAR _css = "<style>.pi{--texto:#111827;--texto-2:#4B5563;--texto-3:#5F6B7A;--ok:#1A7F37;--ruim:#CF222E;--atencao:#8A5C00;--azul:#3987E5;--neutro:#C9D0DA;--trilho:#EBEEF2;font-family:'Segoe UI',sans-serif;color:var(--texto);height:calc(100vh - 6px);box-sizing:border-box;font-variant-numeric:tabular-nums;display:flex;flex-direction:column;gap:6px}.pi .i{flex:1 1 0;min-height:0;max-height:50px;display:grid;grid-template-columns:68px minmax(0,1fr) 112px;gap:10px;align-items:center;border-left:3px solid var(--cor);background:#F7F8FA;border-radius:0 8px 8px 0;padding:0 12px}.pi .ruim{--cor:var(--ruim)}.pi .ok{--cor:var(--ok)}.pi .a{font-size:11px;color:var(--texto-3)}.pi .f{font-size:12.5px;line-height:16px;color:var(--texto-2)}.pi em{font-style:normal;white-space:nowrap}.pi b{color:var(--texto);font-weight:600}.pi .x{text-align:right;white-space:nowrap;font-size:11px;line-height:15px;color:var(--texto-3)}.pi .x b{display:block;font-size:14px;line-height:18px;color:var(--cor)}.pi .s{font-size:12px;color:var(--texto-2);padding:4px 2px}</style>"
RETURN
    SWITCH( TRUE(), ISBLANK( _ger ) || ISBLANK( _ano ), "<style>.vz{font-family:'Segoe UI',sans-serif;color:#4B5563;font-size:13px;height:calc(100vh - 6px);display:flex;align-items:center;justify-content:center;text-align:center}</style><div class='vz'>" & IF( ISBLANK( _ger ), "Escolha um gerente", "Escolha um ano" ) & "</div>", ISBLANK( [01 Faturamento] ), "<style>.vz{font-family:'Segoe UI',sans-serif;color:#4B5563;font-size:13px;height:calc(100vh - 6px);display:flex;align-items:center;justify-content:center;text-align:center}</style><div class='vz'>Sem vendas da equipe " & _ger & " em " & _ano & "</div>",
        _css & "<div class='pi'>"
            & IF( ISBLANK( _vn ), "", "<div class='i ruim'><span class='a'>Meta</span><span class='f'>" & "<b>" & _vn & "</b> ficou em <b>" & FORMAT( MIN( _vp, 0.999 ), "0.0 %", "pt-BR" ) & "</b> da meta, a maior diferença da equipe." & "</span><span class='x'><b>" & ( IF( _vd < 0, "-", "" ) & "R$ " & SWITCH( TRUE(), ABS( _vd ) >= 1E9, FORMAT( ABS( _vd ) / 1E9, "0.00", "pt-BR" ) & " bi", ABS( _vd ) >= 1E6, FORMAT( ABS( _vd ) / 1E6, "0.0", "pt-BR" ) & " mi", FORMAT( ABS( _vd ) / 1E3, "0", "pt-BR" ) & " mil" ) ) & "</b>" & "para a meta" & "</span></div>" )
            & IF( _cq > 0, "<div class='i ruim'><span class='a'>Clientes</span><span class='f'>" & "<b>" & _cq & IF( _cq = 1, " cliente</b> que comprou", " clientes</b> que compraram" ) & " em " & _ref & IF( _cq = 1, " não voltou", " não voltaram" ) & " em " & _per & "." & "</span><span class='x'><b>" & ( IF( _cr < 0, "-", "" ) & "R$ " & SWITCH( TRUE(), ABS( _cr ) >= 1E9, FORMAT( ABS( _cr ) / 1E9, "0.00", "pt-BR" ) & " bi", ABS( _cr ) >= 1E6, FORMAT( ABS( _cr ) / 1E6, "0.0", "pt-BR" ) & " mi", FORMAT( ABS( _cr ) / 1E3, "0", "pt-BR" ) & " mil" ) ) & "</b>" & "compraram antes" & "</span></div>", "" )
            & IF( ISBLANK( _pn ), "", "<div class='i ruim'><span class='a'>Produto</span><span class='f'>" & "<b>" & _pn & "</b>" & IF( _py < 0, " caiu ", " cresceu " ) & FORMAT( ABS( _py ), "0.0 %", "pt-BR" ) & ", abaixo da equipe <em>(" & FORMAT( _yt, "+0.0 %;-0.0 %;0.0 %", "pt-BR" ) & ").</em>" & "</span><span class='x'><b>" & ( IF( _pv < 0, "-", "" ) & "R$ " & SWITCH( TRUE(), ABS( _pv ) >= 1E9, FORMAT( ABS( _pv ) / 1E9, "0.00", "pt-BR" ) & " bi", ABS( _pv ) >= 1E6, FORMAT( ABS( _pv ) / 1E6, "0.0", "pt-BR" ) & " mi", FORMAT( ABS( _pv ) / 1E3, "0", "pt-BR" ) & " mil" ) ) & "</b>" & "vs. ritmo da equipe" & "</span></div>" )
            & IF( ISBLANK( _cn ), "", "<div class='i ruim'><span class='a'>Cidade</span><span class='f'>" & "<b>" & _cn & "</b>" & IF( _cy < 0, " caiu ", " cresceu " ) & FORMAT( ABS( _cy ), "0.0 %", "pt-BR" ) & ", abaixo da equipe <em>(" & FORMAT( _yt, "+0.0 %;-0.0 %;0.0 %", "pt-BR" ) & ").</em>" & "</span><span class='x'><b>" & ( IF( _cv < 0, "-", "" ) & "R$ " & SWITCH( TRUE(), ABS( _cv ) >= 1E9, FORMAT( ABS( _cv ) / 1E9, "0.00", "pt-BR" ) & " bi", ABS( _cv ) >= 1E6, FORMAT( ABS( _cv ) / 1E6, "0.0", "pt-BR" ) & " mi", FORMAT( ABS( _cv ) / 1E3, "0", "pt-BR" ) & " mil" ) ) & "</b>" & "vs. ritmo da equipe" & "</span></div>" )
            & IF( COUNTROWS( _uni ) < 2, "", "<div class='i ruim'><span class='a'>Unidade</span><span class='f'>" & "<b>" & _un & "</b> tem a menor margem: <b>" & FORMAT( _uv, "0.0 %", "pt-BR" ) & "</b>, contra " & FORMAT( _mg, "0.0 %", "pt-BR" ) & " da equipe." & "</span><span class='x'><b>" & ( IF( _ur < 0, "-", "" ) & "R$ " & SWITCH( TRUE(), ABS( _ur ) >= 1E9, FORMAT( ABS( _ur ) / 1E9, "0.00", "pt-BR" ) & " bi", ABS( _ur ) >= 1E6, FORMAT( ABS( _ur ) / 1E6, "0.0", "pt-BR" ) & " mi", FORMAT( ABS( _ur ) / 1E3, "0", "pt-BR" ) & " mil" ) ) & "</b>" & "de resultado" & "</span></div>" )
            & IF( ISBLANK( _yt ), "<div class='s'>Sem ano anterior: clientes, produtos e cidades não têm com o que comparar.</div>", "" )
            & "</div>" )
```
<!-- gerado:fim medida:89 HTML Pontos a Investigar -->

## 90 HTML Pontos Fortes

Até cinco frases calculadas com o que foi bem: vendedor com a maior porcentagem da meta, clientes novos, produto e cidade acima do ritmo da equipe e unidade com a maior margem. Guia Insights. Só leitura.

<!-- gerado:inicio medida:90 HTML Pontos Fortes -->
- **Tabela:** `_Medidas`
- **Formato:** padrão
- **Usada nas guias:** [Insights](../guias-do-relatorio/insights.md)
- **Depende de:** [`01 Faturamento`](01-principais.md#01-faturamento), [`10 Margem`](01-principais.md#10-margem), [`14 Clientes Novos`](01-principais.md#14-clientes-novos), [`22 Faturamento LY`](02-temporais.md#22-faturamento-ly), [`23 Faturamento YoY %`](02-temporais.md#23-faturamento-yoy), [`43 Meta Comparavel`](01-principais.md#43-meta-comparavel), [`44 Porcentagem Meta Comparavel`](01-principais.md#44-porcentagem-meta-comparavel)
- **É usada por:** nenhuma medida

```dax
VAR _ano = SELECTEDVALUE( dCalendario[Ano] )
VAR _ger = SELECTEDVALUE( dVendedores[Gerente] )
VAR _mesIni = CALCULATE( MIN( dCalendario[Mês] ), dCalendario[Datas com Venda] = TRUE() )
VAR _mesFim = CALCULATE( MAX( dCalendario[Mês] ), dCalendario[Datas com Venda] = TRUE() )
VAR _nomeFim = LOWER( CALCULATE( MAX( dCalendario[Mes Abreviado] ), dCalendario[Mês] = _mesFim ) )
VAR _meses = SWITCH( TRUE(), _mesIni = 1 && _mesFim = 12, "", _mesIni = _mesFim, _nomeFim & "/", LOWER( CALCULATE( MAX( dCalendario[Mes Abreviado] ), dCalendario[Mês] = _mesIni ) ) & "–" & _nomeFim & "/" )
VAR _ref = _meses & ( _ano - 1 )
VAR _per = IF( _mesIni = _mesFim, _meses, "" ) & _ano
VAR _time = ADDCOLUMNS( CALCULATETABLE( VALUES( dVendedores[Vendedor] ), dVendedores[Gerente] = _ger ), "@f", [01 Faturamento], "@y", [23 Faturamento YoY %], "@p", [44 Porcentagem Meta Comparavel], "@m", [43 Meta Comparavel] )
VAR _yt = [23 Faturamento YoY %]
VAR _mg = [10 Margem]
-- Produto e cidade que mais se afastaram do ritmo da equipe: o faturado menos o que teria faturado se variasse como a equipe
VAR _p = TOPN( 1, FILTER( ADDCOLUMNS( SELECTCOLUMNS( VALUES( dProdutos[Subcategoria] ), "@n", dProdutos[Subcategoria] & "" ), "@l", VAR _n = [@n] RETURN CALCULATE( [22 Faturamento LY], KEEPFILTERS( dProdutos[Subcategoria] = _n ) ), "@f", VAR _n = [@n] RETURN CALCULATE( [01 Faturamento], KEEPFILTERS( dProdutos[Subcategoria] = _n ) ) ), [@l] > 0 && [@f] - [@l] * ( 1 + _yt ) > 0 ), [@f] - [@l] * ( 1 + _yt ), DESC, [@n], ASC )
VAR _pn = MAXX( _p, [@n] )
VAR _py = MAXX( _p, DIVIDE( [@f] - [@l], [@l] ) )
VAR _pv = MAXX( _p, [@f] - [@l] * ( 1 + _yt ) )
VAR _c = TOPN( 1, FILTER( ADDCOLUMNS( SELECTCOLUMNS( VALUES( dClientes[Cidade] ), "@n", dClientes[Cidade] & "" ), "@l", VAR _n = [@n] RETURN CALCULATE( [22 Faturamento LY], KEEPFILTERS( dClientes[Cidade] = _n ) ), "@f", VAR _n = [@n] RETURN CALCULATE( [01 Faturamento], KEEPFILTERS( dClientes[Cidade] = _n ) ) ), [@l] > 0 && [@f] - [@l] * ( 1 + _yt ) > 0 ), [@f] - [@l] * ( 1 + _yt ), DESC, [@n], ASC )
VAR _cn = MAXX( _c, [@n] )
VAR _cy = MAXX( _c, DIVIDE( [@f] - [@l], [@l] ) )
VAR _cv = MAXX( _c, [@f] - [@l] * ( 1 + _yt ) )
VAR _uni = FILTER( ADDCOLUMNS( VALUES( dUnidades[Unidade] ), "@mg", [10 Margem], "@f", [01 Faturamento] ), NOT ISBLANK( [@mg] ) )
VAR _u = TOPN( 1, _uni, [@mg], DESC, dUnidades[Unidade], ASC )
VAR _un = MAXX( _u, dUnidades[Unidade] )
VAR _uv = MAXX( _u, [@mg] )
VAR _ur = MAXX( _u, [@f] * ( [@mg] - _mg ) )
VAR _v = TOPN( 1, FILTER( _time, NOT ISBLANK( [@p] ) ), [@p], DESC, dVendedores[Vendedor], ASC )
VAR _vn = MAXX( _v, dVendedores[Vendedor] )
VAR _vp = MAXX( _v, [@p] )
VAR _vd = MAXX( _v, [@f] - [@m] )
VAR _agora = CALCULATETABLE( VALUES( fVendas[Id Cliente] ), dStatus[Id Status] = 1 )
VAR _ini = MIN( dCalendario[Id Data] )
VAR _antes = CALCULATETABLE( VALUES( fVendas[Id Cliente] ), dStatus[Id Status] = 1, REMOVEFILTERS( dCalendario ), dCalendario[Id Data] < _ini )
VAR _cq = [14 Clientes Novos]
VAR _cr = CALCULATE( [01 Faturamento], TREATAS( EXCEPT( _agora, _antes ), dClientes[Id Cliente] ) )
VAR _css = "<style>.pi{--texto:#111827;--texto-2:#4B5563;--texto-3:#5F6B7A;--ok:#1A7F37;--ruim:#CF222E;--atencao:#8A5C00;--azul:#3987E5;--neutro:#C9D0DA;--trilho:#EBEEF2;font-family:'Segoe UI',sans-serif;color:var(--texto);height:calc(100vh - 6px);box-sizing:border-box;font-variant-numeric:tabular-nums;display:flex;flex-direction:column;gap:6px}.pi .i{flex:1 1 0;min-height:0;max-height:50px;display:grid;grid-template-columns:68px minmax(0,1fr) 112px;gap:10px;align-items:center;border-left:3px solid var(--cor);background:#F7F8FA;border-radius:0 8px 8px 0;padding:0 12px}.pi .ruim{--cor:var(--ruim)}.pi .ok{--cor:var(--ok)}.pi .a{font-size:11px;color:var(--texto-3)}.pi .f{font-size:12.5px;line-height:16px;color:var(--texto-2)}.pi em{font-style:normal;white-space:nowrap}.pi b{color:var(--texto);font-weight:600}.pi .x{text-align:right;white-space:nowrap;font-size:11px;line-height:15px;color:var(--texto-3)}.pi .x b{display:block;font-size:14px;line-height:18px;color:var(--cor)}.pi .s{font-size:12px;color:var(--texto-2);padding:4px 2px}</style>"
RETURN
    SWITCH( TRUE(), ISBLANK( _ger ) || ISBLANK( _ano ), "<style>.vz{font-family:'Segoe UI',sans-serif;color:#4B5563;font-size:13px;height:calc(100vh - 6px);display:flex;align-items:center;justify-content:center;text-align:center}</style><div class='vz'>" & IF( ISBLANK( _ger ), "Escolha um gerente", "Escolha um ano" ) & "</div>", ISBLANK( [01 Faturamento] ), "<style>.vz{font-family:'Segoe UI',sans-serif;color:#4B5563;font-size:13px;height:calc(100vh - 6px);display:flex;align-items:center;justify-content:center;text-align:center}</style><div class='vz'>Sem vendas da equipe " & _ger & " em " & _ano & "</div>",
        _css & "<div class='pi'>"
            & IF( ISBLANK( _vn ), "", IF( _vp >= 1, "<div class='i ok'><span class='a'>Meta</span><span class='f'>" & "<b>" & _vn & "</b> passou da meta, o melhor resultado da equipe: <b>" & FORMAT( _vp, "0.0 %", "pt-BR" ) & "</b>." & "</span><span class='x'><b>" & "+" & ( IF( _vd < 0, "-", "" ) & "R$ " & SWITCH( TRUE(), ABS( _vd ) >= 1E9, FORMAT( ABS( _vd ) / 1E9, "0.00", "pt-BR" ) & " bi", ABS( _vd ) >= 1E6, FORMAT( ABS( _vd ) / 1E6, "0.0", "pt-BR" ) & " mi", FORMAT( ABS( _vd ) / 1E3, "0", "pt-BR" ) & " mil" ) ) & "</b>" & "acima da meta" & "</span></div>", "<div class='i ok'><span class='a'>Meta</span><span class='f'>" & "<b>" & _vn & "</b> foi quem chegou mais perto da meta." & "</span><span class='x'><b>" & FORMAT( MIN( _vp, 0.999 ), "0.0 %", "pt-BR" ) & "</b>" & "da meta" & "</span></div>" ) )
            & IF( _cq > 0, "<div class='i ok'><span class='a'>Clientes</span><span class='f'>" & "<b>" & _cq & IF( _cq = 1, " cliente</b> comprou", " clientes</b> compraram" ) & " da equipe pela primeira vez." & "</span><span class='x'><b>" & "+" & ( IF( _cr < 0, "-", "" ) & "R$ " & SWITCH( TRUE(), ABS( _cr ) >= 1E9, FORMAT( ABS( _cr ) / 1E9, "0.00", "pt-BR" ) & " bi", ABS( _cr ) >= 1E6, FORMAT( ABS( _cr ) / 1E6, "0.0", "pt-BR" ) & " mi", FORMAT( ABS( _cr ) / 1E3, "0", "pt-BR" ) & " mil" ) ) & "</b>" & "em compras" & "</span></div>", "" )
            & IF( ISBLANK( _pn ), "", "<div class='i ok'><span class='a'>Produto</span><span class='f'>" & "<b>" & _pn & "</b>" & IF( _py < 0, " caiu ", " cresceu " ) & FORMAT( ABS( _py ), "0.0 %", "pt-BR" ) & ", acima da equipe <em>(" & FORMAT( _yt, "+0.0 %;-0.0 %;0.0 %", "pt-BR" ) & ").</em>" & "</span><span class='x'><b>" & "+" & ( IF( _pv < 0, "-", "" ) & "R$ " & SWITCH( TRUE(), ABS( _pv ) >= 1E9, FORMAT( ABS( _pv ) / 1E9, "0.00", "pt-BR" ) & " bi", ABS( _pv ) >= 1E6, FORMAT( ABS( _pv ) / 1E6, "0.0", "pt-BR" ) & " mi", FORMAT( ABS( _pv ) / 1E3, "0", "pt-BR" ) & " mil" ) ) & "</b>" & "vs. ritmo da equipe" & "</span></div>" )
            & IF( ISBLANK( _cn ), "", "<div class='i ok'><span class='a'>Cidade</span><span class='f'>" & "<b>" & _cn & "</b>" & IF( _cy < 0, " caiu ", " cresceu " ) & FORMAT( ABS( _cy ), "0.0 %", "pt-BR" ) & ", acima da equipe <em>(" & FORMAT( _yt, "+0.0 %;-0.0 %;0.0 %", "pt-BR" ) & ").</em>" & "</span><span class='x'><b>" & "+" & ( IF( _cv < 0, "-", "" ) & "R$ " & SWITCH( TRUE(), ABS( _cv ) >= 1E9, FORMAT( ABS( _cv ) / 1E9, "0.00", "pt-BR" ) & " bi", ABS( _cv ) >= 1E6, FORMAT( ABS( _cv ) / 1E6, "0.0", "pt-BR" ) & " mi", FORMAT( ABS( _cv ) / 1E3, "0", "pt-BR" ) & " mil" ) ) & "</b>" & "vs. ritmo da equipe" & "</span></div>" )
            & IF( COUNTROWS( _uni ) < 2, "", "<div class='i ok'><span class='a'>Unidade</span><span class='f'>" & "<b>" & _un & "</b> tem a maior margem: <b>" & FORMAT( _uv, "0.0 %", "pt-BR" ) & "</b>, contra " & FORMAT( _mg, "0.0 %", "pt-BR" ) & " da equipe." & "</span><span class='x'><b>" & "+" & ( IF( _ur < 0, "-", "" ) & "R$ " & SWITCH( TRUE(), ABS( _ur ) >= 1E9, FORMAT( ABS( _ur ) / 1E9, "0.00", "pt-BR" ) & " bi", ABS( _ur ) >= 1E6, FORMAT( ABS( _ur ) / 1E6, "0.0", "pt-BR" ) & " mi", FORMAT( ABS( _ur ) / 1E3, "0", "pt-BR" ) & " mil" ) ) & "</b>" & "de resultado" & "</span></div>" )
            & IF( ISBLANK( _yt ), "<div class='s'>Sem ano anterior: clientes, produtos e cidades não têm com o que comparar.</div>", "" )
            & "</div>" )
```
<!-- gerado:fim medida:90 HTML Pontos Fortes -->
