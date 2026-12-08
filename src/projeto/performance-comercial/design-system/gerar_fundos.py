"""Gera as imagens de fundo das guias do relatório (Rebrand do dashboard 2026, Fase 1).

Segue a especificação "Fundo das guias (Fase 1)" do design system
(docs/projetos/performance-comercial/design-system.md) e a grade grade-1280x720.svg.

Uso:
    python gerar_fundos.py            # gera fundos/fundo-<guia>.svg
    python gerar_fundos.py --png      # também exporta PNG 2560 x 1440 pelo Microsoft Edge

Para uma guia nova, acrescente uma entrada em GUIAS.
"""
from __future__ import annotations

import argparse
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

PASTA = Path(__file__).resolve().parent / "fundos"

# Tokens do design system
FUNDO = "#0A1A4A"
MENU = "#0D1F55"
PAINEL = "#0F2557"
PAINEL_ELEVADO = "#15306A"
PAINEL_HOVER = "#1C3A7A"
TEXTO = "#FFFFFF"
TEXTO_2 = "#C9CCE0"
ACENTO = "#3987E5"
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


def main() -> None:
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("--png", action="store_true", help="exporta PNG 2560 x 1440 pelo Edge")
    args = ap.parse_args()
    PASTA.mkdir(exist_ok=True)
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
