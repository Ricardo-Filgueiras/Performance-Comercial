"""Gera as imagens de fundo das guias do relatório (Rebrand do dashboard 2026, Fase 1).

Segue a especificação "Fundo das guias (Fase 1)" do design system
(docs/projetos/performance-comercial/design-system.md) e a grade grade-1280x720.svg.

Uso:
    python gerar_fundos.py            # gera fundos/fundo-<guia>.svg
    python gerar_fundos.py --png      # também exporta PNG 2560 x 1440 pelo Microsoft Edge
    python gerar_fundos.py --bases --png  # bases do tema claro (Capa, supervisor, vendedor)
    python gerar_fundos.py --claro        # os 7 fundos finais do tema claro (PNG), a partir da maquete-v2.html
    python gerar_fundos.py --transicao    # fundos de transição das páginas atuais (Comercial, Vendedores, Analítico, Mapa calor)
    python gerar_fundos.py --dicas        # fundos claros das três dicas de ferramenta

Para uma guia nova, acrescente uma entrada em GUIAS.
"""
from __future__ import annotations

import argparse
import json
import shutil
import subprocess
import sys
import tempfile
import time
from pathlib import Path

PASTA = Path(__file__).resolve().parent / "fundos"

# Tokens do design system: fonte única em tokens.json (ver gerar_tokens.py)
# O fundo aprovado da guia Comercial é do tema escuro; os fundos do tema claro entram na Etapa 2 do rebrand.
TEMA_FUNDO = "escuro"
_COR = json.loads((Path(__file__).resolve().parent / "tokens.json").read_text(encoding="utf-8"))["temas"][TEMA_FUNDO]["cor"]
FUNDO = _COR["fundo"]
MENU = _COR["menu"]
PAINEL = _COR["painel"]
PAINEL_ELEVADO = _COR["painel-elevado"]
PAINEL_HOVER = _COR["painel-hover"]
TEXTO = _COR["texto"]
TEXTO_2 = _COR["texto-2"]
ACENTO = _COR["acento"]
FONTE = "'Segoe UI', 'Segoe UI Variable', sans-serif"

# Ícones de contorno, grade 24 x 24, traço 1,75
ICONES = {
    "casa": '<path d="M3.5 10.5 12 3.5l8.5 7"/><path d="M5.5 9v11h5v-6h3v6h5V9"/>',
    "tendencia": '<path d="M3 17l6-6 4 4 8-8"/><path d="M15 7h6v6"/>',
    "tabela": '<rect x="3" y="4" width="18" height="16" rx="2"/><path d="M3 9.5h18M3 14.75h18M9 9.5V20"/>',
    "grade": '<rect x="3.5" y="3.5" width="7" height="7" rx="1.5"/><rect x="13.5" y="3.5" width="7" height="7" rx="1.5"/>'
             '<rect x="3.5" y="13.5" width="7" height="7" rx="1.5"/><rect x="13.5" y="13.5" width="7" height="7" rx="1.5"/>',
    "pessoas": '<circle cx="9" cy="8" r="3"/><path d="M3 20c.8-3.5 3.2-5 6-5s5.2 1.5 6 5"/>'
               '<circle cx="17" cy="9" r="2.5"/><path d="M15 15.5c2.6 0 4.6 1.2 5.5 4.5"/>',
    "lampada": '<path d="M9 18h6M10 21h4"/><path d="M12 3a6 6 0 0 0-3.5 10.9c.6.5 1 1.2 1 2.1h5c0-.9.4-1.6 1-2.1A6 6 0 0 0 12 3z"/>',
    "mapa": '<path d="M12 21s-7-6.2-7-11a7 7 0 0 1 14 0c0 4.8-7 11-7 11z"/><circle cx="12" cy="10" r="2.5"/>',
    "camadas": '<path d="M12 3.5l9 4.5-9 4.5-9-4.5z"/><path d="M3 12.5l9 4.5 9-4.5"/><path d="M3 16.5l9 4.5 9-4.5"/>',
}

MENU_ITENS = [
    ("Capa", "casa"),
    ("Comercial", "tendencia"),
    ("Analítico", "tabela"),
    ("Mapa Calor", "grade"),
    ("Vendedores", "pessoas"),
    ("Insights", "lampada"),
]
MENU_Y = [96, 168, 240, 312, 384, 456]

# Painéis: (x, y, largura, altura, ícone ou None, título ou None)
GUIAS = {
    "comercial": {
        "titulo": "Performance Comercial",
        "ativo": "Comercial",
        "paineis": [
            (128, 88, 368, 108, None, None),
            (512, 88, 368, 108, None, None),
            (896, 88, 368, 108, None, None),
            (128, 212, 752, 240, "tendencia", "Evolução do faturamento"),
            (896, 212, 368, 240, "mapa", "Desempenho por cidade"),
            (128, 468, 368, 236, "camadas", "Faturamento por categoria"),
            (512, 468, 368, 236, "pessoas", "Faturamento por gerente"),
            (896, 468, 368, 236, "lampada", "Insights"),
        ],
    },
}


# Bases do tema claro (Fase 2): cinza neutro e brilhos na cor da perspectiva, sem texto nem formas.
# Substituem as imagens que seriam geradas com IA (decisão de 08/12/2026).
_TOKENS = json.loads((Path(__file__).resolve().parent / "tokens.json").read_text(encoding="utf-8"))
FUNDO_CLARO = _TOKENS["temas"]["claro"]["cor"]["fundo"]
AZUL = _TOKENS["perspectiva"]["supervisor"]
VERDE = _TOKENS["perspectiva"]["vendedor"]

# Brilhos: (cor, cx, cy, rx, ry, opacidade), em coordenadas 1280 x 720
BASES = {
    "capa": [(AZUL, 330, 400, 330, 220, 1), (VERDE, 950, 410, 330, 220, 1),
             (AZUL, 1200, 40, 260, 200, .5), (VERDE, 60, 700, 260, 180, .5)],
    "supervisor": [(AZUL, 40, 230, 200, 200, 1), (AZUL, 1200, 0, 300, 260, .55), (AZUL, 40, 740, 300, 240, .4)],
    "vendedor": [(VERDE, 40, 230, 200, 200, 1), (VERDE, 1200, 0, 300, 260, .55), (VERDE, 40, 740, 300, 240, .4)],
}


def svg_base(chave: str) -> str:
    p = ['<svg xmlns="http://www.w3.org/2000/svg" width="1280" height="720" viewBox="0 0 1280 720">',
         f'<title>Base do fundo: {chave}</title>', '<defs>']
    for cor in {b[0] for b in BASES[chave]}:
        p.append(f'<radialGradient id="g{cor[1:]}"><stop offset="0" stop-color="{cor}" stop-opacity=".45"/>'
                 f'<stop offset="1" stop-color="{cor}" stop-opacity="0"/></radialGradient>')
    p.append('</defs>')
    p.append(f'<rect width="1280" height="720" fill="{FUNDO_CLARO}"/>')
    for cor, cx, cy, rx, ry, op in BASES[chave]:
        p.append(f'<ellipse cx="{cx}" cy="{cy}" rx="{rx}" ry="{ry}" fill="url(#g{cor[1:]})" opacity="{op:g}"/>')
    p.append('</svg>')
    return "\n".join(p) + "\n"


def icone(nome: str, x: float, y: float, tamanho: int, cor: str) -> str:
    escala = tamanho / 24
    return (f'<g transform="translate({x} {y}) scale({escala:g})" fill="none" stroke="{cor}" '
            f'stroke-width="1.75" stroke-linecap="round" stroke-linejoin="round">{ICONES[nome]}</g>')


def svg_guia(guia: dict) -> str:
    p = []
    p.append('<svg xmlns="http://www.w3.org/2000/svg" width="1280" height="720" viewBox="0 0 1280 720">')
    p.append(f'<title>Fundo da guia {guia["ativo"]} - Performance Comercial</title>')
    p.append('<defs>'
             f'<radialGradient id="brilho" cx="1180" cy="0" r="560" gradientUnits="userSpaceOnUse">'
             f'<stop offset="0" stop-color="{PAINEL_ELEVADO}" stop-opacity=".30"/>'
             f'<stop offset="1" stop-color="{PAINEL_ELEVADO}" stop-opacity="0"/></radialGradient>'
             '<filter id="sombra" x="-10%" y="-10%" width="120%" height="130%">'
             '<feDropShadow dx="0" dy="4" stdDeviation="8" flood-color="#000000" flood-opacity=".25"/></filter>'
             '</defs>')

    # 1. Fundo
    p.append(f'<rect width="1280" height="720" fill="{FUNDO}"/>')
    p.append('<rect width="1280" height="720" fill="url(#brilho)"/>')

    # 2. Menu lateral
    p.append(f'<rect width="112" height="720" fill="{MENU}"/>')
    p.append('<rect x="111" y="0" width="1" height="720" fill="#FFFFFF" fill-opacity=".10"/>')

    # 3. Logo (monograma)
    p.append(f'<rect x="28.5" y="16.5" width="55" height="55" rx="12" fill="{PAINEL_ELEVADO}" '
             f'stroke="{ACENTO}" stroke-opacity=".6"/>')
    p.append(f'<text x="56" y="52" text-anchor="middle" font-family="{FONTE}" font-size="22" '
             f'font-weight="700" fill="{ACENTO}" letter-spacing=".5">PC</text>')

    # 4. Itens do menu
    for (nome, ic), y in zip(MENU_ITENS, MENU_Y):
        ativo = nome == guia["ativo"]
        if ativo:
            p.append(f'<rect x="12" y="{y}" width="88" height="64" rx="12" fill="{PAINEL_HOVER}"/>')
            p.append(f'<rect x="12" y="{y + 16}" width="3" height="32" rx="1.5" fill="{ACENTO}"/>')
        p.append(icone(ic, 44, y + 10, 24, ACENTO if ativo else TEXTO_2))
        peso = "600" if ativo else "400"
        cor = TEXTO if ativo else TEXTO_2
        p.append(f'<text x="56" y="{y + 52}" text-anchor="middle" font-family="{FONTE}" '
                 f'font-size="11" font-weight="{peso}" fill="{cor}">{nome}</text>')

    # 5. Cabeçalho
    p.append(f'<text x="128" y="46" font-family="{FONTE}" font-size="26" font-weight="600" '
             f'fill="{TEXTO}">{guia["titulo"]}</text>')

    # 6 e 7. Painéis e cabeçalhos de painel
    for x, y, w, h, ic, titulo in guia["paineis"]:
        p.append(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="12" fill="{PAINEL}" filter="url(#sombra)"/>')
        p.append(f'<rect x="{x + .5}" y="{y + .5}" width="{w - 1}" height="{h - 1}" rx="11.5" fill="none" '
                 'stroke="#FFFFFF" stroke-opacity=".10"/>')
        if ic:
            p.append(icone(ic, x + 16, y + 12, 20, ACENTO))
        if titulo:
            p.append(f'<text x="{x + 44}" y="{y + 28}" font-family="{FONTE}" font-size="14" '
                     f'font-weight="600" fill="{TEXTO}">{titulo}</text>')

    p.append('</svg>')
    return "\n".join(p) + "\n"


def achar_edge() -> str | None:
    for c in (r"C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe",
              r"C:\Program Files\Microsoft\Edge\Application\msedge.exe"):
        if Path(c).exists():
            return c
    return shutil.which("msedge")


def exportar_png(svg: Path, png: Path) -> None:
    edge = achar_edge()
    if not edge:
        sys.exit("Microsoft Edge não encontrado; exporte o PNG pelo Figma.")
    with tempfile.TemporaryDirectory() as tmp:
        html = Path(tmp) / "fundo.html"
        html.write_text('<!doctype html><html><body style="margin:0;background:' + FUNDO + '">'
                        + svg.read_text(encoding="utf-8") + "</body></html>", encoding="utf-8")
        subprocess.run([edge, "--headless", "--disable-gpu", "--hide-scrollbars",
                        "--force-device-scale-factor=2", "--window-size=1280,720",
                        f"--user-data-dir={Path(tmp) / 'perfil'}",
                        f"--screenshot={png}", html.as_uri()],
                       check=True, capture_output=True, timeout=120)


# ---------------------------------------------------------------------------
# Fundos finais do tema claro (Fase 2): fotografados da maquete-v2.html aprovada.
# O Edge abre a maquete, monta a guia, esconde o que é dinâmico (números, gráficos, valores
# dos seletores, chip do cabeçalho) e põe a base fundo-<x>-base.png atrás. O vidro líquido
# da Capa e do menu desfoca essa base de verdade (backdrop-filter).
# ---------------------------------------------------------------------------
MENU_SUPERVISOR = [["Capa", "casa"], ["Equipe", "tendencia"], ["Vendedores", "pessoas"],
                   ["Explorar", "bussola"], ["Insights", "lampada"]]
MENU_VENDEDOR = [["Capa", "casa"], ["Meu desempenho", "tendencia"], ["Minha carteira", "carteira"]]
SEL_SUPERVISOR = [[856, 200, "Gerente", "", "pessoas"], [1064, 200, "Ano", "", "calendario"]]
SEL_VENDEDOR = [[856, 200, "Vendedor", "", "pessoa"], [1064, 200, "Ano", "", "calendario"]]

# tela: função da maquete que já tem a guia com painéis; sem tela, só menu e cabeçalho
# (painéis entram quando a spec da guia definir o layout)
GUIAS_CLARO = {
    "capa": {"base": "capa", "tela": "telaCapa"},
    "equipe": {"base": "supervisor", "trilha": "Supervisor", "guia": "Equipe", "menu": MENU_SUPERVISOR, "sel": SEL_SUPERVISOR, "paineis": [
        [128, 88, 1136, 108], [128, 212, 752, 220, "Evolução do faturamento (R$ mi)", "tendencia"], [896, 212, 368, 220, "Ranking", "pessoas"],
        [128, 448, 368, 256, "Faturamento por unidade (R$ mi)", "loja"], [512, 448, 368, 256, "Clientes positivados por mês", "grafico"],
        [896, 448, 368, 256, "Pontos de atenção", "lampada"]]},
    "vendedores": {"base": "supervisor", "trilha": "Supervisor", "guia": "Vendedores", "menu": MENU_SUPERVISOR, "sel": SEL_SUPERVISOR, "paineis": [
        [128, 88, 1136, 108], [128, 212, 1136, 236, "Comparação dos vendedores", "pessoas"],
        [128, 464, 560, 240, "Meta por mês", "calendario"], [704, 464, 560, 240, "Faturamento por mês (R$ mi)", "tendencia"]]},
    "explorar": {"base": "supervisor", "trilha": "Supervisor", "guia": "Explorar", "menu": MENU_SUPERVISOR, "sel": SEL_SUPERVISOR, "paineis": [
        [128, 88, 1136, 108], [128, 212, 752, 284, "O que explica a variação", "bussola"],
        [128, 512, 752, 192, "Quando a equipe vende (R$ mi)", "calendario"], [896, 212, 368, 492, "Onde estão os clientes", "pessoas"]]},
    "insights": {"base": "supervisor", "trilha": "Supervisor", "guia": "Insights", "menu": MENU_SUPERVISOR, "sel": SEL_SUPERVISOR, "paineis": [
        [128, 88, 1136, 92], [128, 196, 560, 300, "Para investigar", "lampada"], [704, 196, 560, 300, "Pontos fortes", "tendencia"],
        [128, 512, 688, 192, "Clientes que deixaram de comprar", "pessoas"], [832, 512, 432, 192, "Variação por mês (R$ mi)", "calendario"]]},
    "meu-desempenho": {"base": "vendedor", "tela": "telaDesempenho"},
    "minha-carteira": {"base": "vendedor", "trilha": "Vendedor", "guia": "Minha carteira", "menu": MENU_VENDEDOR, "sel": SEL_VENDEDOR, "paineis": [
        [128, 88, 1136, 108], [128, 212, 752, 492, "Meus clientes", "pessoas"],
        [896, 212, 368, 238, "Para visitar", "alerta"], [896, 466, 368, 238, "Clientes novos", "estrela"]]},
}

# Fundos de transição: as páginas que o relatório tem hoje, no visual novo, até as specs das
# guias novas (Supervisor e Vendedor) saírem. Menu com as páginas atuais, cabeçalho com assentos
# vazios (Ano, Mês, Filtros) e painéis vazios do tamanho dos visuais que já existem; o título
# de cada painel fica no próprio visual, para não prometer um conteúdo que o gráfico não mostra.
MENU_ATUAL = [["Capa", "casa"], ["Comercial", "tendencia"], ["Vendedores", "pessoas"],
              ["Analítico", "grafico"], ["Mapa calor", "calendario"]]
SEL_ATUAL = [[792, 160, "", "", "calendario"], [960, 160, "", "", "calendario"], [1128, 136, "", "", "filtro"]]
GUIAS_TRANSICAO = {
    "comercial": {"base": "supervisor", "guia": "Comercial", "paineis": [
        [128, 88, 752, 148], [128, 252, 752, 212], [128, 480, 368, 224], [512, 480, 368, 224], [896, 88, 368, 616]]},
    "vendedores": {"base": "vendedor", "guia": "Vendedores", "paineis": [
        [128, 88, 176, 196], [320, 88, 400, 196], [736, 88, 248, 196], [1000, 88, 264, 196],
        [128, 300, 560, 194], [704, 300, 560, 194], [128, 510, 560, 194], [704, 510, 560, 194]]},
    "analitico": {"base": "supervisor", "guia": "Analítico", "paineis": [[128, 88, 1136, 616]]},
    "mapa-calor": {"base": "supervisor", "guia": "Mapa calor", "titulo": "Mapa de calor", "paineis": [
        [128, 88, 560, 616], [704, 88, 560, 300], [704, 404, 560, 300]]},
}
for _g in GUIAS_TRANSICAO.values():
    _g.update(trilha="Performance Comercial", menu=MENU_ATUAL, sel=SEL_ATUAL)
    _g.setdefault("titulo", _g["guia"])

CSS_MODO_FUNDO = """
*,*::before,*::after{animation:none!important;transition:none!important}
body{margin:0;background:var(--fundo)}
.pagina{margin:0!important}
.modo-fundo .brilho,.modo-fundo .mancha,.modo-fundo .menu-brilho,.modo-fundo .botao-nativo{display:none}
.modo-fundo .painel:not(.cartao) > :not(.cab),.modo-fundo .cab .dir,
.modo-fundo .titulo-pag .html,.modo-fundo .seletor > *{visibility:hidden}
"""

JS_MODO_FUNDO = r"""
(() => {
  const P = window.__FUNDO__;
  const html = P.tela ? window[P.tela]() :
    `<div class="pagina" data-perspectiva="${P.persp}">${menu(P.menu, P.guia)}${cabecalho(P.trilha, P.guia, P.titulo || P.guia, '', P.sel)}` +
    (P.paineis || []).map(([x, y, w, h, titulo, icone]) => painel(x, y, w, h, '', titulo ? {titulo, icone} : undefined)).join('') + `</div>`;
  document.body.innerHTML = html;
  const pg = document.querySelector('.pagina');
  pg.classList.add('ativa', 'modo-fundo');
  // o ano muda com o filtro: não pode ficar fixo no fundo (o período aparece no chip do cabeçalho)
  pg.querySelectorAll('.cab').forEach(c => c.innerHTML = c.innerHTML.replace(/ em \d{4}/, ''));
  pg.style.background = `var(--fundo) url('fundos/fundo-${P.base}-base.png') 0 0 / 1280px 720px no-repeat`;
})();
"""


def html_guia_claro(chave: str, guias: dict = GUIAS_CLARO) -> str:
    g = dict(guias[chave])
    g["persp"] = "vendedor" if g["base"] == "vendedor" else "supervisor"
    pasta = Path(__file__).resolve().parent
    fonte = (pasta / "maquete-v2.html").read_text(encoding="utf-8")
    fonte = fonte.replace("<head>", f'<head>\n<base href="{pasta.as_uri()}/">', 1)
    fonte = fonte.replace("</head>", f"<style>{CSS_MODO_FUNDO}</style>\n</head>", 1)
    extra = f"<script>window.__FUNDO__ = {json.dumps(g, ensure_ascii=False)};{JS_MODO_FUNDO}</script>\n</body>"
    return fonte.replace("</body>", extra, 1)


# Dicas de ferramenta: largura e altura da página no Power BI
DICAS = {
    "dica-evolucao": (180, 330),
    "dica-gerente": (320, 240),
    "dica-tabela": (430, 450),
}


def html_dica(largura: int, altura: int) -> str:
    cor = json.loads((Path(__file__).resolve().parent / "tokens.json").read_text(encoding="utf-8"))["temas"]["claro"]["cor"]
    return f"""<!doctype html><meta charset="utf-8"><style>
html,body{{margin:0;background:{cor["painel"]}}}
.dica{{box-sizing:border-box;width:{largura}px;height:{altura}px;border:1px solid {cor["dado-neutro"]};
border-top:3px solid {cor["acento"]};
background:radial-gradient(90% 45% at 100% 0%,rgba(57,135,229,.12),transparent 70%),{cor["painel"]}}}
</style><div class="dica"></div>"""


def exportar_html(html_txt: str, png: Path, largura: int = 1280, altura: int = 720) -> None:
    edge = achar_edge()
    if not edge:
        sys.exit("Microsoft Edge não encontrado.")
    png.unlink(missing_ok=True)
    with tempfile.TemporaryDirectory(ignore_cleanup_errors=True) as tmp:
        html = Path(tmp) / "fundo.html"
        html.write_text(html_txt, encoding="utf-8")
        subprocess.run([edge, "--headless", "--disable-gpu", "--no-first-run", "--hide-scrollbars", "--allow-file-access-from-files",
                        "--force-device-scale-factor=2", f"--window-size={largura},{altura}", "--virtual-time-budget=2000",
                        f"--user-data-dir={Path(tmp) / 'perfil'}",
                        f"--screenshot={png}", html.as_uri()],
                       check=True, capture_output=True, timeout=180)
        # o Edge pode devolver o controle antes de gravar a imagem
        limite = time.monotonic() + 30
        while not (png.exists() and png.stat().st_size) and time.monotonic() < limite:
            time.sleep(0.5)
        time.sleep(1)
    if not png.exists():
        sys.exit(f"O Edge não gravou {png.name}.")


def main() -> None:
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("--png", action="store_true", help="exporta PNG 2560 x 1440 pelo Edge")
    ap.add_argument("--claro", action="store_true", help="gera os 7 fundos finais do tema claro (PNG)")
    ap.add_argument("--transicao", action="store_true", help="gera os fundos de transição das páginas atuais (PNG)")
    ap.add_argument("--dicas", action="store_true", help="gera os fundos claros das dicas de ferramenta (PNG)")
    ap.add_argument("--bases", action="store_true", help="gera só as bases do tema claro (fundo-<base>-base)")
    args = ap.parse_args()
    PASTA.mkdir(exist_ok=True)
    if args.dicas:
        for chave, (largura, altura) in DICAS.items():
            png = PASTA / f"fundo-{chave}.png"
            exportar_html(html_dica(largura, altura), png, largura, altura)
            print(f"gerado {png.name} ({png.stat().st_size // 1024} KB)")
        return
    if args.transicao:
        for chave in GUIAS_TRANSICAO:
            png = PASTA / f"fundo-transicao-{chave}.png"
            exportar_html(html_guia_claro(chave, GUIAS_TRANSICAO), png)
            print(f"gerado {png.name} ({png.stat().st_size // 1024} KB)")
        return
    if args.claro:
        for chave in GUIAS_CLARO:
            png = PASTA / f"fundo-{chave}.png"
            exportar_html(html_guia_claro(chave), png)
            print(f"gerado {png.name} ({png.stat().st_size // 1024} KB)")
        return
    if args.bases:
        for chave in BASES:
            svg = PASTA / f"fundo-{chave}-base.svg"
            svg.write_text(svg_base(chave), encoding="utf-8", newline="\n")
            print(f"gerado {svg.name}")
            if args.png:
                exportar_png(svg, svg.with_suffix(".png"))
                print(f"gerado {svg.with_suffix('.png').name}")
        return
    for chave, guia in GUIAS.items():
        svg = PASTA / f"fundo-{chave}.svg"
        svg.write_text(svg_guia(guia), encoding="utf-8", newline="\n")
        print(f"gerado {svg.name}")
        if args.png:
            png = svg.with_suffix(".png")
            exportar_png(svg, png)
            print(f"gerado {png.name} ({png.stat().st_size // 1024} KB)")


if __name__ == "__main__":
    main()
